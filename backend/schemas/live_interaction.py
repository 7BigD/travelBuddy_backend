"""Live Interaction API schemas."""

from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field


class LiveInteractionCreate(BaseModel):
    """Schema for creating a live interaction."""

    trip_id: Optional[str] = None
    interaction_type: str
    input_content: str = Field(..., alias="content")
    response_content: Optional[str] = Field(default=None, alias="response")
    metadata: Optional[Dict[str, Any]] = None

    class Config:
        populate_by_name = True


class LiveInteractionUpdate(BaseModel):
    """Schema for updating a live interaction."""

    trip_id: Optional[str] = None
    interaction_type: Optional[str] = None
    input_content: Optional[str] = Field(default=None, alias="content")
    response_content: Optional[str] = Field(default=None, alias="response")
    metadata: Optional[Dict[str, Any]] = None

    class Config:
        populate_by_name = True


class LiveInteractionResponse(BaseModel):
    """Schema for live interaction response."""

    id: str
    trip_id: Optional[str] = None
    interaction_type: str
    input_content: str = Field(..., alias="content")
    response_content: Optional[str] = Field(default=None, alias="response")
    metadata: Optional[Dict[str, Any]] = None
    created_at: datetime

    class Config:
        from_attributes = True
        populate_by_name = True