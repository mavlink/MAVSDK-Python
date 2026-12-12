from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODE_UNKNOWN: _ClassVar[Mode]
    MODE_PHOTO: _ClassVar[Mode]
    MODE_VIDEO: _ClassVar[Mode]

class PhotosRange(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PHOTOS_RANGE_ALL: _ClassVar[PhotosRange]
    PHOTOS_RANGE_SINCE_CONNECTION: _ClassVar[PhotosRange]

MODE_UNKNOWN: Mode
MODE_PHOTO: Mode
MODE_VIDEO: Mode
PHOTOS_RANGE_ALL: PhotosRange
PHOTOS_RANGE_SINCE_CONNECTION: PhotosRange

class Option(_message.Message):
    __slots__ = ("option_id", "option_description")
    OPTION_ID_FIELD_NUMBER: _ClassVar[int]
    OPTION_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    option_id: str
    option_description: str
    def __init__(
        self, option_id: _Optional[str] = ..., option_description: _Optional[str] = ...
    ) -> None: ...

class Setting(_message.Message):
    __slots__ = ("setting_id", "setting_description", "option", "is_range")
    SETTING_ID_FIELD_NUMBER: _ClassVar[int]
    SETTING_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    OPTION_FIELD_NUMBER: _ClassVar[int]
    IS_RANGE_FIELD_NUMBER: _ClassVar[int]
    setting_id: str
    setting_description: str
    option: Option
    is_range: bool
    def __init__(
        self,
        setting_id: _Optional[str] = ...,
        setting_description: _Optional[str] = ...,
        option: _Optional[_Union[Option, _Mapping]] = ...,
        is_range: bool = ...,
    ) -> None: ...

class SettingOptions(_message.Message):
    __slots__ = (
        "component_id",
        "setting_id",
        "setting_description",
        "options",
        "is_range",
    )
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    SETTING_ID_FIELD_NUMBER: _ClassVar[int]
    SETTING_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    IS_RANGE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    setting_id: str
    setting_description: str
    options: _containers.RepeatedCompositeFieldContainer[Option]
    is_range: bool
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        setting_id: _Optional[str] = ...,
        setting_description: _Optional[str] = ...,
        options: _Optional[_Iterable[_Union[Option, _Mapping]]] = ...,
        is_range: bool = ...,
    ) -> None: ...

class VideoStreamSettings(_message.Message):
    __slots__ = (
        "frame_rate_hz",
        "horizontal_resolution_pix",
        "vertical_resolution_pix",
        "bit_rate_b_s",
        "rotation_deg",
        "uri",
        "horizontal_fov_deg",
    )
    FRAME_RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_RESOLUTION_PIX_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_RESOLUTION_PIX_FIELD_NUMBER: _ClassVar[int]
    BIT_RATE_B_S_FIELD_NUMBER: _ClassVar[int]
    ROTATION_DEG_FIELD_NUMBER: _ClassVar[int]
    URI_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_FOV_DEG_FIELD_NUMBER: _ClassVar[int]
    frame_rate_hz: float
    horizontal_resolution_pix: int
    vertical_resolution_pix: int
    bit_rate_b_s: int
    rotation_deg: int
    uri: str
    horizontal_fov_deg: float
    def __init__(
        self,
        frame_rate_hz: _Optional[float] = ...,
        horizontal_resolution_pix: _Optional[int] = ...,
        vertical_resolution_pix: _Optional[int] = ...,
        bit_rate_b_s: _Optional[int] = ...,
        rotation_deg: _Optional[int] = ...,
        uri: _Optional[str] = ...,
        horizontal_fov_deg: _Optional[float] = ...,
    ) -> None: ...

