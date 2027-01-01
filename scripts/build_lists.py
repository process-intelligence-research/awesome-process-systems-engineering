"""Validate the CSV files of the smaller lists and generate their pages.

data/datasets.csv -> DATASETS.md, data/awards.csv -> AWARDS.md, data/schools.csv -> SCHOOLS.md

Usage: python scripts/build_lists.py [--check]
--check only validates the data and writes nothing. Needs Python 3.9+, no packages.
"""
import csv
import datetime
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TODAY = datetime.date.today().isoformat()
HOW_TO = """**Add or correct an entry:** [fill in the form](../../issues/new?template=list-entry.yml), or edit [data/{0}.csv](data/{0}.csv) in a pull request. This page is generated from that file, so please do not edit it by hand.

"Checked" is the day the entry was last compared with its official page; it is empty if that has not been done yet.
"""

# For each list: page, CSV columns, optional columns, date columns, the column that forms the
# sections with its allowed values, and the table as (heading, function of the row).
LISTS = {
    "datasets": {
        "page": "DATASETS.md",
        "title": "Datasets and Benchmarks for Process Systems Engineering",
        "intro": "Openly accessible data and test problems, sorted by topic. Licences are quoted from the source; please read them there before use. Entries marked with 🏠 come from the group that maintains this list.",
        "columns": ["name", "category", "description", "extent", "format", "licence", "access", "year",
                    "link", "doi", "last_checked"],
        "optional": ["extent", "format", "year", "doi", "last_checked"],
        "dates": ["last_checked"],
        "section": "category",
        "values": ["process monitoring and fault detection", "flowsheets and P&IDs", "thermophysical properties",
                   "reactions and kinetics", "optimization test problems", "control benchmarks",
                   "planning and scheduling", "energy and sustainability", "bioprocesses",
                   "language models and agents"],
        "choices": {"access": ["open", "on request"]},
        "table": [("Dataset", lambda r: link(r)), ("Description", lambda r: r["description"]),
                  ("Extent", lambda r: r["extent"]), ("Format", lambda r: r["format"]),
                  ("Licence", lambda r: r["licence"] + (" (on request)" if r["access"] == "on request" else "")),
                  ("Year", lambda r: r["year"]),
                  ("DOI", lambda r: f"[DOI](https://doi.org/{r['doi']})" if r["doi"] else ""),
                  ("Checked", lambda r: r["last_checked"])],
    },
    "awards": {
        "page": "AWARDS.md",
        "title": "Awards and Competitions in Process Systems Engineering",
        "intro": "Recurring prizes and contests, sorted by type. Deadlines are shown only while they lie ahead. Please confirm them on the official page.",
        "columns": ["name", "type", "organiser", "description", "eligibility", "frequency", "next_deadline",
                    "link", "last_checked"],
        "optional": ["eligibility", "next_deadline", "last_checked"],
        "dates": ["next_deadline", "last_checked"],
        "section": "type",
        "values": ["career award", "early-career award", "thesis award", "paper award", "student competition",
                   "research competition"],
        "choices": {},
        "table": [("Name", lambda r: link(r)), ("Organiser", lambda r: r["organiser"]),
                  ("Description", lambda r: r["description"]), ("Who can take part", lambda r: r["eligibility"]),
                  ("Held", lambda r: r["frequency"]), ("Next deadline", lambda r: ahead(r["next_deadline"])),
                  ("Checked", lambda r: r["last_checked"])],
    },
    "schools": {
        "page": "SCHOOLS.md",
        "title": "Schools, Short Courses and Seminars in Process Systems Engineering",
        "intro": "Recurring schools, courses and seminar series, sorted by type. Dates are shown only while they lie ahead. Conferences are listed in the [README](README.md#conferences).",
        "columns": ["name", "type", "organiser", "description", "format", "location", "frequency", "last_held",
                    "next_date", "link", "last_checked"],
        "optional": ["location", "last_held", "next_date", "last_checked"],
        "dates": ["next_date", "last_checked"],
        "section": "type",
        "values": ["summer or winter school", "short course", "seminar series", "recorded lectures"],
        "choices": {"format": ["in person", "online", "hybrid"]},
        "table": [("Name", lambda r: link(r)), ("Organiser", lambda r: r["organiser"]),
                  ("Description", lambda r: r["description"]),
                  ("Format", lambda r: r["format"] + (f", {r['location']}" if r["location"] else "")),
                  ("Held", lambda r: r["frequency"]), ("Last held", lambda r: r["last_held"]),
                  ("Next", lambda r: ahead(r["next_date"])), ("Checked", lambda r: r["last_checked"])],
    },
}


