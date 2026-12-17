"""Keep the reported raw counts in sync with the fixed inputs."""
import json
import unittest
from tests.measure import ROOT, measure, score


class MeasurementTests(unittest.TestCase):
    def test_evidence_matches(self):
        saved = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))
        self.assertEqual(measure(), saved)

    def test_rejects_incomplete_or_nonboolean_rows(self):
        labels = {"review": ["a"], "ordinary": ["b"]}
        for rows in ([True], [True, 1], [True, False, False]):
            with self.assertRaises(ValueError):
                score(labels, rows)
