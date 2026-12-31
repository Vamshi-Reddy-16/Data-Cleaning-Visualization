"""Inspect missing values, duplicates and column completeness without editing data.

Run: python data_quality.py
"""
import csv
from collections import Counter
from pathlib import Path


def audit(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = reader.fieldnames or []
        if not columns or any(not c.strip() for c in columns) or len({c.strip() for c in columns}) != len(columns):
            raise ValueError("Require nonempty unique CSV column names")
        missing = Counter()
        seen = set()
        duplicate_count = row_count = 0
        for row in reader:
            if None in row or any(row[column] is None for column in columns):
                raise ValueError(f"CSV row width mismatch at line {reader.line_num}")
            row_count += 1
            values = tuple((row.get(column) or "").strip() for column in columns)
            missing.update(column for column, value in zip(columns, values) if not value)
            duplicate_count += values in seen
            seen.add(values)
    return row_count, duplicate_count, {column: missing[column] for column in columns}


def main():
    rows, duplicates, missing = audit(Path(__file__).with_name("Titanic-Dataset.csv"))
    print(f"Rows: {rows}; exact duplicate rows: {duplicates}")
    for column, count in missing.items():
        percentage = 100 * count / rows if rows else 0
        print(f"{column:15} missing: {count:4} ({percentage:6.2f}%)")


if __name__ == "__main__":
    main()
