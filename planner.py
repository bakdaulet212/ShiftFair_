import json
import re

DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            name = "availability." + key if re.fullmatch(r"V[0-9]{2}", key) else key
            raise ValueError(f"{name}: duplicate key")
        result[key] = value
    return result


def check_input(case):
    fields = {"cap", "demand", "availability"}
    if type(case) is not dict:
        raise ValueError("request: expected a JSON object")
    if fields - set(case):
        raise ValueError(f"{min(fields - set(case))}: required field missing")
    if set(case) - fields:
        raise ValueError(f"{min(set(case) - fields)}: unexpected field")
    if type(case["cap"]) is not int or not 1 <= case["cap"] <= 7:
        raise ValueError("cap: expected an integer from 1 to 7")

    demand = case["demand"]
    if type(demand) is not list or len(demand) != 7:
        raise ValueError("demand: expected seven days, Mon to Sun")
    for day, row in zip(DAYS, demand):
        if type(row) is not list or len(row) != 2:
            raise ValueError(f"demand.{day}: expected [M, A]")
        for block, count in zip("MA", row):
            if type(count) is not int or not 0 <= count <= 16:
                raise ValueError(f"demand.{day}.{block}: expected an integer from 0 to 16")

    people = case["availability"]
    if type(people) is not dict or not 1 <= len(people) <= 16:
        raise ValueError("availability: expected 1 to 16 volunteers")
    for pid, week in people.items():
        if not isinstance(pid, str) or not re.fullmatch(r"V(0[1-9]|[1-9][0-9])", pid):
            raise ValueError(f"availability.{pid}: expected an ID from V01 to V99")
        if type(week) is not str or len(week) != 7:
            raise ValueError(f"availability.{pid}: expected seven codes, Mon to Sun")
        for day, code in zip(DAYS, week):
            if code not in "MAB-":
                raise ValueError(f"availability.{pid}.{day}: expected M, A, B or -")
    return case


def parse(text):
    return check_input(json.loads(text, object_pairs_hook=unique))


def greedy(case):
    people = case["availability"]
    loads = dict.fromkeys(people, 0)
    result = []
    for day, needs in enumerate(case["demand"]):
        used = set()
        for block, n in zip("MA", needs):
            for _ in range(n):
                options = [
                    p
                    for p in people
                    if p not in used
                    and loads[p] < case["cap"]
                    and people[p][day] in (block, "B")
                ]
                if not options:
                    break
                p = min(options, key=lambda v: (loads[v], v))
                loads[p] += 1
                used.add(p)
                result.append((day, block, p))
    return result


class Network:
    def __init__(self):
        self.edges = {}

    def arc(self, u, v, capacity, cost=0):
        a, b = self.edges.setdefault(u, []), self.edges.setdefault(v, [])
        forward = [v, capacity, cost, len(b)]
        a.append(forward)
        b.append([u, 0, -cost, len(a) - 1])
        return forward

    def augment(self):
        dist, parent = {"start": 0}, {}
        for _ in range(len(self.edges) - 1):
            changed = False
            for u, edges in self.edges.items():
                if u not in dist:
                    continue
                for edge in edges:
                    v, capacity, cost, _ = edge
                    if capacity and dist[u] + cost < dist.get(v, float("inf")):
                        dist[v] = dist[u] + cost
                        parent[v] = (u, edge)
                        changed = True
            if not changed:
                break
        if "end" not in parent:
            return False
        v = "end"
        while v != "start":
            u, edge = parent[v]
            edge[1] -= 1
            self.edges[v][edge[3]][1] += 1
            v = u
        return True


def optimise(case):
    net, links = Network(), []
    for p, week in sorted(case["availability"].items()):
        for k in range(1, case["cap"] + 1):
            net.arc("start", p, 1, 2 * k - 1)
        for d, code in enumerate(week):
            if code == "-":
                continue
            net.arc(p, (p, d), 1)
            for b in "MA":
                if code in (b, "B"):
                    links.append(((d, b, p), net.arc((p, d), (d, b), 1)))
    for d, needs in enumerate(case["demand"]):
        for b, n in zip("MA", needs):
            net.arc((d, b), "end", n)
    while net.augment():
        pass
    return sorted(
        (assignment for assignment, arc in links if arc[1] == 0),
        key=lambda a: (a[0], a[1] == "A", a[2]),
    )
