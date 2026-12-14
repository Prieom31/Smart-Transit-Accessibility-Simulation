"""Recreate six quantitative figure types from the original data.
Run reproduce_results.py first. Install matplotlib using requirements.txt.
"""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results'/'recreated_figures'
OUT.mkdir(parents=True,exist_ok=True)

def read(p):
    with p.open(newline='',encoding='utf-8-sig') as f: return list(csv.DictReader(f))

stats={(r['Scenario'],r['Group']):r for r in read(ROOT/'results'/'descriptive_statistics.csv')}
labels=['C-N','S-N','C-P','S-P']
colors=['#64748b','#0d9488']*2
plt.rcParams.update({'font.family':'serif','font.size':11,'figure.facecolor':'white','axes.spines.top':False,'axes.spines.right':False})
def save(fig,name):
    fig.tight_layout();fig.savefig(OUT/(name+'.png'),dpi=600);fig.savefig(OUT/(name+'.pdf'));plt.close(fig)
def v(s,g,k): return float(stats[s,g][k])
fig,ax=plt.subplots(figsize=(7,4));
for i,s in enumerate(labels):
    m=v(s,'Wheelchair','MeanJourney_s');sd=v(s,'Wheelchair','SDJourney_s');med=v(s,'Wheelchair','MedianJourney_s');mx=v(s,'Wheelchair','MaxJourney_s');c=colors[i]
    ax.plot([m-sd,m+sd],[i,i],lw=12,alpha=.32,color=c,solid_capstyle='round');ax.scatter(m,i,color=c,zorder=4);ax.vlines(med,i-.22,i+.22,color=c,lw=2);ax.scatter(mx,i,marker='x',s=60,color=c)
ax.set(yticks=range(4),yticklabels=labels,xlim=(0,260),xlabel='Journey time (s)');ax.invert_yaxis();ax.grid(axis='x',alpha=.2)
ax.legend(handles=[Line2D([],[],marker='o',ls='',color='black',label='Mean'),Line2D([],[],marker='|',ls='',color='black',label='Median'),Line2D([],[],marker='x',ls='',color='black',label='Maximum'),Line2D([],[],lw=6,color='#cbd5e1',label='Mean ± SD')],loc='upper center',bbox_to_anchor=(.5,-.16),ncol=4,frameon=False);save(fig,'wheelchair_journey_distribution')
fig,ax=plt.subplots(figsize=(7,4));
for i,s in enumerate(labels):
    mode,demand=('Conventional' if s[0]=='C' else 'Smart'),('Normal' if s[2]=='N' else 'Peak');p,=(ROOT/'data'/'raw'/mode/demand).glob('*PassengerResults.csv');a=[float(r['TotalJourneyTime_s']) for r in read(p) if r['PassengerType']=='Wheelchair'];ax.boxplot(a,positions=[i+1],widths=.55,showmeans=True,meanprops={'marker':'D','markerfacecolor':'black','markeredgecolor':'black','markersize':4})
ax.set(xticks=range(1,5),xticklabels=labels,ylabel='Wheelchair journey time (s)');save(fig,'wheelchair_journey_boxplot')
fig,ax=plt.subplots(figsize=(7,4));
for i,(s,c) in enumerate([('C-N','#64748b'),('S-N','#0d9488'),('C-P','#64748b'),('S-P','#0d9488')]):
    x=i//2+(-.19 if i%2==0 else .19);h=v(s,'Wheelchair','MeanElevatorWait_s');ax.bar(x,h,.36,color=c,label=('Conventional' if i==0 else 'Smart' if i==1 else None));ax.text(x,h+.4,f'{h:.2f}',ha='center')
