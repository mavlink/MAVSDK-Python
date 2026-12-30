from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubscribeConnectionStateRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ConnectionStateResponse(_message.Message):
    __slots__ = ("connection_state",)
    CONNECTION_STATE_FIELD_NUMBER: _ClassVar[int]
    connection_state: ConnectionState
    def __init__(
        self, connection_state: _Optional[_Union[ConnectionState, _Mapping]] = ...
    ) -> None: ...

class SetMavlinkTimeoutRequest(_message.Message):
    __slots__ = ("timeout_s",)
    TIMEOUT_S_FIELD_NUMBER: _ClassVar[int]
    timeout_s: float
    def __init__(self, timeout_s: _Optional[float] = ...) -> None: ...

class SetMavlinkTimeoutResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FeedHeartbeatWatchdogRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FeedHeartbeatWatchdogResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetHeartbeatWatchdogTimeoutRequest(_message.Message):
    __slots__ = ("timeout_s",)
    TIMEOUT_S_FIELD_NUMBER: _ClassVar[int]
    timeout_s: float
    def __init__(self, timeout_s: _Optional[float] = ...) -> None: ...

class SetHeartbeatWatchdogTimeoutResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ConnectionState(_message.Message):
    __slots__ = ("is_connected",)
    IS_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    is_connected: bool
    def __init__(self, is_connected: bool = ...) -> None: ...
