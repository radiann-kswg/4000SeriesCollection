import hashlib
import json
import tempfile
import unittest
import re
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from check_datasheet_sources import verify, verify_pages
from check_overview import PLAN_RARITIES, check, crossref
from sync_collection import ROOT, STATUS, load, outputs, sync, validate


class CollectionTest(unittest.TestCase):
    def test_rarity_enum_matches_catalog_and_purchase_groups(self):
        grouped = [grade for group in PLAN_RARITIES.values() for grade in group]
        schema = json.loads((ROOT / "schemas/rarity.enum.json").read_text(encoding="utf-8"))
        self.assertCountEqual(schema["enum"], grouped)
        self.assertEqual(len(set(schema["enum"])), 10)
        names = schema["x-enumNames"]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(len(names), len(schema["enum"]))
        self.assertTrue(all(name.isidentifier() for name in names))
        self.assertNotIn("Rare+", schema["enum"])
        self.assertIn("Abolition(R+)", schema["enum"])
        catalog = self.items
        self.assertTrue(all(r["Rarity"] in schema["enum"] for r in catalog))

    def setUp(self):
        self.items, self.sources = load()

    def test_parts_and_ratings(self):
        self.assertTrue(all(i["Rarity"] for i in self.items))
        self.assertEqual(check([dict(self.items[0], Rarity="LegendaryNerd(LU)")]), [])
        self.assertTrue(check([dict(self.items[0], Rarity="Unknown")]))
        self.assertTrue(check(self.items[:2][::-1]))
        self.assertTrue(check(self.items[:1] * 2))

    def test_dip(self):
        item = {"PartNumber": "4011"}
        self.assertEqual(check([item]), [])
        for value in (True, None, False):
            self.assertEqual(check([dict(item, isDIP=value)]), [])
        for value in (0, 1, "false", "null", []):
            self.assertTrue(check([dict(item, isDIP=value)]))

        rows = {i["PartNumber"]: i for i in self.items}
        self.assertIs(rows["4062"]["isDIP"], False)
        self.assertIs(rows["4067"]["isDIP"], True)
        for pin in json.loads((ROOT / "docs/design/pinouts.json").read_text(encoding="utf-8")):
            pn = pin["part"]
            package = pin.get("package", self.sources[pn][0]["Package"])
            if "DIP-" in package:
                self.assertIs(rows[pn]["isDIP"], True, pn)

    def test_local_acquisition_dip(self):
        path = ROOT / "getstarting/4000_series_ic_collection_acquisition_history.json"
        if not path.exists():
            self.skipTest("入手履歴なし")
        catalog = {i["PartNumber"]: i for i in self.items}
        missing = object()
        for row in json.loads(path.read_text(encoding="utf-8")):
            if row.get("isDIP") is not None:
                self.assertIsInstance(row["isDIP"], bool)
            if row["PartNumber"] in catalog:
                self.assertIs(row.get("isDIP", missing),
                              catalog[row["PartNumber"]].get("isDIP", missing))

    def test_local_plans_are_disjoint_subsets(self):
        allowed = {f"4000_series_ic_purchase_{suffix}.json": values
                   for suffix, values in PLAN_RARITIES.items()}
        directory = ROOT / "getstarting"
        if not directory.is_dir():
            self.skipTest("ローカル台帳なし")
        catalog = {item["PartNumber"]: item for item in self.items}
        seen = set()
        for path in directory.glob("4000_series_ic_purchase_*.json"):
            self.assertIn(path.name, allowed)
            previous = -1
            for item in json.loads(path.read_text(encoding="utf-8")):
                pn = item["PartNumber"]
                self.assertIn(pn, catalog)
                self.assertNotIn(pn, seen)
                seen.add(pn)
                self.assertGreater(int(pn), previous, pn)
                previous = int(pn)
                self.assertIn(catalog[pn]["Rarity"], allowed[path.name], pn)
                self.assertEqual(item["Category"], catalog[pn]["Category"], pn)
                if "Rarity" in item:
                    self.assertEqual(item["Rarity"], catalog[pn]["Rarity"], pn)

                if item.get("FakeCaution") is not None:
                    self.assertIsInstance(item["FakeCaution"], bool, pn)
                if "FakeCaution" in catalog[pn]:
                    self.assertIs(item.get("FakeCaution"), catalog[pn]["FakeCaution"], pn)

    def test_fake_caution(self):
        item = self.items[0].copy()
        pn = item["PartNumber"]
        path = Path(f"usage/parts/{pn}/{pn}.md")
        item.pop("FakeCaution", None)
        self.assertNotIn("贋作", dict(outputs([item], self.sources))[path])
        for value, label in [(True, "贋作注意"), (False, "贋作の心配なし")]:
            row = dict(item, FakeCaution=value)
            self.assertEqual(check([row]), [])
            self.assertIn(label, dict(outputs([row], self.sources))[path])
        self.assertEqual(check([dict(item, FakeCaution=None)]), [])
        self.assertNotIn("贋作", dict(outputs([dict(item, FakeCaution=None)], self.sources))[path])
        self.assertTrue(check([dict(item, FakeCaution="false")]))
        self.assertTrue(check([dict(item, FakeCaution=0)]))

    def test_numeric_part_numbers(self):
        parts = [{"PartNumber": pn} for pn in ("4002", "4511", "4724", "40103", "40257")]
        self.assertEqual(check(parts), [])
        self.assertTrue(check([parts[3], parts[1]]))
        for pn in ("40x02", "45x11", "40x103", "74x4002", "400", "400000", "4０02", 4002):
            with self.subTest(pn=pn):
                self.assertTrue(check([{"PartNumber": pn}]))

    def test_numeric_crossref(self):
        items = [{"PartNumber": "40103", "CompatiblePartNumbers": ["74x40103"]}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "seven.json"
            for refs, valid in [(["40103"], True), (["40103", "40x103"], False),
                                (["40102"], False), ([40103], False)]:
                path.write_text(json.dumps([{"PartNumber": "74x40103",
                                             "CompatiblePartNumbers": refs}]), encoding="utf-8")
                errors, count = crossref(items, path)
                self.assertEqual(not errors, valid, refs)
                self.assertEqual(count, int("40103" in refs))

    def test_crossref(self):
        sibling = ROOT.parent / "7400SeriesCollection/overview/7400_series_ic_overview.json"
        if not sibling.exists():
            self.skipTest("7400側の作業コピーなし")
        errors, count = crossref(self.items, sibling)
        self.assertEqual(errors, [])
        self.assertGreater(count, 0)

    def test_partition_and_sources(self):
        files = dict(outputs(self.items, self.sources))
        groups = [i for path, text in files.items() if path.parent == Path("overview/categories")
                  for i in json.loads(text)]
        self.assertCountEqual(self.items, groups)
        self.assertEqual([i["PartNumber"] for i in self.items],
                         [i["PartNumber"] for i in json.loads(files[STATUS])])
        for path, expected in files.items():
            self.assertEqual((ROOT / path).read_text(encoding="utf-8"), expected, path)

    def test_unverified(self):
        item = dict(self.items[0], Verified=False, Description_JP="非表示の仮説")
        pages = dict(outputs([item], {}))
        self.assertIn(Path("overview/categories/_unverified.json"), pages)
        for path, text in pages.items():
            if path.suffix == ".md":
                self.assertNotIn("非表示の仮説", text)
        with self.assertRaises(ValueError):
            validate([dict(item, Verified=True)], [])

    def test_sources(self):
        pn = next(iter(self.sources))
        record = {"PartNumber": pn, "Sources": self.sources[pn]}
        with self.assertRaises(ValueError):
            validate(self.items, [record, record])
        with self.assertRaises(ValueError):
            validate(self.items, [dict(record, PartNumber="49999")])
        with self.assertRaises(ValueError):
            validate(self.items, [dict(record, Sources=[dict(record["Sources"][0], Sha256="")])])

    def test_hash_and_format(self):
        data = b"%PDF-test"
        expected = hashlib.sha256(data).hexdigest()
        verify(data, expected)
        with self.assertRaises(ValueError):
            verify(data + b"x", expected)
        with self.assertRaises(ValueError):
            verify(b"html", hashlib.sha256(b"html").hexdigest())

    def test_reading_guides(self):
        files = dict(outputs(self.items, self.sources))
        for pn, sources in self.sources.items():
            page = files[Path(f"usage/parts/{pn}/{pn}.md")]
            with self.subTest(pn=pn):
                self.assertIn("](operation.png)", page)
                self.assertIn("**主な端子**", page)
                self.assertIn("**操作と期待結果**", page)
                self.assertIn("](verification.md)", page)
                for source in sources:
                    guide = source["ReadingGuide"]
                    self.assertIn(guide["Note"], page)
                    self.assertIn(source["ExactPartNumber"], page)
                    self.assertIn(source["Revision"], page)
                    self.assertTrue(any("端子" in label for label in guide["Pages"]))
                    for label, n in guide["Pages"].items():
                        url = source["Url"].split("#")[0]
                        self.assertIn(f"[{label}（PDF {n} 頁", page)
                        self.assertIn(f"]({url}#page={n})", page)
                        if "#page=" in source["Url"]:
                            self.assertIn(f"印刷 {guide['PrintedPages'][str(n)]} 頁", page)
                self.assertNotRegex(page, r"#page=\d+#page=")

    def test_invalid_guide(self):
        item = self.items[0]
        pn = item["PartNumber"]
        source = self.sources[pn][0]
        for fields in [{"Pages": {}}, {"Pages": {"端子": 0}}, {"Pages": {"端子": True}},
                       {"PrintedPages": {"-1": "10"}}, {"Note": ""}, {"Confidence": 84}]:
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                changed = dict(source, ReadingGuide=dict(source["ReadingGuide"], **fields))
                validate([item], [{"PartNumber": pn, "Sources": [changed]}])
        last = max(source["ReadingGuide"]["Pages"].values())
        verify_pages(source, last)
        with self.assertRaises(ValueError):
            verify_pages(source, last - 1)

    def test_sync_preserves_notes(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            base = Path(tmp)
            items = self.items[:1]
            notes = base / "usage/parts" / items[0]["PartNumber"] / "verification.md"
            pn = items[0]["PartNumber"]
            page = Path(f"usage/parts/{pn}/{pn}.md")
            index = Path("usage/index.md")
            without_notes = dict(outputs(items, self.sources, base))
            self.assertIn("../../checklist.md", without_notes[page])
            self.assertNotIn("verification.md", without_notes[index])
            notes.parent.mkdir(parents=True)
            notes.write_text("memo", encoding="utf-8")
            self.assertTrue(sync(base, items, self.sources))
            self.assertFalse((base / STATUS).exists())
            self.assertFalse(sync(base, items, self.sources, apply=True))
            self.assertFalse(sync(base, items, self.sources))
            self.assertEqual(notes.read_text(encoding="utf-8"), "memo")
            self.assertIn("](verification.md)", (base / page).read_text(encoding="utf-8"))
            self.assertIn(f"](parts/{pn}/verification.md)", (base / index).read_text(encoding="utf-8"))

    def test_diagram_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            part = base / "usage/parts/4511"
            part.mkdir(parents=True)
            index = Path("usage/index.md")
            record = part / "verification.md"
            record.touch()
            self.assertNotIn("operation.png", dict(outputs(self.items, self.sources, base))[index])
            (part / "operation.png").touch()
            self.assertIn("](parts/4511/operation.png)", dict(outputs(self.items, self.sources, base))[index])

    def test_links(self):
        for path in [ROOT / "README.md", ROOT / "pcb-demo/README.md", ROOT / "docs/design/usage.md",
                     *(ROOT / "usage/parts").glob("*/verification.md"),
                     *(ROOT / p for p, _ in outputs(self.items, self.sources) if p.suffix == ".md")]:
            for url in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if not url.startswith(("http:", "https:", "#")):
                    self.assertTrue((path.parent / url.split("#")[0]).exists(), (path, url))
