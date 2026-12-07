import csv
import io
import os
import sys
import tempfile
import unittest

import duckdb

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import generate as gen

CSV_HEADER = [
    "ID_UNIQUE", "NATURE", "ACTI_NOM", "TYPE_LIEU_INTERV", "RUE",
    "RUE_INTERSECTION1", "RUE_INTERSECTION2", "LOC_ERREUR_GDT", "ARRONDISSEMENT",
    "ARRONDISSEMENT_GEO", "LIN_CODE_POSTAL", "DDS_DATE_CREATION", "PROVENANCE_ORIGINALE",
    "PROVENANCE_TELEPHONE", "PROVENANCE_COURRIEL", "PROVENANCE_PERSONNE",
    "PROVENANCE_COURRIER", "PROVENANCE_TELECOPIEUR", "PROVENANCE_INSTANCE",
    "PROVENANCE_MOBILE", "PROVENANCE_MEDIASOCIAUX", "PROVENANCE_SITEINTERNET",
    "UNITE_RESP_PARENT", "LOC_LONG", "LOC_LAT", "LOC_X", "LOC_Y",
    "DERNIER_STATUT", "DATE_DERNIER_STATUT",
]

ARROND = "Le Plateau-Mont-Royal"
AUTRE_ARROND = "Ahuntsic-Cartierville"


def make_row(**kw):
    row = {c: "" for c in CSV_HEADER}
    row["ARRONDISSEMENT"] = ARROND
    row["PROVENANCE_TELEPHONE"] = "0"
    row["PROVENANCE_COURRIEL"] = "0"
    row["PROVENANCE_PERSONNE"] = "0"
    row["PROVENANCE_COURRIER"] = "0"
    row["PROVENANCE_TELECOPIEUR"] = "0"
    row["PROVENANCE_INSTANCE"] = "0"
    row["PROVENANCE_MOBILE"] = "0"
    row["PROVENANCE_MEDIASOCIAUX"] = "0"
    row["PROVENANCE_SITEINTERNET"] = "0"
    row.update(kw)
    return row


ROWS_FIXTURE = [
    make_row(
        NATURE="Requete", ACTI_NOM="Dépôt illégal - Déchets", DERNIER_STATUT="Terminée",
        DDS_DATE_CREATION="2024-03-04T08:15:00", PROVENANCE_TELEPHONE="1",
    ),
    make_row(
        NATURE="Plainte", ACTI_NOM="Nettoyage du domaine public", DERNIER_STATUT="Refusée",
        DDS_DATE_CREATION="2024-03-09T23:00:00", PROVENANCE_COURRIEL="1", PROVENANCE_MOBILE="1",
    ),
    make_row(
        NATURE="Commentaire", ACTI_NOM="Collecte de déchets", DERNIER_STATUT="Terminée",
        DDS_DATE_CREATION="2024-03-10T00:30:00", PROVENANCE_SITEINTERNET="1",
    ),
    make_row(
        NATURE="", ACTI_NOM="", DERNIER_STATUT="",
        DDS_DATE_CREATION="2024-04-01T12:00:00",
    ),
    make_row(
        NATURE="Requete", ACTI_NOM="Bruit", DERNIER_STATUT="Terminée",
        DDS_DATE_CREATION="2024-04-15T09:00:00", PROVENANCE_TELEPHONE="1",
    ),
    make_row(
        NATURE="Requete", ACTI_NOM="Dépôt illégal - Déchets", DERNIER_STATUT="Terminée",
        DDS_DATE_CREATION="2024-04-02T10:00:00", ARRONDISSEMENT=AUTRE_ARROND,
    ),
]


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_HEADER, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in rows:
            w.writerow(r)


