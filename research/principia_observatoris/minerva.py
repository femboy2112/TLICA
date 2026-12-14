"""Finite checks of the public T2 and T4 models, independent of any product."""
from collections import Counter, defaultdict
from itertools import product
import json


# W = 0 unverified, 1 reported, 2 inferred, 3 established. D = 1 resolved.
# This is a representation of order only. No bit operation creates a witness.
FRAMES = ("actual", "fictional", "hypothetical", "rehearsal", "out-of-character")
ADMITTED = [(w, d) for w, d in product(range(4), range(2)) if d or w != 3]


def require(ok, *case):
    if not ok:
        raise AssertionError(case)


def below(a, b):
    # Direct order diagram, independent of the bitwise implementation.
    return a[1] <= b[1] and (a[0] == b[0] or a[0] == 0 or b[0] == 3)


def meet(a, b):
    return a[0] & b[0], min(a[1], b[1])


def cite(records, live):
    """Rows carry a reference, availability, fence, frame, grade and witness flag."""
    if not records:
        return None
    frames = set()
    grade = (3, 1)
    for ref, status, fence, mode, wd, witnessed in records:
        if (status != "present" or fence != live or mode not in FRAMES
                or wd not in ADMITTED or (wd[0] == 3 and not witnessed)):
            return None
        frames.add(mode)
        grade = meet(grade, wd)
    if len(frames) != 1:
        return None
    return tuple(row[0] for row in records), frames.pop(), grade


def warrant():
    tally = Counter()
    for a, b in product(ADMITTED, repeat=2):
        lower = [x for x in ADMITTED if below(x, a) and below(x, b)]
        maxima = [x for x in lower if all(below(y, x) for y in lower)]
        require(maxima == [meet(a, b)], a, b)
        for c in ADMITTED:
            require(meet(meet(a, b), c) == meet(a, meet(b, c)), a, b, c)
            tally["associative_triples"] += 1
        for m, n in product(FRAMES, repeat=2):
            left = ("A", "present", 1, m, a, a[0] == 3)
            right = ("B", "present", 1, n, b, b[0] == 3)
            answer = cite([left, right], 1)
            if m != n:
                require(answer is None and not any(k == m and k == n for k in FRAMES))
                tally["mixed_rejected"] += 1
            else:
                require(answer == (("A", "B"), m, maxima[0]))
                derived = meet(answer[2], (2, 1))
                require(derived[0] != 3 and below(derived, answer[2]))
                tally["same_frame"] += 1
    base = ("A", "present", 1, "actual", (3, 1), True)
    require(cite([], 1) is None and cite([base, base], 1)[2] == (3, 1))
    for status in ("absent", "unavailable", "withheld-budget", "withheld-consent",
                   "withheld-eligibility", "stale"):
        require(cite([base, ("B", status, None, None, None, None)], 1) is None)
        tally["nonpresent_rejected"] += 1
    for bad in (base[:4] + ((3, 0), True), base[:5] + (False,),
                base[:2] + (0,) + base[3:]):
        require(cite([bad], 1) is None)
        tally["bad_grade_witness_or_fence"] += 1
    require(meet((1, 1), (2, 1)) == (0, 1))
    return dict(tally)


def undo():
    tally = Counter()
    # All initial families and pairs of known add batches, including overlaps.
    for n in range(6):
        universe = range(1 << n)
        for a, b in product(universe, repeat=2):
            touched = a | b
            preimages = defaultdict(set)
            for before in universe:
                after = (before | a) | b
                preimages[after].add(before)
                restored = (after & ~touched) | (before & touched)
                require(restored == before and (restored | a) == (before | a))
                require((after | a) == after)
                naive = after & ~touched
                require((naive == before) == (before & touched == 0))
                tally["naive_changed"] += naive != before
                tally["traces"] += 1
            bits = bin(touched).count("1")
            require({len(s) for s in preimages.values()} == {2**bits})
            tally["batch_pairs"] += 1
    # One approved active member, scalar displacement +1 at base 0.
    old = 1
    require((old | 1) & ~1 == 0 and old != 0)
    # A saturated scalar can hide removal of an existing member.
    def visible(family):
        return min(1, bin(family).count("1"))
    require(visible(3) == visible(3 & ~1) and 3 != (3 & ~1))
    return dict(tally)


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "T2": warrant(), "T4": undo()}, sort_keys=True))
