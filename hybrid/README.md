# PC-2922 · Quantum illumination with lossy idlers

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[15-page proof](proof.pdf) · [Theorems](result.md) · [Policy](policy.csv) · [Check output](check_output.txt) · [Technical record](log.md) · [Timed excerpts](trace.jsonl)

Supplement to [#3085](https://github.com/OpenRSI-Foundation/physics-commons/issues/3085). By allocating a coherent component and conditioning a binary idler measurement on its return, we extend the [earlier results](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/proof.pdf) to every fixed positive pure-loss storage efficiency. The original 90% certificate and its assumptions remain at the earlier pin.

* [Resources](experiment.md), [coherent bound](radial.md), [weak pairs](weak.md), [binary test](click.md), [decision bands](band.md), [gain and cost](response.md), [general proof](proof.md).
* [Finite table format](interval.md), [densities](density.md), [interval guarantee](endpoints.md), [first quadrature](midpoint.md), [second quadrature](polar.md), [checks and limits](checks.md), [prior work](context.md).

Run from this directory with assertions enabled. The first two independent calculations use only Python 3.12.3 and python-flint 0.9.0. The third is an optional high-precision diagnostic using mpmath 1.3.0. The policy was generated with NumPy 2.5.5 and SciPy 1.18.1; searching again is unnecessary for the proof. The last command uses Pandoc, pdfLaTeX and the parent layout.tex.

~~~sh
python3 -B verify.py
python3 -B polar.py
python3 -B limit.py
python3 -B generate.py | cmp - policy.csv
python3 -IB render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh), Python and libraries above, GitHub CLI, arXiv, DataCite, Ruff, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0, code Apache-2.0. This is a partial solution with its own checks, not an official challenge verifier.
