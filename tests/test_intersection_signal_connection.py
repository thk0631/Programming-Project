"""Saved actual producer payload through the real R85 assembly/typed boundary."""
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace as NS
import json,unittest
from autonomy.adapters.scenario_sensors import BorrowedSensorLease
from autonomy.ros2_contract import _scenario_value
from autonomy.intersection_driving import DrivingObservation
from autonomy.m3_signal import SignalEstimate
from autonomy.m3_world import ObservationEvidence
from autonomy.sensor_contract import MeasurementOrigin
from autonomy.types import Signal

class SignalConnectionTests(unittest.TestCase):
    def setup_actual(self):
        data=json.loads((Path(__file__).parent/'fixtures/r85_first_signal_estimate.json').read_text())
        raw=data['observation'];estimate=raw['signal'];raw=dict(raw,signal=estimate['observation'])
        obs=_scenario_value(raw,DrivingObservation,wire=True)
        ev=_scenario_value(estimate['evidence'],ObservationEvidence,wire=True)
        wrapped=SignalEstimate(obs.signal,ev,estimate['reason'],tuple(map(tuple,estimate['color_counts'])))
        lease=BorrowedSensorLease.__new__(BorrowedSensorLease)
        lease.front=NS(restart_observation={'signal':wrapped})
        lease.driving_crossing=obs.crossing;lease.driving_objects=NS(bounds=obs.route_bounds)
        rgb=NS(sensor_id=obs.signal_origin.sensor_id,stamp=obs.signal_origin.stamp)
        return obs,wrapped,lease,rgb

    def test_saved_actual_wrapper_reproduces_failure_and_real_boundary_repairs(self):
        obs,wrapped,lease,rgb=self.setup_actual()
        with self.assertRaisesRegex(ValueError,'Python type mismatch: TrafficSignalObservation'):
            _scenario_value(replace(obs,signal=wrapped),DrivingObservation,wire=False)
        actual=lease._make_driving_observation(obs.path,rgb)
        self.assertEqual(obs,_scenario_value(actual,DrivingObservation,wire=False))
        self.assertEqual(Signal.RED,actual.signal.state)
        self.assertEqual(114669,actual.signal.stamp.frame)
        self.assertEqual(266.9669209420681,actual.signal.stamp.timestamp_s)
        self.assertFalse(actual.path.calibration_verified)  # never manufacture space
        self.assertEqual((('red',6),('yellow',0),('green',0)),wrapped.color_counts)

    def test_sensor_origin_mismatch_still_rejected(self):
        obs,wrapped,lease,rgb=self.setup_actual()
        rgb.sensor_id='foreign'
        with self.assertRaisesRegex(ValueError,'DRIVING_SIGNAL_ESTIMATE_ORIGIN'):
            lease._make_driving_observation(obs.path,rgb)

if __name__=='__main__':unittest.main()
