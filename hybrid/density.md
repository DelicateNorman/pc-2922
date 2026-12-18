# Verifying a fixed table

Work first with $X$ replaced by 1, leaving $w$ unchanged. By (3) the error in the overall separation is at most $(c/2+c^2)/399999$, since only the presence probability can change. The null and presence radial densities are
$$
           f_0=e^{-r},\qquad f_1=e^{-r-u}A(ur).
$$
Their joint densities with the event of silence for a given $h$ are
$$
\begin{aligned}
 g_0&=f_0\,e^{-h^2/(1+b)}/(1+b),\\
 g_1&=\frac{e^{-r-u-(h^2+c^2)/w}}{w}
             A\!\left((\sqrt{ur}+hc/w)^2\right).
\end{aligned}
$$
The angular integral in $g_1$ combines $2\sqrt{ur}\cos\psi$ from the coherent likelihood with $2hc\cos\psi/w$ from the vacuum probability. The sign of $h$ matters. Throughout the finite tables $\sqrt{ur}+hc/w>0$ since $u>0.9$, $r\ge1/4$, $c<0.2$ and $|h|\le1$.

Write $F=f_1-f_0$ and $G=g_1-g_0$. The separation in the simplified experiment equals $V(u,4)$ plus the integral over $[1/4,4]$ with integrand
$$
\begin{array}{c|rrrr}
 d & +1 & -1 & d>1 & d<-1\\\hline
 \text{integrand}&F&0&G&F-G .
\end{array}
$$
The tail is $V(u,4)$ since presence is always declared beyond 4. Integrate each cell separately: the decisions are constant within it even though the phase reference rotates with the observed angle. No smoothness through the breaks is needed.
