# Release QA report

**Artifact:** Physics from First Principles: Matter, Motion, Fields, and the Structure of Reality  
**Author:** Scott Brodie Forsyth  
**Build date:** 17 July 2026  
**Format:** A4 PDF, 52 pages

## Checks completed

- Generated both vector figures with `code/simulations.py`.
- Ran `code/physics_checks.py`: all dimensional and numerical assertions passed.
- Compiled with `make pdf` using `pdflatex` and `makeindex`.
- Confirmed that the final PDF has one valid EOF marker, is not encrypted, and has embedded metadata for title and author.
- Extracted text with Poppler to check that the manuscript, glossary, appendices, bibliography, and index are present.
- Rendered all 52 pages to PNG contact sheets and visually inspected the cover, contents, representative chapter pages, both figures, constants table, bibliography, and index.
- Corrected a running-header collision found during visual inspection; the final LaTeX log contains no overfull/underfull boxes, undefined citations, or LaTeX errors.

## Reference and fact-check basis

The SI definitions and defining constants are anchored to the BIPM SI Brochure, 9th edition revised in 2026. Measured fundamental constants use the 2022 CODATA recommendations and NIST's constants database. The astronomical unit follows IAU 2015 Resolution B3. Particle-physics statements are scoped to the Particle Data Group review. Historical attributions are linked to primary papers by Newton, Maxwell, Planck, Einstein, Schrödinger, and Bell; standard textbooks in the bibliography are used for pedagogical derivations and domain-of-validity checks.

The numerical examples are intentionally rounded where the surrounding physical model is approximate. Exact SI-defining constants are distinguished from measured constants such as \(G\), and the text states assumptions before applying idealized equations.
