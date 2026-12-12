from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RtcmData(_message.Message):
    __slots__ = ("data_base64",)
    DATA_BASE64_FIELD_NUMBER: _ClassVar[int]
    data_base64: str
    def __init__(self, data_base64: _Optional[str] = ...) -> None: ...

class SendRtcmDataRequest(_message.Message):
    __slots__ = ("rtcm_data",)
    RTCM_DATA_FIELD_NUMBER: _ClassVar[int]
    rtcm_data: RtcmData
    def __init__(
        self, rtcm_data: _Optional[_Union[RtcmData, _Mapping]] = ...
    ) -> None: ...

class SendRtcmDataResponse(_message.Message):
    __slots__ = ("rtk_result",)
    RTK_RESULT_FIELD_NUMBER: _ClassVar[int]
    rtk_result: RtkResult
    def __init__(
        self, rtk_result: _Optional[_Union[RtkResult, _Mapping]] = ...
    ) -> None: ...

class RtkResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[RtkResult.Result]
        RESULT_SUCCESS: _ClassVar[RtkResult.Result]
        RESULT_TOO_LONG: _ClassVar[RtkResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[RtkResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[RtkResult.Result]

    RESULT_UNKNOWN: RtkResult.Result
    RESULT_SUCCESS: RtkResult.Result
    RESULT_TOO_LONG: RtkResult.Result
    RESULT_NO_SYSTEM: RtkResult.Result
    RESULT_CONNECTION_ERROR: RtkResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: RtkResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[RtkResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
