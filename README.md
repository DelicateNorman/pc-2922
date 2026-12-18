# PC-2922 · Bright illumination with a common unknown phase

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[14-page proof](proof.pdf) · [Results](result.md) · [Reproducibility and limits](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed excerpts](trace.jsonl)

For [PC-2922](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2922), extending [Qian #3068](https://github.com/OpenRSI-Foundation/physics-commons/issues/3068) to a different phase model. We bound the optimum error gap above and below. With 20,000 modes, 0.005 reflectivity, 100 thermal photons per return mode and 90% net idler efficiency, the quantum advantage exceeds 2.3, 1.8 and 1.3 percentage points respectively on the closed brightness intervals [1,2], [2,3] and [3,4]. The receiver architecture is prior work.

* [Experiment](model.md), [radial benchmark](radial.md), [concavity](concavity.md), [receiver](receiver.md), [exact count law](counts.md).
* [Finite ranges](interval.md), [certificate arithmetic](proof.md), [integer thresholds](uniform.md), [uniform existence](junction.md).
* [Converse](converse.md), [Poisson replacement](large.md), [sharp order](asymptotic.md), [prior work and scope](context.md).

From this directory with assertions enabled (Python 3.12.3). The first two commands need only the standard library. The next two require python-flint 0.9.0. The final optional command uses Pandoc and pdfLaTeX with the packages in layout.tex.

~~~sh
python3 -IB verify.py
python3 -IB generate.py | cmp - certificate.csv
python3 -B second.py
python3 -B scales.py
python3 -IB render.py
~~~

The programs check this solution, not arbitrary submissions. No official checker on the card. Tools: OpenAI Codex (gpt-6.3-astra xhigh), Python, SciPy, python-flint, OpenAlex, DataCite, GitHub CLI, arXiv, Ruff, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0, code Apache-2.0.
