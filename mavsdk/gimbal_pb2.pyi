from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GimbalMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GIMBAL_MODE_YAW_FOLLOW: _ClassVar[GimbalMode]
    GIMBAL_MODE_YAW_LOCK: _ClassVar[GimbalMode]

class ControlMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTROL_MODE_NONE: _ClassVar[ControlMode]
    CONTROL_MODE_PRIMARY: _ClassVar[ControlMode]
    CONTROL_MODE_SECONDARY: _ClassVar[ControlMode]

class SendMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SEND_MODE_ONCE: _ClassVar[SendMode]
    SEND_MODE_STREAM: _ClassVar[SendMode]

GIMBAL_MODE_YAW_FOLLOW: GimbalMode
GIMBAL_MODE_YAW_LOCK: GimbalMode
CONTROL_MODE_NONE: ControlMode
CONTROL_MODE_PRIMARY: ControlMode
CONTROL_MODE_SECONDARY: ControlMode
SEND_MODE_ONCE: SendMode
SEND_MODE_STREAM: SendMode

class SetAnglesRequest(_message.Message):
    __slots__ = (
        "gimbal_id",
        "roll_deg",
        "pitch_deg",
        "yaw_deg",
        "gimbal_mode",
        "send_mode",
    )
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    ROLL_DEG_FIELD_NUMBER: _ClassVar[int]
    PITCH_DEG_FIELD_NUMBER: _ClassVar[int]
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    GIMBAL_MODE_FIELD_NUMBER: _ClassVar[int]
    SEND_MODE_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    roll_deg: float
    pitch_deg: float
    yaw_deg: float
    gimbal_mode: GimbalMode
    send_mode: SendMode
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        roll_deg: _Optional[float] = ...,
        pitch_deg: _Optional[float] = ...,
        yaw_deg: _Optional[float] = ...,
        gimbal_mode: _Optional[_Union[GimbalMode, str]] = ...,
        send_mode: _Optional[_Union[SendMode, str]] = ...,
    ) -> None: ...

class SetAnglesResponse(_message.Message):
    __slots__ = ("gimbal_result",)
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    def __init__(
        self, gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...
    ) -> None: ...

class SetAngularRatesRequest(_message.Message):
    __slots__ = (
        "gimbal_id",
        "roll_rate_deg_s",
        "pitch_rate_deg_s",
        "yaw_rate_deg_s",
        "gimbal_mode",
        "send_mode",
    )
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    ROLL_RATE_DEG_S_FIELD_NUMBER: _ClassVar[int]
    PITCH_RATE_DEG_S_FIELD_NUMBER: _ClassVar[int]
    YAW_RATE_DEG_S_FIELD_NUMBER: _ClassVar[int]
    GIMBAL_MODE_FIELD_NUMBER: _ClassVar[int]
    SEND_MODE_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    roll_rate_deg_s: float
    pitch_rate_deg_s: float
    yaw_rate_deg_s: float
    gimbal_mode: GimbalMode
    send_mode: SendMode
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        roll_rate_deg_s: _Optional[float] = ...,
        pitch_rate_deg_s: _Optional[float] = ...,
        yaw_rate_deg_s: _Optional[float] = ...,
        gimbal_mode: _Optional[_Union[GimbalMode, str]] = ...,
        send_mode: _Optional[_Union[SendMode, str]] = ...,
    ) -> None: ...

class SetAngularRatesResponse(_message.Message):
    __slots__ = ("gimbal_result",)
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    def __init__(
        self, gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...
    ) -> None: ...

class SetRoiLocationRequest(_message.Message):
    __slots__ = ("gimbal_id", "latitude_deg", "longitude_deg", "altitude_m")
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    latitude_deg: float
    longitude_deg: float
    altitude_m: float
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        altitude_m: _Optional[float] = ...,
    ) -> None: ...

class SetRoiLocationResponse(_message.Message):
    __slots__ = ("gimbal_result",)
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    def __init__(
        self, gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...
    ) -> None: ...

class TakeControlRequest(_message.Message):
    __slots__ = ("gimbal_id", "control_mode")
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    CONTROL_MODE_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    control_mode: ControlMode
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        control_mode: _Optional[_Union[ControlMode, str]] = ...,
    ) -> None: ...

