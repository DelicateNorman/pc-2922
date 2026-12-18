# A displaced on/off test

Rotate the selected idler into the frame of $\phi$, displace it by $-h$ for real $h$ chosen from $r$, and test vacuum versus nonvacuum. The probability of silence for amplitude $d e^{i\psi}$ and thermal occupancy $w-1$ is
$$
       Q_w(d,h,\psi)=w^{-1}\exp[-|d e^{i\psi}-h|^2/w].
$$
This is the vacuum probability averaged over the thermal mixture of coherent states. In the null case put $d=0$, $w=1+b$ and denote the result by $Q_0(h)$.

Let $\overline Q(r,h)$ average $Q_w(c\sqrt X,h,\psi)$ under presence, conditional on $r$ in the rotated frame. Uniformly in $h$ and $r$,
$$
 \left|\overline Q(r,h)-\mathbb E_{\psi\mid r} Q_w(c,h,\psi)\right|
                \le \frac{c/2+c^2}{m}.                          \tag{3}
$$
Indeed $w\ge1$ and the first two derivatives in $d$ have absolute values at most 1 and 2, from differentiating a translated Gaussian. Also
$$
 \mathbb E(\sqrt X-1)^2\le\mathbb E(X-1)^2=1/m,\quad
 \mathbb E(\sqrt X-1)=-\tfrac12\mathbb E(\sqrt X-1)^2 .
$$
Use Taylor's formula at $c$. This gives the finite verification error.

For the asymptotic test we instead expand directly at zero, using $\mathbb E X=1$ and $w=1+b-c^2/m$. With bounded $b,h$ and $c\to0$,
$$
 \overline Q(r,h)=Q_0(h)+
       c\,\mu(u,r)\frac{2h e^{-h^2/(1+b)}}{(1+b)^2}
                       +O(c^2+c/m).                             \tag{4}
$$
This way a large number of modes relative to brightness is unnecessary. The change in $w$ contributes $O(c^2/m)$ since $Q_w(0,h,\psi)$ has a bounded $w$ derivative here.
