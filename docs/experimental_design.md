# Experimental design and parameters

## Study scope

A stylized Miami-Dade Metrorail-inspired station was modeled in Unity. The conventional condition uses the ordinary elevator request process; the smart condition adds advance wheelchair requests and conditional, capacity- and time-limited coordination. Both use modeled fare processing, vertical circulation and scheduled train boarding. The experiment is a simulation study, not a calibrated replica of an identified real station or a field trial.

## Verified from the raw logs

- Four scenarios, one run each; RunNumber = 1 for each.
- Nominal spawn interval: 5 s normal, 3 s peak (equivalent to nominal 720 and 1,200 primary passengers/hour during generation, not measured real-world demand).
- Expected and actual primary demand: 200 per run, 180 regular and 20 wheelchair (10% wheelchair); 20 background stair agents per run.
- All primary and background agents boarded; logger reports no failed, unfinished or missing primary passengers, DemandMatched = Yes, ConfigurationChanged = No, FullClearance = Yes.
- Actual contactless counts (regular/wheelchair): C-N 130/19, S-N 124/18, C-P 127/17, S-P 113/17. Do not interpret realized counts as configured probabilities.
- Raw OperationMode `Advanced` corresponds to Smart. Raw DemandLevel is `NormalHour` in all four logs; Peak is determined by folder and 3 s interval. The RunID is retained exactly as recorded.

## Parameters not independently established by the CSVs

The exact final Unity Inspector settings for train headway/dwell, elevator capacity/hold duration, agent speeds, fare-service durations, spawn radius, random seed, software versions and other controls must be documented from the archived experimental scene by the research team. The source code and scene assets are not part of this release. Script defaults are not proof of run-time configuration. No seed-matched or repeated-run claim is made.
