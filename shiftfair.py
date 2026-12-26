import argparse
import csv
import json
import sys
from pathlib import Path

from audit import inspect
from planner import DAYS, greedy, optimise, parse


def export(folder, report):
    folder.mkdir()
    with (folder / "roster.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["day", "block", "need", "assigned", "gap"])
        for s in report["blocks"]:
            writer.writerow(
                [DAYS[s["day"] - 1], s["block"], s["need"], " ".join(s["assigned"]), s["gap"]]
            )
    (folder / "summary.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def main():
    cli = argparse.ArgumentParser(description="Plan one volunteer week with M and A blocks.")
    cli.add_argument("input", type=Path)
    cli.add_argument(
        "--out", type=Path, help="create a NEW folder with roster.csv and summary.json"
    )
    cli.add_argument("--baseline", action="store_true", help="use the greedy comparison rule")
    args = cli.parse_args()
    try:
        case = parse(args.input.read_text(encoding="utf-8"))
        rows = (greedy if args.baseline else optimise)(case)
        report = inspect(case, rows)
        if args.out:
            export(args.out, report)
    except (ValueError, OSError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 2
    total = report["filled"] + report["gaps"]
    print(
        f"{report['status']}  filled={report['filled']}/{total}  gaps={report['gaps']}  Q={report['q']}"
    )
    print("Loads:", "  ".join(f"{p}={n}" for p, n in report["loads"].items()))
    for s in report["blocks"]:
        if s["need"]:
            names = " ".join(s["assigned"]) or "(none)"
            gap = f"  OPEN={s['gap']}" if s["gap"] else ""
            print(f"{DAYS[s['day'] - 1]} {s['block']}  {names}{gap}")
    return 1 if report["gaps"] else 0


if __name__ == "__main__":
    sys.exit(main())