ax.set(xticks=[0,1],xticklabels=['Normal','Peak'],ylabel='Elevator waiting time (s)',ylim=(0,26));ax.legend(frameon=False);save(fig,'wheelchair_elevator_wait')
fig,ax=plt.subplots(figsize=(7,4.5));
for x,y,c in [(-6,0,'#edf7f5'),(0,0,'#fcf3e9'),(-6,-20,'#f5f5f6'),(0,-20,'#fdf0f2')]:ax.add_patch(Rectangle((x,y),6,20,facecolor=c,edgecolor='none'))
ax.axhline(0,color='black');ax.axvline(0,color='black');
for c,s,name,col in [('C-N','S-N','Normal','#2563eb'),('C-P','S-P','Peak','#d97706')]:
    x=v(s,'Regular','MeanJourney_s')-v(c,'Regular','MeanJourney_s');y=v(c,'Wheelchair','MeanJourney_s')-v(s,'Wheelchair','MeanJourney_s');ax.scatter(x,y,s=75,color=col);ax.annotate(name,(x,y),xytext=(-7,-14),textcoords='offset points',ha='right',color=col)
for x,y,t in [(-3,18,'Mutual benefit'),(3,19,'Accessibility trade-off'),(-3,-17,'Regular benefit only'),(3,-17,'Both disadvantaged')]:ax.text(x,y,t,ha='center',fontsize=10)
ax.set(xlim=(-6,6),ylim=(-20,20),xlabel='Additional regular journey time (s)',ylabel='Wheelchair journey time saved (s)');save(fig,'accessibility_efficiency_tradeoff')
fig,ax=plt.subplots(figsize=(7,4));a=read(ROOT/'results'/'passenger_accumulation.csv')
for i,s in enumerate(labels):
    r=[q for q in a if q['Scenario']==s];ax.step([float(q['Time_s']) for q in r],[int(q['PassengersRemaining']) for q in r],where='post',color=colors[i],ls='-' if i<2 else '--',label=s)
ax.set(xlabel='Simulation time (s)',ylabel='Primary passengers remaining');ax.legend(frameon=False);save(fig,'passenger_accumulation')
print('Initial five figure types exported:',OUT)

# Figure 13: six adjacent timestamp intervals (elevator users only).
from manuscript_results import STAGES
import shutil
stage_rows={(r['Scenario'],r['Group']):r for r in read(ROOT/'results'/'figure13_stage_means.csv')}
stage_names=['Entry to fare gate','Walk to elevator','Elevator wait','Board, ride, unload','Platform walk','Train wait']
stage_colors=['#1976d2','#ec7629','#18a999','#f4b400','#dc80b3','#188538']
fig,axes=plt.subplots(1,2,figsize=(10,4.3),sharex=True)
for ax,group in zip(axes,['Wheelchair','Regular']):
    for i,s in enumerate(labels):
        row=stage_rows[s,group]; left=0
        for key,c in zip(STAGES,stage_colors):
            v=float(row[key]);ax.barh(i,v,left=left,height=.64,color=c,edgecolor='white',linewidth=.5)
            if v>=8: ax.text(left+v/2,i,f'{v:.0f}',ha='center',va='center',fontsize=9,color='white' if c in ['#1976d2','#188538'] else '#222222')
            left+=v
        ax.text(left+2,i,f'{left:.1f}',va='center',fontsize=10)
    ax.set(yticks=range(4),yticklabels=labels,xlim=(0,235),xlabel='Mean time (s)',title=f'{group} passengers (elevator users)');ax.invert_yaxis();ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
fig.legend(handles=[Rectangle((0,0),1,1,color=c,label=n) for c,n in zip(stage_colors,stage_names)],loc='lower center',ncol=3,frameon=False,fontsize=10)
fig.tight_layout(rect=(0,.15,1,1));fig.savefig(OUT/'figure13_journey_stage_durations.png',dpi=600);fig.savefig(OUT/'figure13_journey_stage_durations.pdf');plt.close(fig)
# Final paper numbering. Retain older file names as supplementary/backward-compatible outputs.
for n,old in [('11','wheelchair_elevator_wait'),('12','wheelchair_journey_distribution'),('14','passenger_accumulation'),('15','accessibility_efficiency_tradeoff')]:
    for ext in ('png','pdf'): shutil.copyfile(OUT/f'{old}.{ext}',OUT/f'figure{n}_{old}.{ext}')
print('Final manuscript Figures 11–15 regenerated (plus supplementary boxplot).')
