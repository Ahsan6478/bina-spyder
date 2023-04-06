"""Spider to scrape detailed property information from bina.az listings."""

import logging

from bs4 import BeautifulSoup

from bina_spyder.utils import fetch_page

logger = logging.getLogger(__name__)


def scrape_property(url):
    """Scrape detailed property data from a single listing page.

    Args:
        url: The property listing URL.

    Returns:
        Dict with property data, or None on failure.
    """
    response = fetch_page(url)
    if not response:
        return None

    soup = BeautifulSoup(response.text, "html.parser")
    data = {"link": url}

    data["price"] = _extract_price(soup)
    data["unit_price"] = _extract_unit_price(soup)
    data["features"] = _extract_features(soup)
    data["views"] = _extract_views(soup)

    lat, lng = _extract_coordinates(soup)
    data["latitude"] = lat
    data["longitude"] = lng

    return data
