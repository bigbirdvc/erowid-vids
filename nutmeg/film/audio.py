"""Builds sound.wav + env.json from scenes.json and the voice files. Everything but the lamp's voice is synthesised here."""
import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
SR=48000;SC=json.load(open('scenes.json'));T0={};t=0
for s in SC:T0[s['id']]=t;t+=s['dur']
TOT=t;N=int(SR*TOT);rg=np.random.default_rng(3)
T=lambda d:np.arange(int(SR*d))/SR
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
new=lambda:np.zeros((N,2))
def put(b,x,t,g=1,pan=0,stop=None):
    i=int(t*SR);n=min(len(x),N-i) if stop is None else min(len(x),N-i,int((stop-t)*SR))
    if n<=0:return
    x=x[:n].copy()
    if stop is not None and n>240:
        f=np.linspace(1,0,240);x[-240:]=(x[-240:].T*f).T
    if x.ndim==1:x=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*1.2
    b[i:i+n]+=x*g
ex=lambda d,k:np.exp(-T(d)*k)
def sweep(f0,f1,d):return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(T(d)/d))/SR)
noise=lambda d:rg.normal(size=int(SR*d))
hann=lambda d:np.hanning(int(SR*d))
hz=lambda m:440*2**((m-69)/12)
ir=np.stack([rg.normal(size=int(SR*2.2))*np.exp(-T(2.2)*2.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
verb=lambda b,w:b+w*np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
M,X,V,H=new(),new(),new(),new()   # music, effects, voice, heavenly (reverbed)
def bass(m,l=.28):
    t=T(l);p=2*np.pi*hz(m)*t;return(np.sin(p)+.6*np.sin(2*p)*ex(l,8)+.45*np.sin(3*p)*ex(l,16)+.3*np.sin(5*p)*ex(l,30))*ex(l,6)*np.minimum(1,(l-t)/.02)
PAT=[(0,38),(3,38),(4,41),(6,43),(7,44),(8,45),(11,43),(12,41),(14,36),(15,37)]
def groove(a,b,bpm=116,tr=0,g=1,wob=0,drums=1):
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        q=n%16;t=a+n*bt;d=wob*np.sin(n*.7)
        for s,m in PAT:
            if s==q:put(M,bass(m+tr+d),t,.34*g,0,b)
        if drums:
            if q%4==2:put(M,bp(noise(.09)*ex(.09,45),1500,4500),t,.42*g,.25,b)
            if q%8==0:put(M,sweep(130,45,.2)*ex(.2,16),t,.5*g,0,b)
            put(M,bp(noise(.03)*ex(.03,130),6000,14000),t+(bt*.18 if q%2 else 0),.13*g,-.3,b)
        if q in(2,5,10):
            for m in(57,60,65):put(M,(np.sin(2*np.pi*hz(m+tr+d)*T(.16))+.4*np.sin(4*np.pi*hz(m+tr+d)*T(.16)))*ex(.16,16),t,.075*g,-.2,b)
        n+=1
def pluck(m,d=.5,k=9):return(np.sin(2*np.pi*hz(m)*T(d)+1.2*np.sin(4*np.pi*hz(m)*T(d))*ex(d,14)))*ex(d,k)
def bone(m):return(np.sin(2*np.pi*hz(m)*T(.18))+.5*np.sin(2*np.pi*hz(m)*2.76*T(.18))*ex(.18,30))*ex(.18,24)
def choir(ms,d,att=.8,rel=.5):
    t=T(d);o=np.zeros((len(t),2))
    for m in ms:
        for k,det in enumerate((-.09,.05,.12)):
            f=hz(m+det)*(1+.004*np.sin(2*np.pi*(4.8+k*.3)*t+k));p=2*np.pi*np.cumsum(f)/SR;saw=sum(np.sin(h*p)/h for h in range(1,9))
            v=bp(saw,500,1000)*1.2+bp(saw,2300,3100)*.35+lp(saw,400)*.45;pn=.5+.3*(k-1);o[:,0]+=v*(1-pn);o[:,1]+=v*pn
    return o/len(ms)*(np.minimum(1,t/att)*np.minimum(1,(d-t)/rel))[:,None]
def psy(a,d,g):
    t=T(d);env=np.minimum(1,t/.3)*np.minimum(1,(d-t)/.1);o=np.zeros((len(t),2));w=.35*np.sin(2*np.pi*.9*t)+.2*np.sin(2*np.pi*4.7*t)
    for i,m in enumerate((38,45,53,57,60,64)):
        ph=2*np.pi*np.cumsum(hz(m+w*(1 if i%2 else -1)))/SR;x=(np.sin(ph)+.4*np.sin(2*ph)+.25*np.sin(3*ph))/6*(.6+.4*np.sin(2*np.pi*(.5+.3*i)*t+i));p=.5+.45*np.sin(2*np.pi*.3*t+i);o[:,0]+=x*(1-p);o[:,1]+=x*p
    put(M,o*env[:,None],a,g);sc=[62,65,69,72,74,72,69,65,63,67,70,75,70,67,63,60]
    for i in range(int(d/.125)):put(M,pluck(sc[i%16]+(12 if i%3==0 else 0),.3,11),a+i*.125,g*.2,.8*np.sin(i*.7),a+d)
def lick(t):
    for q,m in((0,38),(.13,38),(.26,45),(.42,48),(.52,49),(.62,50)):put(M,bass(m,.34),t+q,.5)
    put(M,bp(noise(.12)*ex(.12,30),1200,5000),t+.62,.4);put(M,sweep(130,45,.25)*ex(.25,12),t,.6);put(M,sweep(130,45,.25)*ex(.25,12),t+.62,.6)
def step(t,pan=0,g=.35):put(X,lp(noise(.12)*ex(.12,45),500)*1.2+sweep(290,190,.12)*ex(.12,30)*.45+np.sin(2*np.pi*85*T(.12))*ex(.12,35)*.7,t,g,pan)
def whoosh(t,g=.12,d=.24):put(X,bp(noise(d),600,4000)*hann(d),t,g)
def pop(t,g=.33):put(X,sweep(300,900,.09)*hann(.09),t,g)
def gulp(t,g=.7):put(X,np.concatenate([sweep(420,150,.09)*hann(.09),np.zeros(int(SR*.05)),sweep(170,520,.1)*hann(.1)]),t,g)
def tick(t,g=.6):put(X,bp(noise(.03)*ex(.03,160),1800,6000),t,g)
def thud(t,g=.9):put(X,sweep(120,38,.6)*ex(.6,7),t,g);put(X,lp(noise(.25)*ex(.25,16),1500),t,g*.7)
def ding(t,m=88,g=.16):
    for h,a in((1,1),(2.76,.4)):put(H,np.sin(2*np.pi*hz(m)*h*T(1))*ex(1,5)*a,t,g)
def cricket(a,b):
    for t in np.arange(a,b,.62):
        for i in range(3):put(X,np.sin(2*np.pi*4300*T(.035))*hann(.035),t+i*.05,.05,.6)
def cut(a,b):M[int(a*SR):int(b*SR)]=0
def pad(ms,a,d,g,att=1.0,rel=1.0,b=None):
    t=T(d);o=np.zeros((len(t),2))
    for i,m in enumerate(ms):
        for det,p in((-.07,.25),(.07,.75)):
            x=np.sin(2*np.pi*hz(m+det)*t+i)+.35*np.sin(4*np.pi*hz(m+det)*t)+.12*np.sin(6*np.pi*hz(m+det)*t);o[:,0]+=x*(1-p);o[:,1]+=x*p
    put(b if b is not None else M,o/len(ms)*(np.minimum(1,t/att)*np.minimum(1,(d-t)/rel))[:,None],a,g)
def room(a,b,g=.02):d=b-a;put(X,np.sin(2*np.pi*100*T(d))+.4*np.sin(2*np.pi*200*T(d)),a,g,0,b);put(X,lp(noise(d),350),a,g*1.5,0,b)
def wind(a,d,g):put(X,bp(noise(d),250,900)*(.6+.4*np.sin(2*np.pi*.23*T(d)))*np.minimum(1,T(d)/.6)*np.minimum(1,(d-T(d))/.4),a,g)

I=lambda x:T0[x]
def quack(t,g=.4,f=300,pan=0,n=1):
    for i in range(n):
        q=T(.17);ff=f*(1.12-1.6*np.maximum(0,q-.03));p=2*np.pi*np.cumsum(ff)/SR;x=np.tanh(3*sum(np.sin(h*p)/h for h in range(1,12)));x=bp(x,700,1500)*1.5+bp(x,2100,3000)*.7+lp(x,500)*.25
        put(X,x*np.minimum(1,q/.012)*np.minimum(1,(.17-q)/.05),t+i*.2,g*(1-.25*i),pan)
def peep(t,g=.07,pan=0,f=2600):put(X,sweep(f,f*1.35,.06)*hann(.06),t,g,pan)
def peeps(a,b,g=.05,k=.3,pan=.5):
    t=a
    while t<b:peep(t,g,pan+rg.uniform(-.3,.3),rg.uniform(2300,3100));t+=rg.uniform(.3,1.4)*k/.3
def buzz(a,b,g=.03,fade=.15):   # the worries: four small flies
    d=b-a;t=T(d);o=np.zeros((len(t),2))
    for i,f in enumerate((148,171,196,223)):
        ph=2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*(.7+.2*i)*t+i)+.015*np.sin(2*np.pi*7*t)))/SR;x=bp(np.tanh(2*np.sin(ph)+np.sin(2*ph)),180,1900);p=.5+.45*np.sin(2.1*t+i*np.pi/2);o[:,0]+=x*(1-p);o[:,1]+=x*p
    put(X,o*(np.minimum(1,t/fade)*np.minimum(1,(d-t)/fade))[:,None],a,g)
