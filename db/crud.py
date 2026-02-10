from sqlalchemy.orm import Session
from .models import Destination, Favorite


# -----------------------
# Destinations
# -----------------------

def get_destinations(db: Session):
    return db.query(Destination).all()


def create_destination(db: Session, data: dict):
    dest = Destination(**data)
    db.add(dest)
    db.commit()
    db.refresh(dest)
    return dest


def delete_destination(db: Session, dest_id: int):
    dest = db.query(Destination).filter(Destination.id == dest_id).first()
    if dest:
        db.delete(dest)
        db.commit()


# -----------------------
# Favorites
# -----------------------

def add_favorite(db: Session, dest_id: int):
    fav = Favorite(destination_id=dest_id)
    db.add(fav)
    db.commit()


def get_favorite_destinations(db: Session):
    return db.query(Destination).join(Favorite).all()

def toggle_favorite(db: Session, destination_id: int):
    fav = db.query(Favorite).filter(Favorite.destination_id == destination_id).first()
    if fav:
        db.delete(fav)
        db.commit()
        return {"ok": True, "msg": "Removed from favorites"}
    else:
        fav = Favorite(destination_id=destination_id)
        db.add(fav)
        db.commit()
        return {"ok": True, "msg": "Added to favorites"}

def get_favorites(db):
    return (
        db.query(Destination)
        .join(Favorite)
        .all()
    )
