from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SendMessageRequest(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: MavlinkMessage
    def __init__(
        self, message: _Optional[_Union[MavlinkMessage, _Mapping]] = ...
    ) -> None: ...

class SendMessageResponse(_message.Message):
    __slots__ = ("mavlink_direct_result",)
    MAVLINK_DIRECT_RESULT_FIELD_NUMBER: _ClassVar[int]
    mavlink_direct_result: MavlinkDirectResult
    def __init__(
        self,
        mavlink_direct_result: _Optional[_Union[MavlinkDirectResult, _Mapping]] = ...,
    ) -> None: ...

class SubscribeMessageRequest(_message.Message):
    __slots__ = ("message_name",)
    MESSAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    message_name: str
    def __init__(self, message_name: _Optional[str] = ...) -> None: ...

class MessageResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: MavlinkMessage
    def __init__(
        self, message: _Optional[_Union[MavlinkMessage, _Mapping]] = ...
    ) -> None: ...

class LoadCustomXmlRequest(_message.Message):
    __slots__ = ("xml_content",)
    XML_CONTENT_FIELD_NUMBER: _ClassVar[int]
    xml_content: str
    def __init__(self, xml_content: _Optional[str] = ...) -> None: ...

class LoadCustomXmlResponse(_message.Message):
    __slots__ = ("mavlink_direct_result",)
    MAVLINK_DIRECT_RESULT_FIELD_NUMBER: _ClassVar[int]
    mavlink_direct_result: MavlinkDirectResult
    def __init__(
        self,
        mavlink_direct_result: _Optional[_Union[MavlinkDirectResult, _Mapping]] = ...,
    ) -> None: ...

class SendCommandRequest(_message.Message):
    __slots__ = ("command",)
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    command: MavlinkMessage
    def __init__(
        self, command: _Optional[_Union[MavlinkMessage, _Mapping]] = ...
    ) -> None: ...

class SendCommandResponse(_message.Message):
    __slots__ = ("mavlink_direct_result", "ack")
    MAVLINK_DIRECT_RESULT_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    mavlink_direct_result: MavlinkDirectResult
    ack: MavlinkMessage
    def __init__(
        self,
        mavlink_direct_result: _Optional[_Union[MavlinkDirectResult, _Mapping]] = ...,
        ack: _Optional[_Union[MavlinkMessage, _Mapping]] = ...,
    ) -> None: ...

class MavlinkMessage(_message.Message):
    __slots__ = (
        "message_name",
        "system_id",
        "component_id",
        "target_system_id",
        "target_component_id",
        "fields_json",
    )
    MESSAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_ID_FIELD_NUMBER: _ClassVar[int]
    COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_SYSTEM_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_COMPONENT_ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_JSON_FIELD_NUMBER: _ClassVar[int]
    message_name: str
    system_id: int
    component_id: int
    target_system_id: int
    target_component_id: int
    fields_json: str
    def __init__(
        self,
        message_name: _Optional[str] = ...,
        system_id: _Optional[int] = ...,
        component_id: _Optional[int] = ...,
        target_system_id: _Optional[int] = ...,
        target_component_id: _Optional[int] = ...,
        fields_json: _Optional[str] = ...,
    ) -> None: ...

class MavlinkDirectResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[MavlinkDirectResult.Result]
        RESULT_SUCCESS: _ClassVar[MavlinkDirectResult.Result]
        RESULT_ERROR: _ClassVar[MavlinkDirectResult.Result]
        RESULT_INVALID_MESSAGE: _ClassVar[MavlinkDirectResult.Result]
        RESULT_INVALID_FIELD: _ClassVar[MavlinkDirectResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[MavlinkDirectResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[MavlinkDirectResult.Result]
        RESULT_TIMEOUT: _ClassVar[MavlinkDirectResult.Result]

    RESULT_UNKNOWN: MavlinkDirectResult.Result
    RESULT_SUCCESS: MavlinkDirectResult.Result
    RESULT_ERROR: MavlinkDirectResult.Result
    RESULT_INVALID_MESSAGE: MavlinkDirectResult.Result
    RESULT_INVALID_FIELD: MavlinkDirectResult.Result
    RESULT_CONNECTION_ERROR: MavlinkDirectResult.Result
    RESULT_NO_SYSTEM: MavlinkDirectResult.Result
    RESULT_TIMEOUT: MavlinkDirectResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: MavlinkDirectResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[MavlinkDirectResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
