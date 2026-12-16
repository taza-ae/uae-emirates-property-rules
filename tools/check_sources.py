#!/usr/bin/env python3
"""Re-read every official source and report the ones that moved or changed.

    python3 tools/check_sources.py            all sources
    python3 tools/check_sources.py SRC_ID ...  some of them

For each source in data/sources.json it fetches the page (or PDF) and looks for the phrases in its "check" list.
A missing phrase does not prove the rule changed, only that a person should read the source again.
Some government sites refuse scripts; they are reported as "could not fetch", never worked around.
PDF and scanned sources are only checked for an answer (their text needs a PDF reader).
Standard library only. Run it monthly; it is not part of CI because government sites are slow and sometimes down.
"""
import html
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; uae-emirates-property-rules source check; +https://github.com/taza-ae/uae-emirates-property-rules)"


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"[ً-ْـ]", "", s)  # Arabic short vowels and tatweel
    return re.sub(r"\s+", " ", s).strip().lower()


def text_of(raw, ctype):
    if "pdf" in ctype:
        return None
    t = raw.decode("utf-8", "replace")
    t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", t)
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def main():
    sources = json.load(open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8"))["sources"]
    want = sys.argv[1:] or sorted(sources)
    bad = 0
    for sid in want:
        s = sources[sid]
        try:
            req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                raw, ctype = r.read(), r.headers.get("Content-Type", "")
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            print(f"? {sid}: could not fetch ({e})")
            bad += 1
            continue
        text = text_of(raw, ctype)
        if text is None:
            print(f"~ {sid}: PDF answered ({len(raw)} bytes); read it by hand")
            continue
        page = norm(text)
        missing = [p for p in s.get("check", []) if norm(p) not in page]
        if missing:
            bad += 1
            print(f"! {sid}: phrase(s) gone: {missing}")
        else:
            print(f"ok {sid}")
    print(f"{len(want) - bad} of {len(want)} sources unchanged")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
