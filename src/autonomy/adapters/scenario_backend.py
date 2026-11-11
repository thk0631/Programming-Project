"""Scenario-only, injected OFFLINE backend; no DDS, CARLA, tick or actuation.

Transport send/poll/receive_nowait must be nonblocking. wait(seconds) must
return within that bound. The offline tests supply deterministic doubles.
No real transport is registered or enabled by the actual scenario runtime.
"""
from dataclasses import asdict
import math
import time
from threading import Lock
import weakref

from ..ros2_contract import (ScenarioRequest, encode_scenario_request,
    decode_scenario_request, scenario_reply_from_core, encode_scenario_reply,
    decode_scenario_reply)
from .scenario_bridge import ScenarioCoreBridge


WATCHDOG_S = .2
_owned_cores = weakref.WeakSet()


class RequestSequence:
    def __init__(self):
        self.ids = set()
        self.last_clock = None

    def claim(self, request):
        clock = request.clock
        if request.request_id in self.ids:
            raise RuntimeError('DUPLICATE_REQUEST')
        if self.last_clock and (clock.frame != self.last_clock.frame + 1 or
                not math.isclose(clock.timestamp_s - self.last_clock.timestamp_s,
                                 .05, rel_tol=0, abs_tol=1e-7)):
            raise RuntimeError('OUT_OF_ORDER_REQUEST')
        self.ids.add(request.request_id)
        self.last_clock = clock


class RequestTracker:
    """One outstanding request; error latch never permits automatic recovery.

poll() uses receiver-local monotonic time, independent of simulation and ROS
clocks. The stream anchor is a consumed valid response, never a heartbeat.
"""
    def __init__(self, binding, *, monotonic=time.monotonic, consume_guard=None):
        self.binding, self.monotonic = binding, monotonic
        self._consume_guard = consume_guard
        self.state = 'CREATED'
        self.reason = None
        self.sequence = RequestSequence()
        self.pending = self.reply = None
        self.phase = None
        self.last_wall = self.anchor = self.sent_wall = None
        self.events = []
        self.consumed = {}

    def _now(self):
        value = self.monotonic()
        if (not math.isfinite(value) or value < 0 or
                (self.last_wall is not None and value < self.last_wall)):
            self.abort('INVALID_MONOTONIC_CLOCK')
            raise RuntimeError(self.reason)
        self.last_wall = value
        return value

    def abort(self, reason):
        # DDS commits and aborts share one guard lock; no tracker lock is added.
        # Call before mutating tracker state, and never from inside that lock.
        if self._consume_guard is not None:
            self._consume_guard.abort(reason)
        if self.state != 'CLOSED':
            self.state = 'ABORTED'
        self.reason = self.reason or reason
        self.reply = None
        self.events.append(dict(state=self.state, reason=self.reason, wall_s=self.last_wall,
            request_id=self.pending.request_id if self.pending else None,
            clock=asdict(self.pending.clock) if self.pending else None))

    def start(self):
        if self.state != 'CREATED':
            raise RuntimeError('SESSION_NOT_CREATED')
        self.anchor = self._now()
        self.state = 'RUNNING'

    def poll(self):
        if self.state != 'RUNNING':
            raise RuntimeError(self.reason or 'SESSION_' + self.state)
        now = self._now()
        if getattr(self._consume_guard,'time_contract','legacy') != 'legacy':
            self._consume_guard.check()
            return now  # fixed phase budget; never the legacy consume anchor
        if self.pending is not None and now - self.sent_wall > WATCHDOG_S:
            self.abort('REPLY_TIMEOUT')
        elif now - self.anchor > WATCHDOG_S:
            self.abort('STREAM_TIMEOUT')
        if self.state != 'RUNNING':
            raise RuntimeError(self.reason)
        return now

    def submit(self, request):
        try:
            now = self.poll()
            if self.pending is not None:
                raise RuntimeError('OUTSTANDING_REQUEST_EXISTS')
            wire = encode_scenario_request(request)
            decode_scenario_request(wire, self.binding)
            if getattr(self._consume_guard,'time_contract','legacy') != 'legacy':
                with self._consume_guard.lock:
                    self._consume_guard._check()
                    self._consume_guard.validate_request_locked(request)
            self.sequence.claim(request)
            self.pending, self.sent_wall, self.phase = request, now, 'WAITING'
            self.events.append(dict(state='WAITING', request_id=request.request_id,
                                    clock=asdict(request.clock), wall_s=now))
            return wire
        except Exception as exc:
            self.abort(str(exc))
            raise

    def receive(self, wire):
        try:
            now = self.poll()
            if self.pending is None or self.phase != 'WAITING':
                raise RuntimeError('DUPLICATE_OR_UNSOLICITED_REPLY')
            reply = decode_scenario_reply(wire, self.pending)
            if not reply.valid or reply.detail['state'] != 'RUNNING':
                raise RuntimeError('REMOTE_ABORTED:' + str(reply.detail.get('reason')))
            self.reply, self.phase = reply, 'RECEIVED'
            self.events.append(dict(state='RECEIVED', request_id=reply.request_id,
                                    wall_s=now, reply_latency_s=now-self.sent_wall))
        except Exception as exc:
            self.abort(str(exc))
            raise

    def consume(self):
        try:
            now = self.poll()
            if self.phase != 'RECEIVED' or self.pending is None or self.reply is None:
                raise RuntimeError('REPLY_NOT_AVAILABLE_OR_CONSUMED')
            reply = self.reply
            if self._consume_guard is not None:
                return self._consume_guard.commit_consume(self, reply)
            return self._commit_consume(reply, now)
        except Exception as exc:
            self.abort(str(exc))
            raise

    def _commit_consume(self, reply, now):
        """Owner-only writes; DDS caller holds the guard lock after validation.

        No clock reads, waits, decoding, I/O or callbacks in this bounded commit.
        Non-DDS callers retain the original consume/poll behavior.
        """
        self.consumed[reply.request_id] = self.consumed.get(reply.request_id, 0) + 1
        self.events.append(dict(state='CONSUMED', request_id=reply.request_id, wall_s=now))
        self.pending = self.reply = None
        self.last_wall = now
        self.anchor, self.phase = now, 'CONSUMED'
        return reply

    def close(self):
        if self._consume_guard is not None:
            self._consume_guard.abort('SESSION_CLOSED')
        self.state = 'CLOSED'
        self.pending = self.reply = None


