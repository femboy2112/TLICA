"""Exact scalar coordination checks. Python 3.9+, no external dependencies.

Input edges (x, y, d) require a(x) + b(y, message(x)) close to d.
Only integer demands are used here. All simple cycles up to ten edges have
even lengths dividing SCALE, so the rational threshold is an integer on this
grid. The independent constraint solve checks that value and the step below.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json


SCALE = 120


def require(ok, context):
    if not ok:
        raise AssertionError(context)


def partitions(n, prefix=(0,)):
    """Every deterministic code up to permutation of message names."""
    if len(prefix) == n:
        yield prefix
        return
    for token in range(max(prefix) + 2):
        yield from partitions(n, prefix + (token,))


@lru_cache(maxsize=600)
def simple_cycles(n, incidence):
    # Enumerate by edge ID, including distinct parallel edges. Start at the
    # smallest vertex on the cycle and use the smaller incident edge first.
    graph = [[] for _ in range(2 * n)]
    for e, (x, y) in enumerate(incidence):
        graph[x].append((e, n + y))
        graph[n + y].append((e, x))
    cycles = []

    def walk(root, current, path, seen):
        for eid, dest in graph[current]:
            if dest == root and path and eid > path[0]:
                ids = path + (eid,)
                length = len(ids)
                require(length % 2 == 0 and SCALE % length == 0, length)
                rows = tuple(i for i in range(n) if i in seen)
                cycles.append((rows, ids[::2], ids[1::2], SCALE // length))
            elif dest > root and dest not in seen:
                walk(root, dest, path + (eid,), seen | {dest})

    for x in range(n):
        walk(x, x, (), {x})
    return tuple(cycles)


def obstructions(n, edges):
    # Each active cycle forbids its row set from being monochromatic below
    # that cycle's threshold. Keep the most restrictive cycle per row set.
    incidence = tuple((x, y) for x, y, _ in edges)
    d = [v for _, _, v in edges]
    costs = {}
    for rows, positive, negative, scale in simple_cycles(n, incidence):
        gap = sum(d[i] for i in positive) - sum(d[i] for i in negative)
        costs[rows] = max(costs.get(rows, 0), abs(gap) * scale)
    return costs


def feasible(edges, code, error, bounds=None):
    """Independent split graph. Vertex potentials are a and minus b."""
    require(error >= 0, error)
    n = len(code)
    # B can respond to y and the message, never to the hidden x itself.
    right = {}
    arcs = []
    for x, y, d in edges:
        v = right.setdefault((y, code[x]), n + len(right))
        arcs.append((v, x, SCALE * d + error))
        arcs.append((x, v, error - SCALE * d))
    count = n + len(right)
    if bounds is not None:
        # Use a reference vertex to enforce the same integer interval on a,b.
        lo, hi = bounds
        require(lo <= hi, bounds)
        for i in range(count):
            lower, upper = (lo, hi) if i < n else (-hi, -lo)
            arcs.extend(((count, i, SCALE * upper), (i, count, -SCALE * lower)))
        count += 1
    # Zero initialization is a super-source reaching every component.
    dist = [0] * count
    for _ in range(count):
        changed = False
        for u, v, limit in arcs:
            if dist[v] > dist[u] + limit:
                dist[v] = dist[u] + limit
                changed = True
        if not changed:
            break
    else:
        return False  # improvement on pass |V| certifies a negative cycle

    # Reconstruct and inspect the actual local tables, independent of the arcs.
    origin = dist[-1] if bounds is not None else 0
    a = [p - origin for p in dist[:n]]
    b = {pair: origin - dist[i] for pair, i in right.items()}
    require(all(abs(a[x] + b[y, code[x]] - SCALE * d) <= error
                for x, y, d in edges), ("realization", code, error, edges))
    if bounds is not None:
        require(all(SCALE * lo <= v <= SCALE * hi for v in a + list(b.values())),
                ("bounds", a, b, bounds))
    return True


def audit(n, edges, counts):
    """Check each hypergraph coloring cost against the full split constraints."""
    costs = obstructions(n, edges)
    best = [None] * n
    by_code = {}
    for code in partitions(n):
        threshold = max((cost for rows, cost in costs.items()
                         if all(code[x] == code[rows[0]] for x in rows)), default=0)
        require(feasible(edges, code, threshold), ("upper", edges, code, threshold))
        counts["partitions"] += 1
        if threshold:
            require(not feasible(edges, code, threshold - 1),
                    ("lower", edges, code, threshold))
            counts["rejections_below"] += 1
        by_code[code] = threshold
        for i in range(max(code), n):
            if best[i] is None or threshold < best[i]:
                best[i] = threshold
    counts["graphs"] += 1
    return best, by_code


def as_ratios(values):
    return [str(Fraction(v, SCALE)) for v in values]


def binary_sweep():
    counts = Counter()
    need, single = Counter(), Counter()
    for values in product((None, 0, 1), repeat=9):
        edges = tuple((i // 3, i % 3, d) for i, d in enumerate(values) if d is not None)
        best, _ = audit(3, edges, counts)
        need[best.index(0) + 1] += 1
        single[str(Fraction(best[0], SCALE))] += 1
    require(counts["graphs"] == 3**9 and counts["partitions"] == 5 * 3**9, counts)
    return dict(counts, minimum_symbols_for_zero=dict(need),
                one_symbol_error_histogram=dict(single))


def staircase():
    counts, curves = Counter(), {}
    for n in range(2, 6):
        edges = [(i, j, int(i <= j)) for i in range(n) for j in range(n)]
        best, by_code = audit(n, edges, counts)
        for code, error in by_code.items():
            largest = max(Counter(code).values())
            require(2 * largest * error == SCALE * (largest - 1), (n, code, error))
        for m, error in enumerate(best, 1):
            s = (n + m - 1) // m
            require(2 * s * error == SCALE * (s - 1), (n, m, error))
        rectangle = max(v for rows, v in obstructions(n, edges).items() if len(rows) == 2)
        require(4 * rectangle == SCALE and n * best[0] == (2 * n - 2) * rectangle,
                ("rectangle gap", n, best))
        curves[n] = as_ratios(best)
    return dict(counts, minimum_error_by_alphabet=curves)


def hostile():
    counts = Counter()
    # Rows A,B,C, columns AB,BC,CA. Only (A,AB) has demand one.
    ring = [(0, 0, 1), (1, 0, 0), (1, 1, 0), (2, 1, 0), (2, 2, 0), (0, 2, 0)]
    best, codes = audit(3, ring, counts)
    require(best == [SCALE // 6, 0, 0] and
            all((v == 0) == (max(k) > 0) for k, v in codes.items()), codes)
    for row in range(3):
        sub = [e for e in ring if e[0] != row]
        require(feasible(sub, (0, 0, 0), 0), ("row pair", row))
    for i in range(len(ring)):
        require(feasible(ring[:i] + ring[i+1:], (0, 0, 0), 0), ("delete edge", i))
    conflict, _ = audit(3, ring + [(0, 0, -2)], counts)
    require(conflict == [3 * SCALE // 2] * 3, conflict)
    copy, _ = audit(3, ring + [ring[0]], counts)
    require(copy == best, "identical duplicate")
    # Without bounds a one-edge forest always fits. The reference-vertex test
    # finds the exact clipped optimum for a,b in [0,1], including negative d.
    bounded = {}
    for d in (-3, 0, 1, 2, 3):
        edges = [(0, 0, d)]
        error = SCALE * max(-d, d - 2, 0)
        require(feasible(edges, (0,), 0), ("forest", d))
        require(feasible(edges, (0,), error, (0, 1)), ("clipped", d))
        if error:
            require(not feasible(edges, (0,), error - 1, (0, 1)), ("clip lower", d))
        bounded[d] = str(Fraction(error, SCALE))
    return dict(counts, triangle=as_ratios(best), pair_controls=3, deletion_controls=6,
                parallel_conflict=as_ratios(conflict), duplicate=as_ratios(copy),
                bounded_single_edge=bounded)


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "binary": binary_sweep(),
                      "staircase": staircase(), "hostile": hostile()},
                     sort_keys=True))
