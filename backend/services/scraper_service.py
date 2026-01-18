"""Web scraping service."""

import httpx
from typing import Optional
from bs4 import BeautifulSoup


class ScraperService:
    """Service for web scraping functionality."""

    async def scrape_url(
        self,
        url: str,
        timeout: float = 10.0,
    ) -> Optional[dict]:
        """
        Scrape content from a URL.

        Args:
            url: The URL to scrape
            timeout: Request timeout in seconds

        Returns:
            Dictionary with scraped content (title, description, etc.) or None if error
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, timeout=timeout, follow_redirects=True)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, "html.parser")
                
                # Extract title
                title = None
                if soup.title:
                    title = soup.title.string
                elif soup.find("meta", property="og:title"):
                    title = soup.find("meta", property="og:title").get("content")
                
                # Extract description
                description = None
                meta_desc = soup.find("meta", attrs={"name": "description"})
                if meta_desc:
                    description = meta_desc.get("content")
                elif soup.find("meta", property="og:description"):
                    description = soup.find("meta", property="og:description").get("content")
                
                # Extract image
                image = None
                if soup.find("meta", property="og:image"):
                    image = soup.find("meta", property="og:image").get("content")
                
                return {
                    "title": title,
                    "description": description,
                    "image": image,
                    "url": url,
                }
        except httpx.HTTPError as e:
            # Log error in production
            print(f"Scraping error for {url}: {e}")
            return None
        except Exception as e:
            # Log error in production
            print(f"Unexpected error scraping {url}: {e}")
            return None
