from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from db.database import get_db
from db import crud, models
from app.schemas import Destination, DestinationCreate, DestinationUpdate

router = APIRouter(prefix="/destinations")


# -----------------------
# Helpers to convert ORM → Pydantic
# -----------------------
def orm_to_schema(dest: models.Destination) -> Destination:
    return Destination(
        id=dest.id,
        name=dest.name,
        country=dest.country,
        category=dest.category,
        estimated_cost=dest.estimated_cost,
        priority=dest.priority,
        visited=dest.visited,
        notes=dest.notes,
    )


# -----------------------
# Routes
# -----------------------

@router.get("/", response_model=List[Destination])
def list_destinations(db: Session = Depends(get_db)):
    """List all destinations."""
    return [orm_to_schema(d) for d in crud.get_destinations(db)]


@router.get("/{destination_id}", response_model=Destination)
def get_destination(destination_id: int, db: Session = Depends(get_db)):
    """Get a single destination by ID."""
    dest = db.query(models.Destination).filter(models.Destination.id == destination_id).first()
    if not dest:
        raise HTTPException(status_code=404, detail="Destination not found")
    return orm_to_schema(dest)


@router.post("/", response_model=Destination, status_code=status.HTTP_201_CREATED)
def create_destination(data: DestinationCreate, db: Session = Depends(get_db)):
    """Create a new destination."""
    dest_dict = data.dict()
    return orm_to_schema(crud.create_destination(db, dest_dict))


@router.put("/{destination_id}", response_model=Destination)
def replace_destination(destination_id: int, data: DestinationCreate, db: Session = Depends(get_db)):
    """Replace an existing destination fully (PUT). Returns 404 if not found."""
    dest_dict = data.dict()
    updated = db.query(models.Destination).filter(models.Destination.id == destination_id).first()
    if not updated:
        raise HTTPException(status_code=404, detail="Destination not found")
    for key, value in dest_dict.items():
        setattr(updated, key, value)
    db.commit()
    db.refresh(updated)
    return orm_to_schema(updated)


@router.patch("/{destination_id}", response_model=Destination)
def update_destination(destination_id: int, data: DestinationUpdate, db: Session = Depends(get_db)):
    """Partially update destination fields (PATCH). Returns 404 if not found."""
    updated = db.query(models.Destination).filter(models.Destination.id == destination_id).first()
    if not updated:
        raise HTTPException(status_code=404, detail="Destination not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(updated, key, value)
    db.commit()
    db.refresh(updated)
    return orm_to_schema(updated)


@router.delete("/{destination_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destination(destination_id: int, db: Session = Depends(get_db)):
    """Delete a destination."""
    dest = db.query(models.Destination).filter(models.Destination.id == destination_id).first()
    if not dest:
        raise HTTPException(status_code=404, detail="Destination not found")
    db.delete(dest)
    db.commit()
    return

@router.get("/favorites", response_model=List[Destination])
def list_favorites(db: Session = Depends(get_db)):
    favs = crud.get_favorites(db)
    return [orm_to_schema(d) for d in favs]

@router.post("/{destination_id}/favorite")
def toggle_favorite(destination_id: int, db: Session = Depends(get_db)):
    crud.toggle_favorite(db, destination_id)
    return {"status": "ok"}

