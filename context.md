# Prior work and limits

The motivation is the [PC-2922 problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2922) and [Gallego Torromé and Barzanjeh, Advances in Quantum Radar and Quantum LiDAR](https://arxiv.org/abs/2310.07198v1). A bright **total** signal can have very low brightness per mode. Here $n$ is the latter, and the squeezed source actually uses equal brightness in every transmitted mode.

[Qingyun Qian, #3068](https://github.com/OpenRSI-Foundation/physics-commons/issues/3068), [fixed proof](https://github.com/QingyunQian/OpenProblemHunter/blob/c8ef56076fd88b7f4e6ffa79eafc0480a936de53/problems/PC-002922-bright-illumination/proof.md), gives finite bounds for known phase with a hetero-homodyne receiver on $[1,1.2]$. We use the same four channel and resource parameters for Theorem 1, and extend the latent-amplitude comparison and the measure-and-prepare upper bound to a different statistical experiment. The two error margins are not a direct ranking of receivers.

[Chen and Zhuang, §§III–IV and Appendix B](https://arxiv.org/abs/2212.08190v1) already analyze common uniform phase, heterodyne-controlled combining, photon counts and the coherent benchmark. We do not claim the architecture or phase model as new. We use the marginal count with idler attenuation, factor its generating function, prove a concave bound for labeled mixtures, and certify bright finite intervals. See also [Shi, Zhang, Shapiro, Zhang and Zhuang](https://arxiv.org/abs/2309.12629v2) for correlation conversion.

[Shiraiwa and Kukita](https://arxiv.org/abs/2608.13997v1) study a worst-case exponent with independent identical measurements in a low-reflectivity limit. Our combiner selects a mode across the whole block; the test is not a repetition of independent per-pair measurements.

These results bracket the difference of the two optimal errors. They give an attainable test and exclude a larger scaling in Theorem 3, without optimizing the entire quantum class. Noise in the combiner, unknown mode matching, nonuniform backgrounds, detector dark counts and the cost of the local reference are not modeled.
