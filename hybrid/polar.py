"""Separate quadrature: phase grid, radial Simpson integral and gamma CDFs."""

from functools import lru_cache
from math import factorial
from pathlib import Path
from flint import arb as F, ctx

ctx.prec = 224
# 32 nodes; exploit the reflection symmetry.
cosines = [(F.pi() * k / 16).cos() for k in range(17)]


def avg(vals):
    return (2 * sum(vals) - vals[0] - vals[-1]) / 32


@lru_cache(None)
def coherent(i):
    s = 1 + F(i) / 64
    left = F(1)
    right = F(4)
    for _ in range(64):
        r = (left + right) / 2
        if (2 * (s * r).sqrt()).bessel_i(0) < s.exp():
            left = r
        else:
            right = r
    assert (
        (2 * (s * left).sqrt()).bessel_i(0)
        < s.exp()
        < (2 * (s * right).sqrt()).bessel_i(0)
    )
    return (
        1
        - (-right).exp()
        - (-s).exp()
        * sum(
            s**j / factorial(j) * left.gamma_lower(j + 1, regularized=1)
            for j in range(50)
        )
    )


@lru_cache(None)
def test(case, code):
    eta = F(case + 1) / 4
    a = F(1) / [80, 20][case]
    k = F(1) / 200
    c = (k * eta * a * (a + 1) * 399999 / (2001 + k * a)).sqrt()
    h = F(abs(code) - 1) / 128
    if code < 0:
        h = -h
    if abs(code) == 1:
        val = F(int(code > 0))
        return val, [val] * 17, c
    v = 1 + a * eta
    w = v - c * c / 399999
    no = (-h * h / v).exp() / v
    yes = [(-(h * h + c * c - 2 * h * c * t) / w).exp() / w for t in cosines]
    if code < 0:
        no = 1 - no
        yes = [1 - p for p in yes]
    return no, yes, c


@lru_cache(None)
def data(case, i):
    a = F(1) / [80, 20][case]
    u = ((1 + F(i) / 64) * 400000 - 399999 * a) / 200 / 2001
    cut = F(4)
    # lower bound the alternative tail by conditioning on Poisson index
    tail = (-u).exp() * sum(
        u**j / factorial(j) * cut.gamma_upper(j + 1, regularized=1) for j in range(50)
    )
    return u.sqrt(), tail - (-cut).exp()


@lru_cache(None)
def nodes(k):
    left = (F(1) / 4 + F(k) / 64).sqrt()
    r = (F(1) / 4 + F(k + 1) / 64).sqrt()
    return left, (left + r) / 2, r


def score(case, i, row):
    y, tail = data(case, i)
    for k, code in enumerate(row):
        if code == -1:
            continue
        p0, p1, c = test(case, code)

        def density(x):
            signal = avg(
                [
                    p * (-x * x - y * y + 2 * x * y * t).exp()
                    for p, t in zip(p1, cosines)
                ]
            )
            return 2 * x * (signal - p0 * (-x * x).exp())

        left, m, r = nodes(k)
        tail += (r - left) * (density(left) + 4 * density(m) + density(r)) / 6
    c = test(case, 1)[2]
    err = (c / 2 + c * c) / 399999
    err += F(3) / 2 / 4 / 64**4
    err += 4 * 2 * F(4) ** 32 / factorial(32) / (1 - F(4) / 33)
    return (tail - err - coherent(i) - F(1) / 16384) / 2


rows = [
    list(map(int, r.split(","))) for r in Path("policy.csv").read_text().splitlines()
]
assert len(rows) == 128
for case in (0, 1):
    worst = F(1)
    for i, row in enumerate(rows[case * 64 : case * 64 + 64]):
        assert len(row) == 240 and all(1 <= abs(v) <= 129 for v in row)
        worst = min(worst, score(case, i, row), score(case, i + 1, row))
    print("Phase grid and Simpson, efficiency", (case + 1) / 4, worst.str(14))
    assert worst > F(["0.0002", "0.0024"][case])
