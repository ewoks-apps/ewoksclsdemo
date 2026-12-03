# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.1] - 2026-12-03

### Changed

- Require ewoks 7.0 and ewokscore 5.1.

## [1.0.0] - 2026-12-02

### Added

- Workflow `orange_spectroscopy_xas`: XAS normalization and EXAFS extraction with Orange-Spectroscopy widgets.
- Workflow `ewoksxas_xas`: XAS normalization, EXAFS extraction and Fourier transform with ewoksxas.
- Workflow `est_xas`: XAS normalization, EXAFS extraction and Fourier transform with est.
- Workflow `mixed_xas`: ewoksxas HDF5 reader with Orange-Spectroscopy widgets.
- `python -m ewoksclsdemo.example_data`: XAS spectrum of a Cu foil as Orange table and HDF5 file.
- Script `compare_xas.py`: compare the results of Orange-Spectroscopy, ewoksxas and est.
- Documentation with tutorials.

[Unreleased]: https://github.com/ewoks-apps/ewoksclsdemo/compare/v1.0.1...HEAD
[1.0.1]: https://github.com/ewoks-apps/ewoksclsdemo/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/ewoks-apps/ewoksclsdemo/releases/tag/v1.0.0
