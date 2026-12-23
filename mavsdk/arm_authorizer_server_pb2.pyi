from . import mavsdk_options_pb2 as _mavsdk_options_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RejectionReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REJECTION_REASON_GENERIC: _ClassVar[RejectionReason]
    REJECTION_REASON_NONE: _ClassVar[RejectionReason]
    REJECTION_REASON_INVALID_WAYPOINT: _ClassVar[RejectionReason]
    REJECTION_REASON_TIMEOUT: _ClassVar[RejectionReason]
    REJECTION_REASON_AIRSPACE_IN_USE: _ClassVar[RejectionReason]
    REJECTION_REASON_BAD_WEATHER: _ClassVar[RejectionReason]

REJECTION_REASON_GENERIC: RejectionReason
REJECTION_REASON_NONE: RejectionReason
REJECTION_REASON_INVALID_WAYPOINT: RejectionReason
REJECTION_REASON_TIMEOUT: RejectionReason
REJECTION_REASON_AIRSPACE_IN_USE: RejectionReason
REJECTION_REASON_BAD_WEATHER: RejectionReason

class SubscribeArmAuthorizationRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ArmAuthorizationResponse(_message.Message):
    __slots__ = ("system_id",)
    SYSTEM_ID_FIELD_NUMBER: _ClassVar[int]
    system_id: int
    def __init__(self, system_id: _Optional[int] = ...) -> None: ...

class AcceptArmAuthorizationRequest(_message.Message):
    __slots__ = ("valid_time_s",)
    VALID_TIME_S_FIELD_NUMBER: _ClassVar[int]
    valid_time_s: int
    def __init__(self, valid_time_s: _Optional[int] = ...) -> None: ...

class AcceptArmAuthorizationResponse(_message.Message):
    __slots__ = ("arm_authorizer_server_result",)
    ARM_AUTHORIZER_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    arm_authorizer_server_result: ArmAuthorizerServerResult
    def __init__(
        self,
        arm_authorizer_server_result: _Optional[
            _Union[ArmAuthorizerServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class RejectArmAuthorizationRequest(_message.Message):
    __slots__ = ("temporarily", "reason", "extra_info")
    TEMPORARILY_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    EXTRA_INFO_FIELD_NUMBER: _ClassVar[int]
    temporarily: bool
    reason: RejectionReason
    extra_info: int
    def __init__(
        self,
        temporarily: bool = ...,
        reason: _Optional[_Union[RejectionReason, str]] = ...,
        extra_info: _Optional[int] = ...,
    ) -> None: ...

class RejectArmAuthorizationResponse(_message.Message):
    __slots__ = ("arm_authorizer_server_result",)
    ARM_AUTHORIZER_SERVER_RESULT_FIELD_NUMBER: _ClassVar[int]
    arm_authorizer_server_result: ArmAuthorizerServerResult
    def __init__(
        self,
        arm_authorizer_server_result: _Optional[
            _Union[ArmAuthorizerServerResult, _Mapping]
        ] = ...,
    ) -> None: ...

class ArmAuthorizerServerResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ArmAuthorizerServerResult.Result]
        RESULT_SUCCESS: _ClassVar[ArmAuthorizerServerResult.Result]
        RESULT_FAILED: _ClassVar[ArmAuthorizerServerResult.Result]

    RESULT_UNKNOWN: ArmAuthorizerServerResult.Result
    RESULT_SUCCESS: ArmAuthorizerServerResult.Result
    RESULT_FAILED: ArmAuthorizerServerResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: ArmAuthorizerServerResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[ArmAuthorizerServerResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
