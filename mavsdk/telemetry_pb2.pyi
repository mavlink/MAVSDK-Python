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

class BatteryFunction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BATTERY_FUNCTION_UNKNOWN: _ClassVar[BatteryFunction]
    BATTERY_FUNCTION_ALL: _ClassVar[BatteryFunction]
    BATTERY_FUNCTION_PROPULSION: _ClassVar[BatteryFunction]
    BATTERY_FUNCTION_AVIONICS: _ClassVar[BatteryFunction]
    BATTERY_FUNCTION_PAYLOAD: _ClassVar[BatteryFunction]

class FlightMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FLIGHT_MODE_UNKNOWN: _ClassVar[FlightMode]
    FLIGHT_MODE_READY: _ClassVar[FlightMode]
    FLIGHT_MODE_TAKEOFF: _ClassVar[FlightMode]
    FLIGHT_MODE_HOLD: _ClassVar[FlightMode]
    FLIGHT_MODE_MISSION: _ClassVar[FlightMode]
    FLIGHT_MODE_RETURN_TO_LAUNCH: _ClassVar[FlightMode]
    FLIGHT_MODE_LAND: _ClassVar[FlightMode]
    FLIGHT_MODE_OFFBOARD: _ClassVar[FlightMode]
    FLIGHT_MODE_FOLLOW_ME: _ClassVar[FlightMode]
    FLIGHT_MODE_MANUAL: _ClassVar[FlightMode]
    FLIGHT_MODE_ALTCTL: _ClassVar[FlightMode]
    FLIGHT_MODE_POSCTL: _ClassVar[FlightMode]
    FLIGHT_MODE_ACRO: _ClassVar[FlightMode]
    FLIGHT_MODE_STABILIZED: _ClassVar[FlightMode]
    FLIGHT_MODE_RATTITUDE: _ClassVar[FlightMode]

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

class VtolState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VTOL_STATE_UNDEFINED: _ClassVar[VtolState]
    VTOL_STATE_TRANSITION_TO_FW: _ClassVar[VtolState]
    VTOL_STATE_TRANSITION_TO_MC: _ClassVar[VtolState]
    VTOL_STATE_MC: _ClassVar[VtolState]
    VTOL_STATE_FW: _ClassVar[VtolState]

FIX_TYPE_NO_GPS: FixType
FIX_TYPE_NO_FIX: FixType
FIX_TYPE_FIX_2D: FixType
FIX_TYPE_FIX_3D: FixType
FIX_TYPE_FIX_DGPS: FixType
FIX_TYPE_RTK_FLOAT: FixType
FIX_TYPE_RTK_FIXED: FixType
BATTERY_FUNCTION_UNKNOWN: BatteryFunction
BATTERY_FUNCTION_ALL: BatteryFunction
BATTERY_FUNCTION_PROPULSION: BatteryFunction
BATTERY_FUNCTION_AVIONICS: BatteryFunction
BATTERY_FUNCTION_PAYLOAD: BatteryFunction
FLIGHT_MODE_UNKNOWN: FlightMode
FLIGHT_MODE_READY: FlightMode
FLIGHT_MODE_TAKEOFF: FlightMode
FLIGHT_MODE_HOLD: FlightMode
FLIGHT_MODE_MISSION: FlightMode
FLIGHT_MODE_RETURN_TO_LAUNCH: FlightMode
FLIGHT_MODE_LAND: FlightMode
FLIGHT_MODE_OFFBOARD: FlightMode
FLIGHT_MODE_FOLLOW_ME: FlightMode
FLIGHT_MODE_MANUAL: FlightMode
FLIGHT_MODE_ALTCTL: FlightMode
FLIGHT_MODE_POSCTL: FlightMode
FLIGHT_MODE_ACRO: FlightMode
FLIGHT_MODE_STABILIZED: FlightMode
FLIGHT_MODE_RATTITUDE: FlightMode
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
VTOL_STATE_UNDEFINED: VtolState
VTOL_STATE_TRANSITION_TO_FW: VtolState
VTOL_STATE_TRANSITION_TO_MC: VtolState
VTOL_STATE_MC: VtolState
VTOL_STATE_FW: VtolState

class SubscribePositionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PositionResponse(_message.Message):
    __slots__ = ("position",)
    POSITION_FIELD_NUMBER: _ClassVar[int]
    position: Position
    def __init__(
        self, position: _Optional[_Union[Position, _Mapping]] = ...
    ) -> None: ...

class SubscribeHomeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HomeResponse(_message.Message):
    __slots__ = ("home",)
    HOME_FIELD_NUMBER: _ClassVar[int]
    home: HomePosition
    def __init__(
        self, home: _Optional[_Union[HomePosition, _Mapping]] = ...
    ) -> None: ...

class SubscribeInAirRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class InAirResponse(_message.Message):
    __slots__ = ("is_in_air",)
    IS_IN_AIR_FIELD_NUMBER: _ClassVar[int]
    is_in_air: bool
    def __init__(self, is_in_air: bool = ...) -> None: ...

class SubscribeLandedStateRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LandedStateResponse(_message.Message):
    __slots__ = ("landed_state",)
    LANDED_STATE_FIELD_NUMBER: _ClassVar[int]
    landed_state: LandedState
    def __init__(
        self, landed_state: _Optional[_Union[LandedState, str]] = ...
    ) -> None: ...

class SubscribeArmedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ArmedResponse(_message.Message):
    __slots__ = ("is_armed",)
    IS_ARMED_FIELD_NUMBER: _ClassVar[int]
    is_armed: bool
    def __init__(self, is_armed: bool = ...) -> None: ...

class SubscribeVtolStateRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VtolStateResponse(_message.Message):
    __slots__ = ("vtol_state",)
    VTOL_STATE_FIELD_NUMBER: _ClassVar[int]
    vtol_state: VtolState
    def __init__(self, vtol_state: _Optional[_Union[VtolState, str]] = ...) -> None: ...

class SubscribeAttitudeQuaternionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AttitudeQuaternionResponse(_message.Message):
    __slots__ = ("attitude_quaternion",)
    ATTITUDE_QUATERNION_FIELD_NUMBER: _ClassVar[int]
    attitude_quaternion: Quaternion
    def __init__(
        self, attitude_quaternion: _Optional[_Union[Quaternion, _Mapping]] = ...
    ) -> None: ...

class SubscribeAttitudeEulerRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AttitudeEulerResponse(_message.Message):
    __slots__ = ("attitude_euler",)
    ATTITUDE_EULER_FIELD_NUMBER: _ClassVar[int]
    attitude_euler: EulerAngle
    def __init__(
        self, attitude_euler: _Optional[_Union[EulerAngle, _Mapping]] = ...
    ) -> None: ...

class SubscribeAttitudeAngularVelocityBodyRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AttitudeAngularVelocityBodyResponse(_message.Message):
    __slots__ = ("attitude_angular_velocity_body",)
    ATTITUDE_ANGULAR_VELOCITY_BODY_FIELD_NUMBER: _ClassVar[int]
    attitude_angular_velocity_body: AngularVelocityBody
    def __init__(
        self,
        attitude_angular_velocity_body: _Optional[
            _Union[AngularVelocityBody, _Mapping]
        ] = ...,
    ) -> None: ...

class SubscribeVelocityNedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VelocityNedResponse(_message.Message):
    __slots__ = ("velocity_ned",)
    VELOCITY_NED_FIELD_NUMBER: _ClassVar[int]
    velocity_ned: VelocityNed
    def __init__(
        self, velocity_ned: _Optional[_Union[VelocityNed, _Mapping]] = ...
    ) -> None: ...

class SubscribeGpsInfoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GpsInfoResponse(_message.Message):
    __slots__ = ("gps_info",)
    GPS_INFO_FIELD_NUMBER: _ClassVar[int]
    gps_info: GpsInfo
    def __init__(
        self, gps_info: _Optional[_Union[GpsInfo, _Mapping]] = ...
    ) -> None: ...

class SubscribeRawGpsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RawGpsResponse(_message.Message):
    __slots__ = ("raw_gps",)
    RAW_GPS_FIELD_NUMBER: _ClassVar[int]
    raw_gps: RawGps
    def __init__(self, raw_gps: _Optional[_Union[RawGps, _Mapping]] = ...) -> None: ...

class SubscribeBatteryRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BatteryResponse(_message.Message):
    __slots__ = ("battery",)
    BATTERY_FIELD_NUMBER: _ClassVar[int]
    battery: Battery
    def __init__(self, battery: _Optional[_Union[Battery, _Mapping]] = ...) -> None: ...

class SubscribeFlightModeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FlightModeResponse(_message.Message):
    __slots__ = ("flight_mode",)
    FLIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    flight_mode: FlightMode
    def __init__(
        self, flight_mode: _Optional[_Union[FlightMode, str]] = ...
    ) -> None: ...

class SubscribeHealthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HealthResponse(_message.Message):
    __slots__ = ("health",)
    HEALTH_FIELD_NUMBER: _ClassVar[int]
    health: Health
    def __init__(self, health: _Optional[_Union[Health, _Mapping]] = ...) -> None: ...

class SubscribeRcStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RcStatusResponse(_message.Message):
    __slots__ = ("rc_status",)
    RC_STATUS_FIELD_NUMBER: _ClassVar[int]
    rc_status: RcStatus
    def __init__(
        self, rc_status: _Optional[_Union[RcStatus, _Mapping]] = ...
    ) -> None: ...

class SubscribeStatusTextRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StatusTextResponse(_message.Message):
    __slots__ = ("status_text",)
    STATUS_TEXT_FIELD_NUMBER: _ClassVar[int]
    status_text: StatusText
    def __init__(
        self, status_text: _Optional[_Union[StatusText, _Mapping]] = ...
    ) -> None: ...

class SubscribeActuatorControlTargetRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ActuatorControlTargetResponse(_message.Message):
    __slots__ = ("actuator_control_target",)
    ACTUATOR_CONTROL_TARGET_FIELD_NUMBER: _ClassVar[int]
    actuator_control_target: ActuatorControlTarget
    def __init__(
        self,
        actuator_control_target: _Optional[
            _Union[ActuatorControlTarget, _Mapping]
        ] = ...,
    ) -> None: ...

class SubscribeActuatorOutputStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ActuatorOutputStatusResponse(_message.Message):
    __slots__ = ("actuator_output_status",)
    ACTUATOR_OUTPUT_STATUS_FIELD_NUMBER: _ClassVar[int]
    actuator_output_status: ActuatorOutputStatus
    def __init__(
        self,
        actuator_output_status: _Optional[_Union[ActuatorOutputStatus, _Mapping]] = ...,
    ) -> None: ...

class SubscribeOdometryRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OdometryResponse(_message.Message):
    __slots__ = ("odometry",)
    ODOMETRY_FIELD_NUMBER: _ClassVar[int]
    odometry: Odometry
    def __init__(
        self, odometry: _Optional[_Union[Odometry, _Mapping]] = ...
    ) -> None: ...

class SubscribePositionVelocityNedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PositionVelocityNedResponse(_message.Message):
    __slots__ = ("position_velocity_ned",)
    POSITION_VELOCITY_NED_FIELD_NUMBER: _ClassVar[int]
    position_velocity_ned: PositionVelocityNed
    def __init__(
        self,
        position_velocity_ned: _Optional[_Union[PositionVelocityNed, _Mapping]] = ...,
    ) -> None: ...

class SubscribeGroundTruthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GroundTruthResponse(_message.Message):
    __slots__ = ("ground_truth",)
    GROUND_TRUTH_FIELD_NUMBER: _ClassVar[int]
    ground_truth: GroundTruth
    def __init__(
        self, ground_truth: _Optional[_Union[GroundTruth, _Mapping]] = ...
    ) -> None: ...

class SubscribeFixedwingMetricsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FixedwingMetricsResponse(_message.Message):
    __slots__ = ("fixedwing_metrics",)
    FIXEDWING_METRICS_FIELD_NUMBER: _ClassVar[int]
    fixedwing_metrics: FixedwingMetrics
    def __init__(
        self, fixedwing_metrics: _Optional[_Union[FixedwingMetrics, _Mapping]] = ...
    ) -> None: ...

class SubscribeImuRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ImuResponse(_message.Message):
    __slots__ = ("imu",)
    IMU_FIELD_NUMBER: _ClassVar[int]
    imu: Imu
    def __init__(self, imu: _Optional[_Union[Imu, _Mapping]] = ...) -> None: ...

class SubscribeScaledImuRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ScaledImuResponse(_message.Message):
    __slots__ = ("imu",)
    IMU_FIELD_NUMBER: _ClassVar[int]
    imu: Imu
    def __init__(self, imu: _Optional[_Union[Imu, _Mapping]] = ...) -> None: ...

class SubscribeRawImuRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RawImuResponse(_message.Message):
    __slots__ = ("imu",)
    IMU_FIELD_NUMBER: _ClassVar[int]
    imu: Imu
    def __init__(self, imu: _Optional[_Union[Imu, _Mapping]] = ...) -> None: ...

class SubscribeHealthAllOkRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HealthAllOkResponse(_message.Message):
    __slots__ = ("is_health_all_ok",)
    IS_HEALTH_ALL_OK_FIELD_NUMBER: _ClassVar[int]
    is_health_all_ok: bool
    def __init__(self, is_health_all_ok: bool = ...) -> None: ...

class SubscribeUnixEpochTimeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UnixEpochTimeResponse(_message.Message):
    __slots__ = ("time_us",)
    TIME_US_FIELD_NUMBER: _ClassVar[int]
    time_us: int
    def __init__(self, time_us: _Optional[int] = ...) -> None: ...

class SubscribeDistanceSensorRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DistanceSensorResponse(_message.Message):
    __slots__ = ("distance_sensor",)
    DISTANCE_SENSOR_FIELD_NUMBER: _ClassVar[int]
    distance_sensor: DistanceSensor
    def __init__(
        self, distance_sensor: _Optional[_Union[DistanceSensor, _Mapping]] = ...
    ) -> None: ...

class SubscribeScaledPressureRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ScaledPressureResponse(_message.Message):
    __slots__ = ("scaled_pressure",)
    SCALED_PRESSURE_FIELD_NUMBER: _ClassVar[int]
    scaled_pressure: ScaledPressure
    def __init__(
        self, scaled_pressure: _Optional[_Union[ScaledPressure, _Mapping]] = ...
    ) -> None: ...

class SubscribeHeadingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HeadingResponse(_message.Message):
    __slots__ = ("heading_deg",)
    HEADING_DEG_FIELD_NUMBER: _ClassVar[int]
    heading_deg: Heading
    def __init__(
        self, heading_deg: _Optional[_Union[Heading, _Mapping]] = ...
    ) -> None: ...

class SubscribeAltitudeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AltitudeResponse(_message.Message):
    __slots__ = ("altitude",)
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    altitude: Altitude
    def __init__(
        self, altitude: _Optional[_Union[Altitude, _Mapping]] = ...
    ) -> None: ...

class SubscribeWindRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class WindResponse(_message.Message):
    __slots__ = ("wind",)
    WIND_FIELD_NUMBER: _ClassVar[int]
    wind: Wind
    def __init__(self, wind: _Optional[_Union[Wind, _Mapping]] = ...) -> None: ...

class SetRatePositionRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRatePositionResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateHomeRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateHomeResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateInAirRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateInAirResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateLandedStateRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateLandedStateResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateVtolStateRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateVtolStateResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateAttitudeEulerRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateAttitudeEulerResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateAttitudeQuaternionRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateAttitudeQuaternionResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateAttitudeAngularVelocityBodyRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateAttitudeAngularVelocityBodyResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateVelocityNedRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateVelocityNedResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateGpsInfoRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateGpsInfoResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateRawGpsRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateRawGpsResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateBatteryRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateBatteryResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateRcStatusRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateRcStatusResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateActuatorControlTargetRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateActuatorControlTargetResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateActuatorOutputStatusRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateActuatorOutputStatusResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateOdometryRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateOdometryResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRatePositionVelocityNedRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRatePositionVelocityNedResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateGroundTruthRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateGroundTruthResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateFixedwingMetricsRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateFixedwingMetricsResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateImuRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateImuResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateScaledImuRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateScaledImuResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateRawImuRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateRawImuResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateUnixEpochTimeRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateUnixEpochTimeResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateDistanceSensorRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateDistanceSensorResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class GetGpsGlobalOriginRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetGpsGlobalOriginResponse(_message.Message):
    __slots__ = ("telemetry_result", "gps_global_origin")
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    GPS_GLOBAL_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    gps_global_origin: GpsGlobalOrigin
    def __init__(
        self,
        telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...,
        gps_global_origin: _Optional[_Union[GpsGlobalOrigin, _Mapping]] = ...,
    ) -> None: ...

class SetRateAltitudeRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateAltitudeResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
    ) -> None: ...

class SetRateHealthRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateHealthResponse(_message.Message):
    __slots__ = ("telemetry_result",)
    TELEMETRY_RESULT_FIELD_NUMBER: _ClassVar[int]
    telemetry_result: TelemetryResult
    def __init__(
        self, telemetry_result: _Optional[_Union[TelemetryResult, _Mapping]] = ...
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

class HomePosition(_message.Message):
    __slots__ = (
        "timestamp_us",
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
        "relative_altitude_m",
        "local_north_m",
        "local_east_m",
        "local_down_m",
        "q",
        "approach_north_m",
        "approach_east_m",
        "approach_down_m",
    )
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    RELATIVE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    LOCAL_NORTH_M_FIELD_NUMBER: _ClassVar[int]
    LOCAL_EAST_M_FIELD_NUMBER: _ClassVar[int]
    LOCAL_DOWN_M_FIELD_NUMBER: _ClassVar[int]
    Q_FIELD_NUMBER: _ClassVar[int]
    APPROACH_NORTH_M_FIELD_NUMBER: _ClassVar[int]
    APPROACH_EAST_M_FIELD_NUMBER: _ClassVar[int]
    APPROACH_DOWN_M_FIELD_NUMBER: _ClassVar[int]
    timestamp_us: int
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    relative_altitude_m: float
    local_north_m: float
    local_east_m: float
    local_down_m: float
    q: Quaternion
    approach_north_m: float
    approach_east_m: float
    approach_down_m: float
    def __init__(
        self,
        timestamp_us: _Optional[int] = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        relative_altitude_m: _Optional[float] = ...,
        local_north_m: _Optional[float] = ...,
        local_east_m: _Optional[float] = ...,
        local_down_m: _Optional[float] = ...,
        q: _Optional[_Union[Quaternion, _Mapping]] = ...,
        approach_north_m: _Optional[float] = ...,
        approach_east_m: _Optional[float] = ...,
        approach_down_m: _Optional[float] = ...,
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
    __slots__ = (
        "id",
        "temperature_degc",
        "voltage_v",
        "current_battery_a",
        "capacity_consumed_ah",
        "remaining_percent",
        "time_remaining_s",
        "battery_function",
    )
    ID_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_DEGC_FIELD_NUMBER: _ClassVar[int]
    VOLTAGE_V_FIELD_NUMBER: _ClassVar[int]
    CURRENT_BATTERY_A_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_CONSUMED_AH_FIELD_NUMBER: _ClassVar[int]
    REMAINING_PERCENT_FIELD_NUMBER: _ClassVar[int]
    TIME_REMAINING_S_FIELD_NUMBER: _ClassVar[int]
    BATTERY_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    id: int
    temperature_degc: float
    voltage_v: float
    current_battery_a: float
    capacity_consumed_ah: float
    remaining_percent: float
    time_remaining_s: float
    battery_function: BatteryFunction
    def __init__(
        self,
        id: _Optional[int] = ...,
        temperature_degc: _Optional[float] = ...,
        voltage_v: _Optional[float] = ...,
        current_battery_a: _Optional[float] = ...,
        capacity_consumed_ah: _Optional[float] = ...,
        remaining_percent: _Optional[float] = ...,
        time_remaining_s: _Optional[float] = ...,
        battery_function: _Optional[_Union[BatteryFunction, str]] = ...,
    ) -> None: ...

class Health(_message.Message):
    __slots__ = (
        "is_gyrometer_calibration_ok",
        "is_accelerometer_calibration_ok",
        "is_magnetometer_calibration_ok",
        "is_local_position_ok",
        "is_global_position_ok",
        "is_home_position_ok",
        "is_armable",
    )
    IS_GYROMETER_CALIBRATION_OK_FIELD_NUMBER: _ClassVar[int]
    IS_ACCELEROMETER_CALIBRATION_OK_FIELD_NUMBER: _ClassVar[int]
    IS_MAGNETOMETER_CALIBRATION_OK_FIELD_NUMBER: _ClassVar[int]
    IS_LOCAL_POSITION_OK_FIELD_NUMBER: _ClassVar[int]
    IS_GLOBAL_POSITION_OK_FIELD_NUMBER: _ClassVar[int]
    IS_HOME_POSITION_OK_FIELD_NUMBER: _ClassVar[int]
    IS_ARMABLE_FIELD_NUMBER: _ClassVar[int]
    is_gyrometer_calibration_ok: bool
    is_accelerometer_calibration_ok: bool
    is_magnetometer_calibration_ok: bool
    is_local_position_ok: bool
    is_global_position_ok: bool
    is_home_position_ok: bool
    is_armable: bool
    def __init__(
        self,
        is_gyrometer_calibration_ok: bool = ...,
        is_accelerometer_calibration_ok: bool = ...,
        is_magnetometer_calibration_ok: bool = ...,
        is_local_position_ok: bool = ...,
        is_global_position_ok: bool = ...,
        is_home_position_ok: bool = ...,
        is_armable: bool = ...,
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
    __slots__ = (
        "minimum_distance_m",
        "maximum_distance_m",
        "current_distance_m",
        "orientation",
    )
    MINIMUM_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    CURRENT_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    minimum_distance_m: float
    maximum_distance_m: float
    current_distance_m: float
    orientation: EulerAngle
    def __init__(
        self,
        minimum_distance_m: _Optional[float] = ...,
        maximum_distance_m: _Optional[float] = ...,
        current_distance_m: _Optional[float] = ...,
        orientation: _Optional[_Union[EulerAngle, _Mapping]] = ...,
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

class GpsGlobalOrigin(_message.Message):
    __slots__ = ("latitude_deg", "longitude_deg", "altitude_m")
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    altitude_m: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        altitude_m: _Optional[float] = ...,
    ) -> None: ...

class Altitude(_message.Message):
    __slots__ = (
        "altitude_monotonic_m",
        "altitude_amsl_m",
        "altitude_local_m",
        "altitude_relative_m",
        "altitude_terrain_m",
        "bottom_clearance_m",
        "timestamp_us",
    )
    ALTITUDE_MONOTONIC_M_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_AMSL_M_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_LOCAL_M_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_RELATIVE_M_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_TERRAIN_M_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_CLEARANCE_M_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    altitude_monotonic_m: float
    altitude_amsl_m: float
    altitude_local_m: float
    altitude_relative_m: float
    altitude_terrain_m: float
    bottom_clearance_m: float
    timestamp_us: int
    def __init__(
        self,
        altitude_monotonic_m: _Optional[float] = ...,
        altitude_amsl_m: _Optional[float] = ...,
        altitude_local_m: _Optional[float] = ...,
        altitude_relative_m: _Optional[float] = ...,
        altitude_terrain_m: _Optional[float] = ...,
        bottom_clearance_m: _Optional[float] = ...,
        timestamp_us: _Optional[int] = ...,
    ) -> None: ...

class Wind(_message.Message):
    __slots__ = (
        "wind_x_ned_m_s",
        "wind_y_ned_m_s",
        "wind_z_ned_m_s",
        "horizontal_variability_stddev_m_s",
        "vertical_variability_stddev_m_s",
        "wind_altitude_msl_m",
        "horizontal_wind_speed_accuracy_m_s",
        "vertical_wind_speed_accuracy_m_s",
    )
    WIND_X_NED_M_S_FIELD_NUMBER: _ClassVar[int]
    WIND_Y_NED_M_S_FIELD_NUMBER: _ClassVar[int]
    WIND_Z_NED_M_S_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_VARIABILITY_STDDEV_M_S_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_VARIABILITY_STDDEV_M_S_FIELD_NUMBER: _ClassVar[int]
    WIND_ALTITUDE_MSL_M_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_WIND_SPEED_ACCURACY_M_S_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_WIND_SPEED_ACCURACY_M_S_FIELD_NUMBER: _ClassVar[int]
    wind_x_ned_m_s: float
    wind_y_ned_m_s: float
    wind_z_ned_m_s: float
    horizontal_variability_stddev_m_s: float
    vertical_variability_stddev_m_s: float
    wind_altitude_msl_m: float
    horizontal_wind_speed_accuracy_m_s: float
    vertical_wind_speed_accuracy_m_s: float
    def __init__(
        self,
        wind_x_ned_m_s: _Optional[float] = ...,
        wind_y_ned_m_s: _Optional[float] = ...,
        wind_z_ned_m_s: _Optional[float] = ...,
        horizontal_variability_stddev_m_s: _Optional[float] = ...,
        vertical_variability_stddev_m_s: _Optional[float] = ...,
        wind_altitude_msl_m: _Optional[float] = ...,
        horizontal_wind_speed_accuracy_m_s: _Optional[float] = ...,
        vertical_wind_speed_accuracy_m_s: _Optional[float] = ...,
    ) -> None: ...

class TelemetryResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[TelemetryResult.Result]
        RESULT_SUCCESS: _ClassVar[TelemetryResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[TelemetryResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[TelemetryResult.Result]
        RESULT_BUSY: _ClassVar[TelemetryResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[TelemetryResult.Result]
        RESULT_TIMEOUT: _ClassVar[TelemetryResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[TelemetryResult.Result]

    RESULT_UNKNOWN: TelemetryResult.Result
    RESULT_SUCCESS: TelemetryResult.Result
    RESULT_NO_SYSTEM: TelemetryResult.Result
    RESULT_CONNECTION_ERROR: TelemetryResult.Result
    RESULT_BUSY: TelemetryResult.Result
    RESULT_COMMAND_DENIED: TelemetryResult.Result
    RESULT_TIMEOUT: TelemetryResult.Result
    RESULT_UNSUPPORTED: TelemetryResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: TelemetryResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[TelemetryResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
