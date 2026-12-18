# Upper bound for arbitrary parallel probes

Assume $B>\kappa$. Extend the labeled-amplitude argument of [Qian, #3068](https://github.com/QingyunQian/OpenProblemHunter/blob/c8ef56076fd88b7f4e6ffa79eafc0480a936de53/problems/PC-002922-bright-illumination/proof.md) to common unknown phase. Heterodyne the transmitted signal at the channel input to get $U$. Under presence prepare the coherent amplitude vector
$$
          Y=\sqrt\kappa\,e^{i\theta}U+Z_{B-\kappa}
$$
with independent circular noise of variance $B-\kappa$ per coordinate. Under absence take $Y=Z_B$ independently. This realizes the channel: on coherent inputs the extra variance from heterodyne is $\kappa$, giving precisely the required displaced thermal state. Equality extends to all inputs, including those with entangled references. Indeed the expectation of any bounded output observable after the two maps differs by a bounded input observable whose coherent diagonal vanishes. Multiplying by $\exp\|\beta\|^2$ and comparing the powers of $\beta,\overline\beta$ yields all its number-basis matrix entries. Thus the maps agree on matrix units and hence also with a reference by finite-rank approximation.

Giving the receiver $U,Y$ suffices to simulate the return and the conditional reference, since the latter given $U$ is the same under either hypothesis. Also $\mathbb E\|U\|^2\le M(n+1)$ by the heterodyne second moment. If we replace the absence variance by $B-\kappa$, (2) and Jensen bound the joint TV by $D(s_+)$ where
$$
         s_+=\frac{M\kappa(n+1)}{B-\kappa}.
$$
Changing back adds at most $\epsilon=\sqrt{M(v-1-\log v)/2}$, $v=B/(B-\kappa)$, by the complex Gaussian relative entropy and Pinsker's inequality. The attainable coherent separation on p. 4 yields
$$
   2\Delta\le D(s_+)-D(sB/(B+1))+\epsilon .                    \tag{8}
$$
This bounds the optimum difference for each finite design above, not just for two specific receivers. The replacement is only for the bound; the two physical hypotheses use the same vacuum background.
