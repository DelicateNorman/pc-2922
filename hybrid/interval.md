# A finite receiver at 25% and 50%

The asymptotic choice on p. 7 is conservative. We give separate decision tables for Theorem 2 with $M=400{,}000$, $B=2{,}000$ and $\kappa=1/200$. Thus $s=n$ and
$$
 u=\frac{400000n-399999a}{400200},\qquad
 c^2=\frac{399999 b(1+a)}{400200+a}.
$$
All parameters of the weak block are fixed across each brightness range. Use $a=1/80$ for $\eta=1/4$, and $a=1/20$ for $\eta=1/2$.

The file policy.csv specifies the receiver. Each efficiency has 64 rows in order of increasing brightness, lower efficiency first. Row $i$ within the block, counted from zero, covers
$$
                1+i/64\le n\le1+(i+1)/64 .
$$
Shared endpoints may use either row. Declare absence for $r<1/4$ and presence for $r\ge4$. Between these cuts each row has 240 signed integers, one per consecutive radial interval of length $1/64$. The observable $r$ is the **squared** modulus of the normalized coherent return. The codes are:

* $+1$ or $-1$: always declare presence or absence, respectively, on this radial interval.
* $2\le|d|\le129$: put $h={\rm sign}(d)(|d|-1)/128$ and displace by $-h$ in the rotated frame. For $d>0$ declare presence on silence; for $d<0$ declare presence on a click.

The table is a physical decision rule, not a discretization of unknown received phases. It needs the measured angle $\phi$ for rotation, one selected idler mode and binary photodetection. Ideal displacements, pure storage loss, ideal heterodyne and no dark counts are assumed. These are error bounds for the model, not measured performance of a device.
