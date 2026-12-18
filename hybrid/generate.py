"""Propose a deterministic detector policy per brightness box. Verification is separate."""

import numpy as np
from scipy.special import i0

M = 400000
B = 2000
K = 0.005
r = (0.25 + (np.arange(240) + 0.5) / 64)[:, None]
h = (np.arange(1, 129) / 128)[None, :]


def propose(n, eta, a):
    u = K * (M * n - (M - 1) * a) / (B + 1)
    b = eta * a
    c = (K * b * (a + 1) * (M - 1) / (B + 1 + K * a)) ** 0.5
    w = 1 + b - c * c / (M - 1)
    f0 = np.exp(-r)
    f1 = np.exp(-r - u) * i0(2 * np.sqrt(u * r))
    base = f1 - f0

    # Code +1 declares present, -1 absent. A positive click-test
    # code declares presence on silence; a negative one on click.
    def quiet(x):
        return np.exp(-r - u - (x * x + c * c) / w) * i0(
            2 * (np.sqrt(u * r) + x * c / w)
        ) / w - f0 * np.exp(-x * x / (1 + b)) / (1 + b)

    scores = np.hstack([base, np.zeros_like(base), quiet(h), base - quiet(-h)])
    codes = np.r_[1, -1, np.arange(2, 130), -np.arange(2, 130)]
    return codes[scores.argmax(axis=1)]


if __name__ == "__main__":
    for eta, a in [(0.25, 1 / 80), (0.5, 1 / 20)]:
        for i in range(64):
            print(",".join(map(str, propose(1 + (i + 0.5) / 64, eta, a))))
