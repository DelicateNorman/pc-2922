# Beating the energy cost

For $t\ge1$, $b\ge0$, the bracket on p. 6 is at least
$$
                  (1-4b)/t-2/t^3-bt.
$$
In fact the exponential divided by $(1+b)^2$ is at least $1-2b-1/t^2$, while the silence deficit in parentheses is at most $b+1/t^2$. By integration,
$$
              J_b(T)\ge 2(1-4b)\log T-2-bT^2.                 \tag{6}
$$
It is essential that the displacement decreases with distance from the boundary. This gives a logarithmic integral of the positive term while controlling the penalty.

Fix any $0<\eta\le1$. Use
$$
    T=e^{2/\eta},\qquad 0<a<1,\qquad
                     b=\eta a\le \frac{1}{4(16+T^2)}.
$$
Then (6) gives $\eta J_b(T)\ge 4-2\eta-16b-\eta bT^2\ge7/4$. Very low efficiency may require extremely weak pairs, but $a$ can be held fixed in the large-brightness limit.

For fixed positive $s$ and $n\to\infty$, $B/n\to\infty$, necessarily $M>s B/n\to\infty$. Since
$$
 c^2=\frac{s\eta a(a+1)}{n}\frac{1-1/M}{1+(1+\kappa a)/B},
$$
we have $s-u=sa/n+o(1/n)$ and $c^2=s\eta a(a+1)/n+o(1/n)$. Thus (5) yields
$$
 S-D(s)=\frac{saD'(s)}{n}
          \big[\eta(a+1)J_b(T)-1\big]+o(1/n).                 \tag{7}
$$
The subtracted one charges exactly the leading loss of coherent energy used for the squeezed directions. By (1), $\Delta\ge[S-D(s)]/2$.
