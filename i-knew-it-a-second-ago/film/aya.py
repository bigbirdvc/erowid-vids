"""ErowidAyahuascaDesign sound: leaf rattle, whistled song, nylon strings, night frogs. Same finish() as the other films."""
from mush import *
def rat(a,b,bpm=96,g=.09,pan=.25,bus=None):   # leaf rattle: swish-swish
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        d=bt*.92;q=T(d);put(X if bus is None else bus,bp(noise(d),2600,9500)*np.sin(np.pi*np.minimum(1,q/d))**(1.2 if n%2 else 2.2),a+n*bt,g*(1 if n%2==0 else .62),pan if n%2 else -pan);n+=1
PH=[(7,2),(5,1),(4,1),(5,2),(3,2),(4,1),(3,1),(2,2),(0,4),(3,1),(4,1),(5,2),(4,1),(3,1),(2,1),(1,1),(0,4)]
def whis(a,b,root=69,sc='min',bpm=96,g=.055,seed=0):   # a whistled tune that wanders round one phrase
    bt=60/bpm/2;t=a;i=seed
    while t<b-.3:
        k,l=PH[i%len(PH)];d=min(l*bt*1.02,b-t);k=max(0,k+(seed*2+i//len(PH))%3-1);whistle(note(root,sc,k),max(.12,d),t,g);t+=l*bt;i+=1
def song(a,b,root=57,sc='min',bpm=96,g=1,w=1,r=1,h=1,seed=0):   # whistle, rattle and a held hum
    if r:rat(a,b,bpm,.085*g*r)
    if w:whis(a+.2,b,root+12,sc,bpm,.055*g*w,seed)
    if h and b-a>1:hum((root-12,root-5,root,root+7),a,b-a,.13*g*h,.6,.5)
def nyl(m,d=1.1,k=5):return pluck(m,d,k)+.3*pluck(m+12,d,k*2)
def strings(a,b,bpm=100,root=57,sc='min',g=1,pat=0,ch=(0,0,3,-2),dr=1,rt=1,mel=0,seed=1):   # nylon guitar, soft drum, rattle
    bt=60/bpm/2;n=0;P=[(0,2,4,5,4,2,3,1),(0,4,2,5,3,5,4,2),(0,2,3,2,5,3,4,3)][pat%3];r=np.random.default_rng(seed);ml=[int(x) for x in r.integers(3,9,16)]
    while a+n*bt<b:
        t=a+n*bt+(.06*bt if n%2 else 0);q=n%8;c=ch[(n//8)%len(ch)]
        put(M,nyl(root+12+c+(note(0,sc,P[q]))),t,.12*g*(1.25 if q in(0,3,6) else 1),.35*np.sin(n))
        if q in(0,3,6):put(M,bass(root-12+c+(7 if q==6 else 0),.5),t,.34*g)
        if dr and q in(0,3,6):drum(t,.3*g*dr,86 if q else 72)
        if dr and q in(2,5):tapd(t,.13*g*dr)
        if mel and n%4==0 and (n//4)%4!=3 and t+bt*3.4<b:whistle(note(root+24+c,sc,ml[(n//4)%16]-3),bt*3.3,t,.05*g*mel)
        n+=1
    if rt:rat(a,b,bpm,.06*g*rt)
def frogs(a,b,g=.05,k=1.1,seed=2):
    r=np.random.default_rng(seed);t=a+.1
    while t<b-.3:
        f=float(r.choice([520,640,780,1150]));p=float(r.uniform(-.8,.8));u=float(r.uniform(.5,1))
        for i in range(int(r.integers(1,4))):q=T(.11);put(X,np.sin(2*np.pi*np.cumsum(f*(1+.25*q/.11))/SR)*(.6+.4*np.sign(np.sin(2*np.pi*70*q)))*hann(.11)[:len(q)],t+i*.16,g*u,p)
        t+=float(r.uniform(.3,1.4))*k
def night(a,b,g=1,seed=2):
    t=a
    while t<b-.1:
        for i in range(3):put(X,np.sin(2*np.pi*4300*T(.035))*hann(.035)[:len(T(.035))],t+i*.05,.022*g,.6)
        t+=.62
    frogs(a,b,.03*g,1.3,seed)
def blurgh(t,g=.3,n=1,f=150,pan=0):   # polite, off to one side
    for i in range(n):
        d=.5;q=T(d);p=2*np.pi*np.cumsum(f*(1.25-.7*q/d)*(1+.05*np.sin(2*np.pi*23*q)))/SR;put(X,bp(np.tanh(3*np.sin(p)+np.sin(2*p)),260,1700)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.2),t+i*.7,g,pan);put(X,bp(noise(.35)*ex(.35,9),300,2600),t+.34+i*.7,g*.8,pan);plop(t+.42+i*.7,g*.5,260)
def lights(t,g=.05,n=9,root=69,sc='maj',sp=.075):[put(H,kal(note(root+12,sc,i),1.8,3),t+i*sp,g,.6*np.sin(i*1.7)) for i in range(n)]
def vision(a,d,root=57,sc='dor',g=1,bpm=112,seed=0):   # the big moment: choir, running plucks, soft drum
    hum((root-12,root,root+7,root+12,root+16 if sc in('maj','lyd') else root+15),a,d,.22*g,.5,.7);bt=60/bpm/2;P=(0,2,4,6,7,6,4,2,1,3,5,7,8,7,5,3)
    for n in range(int((d-.4)/bt)):put(H,kal(note(root+12,sc,P[(n+seed)%16]),1.5,3.4),a+.1+n*bt,.05*g,.7*np.sin(n*.9))
    for n in range(int((d-.4)/bt/4)):drum(a+.1+n*bt*4,.3*g,60)
def slurp(t,g=.25):put(X,bp(noise(.42),500,3800)*np.sin(np.pi*T(.42)/.42)*(.6+.4*np.sin(2*np.pi*26*T(.42))),t,g);gulp(t+.42,g*2)
def atitle(o,times,root=57,sc='min',g=1):
    for i,x in enumerate(times):drum(o+x,.8*g,58);thud(o+x,.35*g);[put(H,nyl(note(root,sc,i*2+k),1.8,2.6),o+x+k*.03,.13*g,.15*k-.4) for k in(0,2,4,5)]
    rat(o+.1,o+3,104,.08*g)
def acard(c,root=57,sc='min'):
    for i,k in enumerate((0,3,4)):put(M,nyl(note(root,sc,k),.9,4),I(c)+.05+i*.15,.22)
    drum(I(c)+.55,.55,62);rat(I(c)+.1,I(c)+1.2,120,.08)
def aend(root=57,sc='min',bpm=104,**k):strings(I('end'),I('end')+4.6,bpm,root,sc,1,1,mel=1,**k);night(I('end'),End('end'),.7)
