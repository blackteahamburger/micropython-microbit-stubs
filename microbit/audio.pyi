from collections.abc import Iterable
from typing import ClassVar

from microbit import MicroBitDigitalPin, Sound

def play(
    source: Iterable[AudioFrame] | Sound | SoundEffect,
    wait: bool = True,
    pin: MicroBitDigitalPin = ...,
    return_pin: MicroBitDigitalPin | None = None,
) -> None: ...
def is_playing() -> bool: ...
def stop() -> None: ...

class SoundEffect:
    WAVEFORM_SINE: ClassVar[int]
    WAVEFORM_SAWTOOTH: ClassVar[int]
    WAVEFORM_TRIANGLE: ClassVar[int]
    WAVEFORM_SQUARE: ClassVar[int]
    WAVEFORM_NOISE: ClassVar[int]
    SHAPE_LINEAR: ClassVar[int]
    SHAPE_CURVE: ClassVar[int]
    SHAPE_LOG: ClassVar[int]
    FX_NONE: ClassVar[int]
    FX_TREMOLO: ClassVar[int]
    FX_VIBRATO: ClassVar[int]
    FX_WARBLE: ClassVar[int]
    freq_start: int
    freq_end: int
    duration: int
    vol_start: int
    vol_end: int
    waveform: int
    fx: int
    shape: int
    def __init__(
        self,
        freq_start: int = 500,
        freq_end: int = 2500,
        duration: int = 500,
        vol_start: int = 255,
        vol_end: int = 0,
        waveform: int = ...,
        fx: int = ...,
        shape: int = ...,
    ) -> None: ...
    def copy(self) -> SoundEffect: ...

class AudioFrame:
    def copyfrom(self, other: AudioFrame) -> None: ...
    def __len__(self) -> int: ...
    def __setitem__(self, key: int, value: int) -> None: ...
    def __getitem__(self, key: int) -> int: ...
