"""Builds sound.wav + env.json from scenes.json and the voice files. Everything but the piano's voice is synthesised here."""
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
D={s['id']:s['dur'] for s in SC}
PITCH={'W':430,'M':150,'C':330,'N':390,'J':255}
for s in SC:
    for l in s['lines']:
        if l[2]=='G':continue
        t=T0[s['id']]+l[0];pop(t,.26);f=PITCH[l[2]];big=1.5 if l[3].startswith('WHAT') else 1
        for i,c in enumerate(l[3]):
            if c.isalpha() and i%2==0:
                ff=f*2**(((ord(c)*7)%7-3)/12);tt=T(.055)
                put(X,lp(np.tanh(3*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2600)*hann(.055)[:len(tt)],t+.08+i/26,.17*big,{'W':0,'M':.3,'C':-.3,'N':-.25,'J':.2}[l[2]])
def toy(m,d=.9,k=6):   # toy piano: struck metal rod
    t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*5.42*t)*np.exp(-t*22))*np.exp(-t*k)+np.pad(bp(noise(.02),1500,6000)*.25,(0,len(t)-int(SR*.02)))
def pad(ms,a,d,g,att=1.0,rel=1.0,b=None):
    t=T(d);o=np.zeros((len(t),2))
    for i,m in enumerate(ms):
        for det,p in((-.07,.25),(.07,.75)):
            x=np.sin(2*np.pi*hz(m+det)*t+i)+.35*np.sin(4*np.pi*hz(m+det)*t)+.12*np.sin(6*np.pi*hz(m+det)*t);o[:,0]+=x*(1-p);o[:,1]+=x*p
    put(b if b is not None else M,o/len(ms)*(np.minimum(1,t/att)*np.minimum(1,(d-t)/rel))[:,None],a,g)
MOT=[74,81,78,76,83,79,78,74]   # the film's tune: yellow blue yellow...
CH=[(50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,57,61)]
def tune(a,b,bpm=84,g=.14,bs=.3,dr=.0,tr=0,bus=None,oct2=0):
    bt=60/bpm;n=0;bus=H if bus is None else bus
    while a+n*bt<b:
        t=a+n*bt;c=CH[(n//4)%4]
        if n%4==0:put(M,bass(c[0]-12+tr,min(1.4,bt*3)),t,bs,0,b)
        put(M,pluck(c[1+n%3]+tr,.7,6),t,g*.6,-.3,b);put(M,pluck(c[1+(n+1)%3]+tr,.5,8),t+bt/2,g*.4,.3,b)
        put(bus,toy(MOT[n%8]+tr),t,g,.15,b)
        if oct2 and n%2:put(bus,toy(MOT[(n+3)%8]+12+tr),t+bt/2,g*.5,-.4,b)
        if dr:
            if n%2==0:put(M,sweep(130,45,.2)*ex(.2,16),t,dr,0,b)
            else:put(M,bp(noise(.12)*ex(.12,32),1300,4500),t,dr*.8,.2,b)
            put(M,bp(noise(.03)*ex(.03,130),6000,14000),t+bt/2,dr*.35,-.3,b)
        n+=1
def room(a,b,g=.02):d=b-a;put(X,np.sin(2*np.pi*100*T(d))+.4*np.sin(2*np.pi*200*T(d)),a,g,0,b);put(X,lp(noise(d),350),a,g*1.5,0,b)
def wind(a,d,g):put(X,bp(noise(d),250,900)*(.6+.4*np.sin(2*np.pi*.23*T(d)))*np.minimum(1,T(d)/.6)*np.minimum(1,(d-T(d))/.4),a,g)
def ha(t,f,n,g,pan):
    for i in range(n):
        q=T(.13);ff=f*(1.12-.03*i)*np.exp(-q*1.5);x=np.tanh(2.5*np.sin(2*np.pi*np.cumsum(ff)/SR))+.5*np.sin(4*np.pi*np.cumsum(ff)/SR);put(X,(bp(x,500,1400)*1.4+lp(x,500)*.5+bp(noise(.13),900,3000)*.25)*hann(.13)[:len(q)],t+i*.17+rg.uniform(0,.02),g,pan)
def baa(t,g,f=330):q=T(.6);p=2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*11*q)))/SR;put(X,bp(sum(np.sin(h*p)/h for h in range(1,9)),500,2200)*hann(.6)[:len(q)]*(.7+.3*np.sin(2*np.pi*11*q)),t,g,.3)
# tab
o=T0['tab'];room(o,o+7.6);wind(o,7.6,.05);gulp(o+.58,1)
for q in(2.95,3.12):tick(o+q,.4)
pad((50,53),o+3.2,1.4,.09,.2,.05);put(X,sweep(500,1100,.07)*hann(.07),o+3.85,.3);put(X,sweep(1000,450,.07)*hann(.07),o+4.27,.3)
put(H,toy(74,1.6,3),o+6.45,.3);put(X,bp(noise(1.0),300,6000)*(T(1.0)/1.0)**2,o+6.6,.12)
# title
o=T0['title'];wind(o,3.3,.1)
for i,m in enumerate((74,78,81,83,86,83,86,90)):put(H,toy(m),o+.3+i*.08,.16,(i-4)/6)
pad((50,57,62,66,69),o+1.0,2.3,.26,.5,.15);put(M,bass(38,1.2),o+1.05,.5);put(H,choir((62,66,69,74),2.2,.7,.1),o+1.1,.4);thud(o+1.05,.5)
for i in range(12):ding(o+1.2+i*.16,[86,90,93,98,95,91][i%6],.05)
for c in('card1','card2'):
    for i,m in enumerate((62,66,69,74)if c=='card1' else(74,69,66,62)):put(M,toy(m),T0[c]+.05+i*.13,.3)
    put(M,bass(38,.5),T0[c]+.6,.5)
