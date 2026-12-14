"""Exact synthetic witnesses for IMPRINTING.md. Standard library only."""
from fractions import Fraction as F
from itertools import product
import json


def require(test, context):
    if not test:
        raise AssertionError(context)


def implant(g, x, rate=F(1, 4)):
    """Update both root edges separately, then reconstruct the signed reading."""
    def edge(sign):
        w = (1 + sign*g) * F(1, 2)
        alpha = rate * (1 + sign*x) / 2
        beta = rate * (1 - sign*x) / 2
        return (1-beta)*w + alpha*(1-w)

    left, right = edge(1), edge(-1)
    require(left + right == 1 and min(left, right) >= 0, (left, right))
    return left - right


def action(g):
    return int(g >= F(1, 2)) - int(g <= -F(1, 2))


def history():
    # Raw input is the signed target in the declared local basis.
    histories = 0
    for word in product((-1, 0, 1), repeat=6):
        g = F(0)
        for x in word:
            g = implant(g, x)
        predicted = sum(x*F(3, 4)**j / 4 for j, x in enumerate(reversed(word)))
        require(predicted == g, (word, predicted, g))
        histories += 1

    # Fast centered target is g. It is held over the tick before the write.
    traced = []
    for first in (0, 1):
        g = z = F(0)
        raw = []
        for x in (first, 1, 1):
            z = (z + 7*g) / 8
            g = implant(g, x)
            raw.append([x, str(g), str(z), action(g)])
        traced.append(raw)
    require(traced[0][0][2:] == traced[1][0][2:], traced)
    require([r[-1][1] for r in traced] == ['7/16', '37/64'], traced)
    require([r[-1][-1] for r in traced] == [0, 1], traced)
    return dict(six_tick_words=histories, columns=['x', 'g_next', 'z_next', 'action_next'],
                hidden_memory=traced)


def social():
    # Units of 1/4. Rows are receivers, columns are sources.
    W = [[3, 1, 0, 0], [3, 0, 1, 0], [0, 3, 0, 1], [0, 0, 2, 2]]
    examples = []
    for sign, dose, cut in product((1, -1), (2, 3), (False, True)):
        g = [sign * (1 - F(3, 4)**dose)] + [F(0)]*3
        transitions = []
        for t in range(17):
            acts = list(map(action, g))
            aligned = [sign*y for y in acts]
            if not transitions or transitions[-1]['action'] != acts:
                transitions.append(dict(t=t, g=list(map(str, g)), action=acts, aligned=aligned))
            write = [F(sum(a*y for j, (a, y) in enumerate(zip(row, acts))
                           if not (cut and j == 0)), 4) for row in W]
            g = [implant(v, x) for v, x in zip(g, write)]
        expected = [1, 1, 1, 0] if dose == 3 and not cut else [0]*4
        require(aligned == expected, (sign, dose, cut, transitions))
        examples.append(dict(sign=sign, dose=dose, remove_source_one=cut,
                             changes=transitions))
    return dict(W_quarters=W, full_factorial=examples)


def evolve(rows, seeds, neutral):
    """Three nodes. g is represented by integral numerators and a common scale."""
    scale = 2
    v = [scale*int(i in seeds) for i in range(3)]
    for _ in range(9):
        y = [2*a >= scale for a in v]
        # Each entry of W is 0 or 1/2. No threshold closure used here.
        v = [3*a + (0 if i in neutral else
                    sum(y[j] for j in rows[i])*(scale//2)) for i, a in enumerate(v)]
        scale *= 4
    return {i for i, a in enumerate(v) if 2*a >= scale}


def networks():
    nodes = set(range(3))
    sets = [set(i for i in nodes if mask & (1 << i)) for mask in range(8)]
    n = on = off = cleared = weak_mutants = strict_mutants = 0
    for rows in product(sets[:-1], repeat=3):
        n += 1
        # Enumerate all supporting and all closed supersets, without using time.
        supports = [u for u in sets if all(rows[i] & u for i in u)]
        closed = [u for u in sets if all(len(rows[i] & u) <= 1 for i in nodes-u)]
        for seed in supports:
            prediction = nodes.intersection(*(u for u in closed if seed <= u))
            observed = evolve(rows, seed, set())
            require(prediction == observed, (rows, seed, observed, prediction))
            on += 1
            # A weak ignition test incorrectly adds a node at equality.
            weak_mutants += any(rows[i] & observed for i in nodes-observed)
        for neutral in sets:
            survives = set().union(*(u for u in supports if u.isdisjoint(neutral)))
            observed = evolve(rows, nodes, neutral)
            require(survives == observed, (rows, neutral, observed, survives))
            off += 1
            cleared += not observed
            # A strict survival test removes a member at equality.
            strict_mutants += any(len(rows[i] & observed) == 1 for i in observed)
    require(n == 343 and off == 2744 and min(weak_mutants, strict_mutants) > 0,
            (n, on, off, weak_mutants, strict_mutants))
    return dict(networks=n, ignition=on, undo=off, cleared=cleared,
                weak_ignition_disagreements=weak_mutants,
                strict_survival_disagreements=strict_mutants)


def rewrite():
    cells = []
    for slack, capacity, enact, ticks in product((0, 1), (False, True),
                                                   (False, True), (2, 3)):
        fires = slack > 0 and capacity and enact
        g = F(1)
        for _ in range(ticks):
            g = implant(g, 0 if fires else action(g))
        after = implant(g, action(g))
        require((action(after) == 0) == (fires and ticks == 3), (g, after))
        cells.append([slack, capacity, enact, ticks, str(g), str(after)])
    return dict(columns=['slack', 'capacity', 'request', 'ticks', 'release', 'one_later'],
                cells=cells)


def response():
    trace = []
    g = F(3, 7)
    for _ in range(4):
        q = 1 / (1 + g*g)
        require(q == 1 / (1 + (-g)**2), g)
        x = int(g >= F(1, 3) and q >= F(4, 5))
        trace.append([str(g), str(q), x])
        g = implant(g, x)
    require(trace[:2] == [['3/7', '49/58', 1], ['4/7', '49/65', 0]]
            and trace[:2] == trace[2:] and g == F(3, 7), trace)
    return dict(g_q_x=trace, two_step_slope='9/16')


def receipt():
    return dict(history=history(), social=social(), networks=networks(), rewrite=rewrite(), response=response())


if __name__ == '__main__':
    print(json.dumps(receipt(), sort_keys=True, indent=2))
