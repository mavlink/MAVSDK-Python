from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class IdType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ID_TYPE_NONE: _ClassVar[IdType]
    ID_TYPE_SERIAL_NUMBER: _ClassVar[IdType]
    ID_TYPE_CAA_REGISTRATION_ID: _ClassVar[IdType]
    ID_TYPE_UTM_ASSIGNED_UUID: _ClassVar[IdType]
    ID_TYPE_SPECIFIC_SESSION_ID: _ClassVar[IdType]

class UaType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UA_TYPE_NONE: _ClassVar[UaType]
    UA_TYPE_AEROPLANE: _ClassVar[UaType]
    UA_TYPE_HELICOPTER_OR_MULTIROTOR: _ClassVar[UaType]
    UA_TYPE_GYROPLANE: _ClassVar[UaType]
    UA_TYPE_HYBRID_LIFT: _ClassVar[UaType]
    UA_TYPE_ORNITHOPTER: _ClassVar[UaType]
    UA_TYPE_GLIDER: _ClassVar[UaType]
    UA_TYPE_KITE: _ClassVar[UaType]
    UA_TYPE_FREE_BALLOON: _ClassVar[UaType]
    UA_TYPE_CAPTIVE_BALLOON: _ClassVar[UaType]
    UA_TYPE_AIRSHIP: _ClassVar[UaType]
    UA_TYPE_FREE_FALL_PARACHUTE: _ClassVar[UaType]
    UA_TYPE_ROCKET: _ClassVar[UaType]
    UA_TYPE_TETHERED_POWERED_AIRCRAFT: _ClassVar[UaType]
    UA_TYPE_GROUND_OBSTACLE: _ClassVar[UaType]
    UA_TYPE_OTHER: _ClassVar[UaType]

class OperatorIdType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OPERATOR_ID_TYPE_CAA: _ClassVar[OperatorIdType]

class DescriptionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DESCRIPTION_TYPE_TEXT: _ClassVar[DescriptionType]
    DESCRIPTION_TYPE_EMERGENCY: _ClassVar[DescriptionType]
    DESCRIPTION_TYPE_EXTENDED_STATUS: _ClassVar[DescriptionType]

class OperatorLocationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OPERATOR_LOCATION_TYPE_TAKEOFF: _ClassVar[OperatorLocationType]
    OPERATOR_LOCATION_TYPE_LIVE_GNSS: _ClassVar[OperatorLocationType]
    OPERATOR_LOCATION_TYPE_FIXED: _ClassVar[OperatorLocationType]

class ClassificationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLASSIFICATION_TYPE_UNDECLARED: _ClassVar[ClassificationType]
    CLASSIFICATION_TYPE_EU: _ClassVar[ClassificationType]

