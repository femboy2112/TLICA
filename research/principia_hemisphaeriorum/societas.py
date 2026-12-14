"""Exact finite team experiments for Principia Societatis. Standard library only."""

from fractions import Fraction as Q
from itertools import product
import json
from math import comb, prod


def require(condition, evidence):
    if not condition:
        raise AssertionError(evidence)


def signs(n):
    return list(product((-1, 1), repeat=n))


def select(world, columns):
    return tuple(world[i] for i in columns)


def dot(x, y):
    require(len(x) == len(y), "dimension mismatch")
    return sum(a * b for a, b in zip(x, y))


def remove(vector, basis):
    """Subtract projection onto mutually orthogonal nonzero columns."""
    for column in basis:
        ratio = Q(dot(vector, column), dot(column, column))
        if ratio:
            vector = [v - ratio * c for v, c in zip(vector, column)]
    return vector


def policy_loss(target, reports):
    """Fit all local tables by exact Gram-Schmidt, without the interaction formula.

    Target is a list of vectors. Each role supplies (report labels, directions).
    Each direction admits a separate scalar policy on that role's labels.
    """
    basis = []
    for labels, directions in reports:
        require(len(labels) == len(target), "missing report")
        for label in sorted(set(labels)):
            for direction in directions:
                column = [int(label == seen) * value
                          for seen in labels for value in direction]
                column = remove(column, basis)
                if any(column):
                    basis.append(column)
    residual = remove([v for row in target for v in row], basis)
    require(all(dot(residual, u) == 0 for u in basis), "fit")
    return Q(dot(residual, residual), len(target))


def coverage():
    worlds = signs(3)
    subsets = [tuple(i for i in range(3) if mask & (1 << i)) for mask in range(8)]
    coef = [3, -1, 4, 2, 0, -3, 1, 5]
    target = [(sum(c * prod(select(w, a)) for a, c in zip(subsets, coef)),)
              for w in worlds]
    count = 0
    for s, t in product(subsets, repeat=2):
        reports = [([select(w, subset) for w in worlds], [(1,)]) for subset in (s, t)]
        expected = sum(c * c for a, c in zip(subsets, coef)
                       if not set(a) <= set(s) and not set(a) <= set(t))
        require(policy_loss(target, reports) == expected, (s, t, expected))
        count += 1

    # Predictor in the allowed second direction is perfectly informed, but late.
    # The first role has already committed without the third input.
    pure = [(prod(w), prod(w)) for w in worlds]
    pairs = [([select(w, s) for w in worlds], [(1, 0), (0, 1)])
             for s in ((0, 1), (0, 2), (1, 2))]
    full_late = (worlds, [(0, 1)])
    full_early = (worlds, [(1, 0)])
    timing = [policy_loss(pure, reports) for reports in
              (pairs, pairs + [full_late], pairs + [full_late, full_early])]
    require(timing == [2, 1, 0], timing)
    return {"two_reports_three_signs": count, "two_direction_loss": list(map(str, timing))}


S, F = (0, 1), (2, 3)
MIXED = ((0, 2), (1, 3))
CROSSED = ((0, 3), (1, 2))


def task(w, a, b):
    i, j, k, l = w[:4]
    return (a * (i * j + k * l) + b * (i * k + j * l),)


def allocation(a, b, roles, public=None, code=None, timely=True):
    worlds = signs(5 if public == "unmatched" else 4)
    reports = []
    for actor, columns in enumerate(roles):
        labels = []
        for w in worlds:
            obs = select(w, columns)
            if timely and public == "matched":
                obs += (prod(w),)
            elif timely and public == "unmatched":
                obs += (w[4],)
            elif public not in (None, "matched", "unmatched"):
                raise ValueError(public)
            if actor == 1 and code is not None:
                obs += (code[select(w, roles[0])],)
            labels.append(obs)
        reports.append((labels, [(1,)]))
    return policy_loss([task(w, a, b) for w in worlds], reports)


def division():
    cells = []
    for a, b in [(2, 1), (1, 2), (1, 1), (0, 1), (1, 0), (0, 0), (-2, 3)]:
        split, mixed, crossed = [allocation(a, b, r) for r in ((S, F), MIXED, CROSSED)]
        require((split, mixed, crossed) == (2*b*b, 2*a*a, 2*(a*a+b*b)), (a, b))
        cells.append({"a": a, "b": b, "split_mixed_crossed": list(map(str, (split, mixed, crossed)))})

    # Every one-bit function, including imbalanced encoders and constants.
    best = []
    for roles, weight in [((S, F), 1), (MIXED, 2)]:
        values = [allocation(2, 1, roles, code=dict(zip(signs(2), truth_table)))
                  for truth_table in product((0, 1), repeat=4)]
        require((min(values), max(values)) == (weight**2, 2*weight**2), values)
        best.append(str(min(values)))
    return {"assignments": cells, "binary_encoders_per_assignment": len(values),
            "best_split_mixed_at_2_1": best}


