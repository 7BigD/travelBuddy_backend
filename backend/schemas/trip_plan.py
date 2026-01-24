"""Trip Plan API schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class TripPlanCreate(BaseModel):
    """Schema for creating a trip plan."""

    trip_id: str
    day_number: int
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class TripPlanGenerateRequest(BaseModel):
    """Schema for generating a trip plan."""

    trip_id: str
    num_days: int = 3
    preferences: Optional[str] = None


class TripPlanUpdate(BaseModel):
    """Schema for updating a trip plan."""

    day_number: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class TripPlanResponse(BaseModel):
    """Schema for trip plan response."""

    id: str
    trip_id: str
    day_number: int
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TripPlanGenerateResponse(BaseModel):
    """Schema for trip plan generation response."""

    message: str
    plans_created: int
    plans: List[TripPlanResponse]
