# Data dictionary

Each scenario folder contains a passenger-level CSV (220 rows) and a one-row logger experiment summary. Fields ending in `_s` represent seconds of simulation time or duration as described below; `_pct` indicates a percentage on the 0–100 scale. Blank fields mean not recorded/not applicable, not zero. IDs are unique only within a run; use `(RunID, PassengerID)` as the combined key.

## Passenger-level fields

| Field | Meaning |
|---|---|
| RunID | Original run identifier |
| OperationMode | Conventional or Advanced (Smart) |
| DemandLevel | Original logger label; see known peak-label discrepancy |
| PassengerID | Synthetic agent identifier within run |
| ObjectName | Unity agent object name |
| PassengerType | Regular, Wheelchair or Stair |
| PaymentMethod | Recorded payment-route category |
| TransportMode | Recorded vertical circulation mode |
| SpawnTime_s | Agent generation timestamp |
| FareGateCompletedTime_s | Observed fare-gate completion timestamp |
| ElevatorQueueTime_s | Recorded elevator queue registration timestamp |
| ElevatorBoardingStartTime_s | First recorded elevator boarding-service start |
| ElevatorBoardedTime_s | Observed elevator boarding timestamp |
| ElevatorExitTime_s | Observed elevator exit timestamp |
| PlatformArrivalTime_s | Logged platform-arrival proxy from journey states |
| TrainQueueTime_s | Recorded train queue timestamp |
| TrainBoardedTime_s | Recorded successful train boarding timestamp |
| TotalJourneyTime_s | Train boarding minus spawn; rounded by logger |
| ElevatorWaitingTime_s | Recorded first boarding start minus queue-registration timestamp; not necessarily time physically stationary |
| MissedTrainCount | Count recorded by train boarding controller |
| QueueSwitchCount | Recorded train boarding queue changes |
| BoardedTrainNumber | Train index associated with successful boarding |
| JourneyStatus | Final recorded journey status |

## Experiment-summary fields

| Field(s) | Meaning |
|---|---|
| RunID, OperationMode, DemandLevel, RunNumber | Run metadata |
| SpawnInterval_s | Configured nominal primary spawn interval |
| ExpectedPassengers, ActualPassengers, ExpectedWheelchairs, ActualWheelchairs, RegularPassengers, StairPassengers | Expected and realized demand; primary counts exclude stair agents |
| RegularContactless, WheelchairContactless | Realized contactless counts |
| BoardedPassengers, BoardedRegular, BoardedWheelchairs, BoardedStair | Successful boarding counts by scope |
| FailedPassengers, UnfinishedPassengers, MissingSpawns | Logger failure/completeness counts |
| DemandMatched, ConfigurationChanged, FullClearance, TerminationReason | Logger quality and termination fields |
| BoardingSuccessRate_pct, WheelchairBoardingSuccessRate_pct | Primary and wheelchair success percentages |
| AverageJourneyTime_s, AverageRegularJourneyTime_s, AverageWheelchairJourneyTime_s, MaximumWheelchairJourneyTime_s | Journey summaries; overall mean excludes stair agents |
| AverageRegularElevatorWait_s, AverageWheelchairElevatorWait_s | Means over nonmissing elevator waits for the group |
| WheelchairMissedTrainPassengers, RegularMissedTrainPassengers | Group counts with MissedTrainCount > 0 |
| WheelchairMissedTrainRate_pct, RegularMissedTrainRate_pct | Group missed-train incidence (not number of missed trains divided by passengers) |
| FirstSpawnTime_s, LastSpawnTime_s, LastBoardingTime_s | Primary arrival and boarding time bounds |
| ArrivalDuration_s, TotalClearanceTime_s, ResidualClearanceTime_s | Primary arrival window, total clearance, last boarding minus last spawn |
| SimulationDuration_s | Logger termination duration; may include background stair clearance |

## Derived outputs

`descriptive_statistics.csv`: count, mean, sample SD (n−1), median, min, max, nonmissing wait count and mean, missed-train count/rate, route counts, contactless counts and boarded counts by scenario and group. `Primary` combines regular and wheelchair groups, excluding Stair. `performance_comparison.csv`: Smart minus Conventional; percent change = 100 × (Smart − Conventional)/Conventional. Negative time changes are improvements. For missed-train rates the absolute difference is in percentage points. `scenario_summary.csv`: demand, arrival, clearance and occupancy integral. `passenger_accumulation.csv`: event-based post-event primary occupancy; simultaneous events are combined. `validation_checks.csv`: verification summary.

Final V2 outputs: see [final manuscript mapping](final_manuscript_mapping.md) for the stage-level CSVs, final numbered tables and exact scope of train-wait comparisons.
