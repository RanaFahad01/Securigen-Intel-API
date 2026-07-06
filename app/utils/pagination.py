from dataclasses import dataclass
from typing import TypeVar

T = TypeVar("T")


@dataclass
class PageInfo:
    number: int
    size: int
    total_elements: int
    total_pages: int


def paginate(items: list[T], page: int, size: int) -> tuple[list[T], PageInfo]:
    total_elements = len(items)
    total_pages = (total_elements + size - 1) // size if size > 0 else 0
    start = page * size
    content = items[start : start + size]
    return content, PageInfo(number=page, size=size, total_elements=total_elements, total_pages=total_pages)
