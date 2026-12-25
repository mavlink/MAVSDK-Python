# -*- coding: utf-8 -*-
# DO NOT EDIT! This file is auto-generated from
# https://github.com/mavlink/MAVSDK-Python/tree/main/other/templates/py
from __future__ import annotations

from collections.abc import AsyncIterator

from ._base import AsyncBase
from . import param_pb2, param_pb2_grpc
from enum import Enum


class ProtocolVersion(Enum):
    """
    Parameter version

    Values
    ------
    V1
         Original v1 version

    EXT
         Extended param version

    """

    V1 = 0
    EXT = 1

    def translate_to_rpc(self):
        if self == ProtocolVersion.V1:
            return param_pb2.PROTOCOL_VERSION_V1
        if self == ProtocolVersion.EXT:
            return param_pb2.PROTOCOL_VERSION_EXT

    @staticmethod
    def translate_from_rpc(rpc_enum_value):
        """Parses a gRPC response"""
        if rpc_enum_value == param_pb2.PROTOCOL_VERSION_V1:
            return ProtocolVersion.V1
        if rpc_enum_value == param_pb2.PROTOCOL_VERSION_EXT:
            return ProtocolVersion.EXT

    def __str__(self):
        return self.name


class IntParam:
    """
    Type for integer parameters.

    Parameters
    ----------
    name : str
         Name of the parameter

    value : int
         Value of the parameter

    default_value : int
         Default value of the parameter, only valid if has_default_value is set

    has_default_value : bool
         Whether the default value is known

    """

    def __init__(
        self, name: str, value: int, default_value: int, has_default_value: bool
    ):
        """Initializes the IntParam object"""
        self.name = name
        self.value = value
        self.default_value = default_value
        self.has_default_value = has_default_value

    def __eq__(self, to_compare):
        """Checks if two IntParam are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # IntParam object
            return (
                (self.name == to_compare.name)
                and (self.value == to_compare.value)
                and (self.default_value == to_compare.default_value)
                and (self.has_default_value == to_compare.has_default_value)
            )

        except AttributeError:
            return False

    def __str__(self):
        """IntParam in string representation"""
        struct_repr = ", ".join(
            [
                "name: " + str(self.name),
                "value: " + str(self.value),
                "default_value: " + str(self.default_value),
                "has_default_value: " + str(self.has_default_value),
            ]
        )

        return f"IntParam: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcIntParam):
        """Translates a gRPC struct to the SDK equivalent"""
        return IntParam(
            rpcIntParam.name,
            rpcIntParam.value,
            rpcIntParam.default_value,
            rpcIntParam.has_default_value,
        )

    def translate_to_rpc(self, rpcIntParam):
        """Translates this SDK object into its gRPC equivalent"""

        rpcIntParam.name = self.name

        rpcIntParam.value = self.value

        rpcIntParam.default_value = self.default_value

        rpcIntParam.has_default_value = self.has_default_value


class FloatParam:
    """
    Type for float parameters.

    Parameters
    ----------
    name : str
         Name of the parameter

    value : float
         Value of the parameter

    default_value : float
         Default value of the parameter, only valid if has_default_value is set

    has_default_value : bool
         Whether the default value is known

    """

    def __init__(
        self, name: str, value: float, default_value: float, has_default_value: bool
    ):
        """Initializes the FloatParam object"""
        self.name = name
        self.value = value
        self.default_value = default_value
        self.has_default_value = has_default_value

    def __eq__(self, to_compare):
        """Checks if two FloatParam are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # FloatParam object
            return (
                (self.name == to_compare.name)
                and (self.value == to_compare.value)
                and (self.default_value == to_compare.default_value)
                and (self.has_default_value == to_compare.has_default_value)
            )

        except AttributeError:
            return False

    def __str__(self):
        """FloatParam in string representation"""
        struct_repr = ", ".join(
            [
                "name: " + str(self.name),
                "value: " + str(self.value),
                "default_value: " + str(self.default_value),
                "has_default_value: " + str(self.has_default_value),
            ]
        )

        return f"FloatParam: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcFloatParam):
        """Translates a gRPC struct to the SDK equivalent"""
        return FloatParam(
            rpcFloatParam.name,
            rpcFloatParam.value,
            rpcFloatParam.default_value,
            rpcFloatParam.has_default_value,
        )

    def translate_to_rpc(self, rpcFloatParam):
        """Translates this SDK object into its gRPC equivalent"""

        rpcFloatParam.name = self.name

        rpcFloatParam.value = self.value

        rpcFloatParam.default_value = self.default_value

        rpcFloatParam.has_default_value = self.has_default_value


