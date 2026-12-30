from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubscribeAvailableModesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AvailableModesResponse(_message.Message):
    __slots__ = ("modes",)
    MODES_FIELD_NUMBER: _ClassVar[int]
    modes: _containers.RepeatedCompositeFieldContainer[Mode]
    def __init__(
        self, modes: _Optional[_Iterable[_Union[Mode, _Mapping]]] = ...
    ) -> None: ...

class SubscribeCurrentModeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CurrentModeResponse(_message.Message):
    __slots__ = ("mode",)
    MODE_FIELD_NUMBER: _ClassVar[int]
    mode: Mode
    def __init__(self, mode: _Optional[_Union[Mode, _Mapping]] = ...) -> None: ...

class SetModeRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class SetModeResponse(_message.Message):
    __slots__ = ("modes_result",)
    MODES_RESULT_FIELD_NUMBER: _ClassVar[int]
    modes_result: ModesResult
    def __init__(
        self, modes_result: _Optional[_Union[ModesResult, _Mapping]] = ...
    ) -> None: ...

class Mode(_message.Message):
    __slots__ = (
        "name",
        "custom_mode",
        "is_standard",
        "is_user_selectable",
        "is_advanced",
        "is_auto_mode",
    )
    NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_MODE_FIELD_NUMBER: _ClassVar[int]
    IS_STANDARD_FIELD_NUMBER: _ClassVar[int]
    IS_USER_SELECTABLE_FIELD_NUMBER: _ClassVar[int]
    IS_ADVANCED_FIELD_NUMBER: _ClassVar[int]
    IS_AUTO_MODE_FIELD_NUMBER: _ClassVar[int]
    name: str
    custom_mode: int
    is_standard: bool
    is_user_selectable: bool
    is_advanced: bool
    is_auto_mode: bool
    def __init__(
        self,
        name: _Optional[str] = ...,
        custom_mode: _Optional[int] = ...,
        is_standard: bool = ...,
        is_user_selectable: bool = ...,
        is_advanced: bool = ...,
        is_auto_mode: bool = ...,
    ) -> None: ...

class ModesResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ModesResult.Result]
        RESULT_SUCCESS: _ClassVar[ModesResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ModesResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ModesResult.Result]
        RESULT_BUSY: _ClassVar[ModesResult.Result]
        RESULT_DENIED: _ClassVar[ModesResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[ModesResult.Result]
        RESULT_TIMEOUT: _ClassVar[ModesResult.Result]
        RESULT_FAILED: _ClassVar[ModesResult.Result]
        RESULT_MODE_NOT_FOUND: _ClassVar[ModesResult.Result]
        RESULT_MODES_NOT_KNOWN_YET: _ClassVar[ModesResult.Result]

    RESULT_UNKNOWN: ModesResult.Result
    RESULT_SUCCESS: ModesResult.Result
    RESULT_NO_SYSTEM: ModesResult.Result
    RESULT_CONNECTION_ERROR: ModesResult.Result
    RESULT_BUSY: ModesResult.Result
    RESULT_DENIED: ModesResult.Result
    RESULT_UNSUPPORTED: ModesResult.Result
    RESULT_TIMEOUT: ModesResult.Result
    RESULT_FAILED: ModesResult.Result
    RESULT_MODE_NOT_FOUND: ModesResult.Result
    RESULT_MODES_NOT_KNOWN_YET: ModesResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ModesResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ModesResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
