from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LogLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOG_LEVEL_EMERGENCY: _ClassVar[LogLevel]
    LOG_LEVEL_ALERT: _ClassVar[LogLevel]
    LOG_LEVEL_CRITICAL: _ClassVar[LogLevel]
    LOG_LEVEL_ERROR: _ClassVar[LogLevel]
    LOG_LEVEL_WARNING: _ClassVar[LogLevel]
    LOG_LEVEL_NOTICE: _ClassVar[LogLevel]
    LOG_LEVEL_INFO: _ClassVar[LogLevel]
    LOG_LEVEL_DEBUG: _ClassVar[LogLevel]

LOG_LEVEL_EMERGENCY: LogLevel
LOG_LEVEL_ALERT: LogLevel
LOG_LEVEL_CRITICAL: LogLevel
LOG_LEVEL_ERROR: LogLevel
LOG_LEVEL_WARNING: LogLevel
LOG_LEVEL_NOTICE: LogLevel
LOG_LEVEL_INFO: LogLevel
LOG_LEVEL_DEBUG: LogLevel

class Event(_message.Message):
    __slots__ = (
        "compid",
        "message",
        "description",
        "log_level",
        "event_namespace",
        "event_name",
    )
    COMPID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOG_LEVEL_FIELD_NUMBER: _ClassVar[int]
    EVENT_NAMESPACE_FIELD_NUMBER: _ClassVar[int]
    EVENT_NAME_FIELD_NUMBER: _ClassVar[int]
    compid: int
    message: str
    description: str
    log_level: LogLevel
    event_namespace: str
    event_name: str
    def __init__(
        self,
        compid: _Optional[int] = ...,
        message: _Optional[str] = ...,
        description: _Optional[str] = ...,
        log_level: _Optional[_Union[LogLevel, str]] = ...,
        event_namespace: _Optional[str] = ...,
        event_name: _Optional[str] = ...,
    ) -> None: ...

class HealthAndArmingCheckProblem(_message.Message):
    __slots__ = ("message", "description", "log_level", "health_component")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOG_LEVEL_FIELD_NUMBER: _ClassVar[int]
    HEALTH_COMPONENT_FIELD_NUMBER: _ClassVar[int]
    message: str
    description: str
    log_level: LogLevel
    health_component: str
    def __init__(
        self,
        message: _Optional[str] = ...,
        description: _Optional[str] = ...,
        log_level: _Optional[_Union[LogLevel, str]] = ...,
        health_component: _Optional[str] = ...,
    ) -> None: ...

class HealthAndArmingCheckMode(_message.Message):
    __slots__ = ("mode_name", "can_arm_or_run", "problems")
    MODE_NAME_FIELD_NUMBER: _ClassVar[int]
    CAN_ARM_OR_RUN_FIELD_NUMBER: _ClassVar[int]
    PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    mode_name: str
    can_arm_or_run: bool
    problems: _containers.RepeatedCompositeFieldContainer[HealthAndArmingCheckProblem]
    def __init__(
        self,
        mode_name: _Optional[str] = ...,
        can_arm_or_run: bool = ...,
        problems: _Optional[
            _Iterable[_Union[HealthAndArmingCheckProblem, _Mapping]]
        ] = ...,
    ) -> None: ...

class HealthComponentReport(_message.Message):
    __slots__ = ("name", "label", "is_present", "has_error", "has_warning")
    NAME_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    IS_PRESENT_FIELD_NUMBER: _ClassVar[int]
    HAS_ERROR_FIELD_NUMBER: _ClassVar[int]
    HAS_WARNING_FIELD_NUMBER: _ClassVar[int]
    name: str
    label: str
    is_present: bool
    has_error: bool
    has_warning: bool
    def __init__(
        self,
        name: _Optional[str] = ...,
        label: _Optional[str] = ...,
        is_present: bool = ...,
        has_error: bool = ...,
        has_warning: bool = ...,
    ) -> None: ...

class HealthAndArmingCheckReport(_message.Message):
    __slots__ = ("current_mode_intention", "health_components", "all_problems")
    CURRENT_MODE_INTENTION_FIELD_NUMBER: _ClassVar[int]
    HEALTH_COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    ALL_PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    current_mode_intention: HealthAndArmingCheckMode
    health_components: _containers.RepeatedCompositeFieldContainer[
        HealthComponentReport
    ]
    all_problems: _containers.RepeatedCompositeFieldContainer[
        HealthAndArmingCheckProblem
    ]
    def __init__(
        self,
        current_mode_intention: _Optional[
            _Union[HealthAndArmingCheckMode, _Mapping]
        ] = ...,
        health_components: _Optional[
            _Iterable[_Union[HealthComponentReport, _Mapping]]
        ] = ...,
        all_problems: _Optional[
            _Iterable[_Union[HealthAndArmingCheckProblem, _Mapping]]
        ] = ...,
    ) -> None: ...

class EventsResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_SUCCESS: _ClassVar[EventsResult.Result]
        RESULT_NOT_AVAILABLE: _ClassVar[EventsResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[EventsResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[EventsResult.Result]
        RESULT_DENIED: _ClassVar[EventsResult.Result]
        RESULT_FAILED: _ClassVar[EventsResult.Result]
        RESULT_TIMEOUT: _ClassVar[EventsResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[EventsResult.Result]
        RESULT_UNKNOWN: _ClassVar[EventsResult.Result]

    RESULT_SUCCESS: EventsResult.Result
    RESULT_NOT_AVAILABLE: EventsResult.Result
    RESULT_CONNECTION_ERROR: EventsResult.Result
    RESULT_UNSUPPORTED: EventsResult.Result
    RESULT_DENIED: EventsResult.Result
    RESULT_FAILED: EventsResult.Result
    RESULT_TIMEOUT: EventsResult.Result
    RESULT_NO_SYSTEM: EventsResult.Result
    RESULT_UNKNOWN: EventsResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: EventsResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[EventsResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class SubscribeEventsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EventsResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class SubscribeHealthAndArmingChecksRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HealthAndArmingChecksResponse(_message.Message):
    __slots__ = ("report",)
    REPORT_FIELD_NUMBER: _ClassVar[int]
    report: HealthAndArmingCheckReport
    def __init__(
        self, report: _Optional[_Union[HealthAndArmingCheckReport, _Mapping]] = ...
    ) -> None: ...

class GetHealthAndArmingChecksReportRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetHealthAndArmingChecksReportResponse(_message.Message):
    __slots__ = ("events_result", "report")
    EVENTS_RESULT_FIELD_NUMBER: _ClassVar[int]
    REPORT_FIELD_NUMBER: _ClassVar[int]
    events_result: EventsResult
    report: HealthAndArmingCheckReport
    def __init__(
        self,
        events_result: _Optional[_Union[EventsResult, _Mapping]] = ...,
        report: _Optional[_Union[HealthAndArmingCheckReport, _Mapping]] = ...,
    ) -> None: ...