# sandwich: tiptoe bass
o=T0['sand'];bt=60/104
for i in range(int(13.0/bt)):
    put(M,bass([38,45,41,45,43,46,45,40][i%8],.3),o+i*bt,.36,0,o+13.0)
    if i%2:put(M,pluck([65,69,62,70][i//2%4],.2,18),o+i*bt,.14,-.3,o+13.0)
    if i%8==7:put(M,bone(77),o+(i+.5)*bt,.12,.4,o+13.0)
for q in(2.6,6.6,8.7,11.7,12.5):put(X,lp(noise(.1)*ex(.1,30),900),o+q+.2,.7);put(X,sweep(500,900,.2)*hann(.2),o+q-.2,.1)
put(X,(np.sin(2*np.pi*2100*T(.5))+.6*np.sin(2*np.pi*3400*T(.5)))*ex(.5,9),o+10.1,.14)
put(X,sweep(180,520,1.5)*hann(1.5),o+.1,.16);ha(o+13.1,330,8,.4,.3);thud(o+14.15,.8)
# moose
o=T0['moose'];room(o,o+8.2)
for i in range(34):
    t=i*.24
    if t<4.8 or 6.85<t<8.1:put(X,toy(MOT[i%8],.5,9),o+t,.13 if t>1.1 else .2,.3)
put(H,choir((50,57,62),6.2,2.5,.2),o+8.2,.35);pad((38,45,50,54,57),o+8.6,5.8,.3,2.5,.2)
for i in range(22):ding(o+9.3+i*.23,[74,81,78,86,83,90,88][i%7],.055)
# rug
o=T0['rug'];room(o,o+4.6);put(X,lp(noise(3.5),400)*hann(3.5),o+.8,.4);put(X,sweep(60,95,3.4)*hann(3.4),o+.9,.3)
tune(o+4.6,o+9.4,92,.13,.34,.12);wind(o+4.6,4.8,.07);baa(o+5.5,.4);baa(o+8.3,.25,250);put(X,bp(noise(4),3000,9000)*.5,o+5.2,.035)
pad((38,45,50,53,57),o+9.4,3.5,.3,.4,.05);pad((38,45,49),o+13.7,3.2,.2,.5,.3);put(X,bp(noise(3.4),2500,8000)*(rg.random(int(SR*3.4))>.9965)*6,o+9.5,.18)
for i in range(7):put(M,pluck([62,65,69,72,69,65,64][i],.8,5),o+9.5+i*.48,.18,-.3,o+12.9)
put(X,sweep(130,85,.7)*hann(.7)+.4*sweep(262,170,.7)*hann(.7),o+11.95,.35);tick(o+12.92,1.2);tick(o+13.0,.6);put(X,sweep(700,130,.8)*hann(.8),o+13.05,.2);put(X,lp(noise(.3)*ex(.3,12),1200),o+13.8,.5)
# piano
o=T0['piano'];room(o,o+2.4)
for i in range(8):put(X,toy([74,81,78,76][i%4],.5,9),o+i*.3,.2)
put(X,sweep(1600,180,.55)*hann(.55),o+1.95,.35)
tune(o+2.4,o+9.4,100,.075,.32,.12);tune(o+13.0,o+15.4,100,.075,.3,.12)
tune(o+17.7,o+20.2,120,.1,.36,.24,0,None,1)
pad((50,57,62,66),o+20.3,5.2,.24,.6,.6);pad((43,50,59,62,66),o+22.2,3.3,.2,.5,.5);[ding(o+22.4+i*.3,[78,81,86,90,88,83,81][i%7],.05) for i in range(9)]
tune(o+25.5,o+29.4,100,.075,.3,.12)
def bell_(t,m,g):put(H,toy(m,1.8,2.6),t,g);put(H,toy(m-12,1.8,2.6),t,g*.8);put(X,bass(m-36 if m>70 else m-24,.8),t,g*.9);thud(t,g*.7)
for q,k in((9.35,2),(9.9,1),(16.2,3),(16.75,5),(17.3,3),(17.75,4),(18.15,2),(18.55,4),(18.95,1),(19.35,3),(19.8,3)):
    bell_(o+q,{1:69,2:71,3:74,4:78,5:81}[k],.62 if q==9.9 else .36);put(X,sweep(280,760,.3)*hann(.3),o+q-.34,.12)
put(X,bp(noise(1.3),400,5000)*(T(1.3)/1.3)**2,o+29.4,.5);thud(o+30.7,1)
tune(o+30.7,o+33.5,150,.2,.5,.42,0,None,1);put(H,choir((50,57,62,66,69,74),2.8,.05,.02),o+30.7,.75)
for i in range(40):ding(o+30.7+i*.07,[86,90,93,95,98,102][int(rg.integers(6))],.06)
# door
o=T0['door'];room(o,o+9.4,.025)
for q in(.02,.92,1.82,2.72,3.62):put(X,toy(74,.6,8),o+q,.24)
put(X,bp(noise(1.6),300,6000)*(T(1.6)/1.6)**2,o+3.2,.12);tune(o+4.7,o+7.7,138,.14,.42,.32,0,None,1);put(H,choir((62,66,69),3.0,.3,.1),o+4.7,.4)
put(X,bp(noise(4.5),2000,9000)*(rg.random(int(SR*4.5))>.996)*5,o+4.7,.12)
# snow
o=T0['snow'];wind(o,5.2,.3)
for i in range(30):
    if i*.11<3.2:put(X,bp(noise(.02)*ex(.02,200),1800,5000),o+.2+i*.11,.09,.6)
s0=o+5.2;put(X,bp(noise(1.6),300,7000)*(T(1.6)/1.6)**2.5,o+3.6,.3);thud(s0,.8)
for i,c in enumerate(((50,57,62,66,69,74),(47,54,62,66,71,74))):put(H,choir(c,2.75,.35,.35),s0+i*2.6,.8);pad(tuple(m-12 for m in c[:3])+c,s0+i*2.6,2.75,.34,.2,.3)
for i,m in enumerate(MOT+[81,86,83,90]):put(H,toy(m,1.8,2.6),s0+.1+i*.42,.3,.4*(-1)**i)
for i in range(50):ding(s0+i*.105,int(rg.choice([86,90,93,95,98,102])),.045)
for b in range(9):put(X,lp(noise(.5)*ex(.5,8),900),s0+.35+b*.55,.35,rg.uniform(-.6,.6));put(X,bp(noise(.7)*ex(.7,5),3000,9000),s0+.42+b*.55,.09,rg.uniform(-.6,.6))
tune(o+10.4,o+18.1,84,.11,.3);wind(o+10.4,16.8,.06)
for i in range(3):
    for f,p in((470,0),(190,.3),(340,.5)):ha(o+18.4+i*.95+p*.2,f,5,.3,p-.1)
cricket(o+23.0,o+23.5);put(X,bp(noise(.3)*ex(.3,10),700,4000)*hann(.3),o+23.72,.6)
for i in range(3):
    for f,p in((470,0),(190,.3),(340,.5),(420,-.5),(270,-.3)):ha(o+24.1+i*1.0+abs(p)*.2,f,5,.22,p)
tune(o+24.2,o+27.2,112,.16,.4,.26,0,None,1);put(H,choir((50,57,62,66,69),3.0,.5,.05),o+24.2,.4)
# volume: a slow, grand, invented record. The knob is the joke.
o=T0['volume'];R=new();keep=M;M=R;bt=60/66
for i in range(5):
    c=[(38,57,62,65),(34,58,62,65),(41,57,60,65),(36,55,60,64),(38,57,62,65)][i];a=o+i*bt*2;pad(tuple(c[1:])+(c[1]+12,),a,bt*2+.3,.5,.1,.3);put(M,bass(c[0],1.7),a,.7);put(M,sweep(120,42,.3)*ex(.3,10),a,.9);put(M,bp(noise(.4)*ex(.4,9),1200,5000),a+bt,.55);put(M,bp(noise(.6)*ex(.6,6),5000,13000),a,.15)
    for k in range(4):put(M,np.tanh(2.2*pluck([74,77,81,79,82,81,77,74,72,76,79,77][(i*4+k)%12],.6,3.5)),a+k*bt/2,.3,.2)
M=keep;tm=np.arange(N)/SR-o;lv=np.interp(tm,[0,.01,1.78,1.88,3.42,3.55,5.96,6.05,8.96,9.0],[.0,.09,.09,1,1,.07,.07,1.05,1.05,0]);M+=R*lv[:,None]
for q in(1.75,3.42,5.95):tick(o+q,1);put(X,sweep(400,700,.12)*hann(.12),o+q,.15)
# barrel
o=T0['barrel'];room(o,o+11,.018);tune(o+.2,o+10.9,66,.075,.2)
pad((50,57,62,66,69,73),o+1.0,3.7,.2,.4,.2);[ding(o+1.1+i*.28,[93,90,86,88,83,81][i%6],.05) for i in range(13)]
put(X,sweep(300,900,.7)*hann(.7),o+5.4,.08)
# late: nearly nothing, then one note
o=T0['late'];room(o,o+17.2,.022);wind(o,17.2,.04)
for i in range(4):step(o+.1+i*.3,.6-i*.12,.25);step(o+11.8+i*.33,.2+i*.18,.25-i*.03)
for i,m in enumerate((62,66,69,74,71,66)):put(M,pluck(m-12,1.6,2.5),o+2.7+i*1.15,.1)
for q in(.4,1.9,12.6):put(X,bp(noise(.7),150,600)*hann(.7),o+q,.16,-.7)
put(H,toy(74,2.2,2),o+13.5,.34);put(H,toy(81,2.4,1.8),o+15.95,.22);pad((50,57,62,66),o+15.3,1.9,.13,.8,.5)
# end
o=T0['end']
for i,m in enumerate(MOT):put(H,toy(m,1.6,3),o+.1+i*.36,.2,.3*(-1)**i)
put(H,toy(86,2,2.2),o+3.0,.2);pad((38,50,57,62,66,69),o,4.4,.24,.3,1.2);put(M,bass(38,1.4),o+.05,.5)
# the piano's voice: small plastic speaker, plus a clean layer so it stays clear
G=[l+[T0[s['id']],s['id']] for s in SC for l in s['lines'] if l[2]=='G'];dry=new();env=np.zeros(N+SR);duck=np.ones(N)
for i,l in enumerate(G):
    a,sr=sf.read(f'v{i}.wav');a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean())/.15;t=l[4]+l[0]+.05;late=l[5]=='late'
    sp=np.tanh(bp(a,450,4200)*3)*.33;sp=np.round(sp*20)/20
    put(dry,a*.72+sp*.5,t,.95 if not late else .75)
    if not late:put(dry,np.interp(np.arange(0,len(a),.985),np.arange(len(a)),a),t+.014,.22,-.6);put(dry,np.interp(np.arange(0,len(a),1.012),np.arange(len(a)),a),t+.02,.22,.6)
    j=int(t*SR);env[j:j+len(a)]=np.abs(a);duck[max(0,j-4800):j+len(a)]=.45;print(l[3],round(len(a)/SR,2),'slot',round(l[1]-l[0],2))
duck=np.convolve(duck,np.ones(7200)/7200,'same')[:,None]
h=SR//30;json.dump([round(float(min(1,np.sqrt((env[max(0,i*h-h//2):i*h+h]**2).mean())/.24)),2) for i in range(round(TOT*30))],open('env.json','w'))
vo=verb(dry,.1);hv=verb(H,.45)
def dead(b,a,z):   # silence a reverb tail at a hard cut
    i,j=int(a*SR),int(z*SR);b[i:j]*=np.linspace(.0,.0,j-i)[:,None]
o=T0['door'];hv[int(o*SR):int((o+4.6)*SR)]=0
b=vo*1.3+(M*.95+X+hv*.8)*duck
fi=int(.3*SR);b[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(.6*SR);b[-fo:]*=np.linspace(1,0,fo)[:,None]
b=np.tanh(b*1.25);b*=.89/np.abs(b).max();sf.write('sound.wav',b,SR);print('total',TOT)
for s in SC:
    q=b[int(T0[s['id']]*SR):int((T0[s['id']]+s['dur'])*SR)];print(s['id'],round(T0[s['id']],1),'rms',round(20*np.log10(np.sqrt((q**2).mean())),1))
