Run an Orange-Spectroscopy workflow with Ewoks
==============================================

This tutorial executes the workflow ``orange_spectroscopy_xas``.
The workflow has only native widgets of Orange and Orange-Spectroscopy:

.. image:: img/canvas_orange_spectroscopy.png

.. list-table::
    :header-rows: 1

    * - Node id
      - Widget label
      - Widget
    * - ``file``
      - File
      - "File" (Orange): reads the spectrum.
    * - ``normalize``
      - XAS normalization
      - "Preprocess Spectra": normalizes the spectrum.
    * - ``exafs``
      - EXAFS extraction
      - "Preprocess Spectra": extracts k² chi(k).
    * - ``spectra``
      - k2 chi(k)
      - "Spectra": shows k² chi(k).

Ewoks uses the node id to give inputs to a node and to get its outputs.

Ewoks executes the same workflow in two ways:

* Headless, with the Ewoks core engine. Use this for automatic processing, for example after each scan.
* Interactively, in the Orange canvas. Use this to change the parameters and look at the data.

Install *ewoksclsdemo* first. See :doc:`../howtoguides/installation`.

Make the example data
---------------------

Run the commands in an empty directory:

.. code-block:: bash

    python -m ewoksclsdemo.example_data .

The command writes two files with the same XAS spectrum of a Cu foil:

* ``cu_foil.tab``: an Orange table. The column names are the energies in eV. The row is the absorption mu.
* ``cu_foil.h5``: an HDF5 file with the layout of Bliss, the control system of the ESRF. ewoksxas and est read this file. See :doc:`compare`.

Execute headless
----------------

On the command line:

.. code-block:: bash

    ewoks execute orange_spectroscopy_xas --workflow-module ewoksclsdemo.workflows \
        -pn "file:recent_urls=[\"file://$PWD/cu_foil.tab\"]" \
        --outputs end

* ``-pn NODE_ID:NAME=VALUE`` gives an input to a node.
  The input ``recent_urls`` of the node ``file`` is a setting of the Orange "File" widget.
* ``--outputs end`` prints the outputs of the last node: the k² chi(k) table in ``annotated_data``.

In Python:

.. code-block:: python

    from pathlib import Path
    from ewoks import execute_graph

    inputs = [
        {
            "id": "file",
            "name": "recent_urls",
            "value": [Path("cu_foil.tab").absolute().as_uri()],
        }
    ]
    results = execute_graph(
        "orange_spectroscopy_xas",
        load_options={"root_module": "ewoksclsdemo.workflows"},
        inputs=inputs,
        outputs=[{"id": "exafs", "name": "preprocessed_data"}],
    )
    k2chi = results["preprocessed_data"]  # an Orange Table

To change a parameter, give the setting ``storedsettings`` of the "Preprocess Spectra" widget.
For example, change the k-weight of the EXAFS extraction from 2 to 3 and execute the workflow again:

.. code-block:: python

    storedsettings = {
        "name": "",
        "preprocessors": [
            [
                "orangecontrib.infrared.extractexafs",
                {
                    "edge": 8980.5,  # edge energy (eV)
                    "extra_from": 20.0,  # start of the fit range (eV from the edge)
                    "extra_to": 800.0,  # end of the fit range (eV from the edge)
                    "poly_deg": 7,  # degree of the background polynomial
                    "kweight": 3,  # k-weight of the fit
                    "m": 3,  # k-weight of the output
                },
            ]
        ],
    }
    inputs.append({"id": "exafs", "name": "storedsettings", "value": storedsettings})
    results = execute_graph(
        "orange_spectroscopy_xas",
        load_options={"root_module": "ewoksclsdemo.workflows"},
        inputs=inputs,
        outputs=[{"id": "exafs", "name": "preprocessed_data"}],
    )

The name ``orangecontrib.infrared.extractexafs`` is the identifier that Orange-Spectroscopy gives to the "Polynomial EXAFS extraction" step.

Execute in the Orange canvas
----------------------------

Execute the workflow with the Orange engine:

.. code-block:: bash

    ewoks execute orange_spectroscopy_xas --workflow-module ewoksclsdemo.workflows \
        -pn "file:recent_urls=[\"file://$PWD/cu_foil.tab\"]" \
        --engine orange

The Orange canvas opens with the workflow and executes it.
Double-click a widget to open it:

.. image:: img/widget_exafs.png

Change the parameters in the widget. The widgets after it execute again.

To save the workflow for the Ewoks core engine, use **File → Export Ewoks workflow...**.
To open an Ewoks workflow in the canvas, start ``ewoks-canvas`` and use **File → Import Ewoks workflow...**.
