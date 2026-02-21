from collections.abc import Callable
from typing import overload

from _helpers import ReadableBuffer

# V2 only
from . import accelerometer as accelerometer
from . import audio as audio
from . import compass as compass
from . import display as display
from . import i2c as i2c
from . import microphone as microphone
from . import speaker as speaker
from . import spi as spi
from . import uart as uart

class run_every:
    def __init__(
        self,
        callback: Callable[[], object] | None = None,
        days: int = 0,
        h: int = 0,
        minutes: int = 0,
        s: int = 0,
        ms: int = 0,
    ) -> None: ...
    def __call__(self, callback: Callable[[], object]) -> run_every: ...

def panic(n: int) -> None: ...
def reset() -> None: ...
@overload
def scale(value: float, from_: tuple[float, float], to: tuple[int, int]) -> int: ...
@overload
def scale(
    value: float, from_: tuple[float, float], to: tuple[float, float]
) -> float: ...
def sleep(n: float) -> None: ...
def running_time() -> int: ...
def temperature() -> int: ...
def set_volume(v: int) -> None: ...

class Button:
    def is_pressed(self) -> bool: ...
    def was_pressed(self) -> bool: ...
    def get_presses(self) -> int: ...

button_a: Button
button_b: Button

class MicroBitDigitalPin:
    NO_PULL: int
    PULL_UP: int
    PULL_DOWN: int
    def read_digital(self) -> int: ...
    def write_digital(self, value: int) -> None: ...
    def set_pull(self, value: int) -> None: ...
    def get_pull(self) -> int: ...
    def get_mode(self) -> str: ...
    def write_analog(self, value: int) -> None: ...
    def set_analog_period(self, period: int) -> None: ...
    def set_analog_period_microseconds(self, period: int) -> None: ...

class MicroBitAnalogDigitalPin(MicroBitDigitalPin):
    def read_analog(self) -> int: ...

class MicroBitTouchPin(MicroBitAnalogDigitalPin):
    CAPACITIVE: int
    RESISTIVE: int
    def is_touched(self) -> bool: ...
    def set_touch_mode(self, value: int) -> None: ...

pin0: MicroBitTouchPin
pin1: MicroBitTouchPin
pin2: MicroBitTouchPin
pin3: MicroBitAnalogDigitalPin
pin4: MicroBitAnalogDigitalPin
pin5: MicroBitDigitalPin
pin6: MicroBitDigitalPin
pin7: MicroBitDigitalPin
pin8: MicroBitDigitalPin
pin9: MicroBitDigitalPin
pin10: MicroBitAnalogDigitalPin
pin11: MicroBitDigitalPin
pin12: MicroBitDigitalPin
pin13: MicroBitDigitalPin
pin14: MicroBitDigitalPin
pin15: MicroBitDigitalPin
pin16: MicroBitDigitalPin
pin19: MicroBitDigitalPin
pin20: MicroBitDigitalPin
pin_logo: MicroBitTouchPin
pin_speaker: MicroBitAnalogDigitalPin

class Image:
    HEART: Image
    HEART_SMALL: Image
    HAPPY: Image
    SMILE: Image
    SAD: Image
    CONFUSED: Image
    ANGRY: Image
    ASLEEP: Image
    SURPRISED: Image
    SILLY: Image
    FABULOUS: Image
    MEH: Image
    YES: Image
    NO: Image
    CLOCK12: Image
    CLOCK11: Image
    CLOCK10: Image
    CLOCK9: Image
    CLOCK8: Image
    CLOCK7: Image
    CLOCK6: Image
    CLOCK5: Image
    CLOCK4: Image
    CLOCK3: Image
    CLOCK2: Image
    CLOCK1: Image
    ARROW_N: Image
    ARROW_NE: Image
    ARROW_E: Image
    ARROW_SE: Image
    ARROW_S: Image
    ARROW_SW: Image
    ARROW_W: Image
    ARROW_NW: Image
    TRIANGLE: Image
    TRIANGLE_LEFT: Image
    CHESSBOARD: Image
    DIAMOND: Image
    DIAMOND_SMALL: Image
    SQUARE: Image
    SQUARE_SMALL: Image
    RABBIT: Image
    COW: Image
    MUSIC_CROTCHET: Image
    MUSIC_QUAVER: Image
    MUSIC_QUAVERS: Image
    PITCHFORK: Image
    XMAS: Image
    PACMAN: Image
    TARGET: Image
    TSHIRT: Image
    ROLLERSKATE: Image
    DUCK: Image
    HOUSE: Image
    TORTOISE: Image
    BUTTERFLY: Image
    STICKFIGURE: Image
    GHOST: Image
    SWORD: Image
    GIRAFFE: Image
    SKULL: Image
    UMBRELLA: Image
    SNAKE: Image
    SCISSORS: Image
    ALL_CLOCKS: list[Image]
    ALL_ARROWS: list[Image]
    @overload
    def __init__(self, string: str) -> None: ...
    @overload
    def __init__(
        self, width: int = 5, height: int = 5, buffer: ReadableBuffer | None = None
    ) -> None: ...
    def width(self) -> int: ...
    def height(self) -> int: ...
    def set_pixel(self, x: int, y: int, value: int) -> None: ...
    def get_pixel(self, x: int, y: int) -> int: ...
    def shift_left(self, n: int) -> Image: ...
    def shift_right(self, n: int) -> Image: ...
    def shift_up(self, n: int) -> Image: ...
    def shift_down(self, n: int) -> Image: ...
    def crop(self, x: int, y: int, w: int, h: int) -> Image: ...
    def copy(self) -> Image: ...
    def invert(self) -> Image: ...
    def fill(self, value: int) -> None: ...
    def blit(
        self, src: Image, x: int, y: int, w: int, h: int, xdest: int = 0, ydest: int = 0
    ) -> None: ...
    def __add__(self, other: Image) -> Image: ...
    def __sub__(self, other: Image) -> Image: ...
    def __mul__(self, n: float) -> Image: ...
    def __truediv__(self, n: float) -> Image: ...

class SoundEvent:
    LOUD: SoundEvent
    QUIET: SoundEvent

class Sound:
    GIGGLE: Sound
    HAPPY: Sound
    HELLO: Sound
    MYSTERIOUS: Sound
    SAD: Sound
    SLIDE: Sound
    SOARING: Sound
    SPRING: Sound
    TWINKLE: Sound
    YAWN: Sound
