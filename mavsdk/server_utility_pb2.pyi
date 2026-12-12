from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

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

STATUS_TEXT_TYPE_DEBUG: StatusTextType
STATUS_TEXT_TYPE_INFO: StatusTextType
STATUS_TEXT_TYPE_NOTICE: StatusTextType
STATUS_TEXT_TYPE_WARNING: StatusTextType
STATUS_TEXT_TYPE_ERROR: StatusTextType
STATUS_TEXT_TYPE_CRITICAL: StatusTextType
STATUS_TEXT_TYPE_ALERT: StatusTextType
STATUS_TEXT_TYPE_EMERGENCY: StatusTextType

class SendStatusTextRequest(_message.Message):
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

class SendStatusTextResponse(_message.Message):
    __slots__ = ("server_utility_result",)
    SERVER_UTILITY_RESULT_FIELD_NUMBER: _ClassVar[int]
    server_utility_result: ServerUtilityResult
    def __init__(
        self,
        server_utility_result: _Optional[_Union[ServerUtilityResult, _Mapping]] = ...,
    ) -> None: ...

class ServerUtilityResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ServerUtilityResult.Result]
        RESULT_SUCCESS: _ClassVar[ServerUtilityResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ServerUtilityResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ServerUtilityResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[ServerUtilityResult.Result]

    RESULT_UNKNOWN: ServerUtilityResult.Result
    RESULT_SUCCESS: ServerUtilityResult.Result
    RESULT_NO_SYSTEM: ServerUtilityResult.Result
    RESULT_CONNECTION_ERROR: ServerUtilityResult.Result
    RESULT_INVALID_ARGUMENT: ServerUtilityResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ServerUtilityResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ServerUtilityResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
