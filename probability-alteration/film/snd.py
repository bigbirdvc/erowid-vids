"""Shared sound library: instruments, effects, and finish(), which adds the babble and the voice and writes sound.wav + env.json."""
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

# ---- added for the second batch of films ----
def cardhit(c,ms,b_=45):
    for i,m in enumerate(ms):put(M,vibe(m,.6,5),I(c)+.05+i*.13,.26)
    put(M,bass(b_,.6),I(c)+.6,.55)
def kick(t,g=.6,b=None):put(M,sweep(140,42,.24)*ex(.24,13),t,g,0,b)
def snare(t,g=.4,b=None):put(M,bp(noise(.16)*ex(.16,24),1100,7000)+.5*sweep(240,170,.16)*ex(.16,26),t,g,.1,b)
def hat(t,g=.12,b=None):put(M,bp(noise(.03)*ex(.03,130),6000,14000),t,g,-.3,b)
def saw(m,d,cut_=1800,k=3):q=T(d);p=2*np.pi*hz(m)*q;return lp(sum(np.sin(h*p)/h for h in range(1,12)),cut_)*ex(d,k)*np.minimum(1,(d-q)/.02)
def strum(ms,t,g=.12,d=1.2,up=0,b=None):
    for i,m in enumerate(ms[::-1] if up else ms):put(M,pluck(m,d,5)+.25*pluck(m+12,d,9),t+i*.014,g,-.2+.08*i,b)
