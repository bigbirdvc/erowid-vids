"""Puzzling It Out: a careful little lab tune that gets damp, then goes cosmic, then has breakfast."""
from mush import *
def blup(t,v=.4,f=150):put(M,sweep(f,f*2.4,.16)*hann(.16),t,v)
def simmer(a,b,v=.2):
    t=a
    while t<b-.3:blup(t,v*R.uniform(.5,1),R.uniform(90,200));t+=R.uniform(.12,.42)
def lab(a,b,g=1,pat=1,drums=.5,mel=1):wood(a,b,96,62,'maj',g,pat,drums,mel)
def boomf(t,v=.6):
    q=T(1.4);put(X,lp(noise(1.4),260)*np.exp(-q*4),t,v*1.6);put(M,sweep(110,38,.7)*np.exp(-T(.7)*5),t,v);put(X,bp(noise(1.2),2500,9000)*np.exp(-T(1.2)*3)*(R.random(int(1.2*SR))>.985)*3,t+.25,v*.5)
R=np.random.default_rng(5)
o=I('open');room(o,End('open'),.01);simmer(o,End('open'),.07);lab(o+.2,Ze('open',7),.5);[put(X,bp(noise(.12)*ex(.12,20),1500,7000),At('open',i,-.15),.2) for i in(2,5)];dead(Ze('open',7),.35);blup(At('open',8,-.1),.7,120)
o=I('title');mtitle(o,(.3,.85),62);simmer(o,End('title'),.22);mcard('c1',62)
o=I('steam');simmer(o,End('steam'),.24);hum((38,50,57,62,65),o,End('steam')-o,.12,1.2);birds(o,End('steam'),.05,1.1);wood(o+.3,At('steam',4,-.2),84,62,'dor',.5,2,.6);[put(M,bp(np.sign(np.sin(2*np.pi*(70)*T(.28)))*hann(.28),300,1400),At('steam',2,-.35+i*2.2),.35,.6) for i in range(3)];dead(At('steam',4,-.15),.25);wood(At('steam','stir'),End('steam'),84,62,'dor',.6,2,.6)
o=I('sip');simmer(o,End('sip'),.1);lab(o+.2,At('sip',3,-.4),.5);[gulp(At('sip',0,1.4+i*.35),.5) for i in(0,1)];hum((41,42),At('sip',3,-.3),1.8,.12,.5);r=At('sip','run');gulp(r,.7);[step(r+.35+i*.14,.2+.1*i,.7) for i in range(9)];whoosh(r+.3,.2,1);thud(r+1.55,1.0);put(X,bp(noise(.3)*ex(.3,14),300,3000),r+1.55,.6);lab(At('sip',4),End('sip'),.5,3);mcard('c2',62)
o=I('nothing');room(o,End('nothing'),.012);[tick(o+i,.6) for i in range(6)];dead(Ze('nothing',1),.3);wood(At('nothing',2),At('nothing',4,-.2),84,62,'dor',.4,3,.4);lab(At('nothing',4,-.1),Ze('nothing',7),.55,1);put(H,kal(86,1,4),At('nothing',6,-.1),.12);dead(Ze('nothing',7),.25);simmer(At('nothing',8,-.2),End('nothing'),.25)
o=I('cosmos');st=At('cosmos','stars');md=At('cosmos','mid');e=End('cosmos');twinkle(o+.4,24,62,'lyd',.08,.1);hum((38,50,57,62,66,69),o+.3,st-o,.2,1.5,.6);hum((43,50,59,62,66,71),st,md-st,.2,1.2,.6);hum((38,50,57,62,66,69,74),md,e-md,.26,.8,.6);wood(o+3.2,st,76,62,'lyd',.75,1,.6);wood(st,md,76,62,'lyd',.95,2,.8);wood(md,e,104,62,'maj',1.0,1,1);shake(md,.0001);[flute(m,1.2,st+.3+i*1.2,.07) for i,m in enumerate((74,78,81,80))]
[boomf(md+i*.55,.5) for i in range(12)];laugh(At('cosmos',9,1.6),.3)
o=I('morning');birds(o,End('morning'),.05,1.6);c=At('morning','crunch');[put(X,bp(noise(.09)*ex(.09,30),900,6500),c+.25+i*.13,.7) for i in range(5)];lab(o+.2,Ze('morning',4),.6);dead(Ze('morning',4),.3);blup(Ze('morning',5,.15),.6,120);lab(Ze('morning',5,.5),End('morning'),.6,3)
lab(I('end'),I('end')+5.2,.95);simmer(I('end'),I('end')+5,.12)
finish('V',{'P':290,'N':185},{'P':-.25,'N':.25},[])
