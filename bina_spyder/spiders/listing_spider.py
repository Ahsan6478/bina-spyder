"""Spider to collect property listing URLs from bina.az search pages.

Parses search result pages using lxml XPath to extract
links to individual property listings.
"""

import logging

from bs4 import BeautifulSoup
from lxml import etree

from bina_spyder.config import BASE_URL
from bina_spyder.utils import fetch_page

logger = logging.getLogger(__name__)


def fetch_listing_links(url):
    """Fetch property listing URLs from a search results page.

    Args:
        url: The search results page URL.

    Returns:
        List of full property listing URLs, or empty list on failure.
    """
    response = fetch_page(url)
    if not response:
        return []

    soup = BeautifulSoup(response.text, "lxml")
    dom = etree.HTML(str(soup))

    hrefs = dom.xpath('//a[@class="item_link"]/@href')
    links = [f"{BASE_URL}/{href}" for href in hrefs]

    logger.info("Found %d listings on %s", len(links), url)
    return links
