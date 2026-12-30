from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetVisionPositionEstimateRequest(_message.Message):
    __slots__ = ("vision_position_estimate",)
    VISION_POSITION_ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    vision_position_estimate: VisionPositionEstimate
    def __init__(
        self,
        vision_position_estimate: _Optional[
            _Union[VisionPositionEstimate, _Mapping]
        ] = ...,
    ) -> None: ...

class SetVisionPositionEstimateResponse(_message.Message):
    __slots__ = ("mocap_result",)
    MOCAP_RESULT_FIELD_NUMBER: _ClassVar[int]
    mocap_result: MocapResult
    def __init__(
        self, mocap_result: _Optional[_Union[MocapResult, _Mapping]] = ...
    ) -> None: ...

class SetVisionSpeedEstimateRequest(_message.Message):
    __slots__ = ("vision_speed_estimate",)
    VISION_SPEED_ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    vision_speed_estimate: VisionSpeedEstimate
    def __init__(
        self,
        vision_speed_estimate: _Optional[_Union[VisionSpeedEstimate, _Mapping]] = ...,
    ) -> None: ...

class SetVisionSpeedEstimateResponse(_message.Message):
    __slots__ = ("mocap_result",)
    MOCAP_RESULT_FIELD_NUMBER: _ClassVar[int]
    mocap_result: MocapResult
    def __init__(
        self, mocap_result: _Optional[_Union[MocapResult, _Mapping]] = ...
    ) -> None: ...

class SetAttitudePositionMocapRequest(_message.Message):
    __slots__ = ("attitude_position_mocap",)
    ATTITUDE_POSITION_MOCAP_FIELD_NUMBER: _ClassVar[int]
    attitude_position_mocap: AttitudePositionMocap
    def __init__(
        self,
        attitude_position_mocap: _Optional[
            _Union[AttitudePositionMocap, _Mapping]
        ] = ...,
    ) -> None: ...

class SetAttitudePositionMocapResponse(_message.Message):
    __slots__ = ("mocap_result",)
    MOCAP_RESULT_FIELD_NUMBER: _ClassVar[int]
    mocap_result: MocapResult
    def __init__(
        self, mocap_result: _Optional[_Union[MocapResult, _Mapping]] = ...
    ) -> None: ...

class SetOdometryRequest(_message.Message):
    __slots__ = ("odometry",)
    ODOMETRY_FIELD_NUMBER: _ClassVar[int]
    odometry: Odometry
    def __init__(
        self, odometry: _Optional[_Union[Odometry, _Mapping]] = ...
    ) -> None: ...

class SetOdometryResponse(_message.Message):
    __slots__ = ("mocap_result",)
    MOCAP_RESULT_FIELD_NUMBER: _ClassVar[int]
    mocap_result: MocapResult
    def __init__(
        self, mocap_result: _Optional[_Union[MocapResult, _Mapping]] = ...
    ) -> None: ...

class PositionBody(_message.Message):
    __slots__ = ("x_m", "y_m", "z_m")
    X_M_FIELD_NUMBER: _ClassVar[int]
    Y_M_FIELD_NUMBER: _ClassVar[int]
    Z_M_FIELD_NUMBER: _ClassVar[int]
    x_m: float
    y_m: float
    z_m: float
    def __init__(
        self,
        x_m: _Optional[float] = ...,
        y_m: _Optional[float] = ...,
        z_m: _Optional[float] = ...,
    ) -> None: ...

class AngleBody(_message.Message):
    __slots__ = ("roll_rad", "pitch_rad", "yaw_rad")
    ROLL_RAD_FIELD_NUMBER: _ClassVar[int]
    PITCH_RAD_FIELD_NUMBER: _ClassVar[int]
    YAW_RAD_FIELD_NUMBER: _ClassVar[int]
    roll_rad: float
    pitch_rad: float
    yaw_rad: float
    def __init__(
        self,
        roll_rad: _Optional[float] = ...,
        pitch_rad: _Optional[float] = ...,
        yaw_rad: _Optional[float] = ...,
    ) -> None: ...

