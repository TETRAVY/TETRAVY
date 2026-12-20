import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from tetravy.validation import run_validation, export_report

class ValidationTests(unittest.TestCase):
    def test_fixtures_pass_without_live_queries(self):
        with patch("tetravy.sentinel2.read_channel",side_effect=AssertionError("live logs prohibited")):
            r=run_validation()
        self.assertEqual(r["total"],7)
        self.assertEqual(r["passed"],7)
        self.assertGreaterEqual(r["wall_ms"],0)
    def test_bounded_repetitions(self):
        r=run_validation(10)
        self.assertEqual(r["total"],70)
        self.assertEqual(r["passed"],70)
        with self.assertRaises(ValueError): run_validation(10000)
    def test_report_exports_derived_data_only(self):
        r=run_validation()
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"report.json"
            export_report(r,path)
            result=path.read_text()
            self.assertNotIn("fixture-user",result)
            self.assertNotIn("192.0.2.10",result)
            self.assertEqual(json.loads(result)["passed"],7)
            with self.assertRaises(FileExistsError):export_report(r,path)
