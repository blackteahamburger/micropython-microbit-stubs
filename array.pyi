from collections.abc import Iterable, MutableSequence
from typing import ClassVar, Literal, Self, TypeVar, overload

type _IntTypeCode = Literal["b", "B", "h", "H", "i", "I", "l", "L", "q", "Q"]
type _FloatTypeCode = Literal["f", "d"]
_T = TypeVar("_T", int, float)

class array(MutableSequence[_T]):
    @overload
    def __new__(
        cls: type[array[int]],
        typecode: _IntTypeCode,
        initializer: bytes | bytearray | Iterable[int] = ...,
        /,
    ) -> array[int]: ...
    @overload
    def __new__(
        cls: type[array[float]],
        typecode: _FloatTypeCode,
        initializer: bytes | bytearray | Iterable[float] = ...,
        /,
    ) -> array[float]: ...
    @overload
    def __new__(cls, typecode: str, initializer: Iterable[_T], /) -> Self: ...
    @overload
    def __new__(
        cls, typecode: str, initializer: bytes | bytearray = ..., /
    ) -> Self: ...
    def append(self, v: _T, /) -> None: ...  # pyright: ignore[reportIncompatibleMethodOverride]
    def extend(self, bb: Iterable[_T], /) -> None: ...  # pyright: ignore[reportIncompatibleMethodOverride]
    insert: ClassVar[None]  # pyright: ignore[reportIncompatibleMethodOverride]
    def __len__(self) -> int: ...
    @overload
    def __getitem__(self, i: int) -> _T: ...
    @overload
    def __getitem__(self, s: slice) -> array[_T]: ...
    @overload
    def __setitem__(self, i: int, o: _T) -> None: ...
    @overload
    def __setitem__(self, s: slice, o: array[_T]) -> None: ...  # pyright: ignore[reportIncompatibleMethodOverride]
    __delitem__: None  # pyright: ignore[reportIncompatibleMethodOverride]
    def __add__(self, x: array[_T]) -> array[_T]: ...
    def __iadd__(self, x: array[_T]) -> Self: ...  # pyright: ignore[reportIncompatibleMethodOverride]

ArrayType = array
