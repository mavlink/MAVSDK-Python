from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SongElement(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SONG_ELEMENT_STYLE_LEGATO: _ClassVar[SongElement]
    SONG_ELEMENT_STYLE_NORMAL: _ClassVar[SongElement]
    SONG_ELEMENT_STYLE_STACCATO: _ClassVar[SongElement]
    SONG_ELEMENT_DURATION_1: _ClassVar[SongElement]
    SONG_ELEMENT_DURATION_2: _ClassVar[SongElement]
    SONG_ELEMENT_DURATION_4: _ClassVar[SongElement]
    SONG_ELEMENT_DURATION_8: _ClassVar[SongElement]
    SONG_ELEMENT_DURATION_16: _ClassVar[SongElement]
    SONG_ELEMENT_DURATION_32: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_A: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_B: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_C: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_D: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_E: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_F: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_G: _ClassVar[SongElement]
    SONG_ELEMENT_NOTE_PAUSE: _ClassVar[SongElement]
    SONG_ELEMENT_SHARP: _ClassVar[SongElement]
    SONG_ELEMENT_FLAT: _ClassVar[SongElement]
    SONG_ELEMENT_OCTAVE_UP: _ClassVar[SongElement]
    SONG_ELEMENT_OCTAVE_DOWN: _ClassVar[SongElement]

SONG_ELEMENT_STYLE_LEGATO: SongElement
SONG_ELEMENT_STYLE_NORMAL: SongElement
SONG_ELEMENT_STYLE_STACCATO: SongElement
SONG_ELEMENT_DURATION_1: SongElement
SONG_ELEMENT_DURATION_2: SongElement
SONG_ELEMENT_DURATION_4: SongElement
SONG_ELEMENT_DURATION_8: SongElement
SONG_ELEMENT_DURATION_16: SongElement
SONG_ELEMENT_DURATION_32: SongElement
SONG_ELEMENT_NOTE_A: SongElement
SONG_ELEMENT_NOTE_B: SongElement
SONG_ELEMENT_NOTE_C: SongElement
SONG_ELEMENT_NOTE_D: SongElement
SONG_ELEMENT_NOTE_E: SongElement
SONG_ELEMENT_NOTE_F: SongElement
SONG_ELEMENT_NOTE_G: SongElement
SONG_ELEMENT_NOTE_PAUSE: SongElement
SONG_ELEMENT_SHARP: SongElement
SONG_ELEMENT_FLAT: SongElement
SONG_ELEMENT_OCTAVE_UP: SongElement
SONG_ELEMENT_OCTAVE_DOWN: SongElement

class PlayTuneRequest(_message.Message):
    __slots__ = ("tune_description",)
    TUNE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    tune_description: TuneDescription
    def __init__(
        self, tune_description: _Optional[_Union[TuneDescription, _Mapping]] = ...
    ) -> None: ...

class PlayTuneResponse(_message.Message):
    __slots__ = ("tune_result",)
    TUNE_RESULT_FIELD_NUMBER: _ClassVar[int]
    tune_result: TuneResult
    def __init__(
        self, tune_result: _Optional[_Union[TuneResult, _Mapping]] = ...
    ) -> None: ...

class TuneDescription(_message.Message):
    __slots__ = ("song_elements", "tempo")
    SONG_ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    TEMPO_FIELD_NUMBER: _ClassVar[int]
    song_elements: _containers.RepeatedScalarFieldContainer[SongElement]
    tempo: int
    def __init__(
        self,
        song_elements: _Optional[_Iterable[_Union[SongElement, str]]] = ...,
        tempo: _Optional[int] = ...,
    ) -> None: ...

class TuneResult(_message.Message):
    __slots__ = ("result", "result_str")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[TuneResult.Result]
        RESULT_SUCCESS: _ClassVar[TuneResult.Result]
        RESULT_INVALID_TEMPO: _ClassVar[TuneResult.Result]
        RESULT_TUNE_TOO_LONG: _ClassVar[TuneResult.Result]
        RESULT_ERROR: _ClassVar[TuneResult.Result]
        RESULT_NO_SYSTEM: _ClassVar[TuneResult.Result]

    RESULT_UNKNOWN: TuneResult.Result
    RESULT_SUCCESS: TuneResult.Result
    RESULT_INVALID_TEMPO: TuneResult.Result
    RESULT_TUNE_TOO_LONG: TuneResult.Result
    RESULT_ERROR: TuneResult.Result
    RESULT_NO_SYSTEM: TuneResult.Result
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_STR_FIELD_NUMBER: _ClassVar[int]
    result: TuneResult.Result
    result_str: str
    def __init__(
        self,
        result: _Optional[_Union[TuneResult.Result, str]] = ...,
        result_str: _Optional[str] = ...,
    ) -> None: ...
