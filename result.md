# Bright illumination without a phase reference to the target

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / [PC-2922](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2922)

A reflector, if present, gives one unknown phase common to all $M$ modes. The receiver knows the reflectivity, background and brightness, but gets no phase pilot from the target. We compare minimum equal-prior errors under a mean transmitted energy budget $Mn$. Write
$$
          \Delta=P^*_{\rm coh}-P^*_{\rm quant}.
$$
The results hold both for uniform phase and for worst-case phase. We allow arbitrary measurements for the coherent benchmark, including knowledge of a randomized waveform. Our quantum witness uses return heterodyne, a programmable passive idler combiner and a photon threshold.

**Theorem 1.** Fix $M=20{,}000$, power reflectivity $\kappa=1/200$, background $B=100$ and net idler efficiency $\eta=0.90$. We obtain the following strict lower bounds on $\Delta$:

\begin{center}
\begin{tabular}{ccc}
\hline
Brightness $n$ & Error reduction & Count thresholds\\\hline
$[1,2]$ & $0.023$ & 2 to 4\\
$[2,3]$ & $0.018$ & 4 to 6\\
$[3,4]$ & $0.013$ & 6 to 9\\\hline
\end{tabular}
\end{center}

**Theorem 2.** For any finite $N\ge1$ and any $1/2\le\eta\le1$, one explicit finite choice of $M,B,\kappa$ gives a positive gap throughout $[1,N]$ (pp. 9–10).

**Theorem 3.** At fixed effective signal $s=M\kappa n/B>0$ and fixed $\eta>1/2$, with $n\to\infty$, $B/n\to\infty$ and $M/n\to\infty$, the optimum gap is $\Theta(1/n)$, with constants on p. 13. We do not determine the optimal joint quantum measurement.
