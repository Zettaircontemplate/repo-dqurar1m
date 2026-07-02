"""Base service with shared CRUD operations."""

from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class BaseService(Generic[T]):
    """Base class for services managing a keyed collection of entities."""

    def __init__(self) -> None:
        self._items: dict[str, T] = {}

    def get(self, key: str) -> Optional[T]:
        """Get an entity by its key."""
        return self._items.get(key)

    def remove(self, key: str) -> bool:
        """Remove an entity by its key. Returns True if found and removed."""
        if key in self._items:
            del self._items[key]
            return True
        return False

    def list_all(self) -> list[T]:
        """Return all entities."""
        return list(self._items.values())

    def count(self) -> int:
        """Return the number of entities."""
        return len(self._items)
