from aya import *
M5=(0,5,7,0)
o=I('open');night(o,End('open'),1);water(o,1.5,.07);[wind(o+x,1.1,.12) for x in(.2,1.2)];strings(At('open',0),End('open'),88,57,'min',.45,0)
o=I('cup');strings(o,At('cup','drink'),92,57,'min',.5,0);slurp(At('cup','drink',.1),.3);hum((45,57,61,64),At('cup',2),Ze('cup',2)-At('cup',2)+.4,.2,.2);[tick(Ze('cup',2,.5+i*.33),.4) for i in range(int((End('cup')-Ze('cup',2,.5))/.33))]
atitle(I('title'),(.35,.85,1.2,1.4,1.6));strings(I('title')+1.7,End('title'),116,57,'min',.9,1)
o=I('ask');song(o,Ze('ask',4),57,'min',92,.7);[(whoosh(At('ask',k),.12),knock(At('ask',k,.3),.3)) for k in('c1','c2','c3')];cut(Ze('ask',4,.05),At('ask',5));heart(Ze('ask',4,.2),.6);heart(Ze('ask',4,.8),.6);strings(At('ask',5),End('ask'),104,57,'min',.6,1)
o=I('split');s=At('split','split');riser(s-.05,.25,.2);thud(s+.2,.8);lights(s+.25,.09,12);strings(At('split',0),End('split'),96,57,'dor',.6,2)
o=I('god1');vision(o,SX['god1']['dur'],57,'lyd',1.1,84);hum((33,45,52),o,SX['god1']['dur'],.2)
o=I('guard1');room(o,End('guard1'),.012);[tick(o+.3+i*.8,.3) for i in range(int((SX['guard1']['dur']-.4)/.8))];tuba(33,.4,o+.2,.3);tuba(40,.4,o+.8,.3);[put(X,sweep(260,330,.6)*hann(.6),o+1.5+i*1.7,.07,-.4) for i in range(4)]
o=I('god2');vision(o,SX['god2']['dur'],57,'maj',1.1,96,4)
o=I('back');whoosh(o,.2,.7);strings(At('back',0),Ze('back',2),90,57,'dor',.5,2);s=At('back','sit');dead(Ze('back',3,.1),.25);hum((45,57,61,64,69),At('back',4),End('back')-At('back',4),.2,.6);creak(s+.3,.5,.08);twinkle(s+.8,8)
o=I('stilts');night(o,End('stilts'),.8);strings(o,Ze('stilts',3),104,57,'maj',.65,1,M5,mel=.8);[tick(o+i*.42,.25) for i in range(int(SX['stilts']['dur']/.42))];strings(At('stilts',4),End('stilts'),104,57,'maj',.5,1,M5)
aend(57,'maj',ch=M5)
finish('V',{'J':185,'W':290,'A':240},{'J':-.1,'W':.3,'A':-.3},[(Ze('back',3,.1),At('back',4))])
