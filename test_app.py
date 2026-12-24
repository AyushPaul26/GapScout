import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import gapscout as app


class Tests(unittest.TestCase):
    def setUp(self):
        self.rows = app.load("example.csv")
        self.result = app.analyze(self.rows)

    def test_json(self):
        raw = subprocess.check_output([sys.executable, "gapscout.py", "example.csv", "--json"])
        self.assertEqual(json.loads(raw), self.result)

    def test_wrong_header(self):
        with self.assertRaises(ValueError):
            app.load("README.md")

    def test_merge(self):
        self.assertEqual(self.result[0], dict(day="Mon", start="11:00", end="12:30", minutes=90))

    def test_boundary(self):
        self.assertEqual(self.result[1]["minutes"], 60)

    def test_blocked(self):
        self.assertFalse(any(s["day"] == "Wed" for s in self.result))

    def test_clip(self):
        self.assertEqual(app.analyze(self.rows, "11:30", "12:30")[0]["minutes"], 60)

    def test_bad_clock(self):
        with self.assertRaises(ValueError):
            app.minutes("24:01")

    def empty_report(self, monday_start, *options):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "schedule.csv"
            rows = ["person,day,start,end"]
            for day in app.DAYS:
                start = monday_start if day == "Mon" else "09:00"
                rows.append(f"Student,{day},{start},18:00")
            path.write_text("\n".join(rows) + "\n", encoding="utf-8")
            return subprocess.check_output(
                [sys.executable, "gapscout.py", str(path), *options], text=True
            ).strip()

    def test_fully_blocked_explanation(self):
        self.assertEqual(
            self.empty_report("09:00"),
            "No shared windows. Longest available gap: 0 min.",
        )

    def test_short_gap_explanation(self):
        self.assertEqual(
            self.empty_report("09:59"),
            "No shared windows. Longest available gap: 59 min.",
        )

    def test_short_gap_clipped_to_requested_bounds(self):
        self.assertEqual(
            self.empty_report("09:59", "--start", "09:30"),
            "No shared windows. Longest available gap: 29 min.",
        )

    def test_empty_json_unchanged(self):
        self.assertEqual(json.loads(self.empty_report("09:59", "--json")), [])

    def test_exact_minimum_unchanged(self):
        self.assertEqual(self.empty_report("10:00"), "Mon  09:00 – 10:00  (60 min)")
