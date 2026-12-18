"""Independent 256-bit check. Does not read certificate.csv."""

from flint import arb as A, ctx
from math import factorial

ctx.prec = 256
M = 20000
switches = [0, 24, 57, 87, 114, 138, 162, 183]


def bound(s):
    a, c = A(1), A(4)

    def score(r):
        return (-s).exp() * (2 * (r * s).sqrt()).bessel_i(0)

    assert score(a) < 1 < score(c)
    for _ in range(80):
        b = (a + c) / 2
        if score(b) < 1:
            a = b
        else:
            assert score(b) > 1
            c = b
    # Noncentral CDF at a, lower bound: omit a positive tail.
    lower = (-s).exp() * sum(
        s**j / factorial(j) * a.gamma_lower(j + 1, regularized=1) for j in range(60)
    )
    return 1 - (-c).exp() - lower


def alternative(n, m):
    b = 9 * n / 10
    tilt = b - b * (n + 1) / (20200 + n)
    r = b / (1 + b)
    v = tilt / (1 + tilt)
    coeff = [(1 + tilt) ** (M - 1) / (1 + b) ** M]
    # P'/P=M r/(1-rz)−(M-1)v/(1-vz)
    for i in range(1, m):
        coeff.append(
            sum((M * r**k - (M - 1) * v**k) * coeff[i - k] for k in range(1, i + 1)) / i
        )
    assert min(coeff) > 0
    return sum(coeff)


bands = [[], [], []]
for i in range(192):
    n = 1 + A(i) / 64
    s = n + A(1) / 64
    m = 1 + sum(i >= j for j in switches)
    b = 9 * s / 10
    null = sum(b**j / (1 + b) ** (j + 1) for j in range(m))
    g = (null - alternative(n, m) - bound(s)) / 2
    assert g > A([23, 18, 13][i // 64]) / 1000
    bands[i // 64].append(g)
for k, values in enumerate(bands):
    print(k + 1, k + 2, min(values).str(14))
print(
    "192 independent tests using original pgf, Bessel functions and incomplete gamma integrals OK"
)
