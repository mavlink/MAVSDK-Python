# -*- coding: utf-8 -*-
# DO NOT EDIT! This file is auto-generated from
# https://github.com/mavlink/MAVSDK-Python/tree/main/other/templates/py
from __future__ import annotations

from collections.abc import AsyncIterator

from ._base import AsyncBase
from . import remote_id_pb2, remote_id_pb2_grpc
from enum import Enum


class IdType(Enum):
    """
    Indicates the format for the uas_id field in BasicId.

    Values
    ------
    NONE
         No type defined.

    SERIAL_NUMBER
         Manufacturer Serial Number (ANSI/CTA-2063 format).

    CAA_REGISTRATION_ID
         CAA (Civil Aviation Authority) registered ID. Format: [ICAO Country Code].[CAA Assigned ID].

    UTM_ASSIGNED_UUID
         UTM (Unmanned Traffic Management) assigned UUID (RFC4122).

    SPECIFIC_SESSION_ID
         A 20 byte ID for a specific flight/session.

    """

    NONE = 0
    SERIAL_NUMBER = 1
    CAA_REGISTRATION_ID = 2
    UTM_ASSIGNED_UUID = 3
    SPECIFIC_SESSION_ID = 4

    def translate_to_rpc(self):
        if self == IdType.NONE:
            return remote_id_pb2.ID_TYPE_NONE
        if self == IdType.SERIAL_NUMBER:
            return remote_id_pb2.ID_TYPE_SERIAL_NUMBER
        if self == IdType.CAA_REGISTRATION_ID:
            return remote_id_pb2.ID_TYPE_CAA_REGISTRATION_ID
        if self == IdType.UTM_ASSIGNED_UUID:
            return remote_id_pb2.ID_TYPE_UTM_ASSIGNED_UUID
        if self == IdType.SPECIFIC_SESSION_ID:
            return remote_id_pb2.ID_TYPE_SPECIFIC_SESSION_ID

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.ID_TYPE_NONE:
            return IdType.NONE
        if rpc_enum_value == remote_id_pb2.ID_TYPE_SERIAL_NUMBER:
            return IdType.SERIAL_NUMBER
        if rpc_enum_value == remote_id_pb2.ID_TYPE_CAA_REGISTRATION_ID:
            return IdType.CAA_REGISTRATION_ID
        if rpc_enum_value == remote_id_pb2.ID_TYPE_UTM_ASSIGNED_UUID:
            return IdType.UTM_ASSIGNED_UUID
        if rpc_enum_value == remote_id_pb2.ID_TYPE_SPECIFIC_SESSION_ID:
            return IdType.SPECIFIC_SESSION_ID

    def __str__(self):
        return self.name


