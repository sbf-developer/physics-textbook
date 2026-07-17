PYTHON ?= python3
TEX = pdflatex

.PHONY: all figures checks pdf clean

all: figures checks pdf

figures:
	MPLCONFIGDIR=$${TMPDIR:-/tmp}/physics-mpl $(PYTHON) code/simulations.py

checks:
	$(PYTHON) code/physics_checks.py

pdf: figures
	$(TEX) -interaction=nonstopmode -halt-on-error main.tex
	makeindex main.idx
	$(TEX) -interaction=nonstopmode -halt-on-error main.tex
	$(TEX) -interaction=nonstopmode -halt-on-error main.tex

clean:
	rm -f main.aux main.idx main.ilg main.ind main.log main.out main.toc main.pdf
