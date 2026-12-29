"""Builds sound.wav + env.json from scenes.json and the voice files. Everything but the duck's voice is synthesised here."""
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
# open
o=I('open');rain(o,7.6,.06);room(o,o+7.6,.012);gulp(o+.58,1);buzz(o+1.0,o+4.9,.05)
for i,m in enumerate((65,69,72)):put(M,vibe(m,.5,7),o+3.05+i*.05,.0)
put(X,sweep(500,1100,.07)*hann(.07),o+5.27,.32);put(X,sweep(1000,450,.07)*hann(.07),o+5.98,.3);plop(o+6.25,.3,260);quack(o+6.6,.75,290);pad((53,57),o+4.9,1.2,.09,.2,.05)
# title
o=I('title');water(o,3.4,.2);
for i in range(13):put(H,vibe([65,69,72,77,76,79,81,84,81,84,86,88,89][i],1.6,3),o+.12+i*.06,.13,(i-6)/9);i%3==0 and plop(o+.45+i*.06,.18,300+i*20)
pad((53,57,60,64,69),o+.9,2.5,.3,.4,.15);put(M,bass(41,1.3),o+.95,.6);thud(o+.95,.35);line_(o+1.0,.3,.2,1);peeps(o+1.4,o+3.3,.06,.12);quack(o+2.7,.4,300,.3)
# lake
o=I('lake');water(o,23.6,.15);swing(o+.15,o+6.95,104,.62);deadstop(o+6.96);buzz(o,o+7.0,.035);plop(o+7.85,.55);peeps(o+8.0,o+9.4,.09,.3);peeps(o,o+6.5,.035,.5);buzz(o+9.6,o+15.6,.03)
wind(o+8.3,1.8,.04);swing(o+11.6,o+15.4,104,.45,1,0);pad((53,57,60,64),o+15.6,3.4,.17,.4,.6);line_(o+18.0,.42,.17,1)
swing(o+19.2,o+23.5,104,.55);peeps(o+18,o+21,.05,.3)
# walk
o=I('walk');swing(o,o+9.3,126,.8);buzz(o,o+12.2,.028)
for i in range(29):
    t=o+.1+i*.314
    if t<o+9.2:step(t,.3*(-1)**i,.22);step(t+.13,-.3*(-1)**i,.15)
for i,a in enumerate((1.75,4.83,7.9)):quack(o+a,.42,300-10*i,(.6,.5,.4)[i],1+i%2)
deadstop(o+9.32,.6);wind(o+9.3,3.1,.06);bird(o+10.0,.05);clar(60,.35,.12,o+11.75);clar(53,.5,.12,o+12.05)
for c,ms in(('card1',(65,69,72,75)),('card2',(72,69,65,63))):
    for i,m in enumerate(ms):put(M,vibe(m,.6,5),I(c)+.05+i*.13,.26)
    put(M,bass(41 if c=='card1' else 39,.6),I(c)+.6,.55)