class UaType(Enum):
    """
    Indicates the type of UA (Unmanned Aircraft).

    Values
    ------
    NONE
         No UA type defined.

    AEROPLANE
         Aeroplane/Airplane. Fixed wing.

    HELICOPTER_OR_MULTIROTOR
         Helicopter or multirotor.

    GYROPLANE
         Gyroplane.

    HYBRID_LIFT
         VTOL (Vertical Take-Off and Landing). Fixed wing aircraft that can take off vertically.

    ORNITHOPTER
         Ornithopter.

    GLIDER
         Glider.

    KITE
         Kite.

    FREE_BALLOON
         Free Balloon.

    CAPTIVE_BALLOON
         Captive Balloon.

    AIRSHIP
         Airship. E.g. a blimp.

    FREE_FALL_PARACHUTE
         Free Fall/Parachute (unpowered).

    ROCKET
         Rocket.

    TETHERED_POWERED_AIRCRAFT
         Tethered powered aircraft.

    GROUND_OBSTACLE
         Ground Obstacle.

    OTHER
         Other type of aircraft not listed earlier.

    """

    NONE = 0
    AEROPLANE = 1
    HELICOPTER_OR_MULTIROTOR = 2
    GYROPLANE = 3
    HYBRID_LIFT = 4
    ORNITHOPTER = 5
    GLIDER = 6
    KITE = 7
    FREE_BALLOON = 8
    CAPTIVE_BALLOON = 9
    AIRSHIP = 10
    FREE_FALL_PARACHUTE = 11
    ROCKET = 12
    TETHERED_POWERED_AIRCRAFT = 13
    GROUND_OBSTACLE = 14
    OTHER = 15

    def translate_to_rpc(self):
        if self == UaType.NONE:
            return remote_id_pb2.UA_TYPE_NONE
        if self == UaType.AEROPLANE:
            return remote_id_pb2.UA_TYPE_AEROPLANE
        if self == UaType.HELICOPTER_OR_MULTIROTOR:
            return remote_id_pb2.UA_TYPE_HELICOPTER_OR_MULTIROTOR
        if self == UaType.GYROPLANE:
            return remote_id_pb2.UA_TYPE_GYROPLANE
        if self == UaType.HYBRID_LIFT:
            return remote_id_pb2.UA_TYPE_HYBRID_LIFT
        if self == UaType.ORNITHOPTER:
            return remote_id_pb2.UA_TYPE_ORNITHOPTER
        if self == UaType.GLIDER:
            return remote_id_pb2.UA_TYPE_GLIDER
        if self == UaType.KITE:
            return remote_id_pb2.UA_TYPE_KITE
        if self == UaType.FREE_BALLOON:
            return remote_id_pb2.UA_TYPE_FREE_BALLOON
        if self == UaType.CAPTIVE_BALLOON:
            return remote_id_pb2.UA_TYPE_CAPTIVE_BALLOON
        if self == UaType.AIRSHIP:
            return remote_id_pb2.UA_TYPE_AIRSHIP
        if self == UaType.FREE_FALL_PARACHUTE:
            return remote_id_pb2.UA_TYPE_FREE_FALL_PARACHUTE
        if self == UaType.ROCKET:
            return remote_id_pb2.UA_TYPE_ROCKET
        if self == UaType.TETHERED_POWERED_AIRCRAFT:
            return remote_id_pb2.UA_TYPE_TETHERED_POWERED_AIRCRAFT
        if self == UaType.GROUND_OBSTACLE:
            return remote_id_pb2.UA_TYPE_GROUND_OBSTACLE
        if self == UaType.OTHER:
            return remote_id_pb2.UA_TYPE_OTHER

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.UA_TYPE_NONE:
            return UaType.NONE
        if rpc_enum_value == remote_id_pb2.UA_TYPE_AEROPLANE:
            return UaType.AEROPLANE
        if rpc_enum_value == remote_id_pb2.UA_TYPE_HELICOPTER_OR_MULTIROTOR:
            return UaType.HELICOPTER_OR_MULTIROTOR
        if rpc_enum_value == remote_id_pb2.UA_TYPE_GYROPLANE:
            return UaType.GYROPLANE
        if rpc_enum_value == remote_id_pb2.UA_TYPE_HYBRID_LIFT:
            return UaType.HYBRID_LIFT
        if rpc_enum_value == remote_id_pb2.UA_TYPE_ORNITHOPTER:
            return UaType.ORNITHOPTER
        if rpc_enum_value == remote_id_pb2.UA_TYPE_GLIDER:
            return UaType.GLIDER
        if rpc_enum_value == remote_id_pb2.UA_TYPE_KITE:
            return UaType.KITE
        if rpc_enum_value == remote_id_pb2.UA_TYPE_FREE_BALLOON:
            return UaType.FREE_BALLOON
        if rpc_enum_value == remote_id_pb2.UA_TYPE_CAPTIVE_BALLOON:
            return UaType.CAPTIVE_BALLOON
        if rpc_enum_value == remote_id_pb2.UA_TYPE_AIRSHIP:
            return UaType.AIRSHIP
        if rpc_enum_value == remote_id_pb2.UA_TYPE_FREE_FALL_PARACHUTE:
            return UaType.FREE_FALL_PARACHUTE
        if rpc_enum_value == remote_id_pb2.UA_TYPE_ROCKET:
            return UaType.ROCKET
        if rpc_enum_value == remote_id_pb2.UA_TYPE_TETHERED_POWERED_AIRCRAFT:
            return UaType.TETHERED_POWERED_AIRCRAFT
        if rpc_enum_value == remote_id_pb2.UA_TYPE_GROUND_OBSTACLE:
            return UaType.GROUND_OBSTACLE
        if rpc_enum_value == remote_id_pb2.UA_TYPE_OTHER:
            return UaType.OTHER

    def __str__(self):
        return self.name


class OperatorIdType(Enum):
    """
    Indicates the type of the operator_id field in OperatorId.

    Values
    ------
    CAA
         CAA (Civil Aviation Authority) registered operator ID.

    """

    CAA = 0

    def translate_to_rpc(self):
        if self == OperatorIdType.CAA:
            return remote_id_pb2.OPERATOR_ID_TYPE_CAA

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.OPERATOR_ID_TYPE_CAA:
            return OperatorIdType.CAA

    def __str__(self):
        return self.name


