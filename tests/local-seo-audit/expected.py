#!/usr/bin/env python3
"""Recomputes the phone and Thursday-hours mismatches in expected.md from input/. Standard library only.
Run: python tests/local-seo-audit/expected.py"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(HERE, "input")


def digits(s):
    return re.sub(r"\D", "", s or "")[-7:]


def page(name):
    return open(os.path.join(INP, name), encoding="utf-8").read()


listing = {}
with open(os.path.join(INP, "sample-listing.csv"), encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        listing[(r["location"], r["field"])] = (r["listing_shows"], r["owner_confirmed_today"])

home = page("home.html")
ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', home, re.S).group(1))
footer = re.search(r"<footer>(.*?)</footer>", home, re.S).group(1)
src = {
    "Oak Street": {"home footer": re.findall(r"\+1 555-\d{4}", footer), "page": re.findall(r"\+1 555-\d{4}", page("oak-street.html")),
                   "markup": [ld["telephone"]]},
    "River Road": {"page": re.findall(r"\+1 555-\d{4}", page("river-road.html"))},
}
for loc, sources in src.items():
    shows, ok = listing[(loc, "phone")]
    sources["listing"] = [shows]
    for name, vals in sources.items():
        for v in vals:
            if digits(v) != digits(ok):
                print(f"{loc} phone: {name} shows {v}, owner confirmed {ok}")
    print(f"{loc} markup geo decimals:", {k: len(str(v).split('.')[-1]) for k, v in ld.get('geo', {}).items() if k != '@type'} if loc == "Oak Street" else "no markup")
oak_thu_page = re.search(r"Thursday: ([\d:\-]+)", page("oak-street.html")).group(1)
shows, ok = listing[("Oak Street", "hours Thursday")]
print(f"Oak Street Thursday: page {oak_thu_page}, listing {shows}, owner confirmed {ok}")
a = [p for p in re.findall(r"<p>(.*?)</p>", page("oak-street.html"), re.S)]
b = [p for p in re.findall(r"<p>(.*?)</p>", page("river-road.html"), re.S)]
same = [x for x in a if x.replace("Oak Street", "X") in [y.replace("River Road", "X") for y in b]]
print("Paragraphs identical apart from the name:", len(same))
