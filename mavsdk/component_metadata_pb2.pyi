from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MetadataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    METADATA_TYPE_ALL_COMPLETED: _ClassVar[MetadataType]
    METADATA_TYPE_PARAMETER: _ClassVar[MetadataType]
    METADATA_TYPE_EVENTS: _ClassVar[MetadataType]
    METADATA_TYPE_ACTUATORS: _ClassVar[MetadataType]

METADATA_TYPE_ALL_COMPLETED: MetadataType
METADATA_TYPE_PARAMETER: MetadataType
METADATA_TYPE_EVENTS: MetadataType
METADATA_TYPE_ACTUATORS: MetadataType

class RequestComponentRequest(_message.Message):
    __slots__ = ("compid",)
    COMPID_FIELD_NUMBER: _ClassVar[int]
    compid: int
    def __init__(self, compid: _Optional[int] = ...) -> None: ...

class RequestComponentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMetadataRequest(_message.Message):
    __slots__ = ("compid", "metadata_type")
    COMPID_FIELD_NUMBER: _ClassVar[int]
    METADATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    compid: int
    metadata_type: MetadataType
    def __init__(
        self,
        compid: _Optional[int] = ...,
        metadata_type: _Optional[_Union[MetadataType, str]] = ...,
    ) -> None: ...

class GetMetadataResponse(_message.Message):
    __slots__ = ("component_metadata_result", "response")
    COMPONENT_METADATA_RESULT_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    component_metadata_result: ComponentMetadataResult
    response: MetadataData
    def __init__(
        self,
        component_metadata_result: _Optional[
            _Union[ComponentMetadataResult, _Mapping]
        ] = ...,
        response: _Optional[_Union[MetadataData, _Mapping]] = ...,
    ) -> None: ...

class MetadataData(_message.Message):
    __slots__ = ("json_metadata",)
    JSON_METADATA_FIELD_NUMBER: _ClassVar[int]
    json_metadata: str
    def __init__(self, json_metadata: _Optional[str] = ...) -> None: ...

class ComponentMetadataResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_SUCCESS: _ClassVar[ComponentMetadataResult.Result]
        RESULT_NOT_AVAILABLE: _ClassVar[ComponentMetadataResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ComponentMetadataResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[ComponentMetadataResult.Result]
        RESULT_DENIED: _ClassVar[ComponentMetadataResult.Result]
        RESULT_FAILED: _ClassVar[ComponentMetadataResult.Result]
        RESULT_TIMEOUT: _ClassVar[ComponentMetadataResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ComponentMetadataResult.Result]
        RESULT_NOT_REQUESTED: _ClassVar[ComponentMetadataResult.Result]

    RESULT_SUCCESS: ComponentMetadataResult.Result
    RESULT_NOT_AVAILABLE: ComponentMetadataResult.Result
    RESULT_CONNECTION_ERROR: ComponentMetadataResult.Result
    RESULT_UNSUPPORTED: ComponentMetadataResult.Result
    RESULT_DENIED: ComponentMetadataResult.Result
    RESULT_FAILED: ComponentMetadataResult.Result
    RESULT_TIMEOUT: ComponentMetadataResult.Result
    RESULT_NO_SYSTEM: ComponentMetadataResult.Result
    RESULT_NOT_REQUESTED: ComponentMetadataResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ComponentMetadataResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ComponentMetadataResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class RequestAutopilotComponentRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RequestAutopilotComponentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeMetadataAvailableRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MetadataAvailableResponse(_message.Message):
    __slots__ = ("data",)
    DATA_FIELD_NUMBER: _ClassVar[int]
    data: MetadataUpdate
    def __init__(
        self, data: _Optional[_Union[MetadataUpdate, _Mapping]] = ...
    ) -> None: ...

class MetadataUpdate(_message.Message):
    __slots__ = ("compid", "type", "json_metadata")
    COMPID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    JSON_METADATA_FIELD_NUMBER: _ClassVar[int]
    compid: int
    type: MetadataType
    json_metadata: str
    def __init__(
        self,
        compid: _Optional[int] = ...,
        type: _Optional[_Union[MetadataType, str]] = ...,
        json_metadata: _Optional[str] = ...,
    ) -> None: ...
