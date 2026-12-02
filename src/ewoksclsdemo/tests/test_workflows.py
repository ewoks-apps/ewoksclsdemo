import pytest
from ewoks import execute_graph
from ewokscore.workflow_discovery import discover_workflows_from_modules

from ..example_data import save_example_data


def test_discover_workflows():
    workflows = discover_workflows_from_modules("ewoksclsdemo.workflows.*")
    assert sorted(workflows) == [
        "ewoksclsdemo.workflows.est_xas",
        "ewoksclsdemo.workflows.ewoksxas_xas",
        "ewoksclsdemo.workflows.mixed_xas",
        "ewoksclsdemo.workflows.orange_spectroscopy_xas",
    ]


@pytest.mark.parametrize("engine", ["core", "orange"])
@pytest.mark.parametrize(
    "workflow", ["orange_spectroscopy_xas", "ewoksxas_xas", "est_xas", "mixed_xas"]
)
def test_execute_workflow(workflow, engine, tmp_path, ewoksorange_qtapp):
    files = save_example_data(tmp_path)
    h5_file = str(files["h5"])
    inputs = {
        "orange_spectroscopy_xas": [
            {"id": "file", "name": "recent_urls", "value": [files["tab"].as_uri()]}
        ],
        "ewoksxas_xas": [
            {"id": "read_sources", "name": "file_paths", "value": [h5_file]}
        ],
        "mixed_xas": [{"id": "read_sources", "name": "file_paths", "value": [h5_file]}],
        "est_xas": [
            {
                "id": "read",
                "name": "input_information",
                "value": {
                    "channel_url": f"silx://{h5_file}?/1.1/measurement/energy",
                    "spectra_url": f"silx://{h5_file}?/1.1/measurement/mu",
                    "energy_unit": "electron_volt",
                },
            },
            {"id": "write", "name": "output_file", "value": str(tmp_path / "est.h5")},
        ],
    }[workflow]
    options = {"no_gui": True, "timeout": 60} if engine == "orange" else {}

    execute_graph(
        workflow,
        engine=engine,
        inputs=inputs,
        load_options={"root_module": "ewoksclsdemo.workflows"},
        merge_outputs=False,
        **options,
    )
