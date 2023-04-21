"""Export property data to CSV files.

Flattens nested feature dictionaries into individual
columns for tabular CSV output.
"""

import os
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def export_to_csv(records, output_dir, filename):
    """Flatten and export property records to CSV.

    Nested feature dicts are expanded into individual columns.

    Args:
        records: List of property data dicts.
        output_dir: Directory to write the file.
        filename: Base filename (without extension).
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, f"{filename}.csv")

    flat_records = [_flatten_record(r) for r in records if r is not None]
    df = pd.DataFrame(flat_records)
    df.to_csv(path, index=False, encoding="utf-8")

    logger.info("Exported %d records to %s", len(flat_records), path)


def _flatten_record(record):
    """Flatten a single property record, expanding nested features.

    Args:
        record: A property data dict.

    Returns:
        Flat dict with feature keys prefixed by 'feature_'.
    """
    flat = {}
    for key, value in record.items():
        if isinstance(value, dict):
            for sub_key, sub_value in value.items():
                flat[f"{key}_{sub_key}"] = sub_value
        else:
            flat[key] = value
    return flat