class TestEncoding(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.csv_path = os.path.join(self.tmpdir, "fixture.csv")
        write_csv(self.csv_path, ROWS_FIXTURE)
        self.con = duckdb.connect()
        self.raw = gen.query_raw(self.con, self.csv_path)

    def test_arrondissement_filter_excludes_other_boroughs(self):
        self.assertEqual(len(self.raw), 5)

    def test_lookups_contain_expected_values(self):
        months, natures, activities, statuses = gen.build_lookups(self.raw)
        self.assertEqual(months, ["2024-03", "2024-04"])
        self.assertEqual(natures, ["Commentaire", "Plainte", "Requete"])
        self.assertEqual(statuses, ["Refusée", "Terminée"])
        self.assertIn("Dépôt illégal - Déchets", activities)
        self.assertIn("Bruit", activities)
        self.assertNotIn("", activities)

    def test_weekday_remap_handles_sunday_and_saturday_edge_cases(self):
        months, natures, activities, statuses = gen.build_lookups(self.raw)
        encoded = gen.encode_rows(self.raw, months, natures, activities, statuses)
        by_date = {tuple(r[:1]): r for r in encoded}

        mon_rows = [r for r in encoded if r[0] == months.index("2024-03") and r[6] == 8]
        self.assertEqual(len(mon_rows), 1)
        self.assertEqual(mon_rows[0][5], 0, "lundi doit mapper à l'index 0")

        sat_rows = [r for r in encoded if r[6] == 23]
        self.assertEqual(len(sat_rows), 1)
        self.assertEqual(sat_rows[0][5], 5, "samedi doit mapper à l'index 5")

        sun_rows = [r for r in encoded if r[6] == 0]
        self.assertEqual(len(sun_rows), 1)
        self.assertEqual(sun_rows[0][5], 6, "dimanche doit mapper à l'index 6 (pas 0)")

    def test_provenance_bitmask_is_correct(self):
        months, natures, activities, statuses = gen.build_lookups(self.raw)
        encoded = gen.encode_rows(self.raw, months, natures, activities, statuses)

        tel_only = [r for r in encoded if r[6] == 8][0]
        self.assertEqual(tel_only[4], 1, "téléphone seul -> bit 0 -> mask 1")

        courriel_mobile = [r for r in encoded if r[6] == 23][0]
        self.assertEqual(courriel_mobile[4], 0b10010, "courriel+mobile -> bits 1 et 4 -> mask 18")

    def test_empty_fields_encode_to_minus_one(self):
        months, natures, activities, statuses = gen.build_lookups(self.raw)
        encoded = gen.encode_rows(self.raw, months, natures, activities, statuses)

        empty_row = [r for r in encoded if r[6] == 12][0]
        self.assertEqual(empty_row[1], -1, "nature vide -> -1")
        self.assertEqual(empty_row[2], -1, "activité vide -> -1")
        self.assertEqual(empty_row[3], -1, "statut vide -> -1")

    def test_row_count_matches_filtered_input(self):
        months, natures, activities, statuses = gen.build_lookups(self.raw)
        encoded = gen.encode_rows(self.raw, months, natures, activities, statuses)
        self.assertEqual(len(encoded), len(self.raw))

    def test_all_encoded_indices_are_in_range(self):
        months, natures, activities, statuses = gen.build_lookups(self.raw)
        encoded = gen.encode_rows(self.raw, months, natures, activities, statuses)
        for mi, ni, ai, si, prov, wd, h in encoded:
            self.assertTrue(-1 <= mi < len(months))
            self.assertTrue(-1 <= ni < len(natures))
            self.assertTrue(-1 <= ai < len(activities))
            self.assertTrue(-1 <= si < len(statuses))
            self.assertTrue(0 <= wd <= 6)
            self.assertTrue(0 <= h <= 23)


class TestMalformedCsvTolerance(unittest.TestCase):

    def test_ignore_errors_skips_bad_line_without_losing_good_rows(self):
        tmpdir = tempfile.mkdtemp()
        csv_path = os.path.join(tmpdir, "fixture_malformed.csv")
        n_repeats = 7000
        write_csv(csv_path, ROWS_FIXTURE[:3] * n_repeats)

        with open(csv_path, "a", encoding="utf-8") as f:
            f.write(',"Information","Taxes fon\n')

        con = duckdb.connect()
        raw = gen.query_raw(con, csv_path)
        self.assertEqual(len(raw), 3 * n_repeats,
                          "toutes les lignes valides doivent rester malgré la ligne corrompue")


class TestProprete(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.csv_path = os.path.join(self.tmpdir, "fixture.csv")
        write_csv(self.csv_path, ROWS_FIXTURE)
        self.con = duckdb.connect()

    def test_proprete_categorization_matches_known_activities(self):
        data = gen.build_proprete_data(self.con, self.csv_path)

        self.assertEqual(data["2024-03"]["depots"], {"t": 1, "d": 1})
        self.assertEqual(data["2024-03"]["nettoyage"], {"t": 1, "d": 0})
        self.assertEqual(data["2024-03"]["ordures"], {"t": 1, "d": 1})

    def test_activities_outside_categories_are_not_counted(self):
        data = gen.build_proprete_data(self.con, self.csv_path)
        self.assertNotIn("recyclage", data.get("2024-04", {}))
        self.assertNotIn("organiques", data.get("2024-04", {}))

    def test_other_borough_excluded_from_proprete_data(self):
        data = gen.build_proprete_data(self.con, self.csv_path)
        total_depots = sum(m.get("depots", {}).get("t", 0) for m in data.values())
        self.assertEqual(total_depots, 1)


if __name__ == "__main__":
    unittest.main()
