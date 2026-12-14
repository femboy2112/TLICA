"""Exact stochastic observer experiments, with no simulation or dependencies."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import json


def require(condition, name):
    if not condition:
        raise AssertionError(name)


def rank_basis(columns):
    pivots = {}
    for v in columns:
        u = list(map(F, v))
        for i, row in pivots.items():
            u = [x-u[i]*y for x, y in zip(u, row)]
        if any(u):
            i = next(i for i, x in enumerate(u) if x)
            pivots[i] = tuple(x/u[i] for x in u)
    return list(pivots.values())


def push(matrix, v):
    return tuple(sum(a*b for a, b in zip(row, v)) for row in matrix)


def trace_basis(matrices):
    vs = [(1,)*len(matrices[0])]
    while True:
        new = rank_basis(vs + [push(M, v) for M in matrices for v in vs])
        if len(new) == len(vs):
            return new
        vs = new


def quotient(vs):
    return list(zip(*vs))


def autonomous(matrices):
    # Independent mass refinement, from a single block.
    n = len(matrices[0])
    blocks = [0]*n
    while True:
        tags = [(blocks[i], tuple(sum(M[i][j] for j in range(n) if blocks[j] == b)
                                  for b in sorted(set(blocks)) for M in matrices))
                for i in range(n)]
        refined = [tags.index(t) for t in tags]
        if refined == blocks:
            return refined
        blocks = refined


def parity_chain(d):
    # Entry states 0 and 1, d+1 biases, absorbing stop with one legal request.
    n = d+4
    start, h, t, stop = [[[F(0)]*n for _ in range(n)] for _ in range(4)]
    for i in range(d+1):
        start[i % 2][2+i] = F(comb(d, i), 2**(d-1))
        h[2+i][-1], t[2+i][-1] = F(i, d), F(d-i, d)
    stop[-1][-1] = F(1)
    matrices = [start, h, t, stop]
    require(all(sum(sum(M[x]) for M in matrices) == 1 for x in range(n)), "normalization")
    v = trace_basis(matrices)
    signature = quotient(v)
    require((signature[0] == signature[1]) == (d >= 2), "entry trace")
    require(len(set(signature)) == n-(d >= 2), "classes")
    require(len(set(autonomous(matrices))) == n, "autonomous splits entries")
    # Span-algebra closure and direct state splitting must coincide.
    products = v
    ranks = [len(v)]
    while True:
        new = rank_basis(products + [tuple(x*y for x, y in zip(a, b))
                                     for a in products for b in v])
        if len(new) == len(products):
            break
        products = new
        ranks.append(len(new))
    require(len(products) == len(set(signature)), "indicator algebra")
    require(len(rank_basis(products + [push(start, x) for x in products])) == n, "mass split")
    # Enumerate *ordered* bit results by an independent integer probability tree.
    records = [{(): 1} for _ in range(d+1)]
    compared = 0
    for r in range(1, d+1):
        records = [{word+(bit,): p*(i if bit else d-i)
                    for word, p in dist.items() for bit in (0, 1)}
                   for i, dist in enumerate(records)]
        deltas = {word: sum((-1)**i*comb(d, i)*dist[word]
                            for i, dist in enumerate(records)) for word in records[0]}
        require(all(value == (0 if r < d else (-1)**sum(word)*factorial(d))
                    for word, value in deltas.items()), "order threshold")
        compared += len(deltas)
    gap = abs(F(deltas[(1,)*d], 2**(d-1)*d**d))
    if d >= 2:
        means = [sum(start[j][i+2]*F(i, d) for i in range(d+1)) for j in (0, 1)]
        require(means == [F(1, 2)]*2 and means[0]**d == means[1]**d, "redraw defeats contrast")
        require(means[0] == means[1] and gap > 0, "copies vs replication")
    return dict(d=d, trace_classes=len(set(signature)), autonomous_classes=n,
                product_ranks=ranks, ordered_cells=compared, all_heads_gap=str(gap))


def cube(n):
    worlds = list(product(range(2), repeat=n))
    rows = []
    for j in range(n):
        faces = [w[:j]+w[j+1:] for w in worlds]
        for f in set(faces):
            rows.append([int(s == f) for s in faces])
    require(len(rank_basis(rows)) == len(worlds)-1, "one hidden direction")
    # All one-corner deletions test for extra directions.
    for i in range(len(worlds)):
        require(len(rank_basis([r[:i]+r[i+1:] for r in rows])) == len(worlds)-1, "missing corner")
    return len(worlds)


def weighted_innovations():
    count = 0
    for weights in [(1, 1, 1), (2, 3, 7), (11, 1, 5)]:
        a, b, c = (F(w, sum(weights)) for w in weights)
        for x, y, z in product(range(-2, 3), repeat=3):
            mu, u = a*x+b*y+c*z, (a*x+b*y)/(a+b)
            raw = a*x*x+b*y*y+c*z*z
            require(raw == mu**2+(a+b)*c*(u-z)**2+a*b/(a+b)*(x-y)**2, "weighted Haar")
            count += 1
    return count


def audit():
    # Fixed environment coins vs actual common mark.
    worlds = list(product((0, 1), repeat=2))
    raw = [tuple((i, i ^ b) for i in range(2)) for b in (0, 1)]
    require(set(raw[0]).isdisjoint(raw[1]) and all(
        sorted(x[j] for x in s) == [0, 1] for j in (0, 1) for s in raw), "paired witness")
    eq = lambda w: w[0] == w[1]
    zero = [w for w in worlds if w[0]-w[1] == 0]
    require(len({eq(w) for w in zero}) == 1 and len({sum(w) for w in zero}) == 2
            and len({eq(w) for w in worlds}) == 2, "zero and quantizer")
    return dict(chains=[parity_chain(i) for i in range(1, 11)],
                corner_deletions=sum(cube(i) for i in range(2, 6)),
                weighted=weighted_innovations(), exact_zero=zero)


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True))
