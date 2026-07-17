# Physics from First Principles

Editable LaTeX and Python source for **Physics from First Principles: Matter, Motion, Fields, and the Structure of Reality** by Scott Brodie Forsyth.

## Build

Requirements:

- a LaTeX distribution with `pdflatex` and `makeindex`;
- Python 3.10+;
- `numpy` and `matplotlib`.

From this directory:

```bash
python code/simulations.py
python code/physics_checks.py
make pdf
```

The build runs LaTeX twice, creates the index, and writes `main.pdf`. A verified prebuilt edition is included as [`physics_from_first_principles.pdf`](physics_from_first_principles.pdf).

## Structure

- `main.tex` - complete manuscript, exercises, solutions, glossary, appendices, bibliography, and index.
- `references.bib` - machine-readable reference list for future expansion.
- `QA_REPORT.md` - release checks, source basis, and visual inspection record.
- `requirements.txt` - Python dependencies for the figure scripts.
- `code/simulations.py` - generates the two figures used in the manuscript.
- `code/physics_checks.py` - independent dimensional and numerical checks.
- `figures/` - generated vector figures.
- `Makefile` - reproducible build commands.

The manuscript states assumptions and domains of validity near each major equation. Constants are based on the BIPM SI Brochure and 2022 CODATA values available from NIST at the time of writing. The bibliography separates institutional standards, primary historical papers, and standard teaching references.
