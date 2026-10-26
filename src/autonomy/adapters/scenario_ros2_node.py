"""Optional ROS2 Humble factory; no rclpy import or startup on module import."""
from types import SimpleNamespace
import hashlib
import json
from pathlib import Path

from .scenario_dds import ScenarioRosIO, ScenarioDdsCore
from .scenario_bridge import load_stationary_lead_bridge


def create_scenario_io(binding, role, guard, *, context=None, use_sim_time=False, _test_api=None):
    """Caller owns an initialized rclpy Context. Test API is explicitly offline.

No ROS interface package beyond installed std_msgs is required. No actuator
topics, CARLA objects or use of general ThinCore. Namespace is session-bound.
"""
    api=_test_api
    if api is None:
        from rclpy.node import Node
        from rclpy.executors import SingleThreadedExecutor
        from rclpy.parameter import Parameter
        from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy, HistoryPolicy
        from std_msgs.msg import String
        api=SimpleNamespace(Node=Node,SingleThreadedExecutor=SingleThreadedExecutor,
            Parameter=Parameter,QoSProfile=QoSProfile,ReliabilityPolicy=ReliabilityPolicy,
            DurabilityPolicy=DurabilityPolicy,HistoryPolicy=HistoryPolicy,String=String)
    return ScenarioRosIO(binding,role,guard,api=api,context=context,use_sim_time=use_sim_time,
                         api_double=_test_api is not None)


def load_scenario_dds_core(root, binding, io, *, requested_speed_mps):
    """Bind the existing exact Scenario config/geometry; no ThinCore defaults."""
    root=Path(root)
    files={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
           ('config/scenarios/m4_town02_stationary_lead.json','config/m1_route.json')}
    payload=dict(files=files,requested_speed_mps=requested_speed_mps)
    digest=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    if binding.core_config_sha256!=digest:raise ValueError('SCENARIO_CORE_CONFIG_HASH_MISMATCH')
    return ScenarioDdsCore(binding,load_stationary_lead_bridge(root,requested_speed_mps=requested_speed_mps),io)
