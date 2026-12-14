"""Check the readiness of the generated managed scaffold."""

import json
from pathlib import Path
import unittest


class ScaffoldTests(unittest.TestCase):
    def test_scaffold_declares_the_managed_profile(self):
        metadata = Path(__file__).resolve().parents[1] / ".factory/project.json"
        with metadata.open(encoding="utf-8") as stream:
            self.assertEqual(json.load(stream)["role_profile"], "managed")
