"""Trip Plans router."""

import asyncio
import json
import re
from typing import List

from fastapi import APIRouter, HTTPException, status

from ..schemas.trip_plan import (
    TripPlanCreate,
    TripPlanUpdate,
    TripPlanResponse,
    TripPlanGenerateRequest,
    TripPlanGenerateResponse,
)
from ..services.gemini_service import GeminiService
from ..utils.supabase import get_supabase

router = APIRouter()
gemini = GeminiService()


@router.get("/by-trip/{trip_id}", response_model=List[TripPlanResponse])
def list_trip_plans_by_trip(trip_id: str):
    """Get all trip plans for a specific trip."""
    supabase = get_supabase()
    res = (
        supabase.table("trip_plans")
        .select("*")
        .eq("trip_id", trip_id)
        .order("day_number")
        .execute()
    )
    return res.data or []


@router.get("/", response_model=List[TripPlanResponse])
def list_trip_plans():
    """Get all trip plans."""
    supabase = get_supabase()
    res = supabase.table("trip_plans").select("*").execute()
    return res.data or []


@router.get("/{plan_id}", response_model=TripPlanResponse)
def get_trip_plan(plan_id: str):
    """Get a specific trip plan."""
    supabase = get_supabase()
    res = (
        supabase.table("trip_plans")
        .select("*")
        .eq("id", plan_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip plan not found")
    return res.data


@router.post("/", response_model=TripPlanResponse, status_code=status.HTTP_201_CREATED)
def create_trip_plan(payload: TripPlanCreate):
    """Create a new trip plan."""
    supabase = get_supabase()
    res = supabase.table("trip_plans").insert(payload.model_dump()).single().execute()
    return res.data


@router.post("/generate", response_model=TripPlanGenerateResponse, status_code=status.HTTP_201_CREATED)
def generate_trip_plan(payload: TripPlanGenerateRequest):
    """Generate a trip plan using Gemini based on favorites."""
    supabase = get_supabase()
    
    # Fetch all favorites
    favorites_res = supabase.table("favorites").select("*").execute()
    favorites = favorites_res.data or []
    
    if not favorites:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No favorites found. Please add some favorites first."
        )
    
    # Build prompt with favorites summary
    favorites_summary = "\n".join([
        f"- {fav.get('title', 'Untitled')}: {fav.get('description', fav.get('url', ''))}"
        for fav in favorites[:20]  # Limit to 20 favorites
    ])
    
    prompt = f"""You are a travel planning assistant. Create a {payload.num_days}-day trip plan based on the following points of interest (POIs):

{favorites_summary}

{f"Additional preferences: {payload.preferences}" if payload.preferences else ""}

Generate a structured {payload.num_days}-day itinerary. For each day, provide:
- Day number (1 to {payload.num_days})
- Title (brief activity/theme for the day)
- Description (detailed plan including which POIs to visit, suggested times, and activities)
- Start time (optional, format: HH:MM)
- End time (optional, format: HH:MM)

Return the response as a JSON array of objects with this exact structure:
[
  {{
    "day_number": 1,
    "title": "Day 1 Title",
    "description": "Detailed description of activities...",
    "start_time": "09:00",
    "end_time": "18:00"
  }},
  ...
]

Only return the JSON array, no additional text."""

    # Call Gemini
    try:
        response_text = asyncio.run(gemini.generate_content(prompt, model="gemini-3-flash-preview"))
        if not response_text:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to generate trip plan from Gemini"
            )
        
        # Extract JSON from response (handle markdown code blocks)
        json_text = response_text.strip()
        if json_text.startswith("```"):
            # Remove markdown code blocks
            json_text = re.sub(r"^```(?:json)?\n", "", json_text)
            json_text = re.sub(r"\n```$", "", json_text)
        
        # Parse JSON
        try:
            plans_data = json.loads(json_text)
        except json.JSONDecodeError:
            # Try to extract JSON array from text
            json_match = re.search(r'\[.*\]', json_text, re.DOTALL)
            if json_match:
                plans_data = json.loads(json_match.group())
            else:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Failed to parse trip plan from Gemini response"
                )
        
        # Validate and insert plans
        created_plans = []
        for plan_item in plans_data:
            if not isinstance(plan_item, dict):
                continue
            
            # Parse times if provided (format: HH:MM)
            start_time_str = None
            end_time_str = None
            if plan_item.get("start_time"):
                try:
                    from datetime import datetime, time
                    time_str = str(plan_item["start_time"]).strip()
                    if ":" in time_str:
                        time_parts = time_str.split(":")
                        if len(time_parts) >= 2:
                            hour = int(time_parts[0])
                            minute = int(time_parts[1])
                            dt = datetime.combine(datetime.today(), time(hour, minute))
                            start_time_str = dt.isoformat()
                except Exception:
                    pass
            
            if plan_item.get("end_time"):
                try:
                    from datetime import datetime, time
                    time_str = str(plan_item["end_time"]).strip()
                    if ":" in time_str:
                        time_parts = time_str.split(":")
                        if len(time_parts) >= 2:
                            hour = int(time_parts[0])
                            minute = int(time_parts[1])
                            dt = datetime.combine(datetime.today(), time(hour, minute))
                            end_time_str = dt.isoformat()
                except Exception:
                    pass
            
            insert_data = {
                "trip_id": payload.trip_id,
                "day_number": int(plan_item.get("day_number", 1)),
                "title": str(plan_item.get("title", "")) or None,
                "description": str(plan_item.get("description", "")) or None,
                "start_time": start_time_str,
                "end_time": end_time_str,
            }
            
            res = supabase.table("trip_plans").insert(insert_data).single().execute()
            if res.data:
                created_plans.append(res.data)
        
        if not created_plans:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create trip plans"
            )
        
        return TripPlanGenerateResponse(
            message=f"Successfully generated {len(created_plans)} day(s) trip plan",
            plans_created=len(created_plans),
            plans=created_plans
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating trip plan: {str(e)}"
        )


@router.put("/{plan_id}", response_model=TripPlanResponse)
def update_trip_plan(plan_id: str, payload: TripPlanUpdate):
    """Update a trip plan."""
    supabase = get_supabase()
    update_data = payload.model_dump(exclude_unset=True)
    res = (
        supabase.table("trip_plans")
        .update(update_data)
        .eq("id", plan_id)
        .single()
        .execute()
    )
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip plan not found")
    return res.data


@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_trip_plan(plan_id: str):
    """Delete a trip plan."""
    supabase = get_supabase()
    res = supabase.table("trip_plans").delete().eq("id", plan_id).execute()
    if not res.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip plan not found")
