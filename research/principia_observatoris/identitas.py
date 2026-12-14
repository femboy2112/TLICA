"""Exact synthetic probes for IDENTITAS.md. Python 3 standard library only."""
from collections import deque
from fractions import Fraction as Q
from itertools import combinations, product
import json


def require(condition, data):
    if not condition:
        raise AssertionError(data)


def subsets(items):
    return (s for k in range(len(items) + 1) for s in combinations(items, k))


def maxflow(n, edges, w, target):
    # Residual augmenting paths. Opposite arcs use net flow.
    cap = [[0] * n for _ in range(n)]
    for (a, b), c in zip(edges, w):
        cap[a][b] += c
    value = 0
    while True:
        previous = {0: 0}
        queue = deque([0])
        while queue and target not in previous:
            a = queue.popleft()
            for b, c in enumerate(cap[a]):
                if c and b not in previous:
                    previous[b] = a
                    queue.append(b)
        if target not in previous:
            return value
        path = []
        b = target
        while b:
            a = previous[b]
            path.append((a, b))
            b = a
        step = min(cap[a][b] for a, b in path)
        for a, b in path:
            cap[a][b] -= step
            cap[b][a] += step
        value += step


def check_graph(n, edges, w):
    # Weights 0,1,2 in half-units. Integer scale keeps every probe below
    # the first possible one-unit slack. No cut oracle feeds the predictor.
    target = n - 1
    active = [i for i, c in enumerate(w) if c]
    scale = 3 * len(edges) + 1
    base = maxflow(n, edges, w, target)
    cuts = [set(a) | {0} for a in subsets(range(1, target))]
    minimum = min(sum(c for (u, v), c in zip(edges, w) if u in s and v not in s)
                  for s in cuts)
    require(base == minimum, ("cut", edges, w, base, minimum))

    def loss(group, amounts):
        changed = [scale * c - (amounts[i] if i in group else 0)
                   for i, c in enumerate(w)]
        return scale * base - maxflow(n, edges, changed, target)

    ones = [1] * len(edges)
    small = {g for g in subsets(active) if len(g) <= 2 and loss(g, ones) == len(g)}
    cliques = [set(s) for s in subsets(active)
               if all((i,) in small for i in s) and all(p in small for p in combinations(s, 2))]
    amounts = [1 + i % 3 for i in range(len(edges))]
    probes = 0
    for group in subsets(active):
        expected = max(sum(amounts[i] for i in group if i in s) for s in cliques)
        got = loss(group, amounts)
        require(got == expected, ("pair", n, edges, w, group, expected, got))
        probes += 1
    return probes


def tomography():
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2), (2, 1), (0, 3)]
    count = sum(check_graph(4, edges, w) for w in product(range(3), repeat=len(edges)))
    other = [(0, 1), (1, 2), (2, 3), (3, 1), (3, 5), (0, 4), (4, 2), (4, 5), (1, 5)]
    holdout = check_graph(6, other, (2, 2, 2, 1, 2, 2, 1, 1, 0))
    # The two marked arcs are first. A chain with a bypass and an isolated
    # vertex competes with two parallel paths from the root.
    basis = [(0, 1), (1, 3), (0, 3)]
    rival = [(0, 1), (0, 2), (1, 3), (2, 3)]
    responses = [[maxflow(4, e, [2 - int(i in s) for i in range(len(e))], 3)
                  for s in subsets([0, 1])] for e in [basis, rival]]
    require(responses == [[4, 3, 3, 3], [4, 3, 3, 2]], responses)
    return dict(four_vertex_graphs=3**7, forecast_checks=count,
                six_vertex_forecasts=holdout, single_probe_mutant_quarter_units=responses)


def parity():
    edges = [(i, i + 1) for i in range(4)]
    outputs = []
    for group in subsets([1, 2, 3]):
        profiles = []
        for parity_bit in (0, 1):
            mix = [Q(0)] * 4
            for s in subsets([1, 2, 3]):
                if len(s) % 2 != parity_bit:
                    continue
                w = [2] + [(2 if i in s else 4) - int(i in group) for i in (1, 2, 3)]
                for v in range(1, 5):
                    c = maxflow(5, edges, w, v)
                    mix[v - 1] += Q(c, 4 + c) / 4
            profiles.append(mix)
        require((profiles[0] == profiles[1]) == (len(group) < 3), (group, profiles))
        outputs.append([list(group), *[str(m[-1]) for m in profiles]])
    require(outputs[-1][1:] == ["7/30", "1/5"], outputs)
    return outputs


