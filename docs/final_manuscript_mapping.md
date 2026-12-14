# Final manuscript V2: figure and table map

Source: *Evaluating Coordinated Smart Transit Operations for Wheelchair Accessibility: A Unity-Based Agent-Based Simulation Study*, uploaded final V2 course manuscript, dated 11 December 2026. The manuscript itself, its Unity screenshots, schematic/flowchart assets, and simulation source are not distributed in this data package.

| Final paper | Reproducible output |
|---|---|
| Figure 11 (p.13) | `figure11_wheelchair_elevator_wait.png` |
| Figure 12 (p.14) | `figure12_wheelchair_journey_distribution.png` |
| Figure 13 (p.14) | `figure13_journey_stage_durations.png` |
| Figure 14 (p.16) | `figure14_passenger_accumulation.png` |
| Figure 15 (p.16) | `figure15_accessibility_efficiency_tradeoff.png` |
| Tables 1–6 | `results/table01_*.csv` through `results/table06_*.csv` and workbook sheets |

`figures/manuscript_originals/` contains the five exact embedded quantitative images extracted from the final Word manuscript. The numbered PNGs in `figures/` are independently regenerated charts; numerical results are reproduced but fonts, labels and layout need not be pixel identical. Older unnumbered figure names are retained as supplementary/backward-compatible assets. Python recreates all five numbered figures and a supplementary boxplot; updated MATLAB creates all five numbered figures plus supplementary charts and exports the Figure 13 means and Table 6 CSV. Python has been executed; the updated MATLAB additions have not been executed in MATLAB. The previous MATLAB version was tested by the researcher.

## Figure 13: operational stages

Use only passengers with `TransportMode=Elevator`, separately by group and scenario. Define six contiguous differences (seconds):

| Stage | End timestamp minus start timestamp |
|---|---|
| Entry to fare gate | FareGateCompletedTime_s − SpawnTime_s |
| Walk to elevator | ElevatorQueueTime_s − FareGateCompletedTime_s |
| Elevator wait | ElevatorBoardingStartTime_s − ElevatorQueueTime_s |
| Board, ride, unload | ElevatorExitTime_s − ElevatorBoardingStartTime_s |
| Platform walk | TrainQueueTime_s − ElevatorExitTime_s |
| Train wait | TrainBoardedTime_s − TrainQueueTime_s |

All 624 elevator users (80 wheelchair and 544 regular) have complete, chronological event chains. The sum of six stages reconciles to the logged journey duration within 0.0021 seconds per passenger. Stage 3 uses timestamp differences rather than the separately rounded logged waiting duration. Stage 5 uses train queue registration, not the earlier platform-arrival proxy. Stage 6 includes time through completed boarding, not pure stationary waiting. `figure13_passenger_stages.csv` preserves the individual calculated durations and `figure13_stage_means.csv` contains the group averages. Totals are computed from unrounded durations. The plotted component labels are rounded to whole seconds; small segments may be unlabeled.

## Table 6: comparison of mean passenger performance

The mean elevator waiting rows use the logged ElevatorWaitingTime_s for elevator users (nonmissing values). Journey rows cover the full passenger group. The two regular train-wait comparisons use **all 180 regular passengers per run**, including escalator users; they are not the regular-elevator-only stage means in Figure 13. Difference = Smart − Conventional; percent change = 100 × difference / Conventional. Negative durations represent savings. Use full-precision means before rounding.

The exact manuscript transcription is `table06_manuscript_values.csv` (not used as computational input); the independently calculated table is `table06_performance_comparison.csv`. All ten rows agree to the displayed two decimals except normal wheelchair elevator wait percentage, which is −50.26% from unrounded records versus −50.25% in the paper. The underlying logger summary rounds to three decimals; this explains the last-digit difference. Table 5 maximum S-P is 209.665 s exactly, shown as 209.66 in the manuscript; half-even rounding yields 209.66 and half-up yields 209.67. The S-N regular-elevator total in the original Figure 13 is labeled 194.5 s; the unrounded event mean is 194.448624 s, which displays as 194.4 s when rounded directly to one decimal (194.45 s at two decimals). The regenerated graph uses direct rounding. No raw data changed.

The paper's body references to accumulation ("See Figure 13") and equity ("See Figure 14") on pp.15–16 appear to be stale after insertion of the stage chart. Correct references are Figures 14 and 15. Table 3 is transcribed nominal settings, not verified experimental Inspector values. This package does not establish statistical significance, causal effects or simulation repeatability.
