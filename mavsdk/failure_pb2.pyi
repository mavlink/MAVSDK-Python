from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FailureUnit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FAILURE_UNIT_SENSOR_GYRO: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_ACCEL: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_MAG: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_BARO: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_GPS: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_OPTICAL_FLOW: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_VIO: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_DISTANCE_SENSOR: _ClassVar[FailureUnit]
    FAILURE_UNIT_SENSOR_AIRSPEED: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_BATTERY: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_MOTOR: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_SERVO: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_AVOIDANCE: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_RC_SIGNAL: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_MAVLINK_SIGNAL: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_ESC: _ClassVar[FailureUnit]
    FAILURE_UNIT_SYSTEM_TRAFFIC_AVOIDANCE: _ClassVar[FailureUnit]
    FAILURE_UNIT_DATALINK_LTE: _ClassVar[FailureUnit]
    FAILURE_UNIT_DATALINK_WIFI: _ClassVar[FailureUnit]
    FAILURE_UNIT_DATALINK_TELEM_RADIO: _ClassVar[FailureUnit]
    FAILURE_UNIT_BUS_CAN: _ClassVar[FailureUnit]
    FAILURE_UNIT_BUS_I2C: _ClassVar[FailureUnit]

class FailureType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FAILURE_TYPE_OK: _ClassVar[FailureType]
    FAILURE_TYPE_OFF: _ClassVar[FailureType]
    FAILURE_TYPE_STUCK: _ClassVar[FailureType]
    FAILURE_TYPE_GARBAGE: _ClassVar[FailureType]
    FAILURE_TYPE_WRONG: _ClassVar[FailureType]
    FAILURE_TYPE_SLOW: _ClassVar[FailureType]
    FAILURE_TYPE_DELAYED: _ClassVar[FailureType]
    FAILURE_TYPE_INTERMITTENT: _ClassVar[FailureType]
    FAILURE_TYPE_DRIFT: _ClassVar[FailureType]

FAILURE_UNIT_SENSOR_GYRO: FailureUnit
FAILURE_UNIT_SENSOR_ACCEL: FailureUnit
FAILURE_UNIT_SENSOR_MAG: FailureUnit
FAILURE_UNIT_SENSOR_BARO: FailureUnit
FAILURE_UNIT_SENSOR_GPS: FailureUnit
FAILURE_UNIT_SENSOR_OPTICAL_FLOW: FailureUnit
FAILURE_UNIT_SENSOR_VIO: FailureUnit
FAILURE_UNIT_SENSOR_DISTANCE_SENSOR: FailureUnit
FAILURE_UNIT_SENSOR_AIRSPEED: FailureUnit
FAILURE_UNIT_SYSTEM_BATTERY: FailureUnit
FAILURE_UNIT_SYSTEM_MOTOR: FailureUnit
FAILURE_UNIT_SYSTEM_SERVO: FailureUnit
FAILURE_UNIT_SYSTEM_AVOIDANCE: FailureUnit
FAILURE_UNIT_SYSTEM_RC_SIGNAL: FailureUnit
FAILURE_UNIT_SYSTEM_MAVLINK_SIGNAL: FailureUnit
FAILURE_UNIT_SYSTEM_ESC: FailureUnit
FAILURE_UNIT_SYSTEM_TRAFFIC_AVOIDANCE: FailureUnit
FAILURE_UNIT_DATALINK_LTE: FailureUnit
FAILURE_UNIT_DATALINK_WIFI: FailureUnit
FAILURE_UNIT_DATALINK_TELEM_RADIO: FailureUnit
FAILURE_UNIT_BUS_CAN: FailureUnit
FAILURE_UNIT_BUS_I2C: FailureUnit
FAILURE_TYPE_OK: FailureType
FAILURE_TYPE_OFF: FailureType
FAILURE_TYPE_STUCK: FailureType
FAILURE_TYPE_GARBAGE: FailureType
FAILURE_TYPE_WRONG: FailureType
FAILURE_TYPE_SLOW: FailureType
FAILURE_TYPE_DELAYED: FailureType
FAILURE_TYPE_INTERMITTENT: FailureType
FAILURE_TYPE_DRIFT: FailureType

class InjectRequest(_message.Message):
    __slots__ = ("failure_unit", "failure_type", "instance")
    FAILURE_UNIT_FIELD_NUMBER: _ClassVar[int]
    FAILURE_TYPE_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    failure_unit: FailureUnit
    failure_type: FailureType
    instance: int
    def __init__(
        self,
        failure_unit: _Optional[_Union[FailureUnit, str]] = ...,
        failure_type: _Optional[_Union[FailureType, str]] = ...,
        instance: _Optional[int] = ...,
    ) -> None: ...

class InjectResponse(_message.Message):
    __slots__ = ("failure_result",)
    FAILURE_RESULT_FIELD_NUMBER: _ClassVar[int]
    failure_result: FailureResult
    def __init__(
        self, failure_result: _Optional[_Union[FailureResult, _Mapping]] = ...
    ) -> None: ...

class FailureResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[FailureResult.Result]
        RESULT_SUCCESS: _ClassVar[FailureResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[FailureResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[FailureResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[FailureResult.Result]
        RESULT_DENIED: _ClassVar[FailureResult.Result]
        RESULT_DISABLED: _ClassVar[FailureResult.Result]
        RESULT_TIMEOUT: _ClassVar[FailureResult.Result]

    RESULT_UNKNOWN: FailureResult.Result
    RESULT_SUCCESS: FailureResult.Result
    RESULT_NO_SYSTEM: FailureResult.Result
    RESULT_CONNECTION_ERROR: FailureResult.Result
    RESULT_UNSUPPORTED: FailureResult.Result
    RESULT_DENIED: FailureResult.Result
    RESULT_DISABLED: FailureResult.Result
    RESULT_TIMEOUT: FailureResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: FailureResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[FailureResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
