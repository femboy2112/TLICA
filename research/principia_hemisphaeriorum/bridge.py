"""Four ordered checks and a deadline. Exact fractions, no fitted observations."""
from fractions import Fraction as F
from itertools import product, permutations

WORDS = tuple(product((-1, 1), repeat=2))


def law(bias, copy=0):
    p = {s: (1 + s*bias) * F(1, 2) for s in (-1, 1)}
    return [p[s] * (copy*(s == t) + (1-copy)*p[t]) for s, t in WORDS]


def failure(a, b, q):
    if a[0] != a[1] or b[0] != b[1]:
        return 0
    return 1 if a == b else 1-q


def independent(x, y, q, copy=0):
    return sum(p*r*failure(a, b, q)
               for a, p in zip(WORDS, law(x, copy))
               for b, r in zip(WORDS, law(y, copy)))


def transport(x, y):
    """Enumerate all 3x3 couplings in units of 1/16, merging the two mixed words.

    Return counts of both repeating and of all four agreeing. Mixed words can
    be split back evenly conditionally, with no change in payoff.
    """
    def counts(z):
        a, b, c, d = law(z)
        masses = [16*a, 16*d, 16*(b+c)]
        if any(v.denominator != 1 for v in masses):
            raise ValueError("unsupported grid")
        return list(map(int, masses))
    a, b, c = counts(x)
    d, e, f = counts(y)
    for i in range(min(a, d)+1):
        for j in range(min(a-i, e)+1):
            for k in range(min(b, d-i)+1):
                for l in range(min(b-k, e-j)+1):
                    if a-i-j + b-k-l <= f:
                        yield (i+j+k+l, i+l)


def require(value):
    if not value:
        raise ArithmeticError("bridge comparison failed")


def receipt():
    grid = [F(i, 2) for i in range(-2, 3)]
    gates = [F(0), F(1, 2), F(2, 3), F(4, 5), F(6, 7), F(1)]
    n = 0
    robust = {}
    for x, y in product(grid, repeat=2):
        cells = tuple(transport(x, y))
        n += len(cells)
        for q in gates:
            expected = ((2-q)*(1+x*x)*(1+y*y)+4*q*x*y)/8
            require(independent(x, y, q) == expected)
            for r in (F(0), F(1, 3), F(1)):
                dx, dy = ((1+r+(1-r)*z*z)/2 for z in (x, y))
                require(independent(x, y, q, r) == (1-q/2)*dx*dy+q*x*y/2)
            worst = max(((1-q)*a+q*b)/16 for a, b in cells)
            t = min(abs(x), abs(y))
            lower = (1-q)*(1+t*t)/2 + q*(1-t)**2/4
            require(worst >= lower >= (1-q)/(2-q))
            if x == 1 and y <= 0:
                require(worst == lower)
            if x == -y:
                require(worst == (1-q)*(1+t*t)/2 + q*(1-t)**2/2)
            robust[str(q)] = max(robust.get(str(q), 0), 1-worst)
    for q in gates:
        # A deterministic first person forces a unique coupling.
        require(independent(1, -q/(2-q), q) == (1-q)/(2-q))
        for perm in permutations(WORDS):
            pairs = list(zip(WORDS, perm))
            loss = sum(F(failure(a, b, q)) for a, b in pairs)/4
            mono = sum((a[0] == a[1] and b[0] == b[1]) for a, b in pairs)
            signs = sum(sum(a)*sum(b) for a, b in pairs)
            delta = (1-q/2)*(F(mono, 4)-F(1, 4)) + q*signs/32
            require(loss - independent(0, 0, q) == delta)
    return {
        "independent_grid": len(grid)**2*len(gates),
        "copy_grid": 3*len(grid)**2*len(gates),
        "integer_couplings": n, "permutation_gate_cases": 24*len(gates),
        "robust_success_grid": {k: str(v) for k, v in robust.items()},
        "robust_success_continuous": {str(q): str(1/(2-q)) for q in gates},
        "balanced_partial_full_loss_at_4_5": [
            str(((2-F(4, 5))*(1+u)**2-4*F(4, 5)*u)/8)
            for u in (0, F(1, 3), 1)],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), sort_keys=True, indent=2))
