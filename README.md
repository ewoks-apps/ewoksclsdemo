# ewoksclsdemo

[![Pipeline](https://github.com/ewoks-apps/ewoksclsdemo/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/ewoks-apps/ewoksclsdemo/actions/workflows/test.yml)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![License](https://img.shields.io/github/license/ewoks-apps/ewoksclsdemo)](https://github.com/ewoks-apps/ewoksclsdemo/blob/main/LICENSE.md)
[![Docs](https://readthedocs.org/projects/ewoksclsdemo/badge/?version=latest)](https://ewoksclsdemo.readthedocs.io/en/latest/?badge=latest)
[![PyPI](https://img.shields.io/pypi/v/ewoksclsdemo)](https://pypi.org/project/ewoksclsdemo/)

Ewoks workflows for X-ray absorption spectroscopy (XAS) with three Orange add-ons:

- [Orange-Spectroscopy](https://github.com/Quasars/orange-spectroscopy): the add-on of Quasar.
- [ewoksxas](https://ewoksxas.readthedocs.io): XAS with Ewoks widgets and Orange tables.
- [est](https://ewoksest.readthedocs.io): XAS with Ewoks widgets, PyMca and Larch.

Each workflow runs headless with the Ewoks core engine, or interactively in the Orange canvas.

## Getting started

```bash
pip install ewoksclsdemo
python -m ewoksclsdemo.example_data .
ewoks execute orange_spectroscopy_xas --workflow-module ewoksclsdemo.workflows \
    -pn "file:recent_urls=[\"file://$PWD/cu_foil.tab\"]" --engine orange
```

See the tutorials in the documentation.

## Documentation

https://ewoksclsdemo.readthedocs.io/