def link(r):
    return f"[{r['name']}]({r['link']})"


def ahead(date):
    return date if date >= TODAY else ""


def sort_key(text):
    plain = unicodedata.normalize("NFKD", text)
    return "".join(c for c in plain if not unicodedata.combining(c)).casefold()


def date_ok(text):
    try:
        return datetime.date.fromisoformat(text).isoformat() == text
    except ValueError:
        return False


def load(name, spec):
    with (ROOT / "data" / f"{name}.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != spec["columns"]:
            return [], [f"{name}.csv: columns must be exactly {','.join(spec['columns'])}"]
        rows = list(reader)
    errors, seen = [], set()
    for n, r in enumerate(rows, 2):
        def bad(msg):
            errors.append(f"{name}.csv row {n} ({r.get('name')}): {msg}")
        if None in r or None in r.values():
            bad("wrong number of columns")
            continue
        for c in spec["columns"]:
            if r[c] != r[c].strip() or re.search(r"[|<>\[\]\r\n]", r[c]):
                bad(f"{c} has surrounding spaces or one of | < > [ ] or a line break")
            if not r[c] and c not in spec["optional"]:
                bad(f"{c} is empty")
        for c, allowed in {spec["section"]: spec["values"], **spec["choices"]}.items():
            if r[c] not in allowed:
                bad(f"unknown {c} '{r[c]}', use: {', '.join(allowed)}")
        for c in spec["dates"]:
            if r[c] and not date_ok(r[c]):
                bad(f"{c} must be a date such as 2027-01-31")
        for c in ("year", "last_held"):
            if r.get(c) and not re.fullmatch(r"(19|20)\d{2}", r[c]):
                bad(f"{c} must be a year")
        if not re.fullmatch(r"https?://[^\s()]+", r["link"]):
            bad("link must be a full URL without spaces or parentheses")
        if r.get("doi") and not re.fullmatch(r"10\.\d{4,9}/[^\s()]+", r["doi"]):
            bad("doi must look like 10.1234/abc, without https://doi.org/")
        if not r["description"].endswith("."):
            bad("description must end with a full stop")
        if r["name"].casefold() in seen:
            bad("listed twice")
        seen.add(r["name"].casefold())
    return sorted(rows, key=lambda r: sort_key(r["name"])), errors


def markdown(name, spec, rows):
    used = [v for v in spec["values"] if any(r[spec["section"]] == v for r in rows)]
    out = [f"# {spec['title']}\n\n{spec['intro']} The list is incomplete and has no ranking.\n\n",
           HOW_TO.format(name), f"\n{len(rows)} entries.\n\n"]
    headings = {v: v[0].upper() + v[1:] + ("s" if spec["section"] == "type" and v[-1] not in "s" else "") for v in used}
    for v in used:
        anchor = re.sub(r"[^a-z0-9 -]", "", headings[v].lower()).replace(" ", "-")
        out.append(f"- [{headings[v]}](#{anchor})\n")
    for v in used:
        out.append(f"\n## {headings[v]}\n\n| " + " | ".join(h for h, _ in spec["table"]) + " |\n"
                   + "| --- " * len(spec["table"]) + "|\n")
        for r in rows:
            if r[spec["section"]] == v:
                out.append("| " + " | ".join(cell(r) for _, cell in spec["table"]) + " |\n")
    return "".join(out)


if __name__ == "__main__":
    pages, problems = {}, []
    for list_name, list_spec in LISTS.items():
        entries, errors_found = load(list_name, list_spec)
        problems += errors_found
        if not errors_found:
            pages[list_spec["page"]] = markdown(list_name, list_spec, entries)
            print(f"{len(entries)} entries in {list_name}.csv are valid")
    if problems:
        sys.exit("\n".join(problems))
    if "--check" not in sys.argv:
        for page, text in pages.items():
            (ROOT / page).write_text(text, encoding="utf-8")
