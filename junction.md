# Finite resources at half efficiency

Additional counts can only help the upper tail at a fixed threshold. From (4),
$$
\begin{aligned}
 \Pr(R\ge1)&\ge\frac{(M-1)p}{1+(M-1)p}\\
 &\ge\frac{s(1-1/M)(1+1/n)}{1+1/B+2s}.
\end{aligned}
$$
Indeed $(1-p)^{-(M-1)}\ge1+(M-1)p$, and
$p=s(1+1/n)/(M(1+1/B+s/M))$. The last denominator uses $n\ge1$.

Choose one design for the whole brightness range:
$$
              M=B=16/\alpha,\qquad
                     \kappa=\alpha/(16N).
$$
Then $M$ is an integer, $s=\kappa n\le\alpha/16$ and the witness separation at $m=\lceil\eta n\rceil$ is at least
$$
       w_m(b)\Pr(R\ge1)
        \ \ge\ \frac{s}{e}\,
               \frac{(1-\alpha/16)(1+\alpha)}{1+3\alpha/16}
        \ \ge\ \frac{s}{e}(1+\alpha/2).
$$
The last inequality follows by multiplying out, using $0<\alpha<1$. Subtract (3) and divide by two:
$$
               \Delta\ge\frac{\alpha s}{4e}
                        \ge\frac{\alpha^2}{64eN}>0 .
$$
This proves Theorem 2, including $\eta=1/2$. The mode budget and channel parameters depend on $N$ and $\eta$, not on $n$. The threshold can depend on the known transmit brightness.

The guarantee here is small and is an existence result. The more useful numerical margin for the stated parameters of Theorem 1 comes from retaining the full count law. No necessity threshold on idler efficiency for arbitrary quantum transmitters follows from (7).
