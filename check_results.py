import csv
import json
import sys
from collections import Counter
from pathlib import Path

from audit import inspect
from cases import paired
from planner import greedy, optimise


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(folder):
    inputs = json.loads((folder / "inputs.json").read_text(encoding="utf-8"))
    summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    require(inputs == [paired(seed) for seed in range(60)], "unexpected fixture")
    with (folder / "observations.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    seen = Counter((int(r["round"]), int(r["seed"]), r["arm"]) for r in rows)
    expected = Counter((i, s, a) for i in [1, 2, 3] for s in range(60) for a in ["B0", "B1"])
    require(seen == expected, "missing or repeated observation")
    stats = {}
    for seed, case in enumerate(inputs):
        for arm, policy in [("B0", greedy), ("B1", optimise)]:
            stats[seed, arm] = inspect(case, policy(case))
    for r in rows:
        seed = int(r["seed"])
        require(len(inputs[seed]["availability"]) == int(r["n"]), "size mismatch")
        for k in ["filled", "gaps", "q", "spread"]:
            require(stats[seed, r["arm"]][k] == int(r[k]), "result mismatch")
        require(int(r["ns"]) > 0, "invalid duration")
    for arm in ["B0", "B1"]:
        for i in [1, 2, 3]:
            times = sorted(
                int(r["ns"]) for r in rows if r["arm"] == arm and int(r["round"]) == i
            )
            require(round(times[56] / 1e6, 6) == summary["p95_ms"][arm][i - 1], "p95 mismatch")
    total = [sum(stats[s, arm]["filled"] for s in range(60)) for arm in ["B0", "B1"]]
    require(total == summary["covered"], "coverage mismatch")
    tie_ids = [s for s in range(60) if stats[s, "B0"]["filled"] == stats[s, "B1"]["filled"]]
    require(len(tie_ids) == summary["ties"], "tie count mismatch")
    require(
        [sum(stats[s, a]["q"] for s in tie_ids) for a in ["B0", "B1"]] == summary["q_on_ties"],
        "load score mismatch",
    )
    wins = sum(stats[s, "B1"]["filled"] > stats[s, "B0"]["filled"] for s in range(60))
    lower = sum(stats[s, "B1"]["q"] < stats[s, "B0"]["q"] for s in tie_ids)
    equal = sum(stats[s, "B1"]["q"] == stats[s, "B0"]["q"] for s in tie_ids)
    expected_totals = {
        "wins": wins,
        "losses": 60 - wins - len(tie_ids),
        "lower_q": lower,
        "equal_q": equal,
        "higher_q": len(tie_ids) - lower - equal,
        "checked_runs": len(rows),
        "coverage_total": sum(sum(pair) for case in inputs for pair in case["demand"]),
    }
    for field, value in expected_totals.items():
        require(summary[field] == value, f"{field} mismatch")
    print("Verified 60 inputs, 360 rows, 6 percentiles and paired totals:", total)


if __name__ == "__main__":
    verify(Path(sys.argv[1] if len(sys.argv) > 1 else "evidence/run"))
