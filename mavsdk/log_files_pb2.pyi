from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetEntriesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEntriesResponse(_message.Message):
    __slots__ = ("log_files_result", "entries")
    LOG_FILES_RESULT_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    log_files_result: LogFilesResult
    entries: _containers.RepeatedCompositeFieldContainer[Entry]
    def __init__(
        self,
        log_files_result: _Optional[_Union[LogFilesResult, _Mapping]] = ...,
        entries: _Optional[_Iterable[_Union[Entry, _Mapping]]] = ...,
    ) -> None: ...

class SubscribeDownloadLogFileRequest(_message.Message):
    __slots__ = ("entry", "path")
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    entry: Entry
    path: str
    def __init__(
        self,
        entry: _Optional[_Union[Entry, _Mapping]] = ...,
        path: _Optional[str] = ...,
    ) -> None: ...

class DownloadLogFileResponse(_message.Message):
    __slots__ = ("log_files_result", "progress")
    LOG_FILES_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    log_files_result: LogFilesResult
    progress: ProgressData
    def __init__(
        self,
        log_files_result: _Optional[_Union[LogFilesResult, _Mapping]] = ...,
        progress: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class CancelDownloadLogFileRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelDownloadLogFileResponse(_message.Message):
    __slots__ = ("log_files_result",)
    LOG_FILES_RESULT_FIELD_NUMBER: _ClassVar[int]
    log_files_result: LogFilesResult
    def __init__(
        self, log_files_result: _Optional[_Union[LogFilesResult, _Mapping]] = ...
    ) -> None: ...

class EraseAllLogFilesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EraseAllLogFilesResponse(_message.Message):
    __slots__ = ("log_files_result",)
    LOG_FILES_RESULT_FIELD_NUMBER: _ClassVar[int]
    log_files_result: LogFilesResult
    def __init__(
        self, log_files_result: _Optional[_Union[LogFilesResult, _Mapping]] = ...
    ) -> None: ...

class ProgressData(_message.Message):
    __slots__ = ("progress",)
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    progress: float
    def __init__(self, progress: _Optional[float] = ...) -> None: ...

class Entry(_message.Message):
    __slots__ = ("id", "date", "size_bytes")
    ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    id: int
    date: str
    size_bytes: int
    def __init__(
        self,
        id: _Optional[int] = ...,
        date: _Optional[str] = ...,
        size_bytes: _Optional[int] = ...,
    ) -> None: ...

class LogFilesResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[LogFilesResult.Result]
        RESULT_SUCCESS: _ClassVar[LogFilesResult.Result]
        RESULT_NEXT: _ClassVar[LogFilesResult.Result]
        RESULT_NO_LOGFILES: _ClassVar[LogFilesResult.Result]
        RESULT_TIMEOUT: _ClassVar[LogFilesResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[LogFilesResult.Result]
        RESULT_FILE_OPEN_FAILED: _ClassVar[LogFilesResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[LogFilesResult.Result]
        RESULT_CANCELLED: _ClassVar[LogFilesResult.Result]

    RESULT_UNKNOWN: LogFilesResult.Result
    RESULT_SUCCESS: LogFilesResult.Result
    RESULT_NEXT: LogFilesResult.Result
    RESULT_NO_LOGFILES: LogFilesResult.Result
    RESULT_TIMEOUT: LogFilesResult.Result
    RESULT_INVALID_ARGUMENT: LogFilesResult.Result
    RESULT_FILE_OPEN_FAILED: LogFilesResult.Result
    RESULT_NO_SYSTEM: LogFilesResult.Result
    RESULT_CANCELLED: LogFilesResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: LogFilesResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[LogFilesResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
