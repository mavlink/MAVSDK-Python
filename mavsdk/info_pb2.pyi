from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetIdentificationRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetIdentificationResponse(_message.Message):
    __slots__ = ("info_result", "identification")
    INFO_RESULT_FIELD_NUMBER: _ClassVar[int]
    IDENTIFICATION_FIELD_NUMBER: _ClassVar[int]
    info_result: InfoResult
    identification: Identification
    def __init__(
        self,
        info_result: _Optional[_Union[InfoResult, _Mapping]] = ...,
        identification: _Optional[_Union[Identification, _Mapping]] = ...,
    ) -> None: ...

class GetProductRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetProductResponse(_message.Message):
    __slots__ = ("info_result", "product")
    INFO_RESULT_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    info_result: InfoResult
    product: Product
    def __init__(
        self,
        info_result: _Optional[_Union[InfoResult, _Mapping]] = ...,
        product: _Optional[_Union[Product, _Mapping]] = ...,
    ) -> None: ...

class GetVersionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetVersionResponse(_message.Message):
    __slots__ = ("info_result", "version")
    INFO_RESULT_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    info_result: InfoResult
    version: Version
    def __init__(
        self,
        info_result: _Optional[_Union[InfoResult, _Mapping]] = ...,
        version: _Optional[_Union[Version, _Mapping]] = ...,
    ) -> None: ...

class GetSpeedFactorRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetSpeedFactorResponse(_message.Message):
    __slots__ = ("info_result", "speed_factor")
    INFO_RESULT_FIELD_NUMBER: _ClassVar[int]
    SPEED_FACTOR_FIELD_NUMBER: _ClassVar[int]
    info_result: InfoResult
    speed_factor: float
    def __init__(
        self,
        info_result: _Optional[_Union[InfoResult, _Mapping]] = ...,
        speed_factor: _Optional[float] = ...,
    ) -> None: ...

class SubscribeFlightInformationRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FlightInformationResponse(_message.Message):
    __slots__ = ("flight_info",)
    FLIGHT_INFO_FIELD_NUMBER: _ClassVar[int]
    flight_info: FlightInfo
    def __init__(
        self, flight_info: _Optional[_Union[FlightInfo, _Mapping]] = ...
    ) -> None: ...

class FlightInfo(_message.Message):
    __slots__ = (
        "time_boot_ms",
        "flight_uid",
        "duration_since_arming_ms",
        "duration_since_takeoff_ms",
    )
    TIME_BOOT_MS_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_UID_FIELD_NUMBER: _ClassVar[int]
    DURATION_SINCE_ARMING_MS_FIELD_NUMBER: _ClassVar[int]
    DURATION_SINCE_TAKEOFF_MS_FIELD_NUMBER: _ClassVar[int]
    time_boot_ms: int
    flight_uid: int
    duration_since_arming_ms: int
    duration_since_takeoff_ms: int
    def __init__(
        self,
        time_boot_ms: _Optional[int] = ...,
        flight_uid: _Optional[int] = ...,
        duration_since_arming_ms: _Optional[int] = ...,
        duration_since_takeoff_ms: _Optional[int] = ...,
    ) -> None: ...

class Identification(_message.Message):
    __slots__ = ("hardware_uid", "legacy_uid")
    HARDWARE_UID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_UID_FIELD_NUMBER: _ClassVar[int]
    hardware_uid: str
    legacy_uid: int
    def __init__(
        self, hardware_uid: _Optional[str] = ..., legacy_uid: _Optional[int] = ...
    ) -> None: ...

class Product(_message.Message):
    __slots__ = ("vendor_id", "vendor_name", "product_id", "product_name")
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    vendor_id: int
    vendor_name: str
    product_id: int
    product_name: str
    def __init__(
        self,
        vendor_id: _Optional[int] = ...,
        vendor_name: _Optional[str] = ...,
        product_id: _Optional[int] = ...,
        product_name: _Optional[str] = ...,
    ) -> None: ...

