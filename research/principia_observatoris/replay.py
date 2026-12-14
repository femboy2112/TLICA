"""Independent Python audit of O-11. No calls to the original program."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path


def audit():
    counts = Counter()

    def check(label, predicate):
        if not predicate:
            raise AssertionError(label)
        counts[label] += 1

    # Compare attainable Boolean circuits with a partition-cardinality formula.
    bits = list(product(range(2), repeat=4))
    yes = 0
    for a, b in product(bits, repeat=2):
        joint = list(zip(a, b))
        decodable = {tuple(f[2*i+j] for i, j in joint) for f in bits}
        for y in bits:
            functional = len(set(zip(joint, y))) == len(set(joint))
            check("target_factorization", (y in decodable) == functional)
            yes += functional

    def table(rows, cols):
        return Counter(tuple(row[c] for c in cols) for row in rows)

    laws = [[(x, x ^ b) for x in (0, 1)] * 2 for b in (0, 1)] + [list(product(range(2), repeat=2))]
    check("paired_marginals", len({tuple(sorted(l)) for l in laws}) == 3
          and all(table(l, (i,)) == {(0,): 2, (1,): 2} for l in laws for i in range(2)))
    cubes = [[(x, y, x ^ y ^ b) for x, y in laws[-1]] for b in (0, 1)]
    check("triple_parity", set(cubes[0]).isdisjoint(cubes[1]) and all(
        table(c, cols) == Counter(laws[-1]) for c in cubes for cols in combinations(range(3), 2)))
    # Each coordinate flip pairs opposite coefficients on every line.
    signs = {t: (-1)**sum(t) for t in product(range(2), repeat=3)}
    check("triple_null_contrast", all(signs[t] == -signs[t[:i]+(1-t[i],)+t[i+1:]]
                                        for t in signs for i in range(3)))

    for a, b, c, d in product(range(-1, 2), repeat=4):
        dc = F((a+b+c+d)**2, 4)
        coarse = F((a+b-c-d)**2, 4)
        fine = F((a-b)**2+(c-d)**2, 2)
        energy = a*a+b*b+c*c+d*d
        check("nested_projection", energy - dc - fine == coarse)
        check("haar_ledger", energy == dc + coarse + fine)
    bad = 0
    for d, f, w, h in product(range(-3, 4), range(-3, 4), range(5), range(-2, 3)):
        # Forward four-point interpolation, exact through degree three.
        y = [(d+(f-2*d)*i)**2 * (w+h*i) for i in range(4)]
        derivative = F(-11*y[0]+18*y[1]-9*y[2]+2*y[3], 6)
        frozen = 2*d*w*(f-2*d)
        check("variable_weight_derivative", derivative == frozen + h*d*d)
        bad += derivative != frozen

    # Direct observation strings to first halt or revisit, with illegal stop.
    obs = [0, 0, 1, 0]
    def trace(i, depth):
        if i == 3:
            return (0, "stop")
        if not depth:
            return (obs[i], "enabled")
        return (obs[i], "enabled") + trace(2 if i in (0, 2) else 3, depth-1)
    check("future_safe_split", trace(0, 0) == trace(1, 0) and trace(0, 1) != trace(1, 1))
    check("legality_split", obs[1] == obs[3] and trace(1, 0) != trace(3, 0))
    check("stable_partition", all(len({trace(i, n) for i in range(4)}) == 4 for n in (1, 2, 4)))
    restricted = set(obs[:2])
    check("wrong_source_control", restricted == {0} and obs[2] not in restricted)
    ref = json.loads((Path(__file__).resolve().parents[1] /
                      "principia_observatoris_cucc_2026-12-14/receipt.json").read_text())
    if dict(counts) != ref["counts"] or sum(counts.values()) != ref["total"] or not bad:
        raise AssertionError("O-11 receipt mismatch or insensitive derivative control")
    return dict(counts=counts, total=sum(counts.values()), factorizable=yes, frozen_metric_rejections=bad)


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True))
