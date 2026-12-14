"""Finite public-prefix synthesis and independent timing/filter checks."""
from functools import cache
from fractions import Fraction as F
from itertools import product

WORLDS = tuple(product((0, 1), repeat=3))


def local(w, actor, masked=False):
    x, y, c = w
    if actor == "B":
        return y ^ c
    return (x ^ c) if masked else (x, c)


def terminal(cell, strong):
    for actor in "AB":
        record = {}
        for w in cell:
            x, y, c = w
            target = (x ^ y, c) if strong else x ^ y
            if record.setdefault(local(w, actor), target) != target:
                return False
    return True


@cache
def wins(cell, schedule, strong, mask):
    """Enumerate binary local tables at each public prefix, up to complement."""
    if not schedule:
        return terminal(cell, strong)
    sender = schedule[0]
    keys = [local(w, sender, mask) for w in cell]
    alphabet = sorted(set(keys))
    for tail in product((0, 1), repeat=len(alphabet)-1):
        table = dict(zip(alphabet, (0, *tail)))
        blocks = [tuple(w for w, k in zip(cell, keys) if table[k] == bit)
                  for bit in (0, 1)]
        if all(wins(b, schedule[1:], strong, mask) for b in blocks if b):
            return True
    return False


def wake_check():
    n = 0
    # Count recursion versus explicit queue with tagged release dates.
    for arrivals in product(range(3), repeat=4):
        for capacity in product(range(3), repeat=4):
            queue = []
            for t in range(4):
                queue.extend([t]*arrivals[t])
                del queue[:capacity[t]]
                backlog = max(sum(arrivals[k:t+1])-sum(capacity[k:t+1])
                              for k in range(t+2))
                if backlog != len(queue):
                    raise AssertionError((arrivals, capacity, t))
                later = queue[:]
                for end in range(t, 4):
                    if end > t:
                        later.extend([end]*arrivals[end])
                        del later[:capacity[end]]
                    if (not any(i <= t for i in later)) != (
                            sum(capacity[t+1:end+1]) >= backlog):
                        raise AssertionError("deadline")
                    n += 1
    return n


def receipt():
    rows = {}
    for size in range(5):
        for word in product("AB", repeat=size):
            schedule = "".join(word)
            results = []
            for strong, masked in product((False, True), repeat=2):
                got = wins(WORLDS, schedule, strong, masked)
                expected = ("B" in schedule and schedule.count("A") >= 1+strong
                            and not (strong and masked))
                if got != expected:
                    raise AssertionError((schedule, strong, masked))
                results.append(int(got))
            rows[schedule or "none"] = results
    # Compare using the wrong version against actual receipt, retaining both.
    raw = []
    for x, y, c in WORLDS:
        v = y ^ c
        raw.append([x, y, c, v, x ^ c ^ v, x ^ (1-c) ^ v])
        if raw[-1][-2:] != [x ^ y, 1-(x ^ y)]:
            raise AssertionError("transport")
    p, r = F(3, 4), F(1, 5)
    drift = []
    for b in (F(0), F(1, 6), F(1, 3)):
        # Independent uniform counters realize retention and review sampling.
        total = 0
        for sign, review, keep in product(range(4), range(6), range(5)):
            total += 1 if sign >= 3 else -int(review < 6*b or keep == 0)
        slope = F(total, 120)
        if slope != 1-p-p*(b+(1-b)*r):
            raise AssertionError("selection")
        drift.append(str(slope))
    return {"schedule_columns": ["decision", "masked decision", "strong", "masked strong"],
            "schedules": rows, "x_y_c_v_decision_stale": raw,
            "deadline_queries": wake_check(), "drift_in_log_units": drift}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), sort_keys=True, indent=2))
