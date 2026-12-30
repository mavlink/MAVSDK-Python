from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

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

class SetAllowTakeoffRequest(_message.Message):
    __slots__ = ("allow_takeoff",)
    ALLOW_TAKEOFF_FIELD_NUMBER: _ClassVar[int]
    allow_takeoff: bool
    def __init__(self, allow_takeoff: bool = ...) -> None: ...

class SetArmableRequest(_message.Message):
    __slots__ = ("armable", "force_armable")
    ARMABLE_FIELD_NUMBER: _ClassVar[int]
    FORCE_ARMABLE_FIELD_NUMBER: _ClassVar[int]
    armable: bool
    force_armable: bool
    def __init__(self, armable: bool = ..., force_armable: bool = ...) -> None: ...

class SetDisarmableRequest(_message.Message):
    __slots__ = ("disarmable", "force_disarmable")
    DISARMABLE_FIELD_NUMBER: _ClassVar[int]
    FORCE_DISARMABLE_FIELD_NUMBER: _ClassVar[int]
    disarmable: bool
    force_disarmable: bool
    def __init__(
        self, disarmable: bool = ..., force_disarmable: bool = ...
    ) -> None: ...

class SetAllowableFlightModesRequest(_message.Message):
    __slots__ = ("flight_modes",)
    FLIGHT_MODES_FIELD_NUMBER: _ClassVar[int]
    flight_modes: AllowableFlightModes
    def __init__(
        self, flight_modes: _Optional[_Union[AllowableFlightModes, _Mapping]] = ...
    ) -> None: ...

class SetArmedStateRequest(_message.Message):
    __slots__ = ("is_armed",)
    IS_ARMED_FIELD_NUMBER: _ClassVar[int]
    is_armed: bool
    def __init__(self, is_armed: bool = ...) -> None: ...

class SetFlightModeRequest(_message.Message):
    __slots__ = ("flight_mode",)
    FLIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    flight_mode: FlightMode
    def __init__(
        self, flight_mode: _Optional[_Union[FlightMode, str]] = ...
    ) -> None: ...

class SetFlightModeInternalRequest(_message.Message):
    __slots__ = ("flight_mode",)
    FLIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    flight_mode: FlightMode
    def __init__(
        self, flight_mode: _Optional[_Union[FlightMode, str]] = ...
    ) -> None: ...

class GetAllowableFlightModesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeArmDisarmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeFlightModeChangeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeTakeoffRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeLandRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeRebootRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeShutdownRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeTerminateRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ArmDisarmResponse(_message.Message):
    __slots__ = ("action_server_result", "arm")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    ARM_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    arm: ArmDisarm
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        arm: _Optional[_Union[ArmDisarm, _Mapping]] = ...,
    ) -> None: ...

class FlightModeChangeResponse(_message.Message):
    __slots__ = ("action_server_result", "flight_mode")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    flight_mode: FlightMode
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        flight_mode: _Optional[_Union[FlightMode, str]] = ...,
    ) -> None: ...

class TakeoffResponse(_message.Message):
    __slots__ = ("action_server_result", "takeoff")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    TAKEOFF_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    takeoff: bool
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        takeoff: bool = ...,
    ) -> None: ...

class LandResponse(_message.Message):
    __slots__ = ("action_server_result", "land")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    LAND_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    land: bool
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        land: bool = ...,
    ) -> None: ...

class RebootResponse(_message.Message):
    __slots__ = ("action_server_result", "reboot")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    REBOOT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    reboot: bool
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        reboot: bool = ...,
    ) -> None: ...

class ShutdownResponse(_message.Message):
    __slots__ = ("action_server_result", "shutdown")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    SHUTDOWN_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    shutdown: bool
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        shutdown: bool = ...,
    ) -> None: ...

class TerminateResponse(_message.Message):
    __slots__ = ("action_server_result", "terminate")
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    TERMINATE_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    terminate: bool
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
        terminate: bool = ...,
    ) -> None: ...

class SetArmableResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetDisarmableResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetAllowableFlightModesResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetAllowTakeoffResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class GetAllowableFlightModesResponse(_message.Message):
    __slots__ = ("flight_modes",)
    FLIGHT_MODES_FIELD_NUMBER: _ClassVar[int]
    flight_modes: AllowableFlightModes
    def __init__(
        self, flight_modes: _Optional[_Union[AllowableFlightModes, _Mapping]] = ...
    ) -> None: ...

class SetArmedStateResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetFlightModeResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetFlightModeInternalResponse(_message.Message):
    __slots__ = ("action_server_result",)
    ACTION_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    action_server_result: ActionServerResult
    def __init__(
        self,
        action_server_result: _Optional[_Union[ActionServerResult, _Mapping]] = ...,
    ) -> None: ...

class AllowableFlightModes(_message.Message):
    __slots__ = (
        "can_auto_mode",
        "can_guided_mode",
        "can_stabilize_mode",
        "can_auto_rtl_mode",
        "can_auto_takeoff_mode",
        "can_auto_land_mode",
        "can_auto_loiter_mode",
    )
    CAN_AUTO_MODE_FIELD_NUMBER: _ClassVar[int]
    CAN_GUIDED_MODE_FIELD_NUMBER: _ClassVar[int]
    CAN_STABILIZE_MODE_FIELD_NUMBER: _ClassVar[int]
    CAN_AUTO_RTL_MODE_FIELD_NUMBER: _ClassVar[int]
    CAN_AUTO_TAKEOFF_MODE_FIELD_NUMBER: _ClassVar[int]
    CAN_AUTO_LAND_MODE_FIELD_NUMBER: _ClassVar[int]
    CAN_AUTO_LOITER_MODE_FIELD_NUMBER: _ClassVar[int]
    can_auto_mode: bool
    can_guided_mode: bool
    can_stabilize_mode: bool
    can_auto_rtl_mode: bool
    can_auto_takeoff_mode: bool
    can_auto_land_mode: bool
    can_auto_loiter_mode: bool
    def __init__(
        self,
        can_auto_mode: bool = ...,
        can_guided_mode: bool = ...,
        can_stabilize_mode: bool = ...,
        can_auto_rtl_mode: bool = ...,
        can_auto_takeoff_mode: bool = ...,
        can_auto_land_mode: bool = ...,
        can_auto_loiter_mode: bool = ...,
    ) -> None: ...

class ArmDisarm(_message.Message):
    __slots__ = ("arm", "force")
    ARM_FIELD_NUMBER: _ClassVar[int]
    FORCE_FIELD_NUMBER: _ClassVar[int]
    arm: bool
    force: bool
    def __init__(self, arm: bool = ..., force: bool = ...) -> None: ...

class ActionServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ActionServerResult.Result]
        RESULT_SUCCESS: _ClassVar[ActionServerResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ActionServerResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ActionServerResult.Result]
        RESULT_BUSY: _ClassVar[ActionServerResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[ActionServerResult.Result]
        RESULT_COMMAND_DENIED_LANDED_STATE_UNKNOWN: _ClassVar[ActionServerResult.Result]
        RESULT_COMMAND_DENIED_NOT_LANDED: _ClassVar[ActionServerResult.Result]
        RESULT_TIMEOUT: _ClassVar[ActionServerResult.Result]
        RESULT_VTOL_TRANSITION_SUPPORT_UNKNOWN: _ClassVar[ActionServerResult.Result]
        RESULT_NO_VTOL_TRANSITION_SUPPORT: _ClassVar[ActionServerResult.Result]
        RESULT_PARAMETER_ERROR: _ClassVar[ActionServerResult.Result]
        RESULT_NEXT: _ClassVar[ActionServerResult.Result]

    RESULT_UNKNOWN: ActionServerResult.Result
    RESULT_SUCCESS: ActionServerResult.Result
    RESULT_NO_SYSTEM: ActionServerResult.Result
    RESULT_CONNECTION_ERROR: ActionServerResult.Result
    RESULT_BUSY: ActionServerResult.Result
    RESULT_COMMAND_DENIED: ActionServerResult.Result
    RESULT_COMMAND_DENIED_LANDED_STATE_UNKNOWN: ActionServerResult.Result
    RESULT_COMMAND_DENIED_NOT_LANDED: ActionServerResult.Result
    RESULT_TIMEOUT: ActionServerResult.Result
    RESULT_VTOL_TRANSITION_SUPPORT_UNKNOWN: ActionServerResult.Result
    RESULT_NO_VTOL_TRANSITION_SUPPORT: ActionServerResult.Result
    RESULT_PARAMETER_ERROR: ActionServerResult.Result
    RESULT_NEXT: ActionServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ActionServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ActionServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
