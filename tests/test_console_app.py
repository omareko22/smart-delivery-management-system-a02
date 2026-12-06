import os
import subprocess
import sys
import unittest

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class ConsoleAppTests(unittest.TestCase):
    """Run main.py end to end with the sample input file."""

    def run_app(self):
        sample_input = os.path.join(PROJECT_ROOT, "sample_input.txt")
        with open(sample_input, "r", encoding="utf-8") as data:
            result = subprocess.run(
                [sys.executable, "main.py"],
                cwd=PROJECT_ROOT,
                stdin=data,
                capture_output=True,
                text=True,
                timeout=60,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_sample_run_prints_the_expected_report(self):
        output = self.run_app()
        self.assertIn("Delivery Center : Cairo Center", output)
        self.assertIn("Shipment Added Successfully.", output)
        self.assertIn("Tracking Code : SH001", output)
        self.assertIn("Estimated Cost: 95 EGP", output)
        self.assertIn("Extra Fee     : 30 EGP", output)
        self.assertIn("Estimated Cost: 100 EGP", output)
        self.assertIn("Destination Country : Germany", output)
        self.assertIn("Estimated Cost      : 260 EGP", output)
        self.assertIn("Shipment Removed Successfully.", output)

    def test_sample_run_removes_the_requested_shipment(self):
        output = self.run_app()
        # SH002 is removed, so the last report holds SH001 and SH003 only.
        last_report = output.rsplit("Delivery Center : Cairo Center", 1)[1]
        self.assertNotIn("SH002", last_report)
        self.assertIn("SH001", last_report)
        self.assertIn("SH003", last_report)


if __name__ == "__main__":
    unittest.main()
