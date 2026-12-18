"""Additional checks on the two analytic theorems; not used for certification."""

from flint import arb as A, ctx
from math import factorial

# Test a finite count against an independent recursion in the regime of Theorem 3.
ctx.prec = 3072
s = A(2)
a, c = A(1), A(4)
for _ in range(200):
    t = (a + c) / 2
    p = (2 * (s * t).sqrt()).bessel_i(0)
    if p < s.exp():
        a = t
    else:
        assert p > s.exp()
        c = t
r = (a + c) / 2
u = 2 * (s * r).sqrt()
deriv = (r / s).sqrt() * (-s - r).exp() * u.bessel_i(1)
# V(s,r) at the midpoint to over 50 decimals. The Poisson tail after 100 terms is < 1e-120.
D = (
    1
    - (-r).exp()
    - (-s).exp()
    * sum(s**j / factorial(j) * r.gamma_lower(j + 1, regularized=1) for j in range(101))
)


def finite_count(n, eta):
    m = int(float(n * eta * r) + 0.5)
    b = n * eta
    B = M = n * n
    k = s / n
    v = b - b * k * (n + 1) / (B + 1 + k * n)
    x = b / (1 + b)
    y = v / (1 + v)
    # (1-xz)(1-yz)P'=(Mx-(M-1)y-xyz)P
    old, val = A(0), (1 + v) ** (M - 1) / (1 + b) ** M
    cdf = val
    for i in range(m - 1):
        old, val = (
            val,
            ((i * (x + y) + M * x - (M - 1) * y) * val - i * x * y * old) / (i + 1),
        )
        assert val > 0
        cdf += val
    return (1 - x**m - cdf - D) * n / (s * deriv)


for eta in [A(1) / 4, A(1) / 2, A(9) / 10, A(1)]:
    y = [finite_count(n, eta) for n in [8, 32, 128, 512]]
    target = 1 - 1 / (2 * eta)
    print(
        "efficiency %.2f  scaled" % float(eta),
        *(round(float(v), 6) for v in y),
        "limit %.6f" % float(target),
    )
    assert abs(y[-1] - target) < A("0.03")
    if eta != A(1) / 2:
        assert y[-1] * target > 0

# Interval endpoint checks, and the need for the integer threshold change.
ctx.prec = 192
for j in range(1, 2001):
    b = A(j)
    w = j * b**j / (1 + b) ** (j + 1)
    z = (j + 1) * b ** (j + 1) / (1 + b) ** (j + 2)
    assert (w - z).contains(0)
    assert A(1).exp() * (1 + A(1) / (2 * b)) * w > 1 + 1 / (24 * (b + 1) ** 2)
    if j > 2:
        bad = (1 + A(1) / (2 * b)) * b / (1 + b) ** 2
        assert bad * A(1).exp() < 1
print("2000 tied thresholds and Jensen margins checked; fixed one-click control fails")
