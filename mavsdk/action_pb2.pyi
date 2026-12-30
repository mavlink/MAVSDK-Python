from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class OrbitYawBehavior(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORBIT_YAW_BEHAVIOR_HOLD_FRONT_TO_CIRCLE_CENTER: _ClassVar[OrbitYawBehavior]
    ORBIT_YAW_BEHAVIOR_HOLD_INITIAL_HEADING: _ClassVar[OrbitYawBehavior]
    ORBIT_YAW_BEHAVIOR_UNCONTROLLED: _ClassVar[OrbitYawBehavior]
    ORBIT_YAW_BEHAVIOR_HOLD_FRONT_TANGENT_TO_CIRCLE: _ClassVar[OrbitYawBehavior]
    ORBIT_YAW_BEHAVIOR_RC_CONTROLLED: _ClassVar[OrbitYawBehavior]

class RelayCommand(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RELAY_COMMAND_ON: _ClassVar[RelayCommand]
    RELAY_COMMAND_OFF: _ClassVar[RelayCommand]

ORBIT_YAW_BEHAVIOR_HOLD_FRONT_TO_CIRCLE_CENTER: OrbitYawBehavior
ORBIT_YAW_BEHAVIOR_HOLD_INITIAL_HEADING: OrbitYawBehavior
ORBIT_YAW_BEHAVIOR_UNCONTROLLED: OrbitYawBehavior
ORBIT_YAW_BEHAVIOR_HOLD_FRONT_TANGENT_TO_CIRCLE: OrbitYawBehavior
ORBIT_YAW_BEHAVIOR_RC_CONTROLLED: OrbitYawBehavior
RELAY_COMMAND_ON: RelayCommand
RELAY_COMMAND_OFF: RelayCommand

class ArmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ArmResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class ArmForceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ArmForceResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class DisarmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DisarmResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class TakeoffRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TakeoffResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class LandRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LandResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class RebootRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RebootResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class ShutdownRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ShutdownResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class TerminateRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TerminateResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class KillRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class KillResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class ReturnToLaunchRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ReturnToLaunchResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class GotoLocationRequest(_message.Message):
    __slots__ = ("latitude_deg", "longitude_deg", "absolute_altitude_m", "yaw_deg")
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    yaw_deg: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
    ) -> None: ...

class GotoLocationResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class GotoLocationFixedwingRequest(_message.Message):
    __slots__ = (
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
        "loiter_radius_m",
    )
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    LOITER_RADIUS_M_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    loiter_radius_m: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        loiter_radius_m: _Optional[float] = ...,
    ) -> None: ...

class GotoLocationFixedwingResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class DoOrbitRequest(_message.Message):
    __slots__ = (
        "radius_m",
        "velocity_ms",
        "yaw_behavior",
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
    )
    RADIUS_M_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_MS_FIELD_NUMBER: _ClassVar[int]
    YAW_BEHAVIOR_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    radius_m: float
    velocity_ms: float
    yaw_behavior: OrbitYawBehavior
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    def __init__(
        self,
        radius_m: _Optional[float] = ...,
        velocity_ms: _Optional[float] = ...,
        yaw_behavior: _Optional[_Union[OrbitYawBehavior, str]] = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class DoOrbitResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class HoldRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HoldResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class SetActuatorRequest(_message.Message):
    __slots__ = ("index", "value")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    index: int
    value: float
    def __init__(
        self, index: _Optional[int] = ..., value: _Optional[float] = ...
    ) -> None: ...

class SetActuatorResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class SetRelayRequest(_message.Message):
    __slots__ = ("index", "setting")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    SETTING_FIELD_NUMBER: _ClassVar[int]
    index: int
    setting: RelayCommand
    def __init__(
        self,
        index: _Optional[int] = ...,
        setting: _Optional[_Union[RelayCommand, str]] = ...,
    ) -> None: ...

class SetRelayResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class TransitionToFixedwingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TransitionToFixedwingResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class TransitionToMulticopterRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TransitionToMulticopterResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class GetTakeoffAltitudeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetTakeoffAltitudeResponse(_message.Message):
    __slots__ = ("action_result", "altitude")
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    altitude: float
    def __init__(
        self,
        action_result: _Optional[_Union[ActionResult, _Mapping]] = ...,
        altitude: _Optional[float] = ...,
    ) -> None: ...

class SetTakeoffAltitudeRequest(_message.Message):
    __slots__ = ("altitude",)
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    altitude: float
    def __init__(self, altitude: _Optional[float] = ...) -> None: ...

class SetTakeoffAltitudeResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class GetReturnToLaunchAltitudeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetReturnToLaunchAltitudeResponse(_message.Message):
    __slots__ = ("action_result", "relative_altitude_m")
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    RELATIVE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    relative_altitude_m: float
    def __init__(
        self,
        action_result: _Optional[_Union[ActionResult, _Mapping]] = ...,
        relative_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class SetReturnToLaunchAltitudeRequest(_message.Message):
    __slots__ = ("relative_altitude_m",)
    RELATIVE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    relative_altitude_m: float
    def __init__(self, relative_altitude_m: _Optional[float] = ...) -> None: ...

class SetReturnToLaunchAltitudeResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class SetCurrentSpeedRequest(_message.Message):
    __slots__ = ("speed_m_s",)
    SPEED_M_S_FIELD_NUMBER: _ClassVar[int]
    speed_m_s: float
    def __init__(self, speed_m_s: _Optional[float] = ...) -> None: ...

class SetCurrentSpeedResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class SetGpsGlobalOriginRequest(_message.Message):
    __slots__ = ("latitude_deg", "longitude_deg", "absolute_altitude_m")
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class SetGpsGlobalOriginResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class SetHomeRequest(_message.Message):
    __slots__ = (
        "use_current_location",
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
    )
    USE_CURRENT_LOCATION_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    use_current_location: bool
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    def __init__(
        self,
        use_current_location: bool = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class SetHomeResponse(_message.Message):
    __slots__ = ("action_result",)
    ACTION_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_result: ActionResult
    def __init__(
        self, action_result: _Optional[_Union[ActionResult, _Mapping]] = ...
    ) -> None: ...

class ActionResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ActionResult.Result]
        RESULT_SUCCESS: _ClassVar[ActionResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ActionResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ActionResult.Result]
        RESULT_BUSY: _ClassVar[ActionResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[ActionResult.Result]
        RESULT_COMMAND_DENIED_LANDED_STATE_UNKNOWN: _ClassVar[ActionResult.Result]
        RESULT_COMMAND_DENIED_NOT_LANDED: _ClassVar[ActionResult.Result]
        RESULT_TIMEOUT: _ClassVar[ActionResult.Result]
        RESULT_VTOL_TRANSITION_SUPPORT_UNKNOWN: _ClassVar[ActionResult.Result]
        RESULT_NO_VTOL_TRANSITION_SUPPORT: _ClassVar[ActionResult.Result]
        RESULT_PARAMETER_ERROR: _ClassVar[ActionResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[ActionResult.Result]
        RESULT_FAILED: _ClassVar[ActionResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[ActionResult.Result]

    RESULT_UNKNOWN: ActionResult.Result
    RESULT_SUCCESS: ActionResult.Result
    RESULT_NO_SYSTEM: ActionResult.Result
    RESULT_CONNECTION_ERROR: ActionResult.Result
    RESULT_BUSY: ActionResult.Result
    RESULT_COMMAND_DENIED: ActionResult.Result
    RESULT_COMMAND_DENIED_LANDED_STATE_UNKNOWN: ActionResult.Result
    RESULT_COMMAND_DENIED_NOT_LANDED: ActionResult.Result
    RESULT_TIMEOUT: ActionResult.Result
    RESULT_VTOL_TRANSITION_SUPPORT_UNKNOWN: ActionResult.Result
    RESULT_NO_VTOL_TRANSITION_SUPPORT: ActionResult.Result
    RESULT_PARAMETER_ERROR: ActionResult.Result
    RESULT_UNSUPPORTED: ActionResult.Result
    RESULT_FAILED: ActionResult.Result
    RESULT_INVALID_ARGUMENT: ActionResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ActionResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ActionResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
