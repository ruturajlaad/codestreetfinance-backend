import time
import logging
from app.services.fetch_linkedin import fetch_linkedin_post_metadata
from app.data.linkedin_urls import LINKEDIN_POST_URLS

logger = logging.getLogger(__name__)

# Cache storage
linkedin_cache = []
linkedin_cache_timestamp = None

# Refresh every 12 hours (can adjust)
CACHE_EXPIRY = 24 * 60 * 60  


def update_linkedin_cache():
    """Fetch and refresh LinkedIn posts metadata."""
    global linkedin_cache, linkedin_cache_timestamp

    logger.info("🔄 Updating LinkedIn posts cache...")

    new_cache = []

    for url in LINKEDIN_POST_URLS:
        data = fetch_linkedin_post_metadata(url)
        if data:
            new_cache.append(data)

    linkedin_cache = new_cache
    linkedin_cache_timestamp = time.time()

    logger.info(f"✅ LinkedIn cache updated ({len(new_cache)} posts).")


def get_cached_linkedin_posts():
    """Return cached posts instantly (no slow fetch)."""
    global linkedin_cache, linkedin_cache_timestamp

    # If cache empty, force-refresh once
    if not linkedin_cache:
        update_linkedin_cache()

    return linkedin_cache
