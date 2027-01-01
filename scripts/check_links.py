"""Report links in the README and the generated pages that look dead (404, 410 or unreachable).

Sites that merely refuse automated requests (401, 403, 429 and similar) are not reported.
DOIs, ORCID iDs and ROR IDs are looked up in their registries, whose websites or target pages
often refuse automated requests. Any error from a registry is reported.
"""
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRIES = {
    "https://doi.org/": "https://doi.org/api/handles/",
    "https://orcid.org/": "https://pub.orcid.org/v3.0/",
    "https://ror.org/": "https://api.ror.org/v2/organizations/",
}


def problem(url):
    site = next((s for s in REGISTRIES if url.startswith(s)), None)
    target = REGISTRIES[site] + url[len(site):] if site else url
    request = urllib.request.Request(target, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20):
                return None
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return f"HTTP {e.code}"
            if not site:
                return None
            reason = f"could not be checked (registry answered HTTP {e.code})"
            time.sleep(5)
        except Exception as e:
            reason = f"unreachable ({type(e).__name__})"
    return reason


urls = set()
for name in ("README.md", "GROUPS.md", "DATASETS.md", "AWARDS.md", "SCHOOLS.md"):
    found = re.findall(r"\]\((https?://[^)\s]+)\)", (ROOT / name).read_text(encoding="utf-8"))
    if name == "GROUPS.md":  # build_groups.py already validates these IDs
        found = [u for u in found if not u.startswith(("https://orcid.org/", "https://ror.org/"))]
    urls.update(found)
urls = sorted(urls)
with ThreadPoolExecutor(16) as pool:
    dead = [(u, p) for u, p in zip(urls, pool.map(problem, urls)) if p]
print(f"Checked {len(urls)} links, {len(dead)} may be dead.\n")
for url, reason in dead:
    print(f"- {url} - {reason}")
sys.exit(1 if dead else 0)
