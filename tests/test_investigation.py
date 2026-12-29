from pathlib import Path
import unittest
from investigation import Event, investigate, load_events


class InvestigationTests(unittest.TestCase):
    def test_fixture_results(self):
        findings = investigate(load_events(Path(__file__).parents[1] / "synthetic_events.json"))
        self.assertEqual(len(findings), 2)
        self.assertEqual(findings[0]["suggested_priority"], "high")
        self.assertEqual(findings[0]["evidence_ids"], ["event-001", "event-002"])
        self.assertEqual(findings[0]["status"], "awaiting_human_review")
        self.assertEqual(findings[1]["evidence_ids"], ["event-003"])

    def test_timestamp_validation(self):
        with self.assertRaises(ValueError):
            Event("case", "event", "2027-01-01T10:00:00", "low", "Synthetic event")

    def test_duplicate_detection(self):
        event = Event("case", "event", "2027-01-01T10:00:00Z", "medium", "Synthetic")
        with self.assertRaises(ValueError):
            investigate([event, event])

    def test_empty(self):
        self.assertEqual(investigate([]), [])


if __name__ == "__main__":
    unittest.main()
