"""API schemas module."""

from .common import (
    MessageResponse,
    ErrorResponse,
    TimestampMixin,
    PaginationParams,
    PaginatedResponse,
)
from .trip import TripCreate, TripUpdate, TripResponse
from .favorite import FavoriteCreate, FavoriteResponse
from .trip_plan import TripPlanCreate, TripPlanUpdate, TripPlanResponse
from .live_interaction import (
    LiveInteractionCreate,
    LiveInteractionUpdate,
    LiveInteractionResponse,
)
from .travel_book import TravelBookCreate, TravelBookUpdate, TravelBookResponse

__all__ = [
    "MessageResponse",
    "ErrorResponse",
    "TimestampMixin",
    "PaginationParams",
    "PaginatedResponse",
    "TripCreate",
    "TripUpdate",
    "TripResponse",
    "FavoriteCreate",
    "FavoriteResponse",
    "TripPlanCreate",
    "TripPlanUpdate",
    "TripPlanResponse",
    "LiveInteractionCreate",
    "LiveInteractionUpdate",
    "LiveInteractionResponse",
    "TravelBookCreate",
    "TravelBookUpdate",
    "TravelBookResponse",
]
