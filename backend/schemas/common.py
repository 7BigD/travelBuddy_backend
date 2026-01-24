"""Common Pydantic schemas for API requests and responses."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class MessageResponse(BaseModel):
    """Standard message response schema."""

    message: str


class ErrorResponse(BaseModel):
    """Standard error response schema."""

    detail: str


class TimestampMixin(BaseModel):
    """Mixin for timestamp fields."""

    created_at: datetime
    updated_at: datetime


class PaginationParams(BaseModel):
    """Pagination parameters."""

    page: int = 1
    page_size: int = 20


class PaginatedResponse(BaseModel):
    """Paginated response schema."""

    page: int
    page_size: int
    total: int
    total_pages: int


class LinkItem(BaseModel):
    """Schema for a link item used by the frontend."""

    id: str
    url: str
    platform: str = "other"
    title: Optional[str] = None
    status: str = "ready"
    createdAt: datetime
    tags: List[str] = Field(default_factory=list)
    extractedPois: List[str] = Field(default_factory=list)
    destinationId: Optional[str] = None


class POI(BaseModel):
    """Schema for a point of interest used by the frontend."""

    id: str
    name: str
    cityArea: Optional[str] = None
    category: str = "attraction"
    highlights: List[str] = Field(default_factory=list)
    sourceLinkIds: List[str] = Field(default_factory=list)
    destinationId: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    isSystemSuggested: Optional[bool] = None


class Destination(BaseModel):
    """Schema for destination library items."""

    id: str
    name: str
    emoji: Optional[str] = None
    coverImage: Optional[str] = None
    country: Optional[str] = None
    linkCount: int = 0
    poiCount: int = 0
    createdAt: Optional[datetime] = None


class ImportLinksRequest(BaseModel):
    """Request schema for importing links."""

    urls: List[str]
    saveMode: str
    granularity: str
    destinationId: Optional[str] = None


class ImportLinksResponse(BaseModel):
    """Response schema for importing links."""

    links: List[LinkItem]
    extractedPOIs: List[POI] = Field(default_factory=list)


class InboxResponse(BaseModel):
    """Response schema for inbox links."""

    links: List[LinkItem]


class LibraryResponse(BaseModel):
    """Response schema for library data."""

    destinations: List[Destination] = Field(default_factory=list)
    pois: List[POI] = Field(default_factory=list)


class TripLeg(BaseModel):
    """Trip leg schema for itinerary generation."""

    destinationId: str
    destinationName: str
    days: int
    startDay: int


class TripAnchor(BaseModel):
    """Trip anchor schema for itinerary generation."""

    type: str
    name: str
    time: Optional[str] = None
    location: Optional[str] = None


class GenerateItineraryRequest(BaseModel):
    """Request schema for generating itineraries."""

    legs: List[TripLeg]
    pace: str
    interests: List[str] = Field(default_factory=list)
    anchors: List[TripAnchor] = Field(default_factory=list)
    fillGaps: bool
    savedPOIs: Optional[List[POI]] = None


class DayPlanBlock(BaseModel):
    """Time slot block schema for a day plan."""

    timeSlot: str
    pois: List[POI]
    transitHint: Optional[str] = None
    rationale: Optional[str] = None


class DayPlan(BaseModel):
    """Day plan schema for itinerary generation."""

    dayIndex: int
    destinationId: str
    destinationName: str
    blocks: List[DayPlanBlock]


class GenerateItineraryResponse(BaseModel):
    """Response schema for generated itineraries."""

    dayPlans: List[DayPlan]
    totalPOIs: int
    travelTips: Optional[List[str]] = None
