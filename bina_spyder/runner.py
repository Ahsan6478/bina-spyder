"""Main crawler runner for bina.az property scraping.

Orchestrates the full pipeline: iterating cities, property types,
and categories, collecting listing URLs, scraping details, and
exporting results.
"""

import os
import logging

from bina_spyder.config import (
    CITIES,
    PROPERTY_TYPES,
    PROPERTY_CATEGORIES,
    OUTPUT_DIR,
    OUTPUT_FILENAME,
)
from bina_spyder.utils import build_listing_url
from bina_spyder.spiders.listing_spider import fetch_listing_links
from bina_spyder.spiders.detail_spider import scrape_property
from bina_spyder.exporters.json_exporter import (
    export_to_json,
    save_progress,
    load_progress,
)
from bina_spyder.exporters.csv_exporter import export_to_csv

logger = logging.getLogger(__name__)


def crawl_listings(city, property_type, category):
    """Crawl listings for a specific city/type/category combination.

    Args:
        city: City slug.
        property_type: Sale or rent slug.
        category: Property category slug.

    Returns:
        List of property data dicts.
    """
    url = build_listing_url(city, property_type, category)
    links = fetch_listing_links(url)

    results = []
    for link in links:
        data = scrape_property(link)
        if data:
            results.append(data)

    return results


def run():
    """Execute the full bina.az crawling pipeline."""
    logger.info("Starting bina.az crawler")

    progress_path = os.path.join(OUTPUT_DIR, f"{OUTPUT_FILENAME}_progress.json")
    all_records = load_progress(progress_path)

    logger.info("Loaded %d existing records", len(all_records))

    for city in CITIES:
        for prop_type in PROPERTY_TYPES:
            for category in PROPERTY_CATEGORIES:
                records = crawl_listings(city, prop_type, category)
                if records:
                    all_records.extend(records)
                    save_progress(all_records, progress_path)
                    logger.info(
                        "%s/%s/%s: +%d records (total: %d)",
                        city or "all", prop_type, category,
                        len(records), len(all_records),
                    )

    export_to_json(all_records, OUTPUT_DIR, OUTPUT_FILENAME)
    export_to_csv(all_records, OUTPUT_DIR, OUTPUT_FILENAME)

    logger.info("Crawler finished. %d records exported.", len(all_records))
    return all_records
