"""Strict v1 wire codec; std_msgs/String transport, no ROS imports.

Coordinates retain the project's right-handed frame, metres/radians and
left-positive steering. No ENU/TF conversion or observation synthesis occurs.
"""
from dataclasses import fields, is_dataclass
from enum import Enum
import json
import types
from typing import get_args, get_origin, get_type_hints

from . import types as core
from .sensor_contract import SimulationClock

WIRE_TYPES = {c.__name__: c for c in (core.EgoState, core.WorldState,
    core.MotionTarget, core.ControlCommand, SimulationClock)}
SCHEMA = 'autonomy.thin.v1'
COORDINATES = 'project_right_handed_m_rad_left_positive_steer'


def _convert(value, annotation):
    origin, args = get_origin(annotation), get_args(annotation)
    if origin is types.UnionType:
        for item in args:
            try:
                return _convert(value, item)
            except (ValueError, TypeError):
                pass
        raise ValueError('union type mismatch')
    if annotation is type(None):
        if value is not None:
            raise ValueError('expected null')
        return None
    if origin is tuple:
        if type(value) is not list or args != (str, Ellipsis):
            raise ValueError('expected string array')
        return tuple(_convert(v, str) for v in value)
    if is_dataclass(annotation):
        if type(value) is not dict or set(value) != {f.name for f in fields(annotation)}:
            raise ValueError('missing or extra fields: '+annotation.__name__)
        hints = get_type_hints(annotation)
        return annotation(**{k: _convert(v, hints[k]) for k, v in value.items()})
    if isinstance(annotation, type) and issubclass(annotation, Enum):
        if type(value) is not str:
            raise ValueError('expected enum string')
        return annotation(value)
    if annotation is float:
        if not core.finite(value):
            raise ValueError('expected finite number')
    elif type(value) is not annotation:
        raise ValueError('scalar type mismatch')
    return value


def _plain(value):
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value):
        return {f.name: _plain(getattr(value, f.name)) for f in fields(value)}
    if isinstance(value, tuple):
        return [_plain(v) for v in value]
    return value


def _unique(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def encode(value, session, *, synthetic=False):
    kind = type(value).__name__
    if WIRE_TYPES.get(kind) is not type(value):
        raise ValueError('unsupported wire type')
    payload = _plain(value)
    _convert(payload, type(value))
    text = json.dumps(dict(schema=SCHEMA, coordinates=COORDINATES, session=session,
                           synthetic=synthetic, kind=kind, payload=payload), allow_nan=False)
    decode(text, type(value), session, synthetic=synthetic)
    return text


def decode(text, expected_type, session, *, synthetic=False):
    if type(session) is not str or not session or len(session) > 128:
        raise ValueError('explicit session required')
    if type(synthetic) is not bool or type(text) is not str or len(text) > 65536:
        raise ValueError('invalid envelope')
    try:
        env = json.loads(text, object_pairs_hook=_unique)
        if type(env) is not dict or set(env) != {'schema','coordinates','session','synthetic','kind','payload'}:
            raise ValueError('invalid envelope fields')
        if (env['schema'] != SCHEMA or env['coordinates'] != COORDINATES
                or env['session'] != session or type(env['synthetic']) is not bool
                or env['synthetic'] != synthetic or WIRE_TYPES.get(env['kind']) is not expected_type):
            raise ValueError('wire contract/session/mode mismatch')
        return _convert(env['payload'], expected_type)
    except (TypeError, KeyError, OverflowError, RecursionError) as exc:
        raise ValueError('malformed wire value') from exc
