# A radial coherent benchmark

A thermal state of occupancy $B$ is a mixture of coherent states with circular complex Gaussian amplitudes of mean squared modulus $B$. This follows directly by expanding coherent states in the number basis. For a waveform of energy $E$, reveal the latent amplitudes of all return modes to the receiver. In the signal direction, after dividing by $\sqrt B$, the two distributions are those of
$$
                 Z,\qquad Z+e^{i\theta}\sqrt u,\qquad
                 u=\kappa E/B,\quad Z\sim{\rm CN}(0,1)
$$
with uniform independent phase. All other coordinates are uninformative. Write $D(u)$ for this TV. It bounds the separation for every measurement, since the receiver can prepare the output state from the revealed amplitudes.

Let $A(t)=\sum_{j\ge0}t^j/(j!)^2$. Integrating the circular density over angle, the two squared-radius densities at $r\ge0$ are
$$
     f_0(r)=e^{-r},\qquad f_u(r)=e^{-u-r}A(ur).
$$
Equivalently the latter is a mixture of unit-rate gamma densities of shapes $1+J$, $J\sim{\rm Pois}(u)$. If $V(u,r)$ denotes the null CDF minus the alternative CDF, then for independent Poisson variables,
$$
 V(u,r)=\Pr(1\le {\rm Pois}(r)\le J),\qquad
 D(u)=V(u,r(u)),\quad A(ur(u))=e^u .                           \tag{1}
$$
Indeed a gamma waiting time for $1+j$ arrivals is at most $r$ exactly when the count is at least $1+j$. For $u>0$ the likelihood ratio increases strictly and crosses one at the unique displayed solution. Put $D(0)=0$.

Both densities are bounded by 1, since each integer-shape gamma density here is a Poisson mass at a fixed count. Thus $V$ is 1-Lipschitz in its second variable. This will allow a rational interval for the cutoff in (1).
