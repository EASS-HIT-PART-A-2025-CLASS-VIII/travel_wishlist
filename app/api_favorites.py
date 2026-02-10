from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from db import crud

router = APIRouter(prefix="/favorites", tags=["favorites"])


@router.get("/")
def list_favorites(db: Session = Depends(get_db)):
    return crud.get_favorite_destinations(db)


@router.post("/{destination_id}")
def toggle_favorite(destination_id: int, db: Session = Depends(get_db)):
    return crud.toggle_favorite(db, destination_id)
