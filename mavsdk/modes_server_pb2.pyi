from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ModeFeedback(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODE_FEEDBACK_UNKNOWN: _ClassVar[ModeFeedback]
    MODE_FEEDBACK_ACCEPTED: _ClassVar[ModeFeedback]
    MODE_FEEDBACK_BUSY: _ClassVar[ModeFeedback]
    MODE_FEEDBACK_DENIED: _ClassVar[ModeFeedback]
    MODE_FEEDBACK_FAILED: _ClassVar[ModeFeedback]

MODE_FEEDBACK_UNKNOWN: ModeFeedback
MODE_FEEDBACK_ACCEPTED: ModeFeedback
MODE_FEEDBACK_BUSY: ModeFeedback
MODE_FEEDBACK_DENIED: ModeFeedback
MODE_FEEDBACK_FAILED: ModeFeedback

class SetAvailableModesRequest(_message.Message):
    __slots__ = ("modes",)
    MODES_FIELD_NUMBER: _ClassVar[int]
    modes: _containers.RepeatedCompositeFieldContainer[Mode]
    def __init__(
        self, modes: _Optional[_Iterable[_Union[Mode, _Mapping]]] = ...
    ) -> None: ...

class SetAvailableModesResponse(_message.Message):
    __slots__ = ("modes_server_result",)
    MODES_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    modes_server_result: ModesServerResult
    def __init__(
        self, modes_server_result: _Optional[_Union[ModesServerResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeModeRequestedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ModeRequestedResponse(_message.Message):
    __slots__ = ("mode",)
    MODE_FIELD_NUMBER: _ClassVar[int]
    mode: Mode
    def __init__(self, mode: _Optional[_Union[Mode, _Mapping]] = ...) -> None: ...

class RespondModeRequestedRequest(_message.Message):
    __slots__ = ("mode_feedback",)
    MODE_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    mode_feedback: ModeFeedback
    def __init__(
        self, mode_feedback: _Optional[_Union[ModeFeedback, str]] = ...
    ) -> None: ...

class RespondModeRequestedResponse(_message.Message):
    __slots__ = ("modes_server_result",)
    MODES_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    modes_server_result: ModesServerResult
    def __init__(
        self, modes_server_result: _Optional[_Union[ModesServerResult, _Mapping]] = ...
    ) -> None: ...

class SetCurrentModeRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class SetCurrentModeResponse(_message.Message):
    __slots__ = ("modes_server_result",)
    MODES_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    modes_server_result: ModesServerResult
    def __init__(
        self, modes_server_result: _Optional[_Union[ModesServerResult, _Mapping]] = ...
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

class ModesServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ModesServerResult.Result]
        RESULT_SUCCESS: _ClassVar[ModesServerResult.Result]
        RESULT_INVALID_MODES: _ClassVar[ModesServerResult.Result]
        RESULT_MODE_NOT_FOUND: _ClassVar[ModesServerResult.Result]
        RESULT_NO_REQUEST: _ClassVar[ModesServerResult.Result]
        RESULT_INVALID_FEEDBACK: _ClassVar[ModesServerResult.Result]

    RESULT_UNKNOWN: ModesServerResult.Result
    RESULT_SUCCESS: ModesServerResult.Result
    RESULT_INVALID_MODES: ModesServerResult.Result
    RESULT_MODE_NOT_FOUND: ModesServerResult.Result
    RESULT_NO_REQUEST: ModesServerResult.Result
    RESULT_INVALID_FEEDBACK: ModesServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ModesServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ModesServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
