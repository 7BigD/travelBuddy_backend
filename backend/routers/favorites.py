"""Favorites router."""

import asyncio
from datetime import datetime
from typing import List, Optional, Tuple

from fastapi import APIRouter, HTTPException, status

from ..schemas import (
    Destination,
    ImportLinksRequest,
    ImportLinksResponse,
    InboxResponse,
    LibraryResponse,
    LinkItem,
    POI,
)
from ..schemas.favorite import FavoriteCreate, FavoriteResponse
from ..services.scraper_service import ScraperService
from ..utils.supabase import get_supabase

router = APIRouter()
links_router = APIRouter()
inbox_router = APIRouter()
library_router = APIRouter()
scraper = ScraperService()


def _map_favorite_to_link(favorite: dict) -> LinkItem:
    created_at = favorite.get("created_at") or datetime.utcnow()
    return LinkItem(
        id=str(favorite.get("id")),
        url=favorite.get("url", ""),
        platform="other",
        title=favorite.get("title"),
        status="ready",
        createdAt=created_at,
        tags=[],
        extractedPois=[],
        destinationId=None,
    )


def _map_favorite_to_poi(favorite: dict) -> POI:
    name = favorite.get("title") or favorite.get("url") or "POI"
    return POI(
        id=str(favorite.get("id")),
        name=name,
        cityArea=None,
        category="attraction",
        highlights=[],
        sourceLinkIds=[str(favorite.get("id"))],
        destinationId=None,
        tags=[],
        isSystemSuggested=True,
    )


def _scrape_url_metadata(url: str) -> Tuple[Optional[str], Optional[str]]:
    title = None
    description = None
    try:
        scraped_data = asyncio.run(scraper.scrape_url(url))
        if scraped_data:
            title = scraped_data.get("title")
            description = scraped_data.get("description")
    except Exception as exc:
        print(f"Failed to scrape URL {url}: {exc}")
    return title, description


def _map_destination(item: dict) -> Destination:
    return Destination(
        id=str(item.get("id")),
        name=item.get("name") or item.get("title") or "Destination",
        emoji=item.get("emoji"),
        coverImage=item.get("cover_image")
        or item.get("cover_image_url")
        or item.get("coverImage"),
        country=item.get("country"),
        linkCount=int(item.get("link_count") or item.get("linkCount") or 0),
        poiCount=int(item.get("poi_count") or item.get("poiCount") or 0),
        createdAt=item.get("created_at"),
    )


def _map_poi(item: dict) -> POI:
    return POI(
        id=str(item.get("id")),
        name=item.get("name") or "POI",
        cityArea=item.get("city_area") or item.get("cityArea"),
        category=item.get("category") or "attraction",
        highlights=item.get("highlights") or [],
        sourceLinkIds=item.get("source_link_ids") or item.get("sourceLinkIds") or [],
        destinationId=item.get("destination_id") or item.get("destinationId"),
        tags=item.get("tags") or [],
        isSystemSuggested=item.get("is_system_suggested") or item.get("isSystemSuggested"),
    )


@links_router.post("/import", response_model=ImportLinksResponse, status_code=status.HTTP_201_CREATED)
def import_links(payload: ImportLinksRequest):
    """Import links and create favorites."""
    supabase = get_supabase()
    insert_payload: List[dict] = []
    for url in payload.urls:
        insert_payload.append(
            {
                "url": url,
                "title": None,
                "description": None,
            }
        )

    if not insert_payload:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Import failed"
        )

    res = supabase.table("favorites").insert(insert_payload).execute()
    if not res.data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Import failed"
        )

    records = res.data if isinstance(res.data, list) else [res.data]
    created_links = [_map_favorite_to_link(item) for item in records]
    extracted_pois = [_map_favorite_to_poi(item) for item in records]

    return ImportLinksResponse(links=created_links, extractedPOIs=extracted_pois)


@inbox_router.get("/", response_model=InboxResponse)
def fetch_inbox():
    """Fetch inbox links."""
    supabase = get_supabase()
    res = (
        supabase.table("favorites")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    links = [_map_favorite_to_link(favorite) for favorite in (res.data or [])]
    return InboxResponse(links=links)


@library_router.get("/", response_model=LibraryResponse)
def fetch_library():
    """Fetch library destinations and POIs."""
    supabase = get_supabase()
    try:
        destinations_res = supabase.table("destinations").select("*").execute()
        destinations_raw = destinations_res.data or []
    except Exception:
        destinations_raw = []

    try:
        pois_res = supabase.table("pois").select("*").execute()
        pois_raw = pois_res.data or []
    except Exception:
        pois_raw = []

    destinations = [_map_destination(item) for item in destinations_raw]
    pois = [_map_poi(item) for item in pois_raw]
    return LibraryResponse(destinations=destinations, pois=pois)


@router.get("/", response_model=List[FavoriteResponse])
def list_favorites():
    """Get all favorites."""
    supabase = get_supabase()
    res = (
        supabase.table("favorites")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    return res.data or []


@router.post("/", response_model=FavoriteResponse, status_code=status.HTTP_201_CREATED)
def create_favorite(payload: FavoriteCreate):
    """Create a new favorite. Fetches title and description from URL if possible."""
    supabase = get_supabase()

    # Try to scrape title and description from URL
    title, description = _scrape_url_metadata(payload.url)

    # Insert into Supabase
    insert_data = {
        "url": payload.url,
        "title": title,
        "description": description,
    }
    
    res = (
        supabase.table("favorites")
        .insert(insert_data)
        .execute()
    )
    
    if not res.data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Insert failed"
        )
    return res.data[0] if isinstance(res.data, list) and res.data else res.data


@router.delete("/{favorite_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_favorite(favorite_id: str):
    """Delete a favorite by ID."""
    supabase = get_supabase()
    res = (
        supabase.table("favorites")
        .delete()
        .eq("id", favorite_id)
        .execute()
    )
    if not res.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Favorite not found"
        )