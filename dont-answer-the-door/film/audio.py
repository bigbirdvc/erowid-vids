"""Builds sound.wav + env.json from scenes.json and the voice files. Everything but the door's voice is synthesised here."""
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
# open
o=I('open');[bird(o+q,.05,p) for q,p in((.1,.6),(2.2,-.4),(5.0,.5))];wind(o,7.3,.03);engine(o+4.15,1.9,.35);put(X,lp(noise(4.2),160),o,.12,-.4,o+4.2);gulp(o+5.85,1)
for i in range(16):put(M,pluck([53,60,64,69,57,60,65,69][i%8],.8,5),o+.1+i*.31,.13,.3*np.sin(i))
pop(o+4.35,.2)
# title
o=I('title')
for q in(.12,.32,.52):knock(o+q,1);thud(o+q,.3)
bell2(o+.95,.24);pad((53,57,60,64,69),o+.95,2.45,.28,.2,.1);put(M,bass(41,1.4),o+.95,.6)
creak(o+2.2,.9,.16)
for i in range(13):put(H,vibe([65,69,72,76,77,81,84,88,89,93,88,93,96][i],1.4,3),o+2.35+i*.055,.11,(i-6)/9)
# deck
o=I('deck');kids(o,o+12.6,.035);bossa(o+.05,o+8.05,112,.75);[bird(o+q,.045,p) for q,p in((1.5,-.6),(5.0,.6),(11.2,-.4))];put(X,bp(noise(2),2000,6000)*np.abs(np.sin(2*np.pi*4.5*T(2))),o+3.0,.045)
put(X,sweep(900,350,.5)*hann(.5),o+7.5,.06);put(X,sweep(240,90,.25)*ex(.25,14),o+8.07,1.1);put(X,np.sin(2*np.pi*520*T(.2))*ex(.2,25),o+8.07,.25);put(X,sweep(180,80,.15)*ex(.15,20),o+8.5,.5);put(X,sweep(180,80,.15)*ex(.15,20),o+8.85,.25)
whoosh(o+10.7,.25,.35);bossa(o+10.75,o+12.6,112,.6)
for i,m in enumerate((69,72,77)):put(M,vibe(m,.7,5),I('card1')+.05+i*.13,.26)
put(M,bass(41,.6),I('card1')+.6,.55)
# deck2
o=I('deck2');kids(o,o+4.0,.03);wind(o,4,.04);gulp(o+2.55,1);tick(o+3.4,.3)
for i in range(12):put(H,vibe([65,69,72,76,79,81,84,88][i%8]+(12 if i>7 else 0),1.8,2.4),o+4.05+i*.05,.13,(i-6)/8)
pad((41,53,57,60,64),o+4.05,10.5,.22,.4,.8);put(X,lp(noise(9.5),500)*(.5+.5*np.sin(1.9*T(9.5)+1.9*4.05))**2,o+4.1,.4);kids(o+4.2,o+13,.016)
for i in range(24):put(M,pluck([57,64,69,72,67,64][i%6],.9,4),o+4.3+i*.39,.1,.5*np.sin(i))
for q in(.6,1.0):put(X,bp(noise(.25),200,700)*hann(.25)*0,o+10+q,.1)
quietcat=o+10.45;put(H,vibe(84,1.5,2.5),o+10.6,.1);put(X,sweep(420,160,.75)*hann(.75),o+13.75,.12)
# shapes: a disco behind the eyelids (124 bpm, same as the hops)
o=I('shapes');pad((50,57,60,65),o,2.3,.18,.3,.3);groove(o+2.32,o+11.4,124,3,.62,.12);[put(H,vibe([77,81,84,88,84,81][i%6],.6,6),o+2.32+i*.242,.05,.6*np.sin(i)) for i in range(37)]
psy(o+7.4,4.0,.16);bell2(o+7.45,.1);whoosh(o+11.3,.2,.3)
for i in range(7):put(M,vibe([72,69,65,62,60,57,53][i],1.6,2.2),o+11.7+i*.5,.16,.2*np.sin(i));put(M,bass([41,41,38,38,34,34,29][i],.9),o+11.7+i*.5,.4)
for i in range(12):
    if i!=1:put(X,sweep(900-40*i,300,.07)*hann(.07),o+13.4+i*.13,.22,.6*np.sin(i))
