from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class AsyncType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ASYNC: _ClassVar[AsyncType]
    SYNC: _ClassVar[AsyncType]
    BOTH: _ClassVar[AsyncType]

ASYNC: AsyncType
SYNC: AsyncType
BOTH: AsyncType
DEFAULT_VALUE_FIELD_NUMBER: int
default_value: _descriptor.FieldDescriptor
EPSILON_FIELD_NUMBER: int
epsilon: _descriptor.FieldDescriptor
ASYNC_TYPE_FIELD_NUMBER: int
async_type: _descriptor.FieldDescriptor
IS_FINITE_FIELD_NUMBER: int
is_finite: _descriptor.FieldDescriptor
