# What the idler knows

Let $z_j$ be the weak-mode return heterodyne data. Apply the passive row $z_j/\|z\|$ to the retained idlers, treating a zero vector arbitrarily. Only the selected mode will be used. Define
$$
 b=\eta a,\quad V_R=B+1+\kappa a,\quad
 c^2=\frac{m\eta\kappa a(a+1)}{V_R},\qquad w=1+b-c^2/m .
$$
Under absence the selected mode is thermal of mean $b$. Under presence, conditional on $\theta$ and the data, it is thermal of mean $w-1$ displaced by
$$
             c\sqrt X\,e^{i\theta},\qquad
         X=\frac{\|z\|^2}{mV_R}\sim\Gamma(m,1)/m.
$$
Indeed the return-idler anomalous covariance is $e^{i\theta}\sqrt{\eta\kappa a(a+1)}$ per pair. Conditioning on the Gaussian return record multiplies its conjugate by this covariance divided by $V_R$ and subtracts $c^2/m$ from the thermal mean. Passive combination gives the formula. See [Chen and Zhuang, Eqs. (13)–(16)](https://arxiv.org/abs/2212.08190v1) and the [loss adjustment](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/receiver.md).

Under presence $X$ is independent of the coherent record and target phase. We discard $X$ after combining. Given the coherent record, the residual phase $\psi=\theta-\phi$ has density proportional to $\exp(2\sqrt{ur}\cos\psi)$ under the uniform prior. Its cosine mean is
$$
       \mu(u,r)=\sqrt{ur}\,H(ur).
$$
This follows by differentiating the angular integral defining $A$. Write $\mu=\mu(u,R)$ and $k=L_r(u,R)=uH(uR)$. The key cancellation is
$$
             \mu/k=\sqrt{R/u},\qquad e^{-R}\mu^2/k=D'(u).       \tag{2}
$$
