from aya import *
M5=(0,5,7,0)
TU=[69,73,76,73,78,76,73,71,69,71,73,76,74,73,71,69]
def solo(a,b,bt=.24,g=.2,off=0,wob=0):   # the guitar on its own: tune over a slow bass
    for i in range(int((b-a)/bt)):
        m=TU[i%16]+(rg.choice([-1,0,1,2]) if off and i%3==1 else 0);put(M,nyl(m+wob,1.2,4),a+i*bt+(rg.uniform(0,.09) if off else 0),g*(1.2 if i%4==0 else .85),.1)
        if i%4==0:put(M,nyl([45,50,52,45][(i//4)%4]+wob,1.6,3),a+i*bt,g*.9,-.1)
o=I('open');night(o,End('open'),.8);strings(o,At('open','ping'),88,57,'maj',.45,0,M5)
for q in('ping','ping2'):ding(At('open',q),88,.16);ding(At('open',q,.12),93,.12)
o=I('moon');cricket(o,End('moon'));hum((45,52,57,61,64),o,SX['moon']['dur'],.2,1.2);lights(Ze('moon',0,.2),.07,14,69,'maj',.11)
atitle(I('title'),(.35,.85),57,'maj');solo(I('title')+1.2,End('title'),.2,.2)
o=I('cupboard');room(o,End('cupboard'),.012);creak(At('cupboard','door'),1,.16);thud(At('cupboard','door',.7),.2);hum((45,52,57,60),At('cupboard',0),End('cupboard')-At('cupboard',0),.09)
o=I('first');room(o,At('first','play'),.01);[put(M,nyl(m,1.4,3),At('first','pluck',.05),.2) for m in(57,63,66)];p=At('first','play');solo(p,At('first',2),.26,.22);strings(At('first',2),End('first'),120,57,'maj',1,1,M5,mel=1)
o=I('tree');night(o,End('tree'),.9);strings(o,At('tree',3),76,57,'maj',.35,2,M5,rt=0,dr=0);hum((45,52,57,61,64),At('tree',3),End('tree')-At('tree',3),.17,.8);f=At('tree','finger');[put(H,kal(81+2*(i%3),1.4,3),f+.3+i*.5,.1) for i in range(4)];lights(At('tree',6),.07,10)
o=I('sky');vision(o,SX['sky']['dur'],57,'maj',.9,88);solo(o+.2,At('sky',0),.3,.16)
o=I('mum');solo(At('mum','tune'),At('mum',1,-.05),.25,.24);solo(At('mum',1),End('mum'),.32,.1);acard('c1',57,'maj')
o=I('tape');birds(o,End('tape'),.03,2);solo(At('tape','tape',.1),At('tape',0,-.1),.3,.16,1,.45);g_=At('tape','go');strings(g_,End('tape'),112,57,'maj',.8,1,M5);solo(g_,End('tape'),.268,.16)
aend(57,'maj',ch=M5)
finish('V',{'B':180,'M':285},{'B':-.1,'M':.25})
