"""Cars Are So Loud and Unfortunate: hot, slow, sixties: fuzzy guitar, wheezy organ, and a tuba for the toad."""
from snd import *
def organ(m,d):q=T(d);p=2*np.pi*np.cumsum(hz(m)*(1+.004*np.sin(2*np.pi*6.2*q)))/SR;return(np.sin(p)+.6*np.sin(2*p)+.35*np.sin(3*p)+.25*np.sin(4*p))*np.minimum(1,q/.02)*np.minimum(1,(d-q)/.05)
CH_=[(45,57,60,64),(43,55,59,62),(41,57,60,65),(40,56,59,64)]
def haze(a,b,bpm=96,g=1,lead=1,dr=1):
    bt=60/bpm/2;n=0;LD=[69,0,72,71,69,0,67,0,69,67,64,0,62,64,0,0,69,0,72,74,76,0,74,72,71,0,68,0,64,0,0,0]
    while a+n*bt<b:
        q=n%8;t=a+n*bt;c=CH_[(n//8)%4]
        if q in(0,3,6):put(M,bass(c[0]-(12 if c[0]>44 and q==6 else 0),.4),t,.36*g,0,b)
        if q in(2,5):
            for m in c[1:]:put(M,organ(m,bt*.8),t,.03*g,-.35,b)
        if dr:
            if q in(0,5):kick(t,.32*g,b)
            if q in(2,6):put(M,bp(noise(.09)*ex(.09,34),3000,9000),t,.16*g,.3,b)   # tambourine
        m=LD[n%32]
        if lead and m:put(M,lp(np.tanh(4*pluck(m,.4,5)),2400),t,.075*g,.25,b)
        n+=1
def toadt(t,g=.4):tuba(33,.22,t,g);tuba(38,.22,t+.24,g);tuba(33,.5,t+.48,g)
def cicada(a,b,g=.014):d=b-a;q=T(d);put(X,bp(noise(d),4200,6500)*(.5+.5*np.sin(2*np.pi*11*q))*(.6+.4*np.sin(2*np.pi*.4*q)),a,g,.5)
def croak(t,g=.35):q=T(.5);put(X,lp(np.tanh(3*np.sin(2*np.pi*88*q)*(.5+.5*np.sign(np.sin(2*np.pi*24*q)))),900)*hann(.5),t,g)
o=I('open');cicada(o,End('open'),.03);haze(o+.2,At('open',2,.8),92,.55);dead(At('open',2,1.0),.35);haze(At('open',4),At('open','eat',-.05),92,.5);e=At('open','eat');gulp(e+.15,.5);put(X,sweep(300,1700,.5)*hann(.5),e+.6,.3);put(H,sum(np.sin(2*np.pi*hz(m)*T(1.1)) for m in(84,85,90))*ex(1.1,3),e+.62,.12);[tick(e+.65+i*.035,.4) for i in range(16)]
o=I('title');car(o+.05,1.1,1.6,1);[thud(o+x,.6) for x in(.4,.85)];haze(o+.85,o+1.7,120,1.1);dead(o+1.7,.5);toadt(o+1.95,.5);cardhit('c1',(64,69,72),45)
o=I('toad');cicada(o,End('toad'),.03);haze(o+.2,At('toad','push',-.1),88,.45,0)
for i in(0,1,2):toadt(At('toad',[4,7,10][i])-.35 if i==0 else Ze('toad',[4,7,10][i],.0),.3)
put(X,sweep(200,90,.2)*hann(.2),At('toad',2,-.35),.4);tune([64,0,67,0,70,0,69,0,66,0,64,0,61,0,64,0],At('toad',5),.28,.13);haze(At('toad',8),At('toad',10,-.2),88,.4,1,0);cardhit('c2',(72,69,64),40)
o=I('walk');cicada(o,End('walk'),.03);haze(o+.1,At('walk',4,-.1),100,.6);[step(o+i*.49,-.1,.25) for i in range(23)];[put(X,sweep(180,320,.12)*hann(.12),o+.3+i*.63,.25,-.7) for i in range(14)];toadt(Ze('walk',4,-.05),.3)
o=I('reunion');fl=At('reunion','flash');bossa(o+.1,fl,132,.55);kids(o,fl,.022);[bird(o+x,.04,.5) for x in(2,7,12)];put(X,bp(noise(.5)*ex(.5,9),1500,9000),fl,.8);ding(fl,91,.2);cut(fl,fl+.4)
for i,m in enumerate((60,64,67,72,76)):put(H,vibe(m,1.6,2.6),fl+.45+i*.16,.14)
croak(fl+1.3,.3)
o=I('road')
for k,d in(('zoom1',1),('zoom2',-1),('zoom3',1)):car(At('road',k,-.35),1.9,1.5,d);horn(At('road',k,.3),.25,.2,(330+40*d,415))
put(X,bp(noise(SX['road']['dur']),80,500),o,.05);b=At('road','bang');pad((45,52,57,60,64),At('road',0),b-At('road',0),.14,.6,.1);riser(Ze('road',1,.1),b-Ze('road',1,.1),.3);thud(b,1);e=At('road',2,-.2)
pad((45,57,64,69,72,76),b,e-b,.34,.1,.2);put(H,choir((57,64,69,72,76),e-b,.3,.3),b,.4)
for i in range(int((e-b)/.14)):put(H,organ([69,72,76,81,84,81,76,72][i%8],.13),b+i*.14,.05,.8*np.sin(i*.6))
for i in range(9):horn(b+.35+i*.3,.22,.05,(330+rg.uniform(-60,120),415+rg.uniform(-60,120)))
for i in range(18):
    t=e+.1+i*.4
    if t<At('road','horn',-.1):put(M,pluck([57,64,69,72,71,67][i%6],1.1,3.4),t,.14)
horn(At('road','horn'),.9,.55)
o=I('market');room(o,End('market'),.01);w=At('market','whoo');bossa(o+.1,w-.1,116,.5);gulp(At('market','drink',.35),.6);gulp(At('market','drink',.5),.5);clar(50,.7,.14,At('market',2,-.1))
def blow(t,d=1.2,g=.35):q=T(d);p=2*np.pi*np.cumsum(233*(1+.01*np.sin(2*np.pi*4*q)))/SR;put(H,(np.sin(p)+.12*np.sin(3*p)+.35*bp(rg.normal(size=len(q)),200,900))*hann(d)**.6,t,g,.3)
[blow(w+x,1.3) for x in(.1,1.7,3.2,4.5)];pad((46,53,58,62),w,End('market')-w,.12,1,.4)
o=I('clouds');d=SX['clouds']['dur'];[cricket(o+x,o+x+2.4) for x in range(0,int(d)-3,5)]
for i in range(44):
    t=o+.3+i*.56
    if t<At('clouds',10,-.2):put(M,pluck([45,52,57,60,64,60,41,48,53,57,60,57,43,50,55,59,62,59][i%18],1.5,2.8),t,.17,.3*np.sin(i))
pad((57,60,64),o+1,d-4,.09,2,1);[put(X,np.sin(2*np.pi*f*T(.09))*hann(.09),o+.1+i*.1,.07) for i,f in enumerate((770,852,941,770))];croak(At('clouds',6,-.55),.35);toadt(Ze('clouds',10,.05),.4)
o=I('end');cicada(o,o+4.8,.02);haze(o,o+4.0,104,1);croak(o+4.05,.5)
finish('V',{'P':240,'L':165,'G':330,'C':78,'U':380,'M':300},{'P':-.25,'L':.3,'G':.3,'C':.2,'U':-.1},[(I('market'),I('market')+.3)])
