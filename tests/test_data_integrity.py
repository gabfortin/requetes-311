import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import generate as gen

DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")


def extract_var(js_text, varname):
    m = re.search(rf"var {varname}=(.*?);\n", js_text)
    if not m:
        raise AssertionError(f"var {varname} introuvable")
    return json.loads(m.group(1))


class TestDataFiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(DOCS_DIR, "data.js"), encoding="utf-8") as f:
            data_js = f.read()
        cls.MONTHS      = extract_var(data_js, "MONTHS")
        cls.NATURES     = extract_var(data_js, "NATURES")
        cls.ACTIVITIES  = extract_var(data_js, "ACTIVITIES")
        cls.STATUSES    = extract_var(data_js, "STATUSES")
        cls.WEEKDAYS    = extract_var(data_js, "WEEKDAYS")
        cls.PROV_LABELS = extract_var(data_js, "PROV_LABELS")
        with open(os.path.join(DOCS_DIR, "rows.js"), encoding="utf-8") as f:
            cls.ROWS = extract_var(f.read(), "ROWS")
        with open(os.path.join(DOCS_DIR, "proprete_data.js"), encoding="utf-8") as f:
            proprete_js = f.read()
        cls.PROPRETE_CATS  = extract_var(proprete_js, "PROPRETE_CATS")
        cls.PROPRETE_MONTHS = extract_var(proprete_js, "PROPRETE_MONTHS")
        cls.PROPRETE_DATA  = extract_var(proprete_js, "PROPRETE_DATA")
        with open(os.path.join(DOCS_DIR, "circulation_data.js"), encoding="utf-8") as f:
            circulation_js = f.read()
        cls.CIRCULATION_CATS   = extract_var(circulation_js, "CIRCULATION_CATS")
        cls.CIRCULATION_MONTHS = extract_var(circulation_js, "CIRCULATION_MONTHS")
        cls.CIRCULATION_DATA   = extract_var(circulation_js, "CIRCULATION_DATA")

    def test_months_are_sorted_and_unique(self):
        self.assertEqual(self.MONTHS, sorted(self.MONTHS))
        self.assertEqual(len(self.MONTHS), len(set(self.MONTHS)))

    def test_no_duplicate_lookups(self):
        for name, arr in [("NATURES", self.NATURES), ("ACTIVITIES", self.ACTIVITIES),
                           ("STATUSES", self.STATUSES)]:
            self.assertEqual(len(arr), len(set(arr)), f"{name} contient des doublons")

    def test_weekdays_has_7_entries(self):
        self.assertEqual(len(self.WEEKDAYS), 7)

    def test_rows_indices_within_bounds(self):
        for mi, ni, ai, si, prov, wd, h in self.ROWS:
            self.assertTrue(-1 <= mi < len(self.MONTHS), f"month_idx hors bornes: {mi}")
            self.assertTrue(-1 <= ni < len(self.NATURES), f"nature_idx hors bornes: {ni}")
            self.assertTrue(-1 <= ai < len(self.ACTIVITIES), f"acti_idx hors bornes: {ai}")
            self.assertTrue(-1 <= si < len(self.STATUSES), f"status_idx hors bornes: {si}")
            self.assertTrue(0 <= prov < (1 << len(self.PROV_LABELS)), f"prov_mask hors bornes: {prov}")
            self.assertTrue(0 <= wd <= 6, f"weekday hors bornes: {wd}")
            self.assertTrue(0 <= h <= 23, f"hour hors bornes: {h}")

    def test_rows_not_empty(self):
        self.assertGreater(len(self.ROWS), 0)

    def test_every_month_in_lookup_has_at_least_one_row(self):
        used_months = {row[0] for row in self.ROWS}
        missing = [i for i in range(len(self.MONTHS)) if i not in used_months]
        self.assertEqual(missing, [], f"mois sans aucune requête : {[self.MONTHS[i] for i in missing]}")

    def test_proprete_data_matches_rows_recount(self):
        self.assert_matches_rows_recount(gen.PROPRETE_CATS, self.PROPRETE_DATA, "PROPRETE_DATA")

    def test_circulation_data_matches_rows_recount(self):
        self.assert_matches_rows_recount(gen.CIRCULATION_CATS, self.CIRCULATION_DATA, "CIRCULATION_DATA")

    def assert_matches_rows_recount(self, gen_cats, js_data, name):
        acti_to_cat = {}
        for cat in gen_cats:
            for acti in cat["activities"]:
                acti_to_cat[acti] = cat["id"]

        acti_idx_to_cat = {}
        for i, label in enumerate(self.ACTIVITIES):
            if label in acti_to_cat:
                acti_idx_to_cat[i] = acti_to_cat[label]

        term_idx = self.STATUSES.index("Terminée")
        recount = {}
        for mi, ni, ai, si, prov, wd, h in self.ROWS:
            cat_id = acti_idx_to_cat.get(ai)
            if cat_id is None:
                continue
            month = self.MONTHS[mi]
            bucket = recount.setdefault(month, {}).setdefault(cat_id, {"t": 0, "d": 0})
            bucket["t"] += 1
            if si == term_idx:
                bucket["d"] += 1

        mismatches = []
        for month, cats in js_data.items():
            for cat_id, vals in cats.items():
                got = recount.get(month, {}).get(cat_id, {"t": 0, "d": 0})
                if got != vals:
                    mismatches.append((month, cat_id, vals, got))

        self.assertEqual(mismatches, [],
                          f"Désaccord ROWS vs {name} (attendu, recalculé) : {mismatches[:10]}")

    def test_category_activities_lists_exist_in_activities_lookup(self):
        missing = []
        for cat in gen.PROPRETE_CATS + gen.CIRCULATION_CATS:
            for acti in cat["activities"]:
                if acti not in self.ACTIVITIES:
                    missing.append((cat["id"], acti))
        self.assertEqual(missing, [], f"activités absentes de ACTIVITIES : {missing}")

    def test_proprete_months_are_subset_of_months(self):
        self.assertTrue(set(self.PROPRETE_MONTHS) <= set(self.MONTHS))

    def test_circulation_months_are_subset_of_months(self):
        self.assertTrue(set(self.CIRCULATION_MONTHS) <= set(self.MONTHS))

    def test_circulation_cats_meta_matches_generate(self):
        self.assertEqual([c["id"] for c in self.CIRCULATION_CATS],
                         [c["id"] for c in gen.CIRCULATION_CATS])


if __name__ == "__main__":
    unittest.main()
