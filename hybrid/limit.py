"""High precision diagnostics, not used for the proof. Requires mpmath."""

from mpmath import mp as f

f.dps = 80
points, weights = f.gauss_quadrature(56, "legendre")


def circle(s):
    r = f.findroot(lambda x: f.besseli(0, 2 * f.sqrt(x * s)) - f.exp(s), 1)
    probability = f.mpf(0)
    a = b = f.mpf(1)
    accum = f.mpf(0)
    for k in range(1, 90):
        a *= r / k
        b *= s / k
        accum += a
        probability += accum * b
    mu = f.besseli(1, 2 * f.sqrt(s * r)) / f.exp(s)
    return r, probability * f.exp(-r - s), mu * f.sqrt(r / s) * f.exp(-r)


s = f.mpf(1)
_, D, derivative = circle(s)
for eff in ["0.25", "0.5", "1"]:
    eta = f.mpf(eff)
    T = f.exp(2 / eta)
    b = 1 / (4 * (16 + T * T))
    a = b / eta
    L = f.log(T)
    grid = [(f.exp((1 + x) * L / 2), w * L / 2) for x, w in zip(points, weights)]
    J = 2 * sum(
        w
        * (
            2 * f.exp(-1 / (t * t * (1 + b))) / (1 + b) ** 2
            - t * t * (1 - f.exp(-1 / (t * t * (1 + b))) / (1 + b))
        )
        for t, w in grid
    )
    target = eta * (1 + a) * J - 1
    assert target > f.mpf(".75")
    print("eta", eff, "scaled limit", f.nstr(target, 11))
    for power in [12, 24, 40]:
        n = f.mpf(10) ** power
        B = 10 ** (3 * power // 2)
        M = 10 ** (3 * power // 4)
        m = M - 1
        k = B / (n * M)
        u = k * (M * n - m * a) / (B + 1)
        c = f.sqrt(k * (a + 1) * b * m / (B + 1 + k * a))
        w = 1 + b - c * c / m
        R, base, _ = circle(u)
        span = c * f.sqrt(R / u)
        assert R > span * T

        def gain(direction):
            total = f.mpf(0)
            for t, weight in grid:
                for sign in (-1, 1):
                    h = direction * sign / t
                    r = R + sign * span * t
                    x = f.sqrt(u * r)
                    quiet = (
                        f.exp(-u - (h * h + c * c) / w)
                        * f.besseli(0, 2 * (x + h * c / w))
                        / w
                    )
                    null = f.exp(-h * h / (1 + b)) / (1 + b)
                    scalar = f.exp(-u) * f.besseli(0, 2 * x) - 1
                    total += weight * t * sign * f.exp(-r) * (quiet - null - scalar)
            return total * span

        scaled = n * (base + gain(1) - D) / (a * derivative)
        control = n * (base + gain(-1) - D) / (a * derivative)
        budget = n * (c / 2 + c * c) / m / (a * derivative)
        print(
            "  n=1e%d   scaled %s   amplitude allowance %s"
            % (power, f.nstr(scaled, 11), f.nstr(budget, 6))
        )
        assert control < 0
        if power == 40:
            assert abs(scaled - target) < f.mpf("1e-10") and budget < f.mpf(".0001")
print("Wrong displacement sign rejected in all nine tests.")