class SpeedBody(_message.Message):
    __slots__ = ("x_m_s", "y_m_s", "z_m_s")
    X_M_S_FIELD_NUMBER: _ClassVar[int]
    Y_M_S_FIELD_NUMBER: _ClassVar[int]
    Z_M_S_FIELD_NUMBER: _ClassVar[int]
    x_m_s: float
    y_m_s: float
    z_m_s: float
    def __init__(
        self,
        x_m_s: _Optional[float] = ...,
        y_m_s: _Optional[float] = ...,
        z_m_s: _Optional[float] = ...,
    ) -> None: ...

class SpeedNed(_message.Message):
    __slots__ = ("north_m_s", "east_m_s", "down_m_s")
    NORTH_M_S_FIELD_NUMBER: _ClassVar[int]
    EAST_M_S_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_S_FIELD_NUMBER: _ClassVar[int]
    north_m_s: float
    east_m_s: float
    down_m_s: float
    def __init__(
        self,
        north_m_s: _Optional[float] = ...,
        east_m_s: _Optional[float] = ...,
        down_m_s: _Optional[float] = ...,
    ) -> None: ...

class AngularVelocityBody(_message.Message):
    __slots__ = ("roll_rad_s", "pitch_rad_s", "yaw_rad_s")
    ROLL_RAD_S_FIELD_NUMBER: _ClassVar[int]
    PITCH_RAD_S_FIELD_NUMBER: _ClassVar[int]
    YAW_RAD_S_FIELD_NUMBER: _ClassVar[int]
    roll_rad_s: float
    pitch_rad_s: float
    yaw_rad_s: float
    def __init__(
        self,
        roll_rad_s: _Optional[float] = ...,
        pitch_rad_s: _Optional[float] = ...,
        yaw_rad_s: _Optional[float] = ...,
    ) -> None: ...

class Covariance(_message.Message):
    __slots__ = ("covariance_matrix",)
    COVARIANCE_MATRIX_FIELD_NUMBER: _ClassVar[int]
    covariance_matrix: _containers.RepeatedScalarFieldContainer[float]
    def __init__(
        self, covariance_matrix: _Optional[_Iterable[float]] = ...
    ) -> None: ...

class Quaternion(_message.Message):
    __slots__ = ("w", "x", "y", "z")
    W_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    w: float
    x: float
    y: float
    z: float
    def __init__(
        self,
        w: _Optional[float] = ...,
        x: _Optional[float] = ...,
        y: _Optional[float] = ...,
        z: _Optional[float] = ...,
    ) -> None: ...

class VisionPositionEstimate(_message.Message):
    __slots__ = (
        "time_usec",
        "position_body",
        "angle_body",
        "pose_covariance",
        "reset_counter",
    )
    TIME_USEC_FIELD_NUMBER: _ClassVar[int]
    POSITION_BODY_FIELD_NUMBER: _ClassVar[int]
    ANGLE_BODY_FIELD_NUMBER: _ClassVar[int]
    POSE_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    RESET_COUNTER_FIELD_NUMBER: _ClassVar[int]
    time_usec: int
    position_body: PositionBody
    angle_body: AngleBody
    pose_covariance: Covariance
    reset_counter: int
    def __init__(
        self,
        time_usec: _Optional[int] = ...,
        position_body: _Optional[_Union[PositionBody, _Mapping]] = ...,
        angle_body: _Optional[_Union[AngleBody, _Mapping]] = ...,
        pose_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
        reset_counter: _Optional[int] = ...,
    ) -> None: ...

class VisionSpeedEstimate(_message.Message):
    __slots__ = ("time_usec", "speed_ned", "speed_covariance", "reset_counter")
    TIME_USEC_FIELD_NUMBER: _ClassVar[int]
    SPEED_NED_FIELD_NUMBER: _ClassVar[int]
    SPEED_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    RESET_COUNTER_FIELD_NUMBER: _ClassVar[int]
    time_usec: int
    speed_ned: SpeedNed
    speed_covariance: Covariance
    reset_counter: int
    def __init__(
        self,
        time_usec: _Optional[int] = ...,
        speed_ned: _Optional[_Union[SpeedNed, _Mapping]] = ...,
        speed_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
        reset_counter: _Optional[int] = ...,
    ) -> None: ...

