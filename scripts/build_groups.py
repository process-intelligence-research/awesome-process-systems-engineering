"""Validate data/groups.csv and generate GROUPS.md and data/groups.geojson from it.

Usage: python scripts/build_groups.py [--check]
--check only validates the data and writes nothing. Needs Python 3.9+, no packages.
"""
import csv
import json
import math
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "groups.csv"
COLUMNS = ["group", "lead", "university", "city", "country", "country_code",
           "latitude", "longitude", "topics", "website", "github"]
REQUIRED = [c for c in COLUMNS if c != "github"]
TOPICS = ["modelling and simulation", "optimization", "design and synthesis", "control",
          "planning and scheduling", "data and AI", "agentic AI", "sustainability",
          "energy systems", "bioprocesses", "safety"]

INTRO = """# Process Systems Engineering Research Groups

Academic groups working on process systems engineering (PSE), sorted by country and university. The list is incomplete and has no ranking: a missing group has simply not been added yet.

**Add or correct a group:** [fill in the form](../../issues/new?template=research-group.yml), or edit [data/groups.csv](data/groups.csv) in a pull request. This page and the map are generated from that file, so please do not edit them by hand.

**Map:** [open the interactive map](data/groups.geojson). **Who is listed:** groups at universities or public research institutes with an active web page and recent work in PSE.

"""


def sort_key(text):
    plain = unicodedata.normalize("NFKD", text)
    return "".join(c for c in plain if not unicodedata.combining(c)).casefold()


def load():
    with DATA.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            sys.exit(f"Columns must be exactly: {','.join(COLUMNS)}")
        rows = list(reader)
    errors, seen, codes = [], set(), {}
    for n, r in enumerate(rows, 2):
        def bad(msg):
            errors.append(f"row {n} ({r.get('group')}): {msg}")
        if None in r or None in r.values():
            bad("wrong number of columns")
            continue
        for c in COLUMNS:
            if r[c] != r[c].strip() or re.search(r"[|<>\[\]\r\n]", r[c]):
                bad(f"{c} has surrounding spaces or one of | < > [ ] or a line break")
        for c in REQUIRED:
            if not r[c]:
                bad(f"{c} is empty")
        for t in r["topics"].split("; "):
            if t not in TOPICS:
                bad(f"unknown topic '{t}', use: {', '.join(TOPICS)}")
        if not re.fullmatch(r"[A-Z]{2}", r["country_code"]):
            bad("country_code must be two capital letters")
        elif codes.setdefault(r["country_code"], r["country"]) != r["country"]:
            bad("country_code is used with two different country names")
        try:
            if not (-90 <= float(r["latitude"]) <= 90 and -180 <= float(r["longitude"]) <= 180):
                bad("coordinates out of range")
        except ValueError:
            bad("coordinates must be decimal degrees")
        for c in ("website", "github"):
            if r[c] and not re.fullmatch(r"https?://[^\s()]+", r[c]):
                bad(f"{c} must be a full URL without spaces or parentheses")
        key = (r["group"].casefold(), r["university"].casefold())
        if key in seen:
            bad("listed twice")
        seen.add(key)
    if errors:
        sys.exit("\n".join(errors))
    return sorted(rows, key=lambda r: [sort_key(r[c]) for c in ("country", "university", "group")])


def flag(code):
    return "".join(chr(0x1F1E6 + ord(c) - ord("A")) for c in code)


def markdown(rows):
    countries = defaultdict(list)
    for r in rows:
        countries[(r["country"], r["country_code"])].append(r)
    out = [INTRO, f"{len(rows)} groups in {len(countries)} countries.\n"]
    for (country, code), members in countries.items():
        out.append(f"\n## {flag(code)} {country}\n\n"
                   "| Group | Lead | University | City | Topics | Code |\n"
                   "| --- | --- | --- | --- | --- | --- |\n")
        for r in members:
            code_link = f"[GitHub]({r['github']})" if r["github"] else ""
            out.append(f"| [{r['group']}]({r['website']}) | {r['lead'].replace('; ', ', ')} | {r['university']} "
                       f"| {r['city']} | {r['topics'].replace('; ', ', ')} | {code_link} |\n")
    return "".join(out)


def geojson(rows):
    """One point per group. Groups at the same place are spread on a circle of about 200 m."""
    places = defaultdict(list)
    for r in rows:
        places[(float(r["latitude"]), float(r["longitude"]))].append(r["website"])
    features = []
    for r in rows:
        lat, lon = float(r["latitude"]), float(r["longitude"])
        here = places[(lat, lon)]
        if len(here) > 1:
            angle = 2 * math.pi * here.index(r["website"]) / len(here)
            lat, lon = (round(lat + 0.002 * math.sin(angle), 5),
                        round(lon + 0.002 * math.cos(angle) / math.cos(math.radians(lat)), 5))
        props = {c: r[c] for c in COLUMNS if c not in ("latitude", "longitude") and r[c]}
        features.append({"type": "Feature", "properties": props, "geometry": {
            "type": "Point", "coordinates": [lon, lat]}})
    return json.dumps({"type": "FeatureCollection", "features": features}, ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    groups = load()
    if "--check" not in sys.argv:
        (ROOT / "GROUPS.md").write_text(markdown(groups), encoding="utf-8")
        (ROOT / "data" / "groups.geojson").write_text(geojson(groups), encoding="utf-8")
    print(f"{len(groups)} groups are valid")
