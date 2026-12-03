#!/usr/bin/env python3
"""Recomputes the review pace, reply share and gap numbers in expected.md from input/. Standard library only.
Run: python tests/map-pack-compare/expected.py"""
import csv, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "input", "sample-map-pack.csv"), encoding="utf-8")))
seen = {}
for r in rows:
    print(f'{r["query"]!r}: position {r["position"]} {r["business"]}')
    seen.setdefault(r["business"], r)
for b, r in seen.items():
    m = [int(r["reviews_sep"]), int(r["reviews_oct"]), int(r["reviews_nov_to_24"])]
    gaps = [n for n, v in zip(("Sep", "Oct", "Nov"), m) if v <= 1]
    print(f'{b}: Sep through 24 Nov {sum(m)}, gap months {gaps or "none"}, replies {r["replied_of_latest_20"]} of 20, photos {r["photo_count"]}, latest photo {r["latest_photo"]}, distance {r["distance_km"]} km')
own = next(r for r in seen.values() if r["is_own"] == "yes")
leaders = [r for r in seen.values() if r["is_own"] == "no"]
oldest = min(date.fromisoformat(r["latest_photo"]) for r in leaders)
print("Days between own latest photo and the oldest leader photo:", (oldest - date.fromisoformat(own["latest_photo"])).days)