def rain(a,d,g=.05):put(X,bp(noise(d),1800,9000)*.5+lp(noise(d),500)*.5,a,g)
def water(a,d,g=.12):t=T(d);put(X,bp(noise(d),250,1400)*(.35+.65*np.maximum(0,np.sin(2*np.pi*.42*t))**2)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3),a,g)
def plop(t,g=.4,f=380):put(X,sweep(f,f*2.4,.09)*hann(.09),t,g);put(X,bp(noise(.2)*ex(.2,18),900,5000),t+.03,g*.35)
def bird(t,g=.06,pan=.4):
    for i in range(3):put(X,sweep(3300+300*i,4300-200*i,.07)*hann(.07),t+i*.11,g,pan)
def clar(m,d,g,t,b=None):   # soft clarinet: the duck's theme
    q=T(d);p=2*np.pi*np.cumsum(hz(m)*(1+.004*np.sin(2*np.pi*4.6*q)*np.minimum(1,q/.4)))/SR;x=np.sin(p)+.42*np.sin(3*p)+.16*np.sin(5*p)+.05*np.sin(7*p);put(H if b is None else b,lp(x,2600)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.09),t,g,-.1)
def vibe(m,d=1.4,k=3):t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)*(1+.25*np.sin(2*np.pi*5*t))+.3*np.sin(2*np.pi*f*4*t)*np.exp(-t*14))*np.exp(-t*k)
# "the line": mother steps, seven small notes follow
TH=[(0,65,.9),(1,69,.9),(2,72,1.7)];FOL=[77,76,77,79,77,76,72]
def line_(t,bt,g=.16,fol=1,tr=0):
    for b,m,d in TH:clar(m+tr,d*bt,g,t+b*bt)
    if fol:
        for i,m in enumerate(FOL):put(H,pluck(m+tr,.35,11),t+(4+i*.5)*bt,g*.8,.45)
