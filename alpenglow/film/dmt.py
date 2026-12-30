"""ErowidDMTDesign sound: a rising hum, a pop, then glass, clockwork and small voices. Same finish() as the other films."""
from snd import *
SCALES={'maj':(0,2,4,7,9),'lyd':(0,2,4,6,7,9,11),'min':(0,3,5,7,10),'whole':(0,2,4,6,8,10),'dor':(0,2,3,5,7,9,10),'har':(0,1,4,5,7,8,11)}
def note(root,sc,i):s=SCALES[sc];return root+12*(i//len(s))+s[i%len(s)]
def glass(m,d=1.4,k=3.2,b=2.2):   # FM bell
    q=T(d);f=hz(m);return np.sin(2*np.pi*f*q+b*np.sin(2*np.pi*f*3.5*q)*ex(d,k*2.4))*ex(d,k)*np.minimum(1,q/.002)
def carrier(a,d,g=.16,f0=48,f1=420):   # the hum before the door opens; stops dead
    q=T(d);u=q/d;f=f0*(f1/f0)**(u**1.6);p=2*np.pi*np.cumsum(f)/SR;am=.6+.4*np.sin(2*np.pi*np.cumsum(5+26*u)/SR);x=np.tanh(2.2*(np.sin(p)+.6*np.sin(2.01*p)+.4*np.sin(3.02*p)))*am+.35*bp(noise(d),1500,7000)*u
    put(X,x*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.02)*(.3+.7*u),a,g)
def popin(t,g=.5):put(X,sweep(220,1500,.07)*hann(.07),t,g);put(H,glass(96,1.6,2.6),t+.03,.1)
def bloom(t,root=57,sc='lyd',g=.13,d=3):
    for i,k in enumerate((0,2,4,6,7,9)):put(H,glass(note(root,sc,k),d,1.4,1.4),t+i*.045,g,.7*np.sin(i*1.9))
    pad((root-12,root,root+7,root+11),t,d+1,.2,.08,1.5)
def takeoff(a,d,root=57,sc='lyd',g=1):carrier(a,d,.15*g);popin(a+d,.5*g);bloom(a+d+.05,root,sc,.12*g)
PT=[(0,4,2,6,1,5,3,7),(0,2,4,7,9,7,4,2),(7,4,6,3,5,2,4,0),(0,7,2,9,4,11,6,8)]
def hyper(a,b,bpm=126,root=57,sc='lyd',g=1,pat=0,drums=1,ch=(0,0,-4,-2),b_=1):   # glass clockwork: bells in 16ths, clicks, round bass
    bt=60/bpm/4;n=0
    while a+n*bt<b:
        t=a+n*bt;q=n%16;c=ch[(n//32)%len(ch)]
        if q not in(3,11,14):put(M,glass(note(root+12,sc,PT[(pat+(n//16)%2)%4][n%8])+c,.34,9,1.6),t,.085*g*(1.25 if q%8==0 else 1),.75*np.sin(n*.9),b)
        if q%2==0:put(M,bp(noise(.02)*ex(.02,220),3500,9000),t,(.2 if q%4==2 else .1)*g*drums,.5*np.sin(n),b)
        if b_ and q in(0,6,10):put(M,bass(root-24+c+(7 if q==10 else 0),.32),t,.36*g*b_,0,b)
        if drums and q in(0,8):put(M,sweep(130,46,.2)*ex(.2,16),t,.4*g*drums,0,b)
        if drums and q in(4,12):put(M,bone(root+24+c),t,.12*g*drums,.4,b)
        n+=1
def shimmer(a,d,root=57,sc='lyd',g=.1):   # slow glass weather
    t=a;k=0
    while t<a+d-.3:put(H,glass(note(root+12,sc,int(rg.integers(0,10))),1.8,2.2,1.2),t,g*rg.uniform(.4,1),rg.uniform(-.8,.8));t+=rg.uniform(.12,.42);k+=1
def heaven(a,d,root=57,sc='lyd',g=.2):ms=[note(root,sc,k) for k in(0,2,4,6)];pad([root-12]+ms,a,d,g,min(1,d/3),min(1.2,d/3));put(H,choir(tuple(ms[1:]),d,min(1,d/3),min(.9,d/3)),a,g*.5)
def chatter(a,b,g=.05,f=620,k=.09):   # small voices, all at once
    t=a
    while t<b:
        q=T(.07);ff=f*2**(rg.integers(-6,9)/12);put(H,lp(np.sin(2*np.pi*ff*q*(1+.4*q/.07))+.4*np.sin(4*np.pi*ff*q),4000)*hann(.07)[:len(q)],t,g*rg.uniform(.4,1),rg.uniform(-.8,.8));t+=rg.uniform(.4,1.5)*k
def ratchet(t,n=8,sp=.06,g=.35,m=74):[(tick(t+i*sp,g),put(X,bone(m+i%3*2),t+i*sp,g*.25)) for i in range(n)]
def exhale(t,g=.16):put(X,bp(noise(1.1),500,3200)*hann(1.1),t,g)
def inhale(t,d=1.0,g=.1):put(X,bp(noise(d),900,5000)*(T(d)/d)**1.5*np.minimum(1,(d-T(d))/.04),t,g)
def cough(t,n=2,g=.4):[put(X,bp(noise(.16)*ex(.16,22),350,2600)+.5*sweep(260,150,.16)*ex(.16,22),t+i*.27,g) for i in range(n)]
def dtitle(o,times,root=57,sc='lyd',g=1):
    for i,x in enumerate(times):thud(o+x,.5*g);[put(H,glass(note(root,sc,i*2+k),2,2),o+x+k*.04,.15*g,.3*k-.5) for k in(0,2,4)];put(M,bass(root-24+[0,5,7][i%3],.7),o+x,.5)
def dcard(c,root=57,sc='lyd'):
    for i,k in enumerate((0,3,1,4)):put(M,glass(note(root+12,sc,k),.6,6),I(c)+.05+i*.11,.24,.4*(-1)**i)
    put(M,bass(root-24,.6),I(c)+.5,.5)
def night(a,b,g=.012):room(a,b,g)
