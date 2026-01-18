"""Live Interaction model."""

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class LiveInteraction(SQLModel, table=True):
    """Live Interaction database model."""

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    interaction_type: str = Field(index=True)  # e.g., "question", "suggestion"
    content: str
    response: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
