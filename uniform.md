# Any bounded brightness interval

Suppose $1\le n\le N$ and $1/2\le\eta\le1$. Let $b=\eta n$, $m=\lceil b\rceil$ and define
$$
 w_m(b)=\frac{m b^m}{(1+b)^{m+1}},\qquad
             \alpha=\frac{1}{24(\lceil\eta N\rceil+1)^2}.
$$
With exactly one extra geometric count in (4), the increase in the upper tail at $m$ is $w_m(b)$. Indeed if the first count is $j<m$, the second must be at least $m-j$; all $m$ terms have the same probability. The ratio $w_{m+1}/w_m=(1+1/m)b/(1+b)$ shows this is a maximizing integer threshold for this increment. We claim
$$
                        (1+1/n)w_m(b)\ge(1+\alpha)/e .           \tag{7}
$$

It suffices to prove this replacing $b+\eta$ by $b+1/2$ in $(b+\eta)m b^{m-1}/(1+b)^{m+1}$. On $m-1\le b\le m$ the derivative of the log of the reduced expression has the sign of
$$
                     -b^2+(m-1)b+(m-1)/2.
$$
It can only change from positive to negative in the open interval; thus a minimum is at an endpoint. At an integer $k\ge1$ both adjacent thresholds tie. The log of $e$ times the reduced expression there equals
$$
         \log(k+1/2)-\int_k^{k+1}\log x\,dx
                   \ \ge\ \frac{1}{24(k+1)^2}.
$$
This follows by Taylor's inequality about the midpoint with second derivative at most $-1/(k+1)^2$. The identity and bound hold also at 0 by the right limit and integrability. Now use $e^\alpha\ge1+\alpha$ to get (7).
