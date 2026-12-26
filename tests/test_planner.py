import csv
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from audit import inspect, oracle
from cases import full, paired, tiny, trap
from planner import check_input, greedy, optimise, parse


class PlannerTests(unittest.TestCase):
    def test_AT01_valid(self):
        self.assertEqual(parse(Path("examples/full.json").read_text()), full())

    def test_AT01_bad_shape(self):
        for changes in [
            {"cap": 0},
            {"cap": True},
            {"cap": 8},
            {"extra": []},
            {"demand": [[3, 2]]},
            {"demand": [[17, 0]] * 7},
            {"demand": [[2, -1]] * 7},
            {"availability": {}},
            {"availability": {"V00": "MMMMMMM"}},
            {"availability": {"V01": "XX--MMB"}},
            {"availability": {"V02": "MM"}},
            {"availability": full(17)["availability"]},
        ]:
            with self.subTest(change=changes), self.assertRaises(ValueError):
                check_input({**full(), **changes})

    def test_AT01_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse('{"V01":"BBBBBBB","V01":"MMMMMMM"}')

    def test_AT02_audit_rejects_every_violation(self):
        case = trap()
        for invalid in [
            [(0, "M", "V01"), (0, "A", "V01")],
            [(0, "A", "V02")],
            [(0, "M", "V03")],
            [(0, "M", "V01"), (0, "M", "V02")],
            [(0, "X", "V01")],
        ]:
            with self.assertRaises(ValueError):
                inspect(case, invalid)
        with self.assertRaisesRegex(ValueError, "cap"):
            inspect(full(), [(d, "M", "V01") for d in range(6)])

    def test_AT02_unavailable(self):
        case = full(1)
        case["availability"]["V01"] = "-------"
        self.assertEqual(inspect(case, optimise(case))["gaps"], 38)

        monday = trap()
        original = optimise(monday)
        monday["availability"]["V01"] = "M------"
        with self.assertRaisesRegex(ValueError, "unavailable"):
            inspect(monday, original)
        updated = inspect(monday, optimise(monday))
        self.assertEqual(updated["gaps"], 1)
        self.assertEqual(updated["blocks"][1]["gap"], 1)

    def test_AT03_counterexample(self):
        case = trap()
        self.assertEqual(greedy(case), [(0, "M", "V01")])
        self.assertEqual(optimise(case), [(0, "M", "V02"), (0, "A", "V01")])

    def test_AT03_seven(self):
        report = inspect(full(7), optimise(full(7)))
        self.assertEqual((report["filled"], report["gaps"], report["status"]), (35, 3, "SHORT"))

    def test_AT04_fairness(self):
        report = inspect(full(), optimise(full()))
        self.assertEqual((report["filled"], report["q"], report["spread"]), (38, 182, 1))
        self.assertEqual(sorted(report["loads"].values()), [4, 4] + [5] * 6)

    def test_AT05_zero_demand(self):
        case = {**full(), "demand": [[0, 0]] * 7}
        report = inspect(case, optimise(case))
        self.assertEqual(
            (report["filled"], report["gaps"], report["status"]), (0, 0, "COMPLETE")
        )

    def test_AT05_shortfall(self):
        report = inspect(full(7), optimise(full(7)))
        self.assertEqual(sum(s["gap"] for s in report["blocks"]), 3)
        self.assertTrue(
            all(s["need"] == len(s["assigned"]) + s["gap"] for s in report["blocks"])
        )

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "shiftfair.py", *args],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )

    def test_AT06_exports(self):
        with TemporaryDirectory() as folder:
            out = Path(folder) / "new"
            self.assertEqual(self.run_cli("examples/short.json", "--out", out).returncode, 1)
            result = json.loads((out / "summary.json").read_text())
            with (out / "roster.csv").open(newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 14)
            self.assertEqual(
                [r["assigned"].split() for r in rows], [r["assigned"] for r in result["blocks"]]
            )
            self.assertEqual(sum(int(r["gap"]) for r in rows), result["gaps"])
            self.assertEqual(result, inspect(full(7), optimise(full(7))))
            self.assertEqual(self.run_cli("examples/full.json", "--out", out).returncode, 2)
            self.assertEqual(json.loads((out / "summary.json").read_text()), result)

    def test_AT06_invalid_has_no_output(self):
        with TemporaryDirectory() as folder:
            file = Path(folder) / "bad.json"
            file.write_text('{"cap":0}')
            out = Path(folder) / "never"
            self.assertEqual(self.run_cli(file, "--out", out).returncode, 2)
            self.assertFalse(out.exists())

    def test_AT07_baseline_option(self):
        args = ["examples/monday.json"]
        self.assertIn("filled=1/2", self.run_cli(*args, "--baseline").stdout)
        self.assertIn("filled=2/2", self.run_cli(*args).stdout)

    def test_AT08_oracle(self):
        for case in tiny():
            r = inspect(case, optimise(case))
            self.assertEqual((r["filled"], r["q"]), oracle(case), case)

    def test_AT09_input_order(self):
        for seed in range(60):
            case = paired(seed)
            reverse = {
                **case,
                "availability": dict(reversed(list(case["availability"].items()))),
            }
            self.assertEqual(optimise(case), optimise(reverse))

    def test_AT09_max_size(self):
        case = {**full(16), "cap": 7, "demand": [[16, 16]] * 7}
        self.assertEqual(inspect(case, optimise(case))["filled"], 112)
