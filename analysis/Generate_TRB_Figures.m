% V2: reproduce final manuscript Figures 11–15 and supplementary plots from original CSVs.
% Select the original Data For simulation.zip when prompted.
clear; close all; clc;
[f,p]=uigetfile('*.zip','Select Data For simulation.zip');
if isequal(f,0), return; end
root=tempname; mkdir(root); unzip(fullfile(p,f),root);
out=fullfile(p,'TRB_MATLAB_Figures'); if ~exist(out,'dir'), mkdir(out); end
modes={'Conventional','Smart','Conventional','Smart'};
demand={'Normal','Normal','Peak','Peak'}; labels={'C-N','S-N','C-P','S-P'};
C=[.392 .455 .545]; S=[.051 .58 .533]; cols=[C;S;C;S];
set(groot,'defaultAxesFontName','Times New Roman','defaultTextFontName','Times New Roman','defaultAxesFontSize',11,'defaultFigureColor','w');
for k=1:4
 a=dir(fullfile(root,'Data For simulation',modes{k},demand{k},'*PassengerResults.csv'));
 assert(numel(a)==1,'Expected exactly one passenger CSV in each scenario');
 T{k}=readtable(fullfile(a.folder,a.name),'TextType','string'); %#ok<SAGROW>
 W=T{k}(T{k}.PassengerType=="Wheelchair",:); R=T{k}(T{k}.PassengerType=="Regular",:);
 mu(k)=mean(W.TotalJourneyTime_s); sd(k)=std(W.TotalJourneyTime_s); med(k)=median(W.TotalJourneyTime_s); mx(k)=max(W.TotalJourneyTime_s);
 rm(k)=mean(R.TotalJourneyTime_s); ew(k)=mean(W.ElevatorWaitingTime_s,'omitnan'); er(k)=mean(R.ElevatorWaitingTime_s,'omitnan');
 mw(k)=100*mean(W.MissedTrainCount>0); mr(k)=100*mean(R.MissedTrainCount>0); elev(k)=sum(R.TransportMode=="Elevator"); esc(k)=sum(R.TransportMode=="Escalator");
end
% Journey distribution, matching the manuscript's mean/median/max design.
figure('Position',[100 100 800 400]); hold on;
for k=1:4
 light=.7*[1 1 1]+.3*cols(k,:);
 plot([mu(k)-sd(k),mu(k)+sd(k)],[k k],'-','Color',light,'LineWidth',12);
 plot(mu(k),k,'o','MarkerFaceColor',cols(k,:),'MarkerEdgeColor',cols(k,:),'MarkerSize',7);
 plot([med(k) med(k)],[k-.2 k+.2],'-','Color',cols(k,:),'LineWidth',2);
 plot(mx(k),k,'x','Color',cols(k,:),'MarkerSize',9,'LineWidth',2);
end
set(gca,'YDir','reverse','YTick',1:4,'YTickLabel',labels,'XGrid','on'); ylim([.5 4.5]);xlim([0 260]); xlabel('Journey time (s)');title('Wheelchair journey-time characteristics');
text(130,4.38,'Circle: mean   |   Line: median   |   X: maximum   |   Band: mean +/- SD','HorizontalAlignment','center','FontSize',9); savefigs(out,'wheelchair_distribution');
% Equity quadrant.
figure('Position',[100 100 800 480]);hold on;
patch([-6 0 0 -6],[0 0 20 20],[.93 .97 .96],'EdgeColor','none');patch([0 6 6 0],[0 0 20 20],[.99 .95 .90],'EdgeColor','none');
patch([-6 0 0 -6],[-20 -20 0 0],[.96 .96 .97],'EdgeColor','none');patch([0 6 6 0],[-20 -20 0 0],[.99 .94 .95],'EdgeColor','none');
xline(0,'k');yline(0,'k');xlim([-6 6]);ylim([-20 20]);
text(-3,18,'Mutual benefit','HorizontalAlignment','center');text(3,19,'Accessibility trade-off','HorizontalAlignment','center');text(-3,-17,'Regular benefit only','HorizontalAlignment','center');text(3,-17,'Both disadvantaged','HorizontalAlignment','center');
for k=[1 3]
 x=rm(k+1)-rm(k);y=mu(k)-mu(k+1); if k==1, color=[.15 .39 .92]; name='Normal'; else, color=[.85 .47 .02];name='Peak';end
 scatter(x,y,100,color,'filled');text(x-.3,y-2,name,'HorizontalAlignment','right','Color',color);