class TakeControlResponse(_message.Message):
    __slots__ = ("gimbal_result",)
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    def __init__(
        self, gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...
    ) -> None: ...

class ReleaseControlRequest(_message.Message):
    __slots__ = ("gimbal_id",)
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    def __init__(self, gimbal_id: _Optional[int] = ...) -> None: ...

class ReleaseControlResponse(_message.Message):
    __slots__ = ("gimbal_result",)
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    def __init__(
        self, gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeControlStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ControlStatusResponse(_message.Message):
    __slots__ = ("control_status",)
    CONTROL_STATUS_FIELD_NUMBER: _ClassVar[int]
    control_status: ControlStatus
    def __init__(
        self, control_status: _Optional[_Union[ControlStatus, _Mapping]] = ...
    ) -> None: ...

class GetControlStatusRequest(_message.Message):
    __slots__ = ("gimbal_id",)
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    def __init__(self, gimbal_id: _Optional[int] = ...) -> None: ...

class GetControlStatusResponse(_message.Message):
    __slots__ = ("gimbal_result", "control_status")
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    CONTROL_STATUS_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    control_status: ControlStatus
    def __init__(
        self,
        gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...,
        control_status: _Optional[_Union[ControlStatus, _Mapping]] = ...,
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

class AngularVelocityBody(_message.Message):
    __slots__ = ("roll_rad_s", "pitch_rad_s", "yaw_rad_s")
    ROLL_RAD_S_FIELD_NUMBER: _ClassVar[int]
    PITCH_RAD_S_FIELD_NUMBER: _ClassVar[int]
    YAW_RAD_S_FIELD_NUMBER: _ClassVar[int]
    roll_rad_s: float
    pitch_rad_s: float
    yaw_rad_s: float
    def __init__(
        self,
        roll_rad_s: _Optional[float] = ...,
        pitch_rad_s: _Optional[float] = ...,
        yaw_rad_s: _Optional[float] = ...,
    ) -> None: ...

class Attitude(_message.Message):
    __slots__ = (
        "gimbal_id",
        "euler_angle_forward",
        "quaternion_forward",
        "euler_angle_north",
        "quaternion_north",
        "angular_velocity",
        "timestamp_us",
    )
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    EULER_ANGLE_FORWARD_FIELD_NUMBER: _ClassVar[int]
    QUATERNION_FORWARD_FIELD_NUMBER: _ClassVar[int]
    EULER_ANGLE_NORTH_FIELD_NUMBER: _ClassVar[int]
    QUATERNION_NORTH_FIELD_NUMBER: _ClassVar[int]
    ANGULAR_VELOCITY_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_US_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    euler_angle_forward: EulerAngle
    quaternion_forward: Quaternion
    euler_angle_north: EulerAngle
    quaternion_north: Quaternion
    angular_velocity: AngularVelocityBody
    timestamp_us: int
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        euler_angle_forward: _Optional[_Union[EulerAngle, _Mapping]] = ...,
        quaternion_forward: _Optional[_Union[Quaternion, _Mapping]] = ...,
        euler_angle_north: _Optional[_Union[EulerAngle, _Mapping]] = ...,
        quaternion_north: _Optional[_Union[Quaternion, _Mapping]] = ...,
        angular_velocity: _Optional[_Union[AngularVelocityBody, _Mapping]] = ...,
        timestamp_us: _Optional[int] = ...,
    ) -> None: ...

class SubscribeAttitudeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AttitudeResponse(_message.Message):
    __slots__ = ("attitude",)
    ATTITUDE_FIELD_NUMBER: _ClassVar[int]
    attitude: Attitude
    def __init__(
        self, attitude: _Optional[_Union[Attitude, _Mapping]] = ...
    ) -> None: ...

class GetAttitudeRequest(_message.Message):
    __slots__ = ("gimbal_id",)
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    def __init__(self, gimbal_id: _Optional[int] = ...) -> None: ...

class GetAttitudeResponse(_message.Message):
    __slots__ = ("gimbal_result", "attitude")
    GIMBAL_RESULT_FIELD_NUMBER: _ClassVar[int]
    ATTITUDE_FIELD_NUMBER: _ClassVar[int]
    gimbal_result: GimbalResult
    attitude: Attitude
    def __init__(
        self,
        gimbal_result: _Optional[_Union[GimbalResult, _Mapping]] = ...,
        attitude: _Optional[_Union[Attitude, _Mapping]] = ...,
    ) -> None: ...

class SubscribeGimbalListRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GimbalListResponse(_message.Message):
    __slots__ = ("gimbal_list",)
    GIMBAL_LIST_FIELD_NUMBER: _ClassVar[int]
    gimbal_list: GimbalList
    def __init__(
        self, gimbal_list: _Optional[_Union[GimbalList, _Mapping]] = ...
    ) -> None: ...

class GimbalItem(_message.Message):
    __slots__ = (
        "gimbal_id",
        "vendor_name",
        "model_name",
        "custom_name",
        "gimbal_manager_component_id",
        "gimbal_device_id",
    )
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_NAME_FIELD_NUMBER: _ClassVar[int]
    GIMBAL_MANAGER_COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    GIMBAL_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    vendor_name: str
    model_name: str
    custom_name: str
    gimbal_manager_component_id: int
    gimbal_device_id: int
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        vendor_name: _Optional[str] = ...,
        model_name: _Optional[str] = ...,
        custom_name: _Optional[str] = ...,
        gimbal_manager_component_id: _Optional[int] = ...,
        gimbal_device_id: _Optional[int] = ...,
    ) -> None: ...

