"""Process the Cu foil spectrum with Orange-Spectroscopy, ewoksxas and est, and plot the results.

.. code-block:: bash

    python compare_xas.py DIRECTORY
"""

import sys
from pathlib import Path

import h5py
import matplotlib.pyplot as plt
from ewoks import execute_graph
from ewoksxas.converters.orange import Converter
from orangecontrib.spectroscopy.data import getx

from ewoksclsdemo.example_data import save_example_data

LOAD_OPTIONS = {"root_module": "ewoksclsdemo.workflows"}


def run_orange_spectroscopy(tab_file: Path) -> dict:
    results = execute_graph(
        "orange_spectroscopy_xas",
        load_options=LOAD_OPTIONS,
        inputs=[{"id": "file", "name": "recent_urls", "value": [tab_file.as_uri()]}],
        outputs=[
            {"id": "normalize", "name": "preprocessed_data", "new_name": "norm"},
            {"id": "normalize", "name": "preprocessor", "new_name": "normalization"},
            {"id": "exafs", "name": "preprocessed_data", "new_name": "exafs"},
        ],
    )
    norm, exafs = results["norm"], results["exafs"]
    return {
        "e0": results["normalization"].preprocessors[0].edge,
        "edge step": norm.get_column("edge_jump")[0],
        "norm": (getx(norm), norm.X[0]),
        "k2chi": (getx(exafs), exafs.X[0]),
    }


def run_ewoksxas(h5_file: Path) -> dict:
    results = execute_graph(
        "ewoksxas_xas",
        load_options=LOAD_OPTIONS,
        inputs=[{"id": "read_sources", "name": "file_paths", "value": [str(h5_file)]}],
        outputs=[
            {"id": "normalize", "name": "Data", "new_name": "norm"},
            {"id": "autobk", "name": "Data", "new_name": "chi"},
            {"id": "xftf", "name": "Data", "new_name": "chir"},
        ],
    )
    norm, chi = results["norm"], results["chi"]
    k = getx(chi)
    r, chir = Converter.from_table(results["chir"]).complex_features
    return {
        "e0": norm.get_column("e0")[0],
        "edge step": norm.get_column("edge_step")[0],
        "norm": (getx(norm), norm.X[0]),
        "k2chi": (k, k**2 * chi.X[0]),
        "chir": (r.astype(float), abs(chir[0])),
    }


def run_est(h5_file: Path, output_file: Path) -> dict:
    input_information = {
        "channel_url": f"silx://{h5_file}?/1.1/measurement/energy",
        "spectra_url": f"silx://{h5_file}?/1.1/measurement/mu",
        "energy_unit": "electron_volt",
    }
    execute_graph(
        "est_xas",
        load_options=LOAD_OPTIONS,
        inputs=[
            {"id": "read", "name": "input_information", "value": input_information},
            {"id": "write", "name": "output_file", "value": str(output_file)},
        ],
    )
    with h5py.File(output_file, "r") as h5:
        results = h5["1.1/results"]
        k = results["exafs/k"][()]
        return {
            "e0": results["statistics/e0"][()],
            "edge step": results["statistics/edge_step"][()],
            "norm": (
                results["normalized/energy"][()],
                results["normalized/flatten_mu"][()],
            ),
            "k2chi": (k, k**2 * results["exafs/chi"][()]),
            "chir": (results["ft/radius"][()], results["ft/intensity"][()]),
        }


def main(directory: str) -> None:
    directory = Path(directory).absolute()
    files = save_example_data(directory)
    results = {
        "Orange-Spectroscopy": run_orange_spectroscopy(files["tab"]),
        "ewoksxas": run_ewoksxas(files["h5"]),
        "est": run_est(files["h5"], directory / "est_xas.h5"),
    }

    for package, result in results.items():
        print(
            f"{package:20s} e0 = {result['e0']:.1f} eV, edge step = {result['edge step']:.4f}"
        )

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    titles = {
        "norm": ("Normalized mu(E)", "Energy (eV)"),
        "k2chi": ("k² chi(k)", "k (1/Å)"),
        "chir": ("|chi(R)|", "R (Å)"),
    }
    for ax, (key, (title, xlabel)) in zip(axes, titles.items()):
        for package, result in results.items():
            if key in result:
                ax.plot(*result[key], label=package)
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.legend()
    axes[0].set_xlim(8900, 9200)
    axes[2].set_xlim(0, 6)
    fig.tight_layout()
    filename = directory / "xas_comparison.png"
    fig.savefig(filename)
    print(filename)


if __name__ == "__main__":
    main(sys.argv[1])
