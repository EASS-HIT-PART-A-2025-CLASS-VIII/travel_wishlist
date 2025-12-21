from pydantic import BaseModel, Field, field_validator
from typing import Optional

class DestinationBase(BaseModel):
    """Base schema shared by create/response models."""
    name: str = Field(..., min_length=1)
    country: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)  # beach, city, nature, food, culture
    estimated_cost: float = Field(..., gt=0)
    priority: int = Field(..., ge=1, le=5)
    visited: bool = False
    notes: Optional[str] = None

    @field_validator("estimated_cost")
    @classmethod
    def cost_reasonable(cls, v):
        if v > 100000:
            raise ValueError("estimated_cost seems unrealistically high.")
        return v


class DestinationCreate(DestinationBase):
    """Payload for creating or replacing a destination."""
    pass


class DestinationUpdate(BaseModel):
    """Payload for partial updates. All fields are optional."""
    name: Optional[str] = Field(None, min_length=1)
    country: Optional[str] = Field(None, min_length=1)
    category: Optional[str] = Field(None, min_length=1)
    estimated_cost: Optional[float] = Field(None, gt=0)
    priority: Optional[int] = Field(None, ge=1, le=5)
    visited: Optional[bool] = None
    notes: Optional[str] = None

    @field_validator("estimated_cost")
    @classmethod
    def cost_reasonable(cls, v):
        if v is not None and v > 100000:
            raise ValueError("estimated_cost seems unrealistically high.")
        return v


class Destination(DestinationBase):
    """Response model for a destination with ID."""
    id: int
