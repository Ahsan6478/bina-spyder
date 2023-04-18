# bina-spyder

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Web crawler for **bina.az** -- Azerbaijan's largest real estate listing platform.

Scrapes property listings including prices, features (area, rooms, floor), coordinates, and view counts across all cities and property types.

## Installation

```bash
pip install .
```

Or in development mode:

```bash
pip install -e ".[dev]"
```

## Usage

Run as a module:

```bash
python -m bina_spyder
```

Or programmatically:

```python
from bina_spyder.runner import run

records = run()
```

## Project Structure

```
bina_spyder/
├── __init__.py          # Package version
├── __main__.py          # CLI entry point
├── config.py            # URLs, cities, property types, headers
├── runner.py            # Main pipeline orchestrator
├── utils.py             # HTTP helpers and URL builder
├── spiders/
│   ├── listing_spider.py    # Collects listing URLs from search pages
│   └── detail_spider.py     # Scrapes individual property pages
└── exporters/
    ├── json_exporter.py     # JSON export with progress save/load
    └── csv_exporter.py      # CSV export with feature flattening
```

## Data Collected

For each property listing, the crawler extracts:

- **Price** in AZN currency
- **Unit price** (per square meter)
- **Features** -- area, number of rooms, floor, repair status, etc.
- **View count** on the listing
- **Coordinates** -- latitude and longitude from the map

## Coverage

The crawler iterates across:

- **59 cities** across Azerbaijan (including Baku, Ganja, Sumqayit, etc.)
- **2 transaction types** -- sale (alqi-satqi) and rent (kiraye)
- **9 property categories** -- apartments, houses, offices, garages, land, etc.

## Configuration

Edit `bina_spyder/config.py` to customize:

- `CITIES` -- list of city slugs to crawl
- `PROPERTY_TYPES` -- transaction types
- `PROPERTY_CATEGORIES` -- property categories
- `REQUEST_HEADERS` -- HTTP headers
- `OUTPUT_DIR` / `OUTPUT_FILENAME` -- output location

## Running Tests

```bash
pip install -e ".[dev]"
pytest
```
