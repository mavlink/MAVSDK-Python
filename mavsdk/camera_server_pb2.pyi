from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CameraFeedback(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CAMERA_FEEDBACK_UNKNOWN: _ClassVar[CameraFeedback]
    CAMERA_FEEDBACK_OK: _ClassVar[CameraFeedback]
    CAMERA_FEEDBACK_BUSY: _ClassVar[CameraFeedback]
    CAMERA_FEEDBACK_FAILED: _ClassVar[CameraFeedback]

class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODE_UNKNOWN: _ClassVar[Mode]
    MODE_PHOTO: _ClassVar[Mode]
    MODE_VIDEO: _ClassVar[Mode]

CAMERA_FEEDBACK_UNKNOWN: CameraFeedback
CAMERA_FEEDBACK_OK: CameraFeedback
CAMERA_FEEDBACK_BUSY: CameraFeedback
CAMERA_FEEDBACK_FAILED: CameraFeedback
MODE_UNKNOWN: Mode
MODE_PHOTO: Mode
MODE_VIDEO: Mode

class SetInformationRequest(_message.Message):
    __slots__ = ("information",)
    INFORMATION_FIELD_NUMBER: _ClassVar[int]
    information: Information
    def __init__(
        self, information: _Optional[_Union[Information, _Mapping]] = ...
    ) -> None: ...

class SetInformationResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetVideoStreamingRequest(_message.Message):
    __slots__ = ("video_streaming",)
    VIDEO_STREAMING_FIELD_NUMBER: _ClassVar[int]
    video_streaming: VideoStreaming
    def __init__(
        self, video_streaming: _Optional[_Union[VideoStreaming, _Mapping]] = ...
    ) -> None: ...

class SetVideoStreamingResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetInProgressRequest(_message.Message):
    __slots__ = ("in_progress",)
    IN_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    in_progress: bool
    def __init__(self, in_progress: bool = ...) -> None: ...

class SetInProgressResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeTakePhotoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TakePhotoResponse(_message.Message):
    __slots__ = ("index",)
    INDEX_FIELD_NUMBER: _ClassVar[int]
    index: int
    def __init__(self, index: _Optional[int] = ...) -> None: ...

class RespondTakePhotoRequest(_message.Message):
    __slots__ = ("take_photo_feedback", "capture_info")
    TAKE_PHOTO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_INFO_FIELD_NUMBER: _ClassVar[int]
    take_photo_feedback: CameraFeedback
    capture_info: CaptureInfo
    def __init__(
        self,
        take_photo_feedback: _Optional[_Union[CameraFeedback, str]] = ...,
        capture_info: _Optional[_Union[CaptureInfo, _Mapping]] = ...,
    ) -> None: ...

class RespondTakePhotoResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeStartVideoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartVideoResponse(_message.Message):
    __slots__ = ("stream_id",)
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    stream_id: int
    def __init__(self, stream_id: _Optional[int] = ...) -> None: ...

class RespondStartVideoRequest(_message.Message):
    __slots__ = ("start_video_feedback",)
    START_VIDEO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    start_video_feedback: CameraFeedback
    def __init__(
        self, start_video_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondStartVideoResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeStopVideoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopVideoResponse(_message.Message):
    __slots__ = ("stream_id",)
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    stream_id: int
    def __init__(self, stream_id: _Optional[int] = ...) -> None: ...

class RespondStopVideoRequest(_message.Message):
    __slots__ = ("stop_video_feedback",)
    STOP_VIDEO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    stop_video_feedback: CameraFeedback
    def __init__(
        self, stop_video_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondStopVideoResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeStartVideoStreamingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartVideoStreamingResponse(_message.Message):
    __slots__ = ("stream_id",)
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    stream_id: int
    def __init__(self, stream_id: _Optional[int] = ...) -> None: ...

class RespondStartVideoStreamingRequest(_message.Message):
    __slots__ = ("start_video_streaming_feedback",)
    START_VIDEO_STREAMING_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    start_video_streaming_feedback: CameraFeedback
    def __init__(
        self,
        start_video_streaming_feedback: _Optional[_Union[CameraFeedback, str]] = ...,
    ) -> None: ...

class RespondStartVideoStreamingResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeStopVideoStreamingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopVideoStreamingResponse(_message.Message):
    __slots__ = ("stream_id",)
    STREAM_ID_FIELD_NUMBER: _ClassVar[int]
    stream_id: int
    def __init__(self, stream_id: _Optional[int] = ...) -> None: ...

class RespondStopVideoStreamingRequest(_message.Message):
    __slots__ = ("stop_video_streaming_feedback",)
    STOP_VIDEO_STREAMING_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    stop_video_streaming_feedback: CameraFeedback
    def __init__(
        self,
        stop_video_streaming_feedback: _Optional[_Union[CameraFeedback, str]] = ...,
    ) -> None: ...

class RespondStopVideoStreamingResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeSetModeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetModeResponse(_message.Message):
    __slots__ = ("mode",)
    MODE_FIELD_NUMBER: _ClassVar[int]
    mode: Mode
    def __init__(self, mode: _Optional[_Union[Mode, str]] = ...) -> None: ...

class RespondSetModeRequest(_message.Message):
    __slots__ = ("set_mode_feedback",)
    SET_MODE_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    set_mode_feedback: CameraFeedback
    def __init__(
        self, set_mode_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondSetModeResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeStorageInformationRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StorageInformationResponse(_message.Message):
    __slots__ = ("storage_id",)
    STORAGE_ID_FIELD_NUMBER: _ClassVar[int]
    storage_id: int
    def __init__(self, storage_id: _Optional[int] = ...) -> None: ...

class RespondStorageInformationRequest(_message.Message):
    __slots__ = ("storage_information_feedback", "storage_information")
    STORAGE_INFORMATION_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    STORAGE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    storage_information_feedback: CameraFeedback
    storage_information: StorageInformation
    def __init__(
        self,
        storage_information_feedback: _Optional[_Union[CameraFeedback, str]] = ...,
        storage_information: _Optional[_Union[StorageInformation, _Mapping]] = ...,
    ) -> None: ...

class RespondStorageInformationResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeCaptureStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CaptureStatusResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondCaptureStatusRequest(_message.Message):
    __slots__ = ("capture_status_feedback", "capture_status")
    CAPTURE_STATUS_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_STATUS_FIELD_NUMBER: _ClassVar[int]
    capture_status_feedback: CameraFeedback
    capture_status: CaptureStatus
    def __init__(
        self,
        capture_status_feedback: _Optional[_Union[CameraFeedback, str]] = ...,
        capture_status: _Optional[_Union[CaptureStatus, _Mapping]] = ...,
    ) -> None: ...

class RespondCaptureStatusResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFormatStorageRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FormatStorageResponse(_message.Message):
    __slots__ = ("storage_id",)
    STORAGE_ID_FIELD_NUMBER: _ClassVar[int]
    storage_id: int
    def __init__(self, storage_id: _Optional[int] = ...) -> None: ...

class RespondFormatStorageRequest(_message.Message):
    __slots__ = ("format_storage_feedback",)
    FORMAT_STORAGE_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    format_storage_feedback: CameraFeedback
    def __init__(
        self, format_storage_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFormatStorageResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeResetSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ResetSettingsResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondResetSettingsRequest(_message.Message):
    __slots__ = ("reset_settings_feedback",)
    RESET_SETTINGS_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    reset_settings_feedback: CameraFeedback
    def __init__(
        self, reset_settings_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondResetSettingsResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeZoomInStartRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ZoomInStartResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondZoomInStartRequest(_message.Message):
    __slots__ = ("zoom_in_start_feedback",)
    ZOOM_IN_START_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    zoom_in_start_feedback: CameraFeedback
    def __init__(
        self, zoom_in_start_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondZoomInStartResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeZoomOutStartRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ZoomOutStartResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondZoomOutStartRequest(_message.Message):
    __slots__ = ("zoom_out_start_feedback",)
    ZOOM_OUT_START_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    zoom_out_start_feedback: CameraFeedback
    def __init__(
        self, zoom_out_start_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondZoomOutStartResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeZoomStopRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ZoomStopResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondZoomStopRequest(_message.Message):
    __slots__ = ("zoom_stop_feedback",)
    ZOOM_STOP_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    zoom_stop_feedback: CameraFeedback
    def __init__(
        self, zoom_stop_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondZoomStopResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeZoomRangeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ZoomRangeResponse(_message.Message):
    __slots__ = ("factor",)
    FACTOR_FIELD_NUMBER: _ClassVar[int]
    factor: float
    def __init__(self, factor: _Optional[float] = ...) -> None: ...

class RespondZoomRangeRequest(_message.Message):
    __slots__ = ("zoom_range_feedback",)
    ZOOM_RANGE_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    zoom_range_feedback: CameraFeedback
    def __init__(
        self, zoom_range_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondZoomRangeResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusInStepRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusInStepResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusInStepRequest(_message.Message):
    __slots__ = ("focus_in_step_feedback",)
    FOCUS_IN_STEP_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_in_step_feedback: CameraFeedback
    def __init__(
        self, focus_in_step_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusInStepResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusOutStepRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusOutStepResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusOutStepRequest(_message.Message):
    __slots__ = ("focus_out_step_feedback",)
    FOCUS_OUT_STEP_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_out_step_feedback: CameraFeedback
    def __init__(
        self, focus_out_step_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusOutStepResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusInStartRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusInStartResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusInStartRequest(_message.Message):
    __slots__ = ("focus_in_start_feedback",)
    FOCUS_IN_START_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_in_start_feedback: CameraFeedback
    def __init__(
        self, focus_in_start_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusInStartResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusOutStartRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusOutStartResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusOutStartRequest(_message.Message):
    __slots__ = ("focus_out_start_feedback",)
    FOCUS_OUT_START_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_out_start_feedback: CameraFeedback
    def __init__(
        self, focus_out_start_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusOutStartResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusStopRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusStopResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusStopRequest(_message.Message):
    __slots__ = ("focus_stop_feedback",)
    FOCUS_STOP_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_stop_feedback: CameraFeedback
    def __init__(
        self, focus_stop_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusStopResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusRangeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusRangeResponse(_message.Message):
    __slots__ = ("focus_distance_m",)
    FOCUS_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    focus_distance_m: float
    def __init__(self, focus_distance_m: _Optional[float] = ...) -> None: ...

class RespondFocusRangeRequest(_message.Message):
    __slots__ = ("focus_range_feedback",)
    FOCUS_RANGE_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_range_feedback: CameraFeedback
    def __init__(
        self, focus_range_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusRangeResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusMetersRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusMetersResponse(_message.Message):
    __slots__ = ("focus_distance_m",)
    FOCUS_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    focus_distance_m: float
    def __init__(self, focus_distance_m: _Optional[float] = ...) -> None: ...

class RespondFocusMetersRequest(_message.Message):
    __slots__ = ("focus_meters_feedback",)
    FOCUS_METERS_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_meters_feedback: CameraFeedback
    def __init__(
        self, focus_meters_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusMetersResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusAutoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusAutoResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusAutoRequest(_message.Message):
    __slots__ = ("focus_auto_feedback",)
    FOCUS_AUTO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_auto_feedback: CameraFeedback
    def __init__(
        self, focus_auto_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusAutoResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusAutoSingleRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusAutoSingleResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusAutoSingleRequest(_message.Message):
    __slots__ = ("focus_auto_single_feedback",)
    FOCUS_AUTO_SINGLE_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_auto_single_feedback: CameraFeedback
    def __init__(
        self, focus_auto_single_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondFocusAutoSingleResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeFocusAutoContinuousRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FocusAutoContinuousResponse(_message.Message):
    __slots__ = ("reserved",)
    RESERVED_FIELD_NUMBER: _ClassVar[int]
    reserved: int
    def __init__(self, reserved: _Optional[int] = ...) -> None: ...

class RespondFocusAutoContinuousRequest(_message.Message):
    __slots__ = ("focus_auto_continuous_feedback",)
    FOCUS_AUTO_CONTINUOUS_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    focus_auto_continuous_feedback: CameraFeedback
    def __init__(
        self,
        focus_auto_continuous_feedback: _Optional[_Union[CameraFeedback, str]] = ...,
    ) -> None: ...

class RespondFocusAutoContinuousResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class Information(_message.Message):
    __slots__ = (
        "vendor_name",
        "model_name",
        "firmware_version",
        "focal_length_mm",
        "horizontal_sensor_size_mm",
        "vertical_sensor_size_mm",
        "horizontal_resolution_px",
        "vertical_resolution_px",
        "lens_id",
        "definition_file_version",
        "definition_file_uri",
        "image_in_video_mode_supported",
        "video_in_image_mode_supported",
    )
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_NAME_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    FOCAL_LENGTH_MM_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_SENSOR_SIZE_MM_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_SENSOR_SIZE_MM_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_RESOLUTION_PX_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_RESOLUTION_PX_FIELD_NUMBER: _ClassVar[int]
    LENS_ID_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_FILE_VERSION_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_FILE_URI_FIELD_NUMBER: _ClassVar[int]
    IMAGE_IN_VIDEO_MODE_SUPPORTED_FIELD_NUMBER: _ClassVar[int]
    VIDEO_IN_IMAGE_MODE_SUPPORTED_FIELD_NUMBER: _ClassVar[int]
    vendor_name: str
    model_name: str
    firmware_version: str
    focal_length_mm: float
    horizontal_sensor_size_mm: float
    vertical_sensor_size_mm: float
    horizontal_resolution_px: int
    vertical_resolution_px: int
    lens_id: int
    definition_file_version: int
    definition_file_uri: str
    image_in_video_mode_supported: bool
    video_in_image_mode_supported: bool
    def __init__(
        self,
        vendor_name: _Optional[str] = ...,
        model_name: _Optional[str] = ...,
        firmware_version: _Optional[str] = ...,
        focal_length_mm: _Optional[float] = ...,
        horizontal_sensor_size_mm: _Optional[float] = ...,
        vertical_sensor_size_mm: _Optional[float] = ...,
        horizontal_resolution_px: _Optional[int] = ...,
        vertical_resolution_px: _Optional[int] = ...,
        lens_id: _Optional[int] = ...,
        definition_file_version: _Optional[int] = ...,
        definition_file_uri: _Optional[str] = ...,
        image_in_video_mode_supported: bool = ...,
        video_in_image_mode_supported: bool = ...,
    ) -> None: ...

class VideoStreaming(_message.Message):
    __slots__ = ("has_rtsp_server", "rtsp_uri")
    HAS_RTSP_SERVER_FIELD_NUMBER: _ClassVar[int]
    RTSP_URI_FIELD_NUMBER: _ClassVar[int]
    has_rtsp_server: bool
    rtsp_uri: str
    def __init__(
        self, has_rtsp_server: bool = ..., rtsp_uri: _Optional[str] = ...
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

class CaptureInfo(_message.Message):
    __slots__ = (
        "position",
        "attitude_quaternion",
        "time_utc_us",
        "is_success",
        "index",
        "file_url",
    )
    POSITION_FIELD_NUMBER: _ClassVar[int]
    ATTITUDE_QUATERNION_FIELD_NUMBER: _ClassVar[int]
    TIME_UTC_US_FIELD_NUMBER: _ClassVar[int]
    IS_SUCCESS_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    position: Position
    attitude_quaternion: Quaternion
    time_utc_us: int
    is_success: bool
    index: int
    file_url: str
    def __init__(
        self,
        position: _Optional[_Union[Position, _Mapping]] = ...,
        attitude_quaternion: _Optional[_Union[Quaternion, _Mapping]] = ...,
        time_utc_us: _Optional[int] = ...,
        is_success: bool = ...,
        index: _Optional[int] = ...,
        file_url: _Optional[str] = ...,
    ) -> None: ...

class CameraServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[CameraServerResult.Result]
        RESULT_SUCCESS: _ClassVar[CameraServerResult.Result]
        RESULT_IN_PROGRESS: _ClassVar[CameraServerResult.Result]
        RESULT_BUSY: _ClassVar[CameraServerResult.Result]
        RESULT_DENIED: _ClassVar[CameraServerResult.Result]
        RESULT_ERROR: _ClassVar[CameraServerResult.Result]
        RESULT_TIMEOUT: _ClassVar[CameraServerResult.Result]
        RESULT_WRONG_ARGUMENT: _ClassVar[CameraServerResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[CameraServerResult.Result]

    RESULT_UNKNOWN: CameraServerResult.Result
    RESULT_SUCCESS: CameraServerResult.Result
    RESULT_IN_PROGRESS: CameraServerResult.Result
    RESULT_BUSY: CameraServerResult.Result
    RESULT_DENIED: CameraServerResult.Result
    RESULT_ERROR: CameraServerResult.Result
    RESULT_TIMEOUT: CameraServerResult.Result
    RESULT_WRONG_ARGUMENT: CameraServerResult.Result
    RESULT_NO_SYSTEM: CameraServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: CameraServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[CameraServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class StorageInformation(_message.Message):
    __slots__ = (
        "used_storage_mib",
        "available_storage_mib",
        "total_storage_mib",
        "storage_status",
        "storage_id",
        "storage_type",
        "read_speed_mib_s",
        "write_speed_mib_s",
    )
    class StorageStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STORAGE_STATUS_NOT_AVAILABLE: _ClassVar[StorageInformation.StorageStatus]
        STORAGE_STATUS_UNFORMATTED: _ClassVar[StorageInformation.StorageStatus]
        STORAGE_STATUS_FORMATTED: _ClassVar[StorageInformation.StorageStatus]
        STORAGE_STATUS_NOT_SUPPORTED: _ClassVar[StorageInformation.StorageStatus]

    STORAGE_STATUS_NOT_AVAILABLE: StorageInformation.StorageStatus
    STORAGE_STATUS_UNFORMATTED: StorageInformation.StorageStatus
    STORAGE_STATUS_FORMATTED: StorageInformation.StorageStatus
    STORAGE_STATUS_NOT_SUPPORTED: StorageInformation.StorageStatus
    class StorageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STORAGE_TYPE_UNKNOWN: _ClassVar[StorageInformation.StorageType]
        STORAGE_TYPE_USB_STICK: _ClassVar[StorageInformation.StorageType]
        STORAGE_TYPE_SD: _ClassVar[StorageInformation.StorageType]
        STORAGE_TYPE_MICROSD: _ClassVar[StorageInformation.StorageType]
        STORAGE_TYPE_HD: _ClassVar[StorageInformation.StorageType]
        STORAGE_TYPE_OTHER: _ClassVar[StorageInformation.StorageType]

    STORAGE_TYPE_UNKNOWN: StorageInformation.StorageType
    STORAGE_TYPE_USB_STICK: StorageInformation.StorageType
    STORAGE_TYPE_SD: StorageInformation.StorageType
    STORAGE_TYPE_MICROSD: StorageInformation.StorageType
    STORAGE_TYPE_HD: StorageInformation.StorageType
    STORAGE_TYPE_OTHER: StorageInformation.StorageType
    USED_STORAGE_MIB_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_STORAGE_MIB_FIELD_NUMBER: _ClassVar[int]
    TOTAL_STORAGE_MIB_FIELD_NUMBER: _ClassVar[int]
    STORAGE_STATUS_FIELD_NUMBER: _ClassVar[int]
    STORAGE_ID_FIELD_NUMBER: _ClassVar[int]
    STORAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    READ_SPEED_MIB_S_FIELD_NUMBER: _ClassVar[int]
    WRITE_SPEED_MIB_S_FIELD_NUMBER: _ClassVar[int]
    used_storage_mib: float
    available_storage_mib: float
    total_storage_mib: float
    storage_status: StorageInformation.StorageStatus
    storage_id: int
    storage_type: StorageInformation.StorageType
    read_speed_mib_s: float
    write_speed_mib_s: float
    def __init__(
        self,
        used_storage_mib: _Optional[float] = ...,
        available_storage_mib: _Optional[float] = ...,
        total_storage_mib: _Optional[float] = ...,
        storage_status: _Optional[_Union[StorageInformation.StorageStatus, str]] = ...,
        storage_id: _Optional[int] = ...,
        storage_type: _Optional[_Union[StorageInformation.StorageType, str]] = ...,
        read_speed_mib_s: _Optional[float] = ...,
        write_speed_mib_s: _Optional[float] = ...,
    ) -> None: ...

class CaptureStatus(_message.Message):
    __slots__ = (
        "image_interval_s",
        "recording_time_s",
        "available_capacity_mib",
        "image_status",
        "video_status",
        "image_count",
    )
    class ImageStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        IMAGE_STATUS_IDLE: _ClassVar[CaptureStatus.ImageStatus]
        IMAGE_STATUS_CAPTURE_IN_PROGRESS: _ClassVar[CaptureStatus.ImageStatus]
        IMAGE_STATUS_INTERVAL_IDLE: _ClassVar[CaptureStatus.ImageStatus]
        IMAGE_STATUS_INTERVAL_IN_PROGRESS: _ClassVar[CaptureStatus.ImageStatus]

    IMAGE_STATUS_IDLE: CaptureStatus.ImageStatus
    IMAGE_STATUS_CAPTURE_IN_PROGRESS: CaptureStatus.ImageStatus
    IMAGE_STATUS_INTERVAL_IDLE: CaptureStatus.ImageStatus
    IMAGE_STATUS_INTERVAL_IN_PROGRESS: CaptureStatus.ImageStatus
    class VideoStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VIDEO_STATUS_IDLE: _ClassVar[CaptureStatus.VideoStatus]
        VIDEO_STATUS_CAPTURE_IN_PROGRESS: _ClassVar[CaptureStatus.VideoStatus]

    VIDEO_STATUS_IDLE: CaptureStatus.VideoStatus
    VIDEO_STATUS_CAPTURE_IN_PROGRESS: CaptureStatus.VideoStatus
    IMAGE_INTERVAL_S_FIELD_NUMBER: _ClassVar[int]
    RECORDING_TIME_S_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_CAPACITY_MIB_FIELD_NUMBER: _ClassVar[int]
    IMAGE_STATUS_FIELD_NUMBER: _ClassVar[int]
    VIDEO_STATUS_FIELD_NUMBER: _ClassVar[int]
    IMAGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    image_interval_s: float
    recording_time_s: float
    available_capacity_mib: float
    image_status: CaptureStatus.ImageStatus
    video_status: CaptureStatus.VideoStatus
    image_count: int
    def __init__(
        self,
        image_interval_s: _Optional[float] = ...,
        recording_time_s: _Optional[float] = ...,
        available_capacity_mib: _Optional[float] = ...,
        image_status: _Optional[_Union[CaptureStatus.ImageStatus, str]] = ...,
        video_status: _Optional[_Union[CaptureStatus.VideoStatus, str]] = ...,
        image_count: _Optional[int] = ...,
    ) -> None: ...

class SetTrackingPointStatusRequest(_message.Message):
    __slots__ = ("tracked_point",)
    TRACKED_POINT_FIELD_NUMBER: _ClassVar[int]
    tracked_point: TrackPoint
    def __init__(
        self, tracked_point: _Optional[_Union[TrackPoint, _Mapping]] = ...
    ) -> None: ...

class SetTrackingPointStatusResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetTrackingRectangleStatusRequest(_message.Message):
    __slots__ = ("tracked_rectangle",)
    TRACKED_RECTANGLE_FIELD_NUMBER: _ClassVar[int]
    tracked_rectangle: TrackRectangle
    def __init__(
        self, tracked_rectangle: _Optional[_Union[TrackRectangle, _Mapping]] = ...
    ) -> None: ...

class SetTrackingRectangleStatusResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetTrackingOffStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetTrackingOffStatusResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeTrackingPointCommandRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TrackingPointCommandResponse(_message.Message):
    __slots__ = ("track_point",)
    TRACK_POINT_FIELD_NUMBER: _ClassVar[int]
    track_point: TrackPoint
    def __init__(
        self, track_point: _Optional[_Union[TrackPoint, _Mapping]] = ...
    ) -> None: ...

class SubscribeTrackingRectangleCommandRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TrackingRectangleCommandResponse(_message.Message):
    __slots__ = ("track_rectangle",)
    TRACK_RECTANGLE_FIELD_NUMBER: _ClassVar[int]
    track_rectangle: TrackRectangle
    def __init__(
        self, track_rectangle: _Optional[_Union[TrackRectangle, _Mapping]] = ...
    ) -> None: ...

class SubscribeTrackingOffCommandRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TrackingOffCommandResponse(_message.Message):
    __slots__ = ("dummy",)
    DUMMY_FIELD_NUMBER: _ClassVar[int]
    dummy: int
    def __init__(self, dummy: _Optional[int] = ...) -> None: ...

class RespondTrackingPointCommandRequest(_message.Message):
    __slots__ = ("stop_video_feedback",)
    STOP_VIDEO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    stop_video_feedback: CameraFeedback
    def __init__(
        self, stop_video_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondTrackingPointCommandResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class RespondTrackingRectangleCommandRequest(_message.Message):
    __slots__ = ("stop_video_feedback",)
    STOP_VIDEO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    stop_video_feedback: CameraFeedback
    def __init__(
        self, stop_video_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondTrackingRectangleCommandResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class RespondTrackingOffCommandRequest(_message.Message):
    __slots__ = ("stop_video_feedback",)
    STOP_VIDEO_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    stop_video_feedback: CameraFeedback
    def __init__(
        self, stop_video_feedback: _Optional[_Union[CameraFeedback, str]] = ...
    ) -> None: ...

class RespondTrackingOffCommandResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetPositionRequest(_message.Message):
    __slots__ = ("position",)
    POSITION_FIELD_NUMBER: _ClassVar[int]
    position: Position
    def __init__(
        self, position: _Optional[_Union[Position, _Mapping]] = ...
    ) -> None: ...

class SetPositionResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetAttitudeQuaternionRequest(_message.Message):
    __slots__ = ("attitude_quaternion",)
    ATTITUDE_QUATERNION_FIELD_NUMBER: _ClassVar[int]
    attitude_quaternion: Quaternion
    def __init__(
        self, attitude_quaternion: _Optional[_Union[Quaternion, _Mapping]] = ...
    ) -> None: ...

class SetAttitudeQuaternionResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetZoomFactorRequest(_message.Message):
    __slots__ = ("zoom_factor",)
    ZOOM_FACTOR_FIELD_NUMBER: _ClassVar[int]
    zoom_factor: float
    def __init__(self, zoom_factor: _Optional[float] = ...) -> None: ...

class SetZoomFactorResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class SetFieldOfViewRequest(_message.Message):
    __slots__ = ("horizontal_fov_deg", "vertical_fov_deg")
    HORIZONTAL_FOV_DEG_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_FOV_DEG_FIELD_NUMBER: _ClassVar[int]
    horizontal_fov_deg: float
    vertical_fov_deg: float
    def __init__(
        self,
        horizontal_fov_deg: _Optional[float] = ...,
        vertical_fov_deg: _Optional[float] = ...,
    ) -> None: ...

class SetFieldOfViewResponse(_message.Message):
    __slots__ = ("camera_server_result",)
    CAMERA_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    camera_server_result: CameraServerResult
    def __init__(
        self,
        camera_server_result: _Optional[_Union[CameraServerResult, _Mapping]] = ...,
    ) -> None: ...

class TrackPoint(_message.Message):
    __slots__ = ("point_x", "point_y", "radius")
    POINT_X_FIELD_NUMBER: _ClassVar[int]
    POINT_Y_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    point_x: float
    point_y: float
    radius: float
    def __init__(
        self,
        point_x: _Optional[float] = ...,
        point_y: _Optional[float] = ...,
        radius: _Optional[float] = ...,
    ) -> None: ...

class TrackRectangle(_message.Message):
    __slots__ = (
        "top_left_corner_x",
        "top_left_corner_y",
        "bottom_right_corner_x",
        "bottom_right_corner_y",
    )
    TOP_LEFT_CORNER_X_FIELD_NUMBER: _ClassVar[int]
    TOP_LEFT_CORNER_Y_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_RIGHT_CORNER_X_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_RIGHT_CORNER_Y_FIELD_NUMBER: _ClassVar[int]
    top_left_corner_x: float
    top_left_corner_y: float
    bottom_right_corner_x: float
    bottom_right_corner_y: float
    def __init__(
        self,
        top_left_corner_x: _Optional[float] = ...,
        top_left_corner_y: _Optional[float] = ...,
        bottom_right_corner_x: _Optional[float] = ...,
        bottom_right_corner_y: _Optional[float] = ...,
    ) -> None: ...
