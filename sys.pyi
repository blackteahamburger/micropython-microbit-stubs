from typing import Any, NoReturn

def exit(retval: object = ...) -> NoReturn: ...
def print_exception(exc: Exception) -> None: ...

argv: list[str]
byteorder: str

class _implementation:
    name: str
    version: tuple[int, int, int]

implementation: _implementation
maxsize: int
modules: dict[str, Any]
path: list[str]
platform: str
version: str
version_info: tuple[int, int, int]
