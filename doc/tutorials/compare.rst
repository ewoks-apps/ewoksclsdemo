Compare Orange-Spectroscopy, ewoksxas and est
=============================================

This tutorial processes the same Cu foil spectrum with three Ewoks workflows and compares the results.
The workflows have the same steps:

.. list-table::
    :header-rows: 1

    * - Step
      - ``orange_spectroscopy_xas``
      - ``ewoksxas_xas``
      - ``est_xas``
    * - Read
      - File (``cu_foil.tab``)
      - Read Sources, Read Scans (``cu_foil.h5``)
      - Read (``cu_foil.h5``)
    * - Normalize
      - XAS normalization
      - Normalize (Larch ``pre_edge``)
      - pre_edge (Larch)
    * - Extract chi(k)
      - EXAFS extraction (polynomial background)
      - AutoBK (Larch ``autobk``)
      - autobk (Larch)
    * - Fourier transform
      - —
      - Xftf (Larch ``xftf``)
      - xftf (Larch)
    * - Save
      - —
      - —
      - Write (HDF5)

The normalization and the Fourier transform use the same parameters.
The chi(k) extraction uses a different background method in Orange-Spectroscopy.
See :doc:`../reference/workflows`.

Install *ewoksclsdemo* and matplotlib first. See :doc:`../howtoguides/installation`.

Execute the workflows
---------------------

Download :download:`compare_xas.py <../../scripts/compare_xas.py>`, then:

.. code-block:: bash

    python compare_xas.py .

The script writes the example data, executes the three workflows with the Ewoks core engine and saves the plot ``xas_comparison.png``:

.. image:: img/xas_comparison.png

It also prints the edge step of each package:

.. code-block:: text

    Orange-Spectroscopy  e0 = -, edge step = 2.7330
    ewoksxas             e0 = 8980.5, edge step = 2.7365
    est                  e0 = 8980.5, edge step = 2.7365

Look at the results
-------------------

* The normalized spectra are the same.
* ewoksxas and est give the same chi(k) and chi(R). Both use Larch.
* The chi(k) of Orange-Spectroscopy has the same shape, but its amplitude is smaller by a factor equal to the edge step (2.73).
  The "XAS normalization" divides the spectrum by the edge step.
  The "EXAFS extraction" then divides the normalized spectrum by the edge step a second time.

Get the results
---------------

Orange-Spectroscopy and ewoksxas give Orange tables. Get them with ``outputs`` of ``execute_graph``:

.. literalinclude:: ../../scripts/compare_xas.py
    :pyobject: run_ewoksxas

est saves the results in an HDF5 file, in the group ``1.1/results``:

.. literalinclude:: ../../scripts/compare_xas.py
    :pyobject: run_est
