from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Device(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEVICE_TELEM1: _ClassVar[Device]
    DEVICE_TELEM2: _ClassVar[Device]
    DEVICE_GPS1: _ClassVar[Device]
    DEVICE_GPS2: _ClassVar[Device]
    DEVICE_SHELL: _ClassVar[Device]
    DEVICE_SERIAL0: _ClassVar[Device]
    DEVICE_SERIAL1: _ClassVar[Device]
    DEVICE_SERIAL2: _ClassVar[Device]
    DEVICE_SERIAL3: _ClassVar[Device]
    DEVICE_SERIAL4: _ClassVar[Device]
    DEVICE_SERIAL5: _ClassVar[Device]
    DEVICE_SERIAL6: _ClassVar[Device]
    DEVICE_SERIAL7: _ClassVar[Device]
    DEVICE_SERIAL8: _ClassVar[Device]
    DEVICE_SERIAL9: _ClassVar[Device]

DEVICE_TELEM1: Device
DEVICE_TELEM2: Device
DEVICE_GPS1: Device
DEVICE_GPS2: Device
DEVICE_SHELL: Device
DEVICE_SERIAL0: Device
DEVICE_SERIAL1: Device
DEVICE_SERIAL2: Device
DEVICE_SERIAL3: Device
DEVICE_SERIAL4: Device
DEVICE_SERIAL5: Device
DEVICE_SERIAL6: Device
DEVICE_SERIAL7: Device
DEVICE_SERIAL8: Device
DEVICE_SERIAL9: Device

class SendRequest(_message.Message):
    __slots__ = ("command", "device")
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    command: str
    device: Device
    def __init__(
        self,
        command: _Optional[str] = ...,
        device: _Optional[_Union[Device, str]] = ...,
    ) -> None: ...

class SendResponse(_message.Message):
    __slots__ = ("shell_result",)
    SHELL_RESULT_FIELD_NUMBER: _ClassVar[int]
    shell_result: ShellResult
    def __init__(
        self, shell_result: _Optional[_Union[ShellResult, _Mapping]] = ...
    ) -> None: ...

class SubscribeReceiveRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Receive(_message.Message):
    __slots__ = ("data", "device")
    DATA_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    data: str
    device: Device
    def __init__(
        self, data: _Optional[str] = ..., device: _Optional[_Union[Device, str]] = ...
    ) -> None: ...

class ReceiveResponse(_message.Message):
    __slots__ = ("receive",)
    RECEIVE_FIELD_NUMBER: _ClassVar[int]
    receive: Receive
    def __init__(self, receive: _Optional[_Union[Receive, _Mapping]] = ...) -> None: ...

class ShellResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ShellResult.Result]
        RESULT_SUCCESS: _ClassVar[ShellResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[ShellResult.Result]
        RESULT_CONNECTION_ERROR: _ClassVar[ShellResult.Result]
        RESULT_NO_RESPONSE: _ClassVar[ShellResult.Result]
        RESULT_BUSY: _ClassVar[ShellResult.Result]
        RESULT_INVALID_ARGUMENT: _ClassVar[ShellResult.Result]

    RESULT_UNKNOWN: ShellResult.Result
    RESULT_SUCCESS: ShellResult.Result
    RESULT_NO_SYSTEM: ShellResult.Result
    RESULT_CONNECTION_ERROR: ShellResult.Result
    RESULT_NO_RESPONSE: ShellResult.Result
    RESULT_BUSY: ShellResult.Result
    RESULT_INVALID_ARGUMENT: ShellResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ShellResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ShellResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