def solve(matrix, rhs):
    rows = [list(map(Q, a)) + [Q(b)] for a, b in zip(matrix, rhs)]
    for k in range(len(rows)):
        pivot = next(j for j in range(k, len(rows)) if rows[j][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [v / rows[k][k] for v in rows[k]]
        for i in range(len(rows)):
            if i != k:
                rows[i] = [v - rows[i][k] * u for v, u in zip(rows[i], rows[k])]
    return [a[-1] for a in rows]


def response():
    pairs = list(combinations(range(4), 2))
    seen = 0
    for bits in product([0, 1], repeat=len(pairs)):
        edges = [e for e, bit in zip(pairs, bits) if bit]
        w = [1] * len(edges)
        c = maxflow(4, edges, w, 3)
        a = [[int(i == j) - Q((i, j) in edges, 4) for j in range(4)] for i in range(4)]
        green = solve(a, [0, 0, 0, 1])[0]
        require((green > 0) == (c > 0) and green <= 4*c, (edges, c, green))
        symmetric = edges + [(v, u) for u, v in edges]
        both = [1] * len(symmetric)
        if any(not maxflow(4, symmetric, both, t) for t in (1, 2, 3)):
            continue
        capacity = maxflow(4, symmetric, both, 3)
        grounded = [[sum(i in e for e in edges) if i == j else -int((i, j) in symmetric)
                     for j in range(3)] for i in range(3)]
        resistance = solve(grounded, [1, 0, 0])[0]
        require(1 <= resistance * capacity <= 3, (edges, capacity, resistance))
        seen += 1
    return dict(directed_support_graphs=64, connected_reciprocal_graphs=seen)


def tracking():
    # Exact sampled scalar endpoint analogue. sqrt(weight), not weight, is the multiplier.
    checks = 0
    for a in product([Q(1, 4), Q(1, 2), Q(3, 4)], repeat=5):
        predicted = sum(a[-1] / a[j] * Q(1, 2)**(3-j) for j in range(4))
        peak = 0
        for signs in product((-1, 1), repeat=4):
            delta = Q(0)
            for multiplier, sign in zip(a, signs):
                delta = delta / 2 + sign / multiplier
            peak = max(peak, a[-1] * abs(delta))
        require(peak == predicted, (a, peak, predicted))
        checks += 1
    # Equal weighted histories, unbounded discrepancy on activating the second coordinate.
    pulse = [0, 4, 40, 400]
    hidden = [[0 * x, Q(1, 2) * (Q(1, 2) * x)] for x in pulse]
    require(hidden == [[0, 0], [0, 1], [0, 10], [0, 100]], hidden)
    # At p=2, on [2^-k,2^(1-k)) take u=2^(k-1). Each shell supplies 1/2
    # before discount, obeying sqrt(rho) u <= 1. These are lower-bound inputs.
    mass = [sum(2**(k-1) * Q(1, 2**k) for k in range(1, n+1)) for n in (1, 8, 32)]
    require(mass == [Q(1, 2), 4, 16], mass)
    return dict(scalar_endpoints=checks, support_mutant=hidden, undiscounted_shell_mass=mass)


def switching():
    # Explicit four-state kernel. Evolve unnormalized conditional first and
    # second moments, then solve their fixed-point equations, independently
    # of the correlation formula. State order is (sign, leaf).
    states = list(product((-1, 1), (1, 2)))
    results = []
    for p in (Q(1, 128), Q(1, 8), Q(1, 2)):
        kernel = [[(1-p if a == c else p)/2 for c, _ in states] for a, _ in states]
        require(all(sum(row) == 1 for row in kernel), kernel)
        survival = [Q(1, 2), Q(1, 2)]
        for step in range(1, 8):
            survival = [sum(kernel[i][j]*survival[i] for i in range(2)) for j in range(2)]
            require(sum(survival) == (1-p)**step and survival[0] == survival[1], survival)
        for a in (Q(0), Q(1, 2), Q(9, 10)):
            def stationary(multiplier, source):
                mat = [[int(i == j) - multiplier * kernel[i][j]
                        for i in range(4)] for j in range(4)]
                rhs = [sum(kernel[i][j]*source[i] for i in range(4)) for j in range(4)]
                return solve(mat, rhs)
            first = stationary(a, [(1-a)*s/4 for s, _ in states])
            second = stationary(a*a, [2*a*(1-a)*s*m + (1-a)**2/4
                                      for (s, _), m in zip(states, first)])
            actual = 1 + sum(second) - 2*sum(s*m for (s, _), m in zip(states, first))
            lam = 1-2*p
            require(actual == 2*(1-lam)/((1+a)*(1-a*lam)), (p, a, actual))
            results.append([str(p), str(a), str(actual)])
    return results


def collision():
    # Direct lag recursion on E[s_t u_(t+k)], E[b_t u_(t+k)] for u=s,b.
    # No Fourier transforms or tolerance comparisons.
    def lags(a, lam, gain):
        c = lam * (1-a)/(1-a*lam)
        v = (2*a*(1-a)*c + (1-a)**2)/(1-a*a)
        ss, sb, bs, bb = Q(1), c, c, v
        out = []
        for _ in range(17):
            out.append(gain**2 * (ss-sb-bs+bb))
            ss, sb, bs, bb = (lam*ss, a*sb+(1-a)*ss, lam*bs, a*bb+(1-a)*bs)
        return out

    cases = [(Q(4, 5), Q(3, 5), 3), (Q(3, 5), Q(4, 5), 4)]
    common = lags(*cases[0])
    require(common == lags(*cases[1]), "covariance collision")
    require(common[0] != lags(*cases[1][:2], 3)[0], "missing gain control")
    splits = []
    for a, lam, gain in cases:
        flipped, small, crossed = Q(0), Q(0), Q(0)
        for trace in product((-1, 1), repeat=6):
            b = Q(0)
            mass = Q(1, 2)
            last = None
            for sign in trace:
                z = gain * (sign-b)
                require(z*sign > 0, (trace, z))
                if last is not None:
                    switch = z * last < 0
                    prior = abs(last)
                    if prior < gain:
                        require((abs(z) > gain) == switch, (gain, trace, last, z))
                    if not switch:
                        require(z / last == a, (a, trace, last, z))
                    mass *= (1-lam)/2 if switch else (1+lam)/2
                b = a*b + (1-a)*sign
                last = z
            if switch:
                flipped += mass
            if prior < gain:
                small += mass
                if abs(last) > gain:
                    crossed += mass
        require(small > 0 and flipped == crossed/small == (1-lam)/2, (lam, flipped))
        splits.append([str(flipped), str(a)])
    require(splits[0] != splits[1], splits)
    return dict(equal_lags=list(map(str, common)), sign_and_ratio=splits)


if __name__ == "__main__":
    print(json.dumps(dict(tomography=tomography(), parity=parity(), response=response(),
                          tracking=tracking(), switching=switching(), collision=collision(), status="PASS"),
                     default=str, sort_keys=True))
