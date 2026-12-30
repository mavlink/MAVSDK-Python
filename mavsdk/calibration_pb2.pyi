from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubscribeCalibrateGyroRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CalibrateGyroResponse(_message.Message):
    __slots__ = ("calibration_result", "progress_data")
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    progress_data: ProgressData
    def __init__(
        self,
        calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class SubscribeCalibrateAccelerometerRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CalibrateAccelerometerResponse(_message.Message):
    __slots__ = ("calibration_result", "progress_data")
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    progress_data: ProgressData
    def __init__(
        self,
        calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class SubscribeCalibrateMagnetometerRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CalibrateMagnetometerResponse(_message.Message):
    __slots__ = ("calibration_result", "progress_data")
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    progress_data: ProgressData
    def __init__(
        self,
        calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class SubscribeCalibrateLevelHorizonRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CalibrateLevelHorizonResponse(_message.Message):
    __slots__ = ("calibration_result", "progress_data")
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    progress_data: ProgressData
    def __init__(
        self,
        calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class SubscribeCalibrateGimbalAccelerometerRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CalibrateGimbalAccelerometerResponse(_message.Message):
    __slots__ = ("calibration_result", "progress_data")
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_DATA_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    progress_data: ProgressData
    def __init__(
        self,
        calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...,
        progress_data: _Optional[_Union[ProgressData, _Mapping]] = ...,
    ) -> None: ...

class CancelRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelResponse(_message.Message):
    __slots__ = ("calibration_result",)
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    def __init__(
        self, calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...
    ) -> None: ...

class ConfirmVehiclePositionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ConfirmVehiclePositionResponse(_message.Message):
    __slots__ = ("calibration_result",)
    CALIBRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    calibration_result: CalibrationResult
    def __init__(
        self, calibration_result: _Optional[_Union[CalibrationResult, _Mapping]] = ...
    ) -> None: ...

class CalibrationResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[CalibrationResult.Result]
        RESULT_SUCCESS: _ClassVar[CalibrationResult.Result]
        RESULT_NEXT: _ClassVar[CalibrationResult.Result]
        RESULT_FAILED: _ClassVar[CalibrationResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[CalibrationResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[CalibrationResult.Result]
        RESULT_BUSY: _ClassVar[CalibrationResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[CalibrationResult.Result]
        RESULT_TIMEOUT: _ClassVar[CalibrationResult.Result]
        RESULT_CANCELLED: _ClassVar[CalibrationResult.Result]
        RESULT_FAILED_ARMED: _ClassVar[CalibrationResult.Result]
        RESULT_UNSUPPORTED: _ClassVar[CalibrationResult.Result]

    RESULT_UNKNOWN: CalibrationResult.Result
    RESULT_SUCCESS: CalibrationResult.Result
    RESULT_NEXT: CalibrationResult.Result
    RESULT_FAILED: CalibrationResult.Result
    RESULT_NO_SYSTEM: CalibrationResult.Result
    RESULT_CONNECTION_ERROR: CalibrationResult.Result
    RESULT_BUSY: CalibrationResult.Result
    RESULT_COMMAND_DENIED: CalibrationResult.Result
    RESULT_TIMEOUT: CalibrationResult.Result
    RESULT_CANCELLED: CalibrationResult.Result
    RESULT_FAILED_ARMED: CalibrationResult.Result
    RESULT_UNSUPPORTED: CalibrationResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: CalibrationResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[CalibrationResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...

class ProgressData(_message.Message):
    __slots__ = (
        "has_progress",
        "progress",
        "has_status_text",
        "status_text",
        "awaiting_confirmation",
    )
    HAS_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    HAS_STATUS_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATUS_TEXT_FIELD_NUMBER: _ClassVar[int]
    AWAITING_CONFIRMATION_FIELD_NUMBER: _ClassVar[int]
    has_progress: bool
    progress: float
    has_status_text: bool
    status_text: str
    awaiting_confirmation: bool
    def __init__(
        self,
        has_progress: bool = ...,
        progress: _Optional[float] = ...,
        has_status_text: bool = ...,
        status_text: _Optional[str] = ...,
        awaiting_confirmation: bool = ...,
    ) -> None: ...
