from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubscribeDownloadRequest(_message.Message):
    __slots__ = ("remote_file_path", "local_dir", "use_burst")
    REMOTE_FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    LOCAL_DIR_FIELD_NUMBER: _ClassVar[int]
    USE_BURST_FIELD_NUMBER: _ClassVar[int]
    remote_file_path: str
    local_dir: str
    use_burst: bool
    def __init__(
        self,
        remote_file_path: _Optional[str] = ...,
        local_dir: _Optional[str] = ...,
        use_burst: bool = ...,
    ) -> None: ...

class DownloadResponse(_message.Message):
    __slots__ = ("ftp_result", "progress_data")
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    progress_data: ProgressData
    def __init__(
        self,
        ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class CancelDownloadRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelDownloadResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeUploadRequest(_message.Message):
    __slots__ = ("local_file_path", "remote_dir")
    LOCAL_FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    REMOTE_DIR_FIELD_NUMBER: _ClassVar[int]
    local_file_path: str
    remote_dir: str
    def __init__(
        self, local_file_path: _Optional[str] = ..., remote_dir: _Optional[str] = ...
    ) -> None: ...

class UploadResponse(_message.Message):
    __slots__ = ("ftp_result", "progress_data")
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    progress_data: ProgressData
    def __init__(
        self,
        ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class CancelUploadRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelUploadResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class ListDirectoryRequest(_message.Message):
    __slots__ = ("remote_dir",)
    REMOTE_DIR_FIELD_NUMBER: _ClassVar[int]
    remote_dir: str
    def __init__(self, remote_dir: _Optional[str] = ...) -> None: ...

class FilesystemEntry(_message.Message):
    __slots__ = ("name", "entry_type", "size_bytes", "modification_time_s")
    class EntryType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ENTRY_TYPE_UNKNOWN: _ClassVar[FilesystemEntry.EntryType]
        ENTRY_TYPE_FILE: _ClassVar[FilesystemEntry.EntryType]
        ENTRY_TYPE_DIRECTORY: _ClassVar[FilesystemEntry.EntryType]

    ENTRY_TYPE_UNKNOWN: FilesystemEntry.EntryType
    ENTRY_TYPE_FILE: FilesystemEntry.EntryType
    ENTRY_TYPE_DIRECTORY: FilesystemEntry.EntryType
    NAME_FIELD_NUMBER: _ClassVar[int]
    ENTRY_TYPE_FIELD_NUMBER: _ClassVar[int]
    SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    MODIFICATION_TIME_S_FIELD_NUMBER: _ClassVar[int]
    name: str
    entry_type: FilesystemEntry.EntryType
    size_bytes: int
    modification_time_s: int
    def __init__(
        self,
        name: _Optional[str] = ...,
        entry_type: _Optional[_Union[FilesystemEntry.EntryType, str]] = ...,
        size_bytes: _Optional[int] = ...,
        modification_time_s: _Optional[int] = ...,
    ) -> None: ...

class ListDirectoryData(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[FilesystemEntry]
    def __init__(
        self, entries: _Optional[_Iterable[_Union[FilesystemEntry, _Mapping]]] = ...
    ) -> None: ...

class ListDirectoryResponse(_message.Message):
    __slots__ = ("ftp_result", "data")
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    data: ListDirectoryData
    def __init__(
        self,
        ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...,
        data: _Optional[_Union[ListDirectoryData, _Mapping]] = ...,
    ) -> None: ...

class CreateDirectoryRequest(_message.Message):
    __slots__ = ("remote_dir",)
    REMOTE_DIR_FIELD_NUMBER: _ClassVar[int]
    remote_dir: str
    def __init__(self, remote_dir: _Optional[str] = ...) -> None: ...

class CreateDirectoryResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class RemoveDirectoryRequest(_message.Message):
    __slots__ = ("remote_dir",)
    REMOTE_DIR_FIELD_NUMBER: _ClassVar[int]
    remote_dir: str
    def __init__(self, remote_dir: _Optional[str] = ...) -> None: ...

class RemoveDirectoryResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class RemoveFileRequest(_message.Message):
    __slots__ = ("remote_file_path",)
    REMOTE_FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    remote_file_path: str
    def __init__(self, remote_file_path: _Optional[str] = ...) -> None: ...

class RemoveFileResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class RenameRequest(_message.Message):
    __slots__ = ("remote_from_path", "remote_to_path")
    REMOTE_FROM_PATH_FIELD_NUMBER: _ClassVar[int]
    REMOTE_TO_PATH_FIELD_NUMBER: _ClassVar[int]
    remote_from_path: str
    remote_to_path: str
    def __init__(
        self,
        remote_from_path: _Optional[str] = ...,
        remote_to_path: _Optional[str] = ...,
    ) -> None: ...

class RenameResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class AreFilesIdenticalRequest(_message.Message):
    __slots__ = ("local_file_path", "remote_file_path")
    LOCAL_FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    REMOTE_FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    local_file_path: str
    remote_file_path: str
    def __init__(
        self,
        local_file_path: _Optional[str] = ...,
        remote_file_path: _Optional[str] = ...,
    ) -> None: ...

class AreFilesIdenticalResponse(_message.Message):
    __slots__ = ("ftp_result", "are_identical")
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ARE_IDENTICAL_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    are_identical: bool
    def __init__(
        self,
        ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...,
        are_identical: bool = ...,
    ) -> None: ...

class SetTargetCompidRequest(_message.Message):
    __slots__ = ("compid",)
    COMPID_FIELD_NUMBER: _ClassVar[int]
    compid: int
    def __init__(self, compid: _Optional[int] = ...) -> None: ...

class SetTargetCompidResponse(_message.Message):
    __slots__ = ("ftp_result",)
    FTP_RESULT_FIELD_NUMBER: _ClassVar[int]
    ftp_result: FtpResult
    def __init__(
        self, ftp_result: _Optional[_Union[FtpResult, _Mapping]] = ...
    ) -> None: ...

class ProgressData(_message.Message):
    __slots__ = ("bytes_transferred", "total_bytes")
    BYTES_TRANSFERRED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    bytes_transferred: int
    total_bytes: int
    def __init__(
        self, bytes_transferred: _Optional[int] = ..., total_bytes: _Optional[int] = ...
    ) -> None: ...

class FtpResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[FtpResult.Result]
        RESULT_SUCCESS: _ClassVar[FtpResult.Result]
        RESULT_NEXT: _ClassVar[FtpResult.Result]
        RESULT_TIMEOUT: _ClassVar[FtpResult.Result]
        RESULT_BUSY: _ClassVar[FtpResult.Result]
        RESULT_FILE_IO_ERROR: _ClassVar[FtpResult.Result]
        RESULT_FILE_EXISTS: _ClassVar[FtpResult.Result]
        RESULT_FILE_DOES_NOT_EXIST: _ClassVar[FtpResult.Result]
        RESULT_FILE_PROTECTED: _ClassVar[FtpResult.Result]
        RESULT_INVALID_PARAMETER: _ClassVar[FtpResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[FtpResult.Result]
        RESULT_PROTOCOL_ERROR: _ClassVar[FtpResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[FtpResult.Result]
        RESULT_DIRECTORY_NOT_EMPTY: _ClassVar[FtpResult.Result]
        RESULT_CANCELLED: _ClassVar[FtpResult.Result]

    RESULT_UNKNOWN: FtpResult.Result
    RESULT_SUCCESS: FtpResult.Result
    RESULT_NEXT: FtpResult.Result
    RESULT_TIMEOUT: FtpResult.Result
    RESULT_BUSY: FtpResult.Result
    RESULT_FILE_IO_ERROR: FtpResult.Result
    RESULT_FILE_EXISTS: FtpResult.Result
    RESULT_FILE_DOES_NOT_EXIST: FtpResult.Result
    RESULT_FILE_PROTECTED: FtpResult.Result
    RESULT_INVALID_PARAMETER: FtpResult.Result
    RESULT_UNSUPPORTED: FtpResult.Result
    RESULT_PROTOCOL_ERROR: FtpResult.Result
    RESULT_NO_SYSTEM: FtpResult.Result
    RESULT_DIRECTORY_NOT_EMPTY: FtpResult.Result
    RESULT_CANCELLED: FtpResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: FtpResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[FtpResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