class DescriptionType(Enum):
    """
    Indicates the type of the description field in SelfId.

    Values
    ------
    TEXT
         Optional free-form text description of the purpose of the flight.

    EMERGENCY
         Optional additional clarification when status is emergency.

    EXTENDED_STATUS
         Optional additional clarification when status is not emergency.

    """

    TEXT = 0
    EMERGENCY = 1
    EXTENDED_STATUS = 2

    def translate_to_rpc(self):
        if self == DescriptionType.TEXT:
            return remote_id_pb2.DESCRIPTION_TYPE_TEXT
        if self == DescriptionType.EMERGENCY:
            return remote_id_pb2.DESCRIPTION_TYPE_EMERGENCY
        if self == DescriptionType.EXTENDED_STATUS:
            return remote_id_pb2.DESCRIPTION_TYPE_EXTENDED_STATUS

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.DESCRIPTION_TYPE_TEXT:
            return DescriptionType.TEXT
        if rpc_enum_value == remote_id_pb2.DESCRIPTION_TYPE_EMERGENCY:
            return DescriptionType.EMERGENCY
        if rpc_enum_value == remote_id_pb2.DESCRIPTION_TYPE_EXTENDED_STATUS:
            return DescriptionType.EXTENDED_STATUS

    def __str__(self):
        return self.name


class OperatorLocationType(Enum):
    """
    Specifies the operator location type.

    Values
    ------
    TAKEOFF
         The location/altitude of the operator is the same as the take-off location.

    LIVE_GNSS
         The location/altitude of the operator is dynamic (e.g. based on live GNSS data).

    FIXED
         The location/altitude of the operator are fixed values.

    """

    TAKEOFF = 0
    LIVE_GNSS = 1
    FIXED = 2

    def translate_to_rpc(self):
        if self == OperatorLocationType.TAKEOFF:
            return remote_id_pb2.OPERATOR_LOCATION_TYPE_TAKEOFF
        if self == OperatorLocationType.LIVE_GNSS:
            return remote_id_pb2.OPERATOR_LOCATION_TYPE_LIVE_GNSS
        if self == OperatorLocationType.FIXED:
            return remote_id_pb2.OPERATOR_LOCATION_TYPE_FIXED

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.OPERATOR_LOCATION_TYPE_TAKEOFF:
            return OperatorLocationType.TAKEOFF
        if rpc_enum_value == remote_id_pb2.OPERATOR_LOCATION_TYPE_LIVE_GNSS:
            return OperatorLocationType.LIVE_GNSS
        if rpc_enum_value == remote_id_pb2.OPERATOR_LOCATION_TYPE_FIXED:
            return OperatorLocationType.FIXED

    def __str__(self):
        return self.name


class ClassificationType(Enum):
    """
    Specifies the classification type of the UA.

    Values
    ------
    UNDECLARED
         The classification type for the UA is undeclared.

    EU
         The classification type for the UA follows EU (European Union) specifications.

    """

    UNDECLARED = 0
    EU = 1

    def translate_to_rpc(self):
        if self == ClassificationType.UNDECLARED:
            return remote_id_pb2.CLASSIFICATION_TYPE_UNDECLARED
        if self == ClassificationType.EU:
            return remote_id_pb2.CLASSIFICATION_TYPE_EU

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.CLASSIFICATION_TYPE_UNDECLARED:
            return ClassificationType.UNDECLARED
        if rpc_enum_value == remote_id_pb2.CLASSIFICATION_TYPE_EU:
            return ClassificationType.EU

    def __str__(self):
        return self.name


class CategoryEu(Enum):
    """
    EU category for the UA when classification_type is CLASSIFICATION_TYPE_EU.

    Values
    ------
    UNDECLARED
         Undeclared.

    OPEN
         Open category.

    SPECIFIC
         Specific category.

    CERTIFIED
         Certified category.

    """

    UNDECLARED = 0
    OPEN = 1
    SPECIFIC = 2
    CERTIFIED = 3

    def translate_to_rpc(self):
        if self == CategoryEu.UNDECLARED:
            return remote_id_pb2.CATEGORY_EU_UNDECLARED
        if self == CategoryEu.OPEN:
            return remote_id_pb2.CATEGORY_EU_OPEN
        if self == CategoryEu.SPECIFIC:
            return remote_id_pb2.CATEGORY_EU_SPECIFIC
        if self == CategoryEu.CERTIFIED:
            return remote_id_pb2.CATEGORY_EU_CERTIFIED

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.CATEGORY_EU_UNDECLARED:
            return CategoryEu.UNDECLARED
        if rpc_enum_value == remote_id_pb2.CATEGORY_EU_OPEN:
            return CategoryEu.OPEN
        if rpc_enum_value == remote_id_pb2.CATEGORY_EU_SPECIFIC:
            return CategoryEu.SPECIFIC
        if rpc_enum_value == remote_id_pb2.CATEGORY_EU_CERTIFIED:
            return CategoryEu.CERTIFIED

    def __str__(self):
        return self.name


