"""Exact cross-check of the information deadlines for V6. Python 3.9+, stdlib.

Each tick supplies a tuple of actuator columns. Labels index the entire retained
journal. Independent routes use projections, integer ranks, and a weighted
packet controller. No data or code imports from the other witnesses.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def refines(fine, coarse):
    return all(fine[i] != fine[j] or coarse[i] == coarse[j]
               for i, j in combinations(range(len(fine)), 2))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def residual(v, basis):
    """Project onto the orthogonal complement of an orthogonal column basis."""
    for b in basis:
        scale = Q(dot(v, b), dot(b, b))
        v = tuple(x - scale * y for x, y in zip(v, b))
    return v


@lru_cache(None)
def flags(gates, target):
    # Before inserting the current gate the basis spans the *strict* future.
    basis, labels = [], []
    for layer in reversed(gates):
        labels.append(tuple(residual(d, basis) for d in target))
        for column in layer:
            b = residual(column, basis)
            if any(b):
                basis.append(b)
    initial = all(not any(residual(d, basis)) for d in target)
    labels.reverse()
    check(all(refines(b, a) for a, b in zip(labels, labels[1:])), labels)
    return initial, tuple(labels)


def integer_rank(rows):
    """Fraction-free elimination. Every pivot step preserves rational row rank."""
    basis = {}
    for row in rows:
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in basis:
                basis[j] = row
                break
            b = basis[j]
            row = [b[j] * x - row[j] * y for x, y in zip(row, b)]
    return len(basis)


def global_ranks(gates, journal, target):
    # Columns are controls tied across a history cell. No projections or prices.
    nodes = [(t, y, b) for t, layer in enumerate(gates)
             for y in sorted(set(journal[t])) for b in layer]
    rows = [[b[k] if journal[t][i] == y else 0 for t, y, b in nodes] + [v]
            for i, d in enumerate(target) for k, v in enumerate(d)]
    return integer_rank(r[:-1] for r in rows), integer_rank(rows)


@lru_cache(None)
def linear_solution(matrix, rhs):
    """Rational Gramian solve. Free multiplier coordinates can be zero."""
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    n = len(rhs)
    pivots = []
    for j in range(n):
        h = len(pivots)
        k = next((i for i in range(h, n) if rows[i][j]), None)
        if k is None:
            continue
        rows[h], rows[k] = rows[k], rows[h]
        rows[h] = [x / rows[h][j] for x in rows[h]]
        for i in range(n):
            if i != h and rows[i][j]:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[h])]
        pivots.append(j)
    if any(row[-1] for row in rows[len(pivots):]):
        return None
    sol = [Q(0)] * n
    for i, j in enumerate(pivots):
        sol[j] = rows[i][-1]
    return tuple(sol)


@lru_cache(None)
def gramians(gates, n):
    # Distinct positive diagonal prices for different ticks and input channels.
    return tuple(tuple(tuple(sum((Q(b[i] * b[j], t + a + 1)
                                  for t in range(s, len(gates))
                                  for a, b in enumerate(gates[t])), Q(0))
                             for j in range(n)) for i in range(n))
                 for s in range(len(gates)))


@lru_cache(None)
def means(target, cells, masses):
    result = []
    for label in cells:
        indices = [i for i, y in enumerate(cells) if y == label]
        total = sum(masses[i] for i in indices)
        result.append(tuple(Q(sum(masses[i] * target[i][k] for i in indices), total)
                            for k in range(len(target[0]))))
    return tuple(result)


def packet_controller(gates, journal, target, masses):
    """Build V6 controls and check their realized endpoints and packet price."""
    n = len(target[0])
    worlds = range(len(target))
    if means(target, journal[-1], masses) != target:
        return None
    zero = (Q(0),) * n
    previous = [zero] * len(target)
    multipliers = [zero] * len(target)
    reached = [[Q(0)] * n for _ in worlds]
    predicted = actual = Q(0)
    for t, gram in enumerate(gramians(gates, n)):
        now = means(target, journal[t], masses)
        controls = []
        for w in worlds:
            delta = tuple(x - y for x, y in zip(now[w], previous[w]))
            q = linear_solution(gram, delta)
            if q is None:
                return None
            predicted += masses[w] * dot(q, delta)
            multipliers[w] = tuple(x + y for x, y in zip(multipliers[w], q))
            u = []
            for a, b in enumerate(gates[t]):
                price = t + a + 1
                v = dot(multipliers[w], b) / price
                u.append(v)
                actual += masses[w] * price * v * v
                for j in range(n):
                    reached[w][j] += b[j] * v
            controls.append(tuple(u))
        check(refines(journal[t], controls), ("hidden control", t, controls))
        previous = now
    check(tuple(map(tuple, reached)) == target, ("endpoint", reached, target))
    check(predicted == actual, ("price", predicted, actual))
    return actual / (2 * sum(masses))


def compare(gates, journal, target, masses):
    check(all(m > 0 for m in masses), masses)
    check(all(refines(b, a) for a, b in zip(journal, journal[1:])), journal)
    initial, wanted = flags(gates, target)
    misses = [t for t, h in enumerate(wanted) if not refines(journal[t], h)]
    decision = initial and not misses
    r, augmented = global_ranks(gates, journal, target)
    cost = packet_controller(gates, journal, target, masses)
    check(decision == (r == augmented) == (cost is not None),
          (gates, journal, target, initial, misses, r, augmented, cost))
    return {"initial_range": initial, "missed_ticks": misses,
            "ranks": [r, augmented], "cost": None if cost is None else str(cost),
            "feasible": decision}


def partitions(prefix, size):
    # Restricted growth strings enumerate unlabeled partitions once each.
    if len(prefix) == size:
        yield prefix
        return
    for j in range(max(prefix) + 2):
        yield from partitions(prefix + (j,), size)


def sweep():
    parts = list(partitions((0,), 4))
    trees = [(a, b, c) for a, b, c in product(parts, repeat=3)
             if refines(b, a) and refines(c, b)]
    check(len(parts) == 15, "partition generator")
    o, x, y, z = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    p, q, r = (1, 1, 0), (1, 0, 1), (2, 2, 0)
    systems = {
        "orthogonal": ((x,), (y,), (z,)),
        "oblique": ((x,), (p,), (q,)),
        "redundant": ((z, q), (p, r), (q, q)),
        "rank_two": ((p,), (o,), (q,)),
        "closed_early": ((x, y, z), (o,), (o,)),
        "zero": ((o,), (o,), (o,)),
    }
    targets = ((o, o, o, o), (z, z, z, z), (o, x, y, z), (p, p, r, r),
               (o, p, q, (2, 1, 1)))
    masses = (1, 2, 3, 5)
    counts = {}
    for name, gates in systems.items():
        totals = {"feasible": 0, "range_failure": 0, "journal_failure": 0}
        for target in targets:
            initial, minimal = flags(gates, target)
            # Even full disclosure cannot compensate for an absent actuator.
            if not initial:
                full = tuple(range(4))
                check(not compare(gates, (full,) * 3, target, masses)["feasible"], name)
            else:
                check(compare(gates, minimal, target, masses)["feasible"], name)
            for journal in trees:
                verdict = compare(gates, journal, target, masses)
                if not verdict["initial_range"]:
                    totals["range_failure"] += 1
                elif verdict["feasible"]:
                    totals["feasible"] += 1
                else:
                    totals["journal_failure"] += 1
        counts[name] = totals
    return {"journal_chains": len(trees), "targets": len(targets), "by_system": counts,
            "cases": len(trees) * len(targets) * len(systems),
            "canonical_or_full_replays": len(targets) * len(systems)}


def combined_decoder():
    worlds = list(product(range(2), repeat=3))
    d = tuple((y, c) for y, c, serial in worlds)
    gates = (((1, 0),), ((0, 1),))
    full = tuple(range(len(worlds)))
    answers = {}
    for bits in product(range(2), repeat=3):
        key = "+".join(n for n, included in zip(("R", "c", "serial"), bits)
                       if included) or "none"
        early = tuple(tuple(v for v, included in zip((y ^ c, c, s), bits) if included)
                      for y, c, s in worlds)
        case = compare(gates, (early, full), d, (1,) * len(worlds))
        check(case["feasible"] == bool(bits[0] and bits[1]), (key, case))
        answers[key] = case
    direct = tuple(y for y, c, serial in worlds)
    answers["decoded_y"] = compare(gates, (direct, full), d, (1,) * len(worlds))
    check(answers["decoded_y"]["feasible"], "a sufficient one-bit summary")
    return answers


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "decoder": combined_decoder(), "sweep": sweep()},
                     sort_keys=True))
