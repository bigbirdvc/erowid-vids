from aya import *
M5=(0,5,7,0)
o=I('open');rain(o,SX['open']['dur'],.05);thud(o+.2,.3);hum((45,52,57,60),o,SX['open']['dur'],.12);[put(M,pluck(m,.5,9),o+.3+i*.31,.08,.7*np.sin(i)) for i,m in enumerate((61,54,66,57,63,50,69,56,62,58,65,51))]
o=I('night');rain(o,SX['night']['dur'],.02);vision(o,At('night',1,-.2)-o,57,'maj',.8,92);strings(At('night',1),Ze('night',3),88,57,'maj',.45,0,M5);dead(Ze('night',3,.1),.3)
atitle(I('title'),(.35,.85),57,'maj');strings(I('title')+1.2,End('title'),120,57,'maj',.9,1,M5)
o=I('ten');birds(o,End('ten'),.05,1.2);strings(o,End('ten'),100,57,'maj',.55,1,M5);slurp(At('ten','drink',.1),.3);acard('c1',57,'maj')
o=I('mat');hum((45,52,57,60),o,At('mat','beam')-o,.2,.3);heart(o+.2);heart(o+1);b=At('mat','beam');lights(b,.09,14,69);hum((45,57,61,64,69),b,End('mat')-b,.17,.8);strings(b+1.2,End('mat'),84,57,'maj',.45,2,M5,dr=.4)
o=I('crawl');[step(o+.2+i*.26,.2,.25) for i in range(7)];strings(o,End('crawl'),96,57,'maj',.55,1,M5);lights(At('crawl',0,-.1),.08,9);creak(At('crawl',1,1.1),.7,.1)
o=I('up');vision(o,SX['up']['dur'],57,'lyd',1.1,100);[whoosh(At('up',0,-.4+i*.45),.12,.6) for i in range(4)]
o=I('lap');birds(o,End('lap'),.03,2);strings(o,At('lap','sick'),80,57,'maj',.4,0,M5);blurgh(At('lap','sick',.1),.4,1,250);strings(At('lap',2),End('lap'),88,57,'maj',.5,0,M5)
o=I('dance');strings(o,End('dance'),126,57,'maj',1.1,1,M5,mel=1.2);strings(o+.0,At('dance',1),126,64,'maj',.4,0,M5,rt=0);hum((57,64,69,73),o,SX['dance']['dur'],.1)
aend(57,'maj',ch=M5)
finish('V',{'W':300,'H':190,'C':165,'A':310},{'W':-.15,'H':.25,'C':.2},[(Ze('night',3,.1),At('night',4))])
