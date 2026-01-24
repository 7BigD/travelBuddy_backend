"""Gemini API service."""

import httpx
from typing import Optional

from ..config import settings


class GeminiService:
    """Service for interacting with Google Gemini API."""

    def __init__(self):
        """Initialize Gemini service with API key."""
        self.api_key = settings.GEMINI_KEY
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"

    async def generate_content(
        self,
        prompt: str,
        model: str = "gemini-1.5-pro",
    ) -> Optional[str]:
        """
        Generate content using Gemini API.

        Args:
            prompt: The prompt to send to Gemini
            model: The model to use (default: gemini-pro)

        Returns:
            Generated content string or None if error
        """
        url = f"{self.base_url}/models/{model}:generateContent"
        headers = {
            "Content-Type": "application/json",
        }
        params = {
            "key": self.api_key,
        }
        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt,
                        }
                    ]
                }
            ]
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    url,
                    headers=headers,
                    params=params,
                    json=payload,
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                
                if "candidates" in data and len(data["candidates"]) > 0:
                    return data["candidates"][0]["content"]["parts"][0]["text"]
                
                return None
        except httpx.HTTPError as e:
            # Log error in production
            print(f"Gemini API error: {e}")
            return None
