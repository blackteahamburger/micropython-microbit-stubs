from microbit import Button, MicroBitDigitalPin

def off() -> None: ...
def deep_sleep(
    ms: int | None = None,
    wake_on: MicroBitDigitalPin
    | Button
    | tuple[MicroBitDigitalPin | Button, ...]
    | None = None,
    run_every: bool = True,
) -> None: ...
