"""Checks run in CI: python3 -m unittest discover -s tests -v"""
import csv
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build  # noqa: E402


class Records(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meta, cls.sources, cls.records = build.load()

    def test_valid(self):
        self.assertEqual(build.validate(self.meta, self.sources, self.records), [])

    def test_generated_files_up_to_date(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build.py"), "--check"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_seven_emirates_nine_topics(self):
        self.assertEqual(len(self.meta["emirates"]), 7)
        self.assertEqual(len(self.meta["topics"]), 9)

    def test_every_cell_once(self):
        for e in self.meta["emirates"]:
            for t in self.meta["topics"]:
                live = [r for r in self.records if r["emirate"] == e["id"] and r["topic"] == t["id"]
                        and r["status"] != "replaced"]
                self.assertEqual(len(live), 1, f"{e['id']} {t['id']}: {len(live)} live records")

    def test_sources_are_official_https(self):
        for sid, s in self.sources.items():
            self.assertTrue(s["url"].startswith("https://"), sid)

    def test_current_records_cite_a_law_or_page(self):
        for r in self.records:
            if r["status"] != "gap":
                self.assertTrue(r["sources"], r["id"])

    def test_replaced_records_have_an_end(self):
        for r in self.records:
            if r["status"] == "replaced":
                self.assertTrue(r.get("effective_to") or r.get("replaced_by"), r["id"])

    def test_csv_matches_records(self):
        rows = list(csv.DictReader(open(os.path.join(ROOT, "rules.csv"), encoding="utf-8")))
        self.assertEqual(len(rows), len(self.records))
        self.assertEqual({r["id"] for r in rows}, {r["id"] for r in self.records})

    def test_arabic_table_is_marked_unreviewed(self):
        text = open(os.path.join(ROOT, "TABLE.ar.md"), encoding="utf-8").read()
        self.assertIn("لم تتم مراجعته بعد", text)

    def test_map_has_seven_emirates(self):
        js = open(os.path.join(ROOT, "docs", "map.js"), encoding="utf-8").read()
        data = json.loads(js.split("window.MAP = ", 1)[1].rstrip().rstrip(";"))
        self.assertEqual(sorted(data["shapes"]), sorted(e["id"] for e in self.meta["emirates"]))
        self.assertIn("OpenStreetMap", data["credit"])

    def test_chart_figures_match_records(self):
        import importlib.util, re
        spec = importlib.util.spec_from_file_location("charts", os.path.join(ROOT, "figures", "build_charts.py"))
        charts = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(charts)
        by_id = {r["id"]: r for r in self.records}
        for em, b, s, e, note, rid in charts.SALE:
            r = by_id[rid]
            if b is None:
                self.assertEqual(r["status"], "gap", rid)
                continue
            text = r["summary_en"]
            has = lambda v: re.search(rf"(?<![\d.]){v}%", text) is not None
            parts = [v for v in (b, s, e) if v]
            self.assertTrue(all(has(v) for v in parts) or has(b + s + e), f"{rid}: {parts}")
        for em, lo, hi, text_, notice, rid in charts.RENT:
            r = by_id[rid]
            if hi:
                self.assertIn(f"{hi}%", r["summary_en"], rid)
            if "not found" in text_:
                self.assertEqual(r["status"], "gap", rid)

    def test_no_working_notes_in_published_files(self):
        """The records say what the law is and what is not published, not which tool failed to open a page."""
        import glob, re
        working = re.compile(r"firecrawl|tunnel error|page-reading|\bWAF\b|\bOCR\b|\b40[34]\b(?! of)|to scripts|not fetched|"
                             r"\bpostback\b|\w+_list\.txt|other_findings|search result|seen only in", re.I)
        names = ["rules.csv", "README.md", "GAPS.md", "TABLE.md", "TABLE.ar.md", "SOURCES.md", "FACTS.md", "DUBAI-ONLY.md",
                 "llms.txt", os.path.join("docs", "data.js"), os.path.join("data", "sources.json")]
        names += [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "data", "records", "*.json"))]
        for name in names:
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = re.sub(r"https?://\S+", "", f.read())
            found = working.search(text)
            self.assertIsNone(found, f"{name}: {found and text[max(0, found.start() - 60):found.end() + 60]}")

    def test_source_check_asks_for_the_language_read(self):
        import check_sources
        for sid, s in self.sources.items():
            asked = check_sources.headers_for(s)["Accept-Language"][:2]
            self.assertEqual(asked, "ar" if s["language"].startswith("ar") else "en", sid)

    def test_readme_counts_match(self):
        readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        self.assertIn(f"{len(self.records)} records", readme)
        gaps = sum(1 for r in self.records if r["status"] == "gap")
        self.assertIn(f"{gaps} of 63 cells are gaps", readme)
        with open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8") as f:
            src = json.load(f)["sources"]
        self.assertIn(f"{len(src)} official sources", readme)


if __name__ == "__main__":
    unittest.main()
