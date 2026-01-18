"""Live Interactions router."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from ..dependencies import get_current_user_id
from ..database import get_session
from ..models.live_interaction import LiveInteraction
from ..schemas.live_interaction import (
    LiveInteractionCreate,
    LiveInteractionUpdate,
    LiveInteractionResponse,
)
from sqlalchemy import select

router = APIRouter()


@router.get("/", response_model=List[LiveInteractionResponse])
async def get_live_interactions(
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get all live interactions for the current user."""
    result = await session.execute(
        select(LiveInteraction).where(LiveInteraction.user_id == user_id)
        .order_by(LiveInteraction.created_at.desc())
    )
    interactions = result.scalars().all()
    return interactions


@router.post("/", response_model=LiveInteractionResponse)
async def create_live_interaction(
    interaction_data: LiveInteractionCreate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Create a new live interaction."""
    interaction = LiveInteraction(**interaction_data.model_dump(), user_id=user_id)
    session.add(interaction)
    await session.commit()
    await session.refresh(interaction)
    return interaction


@router.get("/{interaction_id}", response_model=LiveInteractionResponse)
async def get_live_interaction(
    interaction_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get a specific live interaction."""
    result = await session.execute(
        select(LiveInteraction).where(
            LiveInteraction.id == interaction_id,
            LiveInteraction.user_id == user_id
        )
    )
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Live interaction not found")
    return interaction


@router.put("/{interaction_id}", response_model=LiveInteractionResponse)
async def update_live_interaction(
    interaction_id: int,
    interaction_data: LiveInteractionUpdate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Update a live interaction."""
    result = await session.execute(
        select(LiveInteraction).where(
            LiveInteraction.id == interaction_id,
            LiveInteraction.user_id == user_id
        )
    )
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Live interaction not found")
    
    update_data = interaction_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(interaction, field, value)
    
    await session.commit()
    await session.refresh(interaction)
    return interaction