class GimbalList(_message.Message):
    __slots__ = ("gimbals",)
    GIMBALS_FIELD_NUMBER: _ClassVar[int]
    gimbals: _containers.RepeatedCompositeFieldContainer[GimbalItem]
    def __init__(
        self, gimbals: _Optional[_Iterable[_Union[GimbalItem, _Mapping]]] = ...
    ) -> None: ...

class ControlStatus(_message.Message):
    __slots__ = (
        "gimbal_id",
        "control_mode",
        "sysid_primary_control",
        "compid_primary_control",
        "sysid_secondary_control",
        "compid_secondary_control",
    )
    GIMBAL_ID_FIELD_NUMBER: _ClassVar[int]
    CONTROL_MODE_FIELD_NUMBER: _ClassVar[int]
    SYSID_PRIMARY_CONTROL_FIELD_NUMBER: _ClassVar[int]
    COMPID_PRIMARY_CONTROL_FIELD_NUMBER: _ClassVar[int]
    SYSID_SECONDARY_CONTROL_FIELD_NUMBER: _ClassVar[int]
    COMPID_SECONDARY_CONTROL_FIELD_NUMBER: _ClassVar[int]
    gimbal_id: int
    control_mode: ControlMode
    sysid_primary_control: int
    compid_primary_control: int
    sysid_secondary_control: int
    compid_secondary_control: int
    def __init__(
        self,
        gimbal_id: _Optional[int] = ...,
        control_mode: _Optional[_Union[ControlMode, str]] = ...,
        sysid_primary_control: _Optional[int] = ...,
        compid_primary_control: _Optional[int] = ...,
        sysid_secondary_control: _Optional[int] = ...,
        compid_secondary_control: _Optional[int] = ...,
    ) -> None: ...

class GimbalResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[GimbalResult.Result]
        RESULT_SUCCESS: _ClassVar[GimbalResult.Result]
        RESULT_ERROR: _ClassVar[GimbalResult.Result]
        RESULT_TIMEOUT: _ClassVar[GimbalResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[GimbalResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[GimbalResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[GimbalResult.Result]

    RESULT_UNKNOWN: GimbalResult.Result
    RESULT_SUCCESS: GimbalResult.Result
    RESULT_ERROR: GimbalResult.Result
    RESULT_TIMEOUT: GimbalResult.Result
    RESULT_UNSUPPORTED: GimbalResult.Result
    RESULT_NO_SYSTEM: GimbalResult.Result
    RESULT_INVALID_ARGUMENT: GimbalResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: GimbalResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[GimbalResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
