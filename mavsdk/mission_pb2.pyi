from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UploadMissionRequest(_message.Message):
    __slots__ = ("mission_plan",)
    MISSION_PLAN_FIELD_NUMBER: _ClassVar[int]
    mission_plan: MissionPlan
    def __init__(
        self, mission_plan: _Optional[_Union[MissionPlan, _Mapping]] = ...
    ) -> None: ...

class UploadMissionResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeUploadMissionWithProgressRequest(_message.Message):
    __slots__ = ("mission_plan",)
    MISSION_PLAN_FIELD_NUMBER: _ClassVar[int]
    mission_plan: MissionPlan
    def __init__(
        self, mission_plan: _Optional[_Union[MissionPlan, _Mapping]] = ...
    ) -> None: ...

class UploadMissionWithProgressResponse(_message.Message):
    __slots__ = ("mission_result", "progress_data")
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    progress_data: ProgressData
    def __init__(
        self,
        mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class CancelMissionUploadRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelMissionUploadResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class DownloadMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DownloadMissionResponse(_message.Message):
    __slots__ = ("mission_result", "mission_plan")
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_PLAN_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    mission_plan: MissionPlan
    def __init__(
        self,
        mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...,
        mission_plan: _Optional[_Union[MissionPlan, _Mapping]] = ...,
    ) -> None: ...

class SubscribeDownloadMissionWithProgressRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DownloadMissionWithProgressResponse(_message.Message):
    __slots__ = ("mission_result", "progress_data")
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    progress_data: ProgressDataOrMission
    def __init__(
        self,
        mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressDataOrMission, _Mapping]] = ...,
    ) -> None: ...

class CancelMissionDownloadRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelMissionDownloadResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class StartMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartMissionResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class PauseMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PauseMissionResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class ClearMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ClearMissionResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class SetCurrentMissionItemRequest(_message.Message):
    __slots__ = ("index",)
    INDEX_FIELD_NUMBER: _ClassVar[int]
    index: int
    def __init__(self, index: _Optional[int] = ...) -> None: ...

class SetCurrentMissionItemResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class IsMissionFinishedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class IsMissionFinishedResponse(_message.Message):
    __slots__ = ("mission_result", "is_finished")
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    IS_FINISHED_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    is_finished: bool
    def __init__(
        self,
        mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...,
        is_finished: bool = ...,
    ) -> None: ...

class SubscribeMissionProgressRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MissionProgressResponse(_message.Message):
    __slots__ = ("mission_progress",)
    MISSION_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    mission_progress: MissionProgress
    def __init__(
        self, mission_progress: _Optional[_Union[MissionProgress, _Mapping]] = ...
    ) -> None: ...

class GetReturnToLaunchAfterMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetReturnToLaunchAfterMissionResponse(_message.Message):
    __slots__ = ("mission_result", "enable")
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    enable: bool
    def __init__(
        self,
        mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...,
        enable: bool = ...,
    ) -> None: ...

class SetReturnToLaunchAfterMissionRequest(_message.Message):
    __slots__ = ("enable",)
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    enable: bool
    def __init__(self, enable: bool = ...) -> None: ...

class SetReturnToLaunchAfterMissionResponse(_message.Message):
    __slots__ = ("mission_result",)
    MISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_result: MissionResult
    def __init__(
        self, mission_result: _Optional[_Union[MissionResult, _Mapping]] = ...
    ) -> None: ...