class VideoStreamInfo(_message.Message):
    __slots__ = ("stream_id", "settings", "status", "spectrum")
    class VideoStreamStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VIDEO_STREAM_STATUS_NOT_RUNNING: _ClassVar[VideoStreamInfo.VideoStreamStatus]
        VIDEO_STREAM_STATUS_IN_PROGRESS: _ClassVar[VideoStreamInfo.VideoStreamStatus]

    VIDEO_STREAM_STATUS_NOT_RUNNING: VideoStreamInfo.VideoStreamStatus
    VIDEO_STREAM_STATUS_IN_PROGRESS: VideoStreamInfo.VideoStreamStatus
    class VideoStreamSpectrum(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VIDEO_STREAM_SPECTRUM_UNKNOWN: _ClassVar[VideoStreamInfo.VideoStreamSpectrum]
        VIDEO_STREAM_SPECTRUM_VISIBLE_LIGHT: _ClassVar[
            VideoStreamInfo.VideoStreamSpectrum
        ]
        VIDEO_STREAM_SPECTRUM_INFRARED: _ClassVar[VideoStreamInfo.VideoStreamSpectrum]

    VIDEO_STREAM_SPECTRUM_UNKNOWN: VideoStreamInfo.VideoStreamSpectrum
    VIDEO_STREAM_SPECTRUM_VISIBLE_LIGHT: VideoStreamInfo.VideoStreamSpectrum
    VIDEO_STREAM_SPECTRUM_INFRARED: VideoStreamInfo.VideoStreamSpectrum
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SPECTRUM_FIELD_NUMBER: _ClassVar[int]
    stream_id: int
    settings: VideoStreamSettings
    status: VideoStreamInfo.VideoStreamStatus
    spectrum: VideoStreamInfo.VideoStreamSpectrum
    def __init__(
        self,
        stream_id: _Optional[int] = ...,
        settings: _Optional[_Union[VideoStreamSettings, _Mapping]] = ...,
        status: _Optional[_Union[VideoStreamInfo.VideoStreamStatus, str]] = ...,
        spectrum: _Optional[_Union[VideoStreamInfo.VideoStreamSpectrum, str]] = ...,
    ) -> None: ...

class TakePhotoRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class TakePhotoResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class StartPhotoIntervalRequest(_message.Message):
    __slots__ = ("component_id", "interval_s")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_S_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    interval_s: float
    def __init__(
        self, component_id: _Optional[int] = ..., interval_s: _Optional[float] = ...
    ) -> None: ...

class StartPhotoIntervalResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class StopPhotoIntervalRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class StopPhotoIntervalResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class StartVideoRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class StartVideoResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class StopVideoRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class StopVideoResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class StartVideoStreamingRequest(_message.Message):
    __slots__ = ("component_id", "stream_id")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    stream_id: int
    def __init__(
        self, component_id: _Optional[int] = ..., stream_id: _Optional[int] = ...
    ) -> None: ...

class StartVideoStreamingResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class StopVideoStreamingRequest(_message.Message):
    __slots__ = ("component_id", "stream_id")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    stream_id: int
    def __init__(
        self, component_id: _Optional[int] = ..., stream_id: _Optional[int] = ...
    ) -> None: ...

class StopVideoStreamingResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class SetModeRequest(_message.Message):
    __slots__ = ("component_id", "mode")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    mode: Mode
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        mode: _Optional[_Union[Mode, str]] = ...,
    ) -> None: ...

class SetModeResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class ListPhotosRequest(_message.Message):
    __slots__ = ("component_id", "photos_range")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    PHOTOS_RANGE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    photos_range: PhotosRange
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        photos_range: _Optional[_Union[PhotosRange, str]] = ...,
    ) -> None: ...

class ListPhotosResponse(_message.Message):
    __slots__ = ("camera_result", "capture_infos")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_INFOS_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    capture_infos: _containers.RepeatedCompositeFieldContainer[CaptureInfo]
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        capture_infos: _Optional[_Iterable[_Union[CaptureInfo, _Mapping]]] = ...,
    ) -> None: ...

class SubscribeCameraListRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CameraListResponse(_message.Message):
    __slots__ = ("camera_list",)
    CAMERA_LIST_FIELD_NUMBER: _ClassVar[int]
    camera_list: CameraList
    def __init__(
        self, camera_list: _Optional[_Union[CameraList, _Mapping]] = ...
    ) -> None: ...

class ModeUpdate(_message.Message):
    __slots__ = ("component_id", "mode")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    mode: Mode
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        mode: _Optional[_Union[Mode, str]] = ...,
    ) -> None: ...

class SubscribeModeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ModeResponse(_message.Message):
    __slots__ = ("update",)
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    update: ModeUpdate
    def __init__(
        self, update: _Optional[_Union[ModeUpdate, _Mapping]] = ...
    ) -> None: ...