end
xlabel('Additional regular journey time (s)');ylabel('Wheelchair journey time saved (s)');savefigs(out,'equity_tradeoff');
% Grouped comparisons: conventional and smart for normal and peak.
for item=1:5
 switch item
 case 1, v=ew; yl='Wheelchair elevator waiting (s)'; fn='wheelchair_wait';
 case 2, v=mu; yl='Wheelchair journey time (s)'; fn='wheelchair_journey';
 case 3, v=rm; yl='Regular journey time (s)'; fn='regular_journey';
 case 4, v=er; yl='Regular elevator waiting (s)'; fn='regular_wait';
 case 5, v=mw; yl='Wheelchair missed boarding incidence (%)'; fn='wheelchair_missed';
 end
 figure('Position',[100 100 700 420]);b=bar([v(1:2);v(3:4)],'grouped');b(1).FaceColor=C;b(2).FaceColor=S;set(gca,'XTickLabel',{'Normal','Peak'});ylabel(yl);legend('Conventional','Smart','Location','best');grid on;savefigs(out,fn);
end
figure('Position',[100 100 800 400]);b=bar([elev(:),esc(:)],'stacked');b(1).FaceColor=C;b(2).FaceColor=S;set(gca,'XTickLabel',labels);ylabel('Regular passengers');legend('Elevator','Escalator');savefigs(out,'route_distribution');
figure('Position',[100 100 800 420]);hold on; styles={'-','--','-.',':'};
for k=1:4
 a=T{k}(T{k}.PassengerType~="Stair",:); [time,~,g]=unique([a.SpawnTime_s;a.TrainBoardedTime_s]); n=accumarray(g,[ones(height(a),1);-ones(height(a),1)]); stairs(time,cumsum(n),'Color',cols(k,:),'LineStyle',styles{k},'LineWidth',1.4);
end
xlabel('Simulation time (s)');ylabel('Primary passengers remaining');legend(labels,'Location','best');savefigs(out,'accumulation');
% Figure 13: adjacent stage-event differences, elevator users only.
stageFields={'SpawnTime_s','FareGateCompletedTime_s','ElevatorQueueTime_s', ...
    'ElevatorBoardingStartTime_s','ElevatorExitTime_s','TrainQueueTime_s','TrainBoardedTime_s'};
stageNames={'Entry to fare gate','Walk to elevator','Elevator wait','Board, ride, unload','Platform walk','Train wait'};
stageVars={'EntryToFareGate_s','WalkToElevator_s','ElevatorWait_s','BoardRideUnload_s','PlatformWalk_s','TrainWait_s'};
stageColors=[.098 .463 .824; .925 .463 .161; .094 .663 .6; .957 .706 0; .863 .502 .702; .094 .522 .22];
groups={'Wheelchair','Regular'}; M=zeros(4,6,2); N=zeros(4,2); totals=zeros(4,2); trainWait=zeros(4,1);
for k=1:4
    R=T{k}(T{k}.PassengerType=="Regular",:);
    trainWait(k)=mean(R.TrainBoardedTime_s-R.TrainQueueTime_s);
    for g=1:2
        A=T{k}(T{k}.PassengerType==string(groups{g}) & T{k}.TransportMode=="Elevator",:);
        D=diff(A{:,stageFields},1,2);
        assert(all(isfinite(D(:))) && all(D(:)>=-0.0011),'Invalid stage timestamps');
        assert(all(abs(sum(D,2)-A.TotalJourneyTime_s)<=0.0021),'Stage totals do not reconcile');
        M(k,:,g)=mean(D,1); N(k,g)=height(A); totals(k,g)=mean(A.TotalJourneyTime_s);
    end
