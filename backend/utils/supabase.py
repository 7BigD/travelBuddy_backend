"""Supabase client singleton.

This is the only place that should know how to initialize the Supabase client.
Routers import `get_supabase()` and call `.table(...).select/insert/update/delete`.
"""

from __future__ import annotations

import os
from typing import Optional

from supabase import Client, create_client

from ..config import settings

_client: Optional[Client] = None


def get_supabase() -> Client:
    global _client
    if _client is None:
        # Prefer config settings (loads from `.env`) over raw os.environ.
        # pydantic-settings does NOT automatically export values back into os.environ.
        supabase_url = getattr(settings, "SUPABASE_URL", None) or os.environ["SUPABASE_URL"]
        supabase_key = getattr(settings, "SUPABASE_KEY", None) or os.environ["SUPABASE_KEY"]
        _client = create_client(supabase_url, supabase_key)
    return _client
