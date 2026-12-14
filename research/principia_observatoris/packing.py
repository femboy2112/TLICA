"""D2-D3. Compare backward counting against explicit message assignments."""
from collections import defaultdict
from itertools import product, permutations
import json


def verdict(levels, sizes):
    slots = dict.fromkeys(levels[-1], 1)
    causal = True
    for t in reversed(range(len(sizes))):
        demand = defaultdict(int)
        deg = defaultdict(int)
        prev = levels[t-1] if t else [None]*len(levels[t])
        edges = set(zip(prev, levels[t]))
        if len(edges) != len(slots):
            raise ValueError("non-nested cells or malformed tree")
        for parent, child in edges:
            demand[parent] += slots[child]
            deg[parent] += 1
        causal &= max(deg.values()) <= sizes[t]
        slots = {p: (n+sizes[t]-1)//sizes[t] for p, n in demand.items()}
    return slots[None] == 1, causal


def brute(levels, sizes):
    # One world per final cell. A deterministic exact encoder assigns distinct
    # full words to these worlds. At each tick test all prefix collisions.
    feasible = False
    for words in permutations(product(*(range(m) for m in sizes)), len(levels[-1])):
        causal = True
        for t, labels in enumerate(levels, 1):
            prefixes = [word[:t] for word in words]
            pairs = set(zip(prefixes, labels))
            if len(pairs) != len(set(prefixes)):
                break
            causal &= len(pairs) == len(set(labels))
        else:
            feasible = True
            if causal:
                return True, True
    return feasible, False


def splits(n, prefix=(0,)):
    if len(prefix) == n:
        yield prefix
    else:
        for k in range(max(prefix)+2):
            yield from splits(n, prefix+(k,))


def audit():
    tally = defaultdict(int)
    def trial(levels, sizes):
        answer = verdict(levels, sizes)
        if answer != brute(levels, sizes):
            raise AssertionError((levels, sizes))
        tally["both" if answer[1] else "early_only" if answer[0] else "neither"] += 1
        return answer
    for n in range(1, 5):
        leaves = tuple(range(n))
        for middle in splits(n):
            for sizes in product(range(1, 4), repeat=2):
                trial([middle, leaves], sizes)
            for parent in splits(max(middle)+1):
                first = tuple(parent[i] for i in middle)
                for sizes in product((1, 2), repeat=3):
                    trial([first, middle, leaves], sizes)
    tree = [(0, 0, 0, 1), (0, 1, 2, 3)]
    if (trial(tree, (2, 2)) != (False, False) or trial(tree, (3, 2)) != (True, False)
            or trial([(0, 0, 1, 1), tree[1]], (2, 2)) != (True, True)):
        raise AssertionError("prefix or anticipation mutant")
    try:
        verdict([(0, 1), (0, 0)], (2, 2))
    except ValueError:
        pass
    else:
        raise AssertionError("forgetting accepted")
    return dict(tally, comparisons=sum(tally.values()), malformed_rejected=1)


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True))
