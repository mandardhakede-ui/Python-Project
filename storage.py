"""Functions that read and write CSV files."""

import csv
import os


def read_rows(path):
    """Return the rows of a CSV file, or an empty list if missing."""
    try:
        with open(path, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []


def write_rows(path, fields, rows):
    """Write rows safely by replacing the file only when complete."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    temp_path = f"{path}.tmp"
    with open(temp_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    os.replace(temp_path, path)
