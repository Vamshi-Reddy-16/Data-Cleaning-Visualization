"""Describe co-missing column patterns before choosing imputation."""
import csv
from collections import Counter
from pathlib import Path

def missingness_patterns(path):
    patterns = Counter()
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        fields = reader.fieldnames or []
        if not fields or any(not f.strip() for f in fields) or len({f.strip() for f in fields}) != len(fields):
            raise ValueError("Require unique nonempty headers")
        for row in reader:
            if None in row or any(row[f] is None for f in fields):
                raise ValueError(f"CSV row width mismatch at line {reader.line_num}")
            patterns[tuple(f for f in fields if not row[f].strip())] += 1
    n = sum(patterns.values())
    return {"rows": n, "complete_rows": patterns[()],
            "patterns": [{"columns": list(cols), "count": count, "fraction": count / n}
                         for cols, count in sorted(patterns.items(), key=lambda p: (-p[1], p[0]))]}
