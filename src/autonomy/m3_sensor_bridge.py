"""Thin duck-typed measurement extractor. No CARLA import or callback-side IO."""
from .m3_raw import FrontRgbPacket, FrontRadarPacket, RadarDetection, raw_packet_error
from .sensor_contract import SimulationClock
from .types import Source, Stamp


class BridgeError(ValueError):
    pass


def extract_packet(kind, measurement, config, arrival_ns, *, max_image_bytes, max_detections):
    """Only measurement values are read; never SensorData.transform or world/GT.

    Called after admission reserves payload credit. The synthetic clock below is
    only a bound for B1 structural validation, NOT a published simulation clock.
    The consumer separately waits for and validates the real published clock.
    """
    try:
        stamp = Stamp(Source.SENSOR, measurement.timestamp, measurement.frame, True)
        if type(arrival_ns) is not int or arrival_ns < 0:
            raise BridgeError('INVALID_ARRIVAL_CLOCK')
        if kind == 'rgb':
            width, height = measurement.width, measurement.height
            if type(width) is not int or type(height) is not int or (width, height) != (config.spec.width, config.spec.height):
                raise BridgeError('INVALID_RGB_METADATA')
            raw = measurement.raw_data
            if not isinstance(raw, (bytes, bytearray, memoryview)):
                raise BridgeError('INVALID_IMAGE_PAYLOAD')
            view = memoryview(raw)
            if view.nbytes != width * height * 4 or view.nbytes > max_image_bytes:
                raise BridgeError('INVALID_IMAGE_PAYLOAD')
            packet = FrontRgbPacket(config.sensor_id, config.reference, stamp, arrival_ns / 1e9,
                width, height, measurement.fov, 'BGRA8', payload=view.tobytes())
        elif kind == 'radar':
            # len check first, then a bounded iteration (do not trust the iterator).
            if len(measurement) > max_detections:
                raise BridgeError('RADAR_DETECTION_LIMIT')
            detections = []
            for point in measurement:
                if len(detections) >= max_detections:
                    raise BridgeError('RADAR_DETECTION_LIMIT')
                detections.append(RadarDetection(point.depth, point.azimuth, point.altitude, point.velocity))
            packet = FrontRadarPacket(config.sensor_id, config.reference, stamp, arrival_ns / 1e9, tuple(detections))
        else:
            raise BridgeError('INVALID_SENSOR_KIND')
        error = raw_packet_error(packet, config, SimulationClock(stamp.timestamp_s, stamp.frame),
                                 max_image_bytes=max_image_bytes, max_radar_detections=max_detections)
        if error:
            raise BridgeError(error)
        return packet
    except BridgeError:
        raise
    except Exception as exc:
        raise BridgeError('MALFORMED_MEASUREMENT') from exc


class FrontCallbackBridge:
    """Bind identity from sealed config, not from a measurement's claimed actor ID."""
    def __init__(self, session, kind, config):
        self.session, self.kind, self.config = session, kind, config

    def __call__(self, measurement):
        return self.session.receive(self.kind, measurement, sensor_id=self.config.sensor_id,
                                    config_reference=self.config.reference)
