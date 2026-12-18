# The decision boundary

Measure performance by separation: detection probability minus false-alarm probability, so a gain in separation is twice the error reduction. Under uniform phase the null density of $r$ is $e^{-r}$ and the likelihood ratio on the coherent direction is
$$
   L(u,r)=e^{-u}A(ur), \qquad
   A(t)=\sum_{j\ge0}t^j/(j!)^2=I_0(2\sqrt t).
$$
Here $I_0$ is the modified Bessel function. Let $R=R(u)$ solve $L(u,R)=1$ for $u>0$. The scalar rule accepts presence for $r>R$. Its separation is
$$
 D(u)=\max_{z\ge0}V(u,z)=V(u,R),\qquad
 V(u,z)=\Pr\{1\le {\rm Pois}(z)\le{\rm Pois}(u)\}
$$
with independent counts. This follows by integrating $e^{-r}L$ as a Poisson mixture of gamma densities.

Put $H=A'/A$. From [the radial proof](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/concavity.md),
$$
 D'(u)=R e^{-R} H(uR)>0,\qquad
                    1-2P^*_{\rm coh}\le D(s).                   \tag{1}
$$
Indeed the coherent receiver can be given the latent complex amplitudes of its thermal return, improving its variance from $B+1$ to $B$. For any known waveform passive mixing leaves a single informative mode. The derivative follows by differentiating $V$ at its maximizer. The factor $H$ is the average of $1/(j+1)$ under weights $t^j/(j!)^2$, decreasing by covariance with $j$. Hence $\log A$ is concave and $R=t/\log A(t)$ increases from 1 as $t=uR$ increases. Thus $D'$ decreases, giving (1) even for arbitrary labeled coherent mixtures under the mean energy bound. All functions used near $R$ are smooth by the strict crossing.
