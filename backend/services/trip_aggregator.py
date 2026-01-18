"""Trip aggregator service for travel books."""

from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.trip import Trip
from ..models.trip_plan import TripPlan
from ..models.favorite import Favorite


class TripAggregatorService:
    """Service for aggregating trip data for travel books."""

    async def aggregate_trip_data(
        self,
        trip_id: int,
        session: AsyncSession,
    ) -> Optional[dict]:
        """
        Aggregate all data related to a trip.

        Args:
            trip_id: The trip ID to aggregate data for
            session: Database session

        Returns:
            Dictionary with aggregated trip data or None if trip not found
        """
        # Get trip
        result = await session.execute(select(Trip).where(Trip.id == trip_id))
        trip = result.scalar_one_or_none()
        
        if not trip:
            return None

        # Get trip plans
        plans_result = await session.execute(
            select(TripPlan).where(TripPlan.trip_id == trip_id).order_by(TripPlan.day_number)
        )
        plans = plans_result.scalars().all()

        # Get favorites count
        favorites_result = await session.execute(
            select(Favorite).where(
                Favorite.item_type == "trip",
                Favorite.item_id == trip_id
            )
        )
        favorites = favorites_result.scalars().all()

        return {
            "trip": trip,
            "plans": list(plans),
            "favorites_count": len(favorites),
        }

    async def aggregate_user_trips(
        self,
        user_id: str,
        session: AsyncSession,
    ) -> List[dict]:
        """
        Aggregate all trips for a user.

        Args:
            user_id: The user ID
            session: Database session

        Returns:
            List of aggregated trip data dictionaries
        """
        result = await session.execute(
            select(Trip).where(Trip.user_id == user_id)
        )
        trips = result.scalars().all()

        aggregated_trips = []
        for trip in trips:
            aggregated_data = await self.aggregate_trip_data(trip.id, session)
            if aggregated_data:
                aggregated_trips.append(aggregated_data)

        return aggregated_trips
