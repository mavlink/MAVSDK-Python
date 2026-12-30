from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StartLogStreamingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartLogStreamingResponse(_message.Message):
    __slots__ = ("log_streaming_result",)
    LOG_STREAMING_RESULT_FIELD_NUMBER: _ClassVar[int]
    log_streaming_result: LogStreamingResult
    def __init__(
        self,
        log_streaming_result: _Optional[_Union[LogStreamingResult, _Mapping]] = ...,
    ) -> None: ...

class StopLogStreamingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopLogStreamingResponse(_message.Message):
    __slots__ = ("log_streaming_result",)
    LOG_STREAMING_RESULT_FIELD_NUMBER: _ClassVar[int]
    log_streaming_result: LogStreamingResult
    def __init__(
        self,
        log_streaming_result: _Optional[_Union[LogStreamingResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeLogStreamingRawRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LogStreamingRawResponse(_message.Message):
    __slots__ = ("logging_raw",)
    LOGGING_RAW_FIELD_NUMBER: _ClassVar[int]
    logging_raw: LogStreamingRaw
    def __init__(
        self, logging_raw: _Optional[_Union[LogStreamingRaw, _Mapping]] = ...
    ) -> None: ...

class LogStreamingRaw(_message.Message):
    __slots__ = ("data_base64",)
    DATA_BASE64_FIELD_NUMBER: _ClassVar[int]
    data_base64: str
    def __init__(self, data_base64: _Optional[str] = ...) -> None: ...

class LogStreamingResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_SUCCESS: _ClassVar[LogStreamingResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[LogStreamingResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[LogStreamingResult.Result]
        RESULT_BUSY: _ClassVar[LogStreamingResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[LogStreamingResult.Result]
        RESULT_TIMEOUT: _ClassVar[LogStreamingResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[LogStreamingResult.Result]
        RESULT_UNKNOWN: _ClassVar[LogStreamingResult.Result]

    RESULT_SUCCESS: LogStreamingResult.Result
    RESULT_NO_SYSTEM: LogStreamingResult.Result
    RESULT_CONNECTION_ERROR: LogStreamingResult.Result
    RESULT_BUSY: LogStreamingResult.Result
    RESULT_COMMAND_DENIED: LogStreamingResult.Result
    RESULT_TIMEOUT: LogStreamingResult.Result
    RESULT_UNSUPPORTED: LogStreamingResult.Result
    RESULT_UNKNOWN: LogStreamingResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: LogStreamingResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[LogStreamingResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