put(X,sweep(500,120,.12)*hann(.12),o+15.1,.35)
# void
o=I('void');put(X,lp(noise(52),120),o,.09);ding(o+2.52,93,.12);put(H,sweep(220,880,1.3)*hann(1.3),o+3.4,.16);suck(o+3.4,1.3,.2);thud(o+4.7,.5)
pad((41,48,53,60),o+4.7,2.5,.24,.5,.25);put(H,choir((57,60,65,72),1.9,.7,.4),o+4.9,.35)
for q in(7.2,7.45,7.7):knock(o+q,1.1)
bell2(o+9.95,.0);creak(o+12.15,1.0,.2)
# the muzak is inside the door
R=new();keep=M;M=R;bossa(o+12.5,o+44.52,104,1.0);M=keep;tm=np.arange(N)/SR-o
near=np.stack([bp(R[:,c],220,3000) for c in(0,1)],1);lv=np.interp(tm,[12.4,13.2,30.5,37,37.5,44.5,44.53],[0,1.15,1.15,.7,.5,.5,0]);M+=near*lv[:,None]
put(X,sweep(300,900,.25)*hann(.25),o+24.6,.1);plop(o+26.05,.7,300);ding(o+26.3,96,.05)
put(H,choir((53,60,64,69,76),7.0,4.5,.6),o+31.0,.42);pad((41,53,60,64,69,76),o+31.0,7.0,.24,4.5,.6);[ding(o+34+i*.22,[84,88,91,93,96][i%5],.03) for i in range(14)]
giggle(o+37.6,o+39.1,.1);snort(o+38.05,.5);giggle(o+40.45,o+42,.045);snort(o+43.0,.12)
for i,m in enumerate((69,72,76,77,76,72)):put(H,vibe(m,1.8,2),o+37.7+i*.62,.11,.1)
dead(o+44.53,.35)   # and then nothing at all while it checks
pad((53,57,60,64,67),o+47.6,4.4,.22,.8,.3);bell2(o+49.15,.1);creak(o+51.2,.7,.08)
# back
o=I('back');put(X,sweep(140,1500,1.55)*(T(1.55)/1.55)**2,o,.28);suck(o,1.6,.6)
for i in range(16):put(H,vibe([53,57,60,65,69,72,77,81][i%8]+(12 if i>7 else 0),.8,5),o+.1+i*.09,.1,.6*np.sin(i*2))
q=T(1.0);x=bp(noise(1.0),700,3800)*(.4+.6*q)*np.minimum(1,q/.05)*np.minimum(1,(1-q)/.05);put(X,x,o+1.62,.75)
pad((41,53,57,60,64,69),o+2.7,4.5,.24,.6,.3);kids(o+2.7,o+7.2,.03);[bird(o+q_,.07,p) for q_,p in((2.8,.5),(3.6,-.5),(4.7,.6))];[put(M,pluck([57,64,69,72,76,72][i%6],.9,4),o+2.8+i*.36,.12,.4*np.sin(i)) for i in range(12)]
put(X,lp(noise(2.4),160)*(.5+.5*np.sign(np.sin(2*np.pi*24*T(2.4)))),o+2.8,.35);dead(o+7.25,.45);wind(o+7.2,2.8,.05)
# chat
o=I('chat');room(o,o+22.6,.014);clk=lambda t,p:put(X,bp(noise(.02)*ex(.02,220),1500,6500),t,.22,p)
for l in next(s for s in SC if s['id']=='chat')['lines']:
    if len(l)>4:continue
    p=-.5 if l[2]=='G' else .5
    for i in range(min(14,len(l[3]))):clk(o+l[0]-.05+i*.055+rg.uniform(0,.02),p)
    put(H,vibe(81 if l[2]=='G' else 77,.6,7),o+l[0],.08,p)
