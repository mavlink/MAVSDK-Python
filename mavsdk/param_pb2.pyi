from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProtocolVersion(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTOCOL_VERSION_V1: _ClassVar[ProtocolVersion]
    PROTOCOL_VERSION_EXT: _ClassVar[ProtocolVersion]

PROTOCOL_VERSION_V1: ProtocolVersion
PROTOCOL_VERSION_EXT: ProtocolVersion

class GetParamIntRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class GetParamIntResponse(_message.Message):
    __slots__ = ("param_result", "value")
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    value: int
    def __init__(
        self,
        param_result: _Optional[_Union[ParamResult, _Mapping]] = ...,
        value: _Optional[int] = ...,
    ) -> None: ...

class SetParamIntRequest(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: int
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[int] = ...
    ) -> None: ...

class SetParamIntResponse(_message.Message):
    __slots__ = ("param_result",)
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    def __init__(
        self, param_result: _Optional[_Union[ParamResult, _Mapping]] = ...
    ) -> None: ...

class GetParamFloatRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class GetParamFloatResponse(_message.Message):
    __slots__ = ("param_result", "value")
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    value: float
    def __init__(
        self,
        param_result: _Optional[_Union[ParamResult, _Mapping]] = ...,
        value: _Optional[float] = ...,
    ) -> None: ...

class SetParamFloatRequest(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[float] = ...
    ) -> None: ...

class SetParamFloatResponse(_message.Message):
    __slots__ = ("param_result",)
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    def __init__(
        self, param_result: _Optional[_Union[ParamResult, _Mapping]] = ...
    ) -> None: ...

class GetParamCustomRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class GetParamCustomResponse(_message.Message):
    __slots__ = ("param_result", "value")
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    value: str
    def __init__(
        self,
        param_result: _Optional[_Union[ParamResult, _Mapping]] = ...,
        value: _Optional[str] = ...,
    ) -> None: ...

class SetParamCustomRequest(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: str
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[str] = ...
    ) -> None: ...

class SetParamCustomResponse(_message.Message):
    __slots__ = ("param_result",)
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    def __init__(
        self, param_result: _Optional[_Union[ParamResult, _Mapping]] = ...
    ) -> None: ...

class GetAllParamsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetAllParamsResponse(_message.Message):
    __slots__ = ("params",)
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    params: AllParams
    def __init__(
        self, params: _Optional[_Union[AllParams, _Mapping]] = ...
    ) -> None: ...

class SelectComponentResponse(_message.Message):
    __slots__ = ("param_result",)
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    def __init__(
        self, param_result: _Optional[_Union[ParamResult, _Mapping]] = ...
    ) -> None: ...

class SelectComponentRequest(_message.Message):
    __slots__ = ("component_id", "protocol_version")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_VERSION_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    protocol_version: ProtocolVersion
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        protocol_version: _Optional[_Union[ProtocolVersion, str]] = ...,
    ) -> None: ...

class ClearCacheRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ClearCacheResponse(_message.Message):
    __slots__ = ("param_result",)
    PARAM_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_result: ParamResult
    def __init__(
        self, param_result: _Optional[_Union[ParamResult, _Mapping]] = ...
    ) -> None: ...

class IntParam(_message.Message):
    __slots__ = ("name", "value", "default_value", "has_default_value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    HAS_DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: int
    default_value: int
    has_default_value: bool
    def __init__(
        self,
        name: _Optional[str] = ...,
        value: _Optional[int] = ...,
        default_value: _Optional[int] = ...,
        has_default_value: bool = ...,
    ) -> None: ...

class FloatParam(_message.Message):
    __slots__ = ("name", "value", "default_value", "has_default_value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    HAS_DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    default_value: float
    has_default_value: bool
    def __init__(
        self,
        name: _Optional[str] = ...,
        value: _Optional[float] = ...,
        default_value: _Optional[float] = ...,
        has_default_value: bool = ...,
    ) -> None: ...

class CustomParam(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: str
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[str] = ...
    ) -> None: ...

class AllParams(_message.Message):
    __slots__ = ("int_params", "float_params", "custom_params")
    INT_PARAMS_FIELD_NUMBER: _ClassVar[int]
    FLOAT_PARAMS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_PARAMS_FIELD_NUMBER: _ClassVar[int]
    int_params: _containers.RepeatedCompositeFieldContainer[IntParam]
    float_params: _containers.RepeatedCompositeFieldContainer[FloatParam]
    custom_params: _containers.RepeatedCompositeFieldContainer[CustomParam]
    def __init__(
        self,
        int_params: _Optional[_Iterable[_Union[IntParam, _Mapping]]] = ...,
        float_params: _Optional[_Iterable[_Union[FloatParam, _Mapping]]] = ...,
        custom_params: _Optional[_Iterable[_Union[CustomParam, _Mapping]]] = ...,
    ) -> None: ...

class ParamResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ParamResult.Result]
        RESULT_SUCCESS: _ClassVar[ParamResult.Result]
        RESULT_TIMEOUT: _ClassVar[ParamResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ParamResult.Result]
        RESULT_WRONG_TYPE: _ClassVar[ParamResult.Result]
        RESULT_PARAM_NAME_TOO_LONG: _ClassVar[ParamResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ParamResult.Result]
        RESULT_PARAM_VALUE_TOO_LONG: _ClassVar[ParamResult.Result]
        RESULT_FAILED: _ClassVar[ParamResult.Result]
        RESULT_DOES_NOT_EXIST: _ClassVar[ParamResult.Result]
        RESULT_VALUE_OUT_OF_RANGE: _ClassVar[ParamResult.Result]
        RESULT_PERMISSION_DENIED: _ClassVar[ParamResult.Result]
        RESULT_COMPONENT_NOT_FOUND: _ClassVar[ParamResult.Result]
        RESULT_READ_ONLY: _ClassVar[ParamResult.Result]
        RESULT_TYPE_UNSUPPORTED: _ClassVar[ParamResult.Result]
        RESULT_TYPE_MISMATCH: _ClassVar[ParamResult.Result]
        RESULT_READ_FAIL: _ClassVar[ParamResult.Result]

    RESULT_UNKNOWN: ParamResult.Result
    RESULT_SUCCESS: ParamResult.Result
    RESULT_TIMEOUT: ParamResult.Result
    RESULT_CONNECTION_ERROR: ParamResult.Result
    RESULT_WRONG_TYPE: ParamResult.Result
    RESULT_PARAM_NAME_TOO_LONG: ParamResult.Result
    RESULT_NO_SYSTEM: ParamResult.Result
    RESULT_PARAM_VALUE_TOO_LONG: ParamResult.Result
    RESULT_FAILED: ParamResult.Result
    RESULT_DOES_NOT_EXIST: ParamResult.Result
    RESULT_VALUE_OUT_OF_RANGE: ParamResult.Result
    RESULT_PERMISSION_DENIED: ParamResult.Result
    RESULT_COMPONENT_NOT_FOUND: ParamResult.Result
    RESULT_READ_ONLY: ParamResult.Result
    RESULT_TYPE_UNSUPPORTED: ParamResult.Result
    RESULT_TYPE_MISMATCH: ParamResult.Result
    RESULT_READ_FAIL: ParamResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ParamResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ParamResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
