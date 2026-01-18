"""Live Interaction API schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class LiveInteractionCreate(BaseModel):
    """Schema for creating a live interaction."""

    interaction_type: str
    content: str


class LiveInteractionUpdate(BaseModel):
    """Schema for updating a live interaction."""

    response: Optional[str] = None


class LiveInteractionResponse(BaseModel):
    """Schema for live interaction response."""

    id: int
    user_id: str
    interaction_type: str
    content: str
    response: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
