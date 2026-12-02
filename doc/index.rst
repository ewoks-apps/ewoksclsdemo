ewoksclsdemo |version|
======================

*ewoksclsdemo* runs X-ray absorption spectroscopy (XAS) workflows with `Ewoks <https://ewoks.esrf.fr>`_.
It is a demonstration of Ewoks for the Canadian Light Source (CLS).

The workflows use three Orange add-ons:

* `Orange-Spectroscopy <https://github.com/Quasars/orange-spectroscopy>`_: the spectroscopy add-on of `Quasar <https://quasar.codes>`_.
* `ewoksxas <https://ewoksxas.readthedocs.io>`_: XAS with Larch.
* `est <https://ewoksest.readthedocs.io>`_: XAS with Larch or PyMca.

Each workflow runs headless with the Ewoks core engine, or interactively in the Orange canvas.

*ewoksclsdemo* has been developed by the `Software group <http://www.esrf.eu/Instrumentation/software>`_
of the `European Synchrotron <https://www.esrf.eu/>`_.

.. admonition:: Quick Start

   .. code-block:: bash

      pip install ewoksclsdemo

   Then run an Orange-Spectroscopy workflow: see :doc:`tutorials/orange_spectroscopy`.

.. toctree::
   :hidden:

   tutorials
   howtoguides
   explanations
   reference
