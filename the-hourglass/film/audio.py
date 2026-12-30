"""The Hourglass: a kitchen in full panic, then a very quiet room."""
from dmt import *
def piano(m,d=2.4,k=1.7):q=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*h*(1+.0003*h*h)*q)*a*np.exp(-q*(k+h*.7)) for h,a in((1,1),(2,.5),(3,.28),(4,.14),(5,.08)))*np.minimum(1,q/.004)
# the tune: a rocking lullaby that belongs to the father and son
LUL=[(0,64,1.5),(1.5,67,.5),(2,72,2),(4,71,1.5),(5.5,69,.5),(6,67,2),(8,65,1.5),(9.5,69,.5),(10,67,1),(11,64,1),(12,62,3)]
def lull(t,bt=.62,g=.16,lh=1,end=1e9):
    for b,m,d in LUL:
        if t+b*bt<end:put(H,piano(m,d*bt+1.6),t+b*bt,g,.15)
    if lh:
        for i,c in enumerate(((48,55,64),(45,52,60),(41,48,57),(43,50,59))):
            for j,m in enumerate((c[0],c[1],c[2],c[1],c[0]+12,c[1])):
                tt=t+(i*4+j*.667)*bt
                if tt<end and i*4+j*.667<15.5:put(M,piano(m,1.8,2.4),tt,g*.5,-.2)
def room5(a,b,g=.4):reggae(a,b,80,g)
o=I('open');s=At('open','smoke');c=At('open','close');hyper(o+.2,s-.1,92,45,'dor',.4);inhale(s,1.1);exhale(s+1.1);pad((45,52,57,60),s+1.2,c-s-1.2,.16,.8,.2);takeoff(c-.9,End('open')-c+.85,57,'dor')
[put(H,piano(m,2.6,1.4),I('title')+x,.24) for x,m in((.3,48),(.3,64),(.3,67),(.85,72),(.85,76),(1.7,79))];put(X,bp(noise(1.6),4000,11000)*hann(1.6),I('title')+1.6,.05)
o=I('busy');f=At('busy','fade');folk(o,f+.6,196,.55);surf(o,f+.6,196,.5,45);r=np.random.default_rng(8);t=o
while t<f+.4:
    k=r.integers(0,4);p_=r.uniform(-.7,.7)
    if k==0:put(X,sum(np.sin(2*np.pi*ff*T(.35)) for ff in(2100,3370,4810))*ex(.35,12),t,.07,p_)
    elif k==1:tick(t,.6)
    elif k==2:put(X,bp(noise(.5),2500,9000)*hann(.5),t,.09,p_)
    else:put(X,bp(noise(.08)*ex(.08,50),800,4000),t,.3,p_)
    t+=r.uniform(.09,.3)
kids(o,f,.025);q_=At('busy','rush');[ding(q_+.2+i*.16,93,.16) for i in range(3)];q=T(1.4);put(M,sweep(500,60,1.4)*(1-q/1.4),f,.2)
o=I('again');room5(o+.4,At('again','close2'),.32);c=At('again','close2');inhale(c-1.2,1.1);heart(c-.2,.4);heart(c+.6,.4);takeoff(c,End('again')-c-.02,52,'maj')
o=I('knees');pad((48,55,60,64),o,End('knees')-o,.14,2,1);b=At('knees','block');f=At('knees','fit');[knock(o+2.6+i*1.7,.12) for i in range(2)];shimmer(b,f-b,72,'maj',.05);[put(H,glass(m,2.6,1.5),b+.2+i*.3,.12) for i,m in enumerate((72,76,79,84))];tick(f+1.05,.6);bloom(f+1.1,60,'maj',.13);heart(f+1.4,.5);heart(f+2.4,.45);[put(H,piano(m,3,1),At('knees',5,-.3)+i*1.1,.13) for i,m in enumerate((69,65,64,60))]
o=I('glass');lull(o+.4,.86,.17,1,End('glass')+.5);pad((48,55,60,64),o,End('glass')-o,.1,1,1.5);put(X,bp(noise(End('glass')-o),5000,11000)*np.minimum(1,T(End('glass')-o)/2)[:int(SR*(End('glass')-o))]*.5,o,.02)
dcard('c1',60,'maj');o=I('home');lull(o+.3,.62,.2,1,At('home','turn')+.4);[bird(o+.8+i*2.6,.03,.5) for i in range(5)];a=At('home','add');knock(a+1.0,.35);ding(a+1.1,84,.08);tu=At('home','turn');whoosh(tu+.1,.1,.5);knock(tu+.7,.3);put(H,piano(72,3,1),tu+.8,.2);put(H,piano(64,3,1),tu+.8,.14)
lull(I('end')+.2,.5,.18,1,I('end')+4.2)
finish('V',{'J':170,'R':230,'N':290,'W':420,'K':560,'S':520},{'J':-.25,'R':.05,'N':.3,'W':.2,'K':.0,'S':.3},[])
