from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class Destination(Base):
    __tablename__ = "destinations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    country = Column(String)
    category = Column(String)
    estimated_cost = Column(Integer)
    priority = Column(Integer)
    visited = Column(Boolean, default=False)
    notes = Column(String)

    favorite = relationship("Favorite", back_populates="destination", uselist=False)


class Favorite(Base):
    __tablename__ = "favorites"
    id = Column(Integer, primary_key=True, index=True)
    destination_id = Column(Integer, ForeignKey("destinations.id"), unique=True)

    destination = relationship("Destination", back_populates="favorite")

