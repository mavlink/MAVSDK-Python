from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UploadMissionRequest(_message.Message):
    __slots__ = ("mission_items",)
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self, mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...
    ) -> None: ...

class UploadMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeUploadMissionWithProgressRequest(_message.Message):
    __slots__ = ("mission_plan",)
    MISSION_PLAN_FIELD_NUMBER: _ClassVar[int]
    mission_plan: MissionPlan
    def __init__(
        self, mission_plan: _Optional[_Union[MissionPlan, _Mapping]] = ...
    ) -> None: ...

class UploadMissionWithProgressResponse(_message.Message):
    __slots__ = ("mission_raw_result", "progress_data")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    progress_data: ProgressData
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class UploadGeofenceRequest(_message.Message):
    __slots__ = ("mission_items",)
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self, mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...
    ) -> None: ...

class UploadGeofenceResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class UploadRallyPointsRequest(_message.Message):
    __slots__ = ("mission_items",)
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self, mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...
    ) -> None: ...

class UploadRallyPointsResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class CancelMissionUploadRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelMissionUploadResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class DownloadMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DownloadMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result", "mission_items")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...,
    ) -> None: ...

class DownloadGeofenceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DownloadGeofenceResponse(_message.Message):
    __slots__ = ("mission_raw_result", "geofence_items")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    GEOFENCE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    geofence_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        geofence_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...,
    ) -> None: ...

class DownloadRallypointsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DownloadRallypointsResponse(_message.Message):
    __slots__ = ("mission_raw_result", "rallypoint_items")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    RALLYPOINT_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    rallypoint_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        rallypoint_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...,
    ) -> None: ...

class CancelMissionDownloadRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelMissionDownloadResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class StartMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class PauseMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PauseMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class ClearMissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ClearMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
    ) -> None: ...

class SetCurrentMissionItemRequest(_message.Message):
    __slots__ = ("index",)
    INDEX_FIELD_NUMBER: _ClassVar[int]
    index: int
    def __init__(self, index: _Optional[int] = ...) -> None: ...

class SetCurrentMissionItemResponse(_message.Message):
    __slots__ = ("mission_raw_result",)
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    def __init__(
        self, mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...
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

class SubscribeMissionChangedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MissionChangedResponse(_message.Message):
    __slots__ = ("mission_changed",)
    MISSION_CHANGED_FIELD_NUMBER: _ClassVar[int]
    mission_changed: bool
    def __init__(self, mission_changed: bool = ...) -> None: ...

class SubscribeGeofenceChangedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GeofenceChangedResponse(_message.Message):
    __slots__ = ("geofence_changed",)
    GEOFENCE_CHANGED_FIELD_NUMBER: _ClassVar[int]
    geofence_changed: bool
    def __init__(self, geofence_changed: bool = ...) -> None: ...

class SubscribeRallyPointsChangedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RallyPointsChangedResponse(_message.Message):
    __slots__ = ("rally_points_changed",)
    RALLY_POINTS_CHANGED_FIELD_NUMBER: _ClassVar[int]
    rally_points_changed: bool
    def __init__(self, rally_points_changed: bool = ...) -> None: ...

class ImportQgroundcontrolMissionRequest(_message.Message):
    __slots__ = ("qgc_plan_path",)
    QGC_PLAN_PATH_FIELD_NUMBER: _ClassVar[int]
    qgc_plan_path: str
    def __init__(self, qgc_plan_path: _Optional[str] = ...) -> None: ...

class ImportQgroundcontrolMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result", "mission_import_data")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_IMPORT_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    mission_import_data: MissionImportData
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        mission_import_data: _Optional[_Union[MissionImportData, _Mapping]] = ...,
    ) -> None: ...

class ImportQgroundcontrolMissionFromStringRequest(_message.Message):
    __slots__ = ("qgc_plan",)
    QGC_PLAN_FIELD_NUMBER: _ClassVar[int]
    qgc_plan: str
    def __init__(self, qgc_plan: _Optional[str] = ...) -> None: ...

