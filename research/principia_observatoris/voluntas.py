"""Finite certificates for VOLUNTAS. Run with Python 3.9+ and no dependencies."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json


def require(test, context):
    if not test:
        raise AssertionError(context)


def subsets(s):
    return (frozenset(t) for i in range(1, len(s) + 1) for t in combinations(s, i))


@lru_cache(None)
def viable(support, tests):
    """Information-state route. The only report before guessing is an equality bit."""
    if not support:
        raise ValueError("Inconsistent report, no source")
    if not tests:
        return any(all(i == a for i in support) for a in support)
    # Testing outside the support can only waste a test. Allow stopping early.
    return len(support) == 1 or any(
        all(viable(branch, tests - 1) for branch in
            (support & {a}, support - {a}) if branch)
        for a in support
    )


def tree_wins(n, k):
    """Different route: success masks of complete decision trees on all worlds."""
    masks = {1 << a for a in range(n)}
    for _ in range(k):
        masks = {(yes & (1 << i)) | (no & ~(1 << i))
                 for i in range(n) for yes in masks for no in masks}
    return masks


def edit_case(actual=1, perceived=1, budget=1, calibrations=(0,),
              arm="self", exogenous=False, erase=False):
    # Three hidden worlds. Write G, then register a report, then test and guess.
    # Acquired G is persistent. A gain-only change leaves the report constant.
    if arm != "wait" and (actual <= 0 or perceived <= 0 or budget < 1):
        return {"enabled": False}
    g = int(arm == "self" or exogenous)
    cells = {}
    for x, flip in product(range(3), calibrations):
        y = (int(x == 0) ^ flip) if g else 0
        cells.setdefault(0 if erase else y, set()).add(x)
    return {"enabled": True, "G_filter": g, "gain_changed": arm == "gain",
            "remaining": budget - int(arm != "wait"),
            "cells": [sorted(cells[y]) for y in sorted(cells)],
            "wins": all(viable(frozenset(s), 1) for s in cells.values())}


def edit_controls():
    cases = {"self": edit_case(), "wait": edit_case(arm="wait"),
             "gain_only": edit_case(arm="gain"),
             "outside": edit_case(arm="wait", exogenous=True),
             "no_slack": edit_case(actual=0), "no_token": edit_case(budget=0),
             "not_certified": edit_case(perceived=0),
             "erased": edit_case(erase=True),
             "uncalibrated": edit_case(calibrations=(0, 1))}
    for name in ("no_slack", "no_token", "not_certified"):
        require(not cases[name]["enabled"], name)
    for name in ("wait", "gain_only", "uncalibrated", "erased"):
        require(cases[name]["wins"] is False, name)
    require(cases["self"]["wins"] and
            cases["self"]["cells"] == cases["outside"]["cells"], cases)
    # Source omission: the policy for calibration 0 fails when the bit flips.
    def matched(x, flip):
        if (x == 0) ^ flip:
            return 0
        return 1 if x == 1 else 2

    raw = [[matched(x, flip) for x in range(3)] for flip in (0, 1)]
    require(raw == [[0, 1, 2], [2, 0, 0]], raw)
    return {"cases": cases, "guesses_by_calibration": raw}


def coloring_controls():
    # Every nonempty support per raw letter, including overlapping noisy ones.
    worlds = range(3)
    letters = range(3)
    total = wins = 0
    bins = {}
    for k in range(3):
        masks = tree_wins(3, k)
        for table in product(subsets(worlds), repeat=3):
            edges = []
            for group in subsets(letters):
                united = frozenset().union(*(table[i] for i in group))
                if not viable(united, k) and not any(e <= group for e in edges):
                    edges.append(group)
            raw_masks = [sum(1 << j for j in s) for s in table]
            best = 4
            for code in product(letters, repeat=3):
                legal = all(len({code[i] for i in e}) > 1 for e in edges)
                # No minimal-edge or information-state recursion in this route.
                direct = all(any(all(mask & raw_masks[i] == raw_masks[i]
                                     for i in letters if code[i] == y)
                                 for mask in masks) for y in set(code))
                require(legal == direct, (table, k, code, legal, direct))
                total += 1
                wins += direct
                if direct:
                    best = min(best, len(set(code)))
            bins[k, best] = bins.get((k, best), 0) + 1
    return {"evaluations": total, "viable": wins,
            "min_labels_1_2_3_impossible":
                [[bins.get((k, b), 0) for b in range(1, 5)] for k in range(3)]}


def holdouts():
    trials = 0
    for n in (5, 7, 8):
        for k in range(4):
            masks = tree_wins(n, k)
            for s in subsets(range(n)):
                w = sum(1 << i for i in s)
                direct = any(w & t == w for t in masks)
                require(direct == viable(s, k) == (len(s) <= k + 1), (n, k, s))
                trials += 1
    return trials


def countermodels():
    # Exhaust every binary pointwise permutation. The two twisted codes fail.
    allocation_sets = [{(q ^ l, q ^ r) for q in (0, 1)}
                       for l, r in product(range(2), repeat=2)]
    require([a == {(0, 0), (1, 1)} for a in allocation_sets] ==
            [True, False, False, True], allocation_sets)
    # Three worlds. Every pair wins with one test. The triple loses.
    require(all(viable(frozenset(p), 1) for p in combinations(range(3), 2))
            and not viable(frozenset(range(3)), 1), "pairwise mutant")
    # Test 0, silently drop x=2 from the 'no' branch and the mutant wins.
    require(not viable(frozenset((1, 2)), 0) and viable(frozenset((1,)), 0),
            "omitted successor")
    # Four worlds, answer which half. A finer *count* can be worse.
    def task(cells):
        return (sum(len(c) * (len(c) - 1) // 2 for c in cells),
                all(len({i // 2 for i in c}) == 1 for c in cells))

    require(task(((0, 1), (2, 3))) == (2, True)
            and task(((0, 2), (1,), (3,))) == (1, False), "pair score")
    c = ({"L", "U"}, {"L", "V"})
    e = ({"R", "U"}, {"R", "V"})
    both = [a & b for a, b in zip(c, e)]
    require(set.intersection(*c) == {"L"} and set.intersection(*e) == {"R"}
            and both == [{"U"}, {"V"}] and not set.intersection(*both),
            "incompatible policies")
    require(not (c[0] & {"R"}), "even full information fails")


def delay_cases():
    # Centered deviations on one non-core coordinate. Each tick tracks the
    # current target before applying the write, with no terminal write.
    def rollout(alpha, u, v):
        b = g = Q(0)
        for delta in (u, v, Q(0)):
            b += alpha * (g - b)
            g += delta
            require(abs(g) < Q(1, 2) and abs(b) < Q(1, 2), "profile domain")
        return b

    cases = perturbations = 0
    offsets = (Q(-1, 32), Q(0), Q(1, 32))
    for a, p, d0, d1 in product(
            (Q(1, 3), Q(1, 2), Q(3, 4)), (Q(1, 4), Q(1, 2), Q(2, 3)),
            offsets, offsets):
        c = 2 - a
        law = ((p, d0), (1 - p, d1))
        m = sum(w * d for w, d in law)
        variance = sum(w * (d - m) ** 2 for w, d in law)
        u = c * m / (a * (1 + c * c))

        def cost(first):
            value = Q(0)
            for w, d in law:
                x = first(d)
                v = d / a - c * x
                require(rollout(a, x, v) == d, (a, x, v, d))
                value += w * (x ** 2 + v ** 2) / 2
            return value

        delayed = cost(lambda _: u)
        early = cost(lambda d: c * d / (a * (1 + c * c)))
        require(delayed - early == c * c * variance / (2 * a * a * (1 + c * c)),
                (a, p, d0, d1))
        for h in (Q(-1, 32), Q(1, 64), Q(1, 16)):
            require(cost(lambda _: u + h) - delayed == (1 + c * c) * h * h / 2,
                    "perturbed cost")
            perturbations += 1
        cases += 1
    return {"laws": cases, "perturbations": perturbations}


def solve(matrix, rhs):
    """Direct rational elimination, setting free coordinates to zero."""
    rows = [list(map(Q, row)) + [Q(b)] for row, b in zip(matrix, rhs)]
    pivots = []
    for j in range(len(matrix[0])):
        k = len(pivots)
        pivot = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [x / rows[k][j] for x in rows[k]]
        for i in range(len(rows)):
            if i != k and rows[i][j]:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[k])]
        pivots.append(j)
    if any(r[-1] for r in rows[len(pivots):]):
        return None
    sol = [Q(0)] * len(matrix[0])
    for i, j in enumerate(pivots):
        sol[j] = rows[i][-1]
    return sol


def tied_cost(gains, prices, masses, labels, target):
    """One control per report cell. Solve stationarity and all terminal equations."""
    nodes = [(t, y) for t, layer in enumerate(labels) for y in sorted(set(layer))]
    diagonal = [prices[t] * sum(masses[i] for i, h in enumerate(labels[t]) if h == y)
                for t, y in nodes]
    a = [[gains[t][k] * (labels[t][i] == y) for t, y in nodes]
         for i in range(len(masses)) for k in range(2)]
    m = len(nodes)
    system = [[diagonal[j] * (j == k) for k in range(m)] + [r[j] for r in a]
              for j in range(m)]
    system += [r + [0] * len(a) for r in a]
    sol = solve(system, [0] * m + [v for pair in target for v in pair])
    if sol is None:
        return None
    return sum(w * x * x for w, x in zip(diagonal, sol)) / 2


def packet_cost(gains, prices, masses, labels, target):
    """Separate conditional innovations. Solve each 2 by 2 system by hand."""
    cost = Q(0)
    worlds = range(len(masses))
    prev = [(0, 0)] * len(masses)
    for t, layer in enumerate(labels):
        a, b, c = (sum(Q(x[i] * x[j], w) for x, w in zip(gains[t:], prices[t:]))
                   for i, j in ((0, 0), (0, 1), (1, 1)))
        for i in worlds:
            same = [j for j in worlds if layer[i] == layer[j]]
            mass = sum(masses[j] for j in same)
            current = tuple(sum(masses[j] * target[j][k] for j in same) / mass
                            for k in range(2))
            u, v = (x - y for x, y in zip(current, prev[i]))
            prev[i] = current
            if a * c != b * b:
                value = (c * u * u - 2 * b * u * v + a * v * v) / (a * c - b * b)
            elif a:
                if a * v != b * u:
                    return None
                value = u * u / a
            elif u or (v and not c):
                return None
            else:
                value = v * v / c if c else Q(0)
            cost += masses[i] * value / 2
    return cost if prev == target else None


def packet_controls():
    x, y, z, zero = (1, 0), (0, 1), (1, -1), (0, 0)
    prices = (1, 3, 2)
    masses = [Q(i, 10) for i in range(1, 5)]
    blind, coarse, full = (0,) * 4, (0, 0, 1, 1), tuple(range(4))
    trees = [(blind, coarse, full), (blind, full, full), (blind, coarse, coarse)]
    targets = [[zero] * 4, [x] * 4, [x, x, y, y], [x, y, z, zero],
               [zero, x, x, zero], [zero, y, zero, y]]
    feasible = impossible = 0
    for gs in product((x, y, z, zero), repeat=3):
        for labels, target in product(trees, targets):
            args = gs, prices, masses, labels, target
            value = packet_cost(*args)
            require(value == tied_cost(*args), args)
            if value is None:
                impossible += 1
            else:
                feasible += 1
    return {"feasible": feasible, "infeasible": impossible}


if __name__ == "__main__":
    countermodels()
    print(json.dumps({"edit": edit_controls(), "coding": coloring_controls(),
                      "holdout_supports": holdouts(), "action": delay_cases(),
                      "packets": packet_controls(), "countermodels": "PASS", "status": "PASS"}, sort_keys=True))