def finite_cohorts(n, r):
    """r = exp(lambda * D / n). Check the stationary law on microscopic states."""
    states = signs(2*n)
    weights = {w: Q(1, r**sum(a == b for a in w[:n] for b in w[n:]))
               for w in states}
    mass = sum(weights.values())
    grouped = sum(Q(comb(n, i)*comb(n, j), r**(i*j+(n-i)*(n-j)))
                  for i in range(n+1) for j in range(n+1))
    require(mass == grouped, (n, r, "grouping"))
    for w in states:
        for i in range(2*n):
            other = w[n:] if i < n else w[:n]
            flip = w[:i] + (-w[i],) + w[i+1:]
            # Conditional logit weights for keeping or flipping the current role.
            keep_weight = Q(1, r**other.count(w[i]))
            flip_weight = Q(1, r**other.count(-w[i]))
            require(weights[w]*flip_weight == weights[flip]*keep_weight, (w, i))
    mean = sum(weights[w]*sum(w[:n]) for w in states) / (n*mass)
    joint = sum(weights[w]*sum(w[:n])*sum(w[n:]) for w in states) / (n*n*mass)
    require(mean == 0 and (joint < 0 if r > 1 else joint == 0), (mean, joint))
    return {"n_per_cohort": n, "r": r, "directed_flips": len(states)*2*n,
            "mean_A": str(mean), "mean_product": str(joint)}


def polarization():
    rows = []
    # Full team role x role x timely message cube. Unmatched messages get
    # an independent extra input, keeping the raw message alphabet and law.
    for a, b in [(1, 2), (0, 2), (1, 0)]:
        for left, right in product((S, F), repeat=2):
            losses = [allocation(a, b, (left, right), public=channel, timely=timely)
                      for channel, timely in product(("matched", "unmatched"), (False, True))]
            floor = 2*b*b
            base = floor + int(left == right)*a*a
            require(losses == [base, floor, base, base], (left, right, losses))
            rows.append({"a": a, "b": b,
                         "roles": "".join("S" if r == S else "F" for r in (left, right)),
                         "matched_late_timely_then_unmatched_late_timely": list(map(str, losses))})

    # Antisymmetric linear growth with lambda = 4 and a = 1.
    rates = [2 * (1 - q) - 1 for q in (0, Q(1, 4), Q(1, 2), 1)]
    require(rates == [1, Q(1, 2), 0, -1], rates)
    return {"cells": rows, "rates": list(map(str, rates)),
            "finite": [finite_cohorts(n, r) for n, r in product((2, 4), (1, 2))]}


def audit_risks(code):
    """Direct within-message averaging, after revelation of the audit index."""
    x = signs(3)
    errors = []
    for i in range(3):
        error = 0
        for label in set(code):
            cell = [w[i] for w, c in zip(x, code) if c == label]
            estimate = Q(sum(cell), len(cell))
            error += sum((z - estimate)**2 for z in cell)
        errors.append(error / len(x))
    return errors


def audits():
    words = signs(3)
    codes = list(product((0, 1), repeat=len(words)))
    scores = [audit_risks(code) for code in codes]
    best_uniform = min(sum(r) / 3 for r in scores)
    best_worst = min(max(r) for r in scores)
    majority = audit_risks([int(sum(w) > 0) for w in words])
    individual = [audit_risks([w[j] for w in words]) for j in range(3)]
    lottery = [sum(r) / 3 for r in zip(*individual)]
    require(best_uniform == Q(2, 3) and best_worst == Q(3, 4), scores)
    require(majority == [best_worst]*3 and lottery == [best_uniform]*3, (majority, lottery))
    require(max(individual[0]) == 1 and audit_risks(words) == [0]*3, individual)
    return {"encoders": len(codes), "named": list(map(str, individual[0])),
            "deterministic_minimax": str(best_worst), "majority": list(map(str, majority)),
            "best_uniform_mean": str(best_uniform), "shared_lottery": list(map(str, lottery))}


def receipt():
    return {"coverage": coverage(), "division": division(),
            "polarization": polarization(), "audits": audits()}


if __name__ == "__main__":
    print(json.dumps(receipt(), sort_keys=True, indent=2))
