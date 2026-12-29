"""ErowidMushroomDesign sound: wood, skin and breath instead of synths. Same finish() as the LSD films."""
from snd import *
def kal(m,d=1.5,k=4):   # thumb piano
    q=T(d);f=hz(m);return(np.sin(2*np.pi*f*q)+.45*np.sin(2*np.pi*f*2.01*q)*ex(d,7)+.22*np.sin(2*np.pi*f*5.4*q)*ex(d,26))*ex(d,k)*np.minimum(1,q/.003)
def flute(m,d,t,g=.1,pan=.15,b=None):   # breathy wooden flute
    q=T(d);p=2*np.pi*np.cumsum(hz(m)*(1+.007*np.sin(2*np.pi*4.7*q)*np.minimum(1,q/.35)))/SR;x=np.sin(p)+.22*np.sin(2*p)+.1*np.sin(3*p)+.09*bp(rg.normal(size=len(q)),700,4200);put(H if b is None else b,x*np.minimum(1,q/.07)*np.minimum(1,(d-q)/.12),t,g,pan)
def drum(t,g=.5,f=92,pan=0,b=None):put(M,sweep(f*1.7,f,.3)*ex(.3,11)+.25*lp(noise(.3)*ex(.3,50),1800),t,g,pan,b)
def tapd(t,g=.25,pan=.3,b=None):put(M,sweep(360,240,.12)*ex(.12,30)+.3*bp(noise(.12)*ex(.12,60),900,4000),t,g,pan,b)
def shake(t,g=.08,b=None):put(M,bp(noise(.07)*hann(.07),4000,11000),t,g,-.35,b)
SCALES={'maj':(0,2,4,7,9),'min':(0,3,5,7,10),'lyd':(0,2,4,6,7,9,11),'dor':(0,2,3,5,7,9,10)}
def note(root,sc,i):s=SCALES[sc];return root+12*(i//len(s))+s[i%len(s)]
PATS=[(0,2,4,1,3,5,2,4),(0,3,1,4,2,5,3,6),(0,4,2,4,1,5,3,5),(4,2,0,3,1,2,4,5)]
def wood(a,b,bpm=92,root=57,sc='maj',g=1,pat=0,drums=1,mel=0,ch=(0,0,-3,-1),swing_=.08,seed=1):   # kalimba loop, bass, hand drum, optional flute
    bt=60/bpm/2;n=0;r=np.random.default_rng(seed);ml=[int(x) for x in r.integers(3,9,16)]
    while a+n*bt<b:
        t=a+n*bt+(swing_*bt if n%2 else 0);q=n%8;c=ch[(n//16)%len(ch)]
        put(M,kal(note(root+12,sc,PATS[pat][q]+(c if c>0 else 0))+(c if c<0 and sc=='maj' else 0)*0,1.1),t,.115*g*(1.2 if q==0 else 1),.45*np.sin(n*1.3),b)
        if q in(0,5):put(M,bass(note(root-24,sc,0)+{0:0,-3:-3,-1:-5,1:2,2:5,3:7}.get(c,0)+(7 if q==5 else 0),.55),t,.36*g,0,b)
        if drums:
            if q in(0,3,6):drum(t,.34*g*drums,92 if q else 78,0,b)
            if q in(2,5,7):tapd(t,.16*g*drums,.3,b)
            shake(t,(.09 if q%2 else .05)*g*drums,b)
        if mel and n%4==0 and (n//4)%4!=3 and t+bt*3.4<b:flute(note(root+12,sc,ml[(n//4)%16]),bt*3.6,t,.075*g*mel)
        n+=1
def hum(ms,a,d,g=.16,att=1.2,rel=1.0):pad(ms,a,d,g,min(att,d/3),min(rel,d/3));put(H,choir(tuple(ms[-3:]),d,min(1.2,d/3),min(.9,d/3)),a,g*.55)
def grow(t,g=.22,f=170):put(X,sweep(f,f*3.1,.34)*hann(.34),t,g);put(H,kal(76,.8,6),t+.26,g*.4)
def twinkle(t,n=6,root=69,sc='maj',g=.06,sp=.11):[put(H,kal(note(root+12,sc,i+(i%2)*2),1.2,5),t+i*sp,g,.6*np.sin(i*2)) for i in range(n)]
def mtitle(o,times,root=57,sc='maj',g=1):   # title hits and a small tune
    for i,x in enumerate(times):drum(o+x,.8*g,64);thud(o+x,.4*g);[put(H,kal(note(root+12,sc,i*2+k),1.6,3),o+x+k*.05,.15*g,.3*k-.3) for k in(0,2,4)]
def mcard(c,root=57,sc='maj'):
    for i,k in enumerate((0,2,4)):put(M,kal(note(root+12,sc,k),.9,5),I(c)+.05+i*.15,.3)
    drum(I(c)+.56,.6,70);grow(I(c)+.16,.1);grow(I(c)+.45,.08,220)
def leaves(a,d,g=.03):put(X,bp(noise(d),2200,8000)*(.35+.65*np.maximum(0,np.sin(2*np.pi*.19*T(d)+1))**2)*np.minimum(1,T(d)/.4)*np.minimum(1,(d-T(d))/.4),a,g)
def birds(a,b,g=.035,k=2.4):
    t=a+.4
    while t<b-.4:bird(t,g*rg.uniform(.5,1),rg.uniform(.1,.9));t+=k*rg.uniform(.6,1.7)
def laugh(a,b,f=300,g=.09,pan=0):giggle(a,b,g,f*1.5,pan)
def stream(a,d,g=.05):put(X,(bp(noise(d),350,2200)*(.6+.4*np.sin(2*np.pi*.7*T(d))))*np.minimum(1,T(d)/.3)*np.minimum(1,(d-T(d))/.3),a,g)
