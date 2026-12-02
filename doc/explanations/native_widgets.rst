Native Orange widgets in Ewoks
==============================

A native Orange widget is a widget that does not know Ewoks, for example the widgets of Orange3 and Orange-Spectroscopy.
`ewoksorange <https://ewoksorange.readthedocs.io>`_ executes a native widget as an Ewoks task.

In the workflow file, a native widget is a node of type ``generated``:

.. code-block:: json

    {
        "id": "exafs",
        "task_type": "generated",
        "task_identifier": "orangecontrib.spectroscopy.widgets.owpreprocess.OWPreprocess",
        "task_generator": "ewoksorange.gui.workflows.task_wrappers.owwidget_task_wrapper",
        "default_inputs": [
            {"name": "autocommit", "value": true},
            {"name": "storedsettings", "value": {"name": "", "preprocessors": ["..."]}}
        ]
    }

When the ``core`` engine executes the node, the task:

1. Creates the widget without showing it.
2. Gives the node inputs to the widget: a name of a setting sets the setting, a name of an input signal sends the value to the input.
3. Waits for the output signals and returns them as task outputs.

``ewoks show WORKFLOW`` lists the inputs of each node.
The outputs have the names of the output signals in the code of the widget,
for example ``preprocessed_data`` for "Preprocess Spectra".

In the Orange canvas, the node is the normal widget.
Ewoks gives the node inputs to the widget as settings or input signals.

A native widget does its processing in the widget, so the ``core`` engine needs Qt.
On a host without display, see :doc:`../howtoguides/installation`.
