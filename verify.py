"""Rational certificate for all brightnesses 1 to 4. No floating point."""

from fractions import Fraction as Q
from math import comb
from pathlib import Path
from csv import reader

M = 20000
den = 10**7
degree = 32


def require(test):
    if not test:
        raise ValueError("certificate inequality or format failed")


def partial(x, order=1):
    """Sum x^i/(i!)^order and a majorant of its positive tail."""
    term = total = Q(1)
    for j in range(1, degree + 1):
        term *= x / j**order
        total += term
    ratio = x / (degree + 1) ** order
    require(0 <= ratio < 1)
    return total, term * ratio / (1 - ratio)


def circle(s, key):
    # The optimal radial threshold is in [a,b].
    require(den <= key < 4 * den)
    a = Q(key, den)
    b = a + Q(1, den)
    target, rem = partial(s)
    require(sum(partial(s * a, 2)) < target)
    require(partial(s * b, 2)[0] > target + rem)
    # D(s)=Pr(1<=Pois(a)<=Pois(s)) at the lower cut, up to 1/den.
    term_a = term_s = Q(1)
    running = total = Q(0)
    for j in range(1, degree + 1):
        term_a *= a / j
        term_s *= s / j
        running += term_a
        total += running * term_s
    return total / partial(s + a)[0] + rem + Q(1, den)


def ceil_power(x, m):
    require(0 < x < 1)
    scale = 1 << 128

    # Repeated squaring rounded upwards on a fixed grid.
    def ceil(a, b):
        return (a + b - 1) // b

    z = ceil(x.numerator * scale, x.denominator)
    y = scale
    for bit in bin(m)[2:]:
        y = ceil(y * y, scale)
        if bit == "1":
            y = ceil(y * z, scale)
    return Q(y, scale)


def present(n, m):
    b = 9 * n / 10
    q = 1 / (1 + b)
    p = (n + 1) / (20200 + n)
    h = 1 - p + p * q
    u = p * q / h
    return (
        q
        * ceil_power(h, M - 1)
        * sum(
            (1 - q) ** j * sum(comb(M - 1, i) * comb(j, i) * u**i for i in range(j + 1))
            for j in range(m)
        )
    )


def certify(rows):
    require(len(rows) == 192)
    bounds = [Q(1)] * 3
    for idx, (key, m) in enumerate(rows):
        require(type(m) is int and type(key) is int and 1 <= m <= 9)
        left = Q(64 + idx, 64)
        r = left + Q(1, 64)
        null = 1 - (9 * r / (10 + 9 * r)) ** m
        bound = (null - present(left, m) - circle(r, key)) / 2
        k = idx // 64
        require(bound > Q((23, 18, 13)[k], 1000))
        require(m == 2 + sum(idx >= cut for cut in (24, 57, 87, 114, 138, 162, 183)))
        bounds[k] = min(bounds[k], bound)
    return [int(10**8 * x) for x in bounds]


def load():
    with Path(__file__).with_name("certificate.csv").open(newline="") as f:
        return [tuple(map(int, row)) for row in reader(f)]


if __name__ == "__main__":
    rows = load()
    print("192 boxes, floors of certified bounds times 10^8:", certify(rows))
    for bad in (
        rows[:-1],
        [(rows[0][0] + 5, rows[0][1])] + rows[1:],
        [(rows[0][0], 1)] + rows[1:],
        list(reversed(rows)),
    ):
        try:
            certify(bad)
        except ValueError:
            continue
        raise AssertionError("accepted damaged certificate")
    print(
        "Rejected omitted box, incorrect radial cut, poor count threshold, reversed rows"
    )
