from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GripperAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRIPPER_ACTION_RELEASE: _ClassVar[GripperAction]
    GRIPPER_ACTION_GRAB: _ClassVar[GripperAction]

GRIPPER_ACTION_RELEASE: GripperAction
GRIPPER_ACTION_GRAB: GripperAction

class GrabRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class GrabResponse(_message.Message):
    __slots__ = ("gripper_result",)
    GRIPPER_RESULT_FIELD_NUMBER: _ClassVar[int]
    gripper_result: GripperResult
    def __init__(
        self, gripper_result: _Optional[_Union[GripperResult, _Mapping]] = ...
    ) -> None: ...

class ReleaseRequest(_message.Message):
    __slots__ = ("instance",)
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    instance: int
    def __init__(self, instance: _Optional[int] = ...) -> None: ...

class ReleaseResponse(_message.Message):
    __slots__ = ("gripper_result",)
    GRIPPER_RESULT_FIELD_NUMBER: _ClassVar[int]
    gripper_result: GripperResult
    def __init__(
        self, gripper_result: _Optional[_Union[GripperResult, _Mapping]] = ...
    ) -> None: ...

class GripperResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[GripperResult.Result]
        RESULT_SUCCESS: _ClassVar[GripperResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[GripperResult.Result]
        RESULT_BUSY: _ClassVar[GripperResult.Result]
        RESULT_TIMEOUT: _ClassVar[GripperResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[GripperResult.Result]
        RESULT_FAILED: _ClassVar[GripperResult.Result]

    RESULT_UNKNOWN: GripperResult.Result
    RESULT_SUCCESS: GripperResult.Result
    RESULT_NO_SYSTEM: GripperResult.Result
    RESULT_BUSY: GripperResult.Result
    RESULT_TIMEOUT: GripperResult.Result
    RESULT_UNSUPPORTED: GripperResult.Result
    RESULT_FAILED: GripperResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: GripperResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[GripperResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
