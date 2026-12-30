from aya import *
M5=(0,5,7,0)
def bz(a,d,g=.08,f0=430,f1=430):q=T(d);p=2*np.pi*np.cumsum(f0+(f1-f0)*q/d+14*np.sin(2*np.pi*6*q))/SR;put(X,lp(np.tanh(2*np.sin(p)+np.sin(2*p)),2600)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.08),a,g,.3)
o=I('open');strings(o,Ze('open',2),92,57,'maj',.5,0,M5);dead(At('open',3),.2);slurp(At('open','drink',.1),.35)
atitle(I('title'),(.35,.85));strings(I('title')+1.2,End('title'),112,57,'min',.9,1);bz(I('title')+1.1,1.5,.07,300,440)
o=I('line');vision(o,SX['line']['dur'],57,'dor',.9,84);rat(o,End('line'),84,.08);whis(o+.3,End('line'),69,'dor',84,.05)
o=I('face');hum((33,45,52,57),o,SX['face']['dur'],.2,.5);p=At('face','open');whoosh(p+.2,.35,.6);thud(p+.3,.5);twinkle(p+.8,7)
o=I('op');bz(o,1.2,.1,280,460);bossa(At('op',0),At('op','pop'),112,.6);p=At('op','pop');cut(p,p+.3);pop(p+.3,.9);squelch(p+.35,.3);bossa(At('op',4),At('op','out'),112,.6);q=At('op','out');tune([76,79,84,79,76,72,79,84],q+.1,.15,.2);bossa(At('op',9),End('op'),112,.6);bz(At('op',0),End('op')-At('op',0),.012);[tick(At('op',8)-.1+i*.2,.3) for i in range(5)]
o=I('play');room(o,End('play'),.01);s=At('play','song')
strings(s,End('play'),88,57,'maj',1.1,0,M5,dr=.4,rt=0,mel=.8)
blurgh(At('play',1),.35,1,140,.4);blurgh(At('play',3),.35,1,230,.6)
o=I('food');birds(o,End('food'),.04,1.4);strings(o,Ze('food',7),96,57,'maj',.5,0,M5);dead(Ze('food',7,.1),.25);bz(At('food',8,-.4),1.6,.06,300,440)
aend(57,'maj',ch=M5)
finish('V',{'G':165,'L':310,'S':190,'X':145,'Y':260},{'G':-.15,'L':-.3,'X':.25,'Y':.4},[(Ze('food',7,.1),At('food',8,-.4))])
