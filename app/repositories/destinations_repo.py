from typing import Dict, List, Optional, Union
from app.schemas import Destination, DestinationCreate, DestinationUpdate

class InMemoryDestinationRepository:
    """Simple in-memory repository for Destination objects.

    Methods are intentionally simple for EX1. Replace with SQL-backed repo in EX2/EX3.
    """
    def __init__(self):
        self._items: Dict[int, Destination] = {}
        self._id_counter = 1

    def list_destinations(self) -> List[Destination]:
        """Return all stored destinations."""
        return list(self._items.values())

    def get_destination(self, destination_id: int) -> Optional[Destination]:
        """Get a destination by id or None if missing."""
        return self._items.get(destination_id)

    def create_destination(self, data: Union[DestinationCreate, dict]) -> Destination:
        """Create a Destination from DestinationCreate or raw dict."""
        # Accept dicts for seeding convenience
        payload = data if isinstance(data, dict) else data.model_dump()
        item = Destination(id=self._id_counter, **payload)
        self._items[self._id_counter] = item
        self._id_counter += 1
        return item

    def update_destination(self, destination_id: int, data: Union[DestinationCreate, DestinationUpdate], replace: bool = False) -> Optional[Destination]:
        """Update an existing destination.

        If replace=True the input must be a full DestinationCreate and will replace all fields (PUT).
        If replace=False partial updates are applied from DestinationUpdate (PATCH).
        Returns the updated Destination or None if not found.
        """
        existing = self._items.get(destination_id)
        if not existing:
            return None

        if replace:
            # full replace expects DestinationCreate-like data
            payload = data.model_dump() if not isinstance(data, dict) else data
            updated = Destination(id=destination_id, **payload)
            self._items[destination_id] = updated
            return updated

        # partial update
        changes = data.model_dump(exclude_none=True)
        updated_data = existing.model_copy()
        for k, v in changes.items():
            setattr(updated_data, k, v)
        self._items[destination_id] = updated_data
        return updated_data

    def delete_destination(self, destination_id: int) -> bool:
        """Delete a destination by id. Returns True if removed."""
        return self._items.pop(destination_id, None) is not None