class AttitudePositionMocap(_message.Message):
    __slots__ = ("time_usec", "q", "position_body", "pose_covariance")
    TIME_USEC_FIELD_NUMBER: _ClassVar[int]
    Q_FIELD_NUMBER: _ClassVar[int]
    POSITION_BODY_FIELD_NUMBER: _ClassVar[int]
    POSE_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    time_usec: int
    q: Quaternion
    position_body: PositionBody
    pose_covariance: Covariance
    def __init__(
        self,
        time_usec: _Optional[int] = ...,
        q: _Optional[_Union[Quaternion, _Mapping]] = ...,
        position_body: _Optional[_Union[PositionBody, _Mapping]] = ...,
        pose_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
    ) -> None: ...

class Odometry(_message.Message):
    __slots__ = (
        "time_usec",
        "frame_id",
        "position_body",
        "q",
        "speed_body",
        "angular_velocity_body",
        "pose_covariance",
        "velocity_covariance",
        "reset_counter",
        "estimator_type",
        "quality_percent",
    )
    class MavFrame(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MAV_FRAME_MOCAP_NED: _ClassVar[Odometry.MavFrame]
        MAV_FRAME_LOCAL_FRD: _ClassVar[Odometry.MavFrame]

    MAV_FRAME_MOCAP_NED: Odometry.MavFrame
    MAV_FRAME_LOCAL_FRD: Odometry.MavFrame
    class MavEstimatorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MAV_ESTIMATOR_TYPE_UNKNOWN: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_NAIVE: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_VISION: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_VIO: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_GPS: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_GPS_INS: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_MOCAP: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_LIDAR: _ClassVar[Odometry.MavEstimatorType]
        MAV_ESTIMATOR_TYPE_AUTOPILOT: _ClassVar[Odometry.MavEstimatorType]

    MAV_ESTIMATOR_TYPE_UNKNOWN: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_NAIVE: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_VISION: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_VIO: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_GPS: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_GPS_INS: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_MOCAP: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_LIDAR: Odometry.MavEstimatorType
    MAV_ESTIMATOR_TYPE_AUTOPILOT: Odometry.MavEstimatorType
    TIME_USEC_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    POSITION_BODY_FIELD_NUMBER: _ClassVar[int]
    Q_FIELD_NUMBER: _ClassVar[int]
    SPEED_BODY_FIELD_NUMBER: _ClassVar[int]
    ANGULAR_VELOCITY_BODY_FIELD_NUMBER: _ClassVar[int]
    POSE_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    RESET_COUNTER_FIELD_NUMBER: _ClassVar[int]
    ESTIMATOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    QUALITY_PERCENT_FIELD_NUMBER: _ClassVar[int]
    time_usec: int
    frame_id: Odometry.MavFrame
    position_body: PositionBody
    q: Quaternion
    speed_body: SpeedBody
    angular_velocity_body: AngularVelocityBody
    pose_covariance: Covariance
    velocity_covariance: Covariance
    reset_counter: int
    estimator_type: Odometry.MavEstimatorType
    quality_percent: int
    def __init__(
        self,
        time_usec: _Optional[int] = ...,
        frame_id: _Optional[_Union[Odometry.MavFrame, str]] = ...,
        position_body: _Optional[_Union[PositionBody, _Mapping]] = ...,
        q: _Optional[_Union[Quaternion, _Mapping]] = ...,
        speed_body: _Optional[_Union[SpeedBody, _Mapping]] = ...,
        angular_velocity_body: _Optional[_Union[AngularVelocityBody, _Mapping]] = ...,
        pose_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
        velocity_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
        reset_counter: _Optional[int] = ...,
        estimator_type: _Optional[_Union[Odometry.MavEstimatorType, str]] = ...,
        quality_percent: _Optional[int] = ...,
    ) -> None: ...

class MocapResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[MocapResult.Result]
        RESULT_SUCCESS: _ClassVar[MocapResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[MocapResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[MocapResult.Result]
        RESULT_INVALID_REQUEST_DATA: _ClassVar[MocapResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[MocapResult.Result]

    RESULT_UNKNOWN: MocapResult.Result
    RESULT_SUCCESS: MocapResult.Result
    RESULT_NO_SYSTEM: MocapResult.Result
    RESULT_CONNECTION_ERROR: MocapResult.Result
    RESULT_INVALID_REQUEST_DATA: MocapResult.Result
    RESULT_UNSUPPORTED: MocapResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: MocapResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[MocapResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
