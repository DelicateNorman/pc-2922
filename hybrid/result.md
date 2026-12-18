# Quantum illumination with lossy idlers

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Supplement to [PC-2922, #3085](https://github.com/OpenRSI-Foundation/physics-commons/issues/3085)

**Half efficiency is not a cutoff** for beating coherent light with unknown return phase under the mean energy budget of [our earlier paper](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/proof.pdf). We use a coherent component to make a preliminary decision. Only near the decision boundary do we ask whether a displaced idler clicks.

Write $\Delta=P^*_{\rm coh}-P^*_{\rm quant}$ for the difference in optimal equal-prior errors with one unknown phase common to all $M$ modes. Let $n$ be mean signal photons per usable mode, $B$ received background, $\kappa$ power reflectivity and $\eta$ idler efficiency. Both uniform phase and minimax phase are covered.

**Theorem 1.** For every fixed $0<\eta\le1$:

* At fixed $s=M\kappa n/B>0$, as $n\to\infty$ with $B/n\to\infty$, we have $\Delta=\Theta(1/n)$. There is no additional growth requirement on $M$ besides the channel conditions.
* For every finite $N\ge1$, a single finite choice of $M,B,\kappa$ gives a uniform strictly positive gap for $1\le n\le N$.

**Theorem 2.** For $M=400{,}000$, $B=2{,}000$, $\kappa=1/200$ and **every** $1\le n\le2$, we certify
$$
  \Delta>0.0002\quad(\eta=1/4),\qquad
  \Delta>0.0024\quad(\eta=1/2).
$$
These are absolute probability differences. The positive constants in Theorem 1 need not be useful at very small $\eta$. We assume pure storage loss and ideal subsequent operations. We make no claim at zero efficiency.
