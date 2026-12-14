"""Finite exact controls for CALORIS. Python standard library, stdout JSON, no input."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json


def mean(xs):
    return F(sum(xs), len(xs))


def trajectory(cues, a, c, decay, q, bias, family, errors=()):
    """Raw scalar readings. The first two transitions precede the measured returns."""
    first, second = family - 1, 1 - 2 * family
    visible = [1 + family]
    u = [((3 * t + family) % 5) - 2 for t in range(len(cues) + 2)]
    for t, drive in enumerate(u):
        gate = cues[t] if t < len(cues) else 0
        nuisance = bias if t >= 2 else 0
        error = errors[t - 2] if t >= 2 and errors else 0
        current = visible[-1]
        visible.append(a * current + drive + first + nuisance + error)
        first, second, q = second, c * current + gate * q, decay * q
    return visible, u


def residual(v, u, a, c):
    return [v[t + 3] - a * v[t + 2] - u[t + 2] - c * v[t]
            for t in range(len(u) - 2)]


def reduced(inputs, a, c, first_three, forcing):
    """Scalar history recurrence, ignorant of the latent update."""
    out = list(first_three)
    for i, r in enumerate(forcing):
        out.append(a * out[-1] + inputs[i + 2] + c * out[i] + r)
    return out


def fit(rows):
    """Project off all family constants."""
    numerator, weight = F(0), F(0)
    for x, y in rows:
        centered = [s - mean(x) for s in x]
        numerator += sum(z * r for z, r in zip(centered, y))
        weight += sum(z * z for z in centered)
    return weight, numerator / weight if weight else None


def pair_replay(rows):
    """All pairwise differences within family, weighted by inverse family size."""
    numerator, weight = F(0), F(0)
    for x, y in rows:
        for i, k in combinations(range(len(x)), 2):
            weight += F((x[i] - x[k]) ** 2, len(x))
            numerator += F((x[i] - x[k]) * (y[i] - y[k]), len(x))
    return weight, numerator / weight if weight else None


def feasible(rows, candidate, bad, budget_squared):
    """Existence of a clean subset, minimizing squared error over its offsets."""
    scores = []
    for x, y in rows:
        diff = [v - candidate*s for s, v in zip(x, y)]
        scores.append(sum((r - mean(diff)) ** 2 for r in diff))
    return sum(sorted(scores)[:max(0, len(rows)-bad)]) <= budget_squared


def decode_three(r):
    """Noiseless contrasts from one (1,1,0) trial. Null q leaves decay unidentified."""
    strength = r[0] - r[2]
    return strength, F(r[1] - r[2], strength) if strength else None


def two_tick_distance(counts, strength, lam):
    """Within-family differences in the order (1,0), (0,1), (1,1)."""
    predictions = (-strength, strength * lam, strength * (lam - 1))
    return sum(n for n, y, target in zip(counts, predictions, (-2, 1, -1))
               if y != target)


def main():
    counts = Counter()

    def check(label, outcome):
        if not outcome:
            raise AssertionError(label)
        counts[label] += 1

    a, c, q = F(1, 2), F(-1, 4), F(3)
    biases = (2, -4, 1)
    best, classes = {}, Counter()
    # All 3 families x 2 cues. Vary schedules, then delete whole trajectories.
    for bits in product((0, 1), repeat=6):
        rows = []
        for j, b in enumerate(biases):
            x = bits[2*j:2*j+2]
            v, u = trajectory(x, a, c, 1, q, b, j)
            r = residual(v, u, a, c)
            expect = [b + s * q for s in x]
            check("full_vs_reduced", r == expect and reduced(u, a, c, v[:3], expect) == v)
            rows.append((x, r))
        active = sum(x[0] != x[1] for x, _ in rows)
        for loss in range(4):
            scores = []
            for kept in combinations(range(3), 3 - loss):
                rem = [rows[k] for k in kept]
                w, est = fit(rem)
                check("all_ablation_replays", (w, est) == pair_replay(rem)
                      and est == (q if w else None))
                scores.append(w)
            worst = min(scores)
            check("worst_deletion", worst == F(max(0, active - loss), 2))
            best[loss] = max(worst, best.get(loss, 0))
        # One unlabelled family may fabricate its entire response.
        # Same trace for q and -q iff some competitor can pass after a single edit.
        twins = []
        for edited in range(3):
            trial = list(rows)
            x, _ = trial[edited]
            trial[edited] = x, [biases[edited] - s*q for s in x]
            check("true_candidate_survives", feasible(trial, q, 1, 0))
            twins.append(feasible(trial, -q, 1, 0))
        check("unknown_corruption", any(twins) == (active <= 2))
        classes[active] += 1
    check("optimal_schedule", list(best.values()) == [F(3, 2), 1, F(1, 2), 0])

    # Produce the identical raw trajectory at both extremal parameters.
    for j, x in enumerate(((0, 1), (1, 0), (0, 1))):
        pair = []
        for sign in (-1, 1):
            err = [-sign * (s - mean(x)) for s in x]
            pair.append(trajectory(x, a, c, 1, sign, -sign * mean(x), j, err))
            check("tight_noise", sum(e * e for e in err) == F(1, 2))
        check("indistinguishable_extremes", pair[0] == pair[1])

    # Three balanced families, one unknown corrupt family. Tight radius one.
    forged = [((0, 1), (0, z)) for z in (1, -1, 0)]
    for candidate in (-1, 1):
        check("noisy_forgery", feasible(forged, candidate, 1, F(1, 2))
              and not feasible(forged, F(101, 100)*candidate, 1, F(1, 2)))

    # A cue split only between families can be explained entirely by offsets.
    for j, x in enumerate(((0, 0), (1, 1))):
        left = trajectory(x, a, c, 1, q, 0, j)
        right = trajectory(x, a, c, 1, 0, q * x[0], j)
        check("confounded_offset", left == right)

    # Equal zero means, equal marginal noise variances, different cross terms.
    cov = {}
    for tag, pairs in {
        "same": [(-1, -1), (1, 1)],
        "opposite": [(-1, 1), (1, -1)],
        "independent": list(product((-1, 1), repeat=2))
    }.items():
        samples = [residual(*trajectory((0, 1), a, c, 1, h, b, 0), a, c)
                   for h, b in pairs]
        cov[tag] = [[mean([s[i] * s[j] for s in samples]) for j in range(2)]
                    for i in range(2)]
        cross = mean([h*b for h, b in pairs])
        check("correlated_forcing",
              all(mean(list(col)) == 0 for col in zip(*samples))
              and cov[tag] == [[1, 1 + cross], [1 + cross, 2 + 2*cross]]
              and mean([(y - x)**2 for x, y in samples]) == 1)

    # Held out of binary schedule enumeration: odd lengths, decay and new coefficients.
    a, c, decay, q = F(-2, 3), F(1, 5), F(1, 2), F(-7, 3)
    records, rows, wrong = [], [], []
    for j, gates in enumerate(((1, 1, 1), (0, 1, 0, 1, 1))):
        b = F(5 - 8*j, 7)
        x = [g * decay**i for i, g in enumerate(gates)]
        v, u = trajectory(gates, a, c, decay, q, b, j)
        r = residual(v, u, a, c)
        expected = [b + s*q for s in x]
        check("holdout_reduction", r == expected and reduced(u, a, c, v[:3], expected) == v)
        check("omit_feedback_mutant", residual(v, u, a, 0) != expected)
        rows.append((x, r))
        wrong.append((gates, r))
        records.append(dict(family=j, gate=gates, visible=v, input=u, adjusted=r, regressor=x))
    w, est = fit(rows)
    check("holdout_decode", (w, est) == pair_replay(rows) and est == q)
    check("permanent_trace_mutant", fit(wrong)[1] != q)
    check("constant_cue_decay", fit(rows[:1])[1] == q and fit(wrong[:1])[1] is None)

    # Unknown-decay design. Compare (2,1/2) with alternatives preserving
    # respectively q, lambda*q and (lambda-1)*q in two-return trials.
    for ns in product(range(7), repeat=3):
        if sum(ns) <= 6:
            distance = min(two_tick_distance(ns, p, lam)
                           for p, lam in ((2, F(1, 4)), (4, F(1, 4)), (4, F(3, 4))))
            check("two_return_rank", distance == sum(ns) - max(ns))

    # Calibrate a previously unknown trace and decay under 1 loss and 1 forgery.
    a2, c2 = F(2, 5), F(1, 6)
    for strength, lam in product((0, F(5, 2)), (0, F(2, 3), 1)):
        observed = []
        for j in range(4):
            raw, drive = trajectory((1, 1, 0), a2, c2, lam, strength, j - 3, j)
            observed.append(decode_three(residual(raw, drive, a2, c2)))
        for lost, forged_index in product(range(4), repeat=2):
            if lost == forged_index:
                continue
            votes = Counter((F(9), F(1, 5)) if j == forged_index else result
                            for j, result in enumerate(observed) if j != lost)
            winner, count = votes.most_common(1)[0]
            check("three_return_consensus", count == 2 and
                  winner == (strength, lam if strength else None))
        if strength and lam == F(2, 3):
            gates = (0, 1, 1, 0, 1, 1)
            raw, drive = trajectory(gates, a2, c2, lam, strength, 13, 5)
            returns = residual(raw, drive, a2, c2)
            forecast = [returns[0] + g * winner[0] * winner[1]**i
                        for i, g in enumerate(gates)]
            check("new_schedule", reduced(drive, a2, c2, raw[:3], forecast) == raw)
            extrapolation = dict(raw=raw, input=drive, predicted_returns=forecast,
                                 gates=gates, decoded=winner)

    # Erase the hidden register at tick 1. Delay cells still contain the first write.
    v, u = trajectory((1, 1, 1, 1), a, c, 0, q, 0, 0)
    r = residual(v, u, a, c)
    blank, _ = trajectory((1, 1, 1, 1), a, c, 0, 0, 0, 0)
    check("erase", r == [q, 0, 0, 0] and v[:3] == blank[:3] and v[4]-blank[4] == a*q)
    check("no_activation", trajectory((0,)*4, a, c, 1, q, 0, 0)
          == trajectory((0,)*4, a, c, 1, 0, 0, 0))

    print(json.dumps(dict(status="PASS", counts=counts, total=sum(counts.values()),
                          active_families=classes, best_after_loss=best,
                          covariance=cov, holdout=records, holdout_weight=w,
                          estimate=est, permanent_mutant=fit(wrong)[1],
                          erase_visible=v, erase_adjusted=r, extrapolation=extrapolation),
                     default=str, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
