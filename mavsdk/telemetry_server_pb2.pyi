from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FixType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FIX_TYPE_NO_GPS: _ClassVar[FixType]
    FIX_TYPE_NO_FIX: _ClassVar[FixType]
    FIX_TYPE_FIX_2D: _ClassVar[FixType]
    FIX_TYPE_FIX_3D: _ClassVar[FixType]
    FIX_TYPE_FIX_DGPS: _ClassVar[FixType]
    FIX_TYPE_RTK_FLOAT: _ClassVar[FixType]
    FIX_TYPE_RTK_FIXED: _ClassVar[FixType]

class VtolState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VTOL_STATE_UNDEFINED: _ClassVar[VtolState]
    VTOL_STATE_TRANSITION_TO_FW: _ClassVar[VtolState]
    VTOL_STATE_TRANSITION_TO_MC: _ClassVar[VtolState]
    VTOL_STATE_MC: _ClassVar[VtolState]
    VTOL_STATE_FW: _ClassVar[VtolState]

class StatusTextType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STATUS_TEXT_TYPE_DEBUG: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_INFO: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_NOTICE: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_WARNING: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_ERROR: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_CRITICAL: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_ALERT: _ClassVar[StatusTextType]
    STATUS_TEXT_TYPE_EMERGENCY: _ClassVar[StatusTextType]

class LandedState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LANDED_STATE_UNKNOWN: _ClassVar[LandedState]
    LANDED_STATE_ON_GROUND: _ClassVar[LandedState]
    LANDED_STATE_IN_AIR: _ClassVar[LandedState]
    LANDED_STATE_TAKING_OFF: _ClassVar[LandedState]
    LANDED_STATE_LANDING: _ClassVar[LandedState]

FIX_TYPE_NO_GPS: FixType
FIX_TYPE_NO_FIX: FixType
FIX_TYPE_FIX_2D: FixType
FIX_TYPE_FIX_3D: FixType
FIX_TYPE_FIX_DGPS: FixType
FIX_TYPE_RTK_FLOAT: FixType
FIX_TYPE_RTK_FIXED: FixType
VTOL_STATE_UNDEFINED: VtolState
VTOL_STATE_TRANSITION_TO_FW: VtolState
VTOL_STATE_TRANSITION_TO_MC: VtolState
VTOL_STATE_MC: VtolState
VTOL_STATE_FW: VtolState
STATUS_TEXT_TYPE_DEBUG: StatusTextType
STATUS_TEXT_TYPE_INFO: StatusTextType
STATUS_TEXT_TYPE_NOTICE: StatusTextType
STATUS_TEXT_TYPE_WARNING: StatusTextType
STATUS_TEXT_TYPE_ERROR: StatusTextType
STATUS_TEXT_TYPE_CRITICAL: StatusTextType
STATUS_TEXT_TYPE_ALERT: StatusTextType
STATUS_TEXT_TYPE_EMERGENCY: StatusTextType
LANDED_STATE_UNKNOWN: LandedState
LANDED_STATE_ON_GROUND: LandedState
LANDED_STATE_IN_AIR: LandedState
LANDED_STATE_TAKING_OFF: LandedState
LANDED_STATE_LANDING: LandedState

class PublishPositionRequest(_message.Message):
    __slots__ = ("position", "velocity_ned", "heading")
    POSITION_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_NED_FIELD_NUMBER: _ClassVar[int]
    HEADING_FIELD_NUMBER: _ClassVar[int]
    position: Position
    velocity_ned: VelocityNed
    heading: Heading
    def __init__(
        self,
        position: _Optional[_Union[Position, _Mapping]] = ...,
        velocity_ned: _Optional[_Union[VelocityNed, _Mapping]] = ...,
        heading: _Optional[_Union[Heading, _Mapping]] = ...,
    ) -> None: ...

class PublishHomeRequest(_message.Message):
    __slots__ = ("home",)
    HOME_FIELD_NUMBER: _ClassVar[int]
    home: Position
    def __init__(self, home: _Optional[_Union[Position, _Mapping]] = ...) -> None: ...

