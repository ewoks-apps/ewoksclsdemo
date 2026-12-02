Installation
============

Python 3.10 or higher is necessary. Install in a Python environment, for example a venv or a conda environment:

.. code-block:: bash

    pip install ewoksclsdemo

This installs Ewoks, Orange3, Orange-Spectroscopy, ewoksxas and est with Larch.

The comparison script in :doc:`../tutorials/compare` also needs matplotlib:

.. code-block:: bash

    pip install matplotlib

Host without display
--------------------

The Orange widgets need Qt, also in headless execution.
On a host without display, set the Qt platform before you execute a workflow:

.. code-block:: bash

    export QT_QPA_PLATFORM=offscreen