class ClassEu(Enum):
    """
    EU class for the UA when classification_type is CLASSIFICATION_TYPE_EU.

    Values
    ------
    UNDECLARED
         Undeclared.

    CLASS_0
         Class 0.

    CLASS_1
         Class 1.

    CLASS_2
         Class 2.

    CLASS_3
         Class 3.

    CLASS_4
         Class 4.

    CLASS_5
         Class 5.

    CLASS_6
         Class 6.

    """

    UNDECLARED = 0
    CLASS_0 = 1
    CLASS_1 = 2
    CLASS_2 = 3
    CLASS_3 = 4
    CLASS_4 = 5
    CLASS_5 = 6
    CLASS_6 = 7

    def translate_to_rpc(self):
        if self == ClassEu.UNDECLARED:
            return remote_id_pb2.CLASS_EU_UNDECLARED
        if self == ClassEu.CLASS_0:
            return remote_id_pb2.CLASS_EU_CLASS_0
        if self == ClassEu.CLASS_1:
            return remote_id_pb2.CLASS_EU_CLASS_1
        if self == ClassEu.CLASS_2:
            return remote_id_pb2.CLASS_EU_CLASS_2
        if self == ClassEu.CLASS_3:
            return remote_id_pb2.CLASS_EU_CLASS_3
        if self == ClassEu.CLASS_4:
            return remote_id_pb2.CLASS_EU_CLASS_4
        if self == ClassEu.CLASS_5:
            return remote_id_pb2.CLASS_EU_CLASS_5
        if self == ClassEu.CLASS_6:
            return remote_id_pb2.CLASS_EU_CLASS_6

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.CLASS_EU_UNDECLARED:
            return ClassEu.UNDECLARED
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_0:
            return ClassEu.CLASS_0
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_1:
            return ClassEu.CLASS_1
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_2:
            return ClassEu.CLASS_2
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_3:
            return ClassEu.CLASS_3
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_4:
            return ClassEu.CLASS_4
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_5:
            return ClassEu.CLASS_5
        if rpc_enum_value == remote_id_pb2.CLASS_EU_CLASS_6:
            return ClassEu.CLASS_6

    def __str__(self):
        return self.name


class ArmStatus(Enum):
    """
    Remote ID arming readiness status (OPEN_DRONE_ID_ARM_STATUS).

    Values
    ------
    UNKNOWN
         Arm status has not been received yet or is unknown.

    GOOD_TO_ARM
         Passing Remote ID arming checks.

    PRE_ARM_FAIL_GENERIC
         Generic arming failure, see error string for details.

    """

    UNKNOWN = 0
    GOOD_TO_ARM = 1
    PRE_ARM_FAIL_GENERIC = 2

    def translate_to_rpc(self):
        if self == ArmStatus.UNKNOWN:
            return remote_id_pb2.ARM_STATUS_UNKNOWN
        if self == ArmStatus.GOOD_TO_ARM:
            return remote_id_pb2.ARM_STATUS_GOOD_TO_ARM
        if self == ArmStatus.PRE_ARM_FAIL_GENERIC:
            return remote_id_pb2.ARM_STATUS_PRE_ARM_FAIL_GENERIC

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == remote_id_pb2.ARM_STATUS_UNKNOWN:
            return ArmStatus.UNKNOWN
        if rpc_enum_value == remote_id_pb2.ARM_STATUS_GOOD_TO_ARM:
            return ArmStatus.GOOD_TO_ARM
        if rpc_enum_value == remote_id_pb2.ARM_STATUS_PRE_ARM_FAIL_GENERIC:
            return ArmStatus.PRE_ARM_FAIL_GENERIC

    def __str__(self):
        return self.name


