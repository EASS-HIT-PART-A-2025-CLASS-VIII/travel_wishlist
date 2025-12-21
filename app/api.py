from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.schemas import Destination, DestinationCreate, DestinationUpdate
from app.repositories.destinations_repo import InMemoryDestinationRepository
from app.deps import get_repo

router = APIRouter(prefix="/destinations")

@router.get("/", response_model=List[Destination])
def list_destinations(repo: InMemoryDestinationRepository = Depends(get_repo)):
    """List all destinations."""
    return repo.list_destinations()

@router.get("/{destination_id}", response_model=Destination)
def get_destination(destination_id: int, repo: InMemoryDestinationRepository = Depends(get_repo)):
    """Get a single destination by ID."""
    item = repo.get_destination(destination_id)
    if not item:
        raise HTTPException(status_code=404, detail="Destination not found")
    return item

@router.post("/", response_model=Destination, status_code=status.HTTP_201_CREATED)
def create_destination(data: DestinationCreate, repo: InMemoryDestinationRepository = Depends(get_repo)):
    """Create a new destination."""
    return repo.create_destination(data)

@router.put("/{destination_id}", response_model=Destination)
def replace_destination(destination_id: int, data: DestinationCreate, repo: InMemoryDestinationRepository = Depends(get_repo)):
    """Replace an existing destination fully (PUT). Returns 404 if not found."""
    updated = repo.update_destination(destination_id, data, replace=True)
    if not updated:
        raise HTTPException(status_code=404, detail="Destination not found")
    return updated

@router.patch("/{destination_id}", response_model=Destination)
def update_destination(destination_id: int, data: DestinationUpdate, repo: InMemoryDestinationRepository = Depends(get_repo)):
    """Partially update destination fields (PATCH). Returns 404 if not found."""
    updated = repo.update_destination(destination_id, data, replace=False)
    if not updated:
        raise HTTPException(status_code=404, detail="Destination not found")
    return updated

@router.delete("/{destination_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destination(destination_id: int, repo: InMemoryDestinationRepository = Depends(get_repo)):
    """Delete a destination."""
    ok = repo.delete_destination(destination_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Destination not found")
