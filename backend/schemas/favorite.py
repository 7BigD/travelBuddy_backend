"""Favorite API schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class FavoriteCreate(BaseModel):
    """Schema for creating a favorite."""

    url: str


class FavoriteResponse(BaseModel):
    """Schema for favorite response."""

    id: str
    url: str
    title: Optional[str] = None
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
