# -*- coding: utf-8 -*-
# DO NOT EDIT! This file is auto-generated from
# https://github.com/mavlink/MAVSDK-Python/tree/main/other/templates/py
from __future__ import annotations

from collections.abc import AsyncIterator

from ._base import AsyncBase
from . import mavlink_direct_server_pb2, mavlink_direct_server_pb2_grpc
from enum import Enum


class MavlinkMessage:
    """
    A complete MAVLink message with all header information and fields

    Parameters
    ----------
    message_name : str
         MAVLink message name (e.g., "HEARTBEAT", "GLOBAL_POSITION_INT")

    system_id : int
         System ID of the sender (for received messages)

    component_id : int
         Component ID of the sender (for received messages)

    target_system_id : int
         Target system ID (for sending, 0 for broadcast)

    target_component_id : int
         Target component ID (for sending, 0 for broadcast)

    fields_json : str
         All message fields as single JSON object

    """

    def __init__(
        self,
        message_name: str,
        system_id: int,
        component_id: int,
        target_system_id: int,
        target_component_id: int,
        fields_json: str,
    ):
        """Initializes the MavlinkMessage object"""
        self.message_name = message_name
        self.system_id = system_id
        self.component_id = component_id
        self.target_system_id = target_system_id
        self.target_component_id = target_component_id
        self.fields_json = fields_json

    def __eq__(self, to_compare):
        """Checks if two MavlinkMessage are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # MavlinkMessage object
            return (
                (self.message_name == to_compare.message_name)
                and (self.system_id == to_compare.system_id)
                and (self.component_id == to_compare.component_id)
                and (self.target_system_id == to_compare.target_system_id)
                and (self.target_component_id == to_compare.target_component_id)
                and (self.fields_json == to_compare.fields_json)
            )

        except AttributeError:
            return False

    def __str__(self):
        """MavlinkMessage in string representation"""
        struct_repr = ", ".join(
            [
                "message_name: " + str(self.message_name),
                "system_id: " + str(self.system_id),
                "component_id: " + str(self.component_id),
                "target_system_id: " + str(self.target_system_id),
                "target_component_id: " + str(self.target_component_id),
                "fields_json: " + str(self.fields_json),
            ]
        )

        return f"MavlinkMessage: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcMavlinkMessage):
        """Translates a gRPC struct to the SDK equivalent"""
        return MavlinkMessage(
            rpcMavlinkMessage.message_name,
            rpcMavlinkMessage.system_id,
            rpcMavlinkMessage.component_id,
            rpcMavlinkMessage.target_system_id,
            rpcMavlinkMessage.target_component_id,
            rpcMavlinkMessage.fields_json,
        )

    def translate_to_rpc(self, rpcMavlinkMessage):
        """Translates this SDK object into its gRPC equivalent"""

        rpcMavlinkMessage.message_name = self.message_name

        rpcMavlinkMessage.system_id = self.system_id

        rpcMavlinkMessage.component_id = self.component_id

        rpcMavlinkMessage.target_system_id = self.target_system_id

        rpcMavlinkMessage.target_component_id = self.target_component_id

        rpcMavlinkMessage.fields_json = self.fields_json


class MavlinkDirectServerResult:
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
        Possible results returned for action requests.

        Values
        ------
        UNKNOWN
             Unknown result

        SUCCESS
             Request succeeded

        ERROR
             Error

        INVALID_MESSAGE
             Invalid MAVLink message

        INVALID_FIELD
             Invalid field name or value

        CONNECTION_ERROR
             Connection error

        NO_SYSTEM
             No system connected

        TIMEOUT
             Request timed out

        """

        UNKNOWN = 0
        SUCCESS = 1
        ERROR = 2
        INVALID_MESSAGE = 3
        INVALID_FIELD = 4
        CONNECTION_ERROR = 5
        NO_SYSTEM = 6
        TIMEOUT = 7

        def translate_to_rpc(self):
            if self == MavlinkDirectServerResult.Result.UNKNOWN:
                return (
                    mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_UNKNOWN
                )
            if self == MavlinkDirectServerResult.Result.SUCCESS:
                return (
                    mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_SUCCESS
                )
            if self == MavlinkDirectServerResult.Result.ERROR:
                return mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_ERROR
            if self == MavlinkDirectServerResult.Result.INVALID_MESSAGE:
                return mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_INVALID_MESSAGE
            if self == MavlinkDirectServerResult.Result.INVALID_FIELD:
                return mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_INVALID_FIELD
            if self == MavlinkDirectServerResult.Result.CONNECTION_ERROR:
                return mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_CONNECTION_ERROR
            if self == MavlinkDirectServerResult.Result.NO_SYSTEM:
                return (
                    mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_NO_SYSTEM
                )
            if self == MavlinkDirectServerResult.Result.TIMEOUT:
                return (
                    mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_TIMEOUT
                )

        @staticmethod
        def translate_from_rpc(rpc_enum_value):
            """Parses a gRPC response"""
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_UNKNOWN
            ):
                return MavlinkDirectServerResult.Result.UNKNOWN
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_SUCCESS
            ):
                return MavlinkDirectServerResult.Result.SUCCESS
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_ERROR
            ):
                return MavlinkDirectServerResult.Result.ERROR
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_INVALID_MESSAGE
            ):
                return MavlinkDirectServerResult.Result.INVALID_MESSAGE
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_INVALID_FIELD
            ):
                return MavlinkDirectServerResult.Result.INVALID_FIELD
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_CONNECTION_ERROR
            ):
                return MavlinkDirectServerResult.Result.CONNECTION_ERROR
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_NO_SYSTEM
            ):
                return MavlinkDirectServerResult.Result.NO_SYSTEM
            if (
                rpc_enum_value
                == mavlink_direct_server_pb2.MavlinkDirectServerResult.RESULT_TIMEOUT
            ):
                return MavlinkDirectServerResult.Result.TIMEOUT

        def __str__(self):
            return self.name

    def __init__(self, result: MavlinkDirectServerResult.Result, result_str: str):
        """Initializes the MavlinkDirectServerResult object"""
        self.result = result
        self.result_str = result_str

    def __eq__(self, to_compare):
        """Checks if two MavlinkDirectServerResult are the same"""
        try:
            # Try to compare - this likely fails when it is compared to a non
            # MavlinkDirectServerResult object
            return (self.result == to_compare.result) and (
                self.result_str == to_compare.result_str
            )

        except AttributeError:
            return False

    def __str__(self):
        """MavlinkDirectServerResult in string representation"""
        struct_repr = ", ".join(
            ["result: " + str(self.result), "result_str: " + str(self.result_str)]
        )

        return f"MavlinkDirectServerResult: [{struct_repr}]"

    @staticmethod
    def translate_from_rpc(rpcMavlinkDirectServerResult):
        """Translates a gRPC struct to the SDK equivalent"""
        return MavlinkDirectServerResult(
            MavlinkDirectServerResult.Result.translate_from_rpc(
                rpcMavlinkDirectServerResult.result
            ),
            rpcMavlinkDirectServerResult.result_str,
        )

    def translate_to_rpc(self, rpcMavlinkDirectServerResult):
        """Translates this SDK object into its gRPC equivalent"""

        rpcMavlinkDirectServerResult.result = self.result.translate_to_rpc()

        rpcMavlinkDirectServerResult.result_str = self.result_str


