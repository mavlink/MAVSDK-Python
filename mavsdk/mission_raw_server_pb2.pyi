from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubscribeIncomingMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class IncomingMissionResponse(_message.Message):
    __slots__ = ("mission_raw_server_result", "mission_plan")
    MISSION_RAW_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_PLAN_FIELD_NUMBER: _ClassVar[int]
    mission_raw_server_result: MissionRawServerResult
    mission_plan: MissionPlan
    def __init__(
        self,
        mission_raw_server_result: _Optional[
            _Union[MissionRawServerResult, _Mapping]
        ] = ...,
        mission_plan: _Optional[_Union[MissionPlan, _Mapping]] = ...,
    ) -> None: ...

class SubscribeCurrentItemChangedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CurrentItemChangedResponse(_message.Message):
    __slots__ = ("mission_item",)
    MISSION_ITEM_FIELD_NUMBER: _ClassVar[int]
    mission_item: MissionItem
    def __init__(
        self, mission_item: _Optional[_Union[MissionItem, _Mapping]] = ...
    ) -> None: ...

class SubscribeClearAllRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ClearAllResponse(_message.Message):
    __slots__ = ("clear_type",)
    CLEAR_TYPE_FIELD_NUMBER: _ClassVar[int]
    clear_type: int
    def __init__(self, clear_type: _Optional[int] = ...) -> None: ...

class SetCurrentItemCompleteRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetCurrentItemCompleteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MissionItem(_message.Message):
    __slots__ = (
        "seq",
        "frame",
        "command",
        "current",
        "autocontinue",
        "param1",
        "param2",
        "param3",
        "param4",
        "x",
        "y",
        "z",
        "mission_type",
    )
    SEQ_FIELD_NUMBER: _ClassVar[int]
    FRAME_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    AUTOCONTINUE_FIELD_NUMBER: _ClassVar[int]
    PARAM1_FIELD_NUMBER: _ClassVar[int]
    PARAM2_FIELD_NUMBER: _ClassVar[int]
    PARAM3_FIELD_NUMBER: _ClassVar[int]
    PARAM4_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    MISSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    seq: int
    frame: int
    command: int
    current: int
    autocontinue: int
    param1: float
    param2: float
    param3: float
    param4: float
    x: int
    y: int
    z: float
    mission_type: int
    def __init__(
        self,
        seq: _Optional[int] = ...,
        frame: _Optional[int] = ...,
        command: _Optional[int] = ...,
        current: _Optional[int] = ...,
        autocontinue: _Optional[int] = ...,
        param1: _Optional[float] = ...,
        param2: _Optional[float] = ...,
        param3: _Optional[float] = ...,
        param4: _Optional[float] = ...,
        x: _Optional[int] = ...,
        y: _Optional[int] = ...,
        z: _Optional[float] = ...,
        mission_type: _Optional[int] = ...,
    ) -> None: ...

class MissionPlan(_message.Message):
    __slots__ = ("mission_items",)
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self, mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...
    ) -> None: ...

class MissionProgress(_message.Message):
    __slots__ = ("current", "total")
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    current: int
    total: int
    def __init__(
        self, current: _Optional[int] = ..., total: _Optional[int] = ...
    ) -> None: ...

class MissionRawServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[MissionRawServerResult.Result]
        RESULT_SUCCESS: _ClassVar[MissionRawServerResult.Result]
        RESULT_ERROR: _ClassVar[MissionRawServerResult.Result]
        RESULT_TOO_MANY_MISSION_ITEMS: _ClassVar[MissionRawServerResult.Result]
        RESULT_BUSY: _ClassVar[MissionRawServerResult.Result]
        RESULT_TIMEOUT: _ClassVar[MissionRawServerResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[MissionRawServerResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[MissionRawServerResult.Result]
        RESULT_NO_MISSION_AVAILABLE: _ClassVar[MissionRawServerResult.Result]
        RESULT_UNSUPPORTED_MISSION_CMD: _ClassVar[MissionRawServerResult.Result]
        RESULT_TRANSFER_CANCELLED: _ClassVar[MissionRawServerResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[MissionRawServerResult.Result]
        RESULT_NEXT: _ClassVar[MissionRawServerResult.Result]

    RESULT_UNKNOWN: MissionRawServerResult.Result
    RESULT_SUCCESS: MissionRawServerResult.Result
    RESULT_ERROR: MissionRawServerResult.Result
    RESULT_TOO_MANY_MISSION_ITEMS: MissionRawServerResult.Result
    RESULT_BUSY: MissionRawServerResult.Result
    RESULT_TIMEOUT: MissionRawServerResult.Result
    RESULT_INVALID_ARGUMENT: MissionRawServerResult.Result
    RESULT_UNSUPPORTED: MissionRawServerResult.Result
    RESULT_NO_MISSION_AVAILABLE: MissionRawServerResult.Result
    RESULT_UNSUPPORTED_MISSION_CMD: MissionRawServerResult.Result
    RESULT_TRANSFER_CANCELLED: MissionRawServerResult.Result
    RESULT_NO_SYSTEM: MissionRawServerResult.Result
    RESULT_NEXT: MissionRawServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: MissionRawServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[MissionRawServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
