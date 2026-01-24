"""Trip API schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TripCreate(BaseModel):
    """Schema for creating a trip."""

    title: str = Field(..., alias="name")
    description: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    session_id: Optional[str] = None


class TripUpdate(BaseModel):
    """Schema for updating a trip."""

    title: Optional[str] = Field(None, alias="name")
    description: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class TripResponse(BaseModel):
    """Schema for trip response."""

    id: str
    title: Optional[str] = Field(None, alias="name")
    description: Optional[str] = None
    destination: Optional[str] = None
    session_id: str
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True
        populate_by_name = True
