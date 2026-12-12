from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StartRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class StopRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class IsActiveRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class IsActiveResponse(_message.Message):
    __slots__ = ("is_active",)
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    is_active: bool
    def __init__(self, is_active: bool = ...) -> None: ...

class SetAttitudeRequest(_message.Message):
    __slots__ = ("attitude",)
    ATTITUDE_FIELD_NUMBER: _ClassVar[int]
    attitude: Attitude
    def __init__(
        self, attitude: _Optional[_Union[Attitude, _Mapping]] = ...
    ) -> None: ...

class SetAttitudeResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetActuatorControlRequest(_message.Message):
    __slots__ = ("actuator_control",)
    ACTUATOR_CONTROL_FIELD_NUMBER: _ClassVar[int]
    actuator_control: ActuatorControl
    def __init__(
        self, actuator_control: _Optional[_Union[ActuatorControl, _Mapping]] = ...
    ) -> None: ...

class SetActuatorControlResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetAttitudeRateRequest(_message.Message):
    __slots__ = ("attitude_rate",)
    ATTITUDE_RATE_FIELD_NUMBER: _ClassVar[int]
    attitude_rate: AttitudeRate
    def __init__(
        self, attitude_rate: _Optional[_Union[AttitudeRate, _Mapping]] = ...
    ) -> None: ...

class SetAttitudeRateResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetPositionNedRequest(_message.Message):
    __slots__ = ("position_ned_yaw",)
    POSITION_NED_YAW_FIELD_NUMBER: _ClassVar[int]
    position_ned_yaw: PositionNedYaw
    def __init__(
        self, position_ned_yaw: _Optional[_Union[PositionNedYaw, _Mapping]] = ...
    ) -> None: ...

class SetPositionNedResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetPositionGlobalRequest(_message.Message):
    __slots__ = ("position_global_yaw",)
    POSITION_GLOBAL_YAW_FIELD_NUMBER: _ClassVar[int]
    position_global_yaw: PositionGlobalYaw
    def __init__(
        self, position_global_yaw: _Optional[_Union[PositionGlobalYaw, _Mapping]] = ...
    ) -> None: ...

class SetPositionGlobalResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetVelocityBodyRequest(_message.Message):
    __slots__ = ("velocity_body_yawspeed",)
    VELOCITY_BODY_YAWSPEED_FIELD_NUMBER: _ClassVar[int]
    velocity_body_yawspeed: VelocityBodyYawspeed
    def __init__(
        self,
        velocity_body_yawspeed: _Optional[_Union[VelocityBodyYawspeed, _Mapping]] = ...,
    ) -> None: ...

class SetVelocityBodyResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetVelocityNedRequest(_message.Message):
    __slots__ = ("velocity_ned_yaw",)
    VELOCITY_NED_YAW_FIELD_NUMBER: _ClassVar[int]
    velocity_ned_yaw: VelocityNedYaw
    def __init__(
        self, velocity_ned_yaw: _Optional[_Union[VelocityNedYaw, _Mapping]] = ...
    ) -> None: ...

class SetVelocityNedResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetPositionVelocityNedRequest(_message.Message):
    __slots__ = ("position_ned_yaw", "velocity_ned_yaw")
    POSITION_NED_YAW_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_NED_YAW_FIELD_NUMBER: _ClassVar[int]
    position_ned_yaw: PositionNedYaw
    velocity_ned_yaw: VelocityNedYaw
    def __init__(
        self,
        position_ned_yaw: _Optional[_Union[PositionNedYaw, _Mapping]] = ...,
        velocity_ned_yaw: _Optional[_Union[VelocityNedYaw, _Mapping]] = ...,
    ) -> None: ...

