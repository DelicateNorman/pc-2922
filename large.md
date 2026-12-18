# The cost of counting at high brightness

Let $n\to\infty$ at fixed $s>0$, $0<\eta\le1$, with $M/n\to\infty$, $B/n\to\infty$ and $0<\kappa<1$. One admissible sequence has $M=\lceil n^2\rceil$, $B=n^2$ and $\kappa=sB/(Mn)$, which tends to zero. Each comparison uses identical resources in both arms.

In (4) replace $R$ by a Poisson variable of mean $d=s(1+1/n)$. The TV cost is at most
$$
        (M-1)p^2+|(M-1)p-d|=O(1/M+1/B)=o(1/n).
$$
A Bernoulli and a Poisson variable of mean $p$ differ by TV $p(1-e^{-p})\le p^2$; couple the $M-1$ pairs and add an independent Poisson for any mean difference. Passing through the geometric-count kernel cannot increase TV.

For the Poisson replacement, the alternative count is a mixed Poisson variable of random mean $b|Z+\sqrt d|^2$, $Z\sim{\rm CN}(0,1)$. Indeed the squared radius has the gamma mixture on p. 3 and Poisson mixing over a gamma of integer shape $j+1$ gives $j+1$ geometric summands. Under absence use $d=0$.

Consequently for $S_m\sim\Gamma(m,1)$ the separation at threshold $m$ equals
$$
                       \mathbb E V(d,S_m/b).                    \tag{9}
$$
This follows by conditioning on the time of the $m$-th arrival in an independent unit-rate Poisson process. Counting replaces a sharp cut on latent intensity by a random one. Its relative fluctuations are small, but their effect on separation is of exactly the order of the possible advantage.
