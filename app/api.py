from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.schemas import Destination, DestinationCreate
from app.repositories.destinations_repo import InMemoryDestinationRepository
from app.deps import get_repo

router = APIRouter(prefix="/destinations")

@router.get("/", response_model=List[Destination])
def list_destinations(repo: InMemoryDestinationRepository = Depends(get_repo)):
    return repo.list_destinations()

@router.get("/{destination_id}", response_model=Destination)
def get_destination(destination_id: int, repo: InMemoryDestinationRepository = Depends(get_repo)):
    item = repo.get_destination(destination_id)
    if not item:
        raise HTTPException(status_code=404, detail="Destination not found")
    return item

@router.post("/", response_model=Destination, status_code=status.HTTP_201_CREATED)
def create_destination(data: DestinationCreate, repo: InMemoryDestinationRepository = Depends(get_repo)):
    return repo.create_destination(data)

@router.delete("/{destination_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destination(destination_id: int, repo: InMemoryDestinationRepository = Depends(get_repo)):
    ok = repo.delete_destination(destination_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Destination not found")