class CustomParam:
    """
    Type for custom parameters

    Parameters
    ----------
    name : str
         Name of the parameter

    value : str
         Value of the parameter (max len 128 bytes)

    """

    def __init__(self, name: str, value: str):
        """Initializes the CustomParam object"""
        self.name = name
        self.value = value

    def __eq__(self, to_compare):
        """Checks if two CustomParam are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # CustomParam object
            return (self.name == to_compare.name) and (self.value == to_compare.value)

        except AttributeError:
            return False

    def __str__(self):
        """CustomParam in string representation"""
        struct_repr = ", ".join(
            ["name: " + str(self.name), "value: " + str(self.value)]
        )

        return f"CustomParam: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcCustomParam):
        """Translates a gRPC struct to the SDK equivalent"""
        return CustomParam(rpcCustomParam.name, rpcCustomParam.value)

    def translate_to_rpc(self, rpcCustomParam):
        """Translates this SDK object into its gRPC equivalent"""

        rpcCustomParam.name = self.name

        rpcCustomParam.value = self.value


class AllParams:
    """
    Type collecting all integer, float, and custom parameters.

    Parameters
    ----------
    int_params : [IntParam]
         Collection of all parameter names and values of type int

    float_params : [FloatParam]
         Collection of all parameter names and values of type float

    custom_params : [CustomParam]
         Collection of all parameter names and values of type custom

    """

    def __init__(
        self,
        int_params: list[IntParam],
        float_params: list[FloatParam],
        custom_params: list[CustomParam],
    ):
        """Initializes the AllParams object"""
        self.int_params = int_params
        self.float_params = float_params
        self.custom_params = custom_params

    def __eq__(self, to_compare):
        """Checks if two AllParams are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # AllParams object
            return (
                (self.int_params == to_compare.int_params)
                and (self.float_params == to_compare.float_params)
                and (self.custom_params == to_compare.custom_params)
            )

        except AttributeError:
            return False

    def __str__(self):
        """AllParams in string representation"""
        struct_repr = ", ".join(
            [
                "int_params: " + str(self.int_params),
                "float_params: " + str(self.float_params),
                "custom_params: " + str(self.custom_params),
            ]
        )

        return f"AllParams: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcAllParams):
        """Translates a gRPC struct to the SDK equivalent"""
        return AllParams(
            [IntParam.translate_from_rpc(elem) for elem in rpcAllParams.int_params],
            [FloatParam.translate_from_rpc(elem) for elem in rpcAllParams.float_params],
            [
                CustomParam.translate_from_rpc(elem)
                for elem in rpcAllParams.custom_params
            ],
        )

    def translate_to_rpc(self, rpcAllParams):
        """Translates this SDK object into its gRPC equivalent"""

        for int_params_elem in self.int_params:
            int_params_elem.translate_to_rpc(rpcAllParams.int_params.add())

        for float_params_elem in self.float_params:
            float_params_elem.translate_to_rpc(rpcAllParams.float_params.add())

        for custom_params_elem in self.custom_params:
            custom_params_elem.translate_to_rpc(rpcAllParams.custom_params.add())


