"""Validate the Titanic CSV before preprocessing, without modifying input.

Run: python validate_dataset.py [--data PATH]
Missing ages and fares are reported as permitted missing inputs, not malformed values.
"""
import argparse
import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path


REQUIRED = {"PassengerId", "Survived", "Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"}


def validate(path):
    issues = Counter()
    missing = Counter()
    ids = set()
    count = 0
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        absent = REQUIRED - set(fields)
        if absent:
            raise ValueError("Missing required columns: " + ", ".join(sorted(absent)))
        if len(fields) != len(set(fields)):
            raise ValueError("Duplicate column names")
        for row in reader:
            count += 1
            if None in row or any(value is None for value in row.values()):
                issues["malformed_row"] += 1
                continue
            row = {key: value.strip() for key, value in row.items()}
            try:
                passenger_id = int(row["PassengerId"])
                if passenger_id <= 0:
                    raise ValueError()
                if passenger_id in ids:
                    issues["duplicate_passenger_id"] += 1
                ids.add(passenger_id)
            except ValueError:
                issues["invalid_passenger_id"] += 1
            for column, allowed in {"Survived": {"0", "1"}, "Pclass": {"1", "2", "3"},
                                    "Sex": {"male", "female"}}.items():
                if row[column] not in allowed:
                    issues[f"invalid_{column}"] += 1
            for column in ("Age", "Fare"):
                if not row[column]:
                    missing[column] += 1
                    continue
                try:
                    number = Decimal(row[column])
                    if not number.is_finite() or number < 0:
                        raise InvalidOperation()
                except InvalidOperation:
                    issues[f"invalid_{column}"] += 1
            for column in ("SibSp", "Parch"):
                try:
                    if int(row[column]) < 0:
                        raise ValueError()
                except ValueError:
                    issues[f"invalid_{column}"] += 1
            if not row["Embarked"]:
                missing["Embarked"] += 1
            elif row["Embarked"] not in {"C", "Q", "S"}:
                issues["invalid_Embarked"] += 1
    return count, dict(issues), dict(missing)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("Titanic-Dataset.csv"))
    args = parser.parse_args()
    try:
        count, issues, missing = validate(args.data)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Rows checked: {count}")
    print(f"Permitted missing values: {missing}")
    print(f"Validation errors: {issues or 'none'}")
    raise SystemExit(1 if issues or not count else 0)


if __name__ == "__main__":
    main()
