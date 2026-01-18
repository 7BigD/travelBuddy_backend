"""Favorite model."""

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class Favorite(SQLModel, table=True):
    """Favorite database model."""

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    item_type: str = Field(index=True)  # e.g., "trip", "poi", "destination"
    item_id: int = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
