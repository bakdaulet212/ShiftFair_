from itertools import product


def inspect(case, rows):
    loads = {p: 0 for p in sorted(case["availability"])}
    used = set()
    slots = {(day, b): [] for day in range(7) for b in "MA"}
    for day, block, p in rows:
        if p not in loads or (day, block) not in slots:
            raise ValueError("unknown volunteer or block")
        if case["availability"][p][day] not in (block, "B"):
            raise ValueError("unavailable volunteer")
        if (day, p) in used:
            raise ValueError("two blocks on one day")
        used.add((day, p))
        loads[p] += 1
        if loads[p] > case["cap"]:
            raise ValueError("weekly cap exceeded")
        slots[day, block].append(p)
    schedule = []
    for (day, b), ids in slots.items():
        need = case["demand"][day][0 if b == "M" else 1]
        if len(ids) > need:
            raise ValueError("excess allocation")
        schedule.append(
            {
                "day": day + 1,
                "block": b,
                "need": need,
                "assigned": sorted(ids),
                "gap": need - len(ids),
            }
        )
    missing = sum(s["gap"] for s in schedule)
    return {
        "status": "SHORT" if missing else "COMPLETE",
        "filled": len(rows),
        "gaps": missing,
        "q": sum(n * n for n in loads.values()),
        "spread": max(loads.values()) - min(loads.values()),
        "loads": loads,
        "blocks": schedule,
    }


def oracle(case):
    names = tuple(case["availability"])
    best = (0, 0)
    for picks in product((None, *names), repeat=4):
        valid = True
        for d in range(2):
            m, a = picks[2 * d : 2 * d + 2]
            if (
                (m and m == a)
                or (m and case["availability"][m][d] not in "MB")
                or (a and case["availability"][a][d] not in "AB")
            ):
                valid = False
                break
        if valid:
            counts = [picks.count(name) for name in names]
            if max(counts) <= case["cap"]:
                best = max(best, (sum(counts), -sum(c * c for c in counts)))
    return best[0], -best[1]
