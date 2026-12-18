# One idler mode and one count

Use the correlation-to-displacement receiver of [Chen and Zhuang, §§III–IV](https://arxiv.org/abs/2212.08190v1). Send one half of each of $M$ independent two-mode squeezed vacua of mean $n$ per arm. The return heterodyne outcomes $z_j$ are independent circular Gaussians with variance $V_R=B+1+\kappa n$ under presence. Put
$$
 b=\eta n,\quad c^2=\eta\kappa n(n+1),\quad
 b'=b-c^2/V_R.
$$
Given $z,\theta$, each stored idler is then thermal of occupancy $b'$ around the displacement $e^{i\theta} c\,\overline z_j/V_R$. Under absence the idlers are independent thermal states of occupancy $b$ independent of the data.

For clarity, the incident state has amplitudes $n^{k/2}/(1+n)^{(k+1)/2}$ on $|k,k\rangle$, giving anomalous correlation $\sqrt{n(n+1)}$. The losses multiply this by $\sqrt{\eta\kappa}$ and the return rotation adds its phase. In quadratures with vacuum variance $1/2$, the phase-zero cross covariance is $c\,{\rm diag}(1,-1)$. Heterodyne adds $1/2$ to the return variance, so Gaussian conditioning subtracts $c^2/V_R$ from the idler variance $b+1/2$ and gives the displacement above. These are also the loss-adjusted versions of Eqs. (13)–(16) of the cited paper.

Use the unit row $z_j/\|z\|$ of a passive idler transformation. The selected mode has squared displacement
$$
       d=c^2 G/V_R,\qquad G=\|z\|^2/V_R\sim\Gamma(M,1),
$$
and thermal variance parameter $b'$. A null record can be treated arbitrarily. Count photons in this mode; declare presence at count at least $m$. Only the combiner uses the heterodyne vector. The decision discards everything except the count, so no occupation-dependent threshold conditioned on $G$ is required.
