"""Main application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import (
    trips_router,
    favorites_router,
    links_router,
    inbox_router,
    library_router,
    trip_plans_router,
    live_interactions_router,
    travel_books_router,
)

app = FastAPI(
    title="TravelBuddy Backend",
    description="Backend API for TravelBuddy application",
    version="1.0.0",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(trips_router, prefix="/api/trips", tags=["trips"])
app.include_router(favorites_router, prefix="/api/favorites", tags=["favorites"])
app.include_router(links_router, prefix="/api/links", tags=["links"])
app.include_router(inbox_router, prefix="/api/inbox", tags=["inbox"])
app.include_router(library_router, prefix="/api/library", tags=["library"])
app.include_router(trip_plans_router, prefix="/api/trip-plans", tags=["trip-plans"])
app.include_router(
    live_interactions_router, prefix="/api/live-interactions", tags=["live-interactions"]
)
app.include_router(travel_books_router, prefix="/api/travel-books", tags=["travel-books"])




@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "TravelBuddy Backend API"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