CHF=[(41,57,60,64),(38,57,60,65),(43,58,62,65),(36,58,60,64)]
WALK=[41,45,48,50,38,41,45,44,43,46,50,49,48,46,43,40]
def swing(a,b,bpm=112,g=1,br=1,mel=1,tr=0):   # upright bass, brushes, vibes
    bt=60/bpm;n=0
    while a+n*bt<b:
        t=a+n*bt;c=CHF[(n//4)%4];put(M,bass(WALK[n%16]+tr,.42),t,.36*g,0,b)
        if br:
            put(M,bp(noise(.16)*hann(.16),2500,8000),t,.09*g*br,.25,b)
            if n%2:put(M,bp(noise(.08)*ex(.08,40),1500,6000),t,.2*g*br,.2,b)
            put(M,bp(noise(.04)*ex(.04,90),5000,12000),t+bt*.66,.09*g*br,-.3,b)
        if mel and n%4==1:
            for m in c[1:]:put(M,vibe(m+tr,.7,6),t+bt*.66,.07*g,-.25,b)
        if mel and n%8==6:put(M,vibe([77,74,72,76][n//8%4]+tr,.8,5),t,.1*g,.3,b);put(M,vibe([76,72,70,72][n//8%4]+tr,.8,5),t+bt*.66,.08*g,.3,b)
        n+=1
def deadstop(t,g=.5):put(M,bass(41,.12),t,g);tick(t,.4)
# the door's two notes, used everywhere: ding (81) dong (77)
def bell2(t,g=.16,b=None):
    for q,m in((0,81),(.42,77)):
        for h_,a in((1,1),(2,.5),(3,.22),(4.2,.12)):put(H if b is None else b,np.sin(2*np.pi*hz(m)*h_*T(1.8))*ex(1.8,2.6+h_*.6)*a,t+q,g)
def knock(t,g=.8):put(X,sweep(210,120,.12)*ex(.12,38)+.5*bp(noise(.12)*ex(.12,60),500,2500),t,g);put(H,sweep(210,120,.12)*ex(.12,38),t,g*.3)
def snort(t,g=.4,n=2,b=None):
    for i in range(n):
        d=.26;q=T(d);am=.5+.5*np.sign(np.sin(2*np.pi*(62-40*q)*q));put(X if b is None else b,bp(noise(d)*am,220,1500)*np.minimum(1,q/.02)*np.minimum(1,(d-q)/.06),t+i*.34,g,.35)
def giggle(a,b,g=.09,f=430,pan=.35):
    t=a;k=0
    while t<b:
        tt=T(.075);ff=f*(1.25-.06*(k%5));put(X,lp(np.tanh(2*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2400)*hann(.075)[:len(tt)],t,g,pan);t+=.135 if k%5<4 else .34;k+=1
def kids(a,b,g=.02):
    t=a
    while t<b:
        f=rg.uniform(480,900);d=rg.uniform(.08,.22);q=T(d);x=np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*q/d)))/SR);put(X,bp(np.tanh(2*x),500,2200)*hann(d)[:len(q)],t,g*rg.uniform(.4,1),rg.uniform(.1,.9));t+=rg.uniform(.07,.4)
def engine(a,d,g=.2):q=T(d);p=2*np.pi*np.cumsum(38+34*(q/d)**1.5)/SR;put(X,lp(np.tanh(3*np.sin(p)+2*np.sin(2*p)),420)*np.minimum(1,q/.1)*(1-q/d)**.7,a,g,-.5)
def creak(t,d=.9,g=.12):q=T(d);p=2*np.pi*np.cumsum(330+160*np.sin(np.pi*q/d)+25*np.sign(np.sin(2*np.pi*23*q)))/SR;put(X,bp(np.tanh(4*np.sin(p)),500,3000)*hann(d),t,g)
BCH=[(41,57,60,64,67),(38,57,60,65,69),(43,58,62,65,69),(36,58,62,64,69)]
def bossa(a,b,bpm=118,g=1,mel=1):   # nylon guitar, shaker, sleepy organ
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        q=n%16;t=a+n*bt;c=BCH[(n//16)%4]
        if q in(0,8):put(M,bass(c[0],.5),t,.36*g,0,b)
        if q in(6,14):put(M,bass(c[0]+7,.3),t,.26*g,0,b)
        if q in(0,3,6,10,13):
            for i,m in enumerate(c[1:]):put(M,pluck(m,.45,8),t+i*.006,.09*g,-.25,b)
        put(M,bp(noise(.05)*hann(.05),4500,12000),t,(.09 if q%4==2 else .045)*g,.35,b)
        if q in(4,10,12):put(M,bp(noise(.025)*ex(.025,120),1500,3500),t,.2*g,.2,b)
        if mel:
            m={0:81,3:77,8:76,10:77,12:79}.get(q) if (n//16)%2==0 else {0:76,3:72,6:74,10:76}.get(q)
            if m:put(M,vibe(m,.9,3.6),t,.11*g,.2,b)
        n+=1
def dead(t,g=.5):put(M,bass(41,.12),t,g);tick(t,.4)
def suck(t,d,g=.4):put(X,bp(noise(d),400,8000)*(T(d)/d)**2.5,t,g)
def reggae(a,b,bpm=74,g=1,bus=None,lead=1):   # sleepy flat reggae
    bus=M if bus is None else bus;bt=60/bpm/2;n=0;CH=[(57,60,64),(57,60,64),(55,59,62),(53,57,60)];BL={0:0,3:0,4:7,6:12,8:0,10:7,11:7,12:3,14:5}
    while a+n*bt<b:
        q=n%16;t=a+n*bt;c=CH[(n//8)%4];r=[45,45,43,41][(n//8)%4]
        if q%8 in(0,3,4,6):put(bus,bass(r+[0,0,0,7,7,0,12,0][q%8]-0,.5),t,.42*g,0,b)
        if n%2:
            for m in c:put(bus,np.tanh(1.6*pluck(m+12,.14,20)),t,.07*g,-.3,b);put(bus,(np.sin(2*np.pi*hz(m)*T(.16))+.5*np.sin(4*np.pi*hz(m)*T(.16)))*ex(.16,12),t+bt*.5,.05*g,.3,b)
        put(bus,bp(noise(.03)*ex(.03,130),6000,14000),t,.1*g,.35,b)
        if q%8==4:put(bus,bp(noise(.06)*ex(.06,60),900,3200),t,.32*g,.1,b);put(bus,sweep(120,50,.2)*ex(.2,16),t,.42*g,0,b)
        if lead and q in(1,3,6):put(bus,vibe([76,74,72,76,79,77,74,72][(n//16*3+[1,3,6].index(q))%8],.8,5),t,.09*g,.25,b)
        n+=1
def tuba(m,d,t,g=.4):q=T(d);p=2*np.pi*hz(m)*q;put(M,lp(np.tanh(1.8*(np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))),700)*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.06),t,g)
def powder(t,g=.5):put(X,lp(noise(.3)*ex(.3,14),2200),t,g)
def static(a,d,g=.1):q=T(d);put(X,bp(noise(d),400,9000)*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.05),a,g,.3)
def ffft(t,d=.9,g=.4):q=T(d);put(X,bp(noise(d),2200,11000)*np.minimum(1,q/.04)*np.minimum(1,(d-q)/.25),t,g)
def shower(a,d,g=.14):q=T(d);put(X,bp(noise(d),900,9000)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.03),a,g,.25)
def heart(t,g=.7):
    for o_,k in((0,1),(.2,.65)):put(X,sweep(75,42,.18)*ex(.18,16),t+o_,g*k)
def snip(t,g=.35):tick(t,g);put(X,np.sin(2*np.pi*1100*T(.04))*ex(.04,90),t,g*.3)
# open
o=I('open');put(X,lp(noise(10.2),220),o,.1)
for i in range(18):
    t=o+.1+i*.5
    if t<o+7.6:put(M,pluck([45,52,57,52,43,50,55,50][i%8],.35,11),t,.3,-.1);i%2 and put(M,pluck([60,64,59,62][i//2%4],.25,14),t,.14,.3)
for q_ in(.35,3.5):put(X,bp(noise(.35),900,4500)*hann(.35),o+q_,.2);gulp(o+q_+.55,.4)
clar(57,.3,.14,o+4.5);clar(56,.3,.14,o+4.85);clar(45,.9,.2,o+6.3);dead(o+7.65,.5)
q=T(.55);put(X,bp(noise(.55),250,3200)*np.minimum(1,q/.01)*ex(.55,6),o+9.08,1.1);put(X,sweep(260,110,.3)*ex(.3,9),o+9.08,.7);powder(o+9.3,.6);put(X,bp(noise(.3),300,2600)*ex(.3,10),o+9.65,.5)
# title: three tablespoons
o=I('title')
for i in range(3):
    t=o+.15+i*.5;powder(t+.05,1.1);thud(t+.1,.75);put(M,bass([45,45,40][i],.5),t+.1,.6)
    for m in[(57,60,64),(57,62,65),(56,59,64,68)][i]:put(M,vibe(m+12,.7,5),t+.1,.14)
reggae(o+1.75,o+3.15,110,.9);[pop(o+2.15+i*.09,.2) for i in range(5)]
def cardhit(c,ms,b_):
    for i,m in enumerate(ms):put(M,vibe(m,.6,5),I(c)+.05+i*.13,.26)
    put(M,bass(b_,.6),I(c)+.6,.55)
cardhit('card1',(69,72,76),45);cardhit('card2',(76,72,69),43);cardhit('card3',(72,71,68),40)
# eve
o=I('eve');room(o,o+18.6,.012);put(X,bp(noise(13.2),5000,13000),o,.018);reggae(o+.1,o+13.15,74,.62)
for i in range(4):put(X,bp(noise(.12),1500,5000)*hann(.12),o+.2+i*.17,.12,.4)
gulp(o+10.6,1);reggae(o+13.2,o+18.5,96,.8)
for i in range(16):put(X,bp(noise(.09),900,4500)*hann(.09),o+13.3+i*.128,.3,-.4)
[put(H,vibe(m,1.5,3),o+15.45+i*.07,.12) for i,m in enumerate((69,72,76,81,84))];ding(o+17.5,96,.12);pop(o+17.5,.25)
# lamp
o=I('lamp');room(o,o+26.4,.012);reggae(o+.1,o+9.5,66,.42,None,0);snip(o+.27,.4)
put(X,lp(bp(noise(.6),300,3000),2500)*hann(.6),o+9.6,.3);put(X,bp(noise(.9),300,1800)*hann(.9),o+10.0,.12);ffft(o+10.8,.85);gulp(o+11.75,.5)
for i in range(16):
    t=o+12.3+i*.09;put(X,bp(noise(.03)*ex(.03,110),1200,5000),t,.3,.8*np.sin(i*2));put(H,vibe([57,60,63,66,69,72,75,78][i%8]+(12 if i>7 else 0),.9,5),t,.09)
psy(o+12.2,9.5,.15);t_=T(9.4);w_=.5+.5*np.sin(2*np.pi*(1.2+.35*t_)*t_);put(M,lp(np.tanh(2*np.sin(2*np.pi*55*t_)+np.sin(2*np.pi*110.6*t_)),900)*w_*np.minimum(1,t_/1.5),o+12.3,.2)
put(X,sweep(90,700,1.6)*(T(1.6)/1.6)**2,o+20.1,.3);suck(o+20.1,1.62,.4);thud(o+21.75,.9);room(o+21.75,o+26.4,.02)
for i in range(8):put(M,pluck([57,60,64,60][i%4],.8,5),o+22.3+i*.5,.1,-.2)
# ganzfeld: switched on piece by piece
o=I('ganz');snip(o+.45,.8);put(M,np.tanh(np.sin(2*np.pi*50*T(12.8)))*.5+.0,o+.45,.035);static(o+1.1,.75,.3);static(o+1.85,11.4,.05)
for q_ in(2.4,2.95):pop(o+q_,.7);put(X,sweep(1500,500,.05)*hann(.05),o+q_,.3)
pad((45,57,60,64),o+3.0,10.2,.13,.8,.2)
for i in range(18):put(H,vibe([69,72,76,79][i%4],1.2,4),o+3.4+i*.5,.05,.6*np.sin(i))
ffft(o+12.1,1.1);suck(o+11.9,1.4,.3)
# void
o=I('void');static(o,11.0,.035);pad((33,45,52),o,11.8,.3,.3,.3);pad((57,63,69),o+.3,10.5,.07,2,.4)
for q_,f_ in((1.5,1),(3.6,1.15),(4.3,1.3),(6.4,1.5)):put(X,sweep(300*f_,1100*f_,.08)*hann(.08),o+q_,.7);put(X,bp(noise(.12)*ex(.12,30),800,5000),o+q_+.03,.4)
for i in range(6):snip(o+9.0+i*.13,.35)
put(X,sweep(600,90,1.3)*hann(1.3),o+9.8,.12)
heart(o+11.9,.5);heart(o+12.5,.8);suck(o+12.5,.95,.5);put(H,choir((57,60,64,69,76),1.4,.8,.3),o+12.6,.6)
q=T(.65);p_=2*np.pi*np.cumsum(480+140*np.sin(np.pi*q/.65)+14*np.sin(2*np.pi*22*q))/SR;put(X,bp(np.tanh(2.5*np.sin(p_)+np.sin(2*p_)),500,3600)*np.minimum(1,q/.04)*np.minimum(1,(.65-q)/.15),o+13.4,.42)
for i in range(16):   # the bears' waltz
    t=o+14.0+i*.52;m=[33,40,33,40,38,45,40,28][i%8]+(12 if i%8==7 else 0)
    if t<o+22.0:
        tuba(m+(0 if m>32 else 12),.24,t,.42)
        for c in(57,60,64):put(M,pluck(c,.14,22),t+.26,.09,.3)
        i%2==0 and clar([69,68,69,72,71,69,68,64][i//2%8],.42,.1,t)
for q_ in(14.0,):thud(o+q_,.8)
put(X,sweep(500,120,.4)*hann(.4),o+22.1,.2);pop(o+22.55,.6);giggle(o+22.95,o+24.2,.16,300,.35);reggae(o+24.4,o+28.0,86,.5);dead(o+28.05,.5);pop(o+30.95,.4)
sub_=T(4.2);put(M,lp(np.tanh(2*np.sin(2*np.pi*np.cumsum(62*(.55)**(sub_/4.2))/SR)),400)*np.minimum(1,sub_/.2)*np.minimum(1,(4.2-sub_)/.1),o+31.3,.42)
pad((45,51,57,63,66),o+31.3,4.2,.2,1.2,.05);[heart(o+31.6+i*.72*(1-.03*i),.6) for i in range(6)];put(X,bp(noise(4.2),200,1500)*(T(4.2)/4.2),o+31.3,.12)
for q_ in(37.75,38.3):pop(o+q_,.9);put(X,sweep(1500,500,.05)*hann(.05),o+q_,.35)
put(H,choir((53,57,60,64,72),1.3,.35,.5),o+38.3,.6);pad((41,53,60,64,69),o+38.3,2.6,.3,.3,1.2)
# back
o=I('back');room(o,o+6.2,.018);q=T(.8);put(X,bp(noise(.8),700,3800)*(.4+.6*q)*np.minimum(1,q/.05)*np.minimum(1,(.8-q)/.05),o+.05,.5)
for i in range(11):put(M,pluck([53,60,64,69,72,69][i%6],1.0,4),o+.8+i*.45,.14,.4*np.sin(i))
[ding(o+.95+i*.13,[84,88,91,96][i%4],.05) for i in range(6)]
shower(o+6.2,7.8,.13);bt_=60/132
for i in range(int(2.5/bt_*2)):put(M,vibe([65,69,72,77][i%4],.5,6),o+6.4+i*bt_/2,.13);i%2==0 and put(M,bass([41,48][i//2%2],.3),o+6.4+i*bt_/2,.4)
for q_ in(9.0,9.3,9.6):knock(o+q_,1.2);thud(o+q_,.35)
for i,m in enumerate((65,69,72)):put(M,vibe(m,1,4),o+12.0+i*.4,.08)
# who
o=I('who');room(o,o+10.85,.014);pad((53,57,60,64),o+.5,10.2,.12,1.5,.3)
for i in range(18):put(M,pluck([53,60,64,69,57,60,64,72][i%8],1.2,3.4),o+.4+i*.56,.12,.3*np.sin(i))
snip(o+10.85,.8);put(X,lp(noise(.7),200),o+10.9,.05)
# bus
o=I('bus');q=T(12.3);put(X,lp(np.tanh(2.5*np.sin(2*np.pi*46*q)+1.5*np.sin(2*np.pi*93*q)),300)*(.8+.2*np.sin(2*np.pi*8.5*q)),o,.12);put(X,bp(noise(12.3),100,700),o,.08)
for i in range(9):put(X,np.sin(2*np.pi*3400*T(.05))*hann(.05),o+.7+i*1.37,.02,.6)
bossa(o+.1,o+2.7,126,.6);dead(o+2.72,.5);reggae(o+5.6,o+9.6,92,.5,None,0);clar(57,.5,.12,o+3.4);clar(52,.6,.12,o+3.95)
q=T(2.6);put(M,np.sin(2*np.pi*np.cumsum(220*(1+.08*np.sin(2*np.pi*.8*q)))/SR)*hann(2.6),o+9.7,.14)
put(X,sweep(900,500,.5)*hann(.5),o+11.9,.06);q=T(.95);put(X,bp(noise(.95),1800,10000)*np.minimum(1,q/.02)*np.minimum(1,(.95-q)/.5),o+12.35,.5)
# wood
o=I('wood');wind(o,18.9,.05);[bird(o+q_,.05,p_) for q_,p_ in((1.0,.6),(3.2,-.5),(6.3,.5),(11.7,-.4),(14.9,.6))]
for i in range(7):put(X,bp(noise(.13),1200,6000)*hann(.13),o+.15+i*.39,.16)
for i in range(30):
    t=o+.3+i*.54
    if t<o+16.2:put(M,pluck([45,52,57,60,64,60][i%6] if i%12<6 else [41,48,53,57,60,57][i%6],1.6,2.6),t,.17,.3*np.sin(i))
for m,b_,d_ in((69,3.0,1.1),(72,4.1,.6),(71,4.7,.6),(69,5.3,1.4),(76,8.9,1.0),(74,9.9,.5),(72,10.4,1.4),(69,12.4,1.4)):clar(m,d_,.1,o+b_)
pad((53,57,60,64),o+3.0,13.2,.12,2.0,.2);put(X,bp(noise(.3),500,2500)*hann(.3),o+4.3,.06);put(X,bp(noise(.35),500,2800)*hann(.35),o+5.6,.07);put(X,bp(noise(.4),900,5000)*hann(.4),o+15.7,.12);dead(o+16.3,.4)
clar(45,.8,.16,o+18.1)
# end
o=I('end');reggae(o,o+4.0,96,.95);put(M,bass(45,.9),o+4.05,.6);[put(M,vibe(m,.9,3),o+4.05,.13) for m in(57,64,69,72)];powder(o+4.05,.5)
# babble: speech in bubbles, soft glassy notes for thoughts
PITCH={'W':235,'J':365,'P':190,'Q':115,'V':185,'X':330};PAN={'W':-.15,'J':.3,'P':-.4,'Q':.4,'V':.35,'X':-.4}
for s in SC:
    for l in s['lines']:
        if l[2]=='L':continue
        t=T0[s['id']]+l[0];th=len(l)>4;f=PITCH[l[2]];lo=1.6 if l[3].isupper() else 1;th or pop(t,.26);th and put(H,vibe(72,.8,5),t,.07)
        for i,c in enumerate(l[3]):
            if c.isalpha() and i%2==0:
                ff=f*2**(((ord(c)*7)%7-3)/12)
                if th:put(H,vibe(round(69+12*np.log2(ff*2/440)),.3,13),t+.08+i/26,.085,PAN[l[2]])
                else:tt=T(.055);put(X,lp(np.tanh(3*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2600)*hann(.055)[:len(tt)],t+.08+i/26,.17*lo,PAN[l[2]])
# the lamp
G=[l+[T0[s['id']],s['id']] for s in SC for l in s['lines'] if l[2]=='L'];dry=new();wet=new();ev=np.zeros(N+SR);duck_=np.ones(N)
for i,l in enumerate(G):
    a,sr=sf.read(f'v{i}.wav');a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean())/.15;t=l[4]+l[0]+.05
    put(dry,a,t,1);put(wet,a,t,.42);j=int(t*SR);ev[j:j+len(a)]=np.abs(a);duck_[max(0,j-4800):j+len(a)]=.5;print(l[3],round(len(a)/SR,2),'slot',round(l[1]-l[0],2))
duck_=np.convolve(duck_,np.ones(7200)/7200,'same')[:,None]
h=SR//30;json.dump([round(float(min(1,np.sqrt((ev[max(0,i*h-h//2):i*h+h]**2).mean())/.24)),2) for i in range(round(TOT*30))],open('env.json','w'))
vo=dry+.9*(verb(wet,.7)-wet)+.05*0;hv=verb(H,.45)
def quiet(a,z,k=0):   # kill reverb tails where the joke is silence
    i,j=int(a*SR),int(z*SR);n=min(2400,j-i);e=np.full(j-i,float(k));e[:n]=np.linspace(1,k,n);hv[i:j]*=e[:,None]
quiet(I('void')+11.2,I('void')+11.9,.1);quiet(I('void')+35.55,I('void')+37.7,.08)
for x in('eve','lamp','ganz','bus'):quiet(I(x),I(x)+.8)
bed=(M*.95+X+hv*.8)*duck_;b=vo*1.3+bed
fi=int(.3*SR);b[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(.6*SR);b[-fo:]*=np.linspace(1,0,fo)[:,None]
b=np.tanh(b*1.25);b*=.89/np.abs(b).max();sf.write('sound.wav',b,SR);print('total',TOT)
db=lambda q:round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1)
for s in SC:print(s['id'],round(T0[s['id']],1),'rms',db(b[int(T0[s['id']]*SR):int((T0[s['id']]+s['dur'])*SR)]))
for i,l in enumerate(G):
    q=slice(int((l[4]+l[0]+.05)*SR),int((l[4]+l[0]+.05)*SR)+int(len(sf.read(f'v{i}.wav')[0])*2));print('voice over bed',l[3],round(db(vo[q]*1.3)-db(bed[q]),1),'dB')
