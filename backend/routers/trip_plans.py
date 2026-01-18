"""Trip Plans router."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from ..dependencies import get_current_user_id
from ..database import get_session
from ..models.trip_plan import TripPlan
from ..schemas.trip_plan import TripPlanCreate, TripPlanUpdate, TripPlanResponse
from sqlalchemy import select

router = APIRouter()


@router.get("/trip/{trip_id}", response_model=List[TripPlanResponse])
async def get_trip_plans(
    trip_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get all trip plans for a specific trip."""
    result = await session.execute(
        select(TripPlan).where(
            TripPlan.trip_id == trip_id,
            TripPlan.user_id == user_id
        ).order_by(TripPlan.day_number)
    )
    plans = result.scalars().all()
    return plans


@router.post("/", response_model=TripPlanResponse)
async def create_trip_plan(
    plan_data: TripPlanCreate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Create a new trip plan."""
    plan = TripPlan(**plan_data.model_dump(), user_id=user_id)
    session.add(plan)
    await session.commit()
    await session.refresh(plan)
    return plan


@router.get("/{plan_id}", response_model=TripPlanResponse)
async def get_trip_plan(
    plan_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Get a specific trip plan."""
    result = await session.execute(
        select(TripPlan).where(TripPlan.id == plan_id, TripPlan.user_id == user_id)
    )
    plan = result.scalar_one_or_none()
    if not plan:
        raise HTTPException(status_code=404, detail="Trip plan not found")
    return plan


@router.put("/{plan_id}", response_model=TripPlanResponse)
async def update_trip_plan(
    plan_id: int,
    plan_data: TripPlanUpdate,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Update a trip plan."""
    result = await session.execute(
        select(TripPlan).where(TripPlan.id == plan_id, TripPlan.user_id == user_id)
    )
    plan = result.scalar_one_or_none()
    if not plan:
        raise HTTPException(status_code=404, detail="Trip plan not found")
    
    update_data = plan_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(plan, field, value)
    
    await session.commit()
    await session.refresh(plan)
    return plan


@router.delete("/{plan_id}")
async def delete_trip_plan(
    plan_id: int,
    user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """Delete a trip plan."""
    result = await session.execute(
        select(TripPlan).where(TripPlan.id == plan_id, TripPlan.user_id == user_id)
    )
    plan = result.scalar_one_or_none()
    if not plan:
        raise HTTPException(status_code=404, detail="Trip plan not found")
    
    await session.delete(plan)
    await session.commit()
    return {"message": "Trip plan deleted successfully"}
