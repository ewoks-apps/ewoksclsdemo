Use Orange-Spectroscopy widgets on beamline data
================================================

The workflow ``mixed_xas`` reads scans from HDF5 files with the ewoksxas tasks "Read Sources" and "Read Scans".
The Orange-Spectroscopy widgets "XAS normalization", "EXAFS extraction" and "Spectra" then process the scans,
as in :doc:`orange_spectroscopy`.
The ewoksxas tasks and the Orange-Spectroscopy widgets exchange Orange tables, so they connect directly.

Install *ewoksclsdemo* first. See :doc:`../howtoguides/installation`.
Make the example data in an empty directory:

.. code-block:: bash

    python -m ewoksclsdemo.example_data .

Execute headless:

.. code-block:: bash

    ewoks execute mixed_xas --workflow-module ewoksclsdemo.workflows \
        -pn "read_sources:file_paths=[\"$PWD/cu_foil.h5\"]" \
        --outputs end

The command prints the k² chi(k) table, as in :doc:`orange_spectroscopy`.

Execute in the Orange canvas:

.. code-block:: bash

    ewoks execute mixed_xas --workflow-module ewoksclsdemo.workflows \
        -pn "read_sources:file_paths=[\"$PWD/cu_foil.h5\"]" \
        --engine orange

Use your own HDF5 files
-----------------------

The node ``read_sources`` finds the scans in the files.
A scan is an HDF5 group at the root of the file, for example ``/1.1`` in ``cu_foil.h5``.
The workflow processes all scans of all files.
To select scans, give the input ``filters`` of ``read_sources``.
For example, select only scan 2:

.. code-block:: bash

    -pn 'read_sources:filters=[{"class": "ScanNumberFilter", "name": "Scan Number", "value": "2", "path": ""}]'

The input ``parameters`` of the node ``read_scans`` gives the datasets to read in each scan.
Each path starts with ``/`` and is relative to the scan group: ``/measurement/energy`` is ``/1.1/measurement/energy`` in scan ``1.1``.
For example, read the energy from ``/measurement/mono_energy`` and mu from ``/measurement/mu_trans``:

.. code-block:: bash

    ewoks execute mixed_xas --workflow-module ewoksclsdemo.workflows \
        -pn "read_sources:file_paths=[\"$PWD/myfile.h5\"]" \
        -pn 'read_scans:parameters={"x": "/measurement/mono_energy", "counters": [{"name": "mu", "path": "/measurement/mu_trans"}]}' \
        --outputs end

The edge energy is 8980.5 eV (Cu K edge).
For another edge, change the parameter "Edge" in the widgets "XAS normalization" and "EXAFS extraction",
or give the input ``storedsettings`` of the nodes ``normalize`` and ``exafs``. See :doc:`orange_spectroscopy`.
