"""Export property data to JSON files.

Handles JSON serialization with proper Unicode support
and provides progress save/load for crash recovery.
"""

import json
import os
import logging

logger = logging.getLogger(__name__)


def export_to_json(records, output_dir, filename):
    """Export property records to a JSON file.

    Args:
        records: List of property data dicts.
        output_dir: Directory to write the file.
        filename: Base filename (without extension).
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, f"{filename}.json")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=4, ensure_ascii=False)

    logger.info("Exported %d records to %s", len(records), path)


def save_progress(records, filepath):
    """Save current records for crash recovery.

    Args:
        records: List of property data dicts.
        filepath: Full path to the progress file.
    """
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False)


def load_progress(filepath):
    """Load previously saved records from a JSON file.

    Args:
        filepath: Full path to the progress file.

    Returns:
        List of dicts, or empty list if file doesn't exist.
    """
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    return []
