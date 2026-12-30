from aya import *
M5=(0,5,7,0)
def crackle(a,b,g=.16):
    put(X,lp(noise(b-a),420),a,.035)
    for _ in range(int((b-a)*5)):tick(a+rg.uniform(0,b-a-.05),g*rg.uniform(.3,1))
for s in('open','fire','knot','jokes','choose'):crackle(I(s),End(s));
for s in('open','fire','path','choose'):cricket(I(s),End(s))
o=I('open');strings(o,End('open'),88,57,'min',.5,0,rt=0);slurp(At('open','drink',.1),.35)
o=I('fire');hum((45,52,57,60),o,SX['fire']['dur'],.14);strings(o+.3,End('fire'),84,57,'min',.4,2,rt=0,dr=.5)
atitle(I('title'),(.35,.85));strings(I('title')+1.2,End('title'),112,57,'min',.9,1);lights(I('title')+.2,.06,16)
o=I('knot');b=At('knot','out');song(o,b,57,'min',92,.8);lights(At('knot',1,-.3),.06,10);creak(o+1.6,.9,.08);creak(o+4,.9,.08);blurgh(b,.45,1,180);lights(b+.5,.08,12);strings(At('knot',4),End('knot'),92,57,'maj',.45,0,M5)
o=I('desk');room(o,End('desk'),.03);[tick(o+.4+i*.23,.14) for i in range(int(SX['desk']['dur']/.23)-2)];hum((41,48,53,56),o,SX['desk']['dur'],.12)
o=I('path');frogs(o,End('path'),.03);z=Ze('path',1,-.5);vision(z,At('path',2,-.1)-z,57,'lyd',.9,100);strings(At('path',2),End('path'),92,57,'maj',.45,0,M5)
o=I('jokes');hum((45,52,57,60),o,At('jokes','lol')-o,.1)
for q in('lol','lol2'):
    l=At('jokes',q)
    for f,p in((330,-.5),(200,-.2),(180,.3),(260,.6)):laugh(l+rg.uniform(0,.2),l+1.5,f,.09,p)
strings(At('jokes','lol2'),End('jokes'),120,57,'maj',.6,1,M5)
o=I('dog');vision(o,SX['dog']['dur'],57,'maj',.95,92,5)
o=I('choose');hum((45,52,57,60),o,At('choose',1)-o,.14);dead(Ze('choose',0,.1),.2);strings(At('choose',1),End('choose'),96,57,'maj',.5,1,M5)
o=I('home');birds(o,End('home'),.04,1.5);put(X,bp(noise(SX['home']['dur']),2000,7000),o,.008);strings(o,Ze('home',3),92,57,'maj',.5,0,M5);strings(Ze('home',4,.2),End('home'),108,57,'maj',.8,1,M5,mel=1);[step(At('home','leash',i*.25),-.3,.3) for i in range(6)]
aend(57,'maj',ch=M5)
finish('V',{'T':205,'G':160,'S':145},{'T':-.15,'G':.2,'S':.2},[(Ze('home',3,.1),At('home',4))])
