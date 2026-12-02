"""Write the example XAS spectrum of a Cu foil in the formats of the demo workflows.

.. code-block:: bash

    python -m ewoksclsdemo.example_data DIRECTORY
"""

import argparse
from importlib import resources
from pathlib import Path

import h5py
import numpy


def save_example_data(directory: str | Path) -> dict[str, Path]:
    """Write the Cu K-edge spectrum as ``cu_foil.tab`` and ``cu_foil.h5``.

    * ``cu_foil.tab``: an Orange table with one row per spectrum and the
      energies (eV) as column names, for Orange-Spectroscopy.
    * ``cu_foil.h5``: a Bliss-like scan ``1.1`` with ``measurement/energy`` and
      ``measurement/mu``, for ewoksxas and est.
    """
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    energy, mu = _load_spectrum()

    tab_file = directory / "cu_foil.tab"
    with open(tab_file, "w") as fh:
        fh.write("\t".join(f"{value:g}" for value in energy) + "\n")
        fh.write("\t".join("continuous" for _ in energy) + "\n")
        fh.write("\t".join("" for _ in energy) + "\n")
        fh.write("\t".join(f"{value:.7g}" for value in mu) + "\n")

    h5_file = directory / "cu_foil.h5"
    with h5py.File(h5_file, "w") as nxroot:
        nxroot.attrs["NX_class"] = "NXroot"
        scan = nxroot.create_group("1.1")
        scan.attrs["NX_class"] = "NXentry"
        scan["title"] = "Cu foil, K edge, room temperature"
        scan["start_time"] = "2001-06-26T22:27:31"
        scan["end_time"] = "2001-06-26T22:57:31"
        measurement = scan.create_group("measurement")
        measurement.attrs["NX_class"] = "NXcollection"
        measurement["energy"] = energy
        measurement["energy"].attrs["units"] = "eV"
        measurement["mu"] = mu

    return {"tab": tab_file, "h5": h5_file}


def _load_spectrum() -> tuple[numpy.ndarray, numpy.ndarray]:
    source = resources.files("ewoksclsdemo.resources") / "cu_rt01.xmu"
    with resources.as_file(source) as filename:
        energy, mu, _ = numpy.loadtxt(filename, unpack=True)
    return energy, mu


def _main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", help="Output directory")
    args = parser.parse_args()
    for filename in save_example_data(args.directory).values():
        print(filename)


if __name__ == "__main__":
    _main()
