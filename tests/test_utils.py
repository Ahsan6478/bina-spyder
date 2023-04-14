"""Tests for utility functions."""

from bina_spyder.utils import build_listing_url


class TestBuildListingUrl:
    def test_with_city(self):
        url = build_listing_url("baki", "alqi-satqi", "menziller")
        assert url == "https://bina.az/baki/alqi-satqi/menziller/"

    def test_without_city(self):
        url = build_listing_url("", "kiraye", "ofisler")
        assert url == "https://bina.az/kiraye/ofisler/"

    def test_all_parts_present(self):
        url = build_listing_url("gence", "alqi-satqi", "evler")
        assert "gence" in url
        assert "alqi-satqi" in url
        assert "evler" in url
