from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AdsbEmitterType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ADSB_EMITTER_TYPE_NO_INFO: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_LIGHT: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_SMALL: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_LARGE: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_HIGH_VORTEX_LARGE: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_HEAVY: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_HIGHLY_MANUV: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_ROTOCRAFT: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_UNASSIGNED: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_GLIDER: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_LIGHTER_AIR: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_PARACHUTE: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_ULTRA_LIGHT: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_UNASSIGNED2: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_UAV: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_SPACE: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_UNASSGINED3: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_EMERGENCY_SURFACE: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_SERVICE_SURFACE: _ClassVar[AdsbEmitterType]
    ADSB_EMITTER_TYPE_POINT_OBSTACLE: _ClassVar[AdsbEmitterType]

class AdsbAltitudeType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ADSB_ALTITUDE_TYPE_PRESSURE_QNH: _ClassVar[AdsbAltitudeType]
    ADSB_ALTITUDE_TYPE_GEOMETRIC: _ClassVar[AdsbAltitudeType]

ADSB_EMITTER_TYPE_NO_INFO: AdsbEmitterType
ADSB_EMITTER_TYPE_LIGHT: AdsbEmitterType
ADSB_EMITTER_TYPE_SMALL: AdsbEmitterType
ADSB_EMITTER_TYPE_LARGE: AdsbEmitterType
ADSB_EMITTER_TYPE_HIGH_VORTEX_LARGE: AdsbEmitterType
ADSB_EMITTER_TYPE_HEAVY: AdsbEmitterType
ADSB_EMITTER_TYPE_HIGHLY_MANUV: AdsbEmitterType
ADSB_EMITTER_TYPE_ROTOCRAFT: AdsbEmitterType
ADSB_EMITTER_TYPE_UNASSIGNED: AdsbEmitterType
ADSB_EMITTER_TYPE_GLIDER: AdsbEmitterType
ADSB_EMITTER_TYPE_LIGHTER_AIR: AdsbEmitterType
ADSB_EMITTER_TYPE_PARACHUTE: AdsbEmitterType
ADSB_EMITTER_TYPE_ULTRA_LIGHT: AdsbEmitterType
ADSB_EMITTER_TYPE_UNASSIGNED2: AdsbEmitterType
ADSB_EMITTER_TYPE_UAV: AdsbEmitterType
ADSB_EMITTER_TYPE_SPACE: AdsbEmitterType
ADSB_EMITTER_TYPE_UNASSGINED3: AdsbEmitterType
ADSB_EMITTER_TYPE_EMERGENCY_SURFACE: AdsbEmitterType
ADSB_EMITTER_TYPE_SERVICE_SURFACE: AdsbEmitterType
ADSB_EMITTER_TYPE_POINT_OBSTACLE: AdsbEmitterType
ADSB_ALTITUDE_TYPE_PRESSURE_QNH: AdsbAltitudeType
ADSB_ALTITUDE_TYPE_GEOMETRIC: AdsbAltitudeType

class SubscribeTransponderRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TransponderResponse(_message.Message):
    __slots__ = ("transponder",)
    TRANSPONDER_FIELD_NUMBER: _ClassVar[int]
    transponder: AdsbVehicle
    def __init__(
        self, transponder: _Optional[_Union[AdsbVehicle, _Mapping]] = ...
    ) -> None: ...

class SetRateTransponderRequest(_message.Message):
    __slots__ = ("rate_hz",)
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    rate_hz: float
    def __init__(self, rate_hz: _Optional[float] = ...) -> None: ...

class SetRateTransponderResponse(_message.Message):
    __slots__ = ("transponder_result",)
    TRANSPONDER_RESULT_FIELD_NUMBER: _ClassVar[int]
    transponder_result: TransponderResult
    def __init__(
        self, transponder_result: _Optional[_Union[TransponderResult, _Mapping]] = ...
    ) -> None: ...

class AdsbVehicle(_message.Message):
    __slots__ = (
        "icao_address",
        "latitude_deg",
        "longitude_deg",
        "altitude_type",
        "absolute_altitude_m",
        "heading_deg",
        "horizontal_velocity_m_s",
        "vertical_velocity_m_s",
        "callsign",
        "emitter_type",
        "squawk",
        "tslc_s",
    )
    ICAO_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_DEG_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_TYPE_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    HEADING_DEG_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_VELOCITY_M_S_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_VELOCITY_M_S_FIELD_NUMBER: _ClassVar[int]
    CALLSIGN_FIELD_NUMBER: _ClassVar[int]
    EMITTER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SQUAWK_FIELD_NUMBER: _ClassVar[int]
    TSLC_S_FIELD_NUMBER: _ClassVar[int]
    icao_address: int
    latitude_deg: float
    longitude_deg: float
    altitude_type: AdsbAltitudeType
    absolute_altitude_m: float
    heading_deg: float
    horizontal_velocity_m_s: float
    vertical_velocity_m_s: float
    callsign: str
    emitter_type: AdsbEmitterType
    squawk: int
    tslc_s: int
    def __init__(
        self,
        icao_address: _Optional[int] = ...,
        latitude_deg: _Optional[float] = ...,
        longitude_deg: _Optional[float] = ...,
        altitude_type: _Optional[_Union[AdsbAltitudeType, str]] = ...,
        absolute_altitude_m: _Optional[float] = ...,
        heading_deg: _Optional[float] = ...,
        horizontal_velocity_m_s: _Optional[float] = ...,
        vertical_velocity_m_s: _Optional[float] = ...,
        callsign: _Optional[str] = ...,
        emitter_type: _Optional[_Union[AdsbEmitterType, str]] = ...,
        squawk: _Optional[int] = ...,
        tslc_s: _Optional[int] = ...,
    ) -> None: ...

class TransponderResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[TransponderResult.Result]
        RESULT_SUCCESS: _ClassVar[TransponderResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[TransponderResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[TransponderResult.Result]
        RESULT_BUSY: _ClassVar[TransponderResult.Result]
        RESULT_COMMAND_DENIED: _ClassVar[TransponderResult.Result]
        RESULT_TIMEOUT: _ClassVar[TransponderResult.Result]

    RESULT_UNKNOWN: TransponderResult.Result
    RESULT_SUCCESS: TransponderResult.Result
    RESULT_NO_SYSTEM: TransponderResult.Result
    RESULT_CONNECTION_ERROR: TransponderResult.Result
    RESULT_BUSY: TransponderResult.Result
    RESULT_COMMAND_DENIED: TransponderResult.Result
    RESULT_TIMEOUT: TransponderResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: TransponderResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[TransponderResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