class MissionItem(_message.Message):
    __slots__ = (
        "latitude_deg",
        "longitude_deg",
        "relative_altitude_m",
        "speed_m_s",
        "is_fly_through",
        "gimbal_pitch_deg",
        "gimbal_yaw_deg",
        "camera_action",
        "loiter_time_s",
        "camera_photo_interval_s",
        "acceptance_radius_m",
        "yaw_deg",
        "camera_photo_distance_m",
        "vehicle_action",
    )
    class CameraAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        CAMERA_ACTION_NONE: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_TAKE_PHOTO: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_START_PHOTO_INTERVAL: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_STOP_PHOTO_INTERVAL: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_START_VIDEO: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_STOP_VIDEO: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_START_PHOTO_DISTANCE: _ClassVar[MissionItem.CameraAction]
        CAMERA_ACTION_STOP_PHOTO_DISTANCE: _ClassVar[MissionItem.CameraAction]

    CAMERA_ACTION_NONE: MissionItem.CameraAction
    CAMERA_ACTION_TAKE_PHOTO: MissionItem.CameraAction
    CAMERA_ACTION_START_PHOTO_INTERVAL: MissionItem.CameraAction
    CAMERA_ACTION_STOP_PHOTO_INTERVAL: MissionItem.CameraAction
    CAMERA_ACTION_START_VIDEO: MissionItem.CameraAction
    CAMERA_ACTION_STOP_VIDEO: MissionItem.CameraAction
    CAMERA_ACTION_START_PHOTO_DISTANCE: MissionItem.CameraAction
    CAMERA_ACTION_STOP_PHOTO_DISTANCE: MissionItem.CameraAction
    class VehicleAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VEHICLE_ACTION_NONE: _ClassVar[MissionItem.VehicleAction]
        VEHICLE_ACTION_TAKEOFF: _ClassVar[MissionItem.VehicleAction]
        VEHICLE_ACTION_LAND: _ClassVar[MissionItem.VehicleAction]
        VEHICLE_ACTION_TRANSITION_TO_FW: _ClassVar[MissionItem.VehicleAction]
        VEHICLE_ACTION_TRANSITION_TO_MC: _ClassVar[MissionItem.VehicleAction]

    VEHICLE_ACTION_NONE: MissionItem.VehicleAction
    VEHICLE_ACTION_TAKEOFF: MissionItem.VehicleAction
    VEHICLE_ACTION_LAND: MissionItem.VehicleAction
    VEHICLE_ACTION_TRANSITION_TO_FW: MissionItem.VehicleAction
    VEHICLE_ACTION_TRANSITION_TO_MC: MissionItem.VehicleAction
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    RELATIVE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    SPEED_M_S_FIELD_NUMBER: _ClassVar[int]
    IS_FLY_THROUGH_FIELD_NUMBER: _ClassVar[int]
    GIMBAL_PITCH_DEG_FIELD_NUMBER: _ClassVar[int]
    GIMBAL_YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    CAMERA_ACTION_FIELD_NUMBER: _ClassVar[int]
    LOITER_TIME_S_FIELD_NUMBER: _ClassVar[int]
    CAMERA_PHOTO_INTERVAL_S_FIELD_NUMBER: _ClassVar[int]
    ACCEPTANCE_RADIUS_M_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    CAMERA_PHOTO_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_ACTION_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    relative_altitude_m: float
    speed_m_s: float
    is_fly_through: bool
    gimbal_pitch_deg: float
    gimbal_yaw_deg: float
    camera_action: MissionItem.CameraAction
    loiter_time_s: float
    camera_photo_interval_s: float
    acceptance_radius_m: float
    yaw_deg: float
    camera_photo_distance_m: float
    vehicle_action: MissionItem.VehicleAction
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        relative_altitude_m: _Optional[float] = ...,
        speed_m_s: _Optional[float] = ...,
        is_fly_through: bool = ...,
        gimbal_pitch_deg: _Optional[float] = ...,
        gimbal_yaw_deg: _Optional[float] = ...,
        camera_action: _Optional[_Union[MissionItem.CameraAction, str]] = ...,
        loiter_time_s: _Optional[float] = ...,
        camera_photo_interval_s: _Optional[float] = ...,
        acceptance_radius_m: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
        camera_photo_distance_m: _Optional[float] = ...,
        vehicle_action: _Optional[_Union[MissionItem.VehicleAction, str]] = ...,
    ) -> None: ...

class MissionPlan(_message.Message):
    __slots__ = ("mission_items",)
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self, mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...
    ) -> None: ...

class MissionProgress(_message.Message):
    __slots__ = ("current", "total")
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    current: int
    total: int
    def __init__(
        self, current: _Optional[int] = ..., total: _Optional[int] = ...
    ) -> None: ...

class MissionResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[MissionResult.Result]
        RESULT_SUCCESS: _ClassVar[MissionResult.Result]
        RESULT_ERROR: _ClassVar[MissionResult.Result]
        RESULT_TOO_MANY_MISSION_ITEMS: _ClassVar[MissionResult.Result]
        RESULT_BUSY: _ClassVar[MissionResult.Result]
        RESULT_TIMEOUT: _ClassVar[MissionResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[MissionResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[MissionResult.Result]
        RESULT_NO_MISSION_AVAILABLE: _ClassVar[MissionResult.Result]
        RESULT_UNSUPPORTED_MISSION_CMD: _ClassVar[MissionResult.Result]
        RESULT_TRANSFER_CANCELLED: _ClassVar[MissionResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[MissionResult.Result]
        RESULT_NEXT: _ClassVar[MissionResult.Result]
        RESULT_DENIED: _ClassVar[MissionResult.Result]
        RESULT_PROTOCOL_ERROR: _ClassVar[MissionResult.Result]
        RESULT_INT_MESSAGES_NOT_SUPPORTED: _ClassVar[MissionResult.Result]

    RESULT_UNKNOWN: MissionResult.Result
    RESULT_SUCCESS: MissionResult.Result
    RESULT_ERROR: MissionResult.Result
    RESULT_TOO_MANY_MISSION_ITEMS: MissionResult.Result
    RESULT_BUSY: MissionResult.Result
    RESULT_TIMEOUT: MissionResult.Result
    RESULT_INVALID_ARGUMENT: MissionResult.Result
    RESULT_UNSUPPORTED: MissionResult.Result
    RESULT_NO_MISSION_AVAILABLE: MissionResult.Result
    RESULT_UNSUPPORTED_MISSION_CMD: MissionResult.Result
    RESULT_TRANSFER_CANCELLED: MissionResult.Result
    RESULT_NO_SYSTEM: MissionResult.Result
    RESULT_NEXT: MissionResult.Result
    RESULT_DENIED: MissionResult.Result
    RESULT_PROTOCOL_ERROR: MissionResult.Result
    RESULT_INT_MESSAGES_NOT_SUPPORTED: MissionResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: MissionResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[MissionResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class ProgressData(_message.Message):
    __slots__ = ("progress",)
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    progress: float
    def __init__(self, progress: _Optional[float] = ...) -> None: ...

class ProgressDataOrMission(_message.Message):
    __slots__ = ("has_progress", "progress", "has_mission", "mission_plan")
    HAS_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    HAS_MISSION_FIELD_NUMBER: _ClassVar[int]
    MISSION_PLAN_FIELD_NUMBER: _ClassVar[int]
    has_progress: bool
    progress: float
    has_mission: bool
    mission_plan: MissionPlan
    def __init__(
        self,
        has_progress: bool = ...,
        progress: _Optional[float] = ...,
        has_mission: bool = ...,
        mission_plan: _Optional[_Union[MissionPlan, _Mapping]] = ...,
    ) -> None: ...