class ParamResult:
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
        Possible results returned for param requests.

        Values
        ------
        UNKNOWN
             Unknown result

        SUCCESS
             Request succeeded

        TIMEOUT
             Request timed out

        CONNECTION_ERROR
             Connection error

        WRONG_TYPE
             Wrong type

        PARAM_NAME_TOO_LONG
             Parameter name too long (> 16)

        NO_SYSTEM
             No system connected

        PARAM_VALUE_TOO_LONG
             Param value too long (> 128)

        FAILED
             Operation failed.

        DOES_NOT_EXIST
             Parameter does not exist

        VALUE_OUT_OF_RANGE
             Parameter value does not fit within accepted range

        PERMISSION_DENIED
             Caller is not permitted to set the value of this parameter

        COMPONENT_NOT_FOUND
             Unknown component specified

        READ_ONLY
             Parameter is read-only

        TYPE_UNSUPPORTED
             Parameter data type is not supported by flight stack

        TYPE_MISMATCH
             Parameter type does not match expected type

        READ_FAIL
             Parameter exists but reading failed

        """

        UNKNOWN = 0
        SUCCESS = 1
        TIMEOUT = 2
        CONNECTION_ERROR = 3
        WRONG_TYPE = 4
        PARAM_NAME_TOO_LONG = 5
        NO_SYSTEM = 6
        PARAM_VALUE_TOO_LONG = 7
        FAILED = 8
        DOES_NOT_EXIST = 9
        VALUE_OUT_OF_RANGE = 10
        PERMISSION_DENIED = 11
        COMPONENT_NOT_FOUND = 12
        READ_ONLY = 13
        TYPE_UNSUPPORTED = 14
        TYPE_MISMATCH = 15
        READ_FAIL = 16

        def translate_to_rpc(self):
            if self == ParamResult.Result.UNKNOWN:
                return param_pb2.ParamResult.RESULT_UNKNOWN
            if self == ParamResult.Result.SUCCESS:
                return param_pb2.ParamResult.RESULT_SUCCESS
            if self == ParamResult.Result.TIMEOUT:
                return param_pb2.ParamResult.RESULT_TIMEOUT
            if self == ParamResult.Result.CONNECTION_ERROR:
                return param_pb2.ParamResult.RESULT_CONNECTION_ERROR
            if self == ParamResult.Result.WRONG_TYPE:
                return param_pb2.ParamResult.RESULT_WRONG_TYPE
            if self == ParamResult.Result.PARAM_NAME_TOO_LONG:
                return param_pb2.ParamResult.RESULT_PARAM_NAME_TOO_LONG
            if self == ParamResult.Result.NO_SYSTEM:
                return param_pb2.ParamResult.RESULT_NO_SYSTEM
            if self == ParamResult.Result.PARAM_VALUE_TOO_LONG:
                return param_pb2.ParamResult.RESULT_PARAM_VALUE_TOO_LONG
            if self == ParamResult.Result.FAILED:
                return param_pb2.ParamResult.RESULT_FAILED
            if self == ParamResult.Result.DOES_NOT_EXIST:
                return param_pb2.ParamResult.RESULT_DOES_NOT_EXIST
            if self == ParamResult.Result.VALUE_OUT_OF_RANGE:
                return param_pb2.ParamResult.RESULT_VALUE_OUT_OF_RANGE
            if self == ParamResult.Result.PERMISSION_DENIED:
                return param_pb2.ParamResult.RESULT_PERMISSION_DENIED
            if self == ParamResult.Result.COMPONENT_NOT_FOUND:
                return param_pb2.ParamResult.RESULT_COMPONENT_NOT_FOUND
            if self == ParamResult.Result.READ_ONLY:
                return param_pb2.ParamResult.RESULT_READ_ONLY
            if self == ParamResult.Result.TYPE_UNSUPPORTED:
                return param_pb2.ParamResult.RESULT_TYPE_UNSUPPORTED
            if self == ParamResult.Result.TYPE_MISMATCH:
                return param_pb2.ParamResult.RESULT_TYPE_MISMATCH
            if self == ParamResult.Result.READ_FAIL:
                return param_pb2.ParamResult.RESULT_READ_FAIL

        @staticmethod
        def translate_from_rpc(rpc_enum_value):
            """Parses a gRPC response"""
            if rpc_enum_value == param_pb2.ParamResult.RESULT_UNKNOWN:
                return ParamResult.Result.UNKNOWN
            if rpc_enum_value == param_pb2.ParamResult.RESULT_SUCCESS:
                return ParamResult.Result.SUCCESS
            if rpc_enum_value == param_pb2.ParamResult.RESULT_TIMEOUT:
                return ParamResult.Result.TIMEOUT
            if rpc_enum_value == param_pb2.ParamResult.RESULT_CONNECTION_ERROR:
                return ParamResult.Result.CONNECTION_ERROR
            if rpc_enum_value == param_pb2.ParamResult.RESULT_WRONG_TYPE:
                return ParamResult.Result.WRONG_TYPE
            if rpc_enum_value == param_pb2.ParamResult.RESULT_PARAM_NAME_TOO_LONG:
                return ParamResult.Result.PARAM_NAME_TOO_LONG
            if rpc_enum_value == param_pb2.ParamResult.RESULT_NO_SYSTEM:
                return ParamResult.Result.NO_SYSTEM
            if rpc_enum_value == param_pb2.ParamResult.RESULT_PARAM_VALUE_TOO_LONG:
                return ParamResult.Result.PARAM_VALUE_TOO_LONG
            if rpc_enum_value == param_pb2.ParamResult.RESULT_FAILED:
                return ParamResult.Result.FAILED
            if rpc_enum_value == param_pb2.ParamResult.RESULT_DOES_NOT_EXIST:
                return ParamResult.Result.DOES_NOT_EXIST
            if rpc_enum_value == param_pb2.ParamResult.RESULT_VALUE_OUT_OF_RANGE:
                return ParamResult.Result.VALUE_OUT_OF_RANGE
            if rpc_enum_value == param_pb2.ParamResult.RESULT_PERMISSION_DENIED:
                return ParamResult.Result.PERMISSION_DENIED
            if rpc_enum_value == param_pb2.ParamResult.RESULT_COMPONENT_NOT_FOUND:
                return ParamResult.Result.COMPONENT_NOT_FOUND
            if rpc_enum_value == param_pb2.ParamResult.RESULT_READ_ONLY:
                return ParamResult.Result.READ_ONLY
            if rpc_enum_value == param_pb2.ParamResult.RESULT_TYPE_UNSUPPORTED:
                return ParamResult.Result.TYPE_UNSUPPORTED
            if rpc_enum_value == param_pb2.ParamResult.RESULT_TYPE_MISMATCH:
                return ParamResult.Result.TYPE_MISMATCH
            if rpc_enum_value == param_pb2.ParamResult.RESULT_READ_FAIL:
                return ParamResult.Result.READ_FAIL

        def __str__(self):
            return self.name

    def __init__(self, result: ParamResult.Result, result_str: str):
        """Initializes the ParamResult object"""
        self.result = result
        self.result_str = result_str

    def __eq__(self, to_compare):
        """Checks if two ParamResult are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # ParamResult object
            return (self.result == to_compare.result) and (
                self.result_str == to_compare.result_str
            )

        except AttributeError:
            return False

    def __str__(self):
        """ParamResult in string representation"""
        struct_repr = ", ".join(
            ["result: " + str(self.result), "result_str: " + str(self.result_str)]
        )

        return f"ParamResult: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcParamResult):
        """Translates a gRPC struct to the SDK equivalent"""
        return ParamResult(
            ParamResult.Result.translate_from_rpc(rpcParamResult.result),
            rpcParamResult.result_str,
        )

    def translate_to_rpc(self, rpcParamResult):
        """Translates this SDK object into its gRPC equivalent"""

        rpcParamResult.result = self.result.translate_to_rpc()

        rpcParamResult.result_str = self.result_str


