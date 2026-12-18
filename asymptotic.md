# Inverse-brightness advantage

Take $r=r(s)$ from (1) and round $br$ to the nearest integer $m$. With $X=S_m/b-r$ we have
$$
 \mathbb E X=O(b^{-1}),\quad
 \mathbb E X^2=r/b+O(b^{-2}),\quad
 \mathbb E X^4=O(b^{-2}).
$$
Indeed the fourth central moment of $S_m$ is $3m^2+6m$ by independence of exponential waiting times. At the maximizing cut $V_r(s,r)=0$ and
$$
              r V_{rr}(s,r)=-r s e^{-r-s} A'(sr)=-s D'(s).
$$
Taylor expand (9) about $(s,r)$. On a fixed neighborhood the cubic remainder has expectation $O(b^{-3/2})$ by the fourth moment, and the mixed and pure second-order terms involving $d-s=s/n$ are $o(1/n)$. Outside that neighborhood $V$ is bounded and the fourth moment makes both the tail and the neglected Taylor polynomial there $O(b^{-2})$. Including the approximation error on p. 12, the achieved separation is
$$
        D(s)+\frac{sD'(s)}{n}\left(1-\frac{1}{2\eta}\right)+o(1/n).
$$
The best coherent separation is $D(s)+o(1/n)$ by p. 4. In (8), $s_+=s+s/n+o(1/n)$ and $\epsilon=O(\sqrt M\kappa/B)=O(1/(n\sqrt M))$. For $\eta>1/2$,
$$
 0< \frac{sD'(s)}{2}\left(1-\frac{1}{2\eta}\right)
 \le \liminf n\Delta \le \limsup n\Delta \le \frac{sD'(s)}{2}.
$$
This proves Theorem 3. The sign change at half efficiency is for the displayed witness term. It is not a no-go theorem for other tests. Theorem 2 at half efficiency instead uses a small effective signal depending on the desired interval.
