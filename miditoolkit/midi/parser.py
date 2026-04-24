from __future__ import annotations

import collections
import functools
from collections.abc import Sequence
from pathlib import Path

import mido
import numpy as np

from ..constants import DEFAULT_BPM, KEY_NUMBER_TO_MIDO_KEY_NAME
from .containers import (
    ControlChange,
    Instrument,
    KeySignature,
    Lyric,
    Marker,
    Note,
    Pedal,
    PitchBend,
    TempoChange,
    TimeSignature,
)

# We "hack" mido's Note_on messages checks to allow to add an "end" attribute, that
# will serve us to sort the messages in the good order when writing a MIDI file.
new_set = {"end", *mido.messages.SPEC_BY_TYPE["note_on"]["attribute_names"]}
mido.messages.SPEC_BY_TYPE["note_on"]["attribute_names"] = new_set
mido.messages.checks._CHECKS["end"] = mido.messages.checks.check_time


class MidiFile:
    def __init__(
        self,
        filename: Path | str | None = None,
        file=None,
        ticks_per_beat: int = 480,
        clip: bool = False,
        charset: str = "latin1",
    ):
        # create empty file
        self.ticks_per_beat: int = ticks_per_beat
        self.max_tick: int = 0
        self.tempo_changes: list[TempoChange] = []
        self.time_signature_changes: list[TimeSignature] = []
        self.key_signature_changes: list[KeySignature] = []
        self.lyrics: list[Lyric] = []
        self.markers: list[Marker] = []
        self.instruments: list[Instrument] = []

        # load file
        if filename or file:
            if filename:
                mido_obj = mido.MidiFile(filename=filename, clip=clip, charset=charset)
            else:
                mido_obj = mido.MidiFile(file=file, clip=clip, charset=charset)

            # ticks_per_beat
            self.ticks_per_beat = mido_obj.ticks_per_beat

            # convert delta time to cumulative time
            self._convert_delta_to_cumulative(mido_obj)

            # load tempo changes
            self.tempo_changes = self._load_tempo_changes(mido_obj)

            # load key signatures
            self.key_signature_changes = self._load_key_signatures(mido_obj)

            # load time signatures
            self.time_signature_changes = self._load_time_signatures(mido_obj)

            # load markers
            self.markers = self._load_markers(mido_obj)

            # load lyrics
            self.lyrics = self._load_lyrics(mido_obj)

            # sort events by time
            self.time_signature_changes.sort(key=lambda ts: ts.time)
            self.key_signature_changes.sort(key=lambda ks: ks.time)
            self.lyrics.sort(key=lambda lyc: lyc.time)

            # compute max tick
            self.max_tick = max([max([e.time for e in t]) for t in mido_obj.tracks]) + 1

            # load instruments
            self.instruments = self._load_instruments(mido_obj)

        # tick and sec mapping

    @staticmethod
    def _convert_delta_to_cumulative(mido_obj: mido.MidiFile):
        pass

    @staticmethod
    def _load_tempo_changes(mido_obj: mido.MidiFile) -> list[TempoChange]:
        # default bpm
        pass

    @staticmethod
    def _load_time_signatures(mido_obj: mido.MidiFile) -> list[TimeSignature]:
        # no default
        pass

    @staticmethod
    def _load_key_signatures(mido_obj: mido.MidiFile) -> list[KeySignature]:
        # no default
        pass

    @staticmethod
    def _load_markers(mido_obj: mido.MidiFile) -> list[Marker]:
        # no default
        pass

    @staticmethod
    def _load_lyrics(mido_obj: mido.MidiFile) -> list[Lyric]:
        # no default
        pass

    @staticmethod
    def _load_instruments(midi_data: mido.MidiFile) -> list[Instrument]:
        pass

    def get_tick_to_time_mapping(self) -> np.ndarray:
        pass

    @property
    def num_instruments(self) -> int:
        pass

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        output_list = [
            f"ticks per beat: {self.ticks_per_beat}",
            f"max tick: {self.max_tick}",
            f"tempo changes: {len(self.tempo_changes)}",
            f"time sig: {len(self.time_signature_changes)}",
            f"key sig: {len(self.key_signature_changes)}",
            f"markers: {len(self.markers)}",
            f"lyrics: {bool(len(self.lyrics))}",
            f"instruments: {self.num_instruments}",
        ]
        output_str = "\n".join(output_list)
        return output_str

    def __eq__(self, other):
        # Similarly to `Instrument`, we check that the MIDIs attributes are respectively equal.
        if self.ticks_per_beat != other.ticks_per_beat:
            return False

        # Check list attributes.
        # These list should all contain objects that is either a dataclass or implements `__eq__`.
        lists_attr = [name for name, val in vars(self).items() if isinstance(val, list)]
        for list_attr in lists_attr:
            if len(getattr(self, list_attr)) != len(getattr(other, list_attr)):
                return False
            if any(
                a1 != a2
                for a1, a2 in zip(
                    getattr(self, list_attr), getattr(other, list_attr), strict=False
                )
            ):
                return False

        # All good, both MIDIs holds the exact same content
        return True

    def dump(
        self,
        filename: str | Path | None = None,
        file=None,
        segment: tuple[int, int] | None = None,
        shift: bool = True,
        instrument_idx: int | None = None,
        charset: str = "latin1",
    ):
        # comparison function
        pass


def _is_note_within_tick_range(
    note: Note,
    start_tick: int,
    end_tick: int,
    shift: bool = False,
    adapt_note_times: bool = False,
) -> bool:
    r"""

    Args:
        note: note to check.
        start_tick: starting tick.
        end_tick: ending tick.
        shift: if True, will shift the note's start and end times by `start_tick`.
        adapt_note_times: if True, will cut the start and end note times to fit within the range.

    Returns: whether the note is within the time range.

    """
    pass


def _include_meta_events_within_tick_range(
    events: Sequence[mido.MetaMessage | mido.Message],
    start_tick: int,
    end_tick: int,
    shift: bool = False,
    front: bool = True,
) -> Sequence[mido.MetaMessage]:
    r"""

    Args:
        events: meta messages to check.
        start_tick: starting tick.
        end_tick: ending tick.
        shift: if True, will shift the note's start and end times by `start_tick`.
        front: will make sure the message coming last before the `start_tick` is kept and its time set at `start_tick`.

    Returns: list of meta messages within the given tick range

    """
    pass


def _get_tick_eq_of_second(sec: float | int, tick_to_time: np.ndarray) -> int:
    pass


def _get_tick_to_second_mapping(
    ticks_per_beat: int, max_tick: int, tempo_changes: Sequence[TempoChange]
) -> np.ndarray:
    pass