class ParamError(Exception):
    """Raised when a ParamResult is a fail code"""

    def __init__(self, result, origin, *params):
        self._result = result
        self._origin = origin
        self._params = params

    def __str__(self):
        return f"{self._result.result}: '{self._result.result_str}'; origin: {self._origin}; params: {self._params}"


class Param(AsyncBase):
    """
    Provide raw access to get and set parameters.

    Generated by dcsdkgen - MAVSDK Param API
    """

    # Plugin name
    name = "Param"

    def _setup_stub(self, channel):
        """Setups the api stub"""
        self._stub = param_pb2_grpc.ParamServiceStub(channel)

    def _extract_result(self, response):
        """Returns the response status and description"""
        return ParamResult.translate_from_rpc(response.param_result)

    async def get_param_int(self, name: str) -> int:
        """
        Get an int parameter.

        If the type is wrong, the result will be `WRONG_TYPE`.

        Parameters
        ----------
        name : str
             Name of the parameter

        Returns
        -------
        value : int
             Value of the requested parameter

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.GetParamIntRequest()

        request.name = name

        response = await self._stub.GetParamInt(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "get_param_int()", name)

        return response.value

    async def set_param_int(self, name: str, value: int) -> None:
        """
        Set an int parameter.

        If the type is wrong, the result will be `WRONG_TYPE`.

        Parameters
        ----------
        name : str
             Name of the parameter to set

        value : int
             Value the parameter should be set to

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.SetParamIntRequest()
        request.name = name
        request.value = value
        response = await self._stub.SetParamInt(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "set_param_int()", name, value)

    async def get_param_float(self, name: str) -> float:
        """
        Get a float parameter.

        If the type is wrong, the result will be `WRONG_TYPE`.

        Parameters
        ----------
        name : str
             Name of the parameter

        Returns
        -------
        value : float
             Value of the requested parameter

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.GetParamFloatRequest()

        request.name = name

        response = await self._stub.GetParamFloat(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "get_param_float()", name)

        return response.value

    async def set_param_float(self, name: str, value: float) -> None:
        """
        Set a float parameter.

        If the type is wrong, the result will be `WRONG_TYPE`.

        Parameters
        ----------
        name : str
             Name of the parameter to set

        value : float
             Value the parameter should be set to

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.SetParamFloatRequest()
        request.name = name
        request.value = value
        response = await self._stub.SetParamFloat(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "set_param_float()", name, value)

    async def get_param_custom(self, name: str) -> str:
        """
        Get a custom parameter.

        If the type is wrong, the result will be `WRONG_TYPE`.

        Parameters
        ----------
        name : str
             Name of the parameter

        Returns
        -------
        value : str
             Value of the requested parameter

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.GetParamCustomRequest()

        request.name = name

        response = await self._stub.GetParamCustom(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "get_param_custom()", name)

        return response.value

    async def set_param_custom(self, name: str, value: str) -> None:
        """
        Set a custom parameter.

        If the type is wrong, the result will be `WRONG_TYPE`.

        Parameters
        ----------
        name : str
             Name of the parameter to set

        value : str
             Value the parameter should be set to

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.SetParamCustomRequest()
        request.name = name
        request.value = value
        response = await self._stub.SetParamCustom(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "set_param_custom()", name, value)

    async def get_all_params(self) -> AllParams:
        """
        Get all parameters.

        Returns
        -------
        params : AllParams
             Collection of all parameters


        """

        request = param_pb2.GetAllParamsRequest()
        response = await self._stub.GetAllParams(request)

        return AllParams.translate_from_rpc(response.params)

    async def select_component(
        self, component_id: int, protocol_version: ProtocolVersion
    ) -> None:
        """
        Select component ID of parameter component to talk to and param protocol version.

        Default is the autopilot component (1), and Version (0).

        Parameters
        ----------
        component_id : int
             MAVLink component Id of component to select

        protocol_version : ProtocolVersion
             Protocol version

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.SelectComponentRequest()
        request.component_id = component_id

        request.protocol_version = protocol_version.translate_to_rpc()

        response = await self._stub.SelectComponent(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(
                result, "select_component()", component_id, protocol_version
            )

    async def clear_cache(self) -> None:
        """
        Clear the parameter cache of the selected component.

        Parameters are cached on disk so that GetAllParams can skip the download
        if they have not changed. After clearing the cache, the next GetAllParams
        downloads all parameters from the vehicle again.

        Raises
        ------
        ParamError
            If the request fails. The error contains the reason for the failure.
        """

        request = param_pb2.ClearCacheRequest()
        response = await self._stub.ClearCache(request)

        result = self._extract_result(response)

        if result.result != ParamResult.Result.SUCCESS:
            raise ParamError(result, "clear_cache()")
