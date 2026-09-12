"""M0 명시적 미구현. 가짜 연결이나 제어 성공을 반환하지 않는다."""

from ..types import ControlCommand, EgoState, LeadVehicleObservation, TrafficSignalObservation


class CarlaAdapter:
    def connect(self, host: str = "localhost", port: int = 2000, timeout_s: float = 5.0) -> None:
        raise NotImplementedError("M0: CARLA connection is not implemented; no server contacted")

    def read_ego(self) -> EgoState:
        raise NotImplementedError("M0: ego state unavailable")

    def read_observations(self) -> tuple[LeadVehicleObservation, TrafficSignalObservation]:
        raise NotImplementedError("M0: ground truth observations unavailable")

    def apply_control(self, command: ControlCommand) -> None:
        raise NotImplementedError("M0: no vehicle control sent")

    def close(self) -> None:
        raise NotImplementedError("M0: simulator lifecycle is not implemented")
