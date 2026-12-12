from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Config(_message.Message):
    __slots__ = (
        "follow_height_m",
        "follow_distance_m",
        "responsiveness",
        "altitude_mode",
        "max_tangential_vel_m_s",
        "follow_angle_deg",
    )
    class FollowAltitudeMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FOLLOW_ALTITUDE_MODE_CONSTANT: _ClassVar[Config.FollowAltitudeMode]
        FOLLOW_ALTITUDE_MODE_TERRAIN: _ClassVar[Config.FollowAltitudeMode]
        FOLLOW_ALTITUDE_MODE_TARGET_GPS: _ClassVar[Config.FollowAltitudeMode]

    FOLLOW_ALTITUDE_MODE_CONSTANT: Config.FollowAltitudeMode
    FOLLOW_ALTITUDE_MODE_TERRAIN: Config.FollowAltitudeMode
    FOLLOW_ALTITUDE_MODE_TARGET_GPS: Config.FollowAltitudeMode
    FOLLOW_HEIGHT_M_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    RESPONSIVENESS_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_MODE_FIELD_NUMBER: _ClassVar[int]
    MAX_TANGENTIAL_VEL_M_S_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_ANGLE_DEG_FIELD_NUMBER: _ClassVar[int]
    follow_height_m: float
    follow_distance_m: float
    responsiveness: float
    altitude_mode: Config.FollowAltitudeMode
    max_tangential_vel_m_s: float
    follow_angle_deg: float
    def __init__(
        self,
        follow_height_m: _Optional[float] = ...,
        follow_distance_m: _Optional[float] = ...,
        responsiveness: _Optional[float] = ...,
        altitude_mode: _Optional[_Union[Config.FollowAltitudeMode, str]] = ...,
        max_tangential_vel_m_s: _Optional[float] = ...,
        follow_angle_deg: _Optional[float] = ...,
    ) -> None: ...

class TargetLocation(_message.Message):
    __slots__ = (
        "latitude_deg",
        "longitude_deg",
        "absolute_altitude_m",
        "velocity_x_m_s",
        "velocity_y_m_s",
        "velocity_z_m_s",
    )
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_X_M_S_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_Y_M_S_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_Z_M_S_FIELD_NUMBER: _ClassVar[int]
    latitude_deg: float
    longitude_deg: float
    absolute_altitude_m: float
    velocity_x_m_s: float
    velocity_y_m_s: float
    velocity_z_m_s: float
    def __init__(
        self,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        velocity_x_m_s: _Optional[float] = ...,
        velocity_y_m_s: _Optional[float] = ...,
        velocity_z_m_s: _Optional[float] = ...,
    ) -> None: ...

class GetConfigRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetConfigResponse(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: Config
    def __init__(self, config: _Optional[_Union[Config, _Mapping]] = ...) -> None: ...

class SetConfigRequest(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: Config
    def __init__(self, config: _Optional[_Union[Config, _Mapping]] = ...) -> None: ...

class SetConfigResponse(_message.Message):
    __slots__ = ("follow_me_result",)
    FOLLOW_ME_RESULT_FIELD_NUMBER: _ClassVar[int]
    follow_me_result: FollowMeResult
    def __init__(
        self, follow_me_result: _Optional[_Union[FollowMeResult, _Mapping]] = ...
    ) -> None: ...

class IsActiveRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class IsActiveResponse(_message.Message):
    __slots__ = ("is_active",)
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    is_active: bool
    def __init__(self, is_active: bool = ...) -> None: ...

class SetTargetLocationRequest(_message.Message):
    __slots__ = ("location",)
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    location: TargetLocation
    def __init__(
        self, location: _Optional[_Union[TargetLocation, _Mapping]] = ...
    ) -> None: ...

class SetTargetLocationResponse(_message.Message):
    __slots__ = ("follow_me_result",)
    FOLLOW_ME_RESULT_FIELD_NUMBER: _ClassVar[int]
    follow_me_result: FollowMeResult
    def __init__(
        self, follow_me_result: _Optional[_Union[FollowMeResult, _Mapping]] = ...
    ) -> None: ...

class GetLastLocationRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLastLocationResponse(_message.Message):
    __slots__ = ("location",)
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    location: TargetLocation
    def __init__(
        self, location: _Optional[_Union[TargetLocation, _Mapping]] = ...
    ) -> None: ...

class StartRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartResponse(_message.Message):
    __slots__ = ("follow_me_result",)
    FOLLOW_ME_RESULT_FIELD_NUMBER: _ClassVar[int]
    follow_me_result: FollowMeResult
    def __init__(
        self, follow_me_result: _Optional[_Union[FollowMeResult, _Mapping]] = ...
    ) -> None: ...

class StopRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopResponse(_message.Message):
    __slots__ = ("follow_me_result",)
    FOLLOW_ME_RESULT_FIELD_NUMBER: _ClassVar[int]
    follow_me_result: FollowMeResult
    def __init__(
        self, follow_me_result: _Optional[_Union[FollowMeResult, _Mapping]] = ...
    ) -> None: ...

class FollowMeResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[FollowMeResult.Result]
        RESULT_SUCCESS: _ClassVar[FollowMeResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[FollowMeResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[FollowMeResult.Result]
        RESULT_BUSY: _ClassVar[FollowMeResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[FollowMeResult.Result]
        RESULT_TIMEOUT: _ClassVar[FollowMeResult.Result]
        RESULT_NOT_ACTIVE: _ClassVar[FollowMeResult.Result]
        RESULT_SET_CONFIG_FAILED: _ClassVar[FollowMeResult.Result]

    RESULT_UNKNOWN: FollowMeResult.Result
    RESULT_SUCCESS: FollowMeResult.Result
    RESULT_NO_SYSTEM: FollowMeResult.Result
    RESULT_CONNECTION_ERROR: FollowMeResult.Result
    RESULT_BUSY: FollowMeResult.Result
    RESULT_COMMAND_DENIED: FollowMeResult.Result
    RESULT_TIMEOUT: FollowMeResult.Result
    RESULT_NOT_ACTIVE: FollowMeResult.Result
    RESULT_SET_CONFIG_FAILED: FollowMeResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: FollowMeResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[FollowMeResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
