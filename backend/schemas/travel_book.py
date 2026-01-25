"""Travel Book API schemas."""

from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel


class TravelBookCreate(BaseModel):
    """Schema for creating a travel book."""

    trip_id: Optional[str] = None
    content: Dict[str, Any]
    generated_by: Optional[str] = "gemini"


class TravelBookUpdate(BaseModel):
    """Schema for updating a travel book."""

    trip_id: Optional[str] = None
    content: Optional[Dict[str, Any]] = None
    generated_by: Optional[str] = None


class TravelBookResponse(BaseModel):
    """Schema for travel book response."""

    id: str
    trip_id: Optional[str] = None
    content: Dict[str, Any]
    generated_by: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
