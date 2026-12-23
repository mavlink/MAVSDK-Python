from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetProtocolRequest(_message.Message):
    __slots__ = ("extended_protocol",)
    EXTENDED_PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    extended_protocol: bool
    def __init__(self, extended_protocol: bool = ...) -> None: ...

class SetProtocolResponse(_message.Message):
    __slots__ = ("param_server_result",)
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    def __init__(
        self, param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...
    ) -> None: ...

class RetrieveParamIntRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class RetrieveParamIntResponse(_message.Message):
    __slots__ = ("param_server_result", "value")
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    value: int
    def __init__(
        self,
        param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...,
        value: _Optional[int] = ...,
    ) -> None: ...

class ProvideParamIntRequest(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: int
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[int] = ...
    ) -> None: ...

class ProvideParamIntResponse(_message.Message):
    __slots__ = ("param_server_result",)
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    def __init__(
        self, param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...
    ) -> None: ...

class RetrieveParamFloatRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class RetrieveParamFloatResponse(_message.Message):
    __slots__ = ("param_server_result", "value")
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    value: float
    def __init__(
        self,
        param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...,
        value: _Optional[float] = ...,
    ) -> None: ...

class ProvideParamFloatRequest(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[float] = ...
    ) -> None: ...

class ProvideParamFloatResponse(_message.Message):
    __slots__ = ("param_server_result",)
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    def __init__(
        self, param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...
    ) -> None: ...

class RetrieveParamCustomRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class RetrieveParamCustomResponse(_message.Message):
    __slots__ = ("param_server_result", "value")
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    value: str
    def __init__(
        self,
        param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...,
        value: _Optional[str] = ...,
    ) -> None: ...

class ProvideParamCustomRequest(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: str
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[str] = ...
    ) -> None: ...

class ProvideParamCustomResponse(_message.Message):
    __slots__ = ("param_server_result",)
    PARAM_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    param_server_result: ParamServerResult
    def __init__(
        self, param_server_result: _Optional[_Union[ParamServerResult, _Mapping]] = ...
    ) -> None: ...

class RetrieveAllParamsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RetrieveAllParamsResponse(_message.Message):
    __slots__ = ("params",)
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    params: AllParams
    def __init__(
        self, params: _Optional[_Union[AllParams, _Mapping]] = ...
    ) -> None: ...

class SubscribeChangedParamIntRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ChangedParamIntResponse(_message.Message):
    __slots__ = ("param",)
    PARAM_FIELD_NUMBER: _ClassVar[int]
    param: IntParam
    def __init__(self, param: _Optional[_Union[IntParam, _Mapping]] = ...) -> None: ...

class SubscribeChangedParamFloatRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ChangedParamFloatResponse(_message.Message):
    __slots__ = ("param",)
    PARAM_FIELD_NUMBER: _ClassVar[int]
    param: FloatParam
    def __init__(
        self, param: _Optional[_Union[FloatParam, _Mapping]] = ...
    ) -> None: ...

class SubscribeChangedParamCustomRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ChangedParamCustomResponse(_message.Message):
    __slots__ = ("param",)
    PARAM_FIELD_NUMBER: _ClassVar[int]
    param: CustomParam
    def __init__(
        self, param: _Optional[_Union[CustomParam, _Mapping]] = ...
    ) -> None: ...

class IntParam(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: int
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[int] = ...
    ) -> None: ...

class FloatParam(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    def __init__(
        self, name: _Optional[str] = ..., value: _Optional[float] = ...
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

class ParamServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ParamServerResult.Result]
        RESULT_SUCCESS: _ClassVar[ParamServerResult.Result]
        RESULT_NOT_FOUND: _ClassVar[ParamServerResult.Result]
        RESULT_WRONG_TYPE: _ClassVar[ParamServerResult.Result]
        RESULT_PARAM_NAME_TOO_LONG: _ClassVar[ParamServerResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ParamServerResult.Result]
        RESULT_PARAM_VALUE_TOO_LONG: _ClassVar[ParamServerResult.Result]
        RESULT_PARAM_PROVIDED_TOO_LATE: _ClassVar[ParamServerResult.Result]

    RESULT_UNKNOWN: ParamServerResult.Result
    RESULT_SUCCESS: ParamServerResult.Result
    RESULT_NOT_FOUND: ParamServerResult.Result
    RESULT_WRONG_TYPE: ParamServerResult.Result
    RESULT_PARAM_NAME_TOO_LONG: ParamServerResult.Result
    RESULT_NO_SYSTEM: ParamServerResult.Result
    RESULT_PARAM_VALUE_TOO_LONG: ParamServerResult.Result
    RESULT_PARAM_PROVIDED_TOO_LATE: ParamServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ParamServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ParamServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
