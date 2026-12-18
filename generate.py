"""Generate integer proposals. The proof uses verify.py, not this search."""

from math import comb, exp


def make(i):
    n = 1 + i / 64
    s = n + 1 / 64
    a, c = 1, 4
    for _ in range(50):
        r = (a + c) / 2
        x = y = 1
        for j in range(1, 48):
            x *= s * r / (j * j)
            y += x
        if y < exp(s):
            a = r
        else:
            c = r
    b = 0.9 * n
    q = 1 / (1 + b)
    p = (n + 1) / (20200 + n)
    h = 1 - p + p * q
    u = p * q / h
    score = []
    acc = 0
    for j in range(9):
        acc += (
            q
            * (1 - q) ** j
            * h**19999
            * sum(comb(19999, k) * comb(j, k) * u**k for k in range(j + 1))
        )
        score.append((1 - (9 * s / (10 + 9 * s)) ** (j + 1) - acc, j + 1))
    return str(int(a * 1e7)) + "," + str(max(score)[1])


if __name__ == "__main__":
    print("\n".join(make(i) for i in range(192)))
