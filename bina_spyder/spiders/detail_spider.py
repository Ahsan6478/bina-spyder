"""Spider to scrape detailed property information from bina.az listings.

Extracts price, features, view count, and geolocation
from individual property detail pages.
"""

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


def _extract_price(soup):
    """Extract the property price in AZN."""
    try:
        price_tag = soup.find("p", class_="azn")
        if price_tag:
            return " ".join(span.text for span in price_tag.find_all("span"))
    except Exception:
        logger.debug("Could not extract price")
    return ""


def _extract_unit_price(soup):
    """Extract the per-unit price."""
    try:
        tag = soup.find("div", class_="unit_price")
        if tag:
            return tag.text.strip()
    except Exception:
        logger.debug("Could not extract unit price")
    return ""


def _extract_features(soup):
    """Extract property features from the parameters table.

    Returns:
        Dict of feature name-value pairs (e.g. area, rooms, floor).
    """
    features = {}
    try:
        table = soup.find("table", class_="parameters")
        if not table:
            return features
        cells = [td.text.strip() for td in table.find_all("td")]
        for i in range(0, len(cells) - 1, 2):
            features[cells[i]] = cells[i + 1]
    except Exception:
        logger.debug("Could not extract features")
    return features


def _extract_views(soup):
    """Extract the view count from the listing."""
    try:
        info_div = soup.find("div", class_="item_info")
        if info_div:
            paragraphs = info_div.find_all("p")
            if len(paragraphs) > 1:
                parts = paragraphs[1].text.split(":")
                if len(parts) == 2:
                    return parts[1].strip()
    except Exception:
        logger.debug("Could not extract views")
    return ""


def _extract_coordinates(soup):
    """Extract latitude and longitude from the map element.

    Returns:
        Tuple of (latitude, longitude) strings, or ("", "") if not found.
    """
    lat, lng = "", ""
    try:
        map_divs = soup.select("div#item_map")
        if map_divs:
            lat = map_divs[0].get("data-lat", "")
            lng = map_divs[0].get("data-lng", "")
    except Exception:
        logger.debug("Could not extract coordinates")
    return lat, lng
