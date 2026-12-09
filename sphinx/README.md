# RTNode Sphinx documentation

This directory is the Sphinx source for the RTNode documentation. The
structure follows the repository: `firmware/` covers the root firmware
modules, `reticulum/` covers `lib/microReticulum`, `build/` covers
`platformio.ini`, `flash.py`, releases and board files, and `diagnostics/`
covers `tools/`, `tests/` and the Python module.

The pages are intentionally stubs for the first pass. Each has a `Source:`
line and a short scope statement, and `overview/repository-map.md` maps source
paths to pages. Content will be filled in without changing the tree.

## Local build

From the repository root:

```bash
python3 -m venv .venv-docs
.venv-docs/bin/pip install -r sphinx/requirements.txt
make -C sphinx html
```

The Makefile uses `.venv-docs/bin/sphinx-build` automatically when it exists,
so no shell activation is required. Open `sphinx/_build/html/index.html`, or
serve it:

```bash
make -C sphinx serve
# http://localhost:8000
```

Other targets:

```bash
make -C sphinx clean
make -C sphinx linkcheck
```

`SPHINXOPTS` defaults to `-W --keep-going`, so documentation warnings fail the
build. The generated output under `sphinx/_build/` is not committed.

## API reference

Breathe and Doxygen are deliberately deferred. `sphinx/api/index.md` is a
placeholder; add Breathe later for `lib/microReticulum` once the module pages
are stable and the public headers have Doxygen comments.
