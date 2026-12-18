# First certificate: squared radius

Use verify.py with 192-bit Arb balls. Evaluate the p. 10 densities using $A(t)=I_0(2\sqrt t)$ and use four midpoint panels per radial interval, width $d_r=1/256$. For fixed phase difference $\psi$ the presence integrand before angular averaging is
$$
     e^{-r-u+2\sqrt{ur}\cos\psi}
$$
times an acceptance probability independent of $r$ in the cell. The exponential is at most one. Its second derivative has modulus bounded by
$$
        (1+\sqrt{u/r})^2+\sqrt u/(2r^{3/2}).
$$
Adding the null bound 1 gives less than 22 for $r\ge1/4$, $u\le2$. Subtract the total midpoint allowance $22(15/4)d_r^2/24$ and the amplitude allowance on p. 10 from each separation estimate.

For the tail $V(u,4)$ use
$$
       e^{-u-4}\sum_{j=1}^{39}\frac{u^j}{j!}
                   \sum_{i=1}^j\frac{4^i}{i!}
$$
as a lower bound. For the coherent upper bound bisect the likelihood crossing at $n$ on $[1,4]$ forty times, verifying strict signs. Evaluate the same sum with $u$ replaced by $n$ and 4 by the **lower** bracket endpoint. Add the bracket width since $|V_r|\le1$ (the two densities lie in $[0,1]$). Add $10^{-32}$ for the Poisson tail, valid by $2^{40}/(40!(1-2/41))<10^{-32}$.

Apply (8) and halve the result. The smallest lower bounds over the 64 closed intervals at each efficiency, rounded down, are
$$
                 0.00020394,\qquad 0.00248121 .
$$
This proves Theorem 2. The generator only proposes the policy. The proof uses no floating-point search for the optimal receiver.
