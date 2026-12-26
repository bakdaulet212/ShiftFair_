import csv
import json
import platform
import sys
from pathlib import Path
from time import perf_counter_ns

from audit import inspect, oracle
from cases import full, paired, tiny, trap
from planner import check_input, greedy, optimise


def save(folder, name, data):
    (folder / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def evaluate(folder):
    folder.mkdir()
    cases = [check_input(paired(s)) for s in range(60)]
    save(folder, "inputs.json", cases)
    methods = {"B0": greedy, "B1": optimise}
    for solver in methods.values():
        solver(full())
    demo = [inspect(c, optimise(c)) for c in [full(), full(7), trap()]]
    named = [(r["filled"], r["q"]) for r in demo]
    hits = 0
    for case in tiny():
        result = inspect(case, optimise(case))
        hits += (result["filled"], result["q"]) == oracle(case)
    originals = {}
    stats = {}
    p95s = {"B0": [], "B1": []}
    mismatches = 0
    with (folder / "observations.csv").open("w", newline="") as stream:
        log = csv.writer(stream)
        log.writerow(["round", "seed", "arm", "n", "filled", "gaps", "q", "spread", "ns"])
        for rnd in range(3):
            timings = {"B0": [], "B1": []}
            for seed, case in enumerate(cases):
                order = ["B0", "B1"] if (rnd + seed) % 2 == 0 else ["B1", "B0"]
                for arm in order:
                    solve = methods[arm]
                    start = perf_counter_ns()
                    rows = solve(case)
                    elapsed = perf_counter_ns() - start
                    timings[arm].append(elapsed)
                    result = inspect(case, rows)
                    key = (seed, arm)
                    if not rnd:
                        originals[key] = rows
                        stats[key] = result
                    mismatches += rows != originals[key]
                    log.writerow(
                        [
                            rnd + 1,
                            seed,
                            arm,
                            len(case["availability"]),
                            result["filled"],
                            result["gaps"],
                            result["q"],
                            result["spread"],
                            elapsed,
                        ]
                    )
            for arm in methods:
                p95s[arm].append(round(sorted(timings[arm])[56] / 1e6, 6))
    pairs = [(stats[s, "B0"], stats[s, "B1"]) for s in range(60)]
    ties = [(x, y) for x, y in pairs if x["filled"] == y["filled"]]
    worse = sum(y["filled"] < x["filled"] for x, y in pairs)
    equal_q = sum(y["q"] == x["q"] for x, y in ties)
    worse_q = sum(y["q"] > x["q"] for x, y in ties)
    wins = 60 - len(ties) - worse
    summary = {
        "python": platform.python_version(),
        "os": platform.system(),
        "machine": platform.machine(),
        "named": named,
        "oracle_matches": hits,
        "checked_runs": 360,
        "hard_errors": 0,
        "replay_mismatches": mismatches,
        "p95_ms": p95s,
        "coverage_total": 60 * 38,
        "covered": [sum(pair[i]["filled"] for pair in pairs) for i in [0, 1]],
        "wins": wins,
        "ties": len(ties),
        "losses": worse,
        "q_on_ties": [sum(pair[i]["q"] for pair in ties) for i in [0, 1]],
        "lower_q": len(ties) - equal_q - worse_q,
        "equal_q": equal_q,
        "higher_q": worse_q,
    }
    summary["pass"] = (
        named == [(38, 182), (35, 175), (2, 2)]
        and len(greedy(trap())) == 1
        and hits == 256
        and not (mismatches or worse or worse_q)
        and wins > 0
        and max(p95s["B1"]) <= 500
    )
    save(folder, "summary.json", summary)
    print(json.dumps(summary, indent=2))
    return 0 if summary["pass"] else 1


if __name__ == "__main__":
    sys.exit(evaluate(Path(sys.argv[1] if len(sys.argv) > 1 else "out-evaluation")))
