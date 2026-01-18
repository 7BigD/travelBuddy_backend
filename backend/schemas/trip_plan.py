"""Trip Plan API schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TripPlanCreate(BaseModel):
    """Schema for creating a trip plan."""

    trip_id: int
    day_number: int
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class TripPlanUpdate(BaseModel):
    """Schema for updating a trip plan."""

    day_number: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class TripPlanResponse(BaseModel):
    """Schema for trip plan response."""

    id: int
    trip_id: int
    day_number: int
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    user_id: str

    class Config:
        from_attributes = True
