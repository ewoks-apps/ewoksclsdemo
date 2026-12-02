Installation
============

Python 3.10 or higher is necessary. Install in a Python environment, for example a venv or a conda environment:

.. code-block:: bash

    pip install ewoksclsdemo

This installs Ewoks, Orange3, Orange-Spectroscopy, ewoksxas and est with Larch.

Host without display
--------------------

The workflows with Orange-Spectroscopy widgets (``orange_spectroscopy_xas`` and ``mixed_xas``) need Qt, also when they execute headless.
On a host without display, they stop with this message:

.. code-block:: text

    QT MESSAGE: could not connect to display

Set the Qt platform before you execute these workflows:

.. code-block:: bash

    export QT_QPA_PLATFORM=offscreen
