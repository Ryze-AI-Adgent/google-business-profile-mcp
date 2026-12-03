#!/usr/bin/env python3
"""Recomputes the numbers in expected.md for both skills from the sample files. Standard library only.
Run: python tests/gbp-audit/expected.py"""
import csv, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(HERE, "input")
REPORT = date(2026, 11, 25)
SAFETY = ("address", "unsafe", "discriminat", "privacy")


def reviews():
    seen, out = set(), []
    with open(os.path.join(INP, "sample-reviews.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            key = (r["location"], r["review_id"])
            if key in seen:
                continue
            seen.add(key)
            out.append(r)
    return out


def queue(rows):
    urgent, q, check = [], [], []
    for r in rows:
        if r["source"] != "Google" or r["reply_status"] == "unknown" or not r["stars"]:
            if r["reply_status"] != "replied":
                check.append(r["review_id"])
            continue
        if r["reply_status"] != "unreplied":
            continue
        if any(w in r["text"].lower() for w in SAFETY):
            urgent.append(r["review_id"])
            continue
        age = (REPORT - date.fromisoformat(r["first_posted"])).days
        q.append((int(r["stars"]), -age, r["location"], r["review_id"], age))
    q.sort()
    return urgent, [(loc, rid, s, age) for s, _, loc, rid, age in q], check


def themes(rows, loc):
    text = [r for r in rows if r["location"] == loc and r["source"] == "Google" and r["text"].strip()]
    words = {"opening hours": ("open", "hours"), "booking page": ("booking page", "book online"),
             "phone": ("phone", "called", "number")}
    res = {}
    for name, keys in words.items():
        ids = [r["review_id"] for r in text if any(k in r["text"].lower() for k in keys)]
        if name == "opening hours":
            ids = [r["review_id"] for r in text if "open" in r["text"].lower()]
        res[name] = ids
    return len(text), res


def actions():
    with open(os.path.join(INP, "sample-performance.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    out = []
    for a, b in zip(rows[0::2], rows[1::2]):
        for m in ("Calls", "Direction requests", "Website clicks", "Bookings"):
            p, c = a[m], b[m]
            if not p.isdigit() or not c.isdigit():
                out.append((a["Business name"], m, p, c, "unknown"))
                continue
            p, c = int(p), int(c)
            pct = "n/a" if p == 0 else f"{(c - p) / p * 100:+.1f}%"
            out.append((a["Business name"], m, p, c, f"{c - p:+d} ({pct})"))
    return out


if __name__ == "__main__":
    rows = reviews()
    u, q, ch = queue(rows)
    print("Owner to handle today:", u)
    print("Queue (location, id, stars, age days):")
    for x in q:
        print("  ", x)
    print("Check list:", ch)
    for loc in ("Oak Street", "River Road"):
        n, t = themes(rows, loc)
        print(loc, "Google reviews with text:", n, {k: f"{len(v)}/{n} {v}" for k, v in t.items()})
    for x in actions():
        print("  ", x)
