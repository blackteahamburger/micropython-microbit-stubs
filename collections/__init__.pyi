from collections.abc import (
    ItemsView,
    Iterable,
    Iterator,
    KeysView,
    Reversible,
    ValuesView,
)
from typing import Any, Self, TypeVar, overload

_T1 = TypeVar("_T1")
_T2 = TypeVar("_T2")
_KT = TypeVar("_KT")
_VT = TypeVar("_VT")
_KT_co = TypeVar("_KT_co", covariant=True)
_VT_co = TypeVar("_VT_co", covariant=True)

def namedtuple(
    typename: str,
    field_names: str | Iterable[str],
    *,
    rename: bool = ...,
    module: str | None = ...,
    defaults: Iterable[Any] | None = ...,
) -> type[tuple[Any, ...]]: ...

class _OrderedDictKeysView(KeysView[_KT_co]):
    def __reversed__(self) -> Iterator[_KT_co]: ...

class _OrderedDictItemsView(ItemsView[_KT_co, _VT_co]):
    def __reversed__(self) -> Iterator[tuple[_KT_co, _VT_co]]: ...

class _OrderedDictValuesView(ValuesView[_VT_co]):
    def __reversed__(self) -> Iterator[_VT_co]: ...

class OrderedDict(dict[_KT, _VT], Reversible[_KT]):
    def popitem(self, last: bool = ...) -> tuple[_KT, _VT]: ...
    def move_to_end(self, key: _KT, last: bool = ...) -> None: ...
    def copy(self) -> Self: ...
    def __reversed__(self) -> Iterator[_KT]: ...
    def keys(self) -> _OrderedDictKeysView[_KT]: ...  # pyright: ignore[reportIncompatibleMethodOverride]
    def items(self) -> _OrderedDictItemsView[_KT, _VT]: ...  # pyright: ignore[reportIncompatibleMethodOverride]
    def values(self) -> _OrderedDictValuesView[_VT]: ...  # pyright: ignore[reportIncompatibleMethodOverride]
    def __eq__(self, value: object, /) -> bool: ...
    @overload
    def __or__(self, value: dict[_KT, _VT], /) -> Self: ...
    @overload
    def __or__(self, value: dict[_T1, _T2], /) -> OrderedDict[_KT | _T1, _VT | _T2]: ...
    @overload
    def __ror__(self, value: dict[_KT, _VT], /) -> Self: ...
    @overload
    def __ror__(
        self, value: dict[_T1, _T2], /
    ) -> OrderedDict[_KT | _T1, _VT | _T2]: ...  # type: ignore[misc]
