% Reproduce the experimental charts from the original simulation CSV files.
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
figure('Position',[100 100 800 420]);hold on;
for k=1:4
 a=T{k}(T{k}.PassengerType~="Stair",:); [time,~,g]=unique([a.SpawnTime_s;a.TrainBoardedTime_s]); n=accumarray(g,[ones(height(a),1);-ones(height(a),1)]); stairs(time,cumsum(n),'Color',cols(k,:),'LineStyle',char(string(repmat('-',1,1+(k>2)))),'LineWidth',1.4);
end
xlabel('Simulation time (s)');ylabel('Primary passengers remaining');legend(labels,'Location','best');savefigs(out,'accumulation');
fprintf('Figures exported to %s\n',out);
function savefigs(out,name)
 exportgraphics(gcf,fullfile(out,[name '.png']),'Resolution',600);
 exportgraphics(gcf,fullfile(out,[name '.pdf']),'ContentType','vector');
end
