"""
Service to fetch LinkedIn post OG metadata
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)


def fetch_linkedin_post_metadata(url: str) -> Optional[Dict[str, str]]:
    """
    Fetch Open Graph metadata from a LinkedIn post URL.
    
    Args:
        url: LinkedIn post URL
        
    Returns:
        Dictionary with url, title, excerpt, thumbnail_url
        Returns None if fetching fails
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract OG metadata
        og_title = soup.find('meta', property='og:title')
        og_description = soup.find('meta', property='og:description')
        og_image = soup.find('meta', property='og:image')
        
        title = og_title.get('content', '') if og_title else ''
        excerpt = og_description.get('content', '') if og_description else ''
        thumbnail_url = og_image.get('content', '') if og_image else ''
        
        # Fallback to title tag if og:title not found
        if not title:
            title_tag = soup.find('title')
            title = title_tag.get_text(strip=True) if title_tag else 'Untitled'
        
        return {
            "url": url,
            "title": title,
            "excerpt": excerpt,
            "thumbnail_url": thumbnail_url
        }
        
    except Exception as e:
        logger.error(f"Error fetching metadata for {url}: {str(e)}")
        return None