# carpet
o=I('carpet');room(o,o+3,.02);buzz(o,o+14.4,.026);put(X,lp(noise(3.2),320)*hann(3.2),o+2.0,.6);water(o+3.0,11.6,.36);put(X,sweep(70,120,2.2)*hann(2.2),o+2.4,.3)
pad((50,53,57,60),o+2.6,5.0,.2,1.6,.4);pad((53,57,60,64),o+7.2,7.2,.18,.5,.3);line_(o+7.3,.5,.17,1);line_(o+11.4,.42,.14,1);peeps(o+7.4,o+14.4,.055,.3);quack(o+8.45,.3,300,-.3)
for i in range(18):put(M,pluck([57,60,64,69,64,60][i%6],.6,6),o+7.3+i*.4,.08,-.4)
# bath
o=I('bath');put(X,np.sin(2*np.pi*120*T(9.4))+.3*np.sin(2*np.pi*240*T(9.4)),o,.03);put(X,bp(noise(9.4),200,900),o,.04)
for q in(1.9,3.1,5.1,6.85):put(X,sweep(1500,900,.05)*hann(.05),o+q,.1,-.5)
for i,q in enumerate((0,.6,1.2)):put(M,bass([41,40,39][i],.3),o+.1+q,.0)
put(X,sweep(900,1700,.07)*hann(.07),o+8.65,.45,-.4);put(X,sweep(1000,1900,.06)*hann(.06),o+9.0,.3,-.4)
# sofa: thinking is quiet
o=I('sofa');room(o,o+16,.016)
for i in range(13):tick(o+.4+i*1.0,.12)
pad((53,57,60,67),o+.2,4.5,.1,.8,.8);pad((50,57,60,65),o+4.7,8.3,.09,.6,.2);put(X,bp(noise(.09)*hann(.09),1500,6000),o+4.35,.5);put(X,bp(noise(.07)*hann(.07),1500,6000),o+4.6,.3)
put(H,vibe(84,1,4),o+3.2,.08);thud(o+13.32,.7);put(X,lp(noise(.2)*ex(.2,18),1500),o+13.7,.6)
# arms
o=I('arms');room(o,o+6,.016);buzz(o,o+6.1,.026);put(H,sweep(hz(53),hz(65),2.3)*hann(2.3),o+.2,.16);pad((53,57,60,64,67),o+2.4,3.9,.17,1.0,.2)
put(X,bp(noise(1.2),500,7000)*hann(1.2),o+6.1,.5);put(H,sweep(220,1760,1.7)*hann(1.7),o+6.1,.3);[ding(o+6.4+i*.12,[77,81,84,88,89,93,96][i%7],.05) for i in range(16)]
# space
o=I('space');pad((29,41,48,55),o,13.2,.34,1.2,.15);pad((60,67,71,76),o+.5,12.6,.1,2,.15);buzz(o+.3,o+13.0,.022)
for i in range(15):put(H,vibe([65,67,69,72,74,76,77,79,81,84,86,88,89,91,93][i],1.8,2.6),o+2.85+i*.118,.13,(i-7)/8)
for i in range(9):ding(o+5.4+i*.85,[84,88,91,86,93][i%5],.035)
put(H,vibe(60,2,1.6),o+13.15,.1)
clar(53,1.4,.06,o+18.9)   # after the line, almost nothing
buzz(o+20.0,o+21.7,.014);[put(X,sweep(700,1900,.07)*hann(.07),o+21.8+i*.13,.22,(-.6,.6,-.3,.3)[i]) for i in range(4)]
put(X,bp(noise(2.3),400,8000)*(T(2.3)/2.3)**2.5,o+21.7,.4);pad((53,60,64,69),o+21.7,2.3,.2,1.6,.05)
B=o+24.0;thud(B,.8);bt=.5
for i,c in enumerate([(41,57,60,64,69,72),(38,57,60,65,69,74),(43,58,62,65,70,74),(36,58,60,64,67,72),(41,57,60,65,69,77)]):
    d=2.0 if i<4 else 3.0;put(H,choir(c[1:],d+.3,.15,.3),B+i*2.0,.6);pad(c[1:],B+i*2.0,d+.3,.24,.1,.3);put(M,bass(c[0],1.5),B+i*2.0,.55);put(M,bass(c[0]+7,.7),B+i*2.0+1,.35)
for i in range(22):
    t=B+i*bt;i%2 or put(M,sweep(120,45,.2)*ex(.2,16),t,.4);i%2 and put(M,bp(noise(.12)*ex(.12,30),1500,6000),t,.24,.2);put(M,bp(noise(.03)*ex(.03,130),6000,14000),t+.25,.12,-.3)
MEL=[65,69,72,None,77,76,77,79,77,76,72,None,74,72,70,69]
for i in range(22):
    m=MEL[i%16]
    if m:put(H,vibe(m+12,1.2,3.4),B+i*bt,.17,.3*(-1)**i);clar(m,.46,.12,B+i*bt)