class ImportQgroundcontrolMissionFromStringResponse(_message.Message):
    __slots__ = ("mission_raw_result", "mission_import_data")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_IMPORT_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    mission_import_data: MissionImportData
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        mission_import_data: _Optional[_Union[MissionImportData, _Mapping]] = ...,
    ) -> None: ...

class ImportMissionPlannerMissionRequest(_message.Message):
    __slots__ = ("mission_planner_path",)
    MISSION_PLANNER_PATH_FIELD_NUMBER: _ClassVar[int]
    mission_planner_path: str
    def __init__(self, mission_planner_path: _Optional[str] = ...) -> None: ...

class ImportMissionPlannerMissionResponse(_message.Message):
    __slots__ = ("mission_raw_result", "mission_import_data")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_IMPORT_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    mission_import_data: MissionImportData
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        mission_import_data: _Optional[_Union[MissionImportData, _Mapping]] = ...,
    ) -> None: ...

class ImportMissionPlannerMissionFromStringRequest(_message.Message):
    __slots__ = ("mission_planner_mission",)
    MISSION_PLANNER_MISSION_FIELD_NUMBER: _ClassVar[int]
    mission_planner_mission: str
    def __init__(self, mission_planner_mission: _Optional[str] = ...) -> None: ...

class ImportMissionPlannerMissionFromStringResponse(_message.Message):
    __slots__ = ("mission_raw_result", "mission_import_data")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    MISSION_IMPORT_DATA_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    mission_import_data: MissionImportData
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        mission_import_data: _Optional[_Union[MissionImportData, _Mapping]] = ...,
    ) -> None: ...

class IsMissionFinishedRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class IsMissionFinishedResponse(_message.Message):
    __slots__ = ("mission_raw_result", "is_finished")
    MISSION_RAW_RESULT_FIELD_NUMBER: _ClassVar[int]
    IS_FINISHED_FIELD_NUMBER: _ClassVar[int]
    mission_raw_result: MissionRawResult
    is_finished: bool
    def __init__(
        self,
        mission_raw_result: _Optional[_Union[MissionRawResult, _Mapping]] = ...,
        is_finished: bool = ...,
    ) -> None: ...

