"""192-bit Arb check for all 128 brightness cells. No floating-point inputs."""

from flint import arb as A, ctx
from functools import lru_cache
from pathlib import Path

ctx.prec = 192
M = 400000
cells = 64
panels = 4


def require(condition):
    if not condition:
        raise ValueError("invalid policy or insufficient certified margin")


def series(t):
    # A(t) with argument given as the positive square root
    require(t > 0)
    return (2 * t).bessel_i(0)


def poisson_sum(s, r):
    # finite nonnegative part of V(s,r)
    a = b = A(1)
    total = running = A(0)
    for j in range(1, 40):
        a *= r / j
        b *= s / j
        running += a
        total += b * running
    return (-s - r).exp() * total


@lru_cache(None)
def genie(i):
    n = 1 + A(i) / cells
    lo = A(1)
    hi = A(4)
    e = n.exp()
    require(series((lo * n).sqrt()) < e < series((hi * n).sqrt()))
    for _ in range(40):
        mid = (lo + hi) / 2
        v = series((mid * n).sqrt())
        if v < e:
            lo = mid
        else:
            require(v > e)
            hi = mid
    # Poisson tail after 39 at mean <=2 is below 1e-32.
    return poisson_sum(n, lo) + (hi - lo) + A("1e-32")


@lru_cache(None)
def point(j):
    r = A(1) / 4 + (A(j) + A(1) / 2) / (64 * panels)
    return r, (-r).exp()


@lru_cache(None)
def factors(case, code):
    eta, a = [(A(1) / 4, A(1) / 80), (A(1) / 2, A(1) / 20)][case]
    b = eta * a
    c = (b * (1 + a) * (M - 1) / (400200 + a)).sqrt()
    w = 1 + b - c * c / (M - 1)
    h = A(abs(code) - 1) / 128 * (1 if code > 0 else -1)
    return (
        c,
        h * c / w,
        (-(h * h + c * c) / w).exp() / w,
        (-h * h / (1 + b)).exp() / (1 + b),
    )


def endpoint(case, row, i):
    a = A(1) / (80 if case == 0 else 20)
    n = 1 + A(i) / cells
    u = (M * n - (M - 1) * a) / (400200)
    require(A("0.9") < u < 2)
    c = factors(case, 1)[0]
    total = A(0)
    for k, code in enumerate(row):
        if code == -1:
            continue
        _, shift, factor, null = factors(case, code)
        for j in range(k * panels, (k + 1) * panels):
            r, e = point(j)
            root = (r * u).sqrt()
            y = (-u - r).exp()
            if code == 1:
                total += y * series(root) - e
            else:
                quiet = y * factor * series(root + shift) - e * null
                total += quiet if code > 0 else y * series(root) - e - quiet
    dx = A(1) / (64 * panels)
    score = poisson_sum(u, A(4)) + total * dx
    error = (c / 2 + c * c) / (M - 1) + 22 * (A(15) / 4) * dx**2 / 24
    return score - error - genie(i)


def verify(rows):
    require(len(rows) == 128)
    worst = [A(1), A(1)]
    for j, row in enumerate(rows):
        case, i = divmod(j, cells)
        require(
            len(row) == 240 and all(type(x) is int and 1 <= abs(x) <= 129 for x in row)
        )
        value = (
            min(endpoint(case, row, i), endpoint(case, row, i + 1))
            - A(1) / (4 * cells**2)
        ) / 2
        require(value > A(["0.0002", "0.0024"][case]))
        worst[case] = min(value, worst[case])
    return worst


if __name__ == "__main__":
    rows = [
        list(map(int, row.split(",")))
        for row in Path("policy.csv").read_text().splitlines()
    ]
    for damaged in (
        rows[:-1],
        [[0] * 240] + rows[1:],
        [[1] * 240] + rows[1:],
        [[-x for x in rows[0]]] + rows[1:],
    ):
        try:
            verify(damaged)
        except ValueError:
            continue
        raise AssertionError("damaged policy passed")
    print("Rejected missing box, invalid codes, constant and reversed decisions")
    print("Minimum lower bounds (eta=1/4, 1/2):", *[x.str(12) for x in verify(rows)])
