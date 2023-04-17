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