for i in range(5):clk(o+15.2+i*.09,-.5)
for i in range(7):clk(o+16.2+i*.06,-.5)   # and deletes it
for i,m in enumerate((65,69,72,76)):put(M,vibe(m,1.8,1.8),o+14.8+i*.28,.14)
pad((53,57,60,64),o+14.7,2.4,.1,.6,.6)
snort(o+19.5,.75,2);giggle(o+20.15,o+20.8,.12)
for i,m in enumerate((69,72,76,77)):put(H,vibe(m,1.8,2),o+20.1+i*.4,.13,-.2)
# den
o=I('den');keep=M;R=new();M=R
for i in range(48):
    t=o+i*.17;put(M,np.sign(np.sin(2*np.pi*hz([69,72,76,81,79,76,72,76,65,69,72,77,76,72,69,72][i%16])*T(.13)))*ex(.13,9),t,.16);i%4 or put(M,np.sign(np.sin(2*np.pi*hz([45,45,41,41][i//4%4])*T(.3)))*ex(.3,6),t,.22);i%4==2 and put(M,bp(noise(.05)*ex(.05,60),2000,9000),t,.3)
M=keep;cutt=np.clip((o+8.25-np.arange(N)/SR)*50,0,1);M+=np.stack([bp(R[:,c],300,4500) for c in(0,1)],1)*.55*cutt[:,None]
room(o,o+12,.018);[clk(o+.2+i*.21,.3*(-1)**i) for i in range(38)];[put(X,np.sign(np.sin(2*np.pi*q_*T(.14))),o+8.25+i*.14,.03) for i,q_ in enumerate((392,330,262,196))];tick(o+11.6,.5)
for i,m in enumerate((72,69,65)):put(M,vibe(m,.7,5),I('card2')+.05+i*.13,.26)
put(M,bass(41,.6),I('card2')+.6,.55)
# evening
o=I('eve');cricket(o,o+16.6);wind(o,16.6,.03);pad((53,57,60,64),o,7.4,.1,1,.4)
for i in range(14):put(M,pluck([53,60,64,69,57,60,65,72][i%8],1.0,4),o+.2+i*.5,.12,.3*np.sin(i))
suck(o+7.0,.8,.12);put(X,sweep(1600,300,.55)*hann(.55),o+7.7,.14)
for q_,g_ in((8.25,.8),(8.75,.45),(9.1,.22)):put(X,sweep(220,90,.2)*ex(.2,16),o+q_,g_);ding(o+q_,[89,93,96][int((q_-8.2)*2.2)],.09)
bell2(o+11.65,.07);whoosh(o+12.75,.35,.4)
for i in range(16):put(H,vibe([65,69,72,76,77,81,84,88][i%8]+(12 if i>7 else 0),1.8,2.4),o+12.75+i*.062,.14,(i-8)/9)
pad((41,53,57,60,65,69),o+12.75,3.85,.24,.3,.8);put(M,bass(41,1.4),o+12.75,.45);bird(o+13.9,.0)
# end
o=I('end');bossa(o,o+3.5,112,.85);bell2(o+3.5,.24);pad((53,57,60,65),o+3.4,1.2,.2,.1,.8);put(M,bass(41,1),o+3.5,.5)
# babble: speech in bubbles, soft glassy notes for thoughts
PITCH={'G':195,'M':350,'D':385,'B':270,'F':640,'S':520};PAN={'G':-.15,'M':-.2,'D':.35,'B':.25,'F':.45,'S':.3}
for s in SC:
    for l in s['lines']:
        if l[2]=='C':continue
        t=T0[s['id']]+l[0];th=len(l)>4;f=PITCH[l[2]];lo=1.6 if l[3].startswith('THIS IS') else 1;th or pop(t,.26);th and put(H,vibe(72,.8,5),t,.07)
        for i,c in enumerate(l[3]):
            if c.isalpha() and i%2==0:
                ff=f*2**(((ord(c)*7)%7-3)/12)
                if th:put(H,vibe(round(69+12*np.log2(ff*2/440)),.3,13),t+.08+i/26,.085,PAN[l[2]])
                else:tt=T(.055);put(X,lp(np.tanh(3*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2600)*hann(.055)[:len(tt)],t+.08+i/26,.17*lo,PAN[l[2]])
# the door
G=[l+[T0[s['id']],s['id']] for s in SC for l in s['lines'] if l[2]=='C'];dry=new();wet=new();ev=np.zeros(N+SR);duck_=np.ones(N)
for i,l in enumerate(G):
    a,sr=sf.read(f'v{i}.wav');a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean())/.15;t=l[4]+l[0]+.05
    put(dry,a,t,1);put(wet,a,t,.42);j=int(t*SR);ev[j:j+len(a)]=np.abs(a);duck_[max(0,j-4800):j+len(a)]=.5;print(l[3],round(len(a)/SR,2),'slot',round(l[1]-l[0],2))
duck_=np.convolve(duck_,np.ones(7200)/7200,'same')[:,None]
h=SR//30;json.dump([round(float(min(1,np.sqrt((ev[max(0,i*h-h//2):i*h+h]**2).mean())/.24)),2) for i in range(round(TOT*30))],open('env.json','w'))
vo=dry+.9*(verb(wet,.7)-wet)+.05*0;hv=verb(H,.45)
def quiet(a,z,k=0):   # kill reverb tails where the joke is silence
    i,j=int(a*SR),int(z*SR);n=min(2400,j-i);e=np.full(j-i,float(k));e[:n]=np.linspace(1,k,n);hv[i:j]*=e[:,None]
quiet(I('void')+44.55,I('void')+47.5,.05);quiet(I('void')+7.95,I('void')+12,.15)
for x in('back','chat','den'):quiet(I(x),I(x)+(.0 if x=='back' else 1.2)+.01)
bed=(M*.95+X+hv*.8)*duck_;b=vo*1.3+bed
fi=int(.3*SR);b[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(.6*SR);b[-fo:]*=np.linspace(1,0,fo)[:,None]
b=np.tanh(b*1.25);b*=.89/np.abs(b).max();sf.write('sound.wav',b,SR);print('total',TOT)
db=lambda q:round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1)
for s in SC:print(s['id'],round(T0[s['id']],1),'rms',db(b[int(T0[s['id']]*SR):int((T0[s['id']]+s['dur'])*SR)]))
for i,l in enumerate(G):
    q=slice(int((l[4]+l[0]+.05)*SR),int((l[4]+l[0]+.05)*SR)+int(len(sf.read(f'v{i}.wav')[0])*2));print('voice over bed',l[3],round(db(vo[q]*1.3)-db(bed[q]),1),'dB')