class CategoryEu(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATEGORY_EU_UNDECLARED: _ClassVar[CategoryEu]
    CATEGORY_EU_OPEN: _ClassVar[CategoryEu]
    CATEGORY_EU_SPECIFIC: _ClassVar[CategoryEu]
    CATEGORY_EU_CERTIFIED: _ClassVar[CategoryEu]

class ClassEu(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLASS_EU_UNDECLARED: _ClassVar[ClassEu]
    CLASS_EU_CLASS_0: _ClassVar[ClassEu]
    CLASS_EU_CLASS_1: _ClassVar[ClassEu]
    CLASS_EU_CLASS_2: _ClassVar[ClassEu]
    CLASS_EU_CLASS_3: _ClassVar[ClassEu]
    CLASS_EU_CLASS_4: _ClassVar[ClassEu]
    CLASS_EU_CLASS_5: _ClassVar[ClassEu]
    CLASS_EU_CLASS_6: _ClassVar[ClassEu]

class ArmStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ARM_STATUS_UNKNOWN: _ClassVar[ArmStatus]
    ARM_STATUS_GOOD_TO_ARM: _ClassVar[ArmStatus]
    ARM_STATUS_PRE_ARM_FAIL_GENERIC: _ClassVar[ArmStatus]

ID_TYPE_NONE: IdType
ID_TYPE_SERIAL_NUMBER: IdType
ID_TYPE_CAA_REGISTRATION_ID: IdType
ID_TYPE_UTM_ASSIGNED_UUID: IdType
ID_TYPE_SPECIFIC_SESSION_ID: IdType
UA_TYPE_NONE: UaType
UA_TYPE_AEROPLANE: UaType
UA_TYPE_HELICOPTER_OR_MULTIROTOR: UaType
UA_TYPE_GYROPLANE: UaType
UA_TYPE_HYBRID_LIFT: UaType
UA_TYPE_ORNITHOPTER: UaType
UA_TYPE_GLIDER: UaType
UA_TYPE_KITE: UaType
UA_TYPE_FREE_BALLOON: UaType
UA_TYPE_CAPTIVE_BALLOON: UaType
UA_TYPE_AIRSHIP: UaType
UA_TYPE_FREE_FALL_PARACHUTE: UaType
UA_TYPE_ROCKET: UaType
UA_TYPE_TETHERED_POWERED_AIRCRAFT: UaType
UA_TYPE_GROUND_OBSTACLE: UaType
UA_TYPE_OTHER: UaType
OPERATOR_ID_TYPE_CAA: OperatorIdType
DESCRIPTION_TYPE_TEXT: DescriptionType
DESCRIPTION_TYPE_EMERGENCY: DescriptionType
DESCRIPTION_TYPE_EXTENDED_STATUS: DescriptionType
OPERATOR_LOCATION_TYPE_TAKEOFF: OperatorLocationType
OPERATOR_LOCATION_TYPE_LIVE_GNSS: OperatorLocationType
OPERATOR_LOCATION_TYPE_FIXED: OperatorLocationType
CLASSIFICATION_TYPE_UNDECLARED: ClassificationType
CLASSIFICATION_TYPE_EU: ClassificationType
CATEGORY_EU_UNDECLARED: CategoryEu
CATEGORY_EU_OPEN: CategoryEu
CATEGORY_EU_SPECIFIC: CategoryEu
CATEGORY_EU_CERTIFIED: CategoryEu
CLASS_EU_UNDECLARED: ClassEu
CLASS_EU_CLASS_0: ClassEu
CLASS_EU_CLASS_1: ClassEu
CLASS_EU_CLASS_2: ClassEu
CLASS_EU_CLASS_3: ClassEu
CLASS_EU_CLASS_4: ClassEu
CLASS_EU_CLASS_5: ClassEu
CLASS_EU_CLASS_6: ClassEu
ARM_STATUS_UNKNOWN: ArmStatus
ARM_STATUS_GOOD_TO_ARM: ArmStatus
ARM_STATUS_PRE_ARM_FAIL_GENERIC: ArmStatus

class SetBasicIdRequest(_message.Message):
    __slots__ = ("basic_id",)
    BASIC_ID_FIELD_NUMBER: _ClassVar[int]
    basic_id: BasicId
    def __init__(
        self, basic_id: _Optional[_Union[BasicId, _Mapping]] = ...
    ) -> None: ...

class SetBasicIdResponse(_message.Message):
    __slots__ = ("remote_id_result",)
    REMOTE_ID_RESULT_FIELD_NUMBER: _ClassVar[int]
    remote_id_result: RemoteIdResult
    def __init__(
        self, remote_id_result: _Optional[_Union[RemoteIdResult, _Mapping]] = ...
    ) -> None: ...

class SetOperatorIdRequest(_message.Message):
    __slots__ = ("operator_id",)
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    operator_id: OperatorId
    def __init__(
        self, operator_id: _Optional[_Union[OperatorId, _Mapping]] = ...
    ) -> None: ...

class SetOperatorIdResponse(_message.Message):
    __slots__ = ("remote_id_result",)
    REMOTE_ID_RESULT_FIELD_NUMBER: _ClassVar[int]
    remote_id_result: RemoteIdResult
    def __init__(
        self, remote_id_result: _Optional[_Union[RemoteIdResult, _Mapping]] = ...
    ) -> None: ...

class SetSelfIdRequest(_message.Message):
    __slots__ = ("self_id",)
    SELF_ID_FIELD_NUMBER: _ClassVar[int]
    self_id: SelfId
    def __init__(self, self_id: _Optional[_Union[SelfId, _Mapping]] = ...) -> None: ...

class SetSelfIdResponse(_message.Message):
    __slots__ = ("remote_id_result",)
    REMOTE_ID_RESULT_FIELD_NUMBER: _ClassVar[int]
    remote_id_result: RemoteIdResult
    def __init__(
        self, remote_id_result: _Optional[_Union[RemoteIdResult, _Mapping]] = ...
    ) -> None: ...

class SetOperatorLocationRequest(_message.Message):
    __slots__ = ("operator_location",)
    OPERATOR_LOCATION_FIELD_NUMBER: _ClassVar[int]
    operator_location: OperatorLocation
    def __init__(
        self, operator_location: _Optional[_Union[OperatorLocation, _Mapping]] = ...
    ) -> None: ...

class SetOperatorLocationResponse(_message.Message):
    __slots__ = ("remote_id_result",)
    REMOTE_ID_RESULT_FIELD_NUMBER: _ClassVar[int]
    remote_id_result: RemoteIdResult
    def __init__(
        self, remote_id_result: _Optional[_Union[RemoteIdResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeArmStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ArmStatusResponse(_message.Message):
    __slots__ = ("arm_status",)
    ARM_STATUS_FIELD_NUMBER: _ClassVar[int]
    arm_status: ArmStatusInfo
    def __init__(
        self, arm_status: _Optional[_Union[ArmStatusInfo, _Mapping]] = ...
    ) -> None: ...

class BasicId(_message.Message):
    __slots__ = ("id_type", "ua_type", "uas_id")
    ID_TYPE_FIELD_NUMBER: _ClassVar[int]
    UA_TYPE_FIELD_NUMBER: _ClassVar[int]
    UAS_ID_FIELD_NUMBER: _ClassVar[int]
    id_type: IdType
    ua_type: UaType
    uas_id: str
    def __init__(
        self,
        id_type: _Optional[_Union[IdType, str]] = ...,
        ua_type: _Optional[_Union[UaType, str]] = ...,
        uas_id: _Optional[str] = ...,
    ) -> None: ...

class OperatorId(_message.Message):
    __slots__ = ("operator_id_type", "operator_id")
    OPERATOR_ID_TYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    operator_id_type: OperatorIdType
    operator_id: str
    def __init__(
        self,
        operator_id_type: _Optional[_Union[OperatorIdType, str]] = ...,
        operator_id: _Optional[str] = ...,
    ) -> None: ...

class SelfId(_message.Message):
    __slots__ = ("description_type", "description")
    DESCRIPTION_TYPE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    description_type: DescriptionType
    description: str
    def __init__(
        self,
        description_type: _Optional[_Union[DescriptionType, str]] = ...,
        description: _Optional[str] = ...,
    ) -> None: ...

class OperatorLocation(_message.Message):
    __slots__ = (
        "location_type",
        "latitude_deg",
        "longitude_deg",
        "altitude_geodetic_m",
        "classification_type",
        "category_eu",
        "class_eu",
        "area_count",
        "area_radius_m",
        "area_ceiling_m",
        "area_floor_m",
        "time_utc_us",
    )
    LOCATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_GEODETIC_M_FIELD_NUMBER: _ClassVar[int]
    CLASSIFICATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_EU_FIELD_NUMBER: _ClassVar[int]
    CLASS_EU_FIELD_NUMBER: _ClassVar[int]
    AREA_COUNT_FIELD_NUMBER: _ClassVar[int]
    AREA_RADIUS_M_FIELD_NUMBER: _ClassVar[int]
    AREA_CEILING_M_FIELD_NUMBER: _ClassVar[int]
    AREA_FLOOR_M_FIELD_NUMBER: _ClassVar[int]
    TIME_UTC_US_FIELD_NUMBER: _ClassVar[int]
    location_type: OperatorLocationType
    latitude_deg: float
    longitude_deg: float
    altitude_geodetic_m: float
    classification_type: ClassificationType
    category_eu: CategoryEu
    class_eu: ClassEu
    area_count: int
    area_radius_m: int
    area_ceiling_m: float
    area_floor_m: float
    time_utc_us: int
    def __init__(
        self,
        location_type: _Optional[_Union[OperatorLocationType, str]] = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        altitude_geodetic_m: _Optional[float] = ...,
        classification_type: _Optional[_Union[ClassificationType, str]] = ...,
        category_eu: _Optional[_Union[CategoryEu, str]] = ...,
        class_eu: _Optional[_Union[ClassEu, str]] = ...,
        area_count: _Optional[int] = ...,
        area_radius_m: _Optional[int] = ...,
        area_ceiling_m: _Optional[float] = ...,
        area_floor_m: _Optional[float] = ...,
        time_utc_us: _Optional[int] = ...,
    ) -> None: ...

class ArmStatusInfo(_message.Message):
    __slots__ = ("status", "error")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    status: ArmStatus
    error: str
    def __init__(
        self,
        status: _Optional[_Union[ArmStatus, str]] = ...,
        error: _Optional[str] = ...,
    ) -> None: ...

class RemoteIdResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[RemoteIdResult.Result]
        RESULT_SUCCESS: _ClassVar[RemoteIdResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[RemoteIdResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[RemoteIdResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[RemoteIdResult.Result]
        RESULT_ERROR: _ClassVar[RemoteIdResult.Result]

    RESULT_UNKNOWN: RemoteIdResult.Result
    RESULT_SUCCESS: RemoteIdResult.Result
    RESULT_NO_SYSTEM: RemoteIdResult.Result
    RESULT_CONNECTION_ERROR: RemoteIdResult.Result
    RESULT_INVALID_ARGUMENT: RemoteIdResult.Result
    RESULT_ERROR: RemoteIdResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: RemoteIdResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[RemoteIdResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
