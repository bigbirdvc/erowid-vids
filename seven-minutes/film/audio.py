"""Seven Minutes: a stopwatch, an engine that keeps getting faster, and a glass choir."""
from dmt import *
def home(a,b,g=.45):bossa(a,b,92,g,1)
o=I('open');s=At('open','smoke');c=At('open','close');home(o+.2,s-.1);inhale(s,1.1);exhale(s+1.1);[tick(At('open',3)+i*.5,.35) for i in range(int((End('open')-At('open',3))/.5))];takeoff(c-1.2,End('open')-c+1.15,59)
dtitle(I('title'),(.3,.9),59);[tick(I('title')+1.4+i*.25,.7 if i%2 else .5) for i in range(7)];hyper(I('title')+1.4,End('title'),120,59,'lyd',.6)
o=I('fast');b=At('fast','burst');d=b-o+.2;q=T(d);p=2*np.pi*np.cumsum(52+70*(q/d)**2)/SR;fl=np.sin(p)+.6*np.sin(p*1.005+2*np.sin(2*np.pi*.4*q))+.4*np.sin(2*p);put(M,np.tanh(1.8*fl)*np.minimum(1,q/.2),o,.16);t=o;bt=.2
while t<b:tick(t,.5);put(M,bass(35,.12),t,.45);t+=bt;bt=max(.055,bt*.965)
popin(b,.6);bloom(b+.05,59,'lyd',.16,4);shimmer(b+.3,1.5,59,'lyd',.08)
o=I('gate');heaven(o,End('gate')-o,59,'lyd',.26);shimmer(o,End('gate')-o,59,'lyd',.05);[put(H,glass(m,2.4,1.8),o+.3+i*.22,.1) for i,m in enumerate((71,75,78,82))]
o=I('hall');hyper(o,At('hall','open2'),108,59,'lyd',.55,1,.6);heaven(o,End('hall')-o,56,'lyd',.18);w=At('hall','open2');put(X,sweep(900,120,2)*hann(2),w,.1);bloom(w+1.3,59,'lyd',.15)
o=I('party');c=At('party','catch');m=At('party','me');hyper(o,At('party',4,-.1),134,59,'lyd',.95);chatter(o,End('party')-1.2,.05,700,.08);plop(c-.1,.3,500);ding(c+.45,83,.18);hyper(At('party',5,-.1),m,134,59,'lyd',.6);hyper(m,At('party',7,-.1),142,59,'lyd',1.1,1);[plop(m+i*.333,.16,420+60*(i%4)) for i in range(9)];heaven(m,3.4,59,'lyd',.2);[put(H,glass(83,2,3),Ze('party',7,-.5)+i*.18,.14) for i in range(3)]
o=I('zap');put(X,sweep(2400,90,.22)*ex(.22,8),o,.6);thud(o+.1,.6);[tick(o+.6+i*.5,.3) for i in range(6)];home(At('zap',3,.4),End('zap'),.4)
o=I('night');cricket(o,End('night'));heaven(o+.5,End('night')-o-.5,59,'lyd',.12);w=At('night','world');bloom(w,71,'lyd',.09,3);chatter(w+.5,w+1.3,.05,900,.09)
hyper(I('end'),I('end')+4.4,120,59,'lyd',.8)
finish('V',{'S':190,'R':150,'M':280,'I':640},{'S':-.25,'R':.05,'M':.3,'I':.35},[])