class VideoStreamUpdate(_message.Message):
    __slots__ = ("component_id", "video_stream_info")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    VIDEO_STREAM_INFO_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    video_stream_info: VideoStreamInfo
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        video_stream_info: _Optional[_Union[VideoStreamInfo, _Mapping]] = ...,
    ) -> None: ...

class SubscribeVideoStreamInfoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VideoStreamInfoResponse(_message.Message):
    __slots__ = ("update",)
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    update: VideoStreamUpdate
    def __init__(
        self, update: _Optional[_Union[VideoStreamUpdate, _Mapping]] = ...
    ) -> None: ...

class SubscribeCaptureInfoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CaptureInfoResponse(_message.Message):
    __slots__ = ("capture_info",)
    CAPTURE_INFO_FIELD_NUMBER: _ClassVar[int]
    capture_info: CaptureInfo
    def __init__(
        self, capture_info: _Optional[_Union[CaptureInfo, _Mapping]] = ...
    ) -> None: ...

class Storage(_message.Message):
    __slots__ = (
        "component_id",
        "video_on",
        "photo_interval_on",
        "used_storage_mib",
        "available_storage_mib",
        "total_storage_mib",
        "recording_time_s",
        "media_folder_name",
        "storage_status",
        "storage_id",
        "storage_type",
    )
    class StorageStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STORAGE_STATUS_NOT_AVAILABLE: _ClassVar[Storage.StorageStatus]
        STORAGE_STATUS_UNFORMATTED: _ClassVar[Storage.StorageStatus]
        STORAGE_STATUS_FORMATTED: _ClassVar[Storage.StorageStatus]
        STORAGE_STATUS_NOT_SUPPORTED: _ClassVar[Storage.StorageStatus]

    STORAGE_STATUS_NOT_AVAILABLE: Storage.StorageStatus
    STORAGE_STATUS_UNFORMATTED: Storage.StorageStatus
    STORAGE_STATUS_FORMATTED: Storage.StorageStatus
    STORAGE_STATUS_NOT_SUPPORTED: Storage.StorageStatus
    class StorageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STORAGE_TYPE_UNKNOWN: _ClassVar[Storage.StorageType]
        STORAGE_TYPE_USB_STICK: _ClassVar[Storage.StorageType]
        STORAGE_TYPE_SD: _ClassVar[Storage.StorageType]
        STORAGE_TYPE_MICROSD: _ClassVar[Storage.StorageType]
        STORAGE_TYPE_HD: _ClassVar[Storage.StorageType]
        STORAGE_TYPE_OTHER: _ClassVar[Storage.StorageType]

    STORAGE_TYPE_UNKNOWN: Storage.StorageType
    STORAGE_TYPE_USB_STICK: Storage.StorageType
    STORAGE_TYPE_SD: Storage.StorageType
    STORAGE_TYPE_MICROSD: Storage.StorageType
    STORAGE_TYPE_HD: Storage.StorageType
    STORAGE_TYPE_OTHER: Storage.StorageType
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    VIDEO_ON_FIELD_NUMBER: _ClassVar[int]
    PHOTO_INTERVAL_ON_FIELD_NUMBER: _ClassVar[int]
    USED_STORAGE_MIB_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_STORAGE_MIB_FIELD_NUMBER: _ClassVar[int]
    TOTAL_STORAGE_MIB_FIELD_NUMBER: _ClassVar[int]
    RECORDING_TIME_S_FIELD_NUMBER: _ClassVar[int]
    MEDIA_FOLDER_NAME_FIELD_NUMBER: _ClassVar[int]
    STORAGE_STATUS_FIELD_NUMBER: _ClassVar[int]
    STORAGE_ID_FIELD_NUMBER: _ClassVar[int]
    STORAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    video_on: bool
    photo_interval_on: bool
    used_storage_mib: float
    available_storage_mib: float
    total_storage_mib: float
    recording_time_s: float
    media_folder_name: str
    storage_status: Storage.StorageStatus
    storage_id: int
    storage_type: Storage.StorageType
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        video_on: bool = ...,
        photo_interval_on: bool = ...,
        used_storage_mib: _Optional[float] = ...,
        available_storage_mib: _Optional[float] = ...,
        total_storage_mib: _Optional[float] = ...,
        recording_time_s: _Optional[float] = ...,
        media_folder_name: _Optional[str] = ...,
        storage_status: _Optional[_Union[Storage.StorageStatus, str]] = ...,
        storage_id: _Optional[int] = ...,
        storage_type: _Optional[_Union[Storage.StorageType, str]] = ...,
    ) -> None: ...

