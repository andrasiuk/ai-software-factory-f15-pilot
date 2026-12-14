import csv
from io import StringIO
import unittest

from selected_csv import export_selected_csv


class SelectedCsvTests(unittest.TestCase):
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
