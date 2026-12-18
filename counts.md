# Exact count law

Write $G_b(z)=1/[1+b(1-z)]$, the probability generating function of a geometric count on $0,1,\ldots$ with mean $b$. The null count has this law. For a displaced thermal state the count is Poisson given its latent coherent amplitude, with mean the squared modulus. A circular Gaussian integral therefore gives conditional generating function
$$
        G_{b'}(z)\exp[-d(1-z)G_{b'}(z)] .
$$
Using the gamma transform on p. 5 gives the alternative generating function
$$
 \frac{[1+b'(1-z)]^{M-1}}{[1+b(1-z)]^M}
       =G_b(z)[1-p+pG_b(z)]^{M-1},\qquad
 p=\frac{\kappa(n+1)}{B+1+\kappa n}.                            \tag{4}
$$
Thus the count is the sum of $1+R$ independent geometric counts of mean $b$, with independent $R\sim{\rm Bin}(M-1,p)$. Both the null and alternative counts are stochastically increasing in $n$ since $b$ and $p$ increase. This monotonicity is for each distribution separately.

Set $q=1/(1+b)$, $h=1-p+pq$. The ratio of the alternative mass to the null mass $q(1-q)^j$ at count $j$ is
$$
 h^{M-1}\sum_{i=0}^{\min(j,M-1)}
  {M-1\choose i}{j\choose i}(pq/h)^i.                           \tag{5}
$$
Expand $1-p+pG_b=h+pq(1-q)z/(1-(1-q)z)$ to get (5). The ratio is nondecreasing, so a threshold maximizes separation among tests on this count. Write $F_0(n,m)$ and $F_1(n,m)$ for the probabilities of count **below** $m$. The exact witness error is
$$
                  [1-F_0(n,m)+F_1(n,m)]/2 .
$$
For $M=1$ the two laws coincide. The return record is not itself being used as a separate detection statistic.
