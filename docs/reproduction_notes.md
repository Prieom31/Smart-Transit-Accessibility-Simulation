# Reproduction and reporting notes

- Use the original ZIP when running the previously tested MATLAB script. The extracted copies are byte-identical and used by the independent Python verifier. No raw CSV has been edited.
- The previously prepared five PNGs in `figures/` document the quantitative chart styles used during manuscript development. They are not claimed to be byte-identical to locally generated MATLAB outputs. The MATLAB script produces nine related plots, including a mean/SD/median/max chart rather than the separate boxplot. `analysis/plot_results.py` can regenerate the five chart types from the data using Matplotlib; minor styling and whisker conventions may differ.
- The analysis uses the logged journey duration, rather than recomputing it from rounded event timestamps; differences up to 0.002 s are allowed. Elevator waits are averaged over nonmissing finite observations only.
- Compute percentages from full-precision means before rounding. For example, the normal-demand wheelchair mean elevator wait reduction is 50.2556% (50.26% at two decimals) from passenger-level records. Earlier manuscript values computed from the rounded logger means can differ in the final decimal (e.g., 50.25%). Check the final manuscript and adopt one consistent rounding convention.
- Independent validation was executed when preparing this package: four runs, 880 passenger rows, eight byte-identical CSVs, and 20 selected summary fields per scenario checked to within 0.0011 (units of the respective field). All checks passed. This is a numerical consistency check, not validation of real-world behavior or every Inspector parameter.
- AI assistance was used in development of analysis code, calculations and visualization. The research team should review and disclose its use in accordance with the target journal's policy. The MATLAB plotting script was reported tested by the researcher; the Python numerical verifier was executed during package preparation.

## V2 update

The current scripts add Figure 13 and all six manuscript tables. See [final manuscript mapping](final_manuscript_mapping.md). The updated Python numerical and plotting scripts have been executed; the updated MATLAB code has not.
