"""Run the live examples and record review evidence in a new directory."""
import csv
import json
import subprocess
import sys
from pathlib import Path

from audit import inspect, oracle
from cases import full, tiny
from planner import check_input, optimise
from tests.test_mtr import invalid_examples


def require(ok, message):
    if not ok:
        raise ValueError(message)


def demo(folder):
    folder.mkdir()
    for name, source, baseline, code in [
        ("greedy", "monday", True, 1), ("monday", "monday", False, 0),
        ("full", "full", False, 0), ("short", "short", False, 1),
        ("invalid", "invalid", False, 2),
    ]:
        args = [sys.executable, "shiftfair.py", f"examples/{source}.json", "--out", folder / name]
        if baseline:
            args.append("--baseline")
        proc = subprocess.run(args, capture_output=True, text=True, timeout=10)
        log = proc.stdout + proc.stderr
        (folder / (name + ".txt")).write_text(log, encoding="utf-8")
        print(name, log.splitlines()[0])
        require(proc.returncode == code, name)
        if code == 2:
            require(not (folder / name).exists(), "invalid export")
            continue
        report = json.loads((folder / name / "summary.json").read_text())
        with (folder / name / "roster.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        require(len(rows) == 14, "missing rows")
        require([row["assigned"].split() for row in rows] == [s["assigned"] for s in report["blocks"]], "CSV mismatch")
        require(sum(int(r["gap"]) for r in rows) == report["gaps"], "gap mismatch")

    with (folder / "invalid.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["fixture", "expected_field", "exit", "export_created", "message"])
        for i, (data, field) in enumerate(invalid_examples(), 1):
            path = folder / f"bad-{i:02}.json"
            path.write_text(data + "\n", encoding="utf-8")
            out = folder / "unexpected"
            run = subprocess.run([sys.executable, "shiftfair.py", path, "--out", out],
                                 capture_output=True, text=True, timeout=10)
            require(run.returncode == 2 and not out.exists(), field)
            require(run.stderr.startswith(f"ERROR: {field}:"), run.stderr)
            writer.writerow([path.name, field, run.returncode, out.exists(), run.stderr.strip()])
    counts = {}
    for cap in [1, 2]:
        matches = 0
        for case in tiny():
            case["cap"] = cap
            result = inspect(case, optimise(case))
            matches += (result["filled"], result["q"]) == oracle(case)
        require(matches == 256, "oracle mismatch")
        counts[cap] = matches
    print("Oracle matches by cap", counts)
    with (folder / "caps.csv").open("w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["people", "cap", "demand", "filled", "gaps", "q"])
        for cap in range(1, 8):
            case = {**full(16), "cap": cap, "demand": [[16, 16]] * 7}
            r = inspect(check_input(case), optimise(case))
            require((r["filled"], r["q"]) == (16 * cap, 16 * cap ** 2), "capacity")
            out.writerow([16, cap, 224, r["filled"], r["gaps"], r["q"]])
    print("12 invalid inputs rejected before export. All seven cap checks passed.")


if __name__ == "__main__":
    demo(Path(sys.argv[1] if len(sys.argv) > 1 else "out-demo"))