class PublishSysStatusRequest(_message.Message):
    __slots__ = (
        "battery",
        "rc_receiver_status",
        "gyro_status",
        "accel_status",
        "mag_status",
        "gps_status",
    )
    BATTERY_FIELD_NUMBER: _ClassVar[int]
    RC_RECEIVER_STATUS_FIELD_NUMBER: _ClassVar[int]
    GYRO_STATUS_FIELD_NUMBER: _ClassVar[int]
    ACCEL_STATUS_FIELD_NUMBER: _ClassVar[int]
    MAG_STATUS_FIELD_NUMBER: _ClassVar[int]
    GPS_STATUS_FIELD_NUMBER: _ClassVar[int]
    battery: Battery
    rc_receiver_status: bool
    gyro_status: bool
    accel_status: bool
    mag_status: bool
    gps_status: bool
    def __init__(
        self,
        battery: _Optional[_Union[Battery, _Mapping]] = ...,
        rc_receiver_status: bool = ...,
        gyro_status: bool = ...,
        accel_status: bool = ...,
        mag_status: bool = ...,
        gps_status: bool = ...,
    ) -> None: ...

class PublishExtendedSysStateRequest(_message.Message):
    __slots__ = ("vtol_state", "landed_state")
    VTOL_STATE_FIELD_NUMBER: _ClassVar[int]
    LANDED_STATE_FIELD_NUMBER: _ClassVar[int]
    vtol_state: VtolState
    landed_state: LandedState
    def __init__(
        self,
        vtol_state: _Optional[_Union[VtolState, str]] = ...,
        landed_state: _Optional[_Union[LandedState, str]] = ...,
    ) -> None: ...

class PublishInAirRequest(_message.Message):
    __slots__ = ("is_in_air",)
    IS_IN_AIR_FIELD_NUMBER: _ClassVar[int]
    is_in_air: bool
    def __init__(self, is_in_air: bool = ...) -> None: ...

class PublishLandedStateRequest(_message.Message):
    __slots__ = ("landed_state",)
    LANDED_STATE_FIELD_NUMBER: _ClassVar[int]
    landed_state: LandedState
    def __init__(
        self, landed_state: _Optional[_Union[LandedState, str]] = ...
    ) -> None: ...

class PublishRawGpsRequest(_message.Message):
    __slots__ = ("raw_gps", "gps_info")
    RAW_GPS_FIELD_NUMBER: _ClassVar[int]
    GPS_INFO_FIELD_NUMBER: _ClassVar[int]
    raw_gps: RawGps
    gps_info: GpsInfo
    def __init__(
        self,
        raw_gps: _Optional[_Union[RawGps, _Mapping]] = ...,
        gps_info: _Optional[_Union[GpsInfo, _Mapping]] = ...,
    ) -> None: ...

class PublishBatteryRequest(_message.Message):
    __slots__ = ("battery",)
    BATTERY_FIELD_NUMBER: _ClassVar[int]
    battery: Battery
    def __init__(self, battery: _Optional[_Union[Battery, _Mapping]] = ...) -> None: ...

class PublishRcStatusRequest(_message.Message):
    __slots__ = ("rc_status",)
    RC_STATUS_FIELD_NUMBER: _ClassVar[int]
    rc_status: RcStatus
    def __init__(
        self, rc_status: _Optional[_Union[RcStatus, _Mapping]] = ...
    ) -> None: ...

class PublishStatusTextRequest(_message.Message):
    __slots__ = ("status_text",)
    STATUS_TEXT_FIELD_NUMBER: _ClassVar[int]
    status_text: StatusText
    def __init__(
        self, status_text: _Optional[_Union[StatusText, _Mapping]] = ...
    ) -> None: ...

class PublishOdometryRequest(_message.Message):
    __slots__ = ("odometry",)
    ODOMETRY_FIELD_NUMBER: _ClassVar[int]
    odometry: Odometry
    def __init__(
        self, odometry: _Optional[_Union[Odometry, _Mapping]] = ...
    ) -> None: ...

