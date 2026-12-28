"""Builds sound.wav + env.json from scenes.json and the voice files. All music and effects are synthesised here."""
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
# bubbles: pop + a babble per letter
PITCH={'L':470,'I':235,'P':330,'K':620,'R':390}
for s in SC:
    for l in s['lines']:
        if l[2]=='G':continue
        t=T0[s['id']]+l[0];pop(t);f=PITCH[l[2]];n=0
        if l[3].startswith('PLEE'):
            put(X,np.tanh(3*sweep(520,760,1.5))*lp(np.ones(int(SR*1.5)),20)*(1+.5*np.sin(2*np.pi*9*T(1.5)))*.4,t+.05,.35,-.1,T0[s['id']]+s['dur']);continue
        for i,c in enumerate(l[3]):
            if c.isalpha() and i%2==0:
                ff=f*2**(((ord(c)*7)%7-3)/12);tt=T(.055)
                y=bone(12*np.log2(ff*1.6/440)+69)[:len(tt)] if l[2]=='K' else lp(np.tanh(3*np.sin(2*np.pi*ff*tt)+np.sin(4*np.pi*ff*tt)),2600)
                put(X,y*hann(.055)[:len(y)] if l[2]!='K' else y,t+.08+i/26,.2 if l[2]!='K' else .3,-.15 if l[2] in'LP' else .2)
