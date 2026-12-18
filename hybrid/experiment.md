# One bright direction, many weak pairs

Use the [original model](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/model.md). There are $M=m+1$ parallel channel uses, no stopping, no transmitter feedback and a mean signal budget $Mn$. The two classes have the same fixed modes, time and bandwidth in each comparison. Absence returns independent thermal states of occupancy $B>0$. Presence returns
$$
          a_R=\sqrt\kappa\,e^{i\theta}a_S+\sqrt{1-\kappa}\,a_E ,
          \qquad 0<\kappa<1,
$$
with independent thermal environments of mean $B/(1-\kappa)$, so there is no vacuum shadow. The same unknown $\theta$ applies throughout. A common randomized receiver rotation turns a uniform-average test into one with constant risk, so optimal uniform and worst-case risks agree. Our test is itself phase covariant.

Choose $0<a<1$. Use a coherent signal of energy $E=Mn-ma$ and $m$ independent signal-idler pairs in two-mode squeezed vacuum, each of brightness $a$. The idlers do not illuminate the target. Store them through pure loss $\eta$. The coherent component is part of the signal budget, not an external measurement of the reflection phase.

One can mix all signals by a passive Fourier transformation so every transmitted mode has mean energy $n$: its mean is the average of $E,a,\ldots,a$ since the intermode first-order coherences vanish. Invert that mixing on return. The channels commute with this change of basis since their gain and phase are common and the noise is isotropic. We require no equally bright independent squeezed pairs in the transmitted basis.

Heterodyne all returns. Normalize the coherent-direction outcome by $\sqrt{B+1}$, writing it as $\sqrt r\,e^{i\phi}$. Its circular complex Gaussian variance is one, its mean zero or $\sqrt u\,e^{i\theta}$, where
$$
               u=\frac{\kappa E}{B+1}
                 =s\frac{1-(1-1/M)a/n}{1+1/B}.
$$
