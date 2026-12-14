"""Final V2 manuscript tables and six-stage decomposition; Python standard library only."""
from reproduce_results import RAW, OUT, SCENARIOS, read, write, values
from statistics import mean

STAGES = ['EntryToFareGate_s','WalkToElevator_s','ElevatorWait_s','BoardRideUnload_s','PlatformWalk_s','TrainWait_s']
EVENTS = ['SpawnTime_s','FareGateCompletedTime_s','ElevatorQueueTime_s','ElevatorBoardingStartTime_s','ElevatorExitTime_s','TrainQueueTime_s','TrainBoardedTime_s']

def main():
    stats={(r['Scenario'],r['Group']):r for r in read(OUT/'descriptive_statistics.csv')}
    summaries={r['Scenario']:r for r in read(OUT/'scenario_summary.csv')}
    labels=[s[2] for s in SCENARIOS]; stages=[]; individual=[]; train={}
    for mode,demand,label,interval in SCENARIOS:
        rows=read(next((RAW/mode/demand).glob('*PassengerResults.csv')))
        for group in ('Wheelchair','Regular'):
            subset=[r for r in rows if r['PassengerType']==group]
            train[label,group]=mean(float(r['TrainBoardedTime_s'])-float(r['TrainQueueTime_s']) for r in subset)
            elevator=[r for r in subset if r['TransportMode']=='Elevator']
            assert len(elevator)==int(stats[label,group]['ElevatorUsers'])
            local=[]
            for r in elevator:
                times=[float(r[k]) for k in EVENTS]
                durations=[b-a for a,b in zip(times,times[1:])]
                assert min(durations)>=-0.0011,(label,r['PassengerID'],durations)
                assert abs(sum(durations)-float(r['TotalJourneyTime_s']))<=0.0021
                x=dict(Scenario=label,Group=group,RunID=r['RunID'],PassengerID=r['PassengerID'],**dict(zip(STAGES,durations)),TotalFromEvents_s=sum(durations),LoggedJourney_s=float(r['TotalJourneyTime_s']))
                individual.append(x);local.append(x)
            stages.append(dict(Scenario=label,Group=group,ElevatorUsers=len(local),**{k:mean(r[k] for r in local) for k in STAGES},TotalFromEvents_s=mean(r['TotalFromEvents_s'] for r in local),LoggedJourney_s=mean(r['LoggedJourney_s'] for r in local)))
    write('figure13_stage_means.csv',stages);write('figure13_passenger_stages.csv',individual)
    def stat(s,g,k): return float(stats[s,g][k])
    def wide(filename, rows): write(filename,[dict(Measure=name,**dict(zip(labels,v))) for name,v in rows])
    wide('table01_experimental_design.csv', [('Elevator policy',[x[0] for x in SCENARIOS]),('Generation interval (s)',[x[3] for x in SCENARIOS]),('Equivalent rate (/h)',[3600/x[3] for x in SCENARIOS]),('Regular passengers',[stat(s,'Regular','Count') for s in labels]),('Wheelchair passengers',[stat(s,'Wheelchair','Count') for s in labels]),('Background staircase',[stat(s,'Stair','Count') for s in labels]),('Runs',[1]*4)])
    wide('table02_fare_and_route_counts.csv',[(n,[stat(s,g,k) for s in labels]) for n,g,k in [('Regular contactless','Regular','ContactlessUsers'),('Wheelchair contactless','Wheelchair','ContactlessUsers'),('Regular elevator','Regular','ElevatorUsers'),('Regular escalator','Regular','EscalatorUsers')]])
    write('table03_nominal_parameters.csv',[dict(Parameter=k,NominalValue=v,Status='Manuscript nominal; not verified final Inspector setting') for k,v in [('Elevator capacity / wheelchair units','12 / 3'),('Advance request lifetime / prediction horizon','35 s / 30 s'),('Maximum additional hold','8 s'),('Train headway / dwell','120 s / 15 s'),('Urgency speed multiplier','1.5')]])
    wide('table04_observed_performance.csv',[(n,[stat(s,g,k) for s in labels]) for n,g,k in [('Wheelchair journey (s)','Wheelchair','MeanJourney_s'),('Wheelchair elevator wait (s)','Wheelchair','MeanElevatorWait_s'),('Regular journey (s)','Regular','MeanJourney_s'),('Regular elevator wait (s)','Regular','MeanElevatorWait_s'),('Wheelchair missed boarding (%)','Wheelchair','MissedTrainRate_pct'),('Regular missed boarding (%)','Regular','MissedTrainRate_pct')]]+[('Boarding success (%)',[float(summaries[s]['PrimaryBoardingSuccess_pct']) for s in labels]),('Primary clearance (s)',[float(summaries[s]['LastPrimaryBoarding_s'])-float(summaries[s]['FirstSpawn_s']) for s in labels])])
    wide('table05_wheelchair_statistics.csv',[(n,[stat(s,'Wheelchair',k) for s in labels]) for n,k in [('Mean','MeanJourney_s'),('Median','MedianJourney_s'),('Standard deviation','SDJourney_s'),('Maximum','MaxJourney_s')]])
    comparisons=[]
    for name,g,metric in [('Wheelchair elev. wait (s)','Wheelchair','MeanElevatorWait_s'),('Wheelchair journey (s)','Wheelchair','MeanJourney_s'),('Regular elev. wait (s)','Regular','MeanElevatorWait_s'),('Regular journey (s)','Regular','MeanJourney_s'),('Regular train wait (s)','Regular','TrainWait')]:
        for d,c,s in [('Normal','C-N','S-N'),('Peak','C-P','S-P')]:
            a,b=(train[c,g],train[s,g]) if metric=='TrainWait' else (stat(c,g,metric),stat(s,g,metric))
            comparisons.append(dict(Measure=name,Demand=d,ConventionalMean_s=a,SmartMean_s=b,SmartMinusConventional_s=b-a,Change_pct=100*(b-a)/a,Population='Elevator users only' if metric=='MeanElevatorWait_s' else 'All passengers in group'))
    write('table06_performance_comparison.csv',comparisons)
    print('PASS: six manuscript tables and Figure 13 stage durations generated; stage totals reconcile for',len(individual),'elevator users.')

if __name__=='__main__': main()
