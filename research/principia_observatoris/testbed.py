#!/usr/bin/env python3
"""Exact synthetic two-observer experiment. No network, third-party packages or data."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
import sys


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def rejects(f, label):
    try:
        f()
    except ValueError:
        return label
    raise AssertionError("mutant escaped: " + label)


@lru_cache(None)
def profile(actor, h, bypass=None):
    """Two directed modes. Enumerate all rooted cuts, check by explicit path flows."""
    rho = []
    for mode in range(2):
        base = {"A": (Q(1, 8), Q(1, 2)), "B": (Q(1, 4), Q(1, 8))}[actor][mode]
        if mode == 0 and bypass is not None:
            if not 0 <= bypass <= 1:
                raise ValueError("capacity outside unit interval")
            base = bypass
        weight = Q(0)
        for _ in range(h):
            alpha = Q(1, 2) if mode == 0 else Q(1, 4)
            weight += alpha * (1 - weight)
        edges = {("I", "p"): 1, ("p", "x"): weight, ("I", "q"): base, ("q", "x"): 1}
        cuts = [{"I"}, {"I", "p"}, {"I", "q"}, {"I", "p", "q"}]
        flow = min(sum(w for (u, v), w in edges.items() if u in s and v not in s)
                   for s in cuts)
        require(flow == base + weight, "cut vs two disjoint path flows")
        rho.append(flow / (1 + flow))
    return tuple(rho)


def readings(world, partner, context):
    y, j, c, u = world
    r = y ^ c
    return dict(R=r, D=r, J=j, K=c ^ (partner & context), Z=u)


def transport(packet, expected):
    stamp, key, raw = packet
    if stamp != expected:
        raise ValueError("mismatched mark or frame")
    _, _, partner, context = stamp
    return key, raw ^ (partner & context)


def trace(world, actions, budget, h, failures=0, consent=True, channel=True, frame=(1, 1),
          erase_keyed_result=False):
    """Physical forward replay. Only the instrument reads the hidden state."""
    stamp = ("instrument-v1", "event-7", *frame)
    raw = readings(world, *stamp[-2:])
    a, b, journal = {}, {}, []
    for clock, op in enumerate(actions, 1):
        if clock > budget:
            raise ValueError("deadline")
        if op in ("R", "Z") and op not in a:
            a[op] = raw[op]
        elif op == "D" and "R" in a and op not in a:
            a[op] = a["R"]
        elif op == "J" and op not in b:
            b[op] = raw[op]
        elif op == "K" and "J" in b and op not in b:
            b[op] = raw[op]
            if erase_keyed_result:
                del b[op]
        elif op == "P":
            h += 1
        elif (op == "T" and consent and channel and "K" in b and "C" not in a
              and profile("B", h)[0] >= Q(1, 2)):
            if failures:
                failures -= 1
            else:
                a["J"], a["C"] = transport((stamp, b["J"], b["K"]), stamp)
        else:
            raise ValueError("illegal move " + op)
        journal.append([clock, op, budget - clock, h, dict(a), dict(b)])
    return dict(mark=stamp, steps=journal)


def partition(rows, fields):
    """Independent equality tests by grouping and by enumerating unordered pairs."""
    groups = defaultdict(list)
    for w, r in rows:
        groups[tuple(r[f] for f in fields)].append(w)
    m = sum(len(g) * (len(g) - 1) // 2 for g in groups.values())
    y = all(len({w[0] for w in g}) == 1 for g in groups.values())
    s = all(len({w[1:] for w in g}) == 1 for g in groups.values())
    pairs = [(a, b) for (a, x), (b, z) in combinations(rows, 2)
             if all(x[f] == z[f] for f in fields)]
    require((m, y, s) == (len(pairs), all(a[0] == b[0] for a, b in pairs),
                          all(a[1:] == b[1:] for a, b in pairs)), "pair audit")
    return dict(M=m, blocks=len(groups), Y=y, source=s)


def contrast(cells, n):
    expected = set(product(range(2), repeat=n))
    if set(cells) != expected:
        raise ValueError("incomplete or alien cell")
    return sum((-1) ** (n - sum(bits)) * cells[bits] for bits in expected)


def ablations(rows, frame):
    # R and its D copy are a single family. J is required to produce K.
    results = {}
    for bits in product([0, 1], repeat=4):
        fields = "".join(f for f, bit in zip("RJKZ", bits) if bit)
        legal = fields if "J" in fields else fields.replace("K", "")
        # B's J remains private unless K can be acquired and the packet sent.
        local = legal if "K" in legal else legal.replace("J", "")
        actions = legal + ("T" if "K" in legal else "")
        for world, readings_at_source in rows:
            run = trace(world, actions, len(actions), 2, frame=frame)
            received = run["steps"][-1][4] if actions else {}
            expected = {f: readings_at_source[f] for f in local if f != "K"}
            if "K" in local:
                expected["C"] = world[2]
            require(received == expected, "rerun vs A's physical journal")
        results[bits] = dict(post=partition(rows, fields), pooled=partition(rows, legal),
                             at_A=partition(rows, local))
        for key in ("Y", "source"):
            require(results[bits]["pooled"][key] == results[bits]["at_A"][key],
                    "unreported local vs pooled certificate difference")
        if "J" in legal and "K" not in legal:
            require(results[bits]["pooled"]["M"] < results[bits]["at_A"]["M"],
                    "private J leaked into A's journal")
    for key in ("Y", "source"):
        cells = {k: int(v["at_A"][key]) for k, v in results.items()}
        active = (0, 1, 2) if key == "Y" else (1, 2, 3)
        selected = {tuple(k[i] for i in active): x for k, x in cells.items()
                    if k[3 if key == "Y" else 0] == 0}
        require(contrast(selected, 3) == 1 and contrast(cells, 4) == 0, "family contrast")
    joint = {k: int(v["at_A"]["Y"] and v["at_A"]["source"]) for k, v in results.items()}
    require(contrast(joint, 4) == 1, "joint contrast")
    require(partition(rows, "R") == partition(rows, "RD") == partition(rows, "D"),
            "copy null")
    gains = {f: results[(0,) * 4]["post"]["M"] - partition(rows, f)["M"] for f in "RJZ"}
    require(gains["Z"] > max(gains["R"], gains["J"]), "greedy strict winner")
    return dict(gains=gains, cells={"".join(map(str, k)): v for k, v in results.items()})


def optimize(rows, p, task, bypass=None):
    """Enumerate legal schedules and erasure branches. Detect certificates from fibers."""
    @lru_cache(None)
    def certified(flags):
        seen = sorted((flags & set("RDZ")) | (set("JK") if "T" in flags else set()))
        fibers = defaultdict(set)
        for world, obs in rows:
            value = {"Y": world[0], "source": world[1:], "joint": world}[task]
            fibers[tuple(obs[f] for f in seen)].add(value)
        sizes = set(map(len, fibers.values()))
        require(len(sizes) == 1, "nonuniform certificate success across transcripts")
        return sizes == {1}

    @lru_cache(None)
    def best(t, h, flags=frozenset()):
        if certified(flags):
            return Q(1)
        if not t:
            return Q(0)
        options = [Q(0)]
        if profile("B", h, bypass)[0] < Q(1, 2):
            options.append(best(t - 1, h + 1, flags))
        for op, needs in (("R", ""), ("D", "R"), ("Z", ""), ("J", ""), ("K", "J")):
            if op not in flags and set(needs) <= flags:
                options.append(best(t - 1, h, flags | {op}))
        if "K" in flags and "T" not in flags and profile("B", h, bypass)[0] >= Q(1, 2):
            options.append(p * best(t - 1, h, flags)
                           + (1 - p) * best(t - 1, h, flags | {"T"}))
        return max(options)
    return best


def deadline(rows):
    records = []
    for p, task in product((Q(0), Q(1, 3), Q(1)), ("Y", "source", "joint")):
        best = optimize(rows, p, task)
        for h in range(4):
            d = max(0, 2 - h)
            values = []
            for t in range(9):
                power = max(0, t - 3 - d - int(task == "joint"))
                value = best(t, h)
                require(value == 1 - p ** power, "deadline law")
                values.append(str(value))
            if task == "Y":
                require(best(3 + d, h, frozenset("Z")) == 0, "greedy can recover")
                if p != 1:
                    require(best(4 + d, h) > 0, "null optimal gain")
            records.append([str(p), task, h, values])
    return records


def matched_history(rows):
    """Change only the second path in mode one, with one practice mark already paid."""
    records = []
    for s in (Q(0), Q(1, 8), Q(1, 5), Q(1, 4), Q(1, 2), Q(1)):
        best = optimize(rows, Q(0), "Y", bypass=s)
        values = [best(t, 1) for t in range(9)]
        require(values == [int(t >= 4 and s * 2 ** (1 + t - 4) >= 1) for t in range(9)],
                "second-path capacity vs common history")
        records.append(dict(capacity=str(s), rho=str(profile("B", 1, s)[0]),
                            success_by_budget=list(map(int, values))))
    return records


def retries():
    """Third check via full erasure words, with a common-cause failure control."""
    w = (0, 1, 1, 2)
    loss = Q(1, 3)
    summary = []
    for count in range(1, 6):
        success = [Q(0), Q(0)]
        marginals = [[Q(0), Q(0)] for _ in range(count)]
        for bits in product((0, 1), repeat=count):
            iid = loss ** sum(bits) * (1 - loss) ** (count - sum(bits))
            shared = loss if all(bits) else Q(0) if any(bits) else 1 - loss
            erased = bits.index(0) if 0 in bits else count
            log = trace(w, "RJK" + "T" * min(count, erased + 1), 3 + count, 2,
                        failures=erased)
            for model, mass in enumerate((iid, shared)):
                if "C" in log["steps"][-1][4]:
                    success[model] += mass
                for t, bit in enumerate(bits):
                    marginals[t][model] += bit * mass
        require(all(row == [loss, loss] for row in marginals), "matched erasure marginals")
        require(success == [1 - loss ** count, 1 - loss], "hidden dependence")
        summary.append([count, *map(str, success)])
    return summary


def pathway(tools, contact, focus, attempted, sent, access=True):
    """Restricted to raw-only, repeat and repeat-plus-calibration decompositions."""
    closure = set(tools)
    if "R" not in closure or (set("JKT") <= closure and "D" not in closure):
        raise ValueError("outside the specified layered verification convention")
    contact = Q(contact)
    for need, add in (("RD", "repeat"), ("JKT", "calibration")):
        if set(need) <= closure:
            closure.add(add)
    probes = closure & {"repeat", "calibration"}
    if not access:
        probes.discard("calibration")
    executed = set()
    if attempted and "D" in sent:
        executed.add("repeat")
    if attempted and "C" in sent:
        executed.add("calibration")
    require(executed <= probes, "result without access")
    audit = {"closure": sorted(closure), "Q": sorted(probes), "executed": sorted(executed),
             "kappa": str(contact), "rho_A": list(map(str, profile("A", 1))), "A": True}
    if "repeat" not in closure:
        return dict(audit, phi="undefined", mu=None)
    ext = "calibration" in closure
    mass = contact * focus if "calibration" in probes else Q(0)
    mu = (1 / (1 + mass), mass / (1 + mass))
    audit.update(mu=list(map(str, mu)), n=3 if ext else 2, attempt=attempted)
    if "repeat" not in executed or (mass and "calibration" not in executed):
        return dict(audit, phi="withheld")
    repeat = int(sent["D"] == sent["R"])
    eps = mu[0] * (1 - repeat) + mu[1] * sent.get("C", 0)
    require(0 <= eps < 1, "out of phi domain")
    return dict(audit, phi={"epsilon": str(eps), "depth": audit["n"]})


def controls(rows):
    w = (0, 1, 1, 2)
    log = trace(w, "RDZJKPPTT", 9, 0, failures=1)
    sent = log["steps"][-1][4]
    require("C" not in log["steps"][-2][4] and sent["C"] == 1, "erasure/retry")
    # A sees Z before B takes K. A learns J and C only on successful delivery.
    def compatible_with_A(step):
        record = log["steps"][step - 1][4]
        return [x for x, r in rows if x[2] == 0 and all(
            (x[2] if key == "C" else r[key]) == value for key, value in record.items())]

    sizes = {str(i): len(compatible_with_A(i)) for i in range(1, 10)}
    require(list(sizes.values()) == [28, 28, 4, 4, 4, 4, 4, 4, 0]
            and {x[0] for x in compatible_with_A(8)} == {1}, "omitted generator")
    rejects(lambda: pathway("RJKT", 1, 1, True, {"R": 0, "C": 0}),
            "calibration-only decomposition must be out of scope")
    cases = {"no_verifier": ("R", 1, 1, False, {}),
             "copy_only": ("RD", 1, 1, True, {k: sent[k] for k in "RD"}),
             "no_focus": ("RDJKT", 1, 0, True, {k: sent[k] for k in "RD"}),
             "withheld": ("RDJKT", 1, 1, False, {}),
             "erased": ("RDJKT", 1, 1, True, log["steps"][-2][4]),
             "executed": ("RDJKT", 1, 1, True, sent),
             "weak_contact": ("RDJKT", Q(1, 2), 1, True, sent)}
    profiles = {k: pathway(t, Q(c), f, a, s) for k, (t, c, f, a, s) in cases.items()}
    require([v["phi"] for v in profiles.values()] == [
        "undefined", {"epsilon": "0", "depth": 2}, {"epsilon": "0", "depth": 3},
        "withheld", "withheld", {"epsilon": "1/2", "depth": 3},
        {"epsilon": "1/3", "depth": 3}], "path/measure collision")
    profiles["no_access"] = pathway("RDJKT", Q(1), 1, True,
                                    {k: sent[k] for k in "RD"}, access=False)
    dormant, blocked = profiles["no_focus"], profiles["no_access"]
    require(dormant["Q"] != blocked["Q"] and dormant["mu"] == blocked["mu"]
            and dormant["closure"] == blocked["closure"], "access vs weighting")
    rejected = [
        rejects(lambda: trace(w, "K", 1, 2), "unpaid key"),
        rejects(lambda: trace(w, "RJKT", 3, 2), "deadline"),
        rejects(lambda: trace(w, "RJKT", 4, 1), "premature relay"),
        rejects(lambda: trace(w, "RJKT", 4, 2, consent=False), "no permission"),
        rejects(lambda: trace(w, "RJKT", 4, 2, channel=False), "no channel"),
        rejects(lambda: transport((("v0", 0, 1, 1), 1, 1), log["mark"]), "cross-event"),
        rejects(lambda: contrast({(0, 0): 1}, 2), "missing cells")]
    # Erasing a paid B record blocks a delayed return despite unchanged A records.
    require(log["steps"][3][4] == log["steps"][6][4], "unexpected disclosure")
    rejected.append(rejects(lambda: trace(w, "RDZJKPPT", 8, 0, erase_keyed_result=True),
                            "no retained K"))
    return dict(journal=log, path=profiles, rejected=rejected,
                wrong_model={"assumed_c": 0, "claimed_y": 1, "actual_y": w[0],
                             "A_candidates_by_tick": sizes})


def experiment():
    panels = {}
    for k, n in ((2, 3), (3, 5), (4, 7)):
        worlds = list(product(range(2), range(k), range(2), range(n)))
        frames = list(product(range(2), repeat=2))
        if k == 2:
            frames.remove((1, 1))
        cells, raw = {}, []
        for partner, context in frames:
            rows = [(w, readings(w, partner, context)) for w in worlds]
            failures = Counter()
            for w, r in rows:
                stamp = ("instrument-v1", "event-7", partner, context)
                j, c = transport((stamp, r["J"], r["K"]), stamp)
                y = r["R"] ^ c
                simple = int((r["R"] != r["K"]) != (partner == context == 1))
                require((y, j, c, r["Z"]) == w and simple == y, "transport or simple rival")
                # Separate lookup tables guard against matching encoder/decoder errors.
                rr = ((0, 1), (1, 0))[w[0]][w[2]]
                kk = ((0, 1), (0, 1), (0, 1), (1, 0))[2 * partner + context][w[2]]
                require(r == dict(R=rr, D=rr, J=w[1], K=kk, Z=w[3]), "raw table")
                event = trace(w, "RJKZT", 5, 2, frame=(partner, context))
                require(event["steps"][-1][4] == dict(R=rr, C=w[2], J=w[1], Z=w[3]),
                        "legal trace vs static channel")
                failures["copy"] += int(r["R"] != y)
                failures["no_frame"] += int((r["R"] ^ r["K"]) != y)
                raw.append(" ".join(map(str, (*w, partner, context, r["R"], r["D"],
                                             r["J"], r["K"], r["Z"], c, y))))
            require(2 * failures["copy"] == len(rows), "copy baseline")
            if partner == context == 1:
                for (y, j, c, u), r in rows:
                    # Same public setting 11, rival convention v=c there.
                    alt = dict(R=(1 - y) ^ (1 - c), D=(1 - y) ^ (1 - c),
                               J=j, K=1 - c, Z=u)
                    require(alt == r, "unknown-frame alias")
            cells[partner, context] = failures["no_frame"]
        require(sum(cells.values()) == (0 if k == 2 else len(worlds)), "frame mutation")
        if k > 2:
            require(contrast(cells, 2) == len(worlds), "partner by context interaction")
        # Orientation flips an entire binary column, preserving the partition.
        panels[f"{k}x{n}"] = dict(raw=raw, worlds=len(worlds),
                                   frame_errors={str(a) + str(b): e for (a, b), e in cells.items()},
                                   families=ablations(rows, frames[-1]), optimum=deadline(rows))
    return dict(panels=panels, controls=controls(rows), retries_iid_shared=retries(),
                matched_history=matched_history(rows),
                raw_columns="y j c u partner context R D J K Z corrected_c recovered_y",
                optimum_columns="p task h values_by_budget_0_through_8",
                profile_B=[list(map(str, profile("B", h))) for h in range(4)])


if __name__ == "__main__":
    report = experiment()
    body = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--emit"]:
        sys.stdout.write(body)
    elif sys.argv[1:]:
        raise SystemExit("usage: testbed.py [--emit]")
    else:
        require(Path(__file__).with_suffix(".json").read_text(encoding="utf8") == body,
                "receipt mismatch")
        panels = report["panels"].values()
        print("PASS testbed:", sum(len(x["raw"]) for x in panels), "world-frame rows,",
              sum(len(x["optimum"]) * 9 for x in panels), "deadline comparisons,",
              len(report["controls"]["rejected"]), "rejected mutations")
