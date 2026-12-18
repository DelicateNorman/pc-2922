# Certifying a whole brightness range

For Theorem 1, $s=n$ and $p=(n+1)/(20200+n)$. Cover $[1,4]$ by the 192 closed boxes
$$
       l_i=1+i/64,\qquad u_i=l_i+1/64,\qquad 0\le i<192 .
$$
Use thresholds as follows; each change applies from the indicated index through the index before the next change.

\begin{center}
\begin{tabular}{c|rrrrrrrr}
First index & 0 & 24 & 57 & 87 & 114 & 138 & 162 & 183\\
Threshold $m$ & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9
\end{tabular}
\end{center}

At shared endpoints either adjacent threshold gives its own box's guarantee. At band boundaries use the stronger guarantee. Monotonicity on pp. 4 and 6 gives, for every $n\in[l_i,u_i]$,
$$
   2\Delta \ \ge\ F_0(u_i,m)-F_1(l_i,m)-D(u_i).                 \tag{6}
$$
Here the coherent receiver can use any measurement, whereas a single explicit test suffices on the quantum side.

With the rational enclosures on p. 8, the minima of the lower bounds for $\Delta$, rounded **down** to eight decimals, are respectively
$$
                  0.02371096,\quad 0.01819416,\quad 0.01308232 .
$$
The quoted thresholds require resolution only up to nine photons, with an overflow bin. Efficiency here includes pure idler attenuation up to detection. The result presumes ideal return heterodyne, the specified passive combination and negligible dark counts. It is not a report of an implemented device.

As a scale for the smallest gap, $200{,}000$ independent binary validation trials per arm give both error estimates to within $0.005$ with failure probability at most $4e^{-10}<0.001$ by the bounded Bernoulli tail inequality. The benchmark bound is theoretical; repetitions to estimate errors are separate from the resource budget per target decision.
