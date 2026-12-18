# From endpoints to whole intervals

Fix a row over a brightness interval $[l,l+1/64]$. Let $S(n)$ be its actual separation. Only the coherent direction under presence depends on $n$. At fixed target phase, in coordinates aligned with its mean, the complex observation has density $p_u(y)=\pi^{-1}\exp(-|y-\sqrt u|^2)$. With $x=\Re y-\sqrt u$,
$$
   \frac{\partial^2 p_u/\partial u^2}{p_u}
            =\frac{4x^2-2}{4u}-\frac{x}{2u^{3/2}} .
$$
Since $x$ is normal of variance $1/2$, the second moment of the right side is $1/(2u^2)+1/(8u^3)<1$ for $u\ge0.9$. Conditional on $y,\theta$ the probability of accepting is a fixed bounded function in $[0,1]$. Gaussian domination permits differentiation through the integral. By Cauchy–Schwarz and $|du/dn|<1$ we have $|S''(n)|\le1$.

For every fixed cut $z$, $|V_{nn}(n,z)|\le1$: differentiate the Poisson formula on p. 3 twice to get the expectation, for $J\sim{\rm Pois}(n)$, of the difference of the Poisson masses of mean $z$ at $J+2$ and $J+1$. Apply the chord bound to $S(n)-V(n,z)$, whose second derivative is at most 2. At the endpoints replace $V$ by the larger $D$, then take the infimum over $z$ at the interior point. It follows that
$$
  2\Delta\ge S(n)-D(n)
   \ge \min_{v\in\{l,l+1/64\}}\big(S(v)-D(v)\big)
                              -\frac{1}{4\cdot64^2}.             \tag{8}
$$
The same table must be checked at **both** endpoints. Optimizing independently there would not justify the inference.
