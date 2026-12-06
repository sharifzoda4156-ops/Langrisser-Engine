"""Consistency checks for the AI knowledge base in knowledge/ (no network)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / "knowledge"


class KnowledgeBaseTest(unittest.TestCase):
    def index_rows(self):
        rows = []
        for line in (KB / "heroes" / "INDEX.md").read_text(encoding="utf-8").splitlines():
            if line.startswith("| ") and not line.startswith("| slug") and not line.startswith("|---"):
                rows.append([c.strip() for c in line.strip("|").split("|")])
        return rows

    def test_index_matches_hero_files(self):
        slugs = {r[0] for r in self.index_rows()}
        files = {p.stem for p in (KB / "heroes").glob("*.md") if p.name != "INDEX.md"}
        self.assertGreater(len(slugs), 250)
        self.assertEqual(slugs, files)

    def test_names_point_to_existing_heroes(self):
        names = json.loads((KB / "names.json").read_text(encoding="utf-8"))
        for name, slug in names.items():
            self.assertTrue((KB / "heroes" / f"{slug}.md").exists(), name)
        for probe in ("Aaron", "aaron", "Аарон", "阿倫", "Adankelmo"):
            self.assertIn(probe, names)

    def test_hero_files_have_header_and_talent(self):
        for p in (KB / "heroes").glob("*.md"):
            if p.name == "INDEX.md":
                continue
            text = p.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("# "), p.name)
            self.assertIn("\nnames: ", text, p.name)
            self.assertIn("## Talent", text, p.name)
            self.assertNotRegex(text, re.compile(r"<(br|a|span|div)\b"), p.name)

    def test_jsonl_and_raw_json_parse(self):
        for p in (KB / "catalog").glob("*.jsonl"):
            with p.open(encoding="utf-8") as f:
                for n, line in enumerate(f, 1):
                    json.loads(line)
            self.assertGreater(n, 100, p.name)
        for p in (KB / "raw").rglob("*.json"):
            json.loads(p.read_text(encoding="utf-8"))

    def test_apex_stats_records(self):
        records = json.loads((KB / "apex" / "stats_2025_2026.json").read_text(encoding="utf-8"))
        self.assertGreater(len(records), 50)
        for r in records:
            self.assertIn(r["verification"], {"unverified", "checked_against_source_2026-12-06"})
            self.assertTrue(r.get("source_url"), r)
            slug = r.get("slug")
            if slug:
                self.assertTrue((KB / "heroes" / f"{slug}.md").exists(), slug)
            for s in r.get("slugs") or []:
                if s:
                    self.assertTrue((KB / "heroes" / f"{s}.md").exists(), s)


if __name__ == "__main__":
    unittest.main()
