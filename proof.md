# A reproducible rational certificate

The file certificate.csv has rows $(k,m)$ in box order. All verification uses rational arithmetic (verify.py). For $s=u_i$, put $a=k/10^7$, $c=a+10^{-7}$. Check
$$
                     A(sa)<e^s<A(sc).
$$
For $A$ and $\exp$ take terms up to degree 32. For terms $x^j/(j!)^d$ with $d=2,1$ respectively, bound the remaining sum by term 32 times $\rho/(1-\rho)$ with $\rho=x/33^d<1$. This proves $a<r(s)<c$.

To upper-bound $D(s)$ evaluate (1) at $a$ and add $10^{-7}$ by Lipschitz continuity. The contribution with $J\le32$ is bounded above by
$$
 \frac{\displaystyle\sum_{j=1}^{32}\frac{s^j}{j!}
                            \sum_{i=1}^j\frac{a^i}{i!}}
      {\displaystyle\sum_{j=0}^{32}(s+a)^j/j!}.
$$
For $J>32$ add the exponential-series remainder at $s$ without its factor $e^{-s}$. The null CDF in (6) is rational. Sum (5) times the null mass at $l_i$ from 0 to $m-1$; bound $h^{19999}$ above by binary exponentiation with the base, products and squares rounded upwards on the grid $2^{-128}\mathbb Z$. All factors are nonnegative.

These steps give the three lower bounds on p. 7 and prove Theorem 1. A separate check (second.py) uses 256-bit balls, 80 radial bisections with $I_0(2\sqrt t)=A(t)$, and lower incomplete gamma integrals rather than (1)'s Poisson comparison. It recovers count masses from the logarithmic derivative of the left side of (4), without reading the certificate. The proof only needs the first calculation. The accompanying checks describe malformed and incorrect controls.
