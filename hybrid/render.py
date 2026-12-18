"""Typeset the manuscript with Pandoc and pdfLaTeX."""

import re
from pathlib import Path
from subprocess import run

parts = "result experiment radial weak click band response proof interval density endpoints midpoint polar checks context".split()
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "../layout.tex",
        "-V",
        "geometry:margin=20mm",
        "-V",
        "papersize:b5",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(
        re.sub(r"\[([^\]]+)\]\(([\w.]+)\)", r"\1", Path(p + ".md").read_text())
        for p in parts
    ),
    text=True,
    check=True,
)
