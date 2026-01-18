"""Common Pydantic schemas for API requests and responses."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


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
