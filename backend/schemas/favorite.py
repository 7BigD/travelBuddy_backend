"""Favorite API schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class FavoriteCreate(BaseModel):
    """Schema for creating a favorite."""

    item_type: str
    item_id: int


class FavoriteResponse(BaseModel):
    """Schema for favorite response."""

    id: int
    user_id: str
    item_type: str
    item_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
