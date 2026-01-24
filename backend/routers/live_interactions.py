"""Live Interactions router."""

from typing import List

from fastapi import APIRouter, HTTPException, status

from ..schemas.live_interaction import (
    LiveInteractionCreate,
    LiveInteractionUpdate,
    LiveInteractionResponse,
)
from ..utils.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[LiveInteractionResponse])
def list_live_interactions():
    """Get all live interactions."""
    supabase = get_supabase()
    res = (
        supabase.table("live_interactions")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    return res.data or []


@router.get("/{interaction_id}", response_model=LiveInteractionResponse)
def get_live_interaction(interaction_id: str):
    """Get a specific live interaction."""
    supabase = get_supabase()
    res = (
        supabase.table("live_interactions")
        .select("*")
        .eq("id", interaction_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Live interaction not found"
        )
    return res.data


@router.post("/", response_model=LiveInteractionResponse, status_code=status.HTTP_201_CREATED)
def create_live_interaction(payload: LiveInteractionCreate):
    """Create a new live interaction."""
    supabase = get_supabase()
    res = (
        supabase.table("live_interactions")
        .insert(payload.model_dump())
        .single()
        .execute()
    )
    return res.data


@router.put("/{interaction_id}", response_model=LiveInteractionResponse)
def update_live_interaction(interaction_id: str, payload: LiveInteractionUpdate):
    """Update a live interaction."""
    supabase = get_supabase()
    update_data = payload.model_dump(exclude_unset=True)
    res = (
        supabase.table("live_interactions")
        .update(update_data)
        .eq("id", interaction_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Live interaction not found"
        )
    return res.data


@router.delete("/{interaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_live_interaction(interaction_id: str):
    """Delete a live interaction."""
    supabase = get_supabase()
    res = (
        supabase.table("live_interactions")
        .delete()
        .eq("id", interaction_id)
        .execute()
    )
    if not res.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Live interaction not found"
        )
