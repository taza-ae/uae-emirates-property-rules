#!/usr/bin/env python3
"""Validate the records and build every generated file of uae-emirates-property-rules.

    python3 tools/build.py           check the records, then write the generated files
    python3 tools/build.py --check   check the records and that the generated files are up to date (CI)

Sources of truth (edit these): data/meta.json, data/sources.json, data/records/*.json.
Generated (never edit by hand): rules.csv, TABLE.md, TABLE.ar.md, GAPS.md, SOURCES.md, docs/data.js.
Standard library only.
"""
import csv
import glob
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
STATUSES = {"current", "replaced", "gap"}
LEVELS = {"emirate", "federal"}
REPO_URL = "https://github.com/taza-ae/uae-emirates-property-rules"
AR_NOTE = ("هذه ترجمة آلية لم يراجعها بعد متحدث أصلي باللغة العربية. النص العربي للقانون في مصدره الرسمي هو المرجع، "
           "وهذا الجدول للمعلومات فقط وليس استشارة قانونية.")


def load():
    meta = json.load(open(os.path.join(ROOT, "data", "meta.json"), encoding="utf-8"))
    sources = json.load(open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8"))["sources"]
    records = []
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "records", "*.json"))):
        doc = json.load(open(path, encoding="utf-8"))
        for r in doc["records"]:
            r["_file"] = os.path.relpath(path, ROOT)
            records.append(r)
    return meta, sources, records


def validate(meta, sources, records):
    errors = []
    emirates = {e["id"] for e in meta["emirates"]} | {"uae"}
    topics = {t["id"] for t in meta["topics"]}
    ids = set()
    used_sources = set()
    for r in records:
        where = f'{r.get("_file")}: {r.get("id")}'
        for k in ("id", "emirate", "topic", "status", "level", "summary_en", "summary_ar", "checked", "sources"):
            if k not in r:
                errors.append(f"{where}: missing {k}")
        if r.get("id") in ids:
            errors.append(f"{where}: duplicate id")
        ids.add(r.get("id"))
        if r.get("emirate") not in emirates:
            errors.append(f"{where}: unknown emirate {r.get('emirate')}")
        if r.get("emirate") != "uae" and r.get("topic") not in topics:
            errors.append(f"{where}: unknown topic {r.get('topic')}")
        if r.get("status") not in STATUSES:
            errors.append(f"{where}: bad status {r.get('status')}")
        if r.get("level") not in LEVELS:
            errors.append(f"{where}: bad level {r.get('level')}")
        for k in ("effective_from", "effective_to", "checked"):
            v = r.get(k)
            if v is not None and not DATE.match(str(v)):
                errors.append(f"{where}: {k} is not a date: {v}")
        if r.get("status") == "gap":
            if r.get("value") is not None:
                errors.append(f"{where}: a gap has no value")
            if "not found in an official source" not in (r.get("summary_en") or "").lower():
                errors.append(f"{where}: a gap must say 'not found in an official source'")
        else:
            if not r.get("law") and not r.get("sources"):
                errors.append(f"{where}: no law and no source")
            if not r.get("sources"):
                errors.append(f"{where}: no official source")
        if r.get("status") == "replaced" and not r.get("effective_to") and not r.get("replaced_by"):
            errors.append(f"{where}: a replaced record needs effective_to or replaced_by")
        if len(r.get("summary_en") or "") > 160:
            errors.append(f"{where}: summary_en longer than 160 characters")
        for s in r.get("sources", []):
            if s.get("id") not in sources:
                errors.append(f"{where}: unknown source {s.get('id')}")
            used_sources.add(s.get("id"))
            q = s.get("quote_ar") or ""
            if len(q) > 260 or len(re.findall(r"[.!؟]\s", q + " ")) > 1:
                errors.append(f"{where}: quote_ar must be at most one short sentence")
    for sid, s in sources.items():
        for k in ("title", "publisher", "url", "language", "checked"):
            if not s.get(k):
                errors.append(f"source {sid}: missing {k}")
        if not str(s.get("url", "")).startswith("https://"):
            errors.append(f"source {sid}: url must be https")
        if sid not in used_sources:
            errors.append(f"source {sid}: not used by any record")
    # every emirate has a record (current or gap) for every topic
    for e in meta["emirates"]:
        for t in meta["topics"]:
            if not any(r["emirate"] == e["id"] and r["topic"] == t["id"] and r["status"] in ("current", "gap")
                       for r in records):
                errors.append(f"{e['id']} has no current or gap record for {t['id']}")
    return errors


