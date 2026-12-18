# The upper bound and bounded intervals

For large $n$ we have $B>\kappa$. As proved in [the original converse](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/converse.md), writing $v=B/(B-\kappa)$ gives
$$
       2\Delta\le D(s(1+1/n)v)-D(sB/(B+1))
                      +\sqrt{M(v-1-\log v)/2}.
$$
This grants the quantum receiver a latent heterodyne of all input modes and the amplitudes from a measure-and-prepare realization of the noisy channel. It applies to arbitrary parallel probes. The comparison on the coherent side uses an attainable heterodyne. Here $v-1=O(1/(Mn))$, so the square-root term is $O(1/(n\sqrt M))$. Combining with (7),
$$
 \frac{3saD'(s)}{8}\le\liminf n\Delta\le
              \limsup n\Delta\le\frac{sD'(s)}{2}.
$$

For $1\le n\le N$ instead, take an integer $j\to\infty$ and
$$
 a=1/j,\quad B=j^2,\quad M=200j^2,\quad
                  \kappa=1/(200N),\quad s=n/N .
$$
Use the same fixed $T$ as before. Eventually $b$ meets the bound on p. 7. The expansions of $s-u$ and $c^2$ there now have errors $o(a)$, uniformly since $s\in[1/N,1]$ and $m\to\infty$. Apply (5) to obtain (7) with remainder $o(a)$ uniformly. Since $s/n=1/N$ and $D'(s)\ge D'(1)>0$,
$$
       \inf_{1\le n\le N}\Delta
                  \ge 3aD'(1)/(8N)+o(a).
$$
Taking any sufficiently large **finite** $j$ proves the second part of Theorem 1. The transmitter and decision rule may use the known brightness. This proof does not pass a fixed finite advantage to zero storage efficiency.
