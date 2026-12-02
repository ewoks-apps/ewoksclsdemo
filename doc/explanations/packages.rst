The three Orange add-ons
========================

All three packages add widgets to the Orange canvas. They differ in how Ewoks executes their widgets:

* A native widget has its processing in the widget. Ewoks executes the widget. See :doc:`native_widgets`.
* An Ewoks widget shows an Ewoks task. Ewoks executes the task without the widget, so headless execution does not need a display.

.. list-table::
    :header-rows: 1

    * -
      - Orange-Spectroscopy
      - ewoksxas
      - est
    * - Developers
      - Quasar: CLS, Biolab (University of Ljubljana), SOLEIL, Elettra
      - ESRF
      - ESRF
    * - Techniques
      - Infrared, Raman, XAS, other spectra and hyperspectral images
      - XAS
      - XAS
    * - Orange widgets
      - Native
      - Ewoks
      - Ewoks
    * - Data between steps
      - Orange table
      - Orange table
      - ``XASObject``: an est object with the spectra and their results
    * - XAS algorithms
      - `extranormal3 <https://pypi.org/project/extranormal3/>`_
      - Larch
      - Larch or PyMca
    * - Input files
      - Orange readers and spectroscopy readers (OPUS, Agilent, ENVI, ...)
      - Bliss HDF5 (the layout of the ESRF control system)
      - HDF5, SPEC and ASCII
    * - License
      - GPL-3
      - MIT
      - MIT

* ewoksxas and Orange-Spectroscopy both use Orange tables. Their widgets connect in one workflow. See :doc:`../tutorials/mixed`.
* est has its own data model. The est widget "converter xas_obj -> Table" converts its results to an Orange table.