def folk(a,b,bpm=104,g=1,ch=((48,55,60,64,67),(43,55,59,62,67),(45,57,60,64,69),(41,57,60,65,69)),mel=None,drums=0):  # strummed guitar + whistle
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        q=n%8;t=a+n*bt;c=ch[(n//8)%len(ch)]
        if q in(0,3,4,6,7):strum(c,t,(.11 if q in(0,4) else .07)*g,.7,q in(3,7),b)
        if q in(0,4):put(M,bass(c[0]-12+(7 if q==4 else 0) if c[0]>47 else c[0]+(7 if q==4 else 0),.4),t,.3*g,0,b)
        if drums and q in(2,6):snare(t,.16*g,b)
        if mel:
            m=mel[n%len(mel)]
            if m:whistle(m,bt*1.7,t,.075*g)
        n+=1
def whistle(m,d,t,g=.08,b=None):q=T(d);put(H if b is None else b,(np.sin(2*np.pi*np.cumsum(hz(m)*(1+.006*np.sin(2*np.pi*5.4*q)))/SR)+.03*lp(rg.normal(size=len(q)),6000))*np.minimum(1,q/.04)*np.minimum(1,(d-q)/.06),t,g,.2)
def tune(ms,t,bt,g=.12,f=None,pan=0):
    for i,m in enumerate(ms):
        if m:put(M,(f or vibe)(m,bt*2.2) if f is None else f(m),t+i*bt,g,pan)
def wub(a,b,bpm=140,g=.5,root=29):   # half-time wobble bass
    bt=60/bpm;n=0;R_=[2,3,4,6,2,8,3,1]
    while a+n*bt<b:
        t=a+n*bt;q=T(bt);r=R_[n%8];m=root+[0,0,3,0,0,-2,5,0][n%8];p=2*np.pi*hz(m)*q;x=np.tanh(3*(sum(np.sin(h*p)/h for h in range(1,16))));lf=.5-.5*np.cos(2*np.pi*r*q/bt)
        put(M,(lp(x,260)*.8+bp(x,250,900)*lf*1.4+bp(x,900,2600)*lf**2*1.1)*np.minimum(1,(bt-q)/.02),t,.36*g,0,b)
        if n%4==0:kick(t,1.0*g,b)
        if n%4==2:snare(t,.9*g,b)
        for h_ in(0,.5):hat(t+h_*bt,.2*g,b)
        n+=1
def trance(a,b,bpm=136,g=1,ch=((45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)),drums=1):
    bt=60/bpm/4;n=0
    while a+n*bt<b:
        t=a+n*bt;c=ch[(n//32)%len(ch)];q=n%4
        if drums and q==0:kick(t,.55*g,b)
        if q==2:hat(t,.16*g,b)
        if q:put(M,saw(c[0]-12 if c[0]>44 else c[0],bt*.95,500,6),t,.22*g,0,b)
        put(M,saw(c[1+[0,1,2,1,2,0,1,2][n%8]]+(12 if n%3 else 24),.22,2600,12),t,.085*g,.6*np.sin(n*.6),b);n+=1
def surf(a,b,bpm=164,g=1,root=45,drums=1):   # twangy beach guitar
    bt=60/bpm/2;n=0;L=[0,0,12,10,7,7,10,7,5,5,8,7,3,5,3,0]
    while a+n*bt<b:
        t=a+n*bt;q=n%8;m=root+12+L[(n//2)%16]+[0,0,0,0,5,5,7,0][(n//32)%8]
        x=pluck(m,.22,10)*(.7+.3*np.sin(2*np.pi*9*T(.22)));put(M,np.tanh(1.8*x),t,.16*g,.2,b);put(H,x,t,.04*g)
        if q in(0,3,4):put(M,bass(root-(0 if q else 0),.3),t,.34*g,0,b)
        if drums:
            if q in(0,3):kick(t,.4*g,b)
            if q in(2,6,7):snare(t,.26*g,b)
            hat(t,.09*g,b)
        n+=1
def chip(a,b,bpm=150,g=1,L=(69,0,72,0,76,72,69,0,67,0,71,0,74,71,67,0),bs=(45,45,43,43)):   # square-wave telly/game music
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        t=a+n*bt;sq=lambda m,d:np.sign(np.sin(2*np.pi*hz(m)*T(d)))*ex(d,7)
        if L[n%len(L)]:put(M,lp(sq(L[n%len(L)],.18),5000),t,.07*g,.2,b)
        put(M,lp(sq(bs[(n//8)%len(bs)]-(0 if n%2 else 12),.14),1200),t,.13*g,0,b)
        if n%4==0:kick(t,.35*g,b)
        if n%4==2:snare(t,.2*g,b)
        n+=1
def fanfare(t,g=.3,ms=((60,64,67),(60,64,67),(60,64,67),(65,69,72)),bt=.16):
    for i,c in enumerate(ms):
        d=bt*(5 if i==len(ms)-1 else .9)
        for m in c:put(H,saw(m,d,3000,1.2 if d>.5 else 3)*np.minimum(1,T(d)/.02),t+i*bt,g*.5)
def buzzer(t,d=.6,g=.3):q=T(d);put(X,lp(np.sign(np.sin(2*np.pi*98*q))+np.sign(np.sin(2*np.pi*104*q)),1600)*np.minimum(1,(d-q)/.03),t,g)
def applause(t,d=1.6,g=.12):put(X,bp(noise(d),900,5000)*(.6+.4*rg.random(int(SR*d)))*np.minimum(1,T(d)/.15)*np.minimum(1,(d-T(d))/.6),t,g)
def waves(a,d,g=.08):q=T(d);put(X,(lp(noise(d),900)*.7+bp(noise(d),900,5000)*.35)*(.3+.7*np.maximum(0,np.sin(2*np.pi*.17*q+.6))**1.5)*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.3),a,g)
def gulls(t,g=.05,pan=.5):
    for i in range(3):q=T(.2);put(X,lp(np.tanh(2*np.sin(2*np.pi*np.cumsum(1500-900*q/.2*(.4+.2*i))/SR)),4000)*hann(.2),t+i*.24,g,pan)
def car(t,g=.5,d=1.5,dr=1):q=T(d);u=(q-d/2)/(d/2);f=np.where(u<0,1.06,.92)*(95+10*np.sin(9*q));p=2*np.pi*np.cumsum(f)/SR;x=(lp(np.tanh(2*np.sin(p)+np.sin(2.02*p)),900)*.8+bp(noise(d),200,3500)*.9)*np.exp(-(u*2.6)**2);pn=.5+.48*u*dr;put(X,np.stack([x*(1-pn),x*pn],1)*1.5,t,g)
def horn(t,d=.5,g=.3,f=(392,494)):q=T(d);put(X,lp(sum(np.sign(np.sin(2*np.pi*k*q)) for k in f),2400)*np.minimum(1,q/.01)*np.minimum(1,(d-q)/.03),t,g)
def phone(t,g=.12,n=2):
    for i in range(n):put(X,(np.sin(2*np.pi*400*T(.4))+np.sin(2*np.pi*450*T(.4)))*np.minimum(1,(.4-T(.4))/.02),t+i*.6,g)
def dial(t,d,g=.05):put(X,np.sin(2*np.pi*350*T(d))+np.sin(2*np.pi*440*T(d)),t,g)
def wheel(a,d,g=.4,r0=22):
    t=a;r=r0
    while t<a+d:tick(t,g);u=(t-a)/d;t+=1/max(2.2,r0*(1-u)**1.4+1.5)
def crash(t,g=.8):thud(t,g);put(X,bp(noise(.7)*ex(.7,7),700,7000),t,g*.7);[tick(t+.05+rg.uniform(0,.5),g*.5) for _ in range(9)]
def riser(t,d,g=.25):put(X,sweep(120,1400,d)*(T(d)/d)**2,t,g*.5);suck(t,d,g)
def squelch(t,g=.4):put(X,bp(noise(.18),200,1800)*hann(.18),t,g);put(X,sweep(500,140,.14)*hann(.14),t+.03,g*.7)
def scribble(a,b,g=.2,r=.12):
    t=a
    while t<b:put(X,bp(noise(.09),1500,6000)*hann(.09),t,g*rg.uniform(.6,1),.2);t+=r*rg.uniform(.8,1.2)
def finish(VO,PITCH,PAN,quiets=(),duck=.5,wet_=.42,drive=1.25,vg=1.3):
    for s in SC:
        for l in s['lines']:
            if l[2]==VO:continue
            t=T0[s['id']]+l[0];th=len(l)>4 and l[4]==1;f=PITCH[l[2]];lo=1.6 if len(l)>4 and l[4]=='loud' else 1;th or pop(t,.26);th and put(H,vibe(72,.8,5),t,.07);pn=PAN.get(l[2],0)
            for i,c in enumerate(l[3]):
                if c.isalpha() and i%2==0:
                    ff=f*2**(((ord(c)*7)%7-3)/12)
                    if th:put(H,vibe(round(69+12*np.log2(ff*2/440)),.3,13),t+.08+i/26,.085,pn)
                    else:tt=T(.055);put(X,lp(np.tanh(3*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2600)*hann(.055)[:len(tt)],t+.08+i/26,.17*lo,pn)
    G=[l+[T0[s['id']]] for s in SC for l in s['lines'] if l[2]==VO];dry=new();wet=new();ev=np.zeros(N+SR);dk=np.ones(N);bad=0
    for i,l in enumerate(G):
        a,sr=sf.read(f'v{i}.wav');a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean())/.15;t=l[-1]+l[0]+.05
        put(dry,a,t,1);put(wet,a,t,wet_);j=int(t*SR);ev[j:j+len(a)]=np.abs(a);dk[max(0,j-4800):j+len(a)]=duck
        if len(a)/SR+.05>l[1]-l[0]:bad+=1;print('TOO LONG',l[3],round(len(a)/SR,2),'slot',round(l[1]-l[0],2))
    dk=np.convolve(dk,np.ones(7200)/7200,'same')[:,None];h=SR//30
    json.dump([round(float(min(1,np.sqrt((ev[max(0,i*h-h//2):i*h+h]**2).mean())/.24)),2) for i in range(round(TOT*30))],open('env.json','w'))
    vo=dry+.9*(verb(wet,.7)-wet);hv=verb(H,.45)
    for a,z in quiets:i,j=int(a*SR),int(z*SR);n=min(2400,j-i);e=np.zeros(j-i);e[:n]=np.linspace(1,0,n);hv[i:j]*=e[:,None]
    bed=(M*.95+X+hv*.8)*dk
    rm=lambda q:np.sqrt((q**2).mean())+1e-9
    # keep the voice at least 9 dB over the bed under every line
    for i,l in enumerate(G):
        j=int((l[-1]+l[0]+.05)*SR);n=int(len(sf.read(f'v{i}.wav')[0])*2);q=slice(j,j+n);d_=20*np.log10(rm(vo[q]*vg)/rm(bed[q]))
        if d_<9:e=np.ones(N);e[max(0,j-3000):j+n]=10**((d_-9)/20);bed*=np.convolve(e,np.ones(6000)/6000,'same')[:,None]
    b=vo*vg+bed;fi=int(.3*SR);b[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(.6*SR);b[-fo:]*=np.linspace(1,0,fo)[:,None]
    b=np.tanh(b*drive);b*=.89/np.abs(b).max();sf.write('sound.wav',b,SR);db=lambda q:round(20*np.log10(rm(q)),1)
    print('total',round(TOT,1),'%d:%02d'%(TOT//60,TOT%60),'voice lines',len(G),'too long',bad);print(' '.join(f"{s['id']}:{db(b[int(T0[s['id']]*SR):int((T0[s['id']]+s['dur'])*SR)])}" for s in SC))
SX={s['id']:s for s in SC}
def At(sc,x=0,d=0):return T0[sc]+(SX[sc]['m'][x] if isinstance(x,str) else SX[sc]['lines'][x][0])+d   # time of a named moment, or of line x
def Ze(sc,x,d=0):return T0[sc]+SX[sc]['lines'][x][1]+d
def End(sc):return T0[sc]+SX[sc]['dur']
