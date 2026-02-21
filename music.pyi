from microbit import MicroBitDigitalPin

DADADADUM: tuple[str, ...]
ENTERTAINER: tuple[str, ...]
PRELUDE: tuple[str, ...]
ODE: tuple[str, ...]
NYAN: tuple[str, ...]
RINGTONE: tuple[str, ...]
FUNK: tuple[str, ...]
BLUES: tuple[str, ...]
BIRTHDAY: tuple[str, ...]
WEDDING: tuple[str, ...]
FUNERAL: tuple[str, ...]
PUNCHLINE: tuple[str, ...]
PYTHON: tuple[str, ...]
BADDY: tuple[str, ...]
CHASE: tuple[str, ...]
BA_DING: tuple[str, ...]
WAWAWAWAA: tuple[str, ...]
JUMP_UP: tuple[str, ...]
JUMP_DOWN: tuple[str, ...]
POWER_UP: tuple[str, ...]
POWER_DOWN: tuple[str, ...]

def set_tempo(ticks: int = 4, bpm: int = 120) -> None: ...
def get_tempo() -> tuple[int, int]: ...
def play(
    music: str | list[str] | tuple[str, ...],
    pin: MicroBitDigitalPin | None = ...,
    wait: bool = True,
    loop: bool = False,
) -> None: ...
def pitch(
    frequency: int,
    duration: int = -1,
    pin: MicroBitDigitalPin | None = ...,
    wait: bool = True,
) -> None: ...
def stop(pin: MicroBitDigitalPin | None = ...) -> None: ...
def reset() -> None: ...
