import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fleetbrief

class FleetBriefTests(unittest.TestCase):
    def test_splits_shared_and_unique_claims(self):
        report = fleetbrief.brief([
            ["ports closed", "cache warm"],
            ["ports closed", "disk full"],
            ["ports closed"],
        ])
        self.assertEqual(report["shared"], ["ports closed"])
        self.assertEqual(report["only"]["0"], ["cache warm"])
        self.assertEqual(report["only"]["1"], ["disk full"])
        self.assertEqual(report["only"]["2"], [])

    def test_one_run_rejected(self):
        with self.assertRaises(ValueError):
            fleetbrief.brief([["only"]])

    def test_blank_claim_rejected(self):
        with self.assertRaises(ValueError):
            fleetbrief.brief([["ok"], [" "]])

    def test_duplicate_inside_run_rejected(self):
        with self.assertRaises(ValueError):
            fleetbrief.brief([["same", "same"], ["same"]])

if __name__ == "__main__":
    unittest.main()
