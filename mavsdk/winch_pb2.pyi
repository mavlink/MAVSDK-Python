from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class WinchAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WINCH_ACTION_RELAXED: _ClassVar[WinchAction]
    WINCH_ACTION_RELATIVE_LENGTH_CONTROL: _ClassVar[WinchAction]
    WINCH_ACTION_RATE_CONTROL: _ClassVar[WinchAction]
    WINCH_ACTION_LOCK: _ClassVar[WinchAction]
    WINCH_ACTION_DELIVER: _ClassVar[WinchAction]
    WINCH_ACTION_HOLD: _ClassVar[WinchAction]
    WINCH_ACTION_RETRACT: _ClassVar[WinchAction]
    WINCH_ACTION_LOAD_LINE: _ClassVar[WinchAction]
    WINCH_ACTION_ABANDON_LINE: _ClassVar[WinchAction]
    WINCH_ACTION_LOAD_PAYLOAD: _ClassVar[WinchAction]

WINCH_ACTION_RELAXED: WinchAction
WINCH_ACTION_RELATIVE_LENGTH_CONTROL: WinchAction
WINCH_ACTION_RATE_CONTROL: WinchAction
WINCH_ACTION_LOCK: WinchAction
WINCH_ACTION_DELIVER: WinchAction
WINCH_ACTION_HOLD: WinchAction
WINCH_ACTION_RETRACT: WinchAction
WINCH_ACTION_LOAD_LINE: WinchAction
WINCH_ACTION_ABANDON_LINE: WinchAction
WINCH_ACTION_LOAD_PAYLOAD: WinchAction

class SubscribeStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StatusResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: Status
    def __init__(self, status: _Optional[_Union[Status, _Mapping]] = ...) -> None: ...

class StatusFlags(_message.Message):
    __slots__ = (
        "healthy",
        "fully_retracted",
        "moving",
        "clutch_engaged",
        "locked",
        "dropping",
        "arresting",
        "ground_sense",
        "retracting",
        "redeliver",
        "abandon_line",
        "locking",
        "load_line",
        "load_payload",
    )
    HEALTHY_FIELD_NUMBER: _ClassVar[int]
    FULLY_RETRACTED_FIELD_NUMBER: _ClassVar[int]
    MOVING_FIELD_NUMBER: _ClassVar[int]
    CLUTCH_ENGAGED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_FIELD_NUMBER: _ClassVar[int]
    DROPPING_FIELD_NUMBER: _ClassVar[int]
    ARRESTING_FIELD_NUMBER: _ClassVar[int]
    GROUND_SENSE_FIELD_NUMBER: _ClassVar[int]
    RETRACTING_FIELD_NUMBER: _ClassVar[int]
    REDELIVER_FIELD_NUMBER: _ClassVar[int]
    ABANDON_LINE_FIELD_NUMBER: _ClassVar[int]
    LOCKING_FIELD_NUMBER: _ClassVar[int]
    LOAD_LINE_FIELD_NUMBER: _ClassVar[int]
    LOAD_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    healthy: bool
    fully_retracted: bool
    moving: bool
    clutch_engaged: bool
    locked: bool
    dropping: bool
    arresting: bool
    ground_sense: bool
    retracting: bool
    redeliver: bool
    abandon_line: bool
    locking: bool
    load_line: bool
    load_payload: bool
    def __init__(
        self,
        healthy: bool = ...,
        fully_retracted: bool = ...,
        moving: bool = ...,
        clutch_engaged: bool = ...,
        locked: bool = ...,
        dropping: bool = ...,
        arresting: bool = ...,
        ground_sense: bool = ...,
        retracting: bool = ...,
        redeliver: bool = ...,
        abandon_line: bool = ...,
        locking: bool = ...,
        load_line: bool = ...,
        load_payload: bool = ...,
    ) -> None: ...

class Status(_message.Message):
    __slots__ = (
        "time_usec",
        "line_length_m",
        "speed_m_s",
        "tension_kg",
        "voltage_v",
        "current_a",
        "temperature_c",
        "status_flags",
    )
    TIME_USEC_FIELD_NUMBER: _ClassVar[int]
    LINE_LENGTH_M_FIELD_NUMBER: _ClassVar[int]
    SPEED_M_S_FIELD_NUMBER: _ClassVar[int]
    TENSION_KG_FIELD_NUMBER: _ClassVar[int]
    VOLTAGE_V_FIELD_NUMBER: _ClassVar[int]
    CURRENT_A_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_C_FIELD_NUMBER: _ClassVar[int]
    STATUS_FLAGS_FIELD_NUMBER: _ClassVar[int]
    time_usec: int
    line_length_m: float
    speed_m_s: float
    tension_kg: float
    voltage_v: float
    current_a: float
    temperature_c: int
    status_flags: StatusFlags
    def __init__(
        self,
        time_usec: _Optional[int] = ...,
        line_length_m: _Optional[float] = ...,
        speed_m_s: _Optional[float] = ...,
        tension_kg: _Optional[float] = ...,
        voltage_v: _Optional[float] = ...,
        current_a: _Optional[float] = ...,
        temperature_c: _Optional[int] = ...,
        status_flags: _Optional[_Union[StatusFlags, _Mapping]] = ...,
    ) -> None: ...

class RelaxRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class RelaxResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class RelativeLengthControlRequest(_message.Message):
    __slots__ = ("instance", "length_m", "rate_m_s")
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_M_FIELD_NUMBER: _ClassVar[int]
    RATE_M_S_FIELD_NUMBER: _ClassVar[int]
    instance: int
    length_m: float
    rate_m_s: float
    def __init__(
        self,
        instance: _Optional[int] = ...,
        length_m: _Optional[float] = ...,
        rate_m_s: _Optional[float] = ...,
    ) -> None: ...

class RelativeLengthControlResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class RateControlRequest(_message.Message):
    __slots__ = ("instance", "rate_m_s")
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    RATE_M_S_FIELD_NUMBER: _ClassVar[int]
    instance: int
    rate_m_s: float
    def __init__(
        self, instance: _Optional[int] = ..., rate_m_s: _Optional[float] = ...
    ) -> None: ...

class RateControlResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class LockRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class LockResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class DeliverRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class DeliverResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class HoldRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class HoldResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class RetractRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class RetractResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class LoadLineRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class LoadLineResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class AbandonLineRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class AbandonLineResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class LoadPayloadRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class LoadPayloadResponse(_message.Message):
    __slots__ = ("winch_result",)
    WINCH_RESULT_FIELD_NUMBER: _ClassVar[int]
    winch_result: WinchResult
    def __init__(
        self, winch_result: _Optional[_Union[WinchResult, _Mapping]] = ...
    ) -> None: ...

class WinchResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[WinchResult.Result]
        RESULT_SUCCESS: _ClassVar[WinchResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[WinchResult.Result]
        RESULT_BUSY: _ClassVar[WinchResult.Result]
        RESULT_TIMEOUT: _ClassVar[WinchResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[WinchResult.Result]
        RESULT_FAILED: _ClassVar[WinchResult.Result]

    RESULT_UNKNOWN: WinchResult.Result
    RESULT_SUCCESS: WinchResult.Result
    RESULT_NO_SYSTEM: WinchResult.Result
    RESULT_BUSY: WinchResult.Result
    RESULT_TIMEOUT: WinchResult.Result
    RESULT_UNSUPPORTED: WinchResult.Result
    RESULT_FAILED: WinchResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: WinchResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[WinchResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
