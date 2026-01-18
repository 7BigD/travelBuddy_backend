"""Favorites router."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from ..dependencies import get_current_user_id
from ..database import get_session
from ..models.favorite import Favorite
from ..schemas.favorite import FavoriteCreate, FavoriteResponse
from sqlalchemy import select

router = APIRouter()


@router.get("/", response_model=List[FavoriteResponse])
async def get_favorites(
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get all favorites for the current user."""
    result = await session.execute(
        select(Favorite).where(Favorite.user_id == user_id)
    )
    favorites = result.scalars().all()
    return favorites


@router.post("/", response_model=FavoriteResponse)
async def create_favorite(
    favorite_data: FavoriteCreate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Create a new favorite."""
    favorite = Favorite(**favorite_data.model_dump(), user_id=user_id)
    session.add(favorite)
    await session.commit()
    await session.refresh(favorite)
    return favorite


@router.delete("/{favorite_id}")
async def delete_favorite(
    favorite_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Delete a favorite."""
    result = await session.execute(
        select(Favorite).where(Favorite.id == favorite_id, Favorite.user_id == user_id)
    )
    favorite = result.scalar_one_or_none()
    if not favorite:
        raise HTTPException(status_code=404, detail="Favorite not found")
    
    await session.delete(favorite)
    await session.commit()
    return {"message": "Favorite deleted successfully"}