class Version(_message.Message):
    __slots__ = (
        "flight_sw_major",
        "flight_sw_minor",
        "flight_sw_patch",
        "flight_sw_vendor_major",
        "flight_sw_vendor_minor",
        "flight_sw_vendor_patch",
        "os_sw_major",
        "os_sw_minor",
        "os_sw_patch",
        "flight_sw_git_hash",
        "os_sw_git_hash",
        "flight_sw_version_type",
    )
    class FlightSoftwareVersionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FLIGHT_SOFTWARE_VERSION_TYPE_UNKNOWN: _ClassVar[
            Version.FlightSoftwareVersionType
        ]
        FLIGHT_SOFTWARE_VERSION_TYPE_DEV: _ClassVar[Version.FlightSoftwareVersionType]
        FLIGHT_SOFTWARE_VERSION_TYPE_ALPHA: _ClassVar[Version.FlightSoftwareVersionType]
        FLIGHT_SOFTWARE_VERSION_TYPE_BETA: _ClassVar[Version.FlightSoftwareVersionType]
        FLIGHT_SOFTWARE_VERSION_TYPE_RC: _ClassVar[Version.FlightSoftwareVersionType]
        FLIGHT_SOFTWARE_VERSION_TYPE_RELEASE: _ClassVar[
            Version.FlightSoftwareVersionType
        ]

    FLIGHT_SOFTWARE_VERSION_TYPE_UNKNOWN: Version.FlightSoftwareVersionType
    FLIGHT_SOFTWARE_VERSION_TYPE_DEV: Version.FlightSoftwareVersionType
    FLIGHT_SOFTWARE_VERSION_TYPE_ALPHA: Version.FlightSoftwareVersionType
    FLIGHT_SOFTWARE_VERSION_TYPE_BETA: Version.FlightSoftwareVersionType
    FLIGHT_SOFTWARE_VERSION_TYPE_RC: Version.FlightSoftwareVersionType
    FLIGHT_SOFTWARE_VERSION_TYPE_RELEASE: Version.FlightSoftwareVersionType
    FLIGHT_SW_MAJOR_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_MINOR_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_PATCH_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_VENDOR_MAJOR_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_VENDOR_MINOR_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_VENDOR_PATCH_FIELD_NUMBER: _ClassVar[int]
    OS_SW_MAJOR_FIELD_NUMBER: _ClassVar[int]
    OS_SW_MINOR_FIELD_NUMBER: _ClassVar[int]
    OS_SW_PATCH_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_GIT_HASH_FIELD_NUMBER: _ClassVar[int]
    OS_SW_GIT_HASH_FIELD_NUMBER: _ClassVar[int]
    FLIGHT_SW_VERSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    flight_sw_major: int
    flight_sw_minor: int
    flight_sw_patch: int
    flight_sw_vendor_major: int
    flight_sw_vendor_minor: int
    flight_sw_vendor_patch: int
    os_sw_major: int
    os_sw_minor: int
    os_sw_patch: int
    flight_sw_git_hash: str
    os_sw_git_hash: str
    flight_sw_version_type: Version.FlightSoftwareVersionType
    def __init__(
        self,
        flight_sw_major: _Optional[int] = ...,
        flight_sw_minor: _Optional[int] = ...,
        flight_sw_patch: _Optional[int] = ...,
        flight_sw_vendor_major: _Optional[int] = ...,
        flight_sw_vendor_minor: _Optional[int] = ...,
        flight_sw_vendor_patch: _Optional[int] = ...,
        os_sw_major: _Optional[int] = ...,
        os_sw_minor: _Optional[int] = ...,
        os_sw_patch: _Optional[int] = ...,
        flight_sw_git_hash: _Optional[str] = ...,
        os_sw_git_hash: _Optional[str] = ...,
        flight_sw_version_type: _Optional[
            _Union[Version.FlightSoftwareVersionType, str]
        ] = ...,
    ) -> None: ...

class InfoResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[InfoResult.Result]
        RESULT_SUCCESS: _ClassVar[InfoResult.Result]
        RESULT_INFORMATION_NOT_RECEIVED_YET: _ClassVar[InfoResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[InfoResult.Result]

    RESULT_UNKNOWN: InfoResult.Result
    RESULT_SUCCESS: InfoResult.Result
    RESULT_INFORMATION_NOT_RECEIVED_YET: InfoResult.Result
    RESULT_NO_SYSTEM: InfoResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: InfoResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[InfoResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