class MissionItem(_message.Message):
    __slots__ = (
        "seq",
        "frame",
        "command",
        "current",
        "autocontinue",
        "param1",
        "param2",
        "param3",
        "param4",
        "x",
        "y",
        "z",
        "mission_type",
    )
    SEQ_FIELD_NUMBER: _ClassVar[int]
    FRAME_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    AUTOCONTINUE_FIELD_NUMBER: _ClassVar[int]
    PARAM1_FIELD_NUMBER: _ClassVar[int]
    PARAM2_FIELD_NUMBER: _ClassVar[int]
    PARAM3_FIELD_NUMBER: _ClassVar[int]
    PARAM4_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    MISSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    seq: int
    frame: int
    command: int
    current: int
    autocontinue: int
    param1: float
    param2: float
    param3: float
    param4: float
    x: int
    y: int
    z: float
    mission_type: int
    def __init__(
        self,
        seq: _Optional[int] = ...,
        frame: _Optional[int] = ...,
        command: _Optional[int] = ...,
        current: _Optional[int] = ...,
        autocontinue: _Optional[int] = ...,
        param1: _Optional[float] = ...,
        param2: _Optional[float] = ...,
        param3: _Optional[float] = ...,
        param4: _Optional[float] = ...,
        x: _Optional[int] = ...,
        y: _Optional[int] = ...,
        z: _Optional[float] = ...,
        mission_type: _Optional[int] = ...,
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

class MissionImportData(_message.Message):
    __slots__ = ("mission_items", "geofence_items", "rally_items")
    MISSION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    GEOFENCE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    RALLY_ITEMS_FIELD_NUMBER: _ClassVar[int]
    mission_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    geofence_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    rally_items: _containers.RepeatedCompositeFieldContainer[MissionItem]
    def __init__(
        self,
        mission_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...,
        geofence_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...,
        rally_items: _Optional[_Iterable[_Union[MissionItem, _Mapping]]] = ...,
    ) -> None: ...

class MissionRawResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[MissionRawResult.Result]
        RESULT_SUCCESS: _ClassVar[MissionRawResult.Result]
        RESULT_ERROR: _ClassVar[MissionRawResult.Result]
        RESULT_TOO_MANY_MISSION_ITEMS: _ClassVar[MissionRawResult.Result]
        RESULT_BUSY: _ClassVar[MissionRawResult.Result]
        RESULT_TIMEOUT: _ClassVar[MissionRawResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[MissionRawResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[MissionRawResult.Result]
        RESULT_NO_MISSION_AVAILABLE: _ClassVar[MissionRawResult.Result]
        RESULT_TRANSFER_CANCELLED: _ClassVar[MissionRawResult.Result]
        RESULT_FAILED_TO_OPEN_QGC_PLAN: _ClassVar[MissionRawResult.Result]
        RESULT_FAILED_TO_PARSE_QGC_PLAN: _ClassVar[MissionRawResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[MissionRawResult.Result]
        RESULT_DENIED: _ClassVar[MissionRawResult.Result]
        RESULT_MISSION_TYPE_NOT_CONSISTENT: _ClassVar[MissionRawResult.Result]
        RESULT_INVALID_SEQUENCE: _ClassVar[MissionRawResult.Result]
        RESULT_CURRENT_INVALID: _ClassVar[MissionRawResult.Result]
        RESULT_PROTOCOL_ERROR: _ClassVar[MissionRawResult.Result]
        RESULT_INT_MESSAGES_NOT_SUPPORTED: _ClassVar[MissionRawResult.Result]
        RESULT_FAILED_TO_OPEN_MISSION_PLANNER_PLAN: _ClassVar[MissionRawResult.Result]
        RESULT_FAILED_TO_PARSE_MISSION_PLANNER_PLAN: _ClassVar[MissionRawResult.Result]
        RESULT_NEXT: _ClassVar[MissionRawResult.Result]

    RESULT_UNKNOWN: MissionRawResult.Result
    RESULT_SUCCESS: MissionRawResult.Result
    RESULT_ERROR: MissionRawResult.Result
    RESULT_TOO_MANY_MISSION_ITEMS: MissionRawResult.Result
    RESULT_BUSY: MissionRawResult.Result
    RESULT_TIMEOUT: MissionRawResult.Result
    RESULT_INVALID_ARGUMENT: MissionRawResult.Result
    RESULT_UNSUPPORTED: MissionRawResult.Result
    RESULT_NO_MISSION_AVAILABLE: MissionRawResult.Result
    RESULT_TRANSFER_CANCELLED: MissionRawResult.Result
    RESULT_FAILED_TO_OPEN_QGC_PLAN: MissionRawResult.Result
    RESULT_FAILED_TO_PARSE_QGC_PLAN: MissionRawResult.Result
    RESULT_NO_SYSTEM: MissionRawResult.Result
    RESULT_DENIED: MissionRawResult.Result
    RESULT_MISSION_TYPE_NOT_CONSISTENT: MissionRawResult.Result
    RESULT_INVALID_SEQUENCE: MissionRawResult.Result
    RESULT_CURRENT_INVALID: MissionRawResult.Result
    RESULT_PROTOCOL_ERROR: MissionRawResult.Result
    RESULT_INT_MESSAGES_NOT_SUPPORTED: MissionRawResult.Result
    RESULT_FAILED_TO_OPEN_MISSION_PLANNER_PLAN: MissionRawResult.Result
    RESULT_FAILED_TO_PARSE_MISSION_PLANNER_PLAN: MissionRawResult.Result
    RESULT_NEXT: MissionRawResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: MissionRawResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[MissionRawResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class ProgressData(_message.Message):
    __slots__ = ("progress",)
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    progress: float
    def __init__(self, progress: _Optional[float] = ...) -> None: ...
