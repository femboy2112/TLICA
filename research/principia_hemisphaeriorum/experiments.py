"""Finite allocation experiment. Exact synthetic schedules, standard library only."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import json
from math import prod


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


SIGNS = (-1, 1)
# c, release, punctuality, task, role, incentive, all sign-coded
CELLS = tuple(product(SIGNS, repeat=6))
TICKS = 8
# Incoming neighbours. A row with no peers uses a zero signal.
PANELS = {
    "cycle": (1, ((4,), (0,), (1,), (2,), (3,))),
    "branch": (-1, ((), (0,), (0,), (1,), (1, 2), (2,), (3, 4, 5))),
    "islands": (-1, ((3,), (0, 3), (1,), (1, 2), (5,), (4,), (7,), (6,))),
}
BLIND = ("ordinary", "confidence", "team", "motivated", "role_copy",
         "values", "pay", "continuum")
POLICIES = ("paired", "value_history", "no_trace", "no_transport") + BLIND


def packet(a, b, order, key):
    """Local signed records, duplicate, row join and convention."""
    return {"A": [a, -a], "B": [b, -b], "B_copy": [b, -b],
            "join": [0, 1] if order == 1 else [1, 0], "key": key}


def transport(board):
    return sum(x * board["key"] * board["B"][j]
               for x, j in zip(board["A"], board["join"])) // 2


def sources():
    # Exhaustive mask audit separate from the representative trajectory masks.
    names = ("A", "B", "join", "key")
    fibers = defaultdict(lambda: defaultdict(Counter))
    wrong = Counter()
    for mask in product(SIGNS, repeat=4):
        board = packet(*mask)
        c = prod(mask)
        require(transport(board) == c, mask)
        wrong["identity_join"] += transport(dict(board, join=[0, 1])) != c
        wrong["ignore_key"] += transport(dict(board, key=1)) != c
        for size in range(5):
            for cols in combinations(names, size):
                key = tuple(str(board[k]) for k in cols)
                fibers["+".join(cols) or "empty"][key][c] += 1
    out = {}
    for subset, entries in fibers.items():
        correct = sum(max(counts.values()) for counts in entries.values())
        require(correct == (16 if len(entries) == 16 else 8), subset)
        out[subset] = correct
    require(len(out) == 16 and list(out.values()).count(16) == 1, out)
    require(len(out) == 16 and wrong == {"identity_join": 8, "ignore_key": 8}, wrong)
    # Two rival worlds differing only at B are still split by its renamed copy.
    require(len({tuple(packet(1, b, 1, 1)["B_copy"]) for b in SIGNS}) == 2, "duplicate")
    return {"best_correct_of_16": out, "mutant_errors": dict(wrong)}


def mean(xs):
    xs = list(xs)
    return sum(xs, Q()) / len(xs) if xs else Q()


def trace(policy, graph, factors, board):
    _, j, d, task, role, pay = factors
    n = len(graph)
    m = [Q((i * 3) % 5 - 2, 8) if i else Q() for i in range(n)]
    start = m[:]
    g = m[:]
    values = [(x, -x) for x in m]
    relation = transport(dict(board, key=1) if policy == "no_transport" else board)
    history = []
    for tick in range(TICKS):
        r = role if tick < 2 else -role
        z = pay if tick < 3 else -pay
        t = task if tick < 4 else -task
        new = []
        for i, incoming in enumerate(graph):
            x = m[i]
            local = (-1)**i * r
            peer = mean(m[k] for k in incoming)
            signal = int(i == tick == 0 and j == d == 1)
            delta = signal * relation * t
            common = 2*x + g[i] + peer + local + z + t
            if policy in ("paired", "no_transport"):
                y = (common + 4*delta) / 12
            elif policy == "value_history":
                # Independent raw sign computation, full convolution and
                # quadratic optimum in p(S), with no use of stored g.
                need = board["A"][0]*board["B"][0]*board["key"]
                if board["join"][0]:
                    need *= -1
                h = Q(3, 4)**tick * start[i]
                for s, row in enumerate(([start] + history)[:tick]):
                    h += Q(3, 4)**(tick-s-1) * row[i] / 4
                quote = sum((m[k] / len(incoming) for k in incoming), Q())
                bias = x/6 + (h + quote + local + z + t)/12
                premium = Q()
                if tick == 0 and not i and min(j, d) > 0:
                    premium = Q(task * need, 3)
                p = (1 + bias + premium)/2
                y = p - (1-p)
            elif policy == "no_trace":
                y = (3*x + peer + local + z + t + 4*delta) / 12
            elif policy == "ordinary":
                y = common / 12
            elif policy == "confidence":
                nearby = [m[k] for k in incoming if abs(m[k]-x) <= Q(1, 4)]
                y = (common-peer+(mean(nearby) if nearby else x))/12
            elif policy == "team":
                group = mean(m[k] for k in incoming if (k-i) % 2 == 0)
                y = (common-peer+group+(-1)**i)/12
            elif policy == "motivated":
                y = (common - t + (t if x*t >= 0 else Q(t, 4)))/12
            elif policy == "role_copy":
                # Copy the best publicly rewarded neighbour or self.
                exemplar = max((i, *incoming), key=lambda k: z*m[k])
                y = (common-peer+m[exemplar]+2*local)/12
            elif policy == "values":
                u, v = values[i]
                u, v = (u + local + z)/3, (v + peer + t)/3
                values[i] = (u, v)
                y = (u + v)/2
            elif policy == "pay":
                y = Q(z, 2)
            elif policy == "continuum":
                y = (3*start[i] + local + z + t)/6
            else:
                raise ValueError(policy)
            require(-1 < y < 1, (policy, tick, i))
            new.append(y)
        history.append(new)
        if policy not in ("value_history", "no_trace", "values", "pay", "continuum"):
            g = [(3*h + x)/4 for h, x in zip(g, m)]
        m = new
    return history


def coefficient(rows):
    """All six factors required, including crossed role and incentive."""
    if set(rows) != set(CELLS):
        raise ValueError("incomplete factorial")
    return mean(prod(k[:4])*row[0][0] for k, row in rows.items())


def distances(graph):
    reached = {0: 0}
    for step in range(1, len(graph)):
        for i, incoming in enumerate(graph):
            if i not in reached and any(reached.get(k) == step-1 for k in incoming):
                reached[i] = step
    return [reached.get(i) for i in range(len(graph))]


def recover(plus, minus):
    """Identify a hidden first-order memory from a pulse at a source node."""
    response = [x[0]-y[0] for x, y in zip(plus, minus)]
    f = [v / response[0] for v in response]
    a = f[1]
    q = f[2] - a*a
    if q == 0:
        return None
    retention = (f[3] - a**3) / q - 2*a
    if not 0 <= retention < 1:
        raise ValueError("inadmissible retention")
    require(all(z == (a+retention)*y + (q-a*retention)*x
                for x, y, z in zip(f[2:], f[3:], f[4:])), "tail recurrence")
    return a, q/(1-retention), retention


def panel(name, raw=False):
    key, graph = PANELS[name]
    rows = {model: {} for model in POLICIES}
    digest = sha256()
    for cell in CELLS:
        c = cell[0]
        # Canonical representative. Conditioning on c leaves eight possible masks.
        board = packet(1, -1, -key*c, key)
        values = {}
        for policy in POLICIES:
            values[policy] = rows[policy][cell] = trace(policy, graph, cell, board)
        record = {"panel": name, "incoming": graph, "factors": cell,
                  "raw": board, "aligned": transport(board), "m": values}
        line = json.dumps(record, default=str, separators=(",", ":"), sort_keys=True)
        digest.update((line+"\n").encode("ascii"))
        if raw:
            print(line)
    # Change the native code at fixed pairing by flipping B and the key.
    # A raw implementation must now swap sign.
    revised = {}
    for cell in CELLS:
        board = packet(1, 1, -key * cell[0], -key)
        require(trace("paired", graph, cell, board) == rows["paired"][cell], "recoding")
        revised[cell] = trace("no_transport", graph, cell, board)
    require(coefficient(revised) == Q(-key, 12), "uncorrected")
    try:
        coefficient({key: rows["paired"][key] for key in CELLS[1:]})
    except ValueError:
        pass
    else:
        raise AssertionError("missing-cell mutant")
    effects = {k: coefficient(v) for k, v in rows.items()}
    for model in POLICIES:
        expected = Q(0) if model in BLIND else Q(key if model == "no_transport" else 1, 12)
        require(effects[model] == expected, (name, model))
    paired = rows["paired"]
    require(paired == rows["value_history"], "history rival")
    arrival = [None if d is None else d+1 for d in distances(graph)]
    for cell in CELLS:
        c, j, d, task, role, pay = cell
        series = paired[cell]
        short = rows["no_trace"][cell]
        require(series[0] == short[0], "first step")
        if c == -1:
            other = paired[(1, j, d, task, role, pay)]
            if j == d == 1:
                require(series[0][0]*task < 0 < other[0][0]*task, "switch")
                times = [next((s+1 for s in range(TICKS) if series[s][i] != other[s][i]),
                              None) for i in range(len(graph))]
                require(times == arrival, times)
                short_plus = rows["no_trace"][(1, j, d, task, role, pay)]
                diff = (short_plus[1][0]-short[1][0]) - (other[1][0]-series[1][0])
                require(diff == Q(task, 18), "matched replay")
                if not graph[0]:
                    require(recover(other, series) == (Q(1, 6), Q(1, 12), Q(3, 4)),
                            "source pulse")
                    require(recover(short_plus, short) is None, "no-trace control")
            else:
                require(series == other, "absent or late")
    # Group by exact equality of predictions, no rounding or digest comparison.
    def classify(first):
        classes = defaultdict(list)
        for policy, table in rows.items():
            signature = tuple(tuple(v) for k in CELLS for v in table[k][:first])
            classes[signature].append(policy)
        return {"ties": [x for x in classes.values() if len(x) > 1],
                "pairs_left": sum(len(x)*(len(x)-1)//2 for x in classes.values())}
    return {"cells": len(CELLS), "policies": len(POLICIES), "actors": len(graph),
            "arrival": arrival, "recoded_mutant": str(coefficient(revised)),
            "coefficient": {k: str(v) for k, v in effects.items()},
            "first": classify(1), "all": classify(TICKS), "raw_sha256": digest.hexdigest()}


def receipt():
    return {"mask_audit": sources(), "panels": {name: panel(name) for name in PANELS}}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--raw", action="store_true", help="emit exact JSON lines")
    parser.add_argument("--panel", choices=PANELS)
    args = parser.parse_args()
    selected = (args.panel,) if args.panel else PANELS
    output = {name: panel(name, args.raw) for name in selected}
    if not args.raw:
        print(json.dumps({"mask_audit": sources(), "panels": output}, indent=2, sort_keys=True))
