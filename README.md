# vessel-machines

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481208.svg)](https://doi.org/10.5281/zenodo.25481208)

Simulated analogue machines for the most precise ancient Egyptian-style stone vases, with no stored-program controller. Nothing has been built. Here are designs, fits to real outlines, error simulations and a loss chain from settings to stone.

Code and results behind paper 4 by C. J. Tyrie (Verax Antiquity, ORCID [0009-0003-9218-1573](https://orcid.org/0009-0003-9218-1573)): **No Turing machine required** ([doi:10.5281/zenodo.25657931](https://doi.org/10.5281/zenodo.25657931); `papers/paper4_no_turing_machine.md`, supplement in `papers/paper4_supplement.md`).

The measurements it builds on are in [stone-vessel-metrology](https://github.com/verax-antiquity/stone-vessel-metrology) (papers 1–3, [doi:10.5281/zenodo.25421296](https://doi.org/10.5281/zenodo.25421296)). That repo holds the scan pipeline, the `stonevessel` package and the measured roundness tables. This repo uses them; it does not copy them.

## Layout
| folder | contents |
|---|---|
| `analog/` | profile fits (arcs, sine sums, conics), roundness-ladder simulations, method fingerprints, the paper plan (`PLAN.md`) |
| `wholeprofile/` | whole-outline extraction and the radius-bar fits; `outline_*.json` and `analyse_*.json` are the vessel outlines used as targets |
| `machines/` | one folder per machine: fits, drawings (`designs/`), animations (`*.html`), error and loss-chain simulations, findings |
| `machines/review/` | checks made after review: strip corrected on the board (`strip_corrected.py`), whole jar (`whole_jar.py`), steady turning, the wall between the handles (`HANDLE_BAND.md`), discs set by nudging |
| `papers/` | paper 4 source and figures (`fig4/make_figs.py`) |

## Run
```bash
pip install -r requirements.txt
PYTHONPATH=. python3 machines/loss_chain_all.py
```
Most machine scripts need only the outline files in `wholeprofile/`. Scripts that re-measure scans need the data and grids built by stone-vessel-metrology's pipeline: set `SVM_WORK` to its work folder and `SVM_REPO` to a checkout of it (see `vmpaths.py`).

The handle scripts (`handle_*`, `lug_*`, `raw_slice_check.py`) take scan files as arguments; the scans are not included.

## Data
The outline files are measurements derived from 3D scans: radius against height, reduced from the meshes. They are not the scans themselves.
- Scans by ScanCivilization (CC BY 4.0) are listed in stone-vessel-metrology.
- The "UnchartedX" vessel scans were made public through UnchartedX and scanned by the Artifact Foundation. They were offered open for research use and are not redistributed here.

## Licence
The code is under the MIT licence. Text and results are CC BY 4.0.
