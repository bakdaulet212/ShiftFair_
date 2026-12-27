import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from audit import inspect, oracle
from cases import full, tiny
from planner import check_input, optimise, parse


def invalid_examples():
    for day, block, value, field in [
        (0, 0, -1, "Mon.M"), (1, 1, 17, "Tue.A"), (2, 0, True, "Wed.M"),
        (3, 1, 1.5, "Thu.A"), (4, 0, "3", "Fri.M"), (5, 1, None, "Sat.A"),
    ]:
        case = full()
        case["demand"][day][block] = value
        yield json.dumps(case), "demand." + field
    for day, value, field in [(6, [1], "Sun"), (0, None, "Mon")]:
        case = full()
        case["demand"][day] = value
        yield json.dumps(case), "demand." + field
    for pid, week, day in [
        ("V01", "XBBBBBB", "Mon"), ("V02", "BBBbBBB", "Thu"),
        ("V03", "BBBBB?B", "Sat"), ("V04", "BBBBBB0", "Sun"),
    ]:
        case = full()
        case["availability"][pid] = week
        yield json.dumps(case), f"availability.{pid}.{day}"


class ReviewTests(unittest.TestCase):
    def test_B01_twelve_diagnostics_before_export(self):
        fixtures = list(invalid_examples())
        self.assertEqual(len(fixtures), 12)
        with TemporaryDirectory() as work:
            source, out = Path(work) / "input.json", Path(work) / "export"
            for data, field in fixtures:
                with self.subTest(path=field):
                    source.write_text(data, encoding="utf-8")
                    run = subprocess.run(
                        [sys.executable, "shiftfair.py", source, "--out", out],
                        capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(run.returncode, 2)
                    self.assertTrue(run.stderr.startswith(f"ERROR: {field}:"), run.stderr)
                    self.assertFalse(out.exists())

    def test_B01_structure_and_duplicate(self):
        text = json.dumps(full(1))
        for data, field in [
            (text.replace('"V01":', '"V01":"MMMMMMM","V01":'), "availability.V01"),
            (text.replace('"cap":', '"cap":2,"cap":'), "cap"),
            (json.dumps({**full(), "cap": False}), "cap"),
            (json.dumps({**full(), "extra": None}), "extra"),
            (json.dumps({"cap": 5, "demand": []}), "availability"),
            (json.dumps({**full(), "availability": {"V00": "BBBBBBB"}}), "availability.V00"),
        ]:
            with self.subTest(field=field), self.assertRaises(ValueError) as err:
                parse(data)
            self.assertTrue(str(err.exception).startswith(field + ":"))

    def test_B02_max_team_all_caps(self):
        for cap in range(1, 8):
            case = {**full(16), "cap": cap, "demand": [[16, 16]] * 7}
            report = inspect(check_input(case), optimise(case))
            with self.subTest(cap=cap):
                self.assertEqual(report["filled"], 16 * cap)
                self.assertEqual(report["gaps"], 224 - 16 * cap)
                self.assertEqual(report["q"], 16 * cap ** 2)
                self.assertEqual(set(report["loads"].values()), {cap})

    def test_B02_max_team_sparse_day(self):
        case = {**full(16), "demand": [[16, 16]] + [[0, 0]] * 6}
        for i, pid in enumerate(case["availability"]):
            case["availability"][pid] = "MA-B"[i % 4] + "------"
        result = inspect(case, optimise(check_input(case)))
        self.assertEqual((result["filled"], result["gaps"], result["q"]), (12, 20, 12))

    def test_B02_17th_rejected(self):
        with self.assertRaisesRegex(ValueError, "1 to 16"):
            parse(json.dumps(full(17)))

    def test_B02_weekly_cap_one_oracle(self):
        total = 0
        for case in tiny():
            case["cap"] = 1
            result = inspect(case, optimise(case))
            self.assertEqual((result["filled"], result["q"]), oracle(case), case)
            total += 1
        self.assertEqual(total, 256)

    def test_B02_single_volunteer_last_id(self):
        case = {**full(), "cap": 7, "availability": {"V99": "MAB-MAB"}}
        report = inspect(check_input(case), optimise(case))
        self.assertEqual((report["filled"], report["q"]), (6, 36))
