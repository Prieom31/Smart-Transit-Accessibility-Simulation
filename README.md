# Smart Transit Accessibility Simulation — research data and analysis

This repository is a companion data and analysis package for a study of coordinated fare-gate and elevator operations for wheelchair accessibility in a stylized Unity urban rail station inspired by Miami-Dade Metrorail. It supports reproduction of the reported **descriptive results**, not independent execution of the underlying simulation.

## Quick start (MATLAB)

1. Clone or download this repository and extract it locally.
2. Open `analysis/Generate_TRB_Figures.m` in MATLAB and click **Run**.
3. When prompted, select `data/Data For simulation.zip` (the original archive, not the ZIP of this entire repository).
4. The script exports ten distinct plots (plus numbered copies of four plots) in PNG (600 DPI) and PDF formats to `data/TRB_MATLAB_Figures/`.

The MATLAB script has been extended to generate Figure 13 and Table 6; its earlier version was run successfully by the researcher. The new MATLAB additions have not yet been tested in MATLAB. It uses MATLAB table operations and `exportgraphics`; no additional toolbox is explicitly invoked by that script. Exact MATLAB release and OS used for the test have not been recorded here. Fonts and graphics rendering may differ across platforms.

## Independent numerical verification (Python)

From the repository root, run:

```bash
python analysis/reproduce_results.py
```

Python 3.10 or newer is recommended. This script uses only the standard library, verifies that the eight extracted CSV files are identical to the original archive, recomputes descriptive statistics and comparisons, reconciles selected logger summary fields, and writes the original CSV tables, all six manuscript tables and the Figure 13 stage data in `results/`. It also checks journey timestamps and reconstructs passenger accumulation. The supplied Excel workbook is a convenient snapshot of these tables, not the primary analysis program. For optional reproduction of the six figure types in `figures/`, see `analysis/plot_results.py` and `analysis/requirements.txt`.

## Repository contents

| Path | Contents |
|---|---|
| `data/Data For simulation.zip` | Unmodified archive from Unity |
| `data/raw/` | Eight original CSV files, extracted without edits |
| `analysis/` | MATLAB plotting script and independent Python numerical/plotting scripts |
| `results/` | Recomputed CSV tables and Excel summary snapshot |
| `figures/` | Final numbered quantitative charts, exact embedded paper images and older supplementary charts |
| `docs/` | Experimental design, data dictionary, reproducibility notes and release checklist |

## Experimental scenarios

| ID | Operation | Demand | Nominal spawn interval | Primary | Background stair |
|---|---|---|---:|---:|---:|
| C-N | Conventional | Normal | 5 s | 200 | 20 |
| S-N | Smart | Normal | 5 s | 200 | 20 |
| C-P | Conventional | Peak | 3 s | 200 | 20 |
| S-P | Smart | Peak | 3 s | 200 | 20 |

Each run includes 180 regular and 20 wheelchair primary passengers; 20 additional stair passengers provide background platform demand. All 880 agents boarded. Primary passenger analysis excludes the 80 stair agents. The original logger labels both peak runs `NormalHour`; scenario identity is determined by the source folder and the recorded spawn interval. The original fields and filenames are unchanged. See [experimental design](docs/experimental_design.md).

## Scope and limitations

There is one run per scenario. Comparisons are descriptive, not matched replications or inferential estimates of treatment effects. Fare-method realizations differ between runs. The simulation geometry is stylized, and these results are not observed Miami-Dade passenger data. No raw human-subject observations are included. Source code, complete Unity project, assets, and runnable builds are intentionally excluded while the platform remains under development. This package does not establish independent simulation repeatability.

## Citation and access

Use the final manuscript's author list, title, year, and versioned repository link or DOI once these are approved and available. No DOI or open-source license has yet been assigned in this package. Repository visibility is managed by its owner. The intended release scope is data and analysis only; redistribution terms and publication approval must be confirmed by the research team before public release.

## Final manuscript V2 update

Run `python analysis/reproduce_results.py` and then `python analysis/plot_results.py` after installing `analysis/requirements.txt`. This regenerates Figures 11–15 and Tables 1–6. Figure 13 uses six adjacent timestamp differences for elevator users; Table 6 additionally reports train-queue-to-board time for all regular passengers. See [final manuscript mapping](docs/final_manuscript_mapping.md) for the definitions, scope, rounding discrepancy and figure numbering. The Excel workbook includes the six manuscript tables and stage means as well as the original analysis sheets. The original ZIP and eight CSVs are unchanged.

For exact-byte CSV provenance, `.gitattributes` disables line-ending conversion for raw CSVs. If Git previously normalized these files, overwrite local raw files with the copies in this package before committing and rerun the Python verifier on a fresh clone after pushing.
