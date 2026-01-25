"""Trip Plan API schemas."""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel


class TripPlanCreate(BaseModel):
    """Schema for creating a trip plan."""

    trip_id: Optional[str] = None
    plan_content: Dict[str, Any]
    model: Optional[str] = None


class TripPlanGenerateRequest(BaseModel):
    """Schema for generating a trip plan."""

    trip_id: str
    num_days: int = 3
    preferences: Optional[str] = None


class TripPlanUpdate(BaseModel):
    """Schema for updating a trip plan."""

    trip_id: Optional[str] = None
    plan_content: Optional[Dict[str, Any]] = None
    model: Optional[str] = None


class TripPlanResponse(BaseModel):
    """Schema for trip plan response."""

    id: str
    trip_id: Optional[str] = None
    plan_content: Dict[str, Any]
    model: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class TripPlanGenerateResponse(BaseModel):
    """Schema for trip plan generation response."""

    message: str
    plans_created: int
    plans: List[TripPlanResponse]
