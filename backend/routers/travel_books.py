"""Travel Books router."""

from typing import List

from fastapi import APIRouter, HTTPException, status

from ..schemas.travel_book import TravelBookCreate, TravelBookUpdate, TravelBookResponse
from ..utils.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[TravelBookResponse])
def list_travel_books():
    """Get all travel books."""
    supabase = get_supabase()
    res = supabase.table("travel_books").select("*").execute()
    return res.data or []


@router.get("/{book_id}", response_model=TravelBookResponse)
def get_travel_book(book_id: str):
    """Get a specific travel book."""
    supabase = get_supabase()
    res = (
        supabase.table("travel_books")
        .select("*")
        .eq("id", book_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Travel book not found")
    return res.data


@router.post("/", response_model=TravelBookResponse, status_code=status.HTTP_201_CREATED)
def create_travel_book(payload: TravelBookCreate):
    """Create a new travel book."""
    supabase = get_supabase()
    res = supabase.table("travel_books").insert(payload.model_dump()).single().execute()
    return res.data


@router.put("/{book_id}", response_model=TravelBookResponse)
def update_travel_book(book_id: str, payload: TravelBookUpdate):
    """Update a travel book."""
    supabase = get_supabase()
    update_data = payload.model_dump(exclude_unset=True)
    res = (
        supabase.table("travel_books")
        .update(update_data)
        .eq("id", book_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Travel book not found")
    return res.data


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_travel_book(book_id: str):
    """Delete a travel book."""
    supabase = get_supabase()
    res = supabase.table("travel_books").delete().eq("id", book_id).execute()
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Travel book not found")