class ScenarioCoreEndpoint:
    """One fresh existing ScenarioCoreBridge; claim before observe prevents replay.

Serialized single-owner handle() calls are required. No actuator handle is held.
"""
    def __init__(self, binding, core, *, guard=None):
        if (type(core) is not ScenarioCoreBridge or core.state != 'CREATED'
                or core in _owned_cores):
            raise ValueError('SINGLE_FRESH_SCENARIO_CORE_REQUIRED')
        prepared=getattr(core,'prepared_route',None)
        if prepared is not None:
            from ..scenario_endpoint import validate_binding
            validate_binding(prepared.binding,binding)
        moving=getattr(core,'moving_lead_plan',None)
        if moving is not None:
            from ..scenario_moving_lead import require_authority
            if guard is None:raise ValueError('MOVING_LEAD_GUARD_REQUIRED')
            require_authority(moving,guard,binding,'core')
        _owned_cores.add(core)
        self.binding, self.core = binding, core
        self.guard = guard
        self.sequence = RequestSequence()
        self.state = 'CREATED'
        self.reason = None
        self.step_counts = {}
        self._step_lock = Lock()
        self.one_shot_pending=None
        if prepared is not None and prepared.config.get('resume_policy')=='pedestrian_one_shot_yield_v1':
            from .scenario_phase import RemotePhase
            if guard is None or type(guard.phase_owner) is not RemotePhase:
                raise ValueError('F01_ONE_SHOT_REMOTE_PHASE_REQUIRED')
            if guard.phase_owner.end_confirmed_callback is not None:raise ValueError('F01_ONE_SHOT_DUPLICATE_OWNER')
            guard.phase_owner.end_confirmed_callback=self._confirm_one_shot_end

    def _confirm_one_shot_end(self,record):
        if self.one_shot_pending is None:raise ValueError('F01_ONE_SHOT_NO_PENDING_REPLY')
        request,reply=self.one_shot_pending
        self.core.pedestrian_owner.confirm_resume_end(record,request,reply)
        self.one_shot_pending=None

    @property
    def state(self):
        if self.guard is not None and self.guard.fault.is_set() and self._state != 'CLOSED':
            return 'ABORTED'
        return self._state

    @state.setter
    def state(self, value):self._state = value

    @property
    def reason(self):
        if self.guard is not None and self.guard.fault.is_set():return self.guard.reason
        return self._reason

    @reason.setter
    def reason(self, value):self._reason = value

    def _abort(self, reason):
        if self.guard is not None:self.guard.abort(reason)
        self.state, self.reason = 'ABORTED', self.reason or reason

    def start(self):
        if self.state != 'CREATED':
            raise RuntimeError('ENDPOINT_ALREADY_STARTED')
        self.core.start()
        self.state = 'RUNNING'

    def handle(self, wire):
        if not self._step_lock.acquire(blocking=False):
            self._abort('ENDPOINT_REENTRANT')
            raise RuntimeError(self.reason)
        admission = None
        try:
            if self.state != 'RUNNING':
                raise RuntimeError('ENDPOINT_NOT_RUNNING_OR_REENTRANT')
            request = decode_scenario_request(wire, self.binding)
            from ..ros2_contract import ScenarioDrivingRequest,ScenarioEndpointRequest,ScenarioSignalRequest,ScenarioTurnRequest,ScenarioPedestrianRequest,ScenarioPedestrianLeadRequest,ScenarioPedestrianEndpointRequest,ScenarioPedestrianResumeRequest,ScenarioIntegratedRequest,is_endpoint_request,is_signal_request
            prepared=getattr(self.core,'prepared_route',None)
            if is_endpoint_request(request)!=(prepared is not None):raise ValueError('ENDPOINT_CORE_SCOPE_MISMATCH')
            if prepared is not None and request.endpoint!=prepared.binding:raise ValueError('ENDPOINT_CORE_ROUTE_MISMATCH')
            if (type(request) is ScenarioDrivingRequest)!=(getattr(self.core,'driving_constraint',None) is not None):
                raise ValueError('DRIVING_CORE_SCOPE_MISMATCH')
            if (type(request) in (ScenarioTurnRequest,ScenarioPedestrianRequest,ScenarioPedestrianLeadRequest,ScenarioIntegratedRequest))!=(getattr(self.core,'turn_plan',None) is not None):
                raise ValueError('TURN_CORE_SCOPE_MISMATCH')
            if type(request) in (ScenarioTurnRequest,ScenarioPedestrianRequest,ScenarioPedestrianLeadRequest,ScenarioIntegratedRequest) and request.turns!=self.core.turn_plan.binding:
                raise ValueError('TURN_CORE_PLAN_MISMATCH')
            if is_signal_request(request)!=(getattr(self.core,'signal_owner',None) is not None):
                raise ValueError('SIGNAL_CORE_SCOPE_MISMATCH')
            if is_signal_request(request) and request.signals.plan_sha256!=self.core.signal_owner.plan.sha256:
                raise ValueError('SIGNAL_CORE_PLAN_MISMATCH')
            if self.guard is not None:admission = self.guard.admission(request, self.step_counts)
            self.sequence.claim(request)  # Before ANY controller state mutation.
            from ..ros2_contract import ScenarioConflictRequest,ScenarioMovingRequest,ScenarioApproachRequest,ScenarioLocalRestartRequest
            from ..scenario_approach import ApproachConstraint
            if (type(request) is ScenarioApproachRequest)!=(type(self.core.conflict_constraint) is ApproachConstraint):
                raise ValueError('APPROACH_CORE_SCOPE_MISMATCH')
            from ..scenario_local_restart import LocalRestartConstraint
            if (type(request) is ScenarioLocalRestartRequest)!=(type(self.core.conflict_constraint) is LocalRestartConstraint):
                raise ValueError('LOCAL_CORE_SCOPE_MISMATCH')
            options={'conflicts':request.conflicts} if type(request) in (ScenarioConflictRequest,ScenarioMovingRequest,ScenarioApproachRequest,ScenarioLocalRestartRequest) else {}
            if type(request) is ScenarioLocalRestartRequest:options['local']=request.local
            if type(request) is ScenarioDrivingRequest:options['driving']=request.driving
            if type(request) in (ScenarioPedestrianRequest,ScenarioPedestrianLeadRequest,ScenarioPedestrianEndpointRequest,ScenarioPedestrianResumeRequest,ScenarioIntegratedRequest):options['pedestrian']=request.pedestrian
            if type(request) in (ScenarioPedestrianResumeRequest,ScenarioIntegratedRequest):options['clearance']=request.clearance
            if is_endpoint_request(request):options['endpoint']=request.endpoint
            if is_signal_request(request):options['signals']=request.signals
            if type(request) in (ScenarioTurnRequest,ScenarioPedestrianRequest,ScenarioPedestrianLeadRequest,ScenarioIntegratedRequest):options['turns']=request.turns
            if admission is None:
                self.step_counts[request.request_id] = 1
                command, detail = self.core.observe(request.estimate, request.selection, request.clock,**options)
            else:
                command, detail = self.core.observe(request.estimate, request.selection, request.clock,
                                                    admission=admission,**options)
                self.guard.check()
            if self.state != 'RUNNING':
                raise RuntimeError(self.reason or 'ENDPOINT_ABORTED_DURING_STEP')
            reply = scenario_reply_from_core(request, command, detail)
            result = encode_scenario_reply(reply, request)
            if hasattr(self.core.pedestrian_owner,'confirm_resume_end') and reply.valid:
                if self.one_shot_pending is not None:raise ValueError('F01_ONE_SHOT_UNCONFIRMED_PREVIOUS')
                self.one_shot_pending=(request,reply)
            if not reply.valid:
                self._abort(detail.get('reason') or 'INVALID_CORE_REPLY')
            return result
        except Exception as exc:
            self._abort(str(exc))
            raise
        finally:
            self._step_lock.release()

    def close(self):
        if self.guard is not None:self.guard.abort('ENDPOINT_CLOSED')
        self.state = 'CLOSED'
        return self.core.close(self.reason or 'WORKER_CLOSED')


