# When to change the decision

Consider $u$ in a compact subinterval of $(0,\infty)$, $c\to0$, $m\to\infty$, $0<b\le1$. Fix $T>1$ independently of these limits. Keep the scalar decision except in the two bands
$$
             r=R+\sigma c\,\frac{\mu}{k}t,
           \qquad 1\le t\le T,\qquad \sigma=\pm1 .
$$
They lie in $r>0$ eventually. In a band set $h=\sigma/t$. Keep the scalar decision on silence and **reverse it on a click**. The choice of displacement thus changes sign on opposite sides of the cut.

Let $S$ be the separation of this rule. Relative to the scalar test, the gain density with respect to $dr$ in a band is exactly
$$
 \sigma e^{-r}\left[L(u,r)\overline Q(r,h)-Q_0(h)-(L(u,r)-1)\right].
$$
Indeed on the upper band the probability of declaring presence changes from one to the silence probability. On the lower band it changes from zero to the click probability, giving the opposite sign.

We have $L-1=\sigma c\mu t+O(c^2)$ and $\mu(u,r)=\mu+O(c)$. Inserting (4), the gain density becomes
$$
 c\mu e^{-R}\left[
  \frac{2e^{-1/((1+b)t^2)}}{t(1+b)^2}
  -t\left(1-\frac{e^{-1/((1+b)t^2)}}{1+b}\right)
                \right]+O(c^2+c/m).
$$
Let $J_b(T)$ be twice the integral of the bracket from 1 to $T$. Integrating both bands with $|dr|=c(\mu/k)\,dt$ and using (2),
$$
          S=D(u)+c^2 D'(u)J_b(T)+O(c^3+c^2/m).                 \tag{5}
$$
All constants are uniform on the indicated compact sets for fixed $T$. The first term in the bracket comes from phase information; the negative term charges mistaken reversals of the initial decision.
