from _helpers import ReadableBuffer, WriteableBuffer
from microbit import MicroBitDigitalPin

def init(
    baudrate: int = 1000000,
    bits: int = 8,
    mode: int = 0,
    sclk: MicroBitDigitalPin = ...,
    mosi: MicroBitDigitalPin = ...,
    miso: MicroBitDigitalPin = ...,
) -> None: ...
def read(nbytes: int, out: int = 0) -> bytes: ...
def write(buffer: ReadableBuffer) -> None: ...
def write_readinto(out: WriteableBuffer, in_: ReadableBuffer) -> None: ...
