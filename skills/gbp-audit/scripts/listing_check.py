"""Compare saved listing fields with owner-confirmed values by location."""

import argparse
import csv
import json
import re

def read_rows(path, required):
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        missing = sorted(set(required) - set(headers))
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        if len(set(headers)) != len(headers):
            raise ValueError(f"{path}: duplicate columns")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: row width differs from header")
            rows.append({key: value.strip() for key, value in row.items()})
        if not rows:
            raise ValueError(f"{path}: no data rows")
        return rows


def normalized(field, value):
    if field == "phone" and re.fullmatch(r"[+\d().\s-]+", value):
        return re.sub(r"[().\s-]", "", value)
    if field == "business name" or field == "address" or "hours" in field:
        return " ".join(value.casefold().split())
    return value


def compare(path):
    rows = read_rows(path, ("location", "field", "listing_shows", "owner_confirmed_today"))
    differences = []
    unconfirmed = 0
    seen = set()
    for row in rows:
        location, field = row["location"], row["field"]
        field_key = field.casefold()
        key = (location.casefold(), field_key)
        if not all(key) or key in seen:
            raise ValueError("provide one row per location and field")
        seen.add(key)
        listing, confirmed = row["listing_shows"], row["owner_confirmed_today"]
        if not confirmed:
            unconfirmed += 1
        elif normalized(field_key, listing) != normalized(field_key, confirmed):
            differences.append(row)
    return {
        "locations": len({location for location, _ in seen}),
        "compared_fields": len(rows) - unconfirmed,
        "unconfirmed_fields": unconfirmed,
        "differences": differences,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("listing_csv")
    args = parser.parse_args()
    try:
        result = compare(args.listing_csv)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
