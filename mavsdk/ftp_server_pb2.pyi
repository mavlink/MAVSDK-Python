from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetRootDirRequest(_message.Message):
    __slots__ = ("path",)
    PATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    def __init__(self, path: _Optional[str] = ...) -> None: ...

class SetRootDirResponse(_message.Message):
    __slots__ = ("ftp_server_result",)
    FTP_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_server_result: FtpServerResult
    def __init__(
        self, ftp_server_result: _Optional[_Union[FtpServerResult, _Mapping]] = ...
    ) -> None: ...

class FtpServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[FtpServerResult.Result]
        RESULT_SUCCESS: _ClassVar[FtpServerResult.Result]
        RESULT_DOES_NOT_EXIST: _ClassVar[FtpServerResult.Result]
        RESULT_BUSY: _ClassVar[FtpServerResult.Result]

    RESULT_UNKNOWN: FtpServerResult.Result
    RESULT_SUCCESS: FtpServerResult.Result
    RESULT_DOES_NOT_EXIST: FtpServerResult.Result
    RESULT_BUSY: FtpServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: FtpServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[FtpServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
