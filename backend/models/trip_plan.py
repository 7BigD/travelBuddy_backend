"""Trip Plan model."""

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class TripPlan(SQLModel, table=True):
    """Trip Plan database model."""

    id: Optional[int] = Field(default=None, primary_key=True)
    trip_id: int = Field(foreign_key="trip.id", index=True)
    day_number: int = Field(index=True)
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: str = Field(index=True)