def cell_value(v):
    if v is None:
        return ""
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return str(v)


def build_csv(meta, sources, records):
    cols = ["id", "emirate", "level", "topic", "status", "summary_en", "value", "unit", "formula", "conditions",
            "effective_from", "effective_to", "law", "article", "source_ids", "source_urls", "checked", "note"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for r in ordered(meta, records):
        row = dict(r)
        row["value"] = cell_value(r.get("value"))
        row["source_ids"] = " ".join(s["id"] for s in r.get("sources", []))
        row["source_urls"] = " ".join(sources[s["id"]]["url"] for s in r.get("sources", []))
        w.writerow([row.get(c) if row.get(c) is not None else "" for c in cols])
    return buf.getvalue()


def ordered(meta, records):
    eo = {e["id"]: i for i, e in enumerate(meta["emirates"])}
    eo["uae"] = -1
    to = {t["id"]: i for i, t in enumerate(meta["topics"])}
    so = {"current": 0, "gap": 0, "replaced": 1}
    return sorted(records, key=lambda r: (eo.get(r["emirate"], 99), to.get(r["topic"], 99), so[r["status"]],
                                          str(r.get("effective_from") or "")))


def src_links(r, sources, lang="en"):
    out, seen = [], set()
    for s in r.get("sources", []):
        if s["id"] in seen:
            continue
        seen.add(s["id"])
        src = sources[s["id"]]
        label = src.get("short") or src["title"]
        out.append(f"[{label}]({src['url']})")
    return "; ".join(out)


def md_escape(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def build_table(meta, sources, records, lang):
    em = {e["id"]: e for e in meta["emirates"]}
    L = []
    if lang == "en":
        L += ["# The seven emirates side by side",
              "",
              "Generated from [`data/records/`](data/records/) by `tools/build.py`; do not edit by hand. Every cell "
              "links to its official source; the full record (value, conditions, dates, article, Arabic quote) is in "
              "[`rules.csv`](rules.csv). *Information from public sources, not legal advice.*",
              "",
              "Jump to: " + " · ".join(f"[{t['title_en']}](#{slug(t['title_en'])})" for t in meta["topics"]),
              ""]
    else:
        L += ['<div dir="rtl" lang="ar">', "", "# الإمارات السبع جنباً إلى جنب", "",
              f"> **لم تتم مراجعته بعد.** {AR_NOTE}", "",
              "النسخة الإنجليزية: [TABLE.md](TABLE.md). كل خلية مرتبطة بمصدرها الرسمي.", ""]
    for t in meta["topics"]:
        L += [f"## {t['title_en'] if lang == 'en' else t['title_ar']}", ""]
        if lang == "en":
            L += [f"*{t['question_en']}*", "", "| Emirate | Rule | Source |", "|---|---|---|"]
        else:
            L += ["| الإمارة | القاعدة | المصدر |", "|---|---|---|"]
        for e in meta["emirates"]:
            rs = [r for r in records if r["emirate"] == e["id"] and r["topic"] == t["id"] and r["status"] != "replaced"]
            for r in rs:
                name = e["name_en"] if lang == "en" else e["name_ar"]
                text = r["summary_en"] if lang == "en" else r["summary_ar"]
                if r["status"] == "gap":
                    src = "—"
                else:
                    law = r.get("law") or ""
                    art = r.get("article") or ""
                    src = src_links(r, sources)
                    if lang == "en" and art:
                        src = f"{md_escape(short_law(law))}, {md_escape(art)}: {src}" if law else src
                    elif lang == "en" and law:
                        src = f"{md_escape(short_law(law))}: {src}"
                L.append(f"| **{name}** | {md_escape(text)} | {src} |")
        old = [r for r in records if r["topic"] == t["id"] and r["status"] == "replaced"]
        if old:
            L.append("")
            L.append("Replaced rules:" if lang == "en" else "قواعد سابقة حلّت محلها قواعد أحدث:")
            for r in ordered(meta, old):
                name = em[r["emirate"]]["name_en" if lang == "en" else "name_ar"]
                text = r["summary_en"] if lang == "en" else r["summary_ar"]
                until = "until" if lang == "en" else "حتى"
                span = (f"{r['effective_from']} – {r.get('effective_to') or ('end date not found' if lang == 'en' else 'تاريخ الانتهاء غير معروف')}" if r.get("effective_from")
                        else f"{until} {r.get('effective_to') or ''}")
                L.append(f"- {name}, {span}: {text} ({src_links(r, sources)})")
        L.append("")
    if lang == "ar":
        L += ["</div>", ""]
    return "\n".join(L)


def short_law(law):
    return re.sub(r"\s+(Concerning|Regarding|Approving|Determining|on|Regulating|Amending)\b.*$", "", law or "")


def slug(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")


def build_gaps(meta, sources, records):
    em = {e["id"]: e for e in meta["emirates"]}
    tp = {t["id"]: t for t in meta["topics"]}
    gaps = [r for r in ordered(meta, records) if r["status"] == "gap"]
    n = len(meta["emirates"]) * len(meta["topics"])
    L = ["# Gaps", "",
         "Generated by `tools/build.py`. A gap is a cell for which we found no readable official source. We leave it "
         "empty rather than fill it from a law firm's note, a broker's blog or memory. If you know the official text, "
         "please [open an issue](" + REPO_URL + "/issues/new/choose) with the link.", "",
         f"**{n - len(gaps)} of {n} cells** have an official source; **{len(gaps)}** are gaps.", ""]
    L += ["| Emirate | Topic | What we tried |", "|---|---|---|"]
    for r in gaps:
        L.append(f"| {em[r['emirate']]['name_en']} | {tp[r['topic']]['title_en']} | {md_escape(r.get('note') or '')} |")
    return "\n".join(L) + "\n"


def build_sources(meta, sources, records):
    by = {}
    for r in records:
        for s in r.get("sources", []):
            by.setdefault(s["id"], []).append(r["id"])
    L = ["# Sources", "",
         "Generated by `tools/build.py` from [`data/sources.json`](data/sources.json). Each source was opened and read "
         "on the date shown. Where an English translation exists, the Arabic text prevails.", "",
         "| Source | Publisher | Language | Read on | Used by |", "|---|---|---|---|---|"]
    for sid, s in sorted(sources.items(), key=lambda kv: (kv[1]["publisher"], kv[0])):
        used = ", ".join(sorted(by.get(sid, [])))
        L.append(f"| [{md_escape(s['title'])}]({s['url']}) | {md_escape(s['publisher'])} | {s['language']} | "
                 f"{s['checked']} | {used} |")
    return "\n".join(L) + "\n"


def build_js(meta, sources, records):
    keep = ("id", "emirate", "level", "topic", "status", "summary_en", "summary_ar", "law", "article",
            "effective_from", "effective_to", "checked", "note", "conditions")
    recs = []
    for r in ordered(meta, records):
        x = {k: r.get(k) for k in keep if r.get(k) not in (None, "")}
        x["sources"] = [{"t": sources[s["id"]].get("short") or sources[s["id"]]["title"],
                         "u": sources[s["id"]]["url"], "w": s.get("where")} for s in r.get("sources", [])]
        recs.append(x)
    data = {"emirates": meta["emirates"], "topics": meta["topics"], "records": recs}
    return ("// Generated by tools/build.py from data/; do not edit.\nwindow.RULES = "
            + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")


def outputs(meta, sources, records):
    return {
        "rules.csv": build_csv(meta, sources, records),
        "TABLE.md": build_table(meta, sources, records, "en"),
        "TABLE.ar.md": build_table(meta, sources, records, "ar"),
        "GAPS.md": build_gaps(meta, sources, records),
        "SOURCES.md": build_sources(meta, sources, records),
        "docs/data.js": build_js(meta, sources, records),
    }


def main():
    check = "--check" in sys.argv
    meta, sources, records = load()
    errors = validate(meta, sources, records)
    if errors:
        print("\n".join(errors))
        print(f"{len(errors)} problem(s)")
        sys.exit(1)
    stale = []
    for name, text in outputs(meta, sources, records).items():
        path = os.path.join(ROOT, name)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old != text:
            if check:
                stale.append(name)
            else:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                open(path, "w", encoding="utf-8").write(text)
                print("wrote", name)
    if stale:
        print("out of date (run python3 tools/build.py):", ", ".join(stale))
        sys.exit(1)
    cur = sum(r["status"] == "current" for r in records)
    gap = sum(r["status"] == "gap" for r in records)
    old = sum(r["status"] == "replaced" for r in records)
    print(f"ok: {len(records)} records ({cur} current, {gap} gaps, {old} replaced), {len(sources)} sources")


if __name__ == "__main__":
    main()