class BasicId:
    """
    Basic UA identification (OPEN_DRONE_ID_BASIC_ID).

    Parameters
    ----------
    id_type : IdType
         Format of the uas_id field.

    ua_type : UaType
         Type of UA (Unmanned Aircraft).

    uas_id : str
         UAS ID (up to 20 ASCII characters).

    """

    def __init__(self, id_type: IdType, ua_type: UaType, uas_id: str):
        """Initializes the BasicId object"""
        self.id_type = id_type
        self.ua_type = ua_type
        self.uas_id = uas_id

    def __eq__(self, to_compare):
        """Checks if two BasicId are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # BasicId object
            return (
                (self.id_type == to_compare.id_type)
                and (self.ua_type == to_compare.ua_type)
                and (self.uas_id == to_compare.uas_id)
            )

        except AttributeError:
            return False

    def __str__(self):
        """BasicId in string representation"""
        struct_repr = ", ".join(
            [
                "id_type: " + str(self.id_type),
                "ua_type: " + str(self.ua_type),
                "uas_id: " + str(self.uas_id),
            ]
        )

        return f"BasicId: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcBasicId):
        """Translates a gRPC struct to the SDK equivalent"""
        return BasicId(
            IdType.translate_from_rpc(rpcBasicId.id_type),
            UaType.translate_from_rpc(rpcBasicId.ua_type),
            rpcBasicId.uas_id,
        )

    def translate_to_rpc(self, rpcBasicId):
        """Translates this SDK object into its gRPC equivalent"""

        rpcBasicId.id_type = self.id_type.translate_to_rpc()

        rpcBasicId.ua_type = self.ua_type.translate_to_rpc()

        rpcBasicId.uas_id = self.uas_id


class OperatorId:
    """
    Operator registration ID (OPEN_DRONE_ID_OPERATOR_ID).

    Parameters
    ----------
    operator_id_type : OperatorIdType
         Type of the operator_id field.

    operator_id : str
         Operator ID (up to 20 ASCII characters).

    """

    def __init__(self, operator_id_type: OperatorIdType, operator_id: str):
        """Initializes the OperatorId object"""
        self.operator_id_type = operator_id_type
        self.operator_id = operator_id

    def __eq__(self, to_compare):
        """Checks if two OperatorId are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # OperatorId object
            return (self.operator_id_type == to_compare.operator_id_type) and (
                self.operator_id == to_compare.operator_id
            )

        except AttributeError:
            return False

    def __str__(self):
        """OperatorId in string representation"""
        struct_repr = ", ".join(
            [
                "operator_id_type: " + str(self.operator_id_type),
                "operator_id: " + str(self.operator_id),
            ]
        )

        return f"OperatorId: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcOperatorId):
        """Translates a gRPC struct to the SDK equivalent"""
        return OperatorId(
            OperatorIdType.translate_from_rpc(rpcOperatorId.operator_id_type),
            rpcOperatorId.operator_id,
        )

    def translate_to_rpc(self, rpcOperatorId):
        """Translates this SDK object into its gRPC equivalent"""

        rpcOperatorId.operator_id_type = self.operator_id_type.translate_to_rpc()

        rpcOperatorId.operator_id = self.operator_id


