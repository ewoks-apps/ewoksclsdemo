Ewoks Workflows
===============

.. list-table::
    :header-rows: 1

    * - Workflow name
      - Tasks
      - Necessary inputs
    * - ``orange_spectroscopy_xas``
      - File → XAS normalization → EXAFS extraction → Spectra (Orange-Spectroscopy)
      - ``file:recent_urls``: list with the URL of an Orange table, for example ``["file:///data/cu_foil.tab"]``
    * - ``ewoksxas_xas``
      - Read Sources → Read Scans → Normalize, and Read Scans → AutoBK → Xftf (ewoksxas)
      - ``read_sources:file_paths``: list of HDF5 files
    * - ``est_xas``
      - Read → pre_edge → autobk → xftf → Write (est with Larch)
      - ``read:input_information``: the energy and mu datasets, see below.
        ``write:output_file``: the HDF5 file for the results.
    * - ``mixed_xas``
      - Read Sources → Read Scans (ewoksxas) → XAS normalization → EXAFS extraction → Spectra (Orange-Spectroscopy)
      - ``read_sources:file_paths``: list of HDF5 files

The ``input_information`` of ``est_xas`` gives the datasets as silx URLs:

.. code-block:: json

    {
        "channel_url": "silx:///data/cu_foil.h5?/1.1/measurement/energy",
        "spectra_url": "silx:///data/cu_foil.h5?/1.1/measurement/mu",
        "energy_unit": "electron_volt"
    }

Parameters
----------

All workflows process the Cu K edge with these parameters:

* Edge energy e0: Larch finds 8980.5 eV. Orange-Spectroscopy does not find it, so the workflows give 8980.5 eV.
* Pre-edge fit: -200 eV to -30 eV from the edge.
* Post-edge fit: 50 eV to 800 eV from the edge, polynomial of degree 2.
* chi(k) background:

  * Larch (ewoksxas, est): spline with ``rbkg`` = 1.0 Å, k-weight 2.
  * Orange-Spectroscopy: polynomial of degree 7 from 20 eV to 800 eV from the edge, k-weight 2.

* Fourier transform (ewoksxas, est): k from 3 to 14 Å\ :sup:`-1`, Kaiser window, dk = 1, k-weight 2.

Load a workflow
---------------

To load a workflow by its short name, give the Python package of the workflows.

On the command line, use ``--workflow-module``:

.. code-block:: bash

    ewoks execute orange_spectroscopy_xas --workflow-module ewoksclsdemo.workflows -pn ...

In Python, use ``root_module``:

.. code-block:: python

    from ewoks import execute_graph

    execute_graph(
        "orange_spectroscopy_xas",
        inputs=[
            {
                "id": "file",
                "name": "recent_urls",
                "value": ["file:///data/cu_foil.tab"],
            }
        ],
        load_options={"root_module": "ewoksclsdemo.workflows"},
    )
