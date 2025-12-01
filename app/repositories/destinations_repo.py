from typing import Dict, List, Optional
from app.schemas import Destination, DestinationCreate

class InMemoryDestinationRepository:
    def __init__(self):
        self._items: Dict[int, Destination] = {}
        self._id_counter = 1

    def list_destinations(self) -> List[Destination]:
        return list(self._items.values())

    def get_destination(self, destination_id: int) -> Optional[Destination]:
        return self._items.get(destination_id)

    def create_destination(self, data: DestinationCreate) -> Destination:
        item = Destination(id=self._id_counter, **data.model_dump())
        self._items[self._id_counter] = item
        self._id_counter += 1
        return item

    def delete_destination(self, destination_id: int) -> bool:
        return self._items.pop(destination_id, None) is not None
