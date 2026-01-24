"""Supabase client singleton.

This is the only place that should know how to initialize the Supabase client.
Routers import `get_supabase()` and call `.table(...).select/insert/update/delete`.
"""

from __future__ import annotations

import os
from typing import Optional

from supabase import Client, create_client

_client: Optional[Client] = None


def get_supabase() -> Client:
    global _client
    if _client is None:
        supabase_url = os.environ["SUPABASE_URL"]
        supabase_key = os.environ["SUPABASE_KEY"]
        _client = create_client(supabase_url, supabase_key)
    return _client
