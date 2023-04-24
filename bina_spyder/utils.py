"""Utility functions for the bina.az crawler.

Provides HTTP request helpers and URL construction
for the property listing spider.
"""

import logging

import requests

from bina_spyder.config import REQUEST_HEADERS, REQUEST_TIMEOUT

logger = logging.getLogger(__name__)


def fetch_page(url):
    """Fetch a page from bina.az with configured headers.

    Args:
        url: The URL to fetch.

    Returns:
        A requests.Response object, or None on failure.
    """
    try:
        response = requests.get(
            url, headers=REQUEST_HEADERS, timeout=REQUEST_TIMEOUT
        )
        if response.status_code == 200:
            return response
        logger.warning("Status %d for %s", response.status_code, url)
    except requests.RequestException:
        logger.exception("Request failed for %s", url)
    return None


def build_listing_url(city, property_type, category):
    """Build a bina.az listing page URL.

    Args:
        city: City slug (empty string for all cities).
        property_type: Sale or rent type slug.
        category: Property category slug.

    Returns:
        Formatted URL string.
    """
    from bina_spyder.config import BASE_URL

    if city:
        return f"{BASE_URL}/{city}/{property_type}/{category}/"
    return f"{BASE_URL}/{property_type}/{category}/"
