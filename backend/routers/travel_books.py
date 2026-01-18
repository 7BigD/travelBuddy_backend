"""Travel Books router."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from ..dependencies import get_current_user_id
from ..database import get_session
from ..models.travel_book import TravelBook
from ..schemas.travel_book import TravelBookCreate, TravelBookUpdate, TravelBookResponse
from ..services.trip_aggregator import TripAggregatorService
from sqlalchemy import select

router = APIRouter()
trip_aggregator = TripAggregatorService()


@router.get("/", response_model=List[TravelBookResponse])
async def get_travel_books(
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get all travel books for the current user."""
    result = await session.execute(
        select(TravelBook).where(TravelBook.user_id == user_id)
    )
    books = result.scalars().all()
    return books


@router.post("/", response_model=TravelBookResponse)
async def create_travel_book(
    book_data: TravelBookCreate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Create a new travel book."""
    book = TravelBook(**book_data.model_dump(), user_id=user_id)
    session.add(book)
    await session.commit()
    await session.refresh(book)
    return book


@router.get("/{book_id}", response_model=TravelBookResponse)
async def get_travel_book(
    book_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get a specific travel book."""
    result = await session.execute(
        select(TravelBook).where(TravelBook.id == book_id, TravelBook.user_id == user_id)
    )
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Travel book not found")
    return book


@router.put("/{book_id}", response_model=TravelBookResponse)
async def update_travel_book(
    book_id: int,
    book_data: TravelBookUpdate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Update a travel book."""
    result = await session.execute(
        select(TravelBook).where(TravelBook.id == book_id, TravelBook.user_id == user_id)
    )
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Travel book not found")
    
    update_data = book_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(book, field, value)
    
    await session.commit()
    await session.refresh(book)
    return book


@router.delete("/{book_id}")
async def delete_travel_book(
    book_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Delete a travel book."""
    result = await session.execute(
        select(TravelBook).where(TravelBook.id == book_id, TravelBook.user_id == user_id)
    )
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Travel book not found")
    
    await session.delete(book)
    await session.commit()
    return {"message": "Travel book deleted successfully"}
