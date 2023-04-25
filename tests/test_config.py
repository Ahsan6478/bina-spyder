"""Tests for configuration values.

Validates that config constants are correctly defined
and catches common issues like missing commas in lists.
"""

from bina_spyder.config import CITIES, PROPERTY_TYPES, PROPERTY_CATEGORIES, BASE_URL


class TestConfig:
    def test_cities_not_empty(self):
        assert len(CITIES) > 0

    def test_cities_contains_baku(self):
        assert "baki" in CITIES

    def test_property_types(self):
        assert "alqi-satqi" in PROPERTY_TYPES
        assert "kiraye" in PROPERTY_TYPES

    def test_categories_not_empty(self):
        assert len(PROPERTY_CATEGORIES) > 0
        assert "menziller" in PROPERTY_CATEGORIES

    def test_base_url(self):
        assert BASE_URL == "https://bina.az"

    def test_cities_no_string_concatenation_bug(self):
        """Ensure all cities are separate entries (no missing commas)."""
        for city in CITIES:
            assert len(city) < 30, f"Suspiciously long city name: {city}"
