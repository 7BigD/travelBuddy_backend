"""Gemini API service."""

from google import genai
from google.genai import types
from typing import Optional
import logging

from ..config import settings

logger = logging.getLogger(__name__)


class GeminiService:
    """Service for interacting with Google Gemini API."""

    def __init__(self):
        """Initialize Gemini service with API key."""
        self.client = genai.Client(api_key=settings.GEMINI_KEY)

    async def generate_content(
        self,
        prompt: str,
        model: str = "gemini-3-flash-preview",
    ) -> Optional[str]:
        """
        Generate content using Gemini API.

        Args:
            prompt: The prompt to send to Gemini
            model: The model to use (default: gemini-1.5-pro)

        Returns:
            Generated content string or None if error
        """
        try:
            response = await self.client.aio.models.generate_content(
                model=model,
                contents=prompt,
            )
            return response.text
        except Exception as e:
            # Log error in production
            logger.error(f"Gemini API error: {e}")
            return None
