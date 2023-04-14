"""Tests for export utilities."""

from bina_spyder.exporters.csv_exporter import _flatten_record


class TestFlattenRecord:
    def test_flat_record(self):
        record = {"link": "http://example.com", "price": "50000"}
        result = _flatten_record(record)
        assert result == {"link": "http://example.com", "price": "50000"}

    def test_nested_features(self):
        record = {
            "link": "http://example.com",
            "features": {"area": "80 m2", "rooms": "3"},
        }
        result = _flatten_record(record)
        assert result["features_area"] == "80 m2"
        assert result["features_rooms"] == "3"
        assert "features" not in result

    def test_empty_features(self):
        record = {"link": "url", "features": {}}
        result = _flatten_record(record)
        assert result == {"link": "url"}

    def test_none_values(self):
        record = {"link": "url", "price": None, "latitude": ""}
        result = _flatten_record(record)
        assert result["price"] is None
        assert result["latitude"] == ""
