"""Report links in the README and the generated pages that look dead (404, 410 or unreachable).

Sites that merely refuse automated requests (401, 403, 429 and similar) are not reported.
"""
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def problem(url):
    # Ask the DOI registry directly: publishers often block automated requests.
    target = re.sub(r"^https://doi\.org/", "https://doi.org/api/handles/", url)
    request = urllib.request.Request(target, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20):
                return None
        except urllib.error.HTTPError as e:
            return f"HTTP {e.code}" if e.code in (404, 410) else None
        except Exception as e:
            reason = f"unreachable ({type(e).__name__})"
    return reason


urls = set()
for name in ("README.md", "GROUPS.md", "DATASETS.md", "AWARDS.md", "SCHOOLS.md"):
    urls.update(re.findall(r"\]\((https?://[^)\s]+)\)", (ROOT / name).read_text(encoding="utf-8")))
# The build scripts already validate ORCID iDs and ROR IDs.
urls = sorted(u for u in urls if not u.startswith(("https://orcid.org/", "https://ror.org/")))
with ThreadPoolExecutor(16) as pool:
    dead = [(u, p) for u, p in zip(urls, pool.map(problem, urls)) if p]
print(f"Checked {len(urls)} links, {len(dead)} may be dead.\n")
for url, reason in dead:
    print(f"- {url} - {reason}")
sys.exit(1 if dead else 0)
