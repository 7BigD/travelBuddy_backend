"""Trip API schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TripCreate(BaseModel):
    """Schema for creating a trip."""

    name: str
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    destination_id: Optional[int] = None


class TripUpdate(BaseModel):
    """Schema for updating a trip."""

    name: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    destination_id: Optional[int] = None


class TripResponse(BaseModel):
    """Schema for trip response."""

    id: int
    name: str
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    destination_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    user_id: str

    class Config:
        from_attributes = True
