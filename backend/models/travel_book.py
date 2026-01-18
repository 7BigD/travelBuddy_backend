"""Travel Book model."""

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class TravelBook(SQLModel, table=True):
    """Travel Book database model."""

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    title: str = Field(index=True)
    description: Optional[str] = None
    cover_image_url: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
