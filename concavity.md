# Why randomizing energy does not evade the bound

The function $D$ is increasing and strictly concave. To see this, put $H(t)=A'(t)/A(t)$. It is the average of $1/(j+1)$ under weights proportional to $t^j/(j!)^2$. Differentiating in $\log t$ gives the strictly negative covariance of this decreasing function with $j$ for $t>0$. In particular $\log A$ is strictly concave with initial slope 1. For $t=ur(u)$,
$$
        u=\log A(t),\qquad r(u)=t/\log A(t)
$$
so $t$ increases with $u$, and $r$ increases strictly from 1.

Differentiating the Poisson formula at fixed cut gives
$$
 V_u(u,r)=\sum_{j\ge0}\Pr(J=j)\Pr({\rm Pois}(r)=j+1)
          =r e^{-u-r}A'(ur).
$$
All series can be differentiated locally by absolute convergence. As $V_r=0$ at the optimal cut, we get
$$
       D'(u)=r(u)e^{-r(u)} H(ur(u)),\qquad D'(0+)=1/e .          \tag{2}
$$
Both positive factors $r e^{-r}$ and $H$ decrease. Continuity at 0 also follows from (1). Thus, writing $s=M\kappa n/B$, Jensen gives
$$
          1-2P^*_{\rm coh}\le D(s)\le s/e .                    \tag{3}
$$
This is a bound for the entire labeled coherent class. Optimizing just the photon-count threshold for a single waveform would not by itself prove (3) for arbitrary energy mixtures.

For a lower bound on coherent separation, heterodyne the matched mode of a deterministic full-energy probe. The extra unit of variance gives separation $D(sB/(B+1))$. Thus the error of the coherent benchmark is bracketed without optimizing an infinite-dimensional receiver.