class SetPositionVelocityAccelerationNedRequest(_message.Message):
    __slots__ = ("position_ned_yaw", "velocity_ned_yaw", "acceleration_ned")
    POSITION_NED_YAW_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_NED_YAW_FIELD_NUMBER: _ClassVar[int]
    ACCELERATION_NED_FIELD_NUMBER: _ClassVar[int]
    position_ned_yaw: PositionNedYaw
    velocity_ned_yaw: VelocityNedYaw
    acceleration_ned: AccelerationNed
    def __init__(
        self,
        position_ned_yaw: _Optional[_Union[PositionNedYaw, _Mapping]] = ...,
        velocity_ned_yaw: _Optional[_Union[VelocityNedYaw, _Mapping]] = ...,
        acceleration_ned: _Optional[_Union[AccelerationNed, _Mapping]] = ...,
    ) -> None: ...

class SetPositionVelocityNedResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetPositionVelocityAccelerationNedResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class SetAccelerationNedRequest(_message.Message):
    __slots__ = ("acceleration_ned",)
    ACCELERATION_NED_FIELD_NUMBER: _ClassVar[int]
    acceleration_ned: AccelerationNed
    def __init__(
        self, acceleration_ned: _Optional[_Union[AccelerationNed, _Mapping]] = ...
    ) -> None: ...

class SetAccelerationNedResponse(_message.Message):
    __slots__ = ("offboard_result",)
    OFFBOARD_RESULT_FIELD_NUMBER: _ClassVar[int]
    offboard_result: OffboardResult
    def __init__(
        self, offboard_result: _Optional[_Union[OffboardResult, _Mapping]] = ...
    ) -> None: ...

class Attitude(_message.Message):
    __slots__ = ("roll_deg", "pitch_deg", "yaw_deg", "thrust_value")
    ROLL_DEG_FIELD_NUMBER: _ClassVar[int]
    PITCH_DEG_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    THRUST_VALUE_FIELD_NUMBER: _ClassVar[int]
    roll_deg: float
    pitch_deg: float
    yaw_deg: float
    thrust_value: float
    def __init__(
        self,
        roll_deg: _Optional[float] = ...,
        pitch_deg: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
        thrust_value: _Optional[float] = ...,
    ) -> None: ...

class ActuatorControlGroup(_message.Message):
    __slots__ = ("controls",)
    CONTROLS_FIELD_NUMBER: _ClassVar[int]
    controls: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, controls: _Optional[_Iterable[float]] = ...) -> None: ...

class ActuatorControl(_message.Message):
    __slots__ = ("groups",)
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[ActuatorControlGroup]
    def __init__(
        self, groups: _Optional[_Iterable[_Union[ActuatorControlGroup, _Mapping]]] = ...
    ) -> None: ...

class AttitudeRate(_message.Message):
    __slots__ = ("roll_deg_s", "pitch_deg_s", "yaw_deg_s", "thrust_value")
    ROLL_DEG_S_FIELD_NUMBER: _ClassVar[int]
    PITCH_DEG_S_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_S_FIELD_NUMBER: _ClassVar[int]
    THRUST_VALUE_FIELD_NUMBER: _ClassVar[int]
    roll_deg_s: float
    pitch_deg_s: float
    yaw_deg_s: float
    thrust_value: float
    def __init__(
        self,
        roll_deg_s: _Optional[float] = ...,
        pitch_deg_s: _Optional[float] = ...,
        yaw_deg_s: _Optional[float] = ...,
        thrust_value: _Optional[float] = ...,
    ) -> None: ...

class PositionNedYaw(_message.Message):
    __slots__ = ("north_m", "east_m", "down_m", "yaw_deg")
    NORTH_M_FIELD_NUMBER: _ClassVar[int]
    EAST_M_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    north_m: float
    east_m: float
    down_m: float
    yaw_deg: float
    def __init__(
        self,
        north_m: _Optional[float] = ...,
        east_m: _Optional[float] = ...,
        down_m: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
    ) -> None: ...