class StorageUpdate(_message.Message):
    __slots__ = ("component_id", "storage")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    STORAGE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    storage: Storage
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        storage: _Optional[_Union[Storage, _Mapping]] = ...,
    ) -> None: ...

class SubscribeStorageRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StorageResponse(_message.Message):
    __slots__ = ("update",)
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    update: StorageUpdate
    def __init__(
        self, update: _Optional[_Union[StorageUpdate, _Mapping]] = ...
    ) -> None: ...

class CurrentSettingsUpdate(_message.Message):
    __slots__ = ("component_id", "current_settings")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    current_settings: _containers.RepeatedCompositeFieldContainer[Setting]
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        current_settings: _Optional[_Iterable[_Union[Setting, _Mapping]]] = ...,
    ) -> None: ...

class SubscribeCurrentSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CurrentSettingsResponse(_message.Message):
    __slots__ = ("update",)
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    update: CurrentSettingsUpdate
    def __init__(
        self, update: _Optional[_Union[CurrentSettingsUpdate, _Mapping]] = ...
    ) -> None: ...

class PossibleSettingOptionsUpdate(_message.Message):
    __slots__ = ("component_id", "setting_options")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    SETTING_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    setting_options: _containers.RepeatedCompositeFieldContainer[SettingOptions]
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        setting_options: _Optional[_Iterable[_Union[SettingOptions, _Mapping]]] = ...,
    ) -> None: ...

class SubscribePossibleSettingOptionsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PossibleSettingOptionsResponse(_message.Message):
    __slots__ = ("update",)
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    update: PossibleSettingOptionsUpdate
    def __init__(
        self, update: _Optional[_Union[PossibleSettingOptionsUpdate, _Mapping]] = ...
    ) -> None: ...

class SetSettingRequest(_message.Message):
    __slots__ = ("component_id", "setting")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    SETTING_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    setting: Setting
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        setting: _Optional[_Union[Setting, _Mapping]] = ...,
    ) -> None: ...

class SetSettingResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class GetModeRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class GetModeResponse(_message.Message):
    __slots__ = ("camera_result", "mode")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    mode: Mode
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        mode: _Optional[_Union[Mode, str]] = ...,
    ) -> None: ...

class GetVideoStreamInfoRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class GetVideoStreamInfoResponse(_message.Message):
    __slots__ = ("camera_result", "video_stream_info")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    VIDEO_STREAM_INFO_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    video_stream_info: VideoStreamInfo
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        video_stream_info: _Optional[_Union[VideoStreamInfo, _Mapping]] = ...,
    ) -> None: ...

class GetStorageRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class GetStorageResponse(_message.Message):
    __slots__ = ("camera_result", "storage")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    STORAGE_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    storage: Storage
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        storage: _Optional[_Union[Storage, _Mapping]] = ...,
    ) -> None: ...

class GetCurrentSettingsRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class GetCurrentSettingsResponse(_message.Message):
    __slots__ = ("camera_result", "current_settings")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    CURRENT_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    current_settings: _containers.RepeatedCompositeFieldContainer[Setting]
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        current_settings: _Optional[_Iterable[_Union[Setting, _Mapping]]] = ...,
    ) -> None: ...

class GetPossibleSettingOptionsRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class GetPossibleSettingOptionsResponse(_message.Message):
    __slots__ = ("camera_result", "setting_options")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    SETTING_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    setting_options: _containers.RepeatedCompositeFieldContainer[SettingOptions]
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        setting_options: _Optional[_Iterable[_Union[SettingOptions, _Mapping]]] = ...,
    ) -> None: ...

class GetSettingRequest(_message.Message):
    __slots__ = ("component_id", "setting")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    SETTING_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    setting: Setting
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        setting: _Optional[_Union[Setting, _Mapping]] = ...,
    ) -> None: ...

class GetSettingResponse(_message.Message):
    __slots__ = ("camera_result", "setting")
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    SETTING_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    setting: Setting
    def __init__(
        self,
        camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...,
        setting: _Optional[_Union[Setting, _Mapping]] = ...,
    ) -> None: ...

class FormatStorageRequest(_message.Message):
    __slots__ = ("component_id", "storage_id")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    STORAGE_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    storage_id: int
    def __init__(
        self, component_id: _Optional[int] = ..., storage_id: _Optional[int] = ...
    ) -> None: ...

class FormatStorageResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class ResetSettingsRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class ResetSettingsResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class ZoomInStartRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class ZoomInStartResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class ZoomOutStartRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class ZoomOutStartResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class ZoomStopRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class ZoomStopResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class ZoomRangeRequest(_message.Message):
    __slots__ = ("component_id", "range")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    RANGE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    range: float
    def __init__(
        self, component_id: _Optional[int] = ..., range: _Optional[float] = ...
    ) -> None: ...

class ZoomRangeResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class TrackPointRequest(_message.Message):
    __slots__ = ("component_id", "point_x", "point_y", "radius")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    POINT_X_FIELD_NUMBER: _ClassVar[int]
    POINT_Y_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    point_x: float
    point_y: float
    radius: float
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        point_x: _Optional[float] = ...,
        point_y: _Optional[float] = ...,
        radius: _Optional[float] = ...,
    ) -> None: ...

class TrackPointResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class TrackRectangleRequest(_message.Message):
    __slots__ = (
        "component_id",
        "top_left_x",
        "top_left_y",
        "bottom_right_x",
        "bottom_right_y",
    )
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    TOP_LEFT_X_FIELD_NUMBER: _ClassVar[int]
    TOP_LEFT_Y_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_RIGHT_X_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_RIGHT_Y_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    top_left_x: float
    top_left_y: float
    bottom_right_x: float
    bottom_right_y: float
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        top_left_x: _Optional[float] = ...,
        top_left_y: _Optional[float] = ...,
        bottom_right_x: _Optional[float] = ...,
        bottom_right_y: _Optional[float] = ...,
    ) -> None: ...

class TrackRectangleResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class TrackStopRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class TrackStopResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusInStepRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusInStepResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusOutStepRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusOutStepResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusInStartRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusInStartResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusOutStartRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusOutStartResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusStopRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusStopResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusRangeRequest(_message.Message):
    __slots__ = ("component_id", "range")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    RANGE_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    range: float
    def __init__(
        self, component_id: _Optional[int] = ..., range: _Optional[float] = ...
    ) -> None: ...

class FocusRangeResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusMetersRequest(_message.Message):
    __slots__ = ("component_id", "distance_m")
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    distance_m: float
    def __init__(
        self, component_id: _Optional[int] = ..., distance_m: _Optional[float] = ...
    ) -> None: ...

class FocusMetersResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusAutoRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusAutoResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusAutoSingleRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusAutoSingleResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class FocusAutoContinuousRequest(_message.Message):
    __slots__ = ("component_id",)
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    def __init__(self, component_id: _Optional[int] = ...) -> None: ...

class FocusAutoContinuousResponse(_message.Message):
    __slots__ = ("camera_result",)
    CAMERA_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_result: CameraResult
    def __init__(
        self, camera_result: _Optional[_Union[CameraResult, _Mapping]] = ...
    ) -> None: ...

class CameraResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[CameraResult.Result]
        RESULT_SUCCESS: _ClassVar[CameraResult.Result]
        RESULT_IN_PROGRESS: _ClassVar[CameraResult.Result]
        RESULT_BUSY: _ClassVar[CameraResult.Result]
        RESULT_DENIED: _ClassVar[CameraResult.Result]
        RESULT_ERROR: _ClassVar[CameraResult.Result]
        RESULT_TIMEOUT: _ClassVar[CameraResult.Result]
        RESULT_WRONG_ARGUMENT: _ClassVar[CameraResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[CameraResult.Result]
        RESULT_PROTOCOL_UNSUPPORTED: _ClassVar[CameraResult.Result]
        RESULT_UNAVAILABLE: _ClassVar[CameraResult.Result]
        RESULT_CAMERA_ID_INVALID: _ClassVar[CameraResult.Result]
        RESULT_ACTION_UNSUPPORTED: _ClassVar[CameraResult.Result]

    RESULT_UNKNOWN: CameraResult.Result
    RESULT_SUCCESS: CameraResult.Result
    RESULT_IN_PROGRESS: CameraResult.Result
    RESULT_BUSY: CameraResult.Result
    RESULT_DENIED: CameraResult.Result
    RESULT_ERROR: CameraResult.Result
    RESULT_TIMEOUT: CameraResult.Result
    RESULT_WRONG_ARGUMENT: CameraResult.Result
    RESULT_NO_SYSTEM: CameraResult.Result
    RESULT_PROTOCOL_UNSUPPORTED: CameraResult.Result
    RESULT_UNAVAILABLE: CameraResult.Result
    RESULT_CAMERA_ID_INVALID: CameraResult.Result
    RESULT_ACTION_UNSUPPORTED: CameraResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: CameraResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[CameraResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class Position(_message.Message):
    __slots__ = (
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
        "relative_altitude_m",
    )
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    RELATIVE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    relative_altitude_m: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        relative_altitude_m: _Optional[float] = ...,
    ) -> None: ...

class Quaternion(_message.Message):
    __slots__ = ("w", "x", "y", "z")
    W_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    w: float
    x: float
    y: float
    z: float
    def __init__(
        self,
        w: _Optional[float] = ...,
        x: _Optional[float] = ...,
        y: _Optional[float] = ...,
        z: _Optional[float] = ...,
    ) -> None: ...

class EulerAngle(_message.Message):
    __slots__ = ("roll_deg", "pitch_deg", "yaw_deg")
    ROLL_DEG_FIELD_NUMBER: _ClassVar[int]
    PITCH_DEG_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    roll_deg: float
    pitch_deg: float
    yaw_deg: float
    def __init__(
        self,
        roll_deg: _Optional[float] = ...,
        pitch_deg: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
    ) -> None: ...

class CaptureInfo(_message.Message):
    __slots__ = (
        "component_id",
        "position",
        "attitude_quaternion",
        "attitude_euler_angle",
        "time_utc_us",
        "is_success",
        "index",
        "file_url",
    )
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    ATTITUDE_QUATERNION_FIELD_NUMBER: _ClassVar[int]
    ATTITUDE_EULER_ANGLE_FIELD_NUMBER: _ClassVar[int]
    TIME_UTC_US_FIELD_NUMBER: _ClassVar[int]
    IS_SUCCESS_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    position: Position
    attitude_quaternion: Quaternion
    attitude_euler_angle: EulerAngle
    time_utc_us: int
    is_success: bool
    index: int
    file_url: str
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        position: _Optional[_Union[Position, _Mapping]] = ...,
        attitude_quaternion: _Optional[_Union[Quaternion, _Mapping]] = ...,
        attitude_euler_angle: _Optional[_Union[EulerAngle, _Mapping]] = ...,
        time_utc_us: _Optional[int] = ...,
        is_success: bool = ...,
        index: _Optional[int] = ...,
        file_url: _Optional[str] = ...,
    ) -> None: ...

class Information(_message.Message):
    __slots__ = (
        "component_id",
        "vendor_name",
        "model_name",
        "focal_length_mm",
        "horizontal_sensor_size_mm",
        "vertical_sensor_size_mm",
        "horizontal_resolution_px",
        "vertical_resolution_px",
    )
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_NAME_FIELD_NUMBER: _ClassVar[int]
    FOCAL_LENGTH_MM_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_SENSOR_SIZE_MM_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_SENSOR_SIZE_MM_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_RESOLUTION_PX_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_RESOLUTION_PX_FIELD_NUMBER: _ClassVar[int]
    component_id: int
    vendor_name: str
    model_name: str
    focal_length_mm: float
    horizontal_sensor_size_mm: float
    vertical_sensor_size_mm: float
    horizontal_resolution_px: int
    vertical_resolution_px: int
    def __init__(
        self,
        component_id: _Optional[int] = ...,
        vendor_name: _Optional[str] = ...,
        model_name: _Optional[str] = ...,
        focal_length_mm: _Optional[float] = ...,
        horizontal_sensor_size_mm: _Optional[float] = ...,
        vertical_sensor_size_mm: _Optional[float] = ...,
        horizontal_resolution_px: _Optional[int] = ...,
        vertical_resolution_px: _Optional[int] = ...,
    ) -> None: ...

class CameraList(_message.Message):
    __slots__ = ("cameras",)
    CAMERAS_FIELD_NUMBER: _ClassVar[int]
    cameras: _containers.RepeatedCompositeFieldContainer[Information]
    def __init__(
        self, cameras: _Optional[_Iterable[_Union[Information, _Mapping]]] = ...
    ) -> None: ...
