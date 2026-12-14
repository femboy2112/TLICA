"""Exact invented finite witnesses for FRAMES.md. Python 3, standard library.

The two implementations compared in each sweep share the model assumptions.
One failed equality aborts even with python -O. Print a deterministic JSON receipt.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd
import json


def require(condition, *case):
    if not condition:
        raise AssertionError(case)


def components(n, edges):
    """Unoriented connectivity on tagged local reports."""
    labels = list(range(n))
    for x, y in edges:
        a, b = labels[x], labels[y]
        if a != b:
            labels = [a if i == b else i for i in labels]
    return tuple(labels)


def lift(transports):
    """Three charts in cyclic order. Edges retain the same raw labels."""
    n = len(transports[0])
    return [(i*n+x, ((i+1) % 3)*n+p[x])
            for i, p in enumerate(transports) for x in range(n)]


def holonomy():
    """Orbit and fixed-point claims against direct diagram computations."""
    outcomes = Counter()
    for n in (2, 3, 4):
        # The four-label holdout spans every permutation on each edge.
        for a, b, c in product(permutations(range(n)), repeat=3):
            loop = tuple(c[b[a[x]]] for x in range(n))
            fixed = {x for x in range(n) if loop[x] == x}
            sections = {x for x, y, z in product(range(n), repeat=3)
                        if a[x] == y and b[y] == z and c[z] == x}
            require(fixed == sections, a, b, c)
            labels = components(3*n, lift((a, b, c)))
            for x in range(n):
                orbit = {x}
                y = loop[x]
                while y != x:
                    orbit.add(y)
                    y = loop[y]
                require(orbit == {k for k in range(n) if labels[k] == labels[x]},
                        a, b, c, x)
            outcomes[(n, len(fixed), len(set(labels)))] += 1
    return [{"alphabet": n, "sections": s, "read_classes": k, "cases": cases}
            for (n, s, k), cases in sorted(outcomes.items())]


def dynamic_closure(n, edges, action):
    """Least equivalence closed under one shared partial operation."""
    edges = list(edges)
    while True:
        old = components(n, edges)
        for i, j in product(range(n), repeat=2):
            if old[i] != old[j]:
                continue
            if (action[i] is None) != (action[j] is None):
                return None
            if action[i] is not None:
                edges.append((action[i], action[j]))
        if components(n, edges) == old:
            return old


def dynamic():
    """Compare forward closure to exhaustive candidate codings."""
    outcomes = Counter()
    pairs = list(product(range(2), (2, 3)))
    codes = list(product(range(4), repeat=4))
    for mask in range(16):
        edges = [p for i, p in enumerate(pairs) if mask & (1 << i)]
        candidates = [q for q in codes if all(q[x] == q[y] for x, y in edges)]
        for a, b in product(product((None, 0, 1), repeat=2),
                            product((None, 2, 3), repeat=2)):
            action = a + b
            result = dynamic_closure(4, edges, action)
            valid = []
            for q in candidates:
                outputs = {(q[x], None if y is None else q[y])
                           for x, y in enumerate(action)}
                if len(outputs) == len(set(q)):
                    valid.append(q)
            require((result is None) == (not valid), edges, action)
            if valid:
                require(result in valid, result)
                require(all(q[x] == q[y] for x, y in product(range(4), repeat=2)
                            if result[x] == result[y] for q in valid), result)
            outcomes["incompatible" if not valid else str(len(set(result)))] += 1
    return dict(outcomes)


def bipartite(mask, n):
    return {(x, y) for x, y in product(range(n), repeat=2)
            if mask & (1 << (n*x+y))}


def binary_lenses():
    """Fixed get = floor(x/2). Try all opposite-value updates, not permutations."""
    for t in product((2, 3), (2, 3), (0, 1), (0, 1)):
        def put(x, y):
            return x if x//2 == y else t[x]
        if all(put(put(x, y), z) == put(x, z)
               for x, y, z in product(range(4), range(2), range(2))):
            yield tuple(tuple(put(x, y) for y in range(2)) for x in range(4))


def edit_counts():
    """All pairs of 2-by-2 support relations over two task values."""
    lenses = list(binary_lenses())
    cases = Counter()
    admissible = {}
    for i, j in product(range(16), repeat=2):
        a, b = bipartite(i, 2), bipartite(j, 2)
        rel = a | {(x+2, y+2) for x, y in b}
        admissible[i, j] = {(p, q) for p, q in product(lenses, repeat=2)
                            if all((p[x][z], q[y][z]) in rel
                                   for x, y in rel for z in (0, 1))}
        direct = len(admissible[i, j])
        iso = sum({(p[x], q[y]) for x, y in a} == b
                  for p, q in product(permutations(range(2)), repeat=2))
        require(direct == iso, i, j, direct, iso)
        cases[direct] += 1
    # Each 4-bit mask lists the pairs 00,01,10,11, least significant first.
    # A source-blind edit must work in each diagram, even after pooling facts.
    robust = Counter()
    for (a, b), one in admissible.items():
        for (c, d), two in admissible.items():
            common = one & two
            pooled = admissible[a | c, b | d]
            require(common <= pooled, a, b, c, d)
            if common:
                robust["common_edit"] += 1
            elif one and two and pooled:
                robust["individual_and_union_false_positive"] += 1
            else:
                robust["detected_obstruction"] += 1
    require(len(admissible[7, 7]) == len(admissible[13, 11]) == 1
            and not (admissible[7, 7] & admissible[13, 11])
            and len(admissible[15, 15]) == 4)
    # Same public readout, different hidden action on each fiber.
    simultaneous = (1, 0, 3, 2)
    separate = ((1, 0, 2, 3), (0, 1, 3, 2))

    def equivariant(group):
        return sum(all(p[g[x]][y] == g[p[x][y]] for g in group
                       for x, y in product(range(4), range(2))) for p in lenses)
    require((len(lenses), equivariant([simultaneous]), equivariant(separate))
            == (2, 2, 0))
    return {"relation_pairs_by_edit_count": dict(cases),
            "source_pairs": dict(robust),
            "loop_controls": {"simultaneous": 2, "separate": 0}}


def component_type(left, right, rel):
    """Canonical bipartite adjacency word preserving the two chart colors."""
    return (len(left), len(right),
            min(tuple(int((x, y) in rel) for x in a for y in b)
                for a, b in product(permutations(left), permutations(right))))


def legal_puts(q, k):
    """All total updates satisfying three lens laws for the given local read."""
    pairs = list(product(range(len(q)), range(k)))
    choices = [[x] if q[x] == y else [v for v in range(len(q)) if q[v] == y]
               for x, y in pairs]
    for table in product(*choices):
        p = dict(zip(pairs, table))
        if all(p[p[x, y], z] == p[x, z] for x, y in pairs for z in range(k)):
            yield p


def gcd_check():
    """Multiplicity criterion vs exhaustive local get/put tables on 3+3 states."""
    n = 3
    tables = {k: [(q, p) for q in product(range(k), repeat=n)
                  for p in legal_puts(q, k)] for k in range(1, n+1)}
    observed = Counter()
    for mask in range(2**(n*n)):
        rel = bipartite(mask, n)
        labels = components(2*n, [(x, y+n) for x, y in rel])
        counts = Counter(component_type(
            [x for x in range(n) if labels[x] == c],
            [y for y in range(n) if labels[n+y] == c], rel)
            for c in set(labels))
        d = 0
        for count in counts.values():
            d = gcd(d, count)
        allowed = [k for k, table in tables.items()
                   if any(all(a[x] == b[y] and
                              all((p[x, z], q[y, z]) in rel for z in range(k))
                              for x, y in rel)
                          for (a, p), (b, q) in product(table, repeat=2))]
        require(allowed == [k for k in tables if d % k == 0], mask, allowed, d)
        observed[d] += 1
    return dict(observed)


def bridge():
    """Held support mutation. Each tuple is left bit, right bit, exact weight."""
    rows = []
    for eps in (F(0), F(1, 101), F(1, 3), F(1)):
        raw = [(0, 0, F(1)), (1, 1, F(1))]
        if eps:
            raw.append((0, 1, eps))
        count = len(set(components(4, [(x, 2+y) for x, y, _ in raw])))

        def cost(a, b):
            values = (a, 1, 0, b)
            return sum(w * (values[i]-values[2+j])**2 for i, j, w in raw)/2
        # Solve stationarity at free reports A0,B1 by 2-by-2 elimination.
        det = (1+eps)**2-eps**2
        a, b = eps/det, (1+eps)/det
        relaxed = cost(a, b)
        discrete = min(cost(x, y) for x, y in product(range(2), repeat=2))
        require((count, relaxed, discrete) ==
                (1 if eps else 2, eps/(2*(1+2*eps)), eps/2), eps)
        rows.append({"raw": raw, "read_classes": count, "free_values": [a, b],
                     "relaxed": relaxed, "binary": discrete})
    return rows


def nerve():
    """Vertex-only vs typed one-step probes, complete tables on two states."""
    # One action. None = disabled, 0 or 1 = destination if enabled.
    def facts(t):
        return ({x for x, y in enumerate(t) if y is None},
                {(x, y) for x, y in enumerate(t) if y is not None})
    rows = Counter()
    for t, u in product(product((None, 0, 1), repeat=2), repeat=2):
        d, e = facts(t)
        f, g = facts(u)
        for v in product(range(2), repeat=2):
            maps = (all(v[x] in f for x in d)
                    and all((v[x], v[y]) in g for x, y in e))
            commutes = all(u[v[x]] == (None if y is None else v[y])
                           for x, y in enumerate(t))
            require(maps == commutes, t, u, v)
            rows["accepted" if maps else "vertex_only_false_positive"] += 1
    return dict(rows)


def channel():
    """All partitions on three events. Two recipients, one public message."""
    parts = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 1, 2)]
    results = Counter()
    for sender, a, b, target, guard in product(parts, repeat=5):
        # Guard on events requires equal messages. Close with sender equality.
        rows = range(3)
        ids = components(3, [(x, y) for x, y in product(rows, repeat=2)
                             if guard[x] == guard[y] or sender[x] == sender[y]])
        conflicts = {tuple(sorted((ids[x], ids[y])))
                     for x, y in product(rows, repeat=2) if target[x] != target[y]
                     and (a[x] == a[y] or b[x] == b[y])}
        # On <=3 vertices a loop is impossible to color. Only K3 needs three.
        if any(x == y for x, y in conflicts):
            chromatic = 0
        else:
            chromatic = 3 if len(conflicts) == 3 else (2 if conflicts else 1)
        # Compare to direct enumeration of all message partitions and decoders.
        valid = []
        for msg in parts:
            if any(len(set(zip(t, msg))) != len(set(t)) for t in (sender, guard)):
                continue
            if all(len(set(zip(t, msg, target))) == len(set(zip(t, msg)))
                   for t in (a, b)):
                valid.append(len(set(msg)))
        require(chromatic == min(valid, default=0), sender, a, b, target, guard)
        results[chromatic] += 1
    return dict(results)


if __name__ == "__main__":
    receipt = {"holonomy": holonomy(), "dynamic": dynamic(), "lens": edit_counts(),
               "gcd": gcd_check(), "bridge": bridge(), "nerve": nerve(), "channel": channel()}
    print(json.dumps({"status": "PASS", **receipt}, indent=2, default=str,
                     sort_keys=True))
