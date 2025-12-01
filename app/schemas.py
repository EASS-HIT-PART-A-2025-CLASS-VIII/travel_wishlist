from pydantic import BaseModel, Field, field_validator
from typing import Optional

class DestinationBase(BaseModel):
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
    """Incoming POST/PATCH payload."""
    pass


class Destination(DestinationBase):
    id: int
