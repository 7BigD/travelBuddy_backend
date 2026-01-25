"""Trips router."""

from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, status

from ..schemas.trip import TripCreate, TripUpdate, TripResponse
from ..utils.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[TripResponse])
def list_trips():
    """Get all trips."""
    supabase = get_supabase()
    res = supabase.table("trips").select("*").execute()
    return res.data or []


@router.get("/{trip_id}", response_model=TripResponse)
def get_trip(trip_id: str):
    """Get a specific trip."""
    supabase = get_supabase()
    res = (
        supabase.table("trips")
        .select("*")
        .eq("id", trip_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip not found")
    return res.data


@router.post("/", response_model=TripResponse, status_code=status.HTTP_201_CREATED)
def create_trip(payload: TripCreate):
    """Create a new trip."""
    supabase = get_supabase()
    data = payload.model_dump(exclude={"description"}, by_alias=False)
    # Supabase client JSON-encodes the payload; Python datetime objects are not JSON serializable.
    # Also, our Supabase schema typically uses `date` columns, so store YYYY-MM-DD when possible.
    if isinstance(data.get("start_date"), datetime):
        data["start_date"] = data["start_date"].date().isoformat()
    if isinstance(data.get("end_date"), datetime):
        data["end_date"] = data["end_date"].date().isoformat()

    res = supabase.table("trips").insert(data).execute()
    return res.data[0]


@router.put("/{trip_id}", response_model=TripResponse)
def update_trip(trip_id: str, payload: TripUpdate):
    """Update a trip."""
    supabase = get_supabase()
    update_data = payload.model_dump(exclude_unset=True, exclude={"description"}, by_alias=False)
    if isinstance(update_data.get("start_date"), datetime):
        update_data["start_date"] = update_data["start_date"].date().isoformat()
    if isinstance(update_data.get("end_date"), datetime):
        update_data["end_date"] = update_data["end_date"].date().isoformat()
    res = (
        supabase.table("trips")
        .update(update_data)
        .eq("id", trip_id)
        .execute()
    )
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip not found")
    return res.data[0]


@router.delete("/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_trip(trip_id: str):
    """Delete a trip."""
    supabase = get_supabase()
    res = supabase.table("trips").delete().eq("id", trip_id).execute()
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip not found")
