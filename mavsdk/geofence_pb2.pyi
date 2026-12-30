from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FenceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FENCE_TYPE_INCLUSION: _ClassVar[FenceType]
    FENCE_TYPE_EXCLUSION: _ClassVar[FenceType]

FENCE_TYPE_INCLUSION: FenceType
FENCE_TYPE_EXCLUSION: FenceType

class Point(_message.Message):
    __slots__ = ("latitude_deg", "longitude_deg")
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
    ) -> None: ...

class Polygon(_message.Message):
    __slots__ = ("points", "fence_type")
    POINTS_FIELD_NUMBER: _ClassVar[int]
    FENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    points: _containers.RepeatedCompositeFieldContainer[Point]
    fence_type: FenceType
    def __init__(
        self,
        points: _Optional[_Iterable[_Union[Point, _Mapping]]] = ...,
        fence_type: _Optional[_Union[FenceType, str]] = ...,
    ) -> None: ...

class Circle(_message.Message):
    __slots__ = ("point", "radius", "fence_type")
    POINT_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    FENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    point: Point
    radius: float
    fence_type: FenceType
    def __init__(
        self,
        point: _Optional[_Union[Point, _Mapping]] = ...,
        radius: _Optional[float] = ...,
        fence_type: _Optional[_Union[FenceType, str]] = ...,
    ) -> None: ...

class GeofenceData(_message.Message):
    __slots__ = ("polygons", "circles")
    POLYGONS_FIELD_NUMBER: _ClassVar[int]
    CIRCLES_FIELD_NUMBER: _ClassVar[int]
    polygons: _containers.RepeatedCompositeFieldContainer[Polygon]
    circles: _containers.RepeatedCompositeFieldContainer[Circle]
    def __init__(
        self,
        polygons: _Optional[_Iterable[_Union[Polygon, _Mapping]]] = ...,
        circles: _Optional[_Iterable[_Union[Circle, _Mapping]]] = ...,
    ) -> None: ...

class UploadGeofenceRequest(_message.Message):
    __slots__ = ("geofence_data",)
    GEOFENCE_DATA_FIELD_NUMBER: _ClassVar[int]
    geofence_data: GeofenceData
    def __init__(
        self, geofence_data: _Optional[_Union[GeofenceData, _Mapping]] = ...
    ) -> None: ...

class UploadGeofenceResponse(_message.Message):
    __slots__ = ("geofence_result",)
    GEOFENCE_RESULT_FIELD_NUMBER: _ClassVar[int]
    geofence_result: GeofenceResult
    def __init__(
        self, geofence_result: _Optional[_Union[GeofenceResult, _Mapping]] = ...
    ) -> None: ...

class DownloadGeofenceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DownloadGeofenceResponse(_message.Message):
    __slots__ = ("geofence_result", "geofence_data")
    GEOFENCE_RESULT_FIELD_NUMBER: _ClassVar[int]
    GEOFENCE_DATA_FIELD_NUMBER: _ClassVar[int]
    geofence_result: GeofenceResult
    geofence_data: GeofenceData
    def __init__(
        self,
        geofence_result: _Optional[_Union[GeofenceResult, _Mapping]] = ...,
        geofence_data: _Optional[_Union[GeofenceData, _Mapping]] = ...,
    ) -> None: ...

class ClearGeofenceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ClearGeofenceResponse(_message.Message):
    __slots__ = ("geofence_result",)
    GEOFENCE_RESULT_FIELD_NUMBER: _ClassVar[int]
    geofence_result: GeofenceResult
    def __init__(
        self, geofence_result: _Optional[_Union[GeofenceResult, _Mapping]] = ...
    ) -> None: ...

class GeofenceResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[GeofenceResult.Result]
        RESULT_SUCCESS: _ClassVar[GeofenceResult.Result]
        RESULT_ERROR: _ClassVar[GeofenceResult.Result]
        RESULT_TOO_MANY_GEOFENCE_ITEMS: _ClassVar[GeofenceResult.Result]
        RESULT_BUSY: _ClassVar[GeofenceResult.Result]
        RESULT_TIMEOUT: _ClassVar[GeofenceResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[GeofenceResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[GeofenceResult.Result]

    RESULT_UNKNOWN: GeofenceResult.Result
    RESULT_SUCCESS: GeofenceResult.Result
    RESULT_ERROR: GeofenceResult.Result
    RESULT_TOO_MANY_GEOFENCE_ITEMS: GeofenceResult.Result
    RESULT_BUSY: GeofenceResult.Result
    RESULT_TIMEOUT: GeofenceResult.Result
    RESULT_INVALID_ARGUMENT: GeofenceResult.Result
    RESULT_NO_SYSTEM: GeofenceResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: GeofenceResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[GeofenceResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
