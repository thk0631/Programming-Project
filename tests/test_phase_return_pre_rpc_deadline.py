"""Offline-only PhaseContract tick return race tests; no CARLA/RPC/DDS process."""
import unittest
from types import SimpleNamespace

from autonomy.adapters.scenario_phase import PhaseContract, PhaseGuard
from autonomy.ros2_contract import ScenarioBinding
from autonomy.sensor_contract import SimulationClock


class ManualTime:
    def __init__(self):self.value=0.
    def __call__(self):return self.value


class FakeWorld:
    id=17
    def __init__(self):self.queries=0
    def get_snapshot(self):
        self.queries+=1
        return SimpleNamespace(frame=101,timestamp=SimpleNamespace(elapsed_seconds=5.05))


class FakeBoundary:
    def __init__(self):self.queries=0
    def _binding(self):self.queries+=1


class PhaseReturnPreRpcDeadlineTests(unittest.TestCase):
    def make_case(self, at):
        timer=ManualTime()
        binding=ScenarioBinding('offline-case','offline-case',17,21,'test')
        guard=PhaseGuard(timer,offline_only=True)
        phase=PhaseContract(binding,guard,SimpleNamespace(offline_only=True),offline_only=True)
        world=FakeWorld()
        boundary=FakeBoundary()
        phase.world=world
        phase.boundary=boundary
        phase.epoch=1
        phase.frame=100
        phase.request_id='request-1'
        phase.clock=SimulationClock(5.,100)
        phase.inflight=(1,phase.clock,'NORMAL')
        phase.tick_native_started=True
        phase.stage='TICK_IN_FLIGHT'
        guard.deadline=.2
        guard.deadline_kind='CYCLE'
        timer.value=at
        return timer,guard,phase,world,boundary

    def test_199ms_normal_return_allows_snapshot(self):
        _,guard,phase,world,boundary=self.make_case(.199)
        phase.tick_returned(world,101)
        self.assertEqual((1,1),(world.queries,boundary.queries))
        self.assertEqual('READBACK',phase.stage)
        self.assertFalse(guard.fault.is_set())

    def test_exact_200ms_remains_allowed(self):
        _,guard,phase,world,boundary=self.make_case(.2)
        phase.tick_returned(world,101)
        self.assertEqual((1,1),(world.queries,boundary.queries))
        self.assertEqual('READBACK',phase.stage)
        self.assertFalse(guard.fault.is_set())

    def test_201ms_without_prior_guard_fault_must_not_read_world(self):
        _,guard,phase,world,boundary=self.make_case(.201)
        phase.tick_returned(world,101)
        self.assertEqual((0,0),(world.queries,boundary.queries))
        self.assertEqual('ABORT_RETURNED',phase.stage)
        self.assertIsNone(phase.inflight)
        self.assertFalse(phase.tick_native_started)
        self.assertTrue(guard.fault.is_set())
        self.assertEqual('CYCLE_DEADLINE',guard.reason)
        self.assertEqual(.201,phase.brake['abort_s'])
        self.assertEqual('WAIT_BRAKE',phase.brake['status'])

    def test_401ms_prior_abort_timeout_must_not_read_world(self):
        timer,guard,phase,world,boundary=self.make_case(.2)
        guard.abort('NATIVE_IN_FLIGHT')
        timer.value=.401
        with self.assertRaisesRegex(RuntimeError,'BRAKE_CONFIRMATION_TIMEOUT'):
            phase.tick_returned(world,101)
        self.assertEqual((0,0),(world.queries,boundary.queries))
        self.assertIsNone(phase.inflight)
        self.assertEqual('NOT_VERIFIED',phase.brake['status'])

    def test_unissued_native_return_cannot_be_receipted(self):
        _,guard,phase,world,boundary=self.make_case(.201)
        phase.tick_native_started=False
        with self.assertRaisesRegex(RuntimeError,'CYCLE_DEADLINE'):
            phase.tick_returned(world,101)
        self.assertEqual((0,0),(world.queries,boundary.queries))
        self.assertIsNotNone(phase.inflight)
        self.assertIsNone(phase.tick_receipt)

    def test_wrong_port_is_not_return_proof(self):
        _,guard,phase,world,boundary=self.make_case(.201)
        with self.assertRaisesRegex(RuntimeError,'CYCLE_DEADLINE'):
            phase.tick_returned(object(),101)
        self.assertEqual((0,0),(world.queries,boundary.queries))
        self.assertIsNotNone(phase.inflight)
        self.assertIsNone(phase.tick_receipt)


class PhaseReturnOwnerRecoveryTests(unittest.TestCase):
    def test_unlatched_expiry_returns_to_owner_for_one_distinct_brake_tick(self):
        from unittest.mock import patch
        from test_scenario_phase import Harness
        h=Harness()
        try:
            h.first_request()
            receipt=h.phase.tick_receipt.copy()
            ticks=h.ticks
            original_tick=h.raw.tick
            original_return=h.phase.tick_returned
            world_reads=[]

            def late(**kwargs):
                self.assertFalse(h.pg.fault.is_set())
                h.clock.value=h.pg.deadline+.001-h.tick_s
                return original_tick(**kwargs)

            def observed_return(*args):
                with patch.object(h.phase,'_world_clock',wraps=h.phase._world_clock) as query:
                    original_return(*args)
                    world_reads.append(query.call_count)

            with patch.object(h.raw,'tick',late), patch.object(h.phase,'tick_returned',observed_return):
                h.world.tick()
            self.assertEqual([0],world_reads)
            self.assertEqual(ticks+1,h.ticks)
            self.assertEqual('CYCLE_DEADLINE',h.pg.reason)
            self.assertEqual('ABORT_RETURNED',h.phase.stage)
            self.assertEqual(receipt,h.phase.tick_receipt)  # no fabricated normal/brake receipt
            self.assertEqual('WAIT_BRAKE',h.phase.brake['status'])
            abort_s=h.phase.brake['abort_s']
            deadline=h.phase.brake['deadline']
            self.assertAlmostEqual(.2,deadline-abort_s)
            h.loop.step()
            self.assertEqual('BRAKE_APPLIED',h.phase.confirmation()['status'])
            self.assertEqual(ticks+1,h.ticks)  # applying a brake never owns a tick
            h.world.tick()
            h.loop.step()
            self.assertTrue(h.loop.termination.result['brake_confirmed'])
            self.assertEqual('NOT_PASSED',h.loop.termination.result['status'])
            self.assertEqual('BRAKE',h.phase.tick_receipt['kind'])
            self.assertEqual(ticks+2,h.ticks)
            self.assertEqual(0,h.boundary.normal_confirmations)
            self.assertEqual(1,len(h.peer.tracker.consumed))
            self.assertEqual(abort_s,h.phase.brake['abort_s'])
            self.assertEqual(deadline,h.phase.brake['deadline'])
            h.loop.step()
            self.assertEqual(ticks+2,h.ticks)
            with self.assertRaises(RuntimeError):h.phase.prepare(h.current())
        finally:h.close()


if __name__=='__main__':unittest.main()