class SelfId:
    """
    Self-ID flight description or emergency text (OPEN_DRONE_ID_SELF_ID).

    Parameters
    ----------
    description_type : DescriptionType
         Type of the description field.

    description : str
         Description text (up to 23 ASCII characters).

    """

    def __init__(self, description_type: DescriptionType, description: str):
        """Initializes the SelfId object"""
        self.description_type = description_type
        self.description = description

    def __eq__(self, to_compare):
        """Checks if two SelfId are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # SelfId object
            return (self.description_type == to_compare.description_type) and (
                self.description == to_compare.description
            )

        except AttributeError:
            return False

    def __str__(self):
        """SelfId in string representation"""
        struct_repr = ", ".join(
            [
                "description_type: " + str(self.description_type),
                "description: " + str(self.description),
            ]
        )

        return f"SelfId: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcSelfId):
        """Translates a gRPC struct to the SDK equivalent"""
        return SelfId(
            DescriptionType.translate_from_rpc(rpcSelfId.description_type),
            rpcSelfId.description,
        )

    def translate_to_rpc(self, rpcSelfId):
        """Translates this SDK object into its gRPC equivalent"""

        rpcSelfId.description_type = self.description_type.translate_to_rpc()

        rpcSelfId.description = self.description


class OperatorLocation:
    """
    Operator location, UA classification, and swarm area info (OPEN_DRONE_ID_SYSTEM).

    Parameters
    ----------
    location_type : OperatorLocationType
         How the operator location is determined.

    latitude_deg : float
         Operator latitude in degrees (-90 to +90, NaN if unknown).

    longitude_deg : float
         Operator longitude in degrees (-180 to +180, NaN if unknown).

    altitude_geodetic_m : float
         Operator geodetic altitude (WGS84) in meters (NaN if unknown).

    classification_type : ClassificationType
         Classification type of the UA.

    category_eu : CategoryEu
         EU category (used when classification_type is CLASSIFICATION_TYPE_EU).

    class_eu : ClassEu
         EU class (used when classification_type is CLASSIFICATION_TYPE_EU).

    area_count : int
         Number of aircraft in the group/formation (0 or 1 for a single UA; wire defaults to 1 if 0).

    area_radius_m : int
         Radius of the cylindrical area of the group/formation in meters (0 for a single UA).

    area_ceiling_m : float
         Area operations ceiling (WGS84) in meters (NaN if unknown).

    area_floor_m : float
         Area operations floor (WGS84) in meters (NaN if unknown).

    time_utc_us : int
         UTC Unix timestamp in microseconds (0 to stamp automatically from the host system UTC clock on each send).

    """

    def __init__(
        self,
        location_type: OperatorLocationType,
        latitude_deg: float,
        longitude_deg: float,
        altitude_geodetic_m: float,
        classification_type: ClassificationType,
        category_eu: CategoryEu,
        class_eu: ClassEu,
        area_count: int,
        area_radius_m: int,
        area_ceiling_m: float,
        area_floor_m: float,
        time_utc_us: int,
    ):
        """Initializes the OperatorLocation object"""
        self.location_type = location_type
        self.latitude_deg = latitude_deg
        self.longitude_deg = longitude_deg
        self.altitude_geodetic_m = altitude_geodetic_m
        self.classification_type = classification_type
        self.category_eu = category_eu
        self.class_eu = class_eu
        self.area_count = area_count
        self.area_radius_m = area_radius_m
        self.area_ceiling_m = area_ceiling_m
        self.area_floor_m = area_floor_m
        self.time_utc_us = time_utc_us

    def __eq__(self, to_compare):
        """Checks if two OperatorLocation are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # OperatorLocation object
            return (
                (self.location_type == to_compare.location_type)
                and (self.latitude_deg == to_compare.latitude_deg)
                and (self.longitude_deg == to_compare.longitude_deg)
                and (self.altitude_geodetic_m == to_compare.altitude_geodetic_m)
                and (self.classification_type == to_compare.classification_type)
                and (self.category_eu == to_compare.category_eu)
                and (self.class_eu == to_compare.class_eu)
                and (self.area_count == to_compare.area_count)
                and (self.area_radius_m == to_compare.area_radius_m)
                and (self.area_ceiling_m == to_compare.area_ceiling_m)
                and (self.area_floor_m == to_compare.area_floor_m)
                and (self.time_utc_us == to_compare.time_utc_us)
            )

        except AttributeError:
            return False

    def __str__(self):
        """OperatorLocation in string representation"""
        struct_repr = ", ".join(
            [
                "location_type: " + str(self.location_type),
                "latitude_deg: " + str(self.latitude_deg),
                "longitude_deg: " + str(self.longitude_deg),
                "altitude_geodetic_m: " + str(self.altitude_geodetic_m),
                "classification_type: " + str(self.classification_type),
                "category_eu: " + str(self.category_eu),
                "class_eu: " + str(self.class_eu),
                "area_count: " + str(self.area_count),
                "area_radius_m: " + str(self.area_radius_m),
                "area_ceiling_m: " + str(self.area_ceiling_m),
                "area_floor_m: " + str(self.area_floor_m),
                "time_utc_us: " + str(self.time_utc_us),
            ]
        )

        return f"OperatorLocation: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcOperatorLocation):
        """Translates a gRPC struct to the SDK equivalent"""
        return OperatorLocation(
            OperatorLocationType.translate_from_rpc(rpcOperatorLocation.location_type),
            rpcOperatorLocation.latitude_deg,
            rpcOperatorLocation.longitude_deg,
            rpcOperatorLocation.altitude_geodetic_m,
            ClassificationType.translate_from_rpc(
                rpcOperatorLocation.classification_type
            ),
            CategoryEu.translate_from_rpc(rpcOperatorLocation.category_eu),
            ClassEu.translate_from_rpc(rpcOperatorLocation.class_eu),
            rpcOperatorLocation.area_count,
            rpcOperatorLocation.area_radius_m,
            rpcOperatorLocation.area_ceiling_m,
            rpcOperatorLocation.area_floor_m,
            rpcOperatorLocation.time_utc_us,
        )

    def translate_to_rpc(self, rpcOperatorLocation):
        """Translates this SDK object into its gRPC equivalent"""

        rpcOperatorLocation.location_type = self.location_type.translate_to_rpc()

        rpcOperatorLocation.latitude_deg = self.latitude_deg

        rpcOperatorLocation.longitude_deg = self.longitude_deg

        rpcOperatorLocation.altitude_geodetic_m = self.altitude_geodetic_m

        rpcOperatorLocation.classification_type = (
            self.classification_type.translate_to_rpc()
        )

        rpcOperatorLocation.category_eu = self.category_eu.translate_to_rpc()

        rpcOperatorLocation.class_eu = self.class_eu.translate_to_rpc()

        rpcOperatorLocation.area_count = self.area_count

        rpcOperatorLocation.area_radius_m = self.area_radius_m

        rpcOperatorLocation.area_ceiling_m = self.area_ceiling_m

        rpcOperatorLocation.area_floor_m = self.area_floor_m

        rpcOperatorLocation.time_utc_us = self.time_utc_us