class MavlinkDirectServerError(Exception):
    """Raised when a MavlinkDirectServerResult is a fail code"""

    def __init__(self, result, origin, *params):
        self._result = result
        self._origin = origin
        self._params = params

    def __str__(self):
        return f"{self._result.result}: '{self._result.result_str}'; origin: {self._origin}; params: {self._params}"


class MavlinkDirectServer(AsyncBase):
    """
    Enable direct MAVLink communication using libmav from a server component.

    Unlike MavlinkDirect, this does not require a discovered system: it sends from
    the local server component, which makes it suitable for broadcasting messages
    (e.g. as an autopilot or custom component) without a connected counterpart.

    Generated by dcsdkgen - MAVSDK MavlinkDirectServer API
    """

    # Plugin name
    name = "MavlinkDirectServer"

    def _setup_stub(self, channel):
        """Setups the api stub"""
        self._stub = mavlink_direct_server_pb2_grpc.MavlinkDirectServerServiceStub(
            channel
        )

    def _extract_result(self, response):
        """Returns the response status and description"""
        return MavlinkDirectServerResult.translate_from_rpc(
            response.mavlink_direct_server_result
        )

    async def send_message(self, message: MavlinkMessage) -> None:
        """
        Send a MAVLink message directly.

        This allows sending any MAVLink message with full control over the message content.
        Leave target_system_id and target_component_id at 0 to broadcast.

        Parameters
        ----------
        message : MavlinkMessage
             The MAVLink message to send

        Raises
        ------
        MavlinkDirectServerError
            If the request fails. The error contains the reason for the failure.
        """

        request = mavlink_direct_server_pb2.SendMessageRequest()

        message.translate_to_rpc(request.message)

        response = await self._stub.SendMessage(request)

        result = self._extract_result(response)

        if result.result != MavlinkDirectServerResult.Result.SUCCESS:
            raise MavlinkDirectServerError(result, "send_message()", message)

    async def message(self, message_name: str) -> AsyncIterator[MavlinkMessage]:
        """
        Subscribe to incoming MAVLink messages.

        This provides direct access to incoming MAVLink messages. Use an empty string
        in message_name to subscribe to all messages, or specify a message name
        (e.g., "HEARTBEAT") to filter for specific message types. Unlike the
        MavlinkDirect (client) plugin, this is not scoped to a single system: it
        receives matching messages from all systems.

        Parameters
        ----------
        message_name : str
             MAVLink message name to filter for (e.g., "HEARTBEAT"), empty string = all messages

        Yields
        -------
        message : MavlinkMessage
             The received MAVLink message


        """

        request = mavlink_direct_server_pb2.SubscribeMessageRequest()
        request.message_name = message_name
        message_stream = self._stub.SubscribeMessage(request)

        try:
            async for response in message_stream:
                yield MavlinkMessage.translate_from_rpc(response.message)
        finally:
            message_stream.cancel()

    async def load_custom_xml(self, xml_content: str) -> None:
        """
        Load custom MAVLink message definitions from XML.

        This allows loading custom MAVLink message definitions at runtime,
        extending the available message types beyond the built-in definitions.

        Parameters
        ----------
        xml_content : str
             The custom MAVLink XML definition content

        Raises
        ------
        MavlinkDirectServerError
            If the request fails. The error contains the reason for the failure.
        """

        request = mavlink_direct_server_pb2.LoadCustomXmlRequest()
        request.xml_content = xml_content
        response = await self._stub.LoadCustomXml(request)

        result = self._extract_result(response)

        if result.result != MavlinkDirectServerResult.Result.SUCCESS:
            raise MavlinkDirectServerError(result, "load_custom_xml()", xml_content)

    async def command(self, command: int) -> AsyncIterator[MavlinkMessage]:
        """
        Subscribe to incoming commands with a given command ID.

        Delivers COMMAND_LONG and COMMAND_INT messages with this command ID that are
        addressed to this server component; check message_name to see which one it is.

        While subscribed, MAVSDK does not ack the command itself, so every command
        received must be answered by sending a COMMAND_ACK with SendMessage, addressed
        to the sender (system_id/component_id of the received command) and with
        "command" set to the command ID. For a command that takes a while, send acks
        with MAV_RESULT_IN_PROGRESS and "progress" in percent (255 if unknown) about
        once per second while it runs, so the sender knows it is still going, then
        the final result.

        The sender may retransmit the command if the ack is lost, so the same command
        can arrive more than once.

        Parameters
        ----------
        command : int
             MAV_CMD to subscribe to

        Yields
        -------
        command : MavlinkMessage
             The received COMMAND_LONG or COMMAND_INT


        """

        request = mavlink_direct_server_pb2.SubscribeCommandRequest()
        request.command = command
        command_stream = self._stub.SubscribeCommand(request)

        try:
            async for response in command_stream:
                yield MavlinkMessage.translate_from_rpc(response.command)
        finally:
            command_stream.cancel()