class PublishPositionVelocityNedRequest(_message.Message):
    __slots__ = ("position_velocity_ned",)
    POSITION_VELOCITY_NED_FIELD_NUMBER: _ClassVar[int]
    position_velocity_ned: PositionVelocityNed
    def __init__(
        self,
        position_velocity_ned: _Optional[_Union[PositionVelocityNed, _Mapping]] = ...,
    ) -> None: ...

class PublishGroundTruthRequest(_message.Message):
    __slots__ = ("ground_truth",)
    GROUND_TRUTH_FIELD_NUMBER: _ClassVar[int]
    ground_truth: GroundTruth
    def __init__(
        self, ground_truth: _Optional[_Union[GroundTruth, _Mapping]] = ...
    ) -> None: ...

class PublishImuRequest(_message.Message):
    __slots__ = ("imu",)
    IMU_FIELD_NUMBER: _ClassVar[int]
    imu: Imu
    def __init__(self, imu: _Optional[_Union[Imu, _Mapping]] = ...) -> None: ...

class PublishScaledImuRequest(_message.Message):
    __slots__ = ("imu",)
    IMU_FIELD_NUMBER: _ClassVar[int]
    imu: Imu
    def __init__(self, imu: _Optional[_Union[Imu, _Mapping]] = ...) -> None: ...

class PublishRawImuRequest(_message.Message):
    __slots__ = ("imu",)
    IMU_FIELD_NUMBER: _ClassVar[int]
    imu: Imu
    def __init__(self, imu: _Optional[_Union[Imu, _Mapping]] = ...) -> None: ...

class PublishUnixEpochTimeRequest(_message.Message):
    __slots__ = ("time_us",)
    TIME_US_FIELD_NUMBER: _ClassVar[int]
    time_us: int
    def __init__(self, time_us: _Optional[int] = ...) -> None: ...

class PublishDistanceSensorRequest(_message.Message):
    __slots__ = ("distance_sensor",)
    DISTANCE_SENSOR_FIELD_NUMBER: _ClassVar[int]
    distance_sensor: DistanceSensor
    def __init__(
        self, distance_sensor: _Optional[_Union[DistanceSensor, _Mapping]] = ...
    ) -> None: ...

class PublishAttitudeRequest(_message.Message):
    __slots__ = ("angle", "angular_velocity")
    ANGLE_FIELD_NUMBER: _ClassVar[int]
    ANGULAR_VELOCITY_FIELD_NUMBER: _ClassVar[int]
    angle: EulerAngle
    angular_velocity: AngularVelocityBody
    def __init__(
        self,
        angle: _Optional[_Union[EulerAngle, _Mapping]] = ...,
        angular_velocity: _Optional[_Union[AngularVelocityBody, _Mapping]] = ...,
    ) -> None: ...

class PublishVisualFlightRulesHudRequest(_message.Message):
    __slots__ = ("fixed_wing_metrics",)
    FIXED_WING_METRICS_FIELD_NUMBER: _ClassVar[int]
    fixed_wing_metrics: FixedwingMetrics
    def __init__(
        self, fixed_wing_metrics: _Optional[_Union[FixedwingMetrics, _Mapping]] = ...
    ) -> None: ...

class PublishPositionResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishHomeResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishSysStatusResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishExtendedSysStateResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishRawGpsResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishBatteryResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishStatusTextResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishOdometryResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishPositionVelocityNedResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishGroundTruthResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishImuResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishScaledImuResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishRawImuResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishUnixEpochTimeResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishDistanceSensorResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishAttitudeResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class PublishVisualFlightRulesHudResponse(_message.Message):
    __slots__ = ("telemetry_server_result",)
    TELEMETRY_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_server_result: TelemetryServerResult
    def __init__(
        self,
        telemetry_server_result: _Optional[
            _Union[TelemetryServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class Position(_message.Message):
    __slots__ = (
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
        "relative_altitude_m",
    )
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    RELATIVE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    relative_altitude_m: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        relative_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class Heading(_message.Message):
    __slots__ = ("heading_deg",)
    HEADING_DEG_FIELD_NUMBER: _ClassVar[int]
    heading_deg: float
    def __init__(self, heading_deg: _Optional[float] = ...) -> None: ...

class Quaternion(_message.Message):
    __slots__ = ("w", "x", "y", "z", "timestamp_us")
    W_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    w: float
    x: float
    y: float
    z: float
    timestamp_us: int
    def __init__(
        self,
        w: _Optional[float] = ...,
        x: _Optional[float] = ...,
        y: _Optional[float] = ...,
        z: _Optional[float] = ...,
        timestamp_us: _Optional[int] = ...,
    ) -> None: ...

class EulerAngle(_message.Message):
    __slots__ = ("roll_deg", "pitch_deg", "yaw_deg", "timestamp_us")
    ROLL_DEG_FIELD_NUMBER: _ClassVar[int]
    PITCH_DEG_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    roll_deg: float
    pitch_deg: float
    yaw_deg: float
    timestamp_us: int
    def __init__(
        self,
        roll_deg: _Optional[float] = ...,
        pitch_deg: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
        timestamp_us: _Optional[int] = ...,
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

class GpsInfo(_message.Message):
    __slots__ = ("num_satellites", "fix_type")
    NUM_SATELLITES_FIELD_NUMBER: _ClassVar[int]
    FIX_TYPE_FIELD_NUMBER: _ClassVar[int]
    num_satellites: int
    fix_type: FixType
    def __init__(
        self,
        num_satellites: _Optional[int] = ...,
        fix_type: _Optional[_Union[FixType, str]] = ...,
    ) -> None: ...

class RawGps(_message.Message):
    __slots__ = (
        "timestamp_us",
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
        "hdop",
        "vdop",
        "velocity_m_s",
        "cog_deg",
        "altitude_ellipsoid_m",
        "horizontal_uncertainty_m",
        "vertical_uncertainty_m",
        "velocity_uncertainty_m_s",
        "heading_uncertainty_deg",
        "yaw_deg",
    )
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    HDOP_FIELD_NUMBER: _ClassVar[int]
    VDOP_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_M_S_FIELD_NUMBER: _ClassVar[int]
    COG_DEG_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_ELLIPSOID_M_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_UNCERTAINTY_M_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_UNCERTAINTY_M_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_UNCERTAINTY_M_S_FIELD_NUMBER: _ClassVar[int]
    HEADING_UNCERTAINTY_DEG_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    timestamp_us: int
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    hdop: float
    vdop: float
    velocity_m_s: float
    cog_deg: float
    altitude_ellipsoid_m: float
    horizontal_uncertainty_m: float
    vertical_uncertainty_m: float
    velocity_uncertainty_m_s: float
    heading_uncertainty_deg: float
    yaw_deg: float
    def __init__(
        self,
        timestamp_us: _Optional[int] = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        hdop: _Optional[float] = ...,
        vdop: _Optional[float] = ...,
        velocity_m_s: _Optional[float] = ...,
        cog_deg: _Optional[float] = ...,
        altitude_ellipsoid_m: _Optional[float] = ...,
        horizontal_uncertainty_m: _Optional[float] = ...,
        vertical_uncertainty_m: _Optional[float] = ...,
        velocity_uncertainty_m_s: _Optional[float] = ...,
        heading_uncertainty_deg: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
    ) -> None: ...

class Battery(_message.Message):
    __slots__ = ("voltage_v", "remaining_percent")
    VOLTAGE_V_FIELD_NUMBER: _ClassVar[int]
    REMAINING_PERCENT_FIELD_NUMBER: _ClassVar[int]
    voltage_v: float
    remaining_percent: float
    def __init__(
        self,
        voltage_v: _Optional[float] = ...,
        remaining_percent: _Optional[float] = ...,
    ) -> None: ...

class RcStatus(_message.Message):
    __slots__ = ("was_available_once", "is_available", "signal_strength_percent")
    WAS_AVAILABLE_ONCE_FIELD_NUMBER: _ClassVar[int]
    IS_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_STRENGTH_PERCENT_FIELD_NUMBER: _ClassVar[int]
    was_available_once: bool
    is_available: bool
    signal_strength_percent: float
    def __init__(
        self,
        was_available_once: bool = ...,
        is_available: bool = ...,
        signal_strength_percent: _Optional[float] = ...,
    ) -> None: ...

class StatusText(_message.Message):
    __slots__ = ("type", "text")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    type: StatusTextType
    text: str
    def __init__(
        self,
        type: _Optional[_Union[StatusTextType, str]] = ...,
        text: _Optional[str] = ...,
    ) -> None: ...

class ActuatorControlTarget(_message.Message):
    __slots__ = ("group", "controls")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    CONTROLS_FIELD_NUMBER: _ClassVar[int]
    group: int
    controls: _containers.RepeatedScalarFieldContainer[float]
    def __init__(
        self, group: _Optional[int] = ..., controls: _Optional[_Iterable[float]] = ...
    ) -> None: ...

class ActuatorOutputStatus(_message.Message):
    __slots__ = ("active", "actuator")
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    ACTUATOR_FIELD_NUMBER: _ClassVar[int]
    active: int
    actuator: _containers.RepeatedScalarFieldContainer[float]
    def __init__(
        self, active: _Optional[int] = ..., actuator: _Optional[_Iterable[float]] = ...
    ) -> None: ...

class Covariance(_message.Message):
    __slots__ = ("covariance_matrix",)
    COVARIANCE_MATRIX_FIELD_NUMBER: _ClassVar[int]
    covariance_matrix: _containers.RepeatedScalarFieldContainer[float]
    def __init__(
        self, covariance_matrix: _Optional[_Iterable[float]] = ...
    ) -> None: ...

class VelocityBody(_message.Message):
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

class Odometry(_message.Message):
    __slots__ = (
        "time_usec",
        "frame_id",
        "child_frame_id",
        "position_body",
        "q",
        "velocity_body",
        "angular_velocity_body",
        "pose_covariance",
        "velocity_covariance",
    )
    class MavFrame(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MAV_FRAME_UNDEF: _ClassVar[Odometry.MavFrame]
        MAV_FRAME_BODY_NED: _ClassVar[Odometry.MavFrame]
        MAV_FRAME_VISION_NED: _ClassVar[Odometry.MavFrame]
        MAV_FRAME_ESTIM_NED: _ClassVar[Odometry.MavFrame]

    MAV_FRAME_UNDEF: Odometry.MavFrame
    MAV_FRAME_BODY_NED: Odometry.MavFrame
    MAV_FRAME_VISION_NED: Odometry.MavFrame
    MAV_FRAME_ESTIM_NED: Odometry.MavFrame
    TIME_USEC_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    CHILD_FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    POSITION_BODY_FIELD_NUMBER: _ClassVar[int]
    Q_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_BODY_FIELD_NUMBER: _ClassVar[int]
    ANGULAR_VELOCITY_BODY_FIELD_NUMBER: _ClassVar[int]
    POSE_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_COVARIANCE_FIELD_NUMBER: _ClassVar[int]
    time_usec: int
    frame_id: Odometry.MavFrame
    child_frame_id: Odometry.MavFrame
    position_body: PositionBody
    q: Quaternion
    velocity_body: VelocityBody
    angular_velocity_body: AngularVelocityBody
    pose_covariance: Covariance
    velocity_covariance: Covariance
    def __init__(
        self,
        time_usec: _Optional[int] = ...,
        frame_id: _Optional[_Union[Odometry.MavFrame, str]] = ...,
        child_frame_id: _Optional[_Union[Odometry.MavFrame, str]] = ...,
        position_body: _Optional[_Union[PositionBody, _Mapping]] = ...,
        q: _Optional[_Union[Quaternion, _Mapping]] = ...,
        velocity_body: _Optional[_Union[VelocityBody, _Mapping]] = ...,
        angular_velocity_body: _Optional[_Union[AngularVelocityBody, _Mapping]] = ...,
        pose_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
        velocity_covariance: _Optional[_Union[Covariance, _Mapping]] = ...,
    ) -> None: ...

class DistanceSensor(_message.Message):
    __slots__ = ("minimum_distance_m", "maximum_distance_m", "current_distance_m")
    MINIMUM_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    CURRENT_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    minimum_distance_m: float
    maximum_distance_m: float
    current_distance_m: float
    def __init__(
        self,
        minimum_distance_m: _Optional[float] = ...,
        maximum_distance_m: _Optional[float] = ...,
        current_distance_m: _Optional[float] = ...,
    ) -> None: ...

class ScaledPressure(_message.Message):
    __slots__ = (
        "timestamp_us",
        "absolute_pressure_hpa",
        "differential_pressure_hpa",
        "temperature_deg",
        "differential_pressure_temperature_deg",
    )
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_PRESSURE_HPA_FIELD_NUMBER: _ClassVar[int]
    DIFFERENTIAL_PRESSURE_HPA_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_DEG_FIELD_NUMBER: _ClassVar[int]
    DIFFERENTIAL_PRESSURE_TEMPERATURE_DEG_FIELD_NUMBER: _ClassVar[int]
    timestamp_us: int
    absolute_pressure_hpa: float
    differential_pressure_hpa: float
    temperature_deg: float
    differential_pressure_temperature_deg: float
    def __init__(
        self,
        timestamp_us: _Optional[int] = ...,
        absolute_pressure_hpa: _Optional[float] = ...,
        differential_pressure_hpa: _Optional[float] = ...,
        temperature_deg: _Optional[float] = ...,
        differential_pressure_temperature_deg: _Optional[float] = ...,
    ) -> None: ...

class PositionNed(_message.Message):
    __slots__ = ("north_m", "east_m", "down_m")
    NORTH_M_FIELD_NUMBER: _ClassVar[int]
    EAST_M_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_FIELD_NUMBER: _ClassVar[int]
    north_m: float
    east_m: float
    down_m: float
    def __init__(
        self,
        north_m: _Optional[float] = ...,
        east_m: _Optional[float] = ...,
        down_m: _Optional[float] = ...,
    ) -> None: ...

class VelocityNed(_message.Message):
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

class PositionVelocityNed(_message.Message):
    __slots__ = ("position", "velocity")
    POSITION_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_FIELD_NUMBER: _ClassVar[int]
    position: PositionNed
    velocity: VelocityNed
    def __init__(
        self,
        position: _Optional[_Union[PositionNed, _Mapping]] = ...,
        velocity: _Optional[_Union[VelocityNed, _Mapping]] = ...,
    ) -> None: ...

class GroundTruth(_message.Message):
    __slots__ = ("latitude_deg", "longitude_deg", "absolute_altitude_m", "timestamp_us")
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    timestamp_us: int
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        timestamp_us: _Optional[int] = ...,
    ) -> None: ...

class FixedwingMetrics(_message.Message):
    __slots__ = (
        "airspeed_m_s",
        "throttle_percentage",
        "climb_rate_m_s",
        "groundspeed_m_s",
        "heading_deg",
        "absolute_altitude_m",
    )
    AIRSPEED_M_S_FIELD_NUMBER: _ClassVar[int]
    THROTTLE_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    CLIMB_RATE_M_S_FIELD_NUMBER: _ClassVar[int]
    GROUNDSPEED_M_S_FIELD_NUMBER: _ClassVar[int]
    HEADING_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    airspeed_m_s: float
    throttle_percentage: float
    climb_rate_m_s: float
    groundspeed_m_s: float
    heading_deg: float
    absolute_altitude_m: float
    def __init__(
        self,
        airspeed_m_s: _Optional[float] = ...,
        throttle_percentage: _Optional[float] = ...,
        climb_rate_m_s: _Optional[float] = ...,
        groundspeed_m_s: _Optional[float] = ...,
        heading_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class AccelerationFrd(_message.Message):
    __slots__ = ("forward_m_s2", "right_m_s2", "down_m_s2")
    FORWARD_M_S2_FIELD_NUMBER: _ClassVar[int]
    RIGHT_M_S2_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_S2_FIELD_NUMBER: _ClassVar[int]
    forward_m_s2: float
    right_m_s2: float
    down_m_s2: float
    def __init__(
        self,
        forward_m_s2: _Optional[float] = ...,
        right_m_s2: _Optional[float] = ...,
        down_m_s2: _Optional[float] = ...,
    ) -> None: ...

class AngularVelocityFrd(_message.Message):
    __slots__ = ("forward_rad_s", "right_rad_s", "down_rad_s")
    FORWARD_RAD_S_FIELD_NUMBER: _ClassVar[int]
    RIGHT_RAD_S_FIELD_NUMBER: _ClassVar[int]
    DOWN_RAD_S_FIELD_NUMBER: _ClassVar[int]
    forward_rad_s: float
    right_rad_s: float
    down_rad_s: float
    def __init__(
        self,
        forward_rad_s: _Optional[float] = ...,
        right_rad_s: _Optional[float] = ...,
        down_rad_s: _Optional[float] = ...,
    ) -> None: ...

class MagneticFieldFrd(_message.Message):
    __slots__ = ("forward_gauss", "right_gauss", "down_gauss")
    FORWARD_GAUSS_FIELD_NUMBER: _ClassVar[int]
    RIGHT_GAUSS_FIELD_NUMBER: _ClassVar[int]
    DOWN_GAUSS_FIELD_NUMBER: _ClassVar[int]
    forward_gauss: float
    right_gauss: float
    down_gauss: float
    def __init__(
        self,
        forward_gauss: _Optional[float] = ...,
        right_gauss: _Optional[float] = ...,
        down_gauss: _Optional[float] = ...,
    ) -> None: ...

class Imu(_message.Message):
    __slots__ = (
        "acceleration_frd",
        "angular_velocity_frd",
        "magnetic_field_frd",
        "temperature_degc",
        "timestamp_us",
    )
    ACCELERATION_FRD_FIELD_NUMBER: _ClassVar[int]
    ANGULAR_VELOCITY_FRD_FIELD_NUMBER: _ClassVar[int]
    MAGNETIC_FIELD_FRD_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_DEGC_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    acceleration_frd: AccelerationFrd
    angular_velocity_frd: AngularVelocityFrd
    magnetic_field_frd: MagneticFieldFrd
    temperature_degc: float
    timestamp_us: int
    def __init__(
        self,
        acceleration_frd: _Optional[_Union[AccelerationFrd, _Mapping]] = ...,
        angular_velocity_frd: _Optional[_Union[AngularVelocityFrd, _Mapping]] = ...,
        magnetic_field_frd: _Optional[_Union[MagneticFieldFrd, _Mapping]] = ...,
        temperature_degc: _Optional[float] = ...,
        timestamp_us: _Optional[int] = ...,
    ) -> None: ...

class TelemetryServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[TelemetryServerResult.Result]
        RESULT_SUCCESS: _ClassVar[TelemetryServerResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[TelemetryServerResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[TelemetryServerResult.Result]
        RESULT_BUSY: _ClassVar[TelemetryServerResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[TelemetryServerResult.Result]
        RESULT_TIMEOUT: _ClassVar[TelemetryServerResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[TelemetryServerResult.Result]

    RESULT_UNKNOWN: TelemetryServerResult.Result
    RESULT_SUCCESS: TelemetryServerResult.Result
    RESULT_NO_SYSTEM: TelemetryServerResult.Result
    RESULT_CONNECTION_ERROR: TelemetryServerResult.Result
    RESULT_BUSY: TelemetryServerResult.Result
    RESULT_COMMAND_DENIED: TelemetryServerResult.Result
    RESULT_TIMEOUT: TelemetryServerResult.Result
    RESULT_UNSUPPORTED: TelemetryServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: TelemetryServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[TelemetryServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