class ArmStatusInfo:
    """
    Remote ID arm status report (OPEN_DRONE_ID_ARM_STATUS).

    Parameters
    ----------
    status : ArmStatus
         Status level indicating if arming is allowed.

    error : str
         Human-readable error message (empty when status is ARM_STATUS_GOOD_TO_ARM).

    """

    def __init__(self, status: ArmStatus, error: str):
        """Initializes the ArmStatusInfo object"""
        self.status = status
        self.error = error

    def __eq__(self, to_compare):
        """Checks if two ArmStatusInfo are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # ArmStatusInfo object
            return (self.status == to_compare.status) and (
                self.error == to_compare.error
            )

        except AttributeError:
            return False

    def __str__(self):
        """ArmStatusInfo in string representation"""
        struct_repr = ", ".join(
            ["status: " + str(self.status), "error: " + str(self.error)]
        )

        return f"ArmStatusInfo: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcArmStatusInfo):
        """Translates a gRPC struct to the SDK equivalent"""
        return ArmStatusInfo(
            ArmStatus.translate_from_rpc(rpcArmStatusInfo.status),
            rpcArmStatusInfo.error,
        )

    def translate_to_rpc(self, rpcArmStatusInfo):
        """Translates this SDK object into its gRPC equivalent"""

        rpcArmStatusInfo.status = self.status.translate_to_rpc()

        rpcArmStatusInfo.error = self.error


class RemoteIdResult:
    """
    Result type.

    Parameters
    ----------
    result : Result
         Result enum value

    result_str : str
         Human-readable English string describing the result

    """

    class Result(Enum):
        """
        Possible results returned for remote_id requests.

        Values
        ------
        UNKNOWN
             Unknown result

        SUCCESS
             Request succeeded

        NO_SYSTEM
             No system is connected

        CONNECTION_ERROR
             Connection error

        INVALID_ARGUMENT
             Invalid argument (e.g. string too long or out-of-range coordinates)

        ERROR
             Error

        """

        UNKNOWN = 0
        SUCCESS = 1
        NO_SYSTEM = 2
        CONNECTION_ERROR = 3
        INVALID_ARGUMENT = 4
        ERROR = 5

        def translate_to_rpc(self):
            if self == RemoteIdResult.Result.UNKNOWN:
                return remote_id_pb2.RemoteIdResult.RESULT_UNKNOWN
            if self == RemoteIdResult.Result.SUCCESS:
                return remote_id_pb2.RemoteIdResult.RESULT_SUCCESS
            if self == RemoteIdResult.Result.NO_SYSTEM:
                return remote_id_pb2.RemoteIdResult.RESULT_NO_SYSTEM
            if self == RemoteIdResult.Result.CONNECTION_ERROR:
                return remote_id_pb2.RemoteIdResult.RESULT_CONNECTION_ERROR
            if self == RemoteIdResult.Result.INVALID_ARGUMENT:
                return remote_id_pb2.RemoteIdResult.RESULT_INVALID_ARGUMENT
            if self == RemoteIdResult.Result.ERROR:
                return remote_id_pb2.RemoteIdResult.RESULT_ERROR

        @staticmethod
        def translate_from_rpc(rpc_enum_value):
            """Parses a gRPC response"""
            if rpc_enum_value == remote_id_pb2.RemoteIdResult.RESULT_UNKNOWN:
                return RemoteIdResult.Result.UNKNOWN
            if rpc_enum_value == remote_id_pb2.RemoteIdResult.RESULT_SUCCESS:
                return RemoteIdResult.Result.SUCCESS
            if rpc_enum_value == remote_id_pb2.RemoteIdResult.RESULT_NO_SYSTEM:
                return RemoteIdResult.Result.NO_SYSTEM
            if rpc_enum_value == remote_id_pb2.RemoteIdResult.RESULT_CONNECTION_ERROR:
                return RemoteIdResult.Result.CONNECTION_ERROR
            if rpc_enum_value == remote_id_pb2.RemoteIdResult.RESULT_INVALID_ARGUMENT:
                return RemoteIdResult.Result.INVALID_ARGUMENT
            if rpc_enum_value == remote_id_pb2.RemoteIdResult.RESULT_ERROR:
                return RemoteIdResult.Result.ERROR

        def __str__(self):
            return self.name

    def __init__(self, result: RemoteIdResult.Result, result_str: str):
        """Initializes the RemoteIdResult object"""
        self.result = result
        self.result_str = result_str

    def __eq__(self, to_compare):
        """Checks if two RemoteIdResult are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # RemoteIdResult object
            return (self.result == to_compare.result) and (
                self.result_str == to_compare.result_str
            )

        except AttributeError:
            return False

    def __str__(self):
        """RemoteIdResult in string representation"""
        struct_repr = ", ".join(
            ["result: " + str(self.result), "result_str: " + str(self.result_str)]
        )

        return f"RemoteIdResult: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcRemoteIdResult):
        """Translates a gRPC struct to the SDK equivalent"""
        return RemoteIdResult(
            RemoteIdResult.Result.translate_from_rpc(rpcRemoteIdResult.result),
            rpcRemoteIdResult.result_str,
        )

    def translate_to_rpc(self, rpcRemoteIdResult):
        """Translates this SDK object into its gRPC equivalent"""

        rpcRemoteIdResult.result = self.result.translate_to_rpc()

        rpcRemoteIdResult.result_str = self.result_str


class RemoteIdError(Exception):
    """Raised when a RemoteIdResult is a fail code"""

    def __init__(self, result, origin, *params):
        self._result = result
        self._origin = origin
        self._params = params

    def __str__(self):
        return f"{self._result.result}: '{self._result.result_str}'; origin: {self._origin}; params: {self._params}"


