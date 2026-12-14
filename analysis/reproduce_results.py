"""Recompute descriptive results from the original Unity exports. Python 3.10+; no third-party packages."""
from pathlib import Path
import csv, statistics as st, math, json, hashlib, zipfile
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw'
OUT = ROOT / 'results'
SCENARIOS = [('Conventional','Normal','C-N',5),('Smart','Normal','S-N',5),
             ('Conventional','Peak','C-P',3),('Smart','Peak','S-P',3)]

def read(path):
    with path.open(newline='',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def values(rows,key):
    return [float(r[key]) for r in rows if r[key].strip() and math.isfinite(float(r[key]))]

def write(name,rows):
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)

def main():
    OUT.mkdir(exist_ok=True)
    # Byte-level comparison between extracted copies and the untouched original ZIP.
    with zipfile.ZipFile(ROOT/'data'/'Data For simulation.zip') as z:
        members=[n for n in z.namelist() if n.endswith('.csv')]
        assert len(members)==8
        for n in members:
            assert (RAW/Path(n).relative_to('Data For simulation')).read_bytes()==z.read(n),n
    stats=[]; runs=[]; checks=[]; accum=[]
    for mode,demand,label,interval in SCENARIOS:
        folder=RAW/mode/demand
        p,=folder.glob('*PassengerResults.csv'); s,=folder.glob('*ExperimentSummary.csv')
        rows=read(p); summaries=read(s); assert len(summaries)==1
        summary=summaries[0]; assert float(summary['SpawnInterval_s'])==interval
        assert len(rows)==220 and len({r['PassengerID'] for r in rows})==220
        assert {r['RunID'] for r in rows}=={summary['RunID']}
        assert all(r['JourneyStatus']=='Boarded' for r in rows)
        assert Counter(r['PassengerType'] for r in rows)=={'Regular':180,'Wheelchair':20,'Stair':20}
        primary=[r for r in rows if r['PassengerType']!='Stair']
        err=max(abs(float(r['TrainBoardedTime_s'])-float(r['SpawnTime_s'])-float(r['TotalJourneyTime_s'])) for r in rows)
        assert err<=.0021
        by={}
        for group in ['Regular','Wheelchair','Stair','Primary']:
            g=primary if group=='Primary' else [r for r in rows if r['PassengerType']==group]
            t=values(g,'TotalJourneyTime_s'); w=values(g,'ElevatorWaitingTime_s')
            assert len(t)==len(g)
            m=dict(Scenario=label,Mode=mode,Demand=demand,Group=group,Count=len(g),
                   MeanJourney_s=st.mean(t),SDJourney_s=st.stdev(t),MedianJourney_s=st.median(t),
                   MinJourney_s=min(t),MaxJourney_s=max(t),ElevatorWaitObservations=len(w),
                   MeanElevatorWait_s=st.mean(w) if w else '',
                   MissedTrainPassengers=sum(float(r['MissedTrainCount'])>0 for r in g),
                   MissedTrainRate_pct=100*sum(float(r['MissedTrainCount'])>0 for r in g)/len(g),
                   ElevatorUsers=sum(r['TransportMode']=='Elevator' for r in g),
                   EscalatorUsers=sum(r['TransportMode']=='Escalator' for r in g),
                   ContactlessUsers=sum(r['PaymentMethod']=='Contactless' for r in g),
                   Boarded=len(g))
            stats.append(m);by[group]=m
        # Compare independently calculated measures to logger summaries (rounded to .001).
        compare={'ActualPassengers':len(primary),'RegularPassengers':by['Regular']['Count'],
                 'ActualWheelchairs':by['Wheelchair']['Count'],'StairPassengers':by['Stair']['Count'],
                 'BoardedPassengers':len(primary),'BoardedRegular':by['Regular']['Boarded'],
                 'BoardedWheelchairs':by['Wheelchair']['Boarded'],'BoardedStair':by['Stair']['Boarded'],
                 'AverageJourneyTime_s':by['Primary']['MeanJourney_s'],
                 'AverageRegularJourneyTime_s':by['Regular']['MeanJourney_s'],
                 'AverageWheelchairJourneyTime_s':by['Wheelchair']['MeanJourney_s'],
                 'MaximumWheelchairJourneyTime_s':by['Wheelchair']['MaxJourney_s'],
                 'AverageRegularElevatorWait_s':by['Regular']['MeanElevatorWait_s'],
                 'AverageWheelchairElevatorWait_s':by['Wheelchair']['MeanElevatorWait_s'],
                 'WheelchairMissedTrainPassengers':by['Wheelchair']['MissedTrainPassengers'],
                 'RegularMissedTrainPassengers':by['Regular']['MissedTrainPassengers'],
                 'WheelchairMissedTrainRate_pct':by['Wheelchair']['MissedTrainRate_pct'],
                 'RegularMissedTrainRate_pct':by['Regular']['MissedTrainRate_pct'],
                 'RegularContactless':by['Regular']['ContactlessUsers'],
                 'WheelchairContactless':by['Wheelchair']['ContactlessUsers']}
        max_diff=max(abs(float(summary[k])-v) for k,v in compare.items())
        assert max_diff<=.0011,(label,max_diff)
        first=min(values(primary,'SpawnTime_s')); last=max(values(primary,'SpawnTime_s'))
        end=max(values(primary,'TrainBoardedTime_s'))
        # Cumulative station occupancy (primary passengers only).
        events=defaultdict(int)
        for r in primary:
            events[float(r['SpawnTime_s'])]+=1; events[float(r['TrainBoardedTime_s'])]-=1
        n=0;area=0;prev=0
        for t,delta in sorted(events.items()):
            area+=n*(t-prev); n+=delta; assert n>=0;prev=t
            accum.append(dict(Scenario=label,Time_s=t,PassengersRemaining=n))
        assert n==0
        assert abs(area-sum(values(primary,'TotalJourneyTime_s')))<=len(primary)*.0021
        runs.append(dict(Scenario=label,Mode=mode,Demand=demand,RawDemandLabel=summary['DemandLevel'],
                         RunID=summary['RunID'],SpawnInterval_s=interval,PrimaryPassengers=len(primary),
                         StairPassengers=20,PrimaryBoardingSuccess_pct=100,FirstSpawn_s=first,LastSpawn_s=last,
                         LastPrimaryBoarding_s=end,ResidualClearance_s=end-last,
                         LastAllBoarding_s=max(values(rows,'TrainBoardedTime_s')),
                         OccupancyIntegral_passenger_s=area,LoggerSimulationDuration_s=float(summary['SimulationDuration_s'])))
        checks.append(dict(Scenario=label,Rows=len(rows),UniqueIDs=len(rows),MaxJourneyTimestampError_s=err,
                           ComparedLoggerFields=len(compare),MaxSummaryDifference=max_diff,Checks='PASS',
                           DemandLabelNote='Raw NormalHour; peak identified by folder and interval' if demand=='Peak' else 'Consistent'))
    lookup={(r['Scenario'],r['Group']):r for r in stats}; changes=[]
    for d,c,s in [('Normal','C-N','S-N'),('Peak','C-P','S-P')]:
        for group in ['Wheelchair','Regular','Primary']:
            for metric in ['MeanJourney_s','MeanElevatorWait_s','MissedTrainRate_pct']:
                a,b=lookup[c,group][metric],lookup[s,group][metric]
                changes.append(dict(Demand=d,Group=group,Metric=metric,Conventional=a,Smart=b,
                                    SmartMinusConventional=b-a,PercentChange=100*(b-a)/a if a else ''))
    write('descriptive_statistics.csv',stats);write('scenario_summary.csv',runs)
    write('performance_comparison.csv',changes);write('passenger_accumulation.csv',accum);write('validation_checks.csv',checks)
    print('PASS: original ZIP matches eight extracted CSVs; 880 records; four scenario summaries reconciled.')
    for d in ['Normal','Peak']:
        for r in changes:
            if r['Demand']==d and r['Group']=='Wheelchair' and r['Metric']!='MissedTrainRate_pct':
                print(d,r['Metric'],f"{r['PercentChange']:.4f}% change")

if __name__=='__main__':
    main()
    from manuscript_results import main as manuscript_main
    manuscript_main()
