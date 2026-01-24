"""API schemas module."""

from .common import (
    MessageResponse,
    ErrorResponse,
    TimestampMixin,
    PaginationParams,
    PaginatedResponse,
    LinkItem,
    POI,
    Destination,
    ImportLinksRequest,
    ImportLinksResponse,
    InboxResponse,
    LibraryResponse,
    TripLeg,
    TripAnchor,
    GenerateItineraryRequest,
    DayPlan,
    GenerateItineraryResponse,
)
from .trip import TripCreate, TripUpdate, TripResponse
from .favorite import FavoriteCreate, FavoriteResponse
from .trip_plan import (
    TripPlanCreate,
    TripPlanUpdate,
    TripPlanResponse,
    TripPlanGenerateRequest,
    TripPlanGenerateResponse,
)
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
    "LinkItem",
    "POI",
    "Destination",
    "ImportLinksRequest",
    "ImportLinksResponse",
    "InboxResponse",
    "LibraryResponse",
    "TripLeg",
    "TripAnchor",
    "GenerateItineraryRequest",
    "DayPlan",
    "GenerateItineraryResponse",
    "TripCreate",
    "TripUpdate",
    "TripResponse",
    "FavoriteCreate",
    "FavoriteResponse",
    "TripPlanCreate",
    "TripPlanUpdate",
    "TripPlanResponse",
    "TripPlanGenerateRequest",
    "TripPlanGenerateResponse",
    "LiveInteractionCreate",
    "LiveInteractionUpdate",
    "LiveInteractionResponse",
    "TravelBookCreate",
    "TravelBookUpdate",
    "TravelBookResponse",
]
