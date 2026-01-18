"""Travel Book API schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TravelBookCreate(BaseModel):
    """Schema for creating a travel book."""

    title: str
    description: Optional[str] = None
    cover_image_url: Optional[str] = None


class TravelBookUpdate(BaseModel):
    """Schema for updating a travel book."""

    title: Optional[str] = None
    description: Optional[str] = None
    cover_image_url: Optional[str] = None


class TravelBookResponse(BaseModel):
    """Schema for travel book response."""

    id: int
    user_id: str
    title: str
    description: Optional[str] = None
    cover_image_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
