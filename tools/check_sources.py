#!/usr/bin/env python3
"""Re-read every official source and report the ones that moved or changed.

    python3 tools/check_sources.py            all sources
    python3 tools/check_sources.py SRC_ID ...  some of them
    python3 tools/check_sources.py --report out.md   also write the findings as Markdown (used by the monthly workflow)

For each source in data/sources.json it fetches the page (or PDF) and looks for the phrases in its "check" list.
A missing phrase does not prove the rule changed, only that a person should read the source again.
Some government sites refuse scripts; they are reported as "could not fetch", never worked around.
PDF and scanned sources are only checked for an answer (their text needs a PDF reader).
Standard library only. It always exits 0 (a site that refuses scripts is not a failure); the monthly workflow turns the
report into a GitHub issue for a person to read.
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
    args = sys.argv[1:]
    report = None
    if "--report" in args:
        i = args.index("--report")
        report = args[i + 1]
        del args[i:i + 2]
    sources = json.load(open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8"))["sources"]
    want = args or sorted(sources)
    gone, unreachable, pdfs = [], [], []
    for sid in want:
        s = sources[sid]
        try:
            req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                raw, ctype = r.read(), r.headers.get("Content-Type", "")
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
            print(f"? {sid}: could not fetch ({e})")
            unreachable.append((sid, s["url"], str(e)[:120]))
            continue
        text = text_of(raw, ctype)
        if text is None:
            print(f"~ {sid}: PDF answered ({len(raw)} bytes); read it by hand")
            pdfs.append(sid)
            continue
        page = norm(text)
        missing = [p for p in s.get("check", []) if norm(p) not in page]
        if missing:
            print(f"! {sid}: phrase(s) gone: {missing}")
            gone.append((sid, s["url"], missing))
        else:
            print(f"ok {sid}")
    print(f"{len(want) - len(gone) - len(unreachable)} of {len(want)} sources answered as before; "
          f"{len(gone)} changed, {len(unreachable)} could not be fetched")
    if report:
        lines = []
        if gone:
            lines += ["### Pages where a phrase we read is gone", "",
                      *[f"- [ ] `{sid}` {url}: {', '.join(repr(m) for m in miss)}" for sid, url, miss in gone], ""]
        if unreachable:
            lines += ["### Could not fetch (often a site that refuses scripts; open it in a browser)", "",
                      *[f"- [ ] `{sid}` {url} ({err})" for sid, url, err in unreachable], ""]
        if lines:
            lines += ["A missing phrase does not prove the rule changed: read the source, update the record and "
                      "`checked`, then close this issue."]
        open(report, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    main()
