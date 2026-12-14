import csv
from io import StringIO
import unittest

from selected_csv import export_selected_csv


class SelectedCsvTests(unittest.TestCase):
    def test_proper_subset_excludes_unselected_rows_in_source_order(self):
        source_ids = ["r8", "r2", "r5", "r1", "r4"]
        records = [{"id": row_id, "name": f"Name {row_id}"} for row_id in source_ids]
        result = export_selected_csv(records, ["r4", "r5", "r8"])
        rows = list(csv.DictReader(StringIO(result, newline="")))

        self.assertEqual([row["id"] for row in rows], ["r8", "r5", "r4"])

    def test_selected_names_round_trip_as_utf8_csv(self):
        name = 'Марія, "Luz"\r\n東京\nKowalska'
        result = export_selected_csv([{"id": "a", "name": name}], ["a"])
        decoded = result.encode("utf-8").decode("utf-8")

        self.assertEqual(list(csv.reader(StringIO(decoded, newline=""))), [
            ["id", "name"],
            ["a", name],
        ])

    def test_empty_selection_produces_only_the_header(self):
        result = export_selected_csv([{"id": "a", "name": "Alice"}], [])

        self.assertEqual(
            list(csv.reader(StringIO(result, newline=""))), [["id", "name"]]
        )