# 1 four
o=T0['four'];groove(o+.12,o+9.5)
for n in range(1,6):step(o+n*np.pi/8.5,-.8+n*.1)
for i in range(4):put(X,np.sin(2*np.pi*1568*2**(i*3/12)*T(.5))*ex(.5,9),o+4.25+i*.06,.12)
for q in(5.5,7.1,8.85):whoosh(o+q)
gulp(o+9.52);tick(o+10.5);tick(o+11.1);cricket(o+15.7,o+16.6);put(X,sweep(900,1500,.07)*hann(.07),o+16.75,.35);ding(o+16.8,91,.1)
# 2 title
o=T0['title']
for i in range(9):put(M,bass([38,41,43,44,45,43,45,48,50][i],.3),o+.08+i*.09,.5);put(M,bp(noise(.06)*ex(.06,60),1500,7000),o+.08+i*.09,.3,(i-4)/6)
thud(o+.98,.8);psy(o+.9,2.25,.45);groove(o+.98,o+3.2,124,2,.9)
for c in('card1','card2','card3','card4'):lick(T0[c]+.02)
# 3 nothing
o=T0['nothing'];groove(o+.05,o+11.0,96,0,.75,.5);put(X,lp(noise(1.6),500)*hann(1.6),o+4.7,.5);put(X,lp(noise(1.6),700)*hann(1.6),o+6.0,.4)
whoosh(o+8.7);whoosh(o+10.75,.2);put(X,sweep(700,250,.45)*hann(.45),o+11.0,.2)
put(X,bp(noise(1.1)*ex(1.1,6),1500,9000),o+11.45,1.1)
for i in range(16):put(X,np.sin(2*np.pi*rg.uniform(2200,6500)*T(.25))*ex(.25,18),o+11.45+rg.uniform(0,.55),.14,rg.uniform(-.6,.3))
thud(o+11.45,.5);cricket(o+12.0,o+12.9)
put(X,sweep(180,420,.6)*hann(.6),o+16.6,.3)
for i,m in enumerate((74,78,81,86)):ding(o+17.15+i*.09,m,.12)
groove(o+18.5,o+21.3,96,0,.7,.5)
# 4 chess
o=T0['chess'];bt=60/132;w=[38,41,45,44,43,46,50,49]
for i in range(int(14.0/bt)):
    put(M,bass(w[i%8],.42),o+.05+i*bt,.4,0,o+14.05);put(M,bp(noise(.12)*ex(.12,28),4000,12000),o+.05+i*bt+(bt*.66 if i%2 else 0),.1,.3,o+14.05)
    if i%4==3:put(M,bone(74+[0,3,-2,5][i//4%4]),o+.05+i*bt+bt*.5,.16,-.4,o+14.05)
put(X,bone(84),o+1.1,.5);tick(o+1.1,.8)
for q in(2.2,8.0):put(X,sweep(300,1600,.5)*hann(.5),o+q,.22);[put(X,bone(76+rg.integers(-4,5)),o+q+k*.06,.2) for k in range(8)]
for n in range(3):step(o+4.0+n*.33,-.8)
put(H,choir((38,39,45),3.4,.3,.3),o+14.1,.5);put(X,bp(noise(2),200,900)*hann(2),o+14.1,.25)
whoosh(o+18.05,.3,.4);thud(o+18.12,.6);[put(X,bone(70+rg.integers(0,16)),o+18.2+rg.uniform(0,.8),.3,rg.uniform(-.6,.6)) for _ in range(16)]
put(X,sweep(1500,220,1.4),o+19.2,.2,0,o+20.6);put(X,bp(noise(1.4),300,3000)*(T(1.4)/1.4),o+19.2,.3)
# 5 god
o=T0['god'];put(X,sweep(900,300,.55)*.5,o,.35,0,o+.55);thud(o+.55);psy(o+.6,4.2,.42)
put(X,sweep(90,520,2.4)*(T(2.4)/2.4),o+4.8,.14);put(X,sweep(600,1000,.12)*hann(.12),o+4.78,.4);put(H,choir((50,57,62,66,69),2.8,2.2,.2),o+4.7,.75);thud(o+7.35,.8)
for a,ch in((7.4,(38,50,57,62,65)),(12.3,(36,48,55,60,63)),(17.6,(34,46,53,58,62)),(23.0,(33,45,52,57,61)),(27.9,(38,50,57,62,65))):put(H,choir(ch,5.6,.7,.7),o+a,.42)
put(X,sweep(600,120,.5)*hann(.5),o+6.3,.3)
a=o+31.2;bt=60/184/2
for i in range(int(6.0/bt)):
    put(M,bass([50,50,53,50,56,50,55,53][i%8]-12+(i//32)*1,.16),a+i*bt,.38,0,o+37.2)
    if i%2==0:put(M,sweep(140,50,.14)*ex(.14,20) if i%4==0 else bp(noise(.1)*ex(.1,40),1200,5000),a+i*bt,.45,0,o+37.2)
    if i%4==1:put(M,pluck([74,77,80,77][i//4%4],.2,16),a+i*bt,.2,.3,o+37.2)
    if i%2==1:step(a+i*bt,.8*np.sin(i*.2),.22)
for q in(32.35,34.15,35.55):put(X,sweep(200,1400,.3)*hann(.3),o+q,.3);thud(o+q,.35)
put(H,choir((38,50,57,62,65),5.2,.3,.02),o+37.7,.45);thud(o+39.7,1)
# 6 lamp: silence
o=T0['lamp'];put(X,(np.sin(2*np.pi*100*T(10))+.4*np.sin(2*np.pi*200*T(10))),o,.022);cricket(o+.4,o+1.8);cricket(o+4.65,o+5.0)
for n in range(5):step(o+8.95+n*.26,.3-n*.2,.3)
# 7 milk
o=T0['milk'];thud(o+.02,1);put(X,bp(noise(.3)*ex(.3,14),300,3000),o+.02,.9)
for i in range(30):
    t=o+1.9+i*.17
    if t<o+6.7:put(M,pluck([50,53,56,53,50,57,56,53][i%8],.16,22),t,.22,.3*(-1)**i)
for i,q in enumerate((2.65,3.5)):ding(o+q,86+i*3,.24);ding(o+q+.07,90+i*3,.18)
tt=T(.8);f=150+60*np.sin(np.pi*tt/.8);p=2*np.pi*np.cumsum(f)/SR;put(X,lp(sum(np.sin(h*p)/h for h in range(1,12)),900)*hann(.8),o+4.28,.7)
put(X,sweep(300,520,.5)*hann(.5)*.6,o+6.8,.2);put(H,choir((50,57,62,66,69,74),6.0,.6,.05),o+6.85,.85);[ding(o+7.0+i*.12,[74,78,81,86,90,93][i%6],.09) for i in range(18)]
for n in range(5):step(o+8.6+n*.3,-.4+n*.15,.25)
for q in(10.9,11.5,12.1):gulp(o+q,.75)
put(X,sweep(900,500,.18)*hann(.18),o+12.85,.25);put(X,np.sin(2*np.pi*60*T(7.4))+.3*np.sin(2*np.pi*180*T(7.4)),o+12.95,.03)
for n in range(3):step(o+14.65+n*.27,.7,.22)
groove(o+18.9,o+20.4,116,0,.9)
# 8 night, 9 sunday, 10 end
o=T0['night']
for i,m in enumerate((74,69,66,69,71,66,62,64,66,62,57)):put(H,pluck(m,.9,5),o+.1+i*.44,.15)
tick(o+5.0,1.2);cricket(o+5.3,o+6.9);put(X,sweep(500,350,.06)*hann(.06),o+6.0,.2)
o=T0['sunday']
for q in(.1,.5,1.9,2.7,3.3,3.9):
    for k in range(4):put(X,sweep(2600+k*250,3600-k*150,.06)*hann(.06),o+q+k*.075,.07,.5)
for i in range(9):
    for m in((62,66,69),(67,71,74))[i//4%2]:put(M,pluck(m,.35,10),o+.1+i*.26,.1,.2)
tick(o+3.0,.5);tick(o+3.6,.5);put(X,sweep(200,700,.2)*hann(.2),o+7.35,.4);put(X,bone(84),o+7.75,.4);put(X,bone(79),o+7.85,.3)
lick(o+8.75-.02);o=T0['end'];thud(o,.7);groove(o,o+3.45,120,0,1)
# god's voice: three stacked layers
G=[l+[T0[s['id']]] for s in SC for l in s['lines'] if l[2]=='G'];dry=new();env=np.zeros(N+SR);duck=np.ones(N)
for i,l in enumerate(G):
    a,sr=sf.read(f'g{i}_bm_george.wav');a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean())/.15;t=l[4]+l[0]+.05
    low=np.interp(np.arange(0,len(a),.98),np.arange(len(a)),a);sub=np.interp(np.arange(0,len(a),.8),np.arange(len(a)),a)
    put(dry,a,t,.95);put(dry,low,t+.012,.4,-.6);put(dry,sub,t,.25,.6);j=int(t*SR);env[j:j+len(a)]=np.abs(a);duck[max(0,j-4800):j+len(a)]=.4;print(l[3],round(len(a)/SR,2),'slot',round(l[1]-l[0],2))
duck=np.convolve(duck,np.ones(7200)/7200,'same')[:,None]
h=SR//30;json.dump([round(float(min(1,np.sqrt((env[max(0,i*h-h//2):i*h+h]**2).mean())/.24)),2) for i in range(round(TOT*30))],open('env.json','w'))
vo=verb(dry,.22);c=int((T0['lamp'])*SR);vo[c:]=0;hv=verb(H,.5);hv[c:c+int(5*SR)]=0
m=int((T0['milk']+12.92)*SR);hv[m:m+int(2.5*SR)]*=.02
b=vo*1.25+(M*.95+X+hv*.8)*duck;b=np.tanh(b*1.05);b*=.89/np.abs(b).max();sf.write('sound.wav',b,SR);sf.write('voice_only.wav',np.clip(vo,-1,1),SR)
for s in SC:
    q=b[int(T0[s['id']]*SR):int((T0[s['id']]+s['dur'])*SR)];print(s['id'],round(T0[s['id']],1),'rms',round(20*np.log10(np.sqrt((q**2).mean())),1))
