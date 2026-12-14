"""Synthetic D1–D6 witnesses. Print one deterministic JSON record, no file writes."""
import json
from math import atanh, comb, exp, isclose, sqrt, tanh


def require(condition, *case):
    if not condition:
        raise AssertionError(case)


def positive_root(gain):
    """Bisect the nonzero positive branch at zero field, gain > 1."""
    require(gain > 1, gain)
    lo, hi = 0.0, 1.0
    for _ in range(64):
        mid = (lo + hi) / 2
        if tanh(gain * mid) > mid:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def scalar(gain, field, state, memory=0.4, rate=0.2):
    """Convex allocation and two independent arc updates over 400 fast units."""
    m, g = state
    s, f = (1 + g) / 2, (1 - g) / 2
    step = 0.05
    for _ in range(8000):
        u = (gain - memory) * m + memory * (s - f) + field
        p = (1 + m) / 2
        alpha, beta = rate * step * p, rate * step * (1 - p)
        s = (1 - beta) * s + alpha * (1 - s)
        f = (1 - alpha) * f + beta * (1 - f)
        m = (1 - step) * m + step * tanh(u)
    require(abs(s + f - 1) < 1e-12 and abs(s - f - m) < 1e-7, s, f, m)
    require(abs(atanh(m) - gain * m - field) < 1e-7, m)
    return m, s - f


def quasistatic():
    gain = 1.4
    fold = sqrt(1 - 1/gain)
    critical = gain * fold - atanh(fold)
    fields = [-0.25, -0.1, 0, 0.1, 0.25, 0.1, 0, -0.1, -0.25]
    rows = []
    for memory in (0.4, 0.0):
        state = (0, 0)
        path = []
        for field in fields:
            state = scalar(gain, field, state, memory)
            path.append(round(state[0], 6))
        require(path[3] < 0 < path[7] and path[4] > 0 > path[8], path)
        rows.append(path)
    require(rows[0] == rows[1], rows)
    require(abs(scalar(0.7, 0, (0.6, 0.6))[0]) < 1e-8, "subcritical")
    require(scalar(gain, 0, (0, 0))[0] == 0, "symmetric null")
    return {"J": gain, "fold_field_magnitude": round(critical, 6),
            "fields": fields, "m_b_0.4": rows[0], "m_b_0": rows[1]}


def network():
    """Four agents. Equal states within groups close exactly on the two-group model."""
    rows = []
    memory, rate, step = 0.4, 0.2, 0.05
    for cross in (0.1, 0.25):
        within = 1.6 - cross - memory
        matrix = [[(within if i//2 == j//2 else cross) / 2
                   for j in range(4)] for i in range(4)]
        x = positive_root(1.6 - 2*cross)
        multiplier = 1.6 * (1 - x*x)
        for bias in (0.02, -0.02):
            m = [x + bias, x + bias, -x + bias, -x + bias]
            initial = m.copy()
            g = m.copy()
            for _ in range(6000):
                u = [sum(c * z for c, z in zip(row, m)) + memory * y
                     for row, y in zip(matrix, g)]
                g = [y + step * rate * (z - y) for z, y in zip(m, g)]
                m = [z + step * (tanh(v) - z) for v, z in zip(u, m)]
            split = m[0] * m[-1] < 0
            require(split == (multiplier < 1), cross, bias, m)
            target = ([x, x, -x, -x] if split else
                      [positive_root(1.6) * (1 if bias > 0 else -1)] * 4)
            require(max(abs(z - t) for z, t in zip(m, target)) < 1e-6, m)
            rows.append({"cross": cross, "transverse_gain": round(multiplier, 6),
                         "initial_m": [round(z, 6) for z in initial],
                         "final_m": [round(z, 6) for z in m]})
    return rows


def passage(n, gain):
    """Independent birth/death recurrence vs stationary-tail formula, continuous time."""
    mid = n // 2
    start = round(n * (1 + positive_root(gain)) / 2)
    require(n % 2 == 0 and mid < start <= n, n, start)
    tail = step_time = via_tail = via_rates = 0.0
    for k in range(n, mid, -1):
        m = 2*k/n - 1
        weight = comb(n, k) * exp(n * gain * m*m/2)
        tail += weight
        up = (n-k) * (1+tanh(gain * (m+1/n))) / 2
        down = k * (1-tanh(gain * (m-1/n))) / 2
        step_time = (1 + up * step_time) / down
        via_logit = k / (1 + exp(2 * gain * (m-1/n)))
        formula = tail / (weight * via_logit)
        require(isclose(step_time, formula, rel_tol=1e-11), n, k)
        if k <= start:
            via_tail += formula
            via_rates += step_time
    require(isclose(via_tail, via_rates, rel_tol=1e-11), n)
    return {"slots": n, "start_k": start, "mean_time_to_tie": round(via_rates, 5)}


def filter_run(rate, steps_per_unit):
    """Midpoint integration of the lagged correction, retaining the last 100 units."""
    def velocity(m, y):
        return tanh(1.5 * (m-y)) - m, rate * (m-y)

    m, y = 0.1, 0
    step = 1 / steps_per_unit
    low, high, rises = 1.0, -1.0, 0
    for k in range(300 * steps_per_unit):
        dm, dy = velocity(m, y)
        dm, dy = velocity(m + step*dm/2, y + step*dy/2)
        old = m
        m, y = m + step*dm, y + step*dy
        if k >= 200 * steps_per_unit:
            low, high = min(low, m), max(high, m)
            rises += (old <= 0 < m and dm > 0.01)
    return {"rate": rate, "steps_per_unit": steps_per_unit,
            "range": [round(low, 5) or 0, round(high, 5) or 0],
            "rising_crossings_slope_above_0.01": rises}


def receipt():
    traces = [filter_run(rate, steps) for rate in (0.25, 1.0) for steps in (50, 100)]
    for row in traces:
        lo, hi = row["range"]
        rises = row["rising_crossings_slope_above_0.01"]
        if row["rate"] < 0.5:
            require(lo < -0.25 and hi > 0.25 and rises >= 5, row)
        else:
            require(lo == hi == rises == 0, row)
    for coarse, fine in zip(traces[::2], traces[1::2]):
        require(all(abs(x-y) < 0.001 for x, y in zip(coarse["range"], fine["range"])),
                coarse, fine)
    rivals = [(0.5, -0.5), (-0.5, 0.5)]
    projected = [(-x + tanh(2*x) - y + tanh(0.5*y))/2 for x, y in rivals]
    require(projected[0] > 0 > projected[1], projected)
    return {"status": "PASS", "scope": "synthetic, no human data",
            "D2": quasistatic(), "D3": network(),
            "D4": [passage(n, 1.4) for n in (16, 32, 64, 128)],
            "D5": traces, "D6_zero_mean_derivatives": [round(x, 6) for x in projected]}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True, allow_nan=False))
