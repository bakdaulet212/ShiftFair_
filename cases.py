from itertools import product
from random import Random

DEMAND = [[3, 2] for _ in range(4)] + [[4, 2] for _ in range(3)]


def full(n=8):
    return {
        "cap": 5,
        "demand": [d[:] for d in DEMAND],
        "availability": {f"V{i + 1:02}": "BBBBBBB" for i in range(n)},
    }


def trap():
    return {
        "cap": 1,
        "demand": [[1, 1]] + [[0, 0] for _ in range(6)],
        "availability": {"V01": "B------", "V02": "M------"},
    }


def paired(seed):
    rng = Random(seed)
    case = full(8 + seed % 3)

    def draw():
        x = rng.random()
        return "-" if x < 0.1 else "M" if x < 0.3 else "A" if x < 0.5 else "B"

    for person in case["availability"]:
        case["availability"][person] = "".join(draw() for _ in range(7))
    return case


def tiny():
    for a, b, c, d in product("-MAB", repeat=4):
        yield {
            "cap": 2,
            "demand": [[1, 1], [1, 1]] + [[0, 0] for _ in range(5)],
            "availability": {"V01": a + b + "-----", "V02": c + d + "-----"},
        }
