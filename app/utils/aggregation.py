from collections import Counter
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def most_common(values: Iterable[T | None]) -> T | None:
    counter = Counter(v for v in values if v is not None)
    if not counter:
        return None
    return counter.most_common(1)[0][0]


def top_n(values: Iterable[T | None], n: int) -> list[T]:
    counter = Counter(v for v in values if v is not None)
    return [value for value, _count in counter.most_common(n)]
