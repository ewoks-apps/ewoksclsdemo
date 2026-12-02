Use Orange-Spectroscopy widgets on beamline data
================================================

The workflow ``mixed_xas`` reads a scan from an HDF5 file with ewoksxas,
and processes it with the widgets of Orange-Spectroscopy.
Ewoks tasks and native Orange widgets exchange Orange tables, so they connect directly.

Install *ewoksclsdemo* first. See :doc:`../howtoguides/installation`.
Make the example data in an empty directory:

.. code-block:: bash

    python -m ewoksclsdemo.example_data .

Execute headless:

.. code-block:: bash

    ewoks execute mixed_xas --workflow-module ewoksclsdemo.workflows \
        -pn "read_sources:file_paths=[\"$PWD/cu_foil.h5\"]" \
        --outputs end

Execute in the Orange canvas:

.. code-block:: bash

    ewoks execute mixed_xas --workflow-module ewoksclsdemo.workflows \
        -pn "read_sources:file_paths=[\"$PWD/cu_foil.h5\"]" \
        --engine orange

Use your own HDF5 files
-----------------------

The node ``read_sources`` finds the scans in the files.
A scan is an HDF5 group at the root of the file, for example ``/1.1`` in ``cu_foil.h5``.

The input ``parameters`` of the node ``read_scans`` gives the datasets to read in each scan.
The paths are relative to the scan group.
For example, read the energy from ``/1.1/measurement/mono_energy`` and mu from ``/1.1/measurement/mu_trans``:

.. code-block:: bash

    ewoks execute mixed_xas --workflow-module ewoksclsdemo.workflows \
        -pn "read_sources:file_paths=[\"$PWD/myfile.h5\"]" \
        -pn 'read_scans:parameters={"x": "/measurement/mono_energy", "counters": [{"name": "mu", "path": "/measurement/mu_trans"}]}'
