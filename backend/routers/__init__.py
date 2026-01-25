"""Routers module."""

from .trips import router as trips_router
from .favorites import router as favorites_router
from .favorites import links_router, inbox_router, library_router
from .trip_plans import router as trip_plans_router
from .live_interactions import router as live_interactions_router
from .travel_books import router as travel_books_router

__all__ = [
    "trips_router",
    "favorites_router",
    "links_router",
    "inbox_router",
    "library_router",
    "trip_plans_router",
    "live_interactions_router",
    "travel_books_router",
]
