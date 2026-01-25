"""Favorite API schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class FavoriteCreate(BaseModel):
    """Schema for creating a favorite."""

    url: str
    trip_id: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None


class FavoriteResponse(BaseModel):
    """Schema for favorite response."""

    id: str
    trip_id: Optional[str] = None
    url: str
    title: Optional[str] = None
    description: Optional[str] = None
    parsed_content: Optional[dict] = None
    created_at: datetime

    class Config:
        from_attributes = True