end
figure('Position',[100 100 1050 460]); tl=tiledlayout(1,2,'TileSpacing','compact','Padding','compact');
for g=1:2
    ax=nexttile(tl); hold(ax,'on'); b=barh(ax,M(:,:,g),'stacked','BarWidth',.65);
    for j=1:6, b(j).FaceColor=stageColors(j,:); b(j).EdgeColor='w'; end
    for k=1:4
        left=0;
        for j=1:6
            v=M(k,j,g);
            if v>=8
                tc=[.12 .12 .12]; if j==1 || j==6, tc=[1 1 1]; end
                text(ax,left+v/2,k,sprintf('%.0f',v),'HorizontalAlignment','center','Color',tc,'FontSize',9);
            end
            left=left+v;
        end
        text(ax,left+2,k,sprintf('%.1f',left),'VerticalAlignment','middle');
    end
    set(ax,'YDir','reverse','YTick',1:4,'YTickLabel',labels); xlim(ax,[0 235]); xlabel(ax,'Mean time (s)'); title(ax,[groups{g} ' passengers (elevator users)']); grid(ax,'on');
end
lg=legend(b,stageNames,'NumColumns',3,'Orientation','horizontal'); lg.Layout.Tile='south';
savefigs(out,'figure13_journey_stage_durations');
% Export Figure 13 stage means and Table 6 (full precision).
scenarioCol=strings(8,1); groupCol=strings(8,1); stageN=zeros(8,1); stageData=zeros(8,6); stageTotal=zeros(8,1); logged=zeros(8,1);
for k=1:4
    for g=1:2
        r=2*(k-1)+g; scenarioCol(r)=string(labels{k}); groupCol(r)=string(groups{g});
        stageN(r)=N(k,g); stageData(r,:)=M(k,:,g); stageTotal(r)=sum(M(k,:,g)); logged(r)=totals(k,g);
    end
end
ST=[table(scenarioCol,groupCol,stageN,'VariableNames',{'Scenario','Group','ElevatorUsers'}),array2table(stageData,'VariableNames',stageVars),table(stageTotal,logged,'VariableNames',{'TotalFromEvents_s','LoggedJourney_s'})];
writetable(ST,fullfile(out,'figure13_stage_means.csv'));
metrics=[ew(:),mu(:),er(:),rm(:),trainWait]; metricNames={'Wheelchair elev. wait (s)','Wheelchair journey (s)','Regular elev. wait (s)','Regular journey (s)','Regular train wait (s)'};
measure=strings(10,1); demandCol=strings(10,1); cv=zeros(10,1); sm=cv; pop=strings(10,1);
for j=1:5
    for k=1:2
        r=2*(j-1)+k; measure(r)=string(metricNames{j}); demandCol(r)=string(demand{2*k-1});
        cv(r)=metrics(2*k-1,j); sm(r)=metrics(2*k,j);
        if j==1 || j==3, pop(r)="Elevator users only"; else, pop(r)="All passengers in group"; end
    end
end
TT=table(measure,demandCol,cv,sm,sm-cv,100*(sm-cv)./cv,pop,'VariableNames',{'Measure','Demand','ConventionalMean_s','SmartMean_s','SmartMinusConventional_s','Change_pct','Population'});
writetable(TT,fullfile(out,'table06_performance_comparison.csv'));
% Final manuscript numbering (older names retained for compatibility).
map={'wheelchair_wait','figure11_wheelchair_elevator_wait';'wheelchair_distribution','figure12_wheelchair_journey_distribution';'accumulation','figure14_passenger_accumulation';'equity_tradeoff','figure15_accessibility_efficiency_tradeoff'};
for k=1:size(map,1)
    for ext={'.png','.pdf'}, copyfile(fullfile(out,[map{k,1} ext{1}]),fullfile(out,[map{k,2} ext{1}]),'f'); end
end
fprintf('Figures and new result tables exported to %s\n',out);
function savefigs(out,name)
 exportgraphics(gcf,fullfile(out,[name '.png']),'Resolution',600);
 exportgraphics(gcf,fullfile(out,[name '.pdf']),'ContentType','vector');
end