class PositionGlobalYaw(_message.Message):
    __slots__ = ("lat_deg", "lon_deg", "alt_m", "yaw_deg", "altitude_type")
    class AltitudeType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ALTITUDE_TYPE_REL_HOME: _ClassVar[PositionGlobalYaw.AltitudeType]
        ALTITUDE_TYPE_AMSL: _ClassVar[PositionGlobalYaw.AltitudeType]
        ALTITUDE_TYPE_AGL: _ClassVar[PositionGlobalYaw.AltitudeType]

    ALTITUDE_TYPE_REL_HOME: PositionGlobalYaw.AltitudeType
    ALTITUDE_TYPE_AMSL: PositionGlobalYaw.AltitudeType
    ALTITUDE_TYPE_AGL: PositionGlobalYaw.AltitudeType
    LAT_DEG_FIELD_NUMBER: _ClassVar[int]
    LON_DEG_FIELD_NUMBER: _ClassVar[int]
    ALT_M_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_TYPE_FIELD_NUMBER: _ClassVar[int]
    lat_deg: float
    lon_deg: float
    alt_m: float
    yaw_deg: float
    altitude_type: PositionGlobalYaw.AltitudeType
    def __init__(
        self,
        lat_deg: _Optional[float] = ...,
        lon_deg: _Optional[float] = ...,
        alt_m: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
        altitude_type: _Optional[_Union[PositionGlobalYaw.AltitudeType, str]] = ...,
    ) -> None: ...

class VelocityBodyYawspeed(_message.Message):
    __slots__ = ("forward_m_s", "right_m_s", "down_m_s", "yawspeed_deg_s")
    FORWARD_M_S_FIELD_NUMBER: _ClassVar[int]
    RIGHT_M_S_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_S_FIELD_NUMBER: _ClassVar[int]
    YAWSPEED_DEG_S_FIELD_NUMBER: _ClassVar[int]
    forward_m_s: float
    right_m_s: float
    down_m_s: float
    yawspeed_deg_s: float
    def __init__(
        self,
        forward_m_s: _Optional[float] = ...,
        right_m_s: _Optional[float] = ...,
        down_m_s: _Optional[float] = ...,
        yawspeed_deg_s: _Optional[float] = ...,
    ) -> None: ...

class VelocityNedYaw(_message.Message):
    __slots__ = ("north_m_s", "east_m_s", "down_m_s", "yaw_deg")
    NORTH_M_S_FIELD_NUMBER: _ClassVar[int]
    EAST_M_S_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_S_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    north_m_s: float
    east_m_s: float
    down_m_s: float
    yaw_deg: float
    def __init__(
        self,
        north_m_s: _Optional[float] = ...,
        east_m_s: _Optional[float] = ...,
        down_m_s: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
    ) -> None: ...

class AccelerationNed(_message.Message):
    __slots__ = ("north_m_s2", "east_m_s2", "down_m_s2")
    NORTH_M_S2_FIELD_NUMBER: _ClassVar[int]
    EAST_M_S2_FIELD_NUMBER: _ClassVar[int]
    DOWN_M_S2_FIELD_NUMBER: _ClassVar[int]
    north_m_s2: float
    east_m_s2: float
    down_m_s2: float
    def __init__(
        self,
        north_m_s2: _Optional[float] = ...,
        east_m_s2: _Optional[float] = ...,
        down_m_s2: _Optional[float] = ...,
    ) -> None: ...

class OffboardResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[OffboardResult.Result]
        RESULT_SUCCESS: _ClassVar[OffboardResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[OffboardResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[OffboardResult.Result]
        RESULT_BUSY: _ClassVar[OffboardResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[OffboardResult.Result]
        RESULT_TIMEOUT: _ClassVar[OffboardResult.Result]
        RESULT_NO_SETPOINT_SET: _ClassVar[OffboardResult.Result]
        RESULT_FAILED: _ClassVar[OffboardResult.Result]

    RESULT_UNKNOWN: OffboardResult.Result
    RESULT_SUCCESS: OffboardResult.Result
    RESULT_NO_SYSTEM: OffboardResult.Result
    RESULT_CONNECTION_ERROR: OffboardResult.Result
    RESULT_BUSY: OffboardResult.Result
    RESULT_COMMAND_DENIED: OffboardResult.Result
    RESULT_TIMEOUT: OffboardResult.Result
    RESULT_NO_SETPOINT_SET: OffboardResult.Result
    RESULT_FAILED: OffboardResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: OffboardResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[OffboardResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
