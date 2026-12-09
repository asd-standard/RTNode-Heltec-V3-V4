SPHINXOPTS    ?= -W --keep-going
SPHINXBUILD   ?= $(if $(wildcard ../.venv-docs/bin/sphinx-build),../.venv-docs/bin/sphinx-build,sphinx-build)
SOURCEDIR      = .
BUILDDIR       = _build

.PHONY: help html clean linkcheck serve

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)

html:
	@$(SPHINXBUILD) -M html "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)

clean:
	@$(SPHINXBUILD) -M clean "$(SOURCEDIR)" "$(BUILDDIR)"

linkcheck:
	@$(SPHINXBUILD) -M linkcheck "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)

serve:
	python3 -m http.server 8000 --directory "$(BUILDDIR)/html"
