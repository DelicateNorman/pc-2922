# Second certificate: angle and modulus

The independent program polar.py uses 224-bit Arb and $x=\sqrt r$. For each fixed $\psi$, the presence density in $x$ is
$$
  2x\exp[-(x-\sqrt u\cos\psi)^2-u\sin^2\psi].
$$
It is multiplied by the acceptance probability computed directly from the vacuum test, and similarly for absence. We give two separate deterministic error bounds.

**Integration.** For fixed phase the third and fourth derivatives of $\exp[-(x-y)^2]$ are bounded in modulus by 20 and 50, respectively. Differentiate and use $\sup_z |z|^j e^{-z^2}=(j/(2e))^{j/2}$. Since $x\le2$, the fourth derivative after including $2x$ is bounded by $4\cdot50+8\cdot20=360$; use 720 for the difference. The intervals transformed to $x$ each have width at most $1/64$. One Simpson panel per interval in $x$ has total error at most $(720/2880)(3/2)/64^4$.

**Angular averaging.** The only angular terms are constants times $e^{z\cos\psi}$ with $|z|\le8$, each with maximum at most 1 before multiplying by $2x$. This also handles a click by subtraction of two terms. At index $j\ge1$ the Fourier coefficient is bounded by $4^j/j!$: expand the two exponentials with arguments $(z/2)e^{\pm i\psi}$ and use $(k+j)!\ge k!j!$. The remaining order-zero coefficient is at most one. A 32-point phase average leaves only multiples of 32. For a click the unweighted and silence terms have **nonnegative** Fourier coefficients here since both arguments are positive (p. 10); each difference obeys the same bound. Thus subtract
$$
                 4\cdot 2\frac{4^{32}}{32!}\frac{1}{1-4/33},
$$
using the positive Simpson weights integrating $2x$ exactly to $15/4<4$.