for i in range(44):put(M,pluck([69,72,76,77,81,76][i%6],.3,12),B+i*.25,.09,.7*np.sin(i))
put(X,sweep(1900,160,.85)*hann(.85)**.5,o+35.0,.3);thud(o+35.95,1.3)
# film: a menu loop, heard through a small old telly
o=I('film');R=new();keep=M;M=R
for i in range(18):
    t=o+i*.6;[put(M,np.tanh(2*pluck(m,.5,5)),t,.2) for m in[(57,61,64),(59,62,66),(52,56,59),(57,61,64)][i//2%4]];put(M,bass([45,47,40,45][i//2%4],.4),t,.5);put(M,bp(noise(.09)*ex(.09,40),1200,5000),t+.3,.5)
    for k in range(3):put(M,np.tanh(3*np.sin(2*np.pi*hz([81,83,85,83,81,78,76,78,80][(i%3)*3+k])*T(.16))*hann(.16)),t+k*.2,.2)
M=keep;R=np.stack([bp(R[:,c],350,3800) for c in(0,1)],1);tm=np.arange(N)/SR-o;lv=np.interp(tm,[-.01,0,2.93,2.97,6.93,6.97,8.58,8.62,10.7,10.8],[0,.8,.8,.3,.3,.8,.8,.3,.3,0]);M+=R*lv[:,None]
for q in(3.2,5.6,9.2):put(X,bp(noise(.9),150,600)*hann(.9),o+q,.14,.5)
# step
o=I('step');[bird(o+q,.07,p) for q,p in((.2,.6),(1.6,-.5),(2.5,.4),(4.4,.7),(6.9,-.3),(8.6,.5))];wind(o,9,.03)
for i in range(17):put(M,pluck([53,60,64,69,57,60,65,72][i%8],1.0,4),o+.1+i*.52,.17,.3*np.sin(i))
put(M,vibe(77,1.2,3),o+6.75,.14)
# path
o=I('path');water(o,15.2,.12);[bird(o+q,.05,p) for q,p in((.6,.6),(4.6,-.5),(13.4,.4))];buzz(o+1.0,o+4.4,.055,.5)
for i in range(6):step(o+.1+i*.36,0,.16)
[put(X,sweep(700,300,.12)*hann(.12),o+4.05+i*.22,.28,-.3) for i in range(4)];[tick(o+4.15+i*.22,.3) for i in range(4)]
swing(o+4.9,o+8.0,112,.6);line_(o+5.0,.536,.2,1)
for a,b in((4.95,8.0),(12.75,15.1)):
    t=a
    while t<b:put(X,bp(noise(.03)*ex(.03,110),900,3500),o+t,.13,rg.uniform(-.6,0));t+=.12
pad((53,57,60,64),o+8.0,4.6,.14,.4,.5);peeps(o+7,o+14.5,.05,.4);swing(o+12.7,o+15.2,112,.75);line_(o+12.7,.536,.22,0);pad((41,53,57,60,65),o+12.7,2.5,.2,.3,.1)
# end
o=I('end');water(o,4.6,.12);pad((41,53,57,60,64,69),o,4.6,.26,.2,1.2);put(M,bass(41,1.6),o+.02,.6)
for i,m in enumerate(FOL):put(H,vibe(m,1.4,3.2),o+.1+i*.28,.18,.4*(-1)**i)
put(H,vibe(77,2,2),o+2.2,.2);put(H,vibe(81,2,2),o+2.2,.14);quack(o+3.1,.5,290)
# babble: speech in bubbles, soft glassy notes for thoughts
PITCH={'T':300,'R':165,'J':370};PAN={'T':-.05,'R':.25,'J':.1}
for s in SC:
    for l in s['lines']:
        if l[2]=='D':continue
        t=T0[s['id']]+l[0];th=len(l)>4;f=PITCH[l[2]];lo=1.6 if l[3]=='SORRY.' else 1;th or pop(t,.26);th and put(H,vibe(72,.8,5),t,.07)
        for i,c in enumerate(l[3]):
            if c.isalpha() and i%2==0:
                ff=f*2**(((ord(c)*7)%7-3)/12)
                if th:put(H,vibe(round(69+12*np.log2(ff*2/440)),.3,13),t+.08+i/26,.085,PAN[l[2]])
                else:tt=T(.055);put(X,lp(np.tanh(3*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2600)*hann(.055)[:len(tt)],t+.08+i/26,.17*lo,PAN[l[2]])
# the duck
G=[l+[T0[s['id']],s['id']] for s in SC for l in s['lines'] if l[2]=='D'];dry=new();wet=new();ev=np.zeros(N+SR);duck_=np.ones(N)
for i,l in enumerate(G):
    a,sr=sf.read(f'v{i}.wav');a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean())/.15;t=l[4]+l[0]+.05
    put(dry,a,t,1);l[5]=='space' and put(wet,a,t,.5);j=int(t*SR);ev[j:j+len(a)]=np.abs(a);duck_[max(0,j-4800):j+len(a)]=.16 if l[5]=='space' else .36;print(l[3],round(len(a)/SR,2),'slot',round(l[1]-l[0],2))
duck_=np.convolve(duck_,np.ones(7200)/7200,'same')[:,None]
h=SR//30;json.dump([round(float(min(1,np.sqrt((ev[max(0,i*h-h//2):i*h+h]**2).mean())/.24)),2) for i in range(round(TOT*30))],open('env.json','w'))
vo=dry+.9*(verb(wet,.7)-wet)+.05*0;hv=verb(H,.45)
def quiet(a,z,k=0):   # kill reverb tails where the joke is silence
    i,j=int(a*SR),int(z*SR);n=min(2400,j-i);e=np.full(j-i,float(k));e[:n]=np.linspace(1,k,n);hv[i:j]*=e[:,None]
quiet(I('space')+13.6,I('space')+16.1,.25);quiet(I('space')+35.9,I('card2'))
for x in('bath','film'):quiet(I(x),I(x)+1.5)
bed=(M*.95+X+hv*.8)*duck_;b=vo*1.3+bed
fi=int(.3*SR);b[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(.6*SR);b[-fo:]*=np.linspace(1,0,fo)[:,None]
b=np.tanh(b*1.25);b*=.89/np.abs(b).max();sf.write('sound.wav',b,SR);print('total',TOT)
db=lambda q:round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1)
for s in SC:print(s['id'],round(T0[s['id']],1),'rms',db(b[int(T0[s['id']]*SR):int((T0[s['id']]+s['dur'])*SR)]))
for i,l in enumerate(G):
    q=slice(int((l[4]+l[0]+.05)*SR),int((l[4]+l[0]+.05)*SR)+int(len(sf.read(f'v{i}.wav')[0])*2));print('voice over bed',l[3],round(db(vo[q]*1.3)-db(bed[q]),1),'dB')