class OfflineScenarioBackend:
    """Explicit offline_remote injection. Default/actual runtime never selects it.

No local Controller. Worker owns the endpoint; proposals are consumed once and
exceptions go to ProposalLoop's existing local brake/readback boundary.
"""
    offline_only = True

    def __init__(self, binding, transport, worker, *, monotonic=time.monotonic):
        if getattr(transport, 'offline_only', False) is not True:
            raise ValueError('ONLY_EXPLICIT_OFFLINE_TRANSPORT_ALLOWED')
        if worker.session_id != binding.session_id:
            raise ValueError('WORKER_SESSION_MISMATCH')
        self.binding, self.transport, self.worker = binding, transport, worker
        self.tracker = RequestTracker(binding, monotonic=monotonic)
        self.serial = 0
        self.ready = False
        self.closed = False

    @property
    def state(self):
        return self.tracker.state

    def start(self):
        try:
            self.worker.start()
            self.tracker.start()
        except Exception as exc:
            self.abort(str(exc))
            raise

    def abort(self, reason):
        self.ready = False
        self.tracker.abort(reason)

    def poll(self):
        try:
            now = self.tracker.poll()
            self.worker.check()
            return now
        except Exception as exc:
            self.abort(str(exc))
            raise

    def observe(self, estimate, selection, clock, *, conflicts=None):
        self.ready = False
        try:
            self.poll()
            if self.transport.receive_nowait() is not None:
                raise RuntimeError('LATE_OR_UNSOLICITED_REPLY')
            self.serial += 1
            request = ScenarioRequest(self.binding, 'request-' + str(self.serial), clock, estimate, selection)
            if conflicts is not None:
                from ..ros2_contract import with_conflicts
                request=with_conflicts(request,conflicts)
            wire = self.tracker.submit(request)
            if self.transport.send(wire) is not True:
                raise RuntimeError('REQUEST_PUBLISH_FAILED')
            # Bounded wait independent of /clock or the next SR tick. Contractual
            # nonblocking hooks + a finite poll cap also reject a frozen fake clock.
            for _ in range(202):
                self.poll()
                wire = self.transport.receive_nowait()
                if wire is not None:
                    self.tracker.receive(wire)
                    if self.transport.receive_nowait() is not None:
                        raise RuntimeError('DUPLICATE_REPLY')
                    self.poll()
                    reply = self.tracker.consume()
                    self.ready = True
                    return reply.command, dict(reply.detail)
                self.transport.wait(min(.005, max(0., WATCHDOG_S -
                    (self.tracker.last_wall - self.tracker.sent_wall))))
            raise RuntimeError('BOUNDED_WAIT_EXHAUSTED')
        except Exception as exc:
            self.abort(str(exc))
            raise

    def close(self, reason='SCENARIO_ENDED'):
        if self.closed:
            return self.cleanup
        self.closed = True
        self.ready = False
        self.tracker.close()  # Late replies can never authorize a command.
        errors = []
        try:
            self.transport.close()
        except Exception as exc:
            errors.append('TRANSPORT_CLOSE:' + str(exc))
        worker = self.worker.close()
        if worker['status'] not in ('PASS', 'NOT_CREATED_OR_NOT_OWNED'):
            errors.append('WORKER_' + worker['status'])
        self.cleanup = dict(state='CLOSED', reason=reason, errors=errors, worker=worker,
                            actuation_enabled=False, scenario_performance='NOT_EVALUATED')
        return self.cleanup
