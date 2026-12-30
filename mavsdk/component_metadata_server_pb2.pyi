from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MetadataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    METADATA_TYPE_PARAMETER: _ClassVar[MetadataType]
    METADATA_TYPE_EVENTS: _ClassVar[MetadataType]
    METADATA_TYPE_ACTUATORS: _ClassVar[MetadataType]

METADATA_TYPE_PARAMETER: MetadataType
METADATA_TYPE_EVENTS: MetadataType
METADATA_TYPE_ACTUATORS: MetadataType

class SetMetadataRequest(_message.Message):
    __slots__ = ("metadata",)
    METADATA_FIELD_NUMBER: _ClassVar[int]
    metadata: _containers.RepeatedCompositeFieldContainer[Metadata]
    def __init__(
        self, metadata: _Optional[_Iterable[_Union[Metadata, _Mapping]]] = ...
    ) -> None: ...

class SetMetadataResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Metadata(_message.Message):
    __slots__ = ("type", "json_metadata")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    JSON_METADATA_FIELD_NUMBER: _ClassVar[int]
    type: MetadataType
    json_metadata: str
    def __init__(
        self,
        type: _Optional[_Union[MetadataType, str]] = ...,
        json_metadata: _Optional[str] = ...,
    ) -> None: ...
