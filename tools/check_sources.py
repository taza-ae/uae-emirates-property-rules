#!/usr/bin/env python3
"""Re-read every official source and report the ones that moved or changed.

    python3 tools/check_sources.py            all sources
    python3 tools/check_sources.py SRC_ID ...  some of them
    python3 tools/check_sources.py --report out.md   also write the findings as Markdown (used by the monthly workflow)
    python3 tools/check_sources.py --record   also write the day and the outcome to last_check.json (the monthly workflow)

For each source in data/sources.json it fetches the page (or PDF) and looks for the phrases in its "check" list.
A missing phrase does not prove the rule changed, only that a person should read the source again.
Some government sites refuse scripts or answer only inside the country; they are printed as "could not fetch", never
worked around, and the report only counts them. A page that answers 404 or 410 is listed as gone. After two silent
answers from one site its other pages are skipped.
PDF and scanned sources are only checked for an answer (their text needs a PDF reader), and so are the pages where the
text opens after a search or a click ("how_to_open" in data/sources.json): a person reads those. Pages cited in Arabic
are asked for in Arabic, because some sites answer in English by default and the English page can differ.
Standard library only. It always exits 0 (a site that refuses scripts is not a failure); the monthly workflow turns the
report into a GitHub issue for a person to read.
"""
import datetime
import html
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; uae-emirates-property-rules source check; +https://github.com/taza-ae/uae-emirates-property-rules)"


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"[ً-ْـ]", "", s)  # Arabic short vowels and tatweel
    return re.sub(r"\s+", " ", s).strip().lower()


def headers_for(source):
    """Ask for the language the source was read in."""
    language = "ar-AE" if source["language"].startswith("ar") else "en"
    return {"User-Agent": UA, "Accept-Language": language}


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
    record = "--record" in args
    if record:
        args.remove("--record")
    sources = json.load(open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8"))["sources"]
    want = args or sorted(sources)
    gone, dead, unreachable, by_hand, silent = [], [], [], [], {}
    for sid in want:
        s = sources[sid]
        host = urllib.parse.urlsplit(s["url"]).hostname
        if silent.get(host, 0) >= 2:
            print(f"? {sid}: skipped, {host} does not answer")
            unreachable.append(sid)
            continue
        try:
            req = urllib.request.Request(s["url"], headers=headers_for(s))
            with urllib.request.urlopen(req, timeout=30) as r:
                raw, ctype = r.read(), r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            print(f"? {sid}: could not fetch ({e})")
            if e.code in (404, 410):
                dead.append((sid, s["url"], e.code))
            else:
                unreachable.append(sid)
            continue
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
            print(f"? {sid}: could not fetch ({e})")
            silent[host] = silent.get(host, 0) + 1
            unreachable.append(sid)
            continue
        text = text_of(raw, ctype)
        if text is None:
            print(f"~ {sid}: PDF answered ({len(raw)} bytes); read it by hand")
            by_hand.append(sid)
            continue
        if s.get("how_to_open"):
            print(f"~ {sid}: page answered; the text opens by hand: {s['how_to_open']}")
            by_hand.append(sid)
            continue
        page = norm(text)
        missing = [p for p in s.get("check", []) if norm(p) not in page]
        if missing:
            print(f"! {sid}: phrase(s) gone: {missing}")
            gone.append((sid, s["url"], missing))
        else:
            print(f"ok {sid}")
    print(f"{len(want) - len(gone) - len(dead) - len(unreachable)} of {len(want)} sources answered as before; "
          f"{len(gone)} changed, {len(dead)} gone, {len(unreachable)} could not be fetched")
    if record and not args:
        out = {"date": datetime.date.today().isoformat(), "sources": len(want), "changed": [g[0] for g in gone],
               "gone": [d[0] for d in dead], "did_not_answer": unreachable, "answered_read_by_a_person": by_hand}
        with open(os.path.join(ROOT, "last_check.json"), "w", encoding="utf-8") as f:
            f.write(json.dumps(out, indent=1) + "\n")
    if report:
        lines = []
        if gone:
            lines += ["### Pages where a phrase we read is gone", "",
                      *[f"- [ ] `{sid}` {url}: {', '.join(repr(m) for m in miss)}" for sid, url, miss in gone], ""]
        if dead:
            lines += ["### Pages that are gone", "",
                      *[f"- [ ] `{sid}` {url} (HTTP {code})" for sid, url, code in dead], ""]
        if lines:
            lines += ["A missing phrase does not prove the rule changed: read the source, update the record and "
                      "`checked`, then close this issue.", "",
                      f"{len(unreachable)} other sources did not answer from here and are not listed."]
        open(report, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    main()
