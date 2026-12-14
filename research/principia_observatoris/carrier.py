"""C1-C4 finite checks. No inputs or file writes. Python 3 standard library."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations, product
import json


def require(condition, *case):
    if not condition:
        raise AssertionError(case)


def phi(tier, depth=None, probes=()):
    """Exact affine terms a + b*delta as lexicographic rational pairs."""
    if tier == "intrinsic":
        return ("outside",)
    if tier == "core":
        return ("core", 1, -1)
    if tier != "empirical":
        raise ValueError(tier)
    if depth is None:
        return ("undefined",)
    if not isinstance(depth, int) or depth < 1:
        raise ValueError("depth")
    if sum(w for w, _ in probes) != 1 or any(w < 0 for w, _ in probes):
        raise ValueError("measure")
    if any(score is None for _, score in probes):
        return ("incomplete",)
    if any(not 0 <= score <= 1 for _, score in probes):
        raise ValueError("score")
    error = sum(w * (1 - score) for w, score in probes)
    if (error, depth) > (1, 0):
        raise ValueError("negative phi")
    return ("empirical", 1-error, -depth)


def contact(sources, chi):
    if sources is None:
        return "undefined", 0
    if not sources:
        return "empty", 0
    return "mapped", max(chi[n] for n in sources)


def write(w, alpha, beta):
    return min(F(1), max(F(0), (1-beta)*w + alpha*(1-w)))


def typed_controls():
    tags = [phi("intrinsic"), phi("core"), phi("empirical"),
            phi("empirical", 1, [(1, None)]),
            phi("empirical", 1, [(1, 1)]), phi("empirical", 2, [(1, 1)])]
    require(len(set(tags)) == 6 and tags[1][1:] == tags[4][1:] > tags[5][1:])
    require(tags[2][0] == "undefined" and tags[3][0] == "incomplete")
    require(phi("empirical", 2, [(F(1, 3), 0), (F(2, 3), 1), (0, 0)])
            == ("empirical", F(2, 3), -2))
    bad = [(0, [(1, 1)]), (1, [(1, 0)]), (1, [(0, 1)]), (1, [(1, 2)])]
    for d, probes in bad:
        try:
            phi("empirical", d, probes)
        except ValueError:
            continue
        raise AssertionError((d, probes))
    chi = {"lid": 1, "inside": 0}
    zeros = [contact(s, chi) for s in (None, (), ("inside",))]
    require(len(set(zeros)) == 3 and all(z == 0 for _, z in zeros))
    require(contact(("lid", "inside"), chi) == ("mapped", 1))
    statuses = set(product((0, 1), (tags[2], tags[4])))
    require(len(statuses) == 4)
    # The two maps for a single root-to-content edge are focus*contact
    # and (1-focus)*contact. At full contact they set and clear respectively.
    def replay(order):
        w = F(0)
        for focus in order:
            w = write(w, focus, 1-focus)
        return w
    order = [replay((1, 0)), replay((0, 1))]
    require(order == [0, 1])
    half = write(F(0), F(1, 2), F(0))
    require(half == F(1, 2) and half/(1+half) == F(1, 3))
    return dict(phi=tags, invalid_inputs_rejected=len(bad),
                contact=zeros, availability_path_cases=len(statuses), order=order)


def box():
    """Unfold a marked finite experiment. Two paths can coalesce after erasure."""
    # Single uncertain preparation represented by two crossed environment bits.
    # Outside state = time, contents, overlay, journal. The history tree keeps
    # raw edge marks even when the accessible journal is erased.
    root = (0, None, None, ())
    def step(x):
        t, bit, overlay, j = x
        if t == 0:
            return {("prepare", b, o): (("lid", b, o), (1, b, o, ("lid",)))
                    for b, o in product(range(2), repeat=2)}
        if t == 1:
            return {a: (("lid", a), (2, bit, overlay, j+("lid",)))
                    for a in ("look", "repeat")}
        if t == 2:
            return {"inspect": (("raw", bit ^ overlay),
                                (3, bit, overlay, j+(bit ^ overlay,))),
                    "decline": (("hold",), (3, bit, overlay, j))}
        if t == 3:
            return {"erase": (("erase",), (4, bit, overlay, ()))}
        return {}

    def inside(x):
        t, _, _, j = x
        return (t, j, "window" if t == 2 else None)

    def external(x):
        # The cost and path are derived from outside data. Red may indicate
        # direct sight or an uncalibrated overlay. Inside never receives this tag.
        t, _, overlay, journal = x
        if t == 0:
            return (x, None)
        pressure = int(t == 1)
        focus = 1
        association = write(F(0), F(1, 2), 0)
        rho = association / (1 + association)
        source = ("overlay" if overlay else "contents",)
        observed = t == 3 and journal[-1] != "lid"
        chi = {source[0]: int(observed)}
        score = phi("empirical")
        if t == 2:
            score = phi("empirical", 1, [(1, None)])
        if observed:
            score = phi("empirical", 1, [(1, 1)])
        return x, (pressure, focus, rho, contact(source, chi), score)

    # Independent outside traversal.
    todo, system = [root], {}
    while todo:
        x = todo.pop()
        if x not in system:
            system[x] = step(x)
            todo.extend(y for _, y in system[x].values())
    # Unfold, then reconstruct the quotient using the supplied endpoint map.
    tree, projection = {}, {(): root}
    pending = [()]
    while pending:
        word = pending.pop()
        x = projection[word]
        tree[word] = {}
        for event, (receipt, y) in system[x].items():
            child = word + (event,)
            projection[child] = y
            tree[word][event] = (receipt, child)
            pending.append(child)
    reduct, policies = {}, {}
    for word, extensions in tree.items():
        x = projection[word]
        row = {a: (receipt, projection[child])
               for a, (receipt, child) in extensions.items()}
        require(reduct.setdefault(x, row) == row)
        if x != root:
            # The experimenter, not the inside policy, chooses preparation.
            require(policies.setdefault(inside(x), set(row)) == set(row))
        # Independent closed form on event words, including alternative
        # paths to the same endpoint. No calls to step or the tree builder.
        if not word:
            require(x == root)
            continue
        t = len(word)
        _, b, o = word[0]
        seen = t == 3 and word[2] == "inspect"
        journal = ("lid",)*min(2, t) if t < 4 else ()
        if seen:
            journal += (int(b != o),)
        expected = ("undefined",)
        if t == 2:
            expected = ("incomplete",)
        if seen:
            expected = ("empirical", 1, -1)
        evidence = (int(t == 1), 1, F(1, 3), ("mapped", int(seen)), expected)
        require(external(x) == ((t, b, o, journal), evidence))
        require(inside(x) == (t, journal, "window" if t == 2 else None))
    require(reduct == system and len(tree) > len(system))
    reds = [x for x in system if x[0] == 3 and x[-1][-1] == 1]
    require(len({inside(x) for x in reds}) == 1 and {x[1] for x in reds} == {0, 1})
    require({x[1] for x in reds if x[2] == 0} == {1})
    # Treating a hidden veto as a readable menu would disclose the overlay.
    pre = [x for x in system if x[0] == 2]
    require(len({inside(x) for x in pre}) == 1)
    menus = [set(system[x]) - ({"inspect"} if x[2] else set()) for x in pre]
    require("inspect" in set.union(*menus) and "inspect" not in set.intersection(*menus))
    require(len({external(x)[1][3:] for x in reds}) == 1)
    return dict(words=len(tree), outside=len(system), inside=len(set(map(inside, system))),
                raw_red_origins=[x[1:3] for x in sorted(reds)],
                common_commands_under_veto=sorted(set.intersection(*menus)))


def classify(items):
    table = {}
    return tuple(table.setdefault(x, len(table)) for x in items)


def refine(labels, rows):
    """Transition cell = None (refusal), or (output, destination)."""
    ids = classify(labels)
    for depth in range(len(labels)):
        nxt = classify((label, tuple(None if cell is None else (cell[0], ids[cell[1]])
                                     for cell in row))
                       for label, row in zip(labels, rows))
        if nxt == ids:
            return ids, depth
        ids = nxt
    raise AssertionError("too many strict splits")


def distinguish(i, j, labels, rows):
    """Direct shortest distinguishing suffix. Revisited pairs need no retest."""
    pending, seen = deque([(i, j, ())]), set()
    while pending:
        x, y, word = pending.popleft()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        if labels[x] != labels[y]:
            return word
        for a, (left, right) in enumerate(zip(rows[x], rows[y])):
            if left is None or right is None:
                if left != right:
                    return word+(a,)
                continue
            if left[0] != right[0] or labels[left[1]] != labels[right[1]]:
                return word+(a,)
            pending.append((left[1], right[1], word+(a,)))
    return None


def comparison():
    counts = Counter()
    # Every 3-state, 2-event partial successor table, with a deterministic
    # rotation of reader pairs. This is not every possible observation map.
    for index, arrows in enumerate(product((None, 0, 1, 2), repeat=6)):
        ids = []
        for view in ((0,), (1,), (0, 1)):
            def read(i):
                return tuple((index >> (3*k+i)) & 1 for k in view)
            labels = tuple(map(read, range(3)))
            rows = [[None if y is None else
                     (tuple((index >> (6 + 3*k + i)) & 1 for k in view), y)
                     for y in arrows[2*i:2*i+2]] for i in range(3)]
            classes, depth = refine(labels, rows)
            longest = 0
            for i, j in combinations(range(3), 2):
                witness = distinguish(i, j, labels, rows)
                require((witness is None) == (classes[i] == classes[j]), index, i, j)
                longest = max(longest, len(witness or ()))
                counts["suffix_comparisons"] += 1
            require(longest == depth)
            ids.append(classes)
        s, f, joint = ids
        require(classify(zip(s, f)) == joint)
        counts["joint_tables"] += 1
        counts["strict_subproducts"] += int(len(set(joint)) < len(set(s))*len(set(f)))
    # Mutants erasing legality, edge output or a new joint-only read.
    for rows in ([[None], [(0, 1)]], [[(0, 0)], [(1, 1)]]):
        require(distinguish(0, 1, (0, 0), rows) == (0,))
        require(refine((0, 0), rows)[0] == (0, 1))
    require(refine((0, 0), [[], []])[0] == (0, 0))
    return dict(counts)


def code_exhaustion():
    """All partitions of eight states. Direct tests independent of refinement."""
    def enumerate_codes(prefix):
        if len(prefix) == 8:
            yield prefix
        else:
            for y in range(max(prefix)+2):
                yield from enumerate_codes(prefix+(y,))

    # An isolated swap is involutive so words of length 0 or 1 suffice.
    # Compositions add the two-step test 'swap 1,2 then swap 0,1'.
    states = list(product((0, 1), repeat=3))
    handoff, composed = Counter(), Counter()
    total = 0
    for word in enumerate_codes((0,)):
        total += 1
        size = len(set(word))
        if len({(code, a, b) for code, (a, b, _) in zip(word, states)}) == size:
            handoff[size] += 1
        if len({(code, a, b, c) for code, (a, b, c) in zip(word, states)}) == size:
            composed[size] += 1
    require(total == 4140 and min(handoff) == 4 and min(composed) == 8)
    return dict(partitions=total, handoff=handoff, composed=composed)


def switching():
    out = []
    for n in range(3, 9):
        states = range(2**n)
        labels = tuple(s & 1 for s in states)
        def swap(s, j):
            different = ((s >> j) & 1) != ((s >> (j+1)) & 1)
            return s ^ ((3 << j) if different else 0)
        rows = [[(0, swap(s, j)) for j in range(n-1)] for s in states]
        single = [refine(labels, [[row[j]] for row in rows])[0] for j in range(n-1)]
        code = classify(zip(*single))
        closed, depth = refine(labels, rows)
        require(code == classify(s & 3 for s in states))
        require([len(set(p)) for p in single] == [4]+[2]*(n-2))
        require(depth == n-1 and len(set(closed)) == 2**n)
        # Direct tests, independent of partition refinement. Route each requested
        # register to the front by a concrete word of adjacent swaps.
        signatures = set()
        for s in states:
            answers = []
            for k in range(n):
                x = s
                for j in reversed(range(k)):
                    x = rows[x][j][1]
                answers.append(labels[x])
            require(sum(b << k for k, b in enumerate(answers)) == s)
            signatures.add(tuple(answers))
        require(len(signatures) == len(set(closed)))
        require(code[0] == code[4] and closed[0] != closed[4])
        require(distinguish(0, 4, labels, rows) == (1, 0))
        out.append(dict(n=n, isolated=[len(set(p)) for p in single],
                        handoff=len(set(code)), composed=len(signatures),
                        extra_bits=(len(signatures)-1).bit_length() -
                                   (len(set(code))-1).bit_length(), depth=depth))
    return out


if __name__ == "__main__":
    result = dict(typed=typed_controls(), reduct=box(), joint=comparison(),
                  composition=switching(), three_bit_codes=code_exhaustion(), status="PASS")
    print(json.dumps(result, default=str, sort_keys=True, indent=2))