class RemoteId(AsyncBase):
    """
    Provide ground-station side Open Drone ID (Remote ID) support.

    Configures and streams operator/UA identification and operator location
    messages (OPEN_DRONE_ID_BASIC_ID, OPEN_DRONE_ID_OPERATOR_ID,
    OPEN_DRONE_ID_SELF_ID, OPEN_DRONE_ID_SYSTEM) to the vehicle or onboard
    Remote ID transmitter, and exposes arming readiness from
    OPEN_DRONE_ID_ARM_STATUS.

    Generated by dcsdkgen - MAVSDK RemoteId API
    """

    # Plugin name
    name = "RemoteId"

    def _setup_stub(self, channel):
        """Setups the api stub"""
        self._stub = remote_id_pb2_grpc.RemoteIdServiceStub(channel)

    def _extract_result(self, response):
        """Returns the response status and description"""
        return RemoteIdResult.translate_from_rpc(response.remote_id_result)

    async def set_basic_id(self, basic_id: BasicId) -> None:
        """
        Set the unmanned aircraft basic identification (OPEN_DRONE_ID_BASIC_ID).

        Optional when the vehicle or Remote ID module already has its own
        built-in serial number configured. Once set, the plugin sends it
        immediately and refreshes it periodically.

        Parameters
        ----------
        basic_id : BasicId
             Basic ID data to send

        Raises
        ------
        RemoteIdError
            If the request fails. The error contains the reason for the failure.
        """

        request = remote_id_pb2.SetBasicIdRequest()

        basic_id.translate_to_rpc(request.basic_id)

        response = await self._stub.SetBasicId(request)

        result = self._extract_result(response)

        if result.result != RemoteIdResult.Result.SUCCESS:
            raise RemoteIdError(result, "set_basic_id()", basic_id)

    async def set_operator_id(self, operator_id: OperatorId) -> None:
        """
        Set the CAA-registered operator ID (OPEN_DRONE_ID_OPERATOR_ID).

        Once set, the plugin sends it immediately and refreshes it periodically.

        Parameters
        ----------
        operator_id : OperatorId
             Operator ID data to send

        Raises
        ------
        RemoteIdError
            If the request fails. The error contains the reason for the failure.
        """

        request = remote_id_pb2.SetOperatorIdRequest()

        operator_id.translate_to_rpc(request.operator_id)

        response = await self._stub.SetOperatorId(request)

        result = self._extract_result(response)

        if result.result != RemoteIdResult.Result.SUCCESS:
            raise RemoteIdError(result, "set_operator_id()", operator_id)

    async def set_self_id(self, self_id: SelfId) -> None:
        """
        Set the optional self-ID flight description or emergency text (OPEN_DRONE_ID_SELF_ID).

        Once set, the plugin sends it immediately and refreshes it periodically.

        Parameters
        ----------
        self_id : SelfId
             Self ID data to send

        Raises
        ------
        RemoteIdError
            If the request fails. The error contains the reason for the failure.
        """

        request = remote_id_pb2.SetSelfIdRequest()

        self_id.translate_to_rpc(request.self_id)

        response = await self._stub.SetSelfId(request)

        result = self._extract_result(response)

        if result.result != RemoteIdResult.Result.SUCCESS:
            raise RemoteIdError(result, "set_self_id()", self_id)

    async def set_operator_location(self, operator_location: OperatorLocation) -> None:
        """
        Set operator location, UA classification, and optional swarm area info (OPEN_DRONE_ID_SYSTEM).

        Once set, the plugin sends OPEN_DRONE_ID_SYSTEM immediately and refreshes
        it periodically at 1 Hz so autopilots keep receiving fresh operator
        location updates.

        Parameters
        ----------
        operator_location : OperatorLocation
             Operator location and system data to send

        Raises
        ------
        RemoteIdError
            If the request fails. The error contains the reason for the failure.
        """

        request = remote_id_pb2.SetOperatorLocationRequest()

        operator_location.translate_to_rpc(request.operator_location)

        response = await self._stub.SetOperatorLocation(request)

        result = self._extract_result(response)

        if result.result != RemoteIdResult.Result.SUCCESS:
            raise RemoteIdError(result, "set_operator_location()", operator_location)

    async def arm_status(self) -> AsyncIterator[ArmStatusInfo]:
        """
        Subscribe to Remote ID arm status updates (OPEN_DRONE_ID_ARM_STATUS).

        Yields
        -------
        arm_status : ArmStatusInfo
             Latest Remote ID arm status


        """

        request = remote_id_pb2.SubscribeArmStatusRequest()
        arm_status_stream = self._stub.SubscribeArmStatus(request)

        try:
            async for response in arm_status_stream:
                yield ArmStatusInfo.translate_from_rpc(response.arm_status)
        finally:
            arm_status_stream.cancel()
