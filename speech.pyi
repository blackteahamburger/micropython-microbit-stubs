from microbit import MicroBitDigitalPin

def translate(words: str) -> str: ...
def pronounce(
    phonemes: str,
    pitch: int = 64,
    speed: int = 72,
    mouth: int = 128,
    throat: int = 128,
    pin: MicroBitDigitalPin | None = ...,
) -> None: ...
def say(
    words: str,
    pitch: int = 64,
    speed: int = 72,
    mouth: int = 128,
    throat: int = 128,
    pin: MicroBitDigitalPin = ...,
) -> None: ...
def sing(
    phonemes: str,
    pitch: int = 64,
    speed: int = 72,
    mouth: int = 128,
    throat: int = 128,
    pin: MicroBitDigitalPin = ...,
) -> None: ...
