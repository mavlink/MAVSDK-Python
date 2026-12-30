from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StartPositionControlRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartPositionControlResponse(_message.Message):
    __slots__ = ("manual_control_result",)
    MANUAL_CONTROL_RESULT_FIELD_NUMBER: _ClassVar[int]
    manual_control_result: ManualControlResult
    def __init__(
        self,
        manual_control_result: _Optional[_Union[ManualControlResult, _Mapping]] = ...,
    ) -> None: ...

class StartAltitudeControlRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartAltitudeControlResponse(_message.Message):
    __slots__ = ("manual_control_result",)
    MANUAL_CONTROL_RESULT_FIELD_NUMBER: _ClassVar[int]
    manual_control_result: ManualControlResult
    def __init__(
        self,
        manual_control_result: _Optional[_Union[ManualControlResult, _Mapping]] = ...,
    ) -> None: ...

class SetManualControlInputRequest(_message.Message):
    __slots__ = ("x", "y", "z", "r")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    R_FIELD_NUMBER: _ClassVar[int]
    x: float
    y: float
    z: float
    r: float
    def __init__(
        self,
        x: _Optional[float] = ...,
        y: _Optional[float] = ...,
        z: _Optional[float] = ...,
        r: _Optional[float] = ...,
    ) -> None: ...

class SetManualControlInputResponse(_message.Message):
    __slots__ = ("manual_control_result",)
    MANUAL_CONTROL_RESULT_FIELD_NUMBER: _ClassVar[int]
    manual_control_result: ManualControlResult
    def __init__(
        self,
        manual_control_result: _Optional[_Union[ManualControlResult, _Mapping]] = ...,
    ) -> None: ...

class ManualControlResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ManualControlResult.Result]
        RESULT_SUCCESS: _ClassVar[ManualControlResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ManualControlResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ManualControlResult.Result]
        RESULT_BUSY: _ClassVar[ManualControlResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[ManualControlResult.Result]
        RESULT_TIMEOUT: _ClassVar[ManualControlResult.Result]
        RESULT_INPUT_OUT_OF_RANGE: _ClassVar[ManualControlResult.Result]
        RESULT_INPUT_NOT_SET: _ClassVar[ManualControlResult.Result]

    RESULT_UNKNOWN: ManualControlResult.Result
    RESULT_SUCCESS: ManualControlResult.Result
    RESULT_NO_SYSTEM: ManualControlResult.Result
    RESULT_CONNECTION_ERROR: ManualControlResult.Result
    RESULT_BUSY: ManualControlResult.Result
    RESULT_COMMAND_DENIED: ManualControlResult.Result
    RESULT_TIMEOUT: ManualControlResult.Result
    RESULT_INPUT_OUT_OF_RANGE: ManualControlResult.Result
    RESULT_INPUT_NOT_SET: ManualControlResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ManualControlResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ManualControlResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
