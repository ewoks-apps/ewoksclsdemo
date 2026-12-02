Compare Orange-Spectroscopy, ewoksxas and est
=============================================

This tutorial processes the same Cu foil spectrum with three workflows and compares the results:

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
      - EXAFS extraction (polynomial background), from the normalized spectrum
      - AutoBK (Larch ``autobk``), from the raw spectrum
      - autobk (Larch), from the raw spectrum
    * - Fourier transform
      - —
      - Xftf (Larch ``xftf``)
      - xftf (Larch)
    * - Save
      - —
      - —
      - Write (``est_xas.h5``)

Larch ``autobk`` divides the raw spectrum by the edge step itself.

All workflows normalize with the same parameters.
ewoksxas and est also extract chi(k) and do the Fourier transform with the same parameters.
See :doc:`../reference/workflows`.

Install *ewoksclsdemo* first. See :doc:`../howtoguides/installation`.

Execute the workflows
---------------------

Download :download:`compare_xas.py <../../scripts/compare_xas.py>`, then:

.. code-block:: bash

    python compare_xas.py .

The script writes the example data, executes the three workflows with the ``core`` engine and saves the plot ``xas_comparison.png``:

.. image:: img/xas_comparison.png

It also prints the edge energy e0 and the edge step of each package:

.. code-block:: text

    Orange-Spectroscopy  e0 = 8980.5 eV, edge step = 2.7330
    ewoksxas             e0 = 8980.5 eV, edge step = 2.7365
    est                  e0 = 8980.5 eV, edge step = 2.7365

Larch (ewoksxas and est) finds e0 in the spectrum.
Orange-Spectroscopy does not find e0: the workflow gives it as the parameter "Edge" of the "XAS normalization".

Before the results, Ewoks prints a log line when each task starts and finishes.
The Orange-Spectroscopy widgets also print two warnings. See :doc:`orange_spectroscopy`.

Look at the results
-------------------

* The normalized spectra are the same.
* ewoksxas and est give the same chi(k) and chi(R).
* The chi(k) of Orange-Spectroscopy has the same shape, but its amplitude is smaller by a factor equal to the edge step (2.73):

  * The "XAS normalization" divides the spectrum by the edge step.
  * The "EXAFS extraction" divides the normalized spectrum by the edge step a second time.
  * To get the correct amplitude, multiply the chi(k) of Orange-Spectroscopy by the edge step.
    The table of the "XAS normalization" has the edge step in the column ``edge_jump``.

Get the results
---------------

The functions ``run_orange_spectroscopy``, ``run_ewoksxas`` and ``run_est`` in ``compare_xas.py`` get the results:

* Orange-Spectroscopy and ewoksxas give Orange tables. The script gets them with ``outputs`` of ``execute_graph``.
* The chi(R) table of ewoksxas has two rows per spectrum: the real and the imaginary part.
* est saves the results in the HDF5 file ``est_xas.h5``, in the group ``1.1/results``.
