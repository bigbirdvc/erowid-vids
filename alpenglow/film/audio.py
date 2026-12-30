"""Alpenglow: orchard, blackness, then a funk band made of geology."""
from dmt import *
def sax(m,d,t,g=.2,bend=0):   # reedy, a bit pleased with itself
    q=T(d);p=2*np.pi*np.cumsum(hz(m)*(1-.045*np.exp(-q*16)+bend*q/d)*(1+.009*np.sin(2*np.pi*5.6*q)*np.minimum(1,q/.25)))/SR;x=sum(np.sin(h*p)*a for h,a in((1,.6),(2,1),(3,.8),(4,.55),(5,.35),(6,.22),(7,.12)));x=np.tanh(1.3*x)+.12*bp(rg.normal(size=len(q)),1200,5000);put(M,lp(x,3400)*np.minimum(1,q/.025)*np.minimum(1,(d-q)/.05),t,g,.3);put(H,lp(x,2600)*np.minimum(1,q/.04)*np.minimum(1,(d-q)/.05),t,g*.25)
BPM=114;B_=60/BPM
def funk(a,b,g=1,wah=1):
    bt=B_/4;n=0;L={0:40,3:40,4:52,7:50,8:47,10:50,11:52,14:45,15:47}
    while a+n*bt<b:
        q=n%16;t=a+n*bt+(bt*.12 if n%2 else 0);tr=[0,0,5,0][(n//16)%4]
        if q in L:put(M,bass(L[q]+tr,.17 if q%4 else .26),t,.5*g,0,b)
        if q in(0,6,10):kick(t,.6*g,b)
        if q in(4,12):snare(t,.5*g,b)
        hat(t,(.2 if q%4==2 else .1)*g,b)
        if wah and q in(2,3,6,9,10,13):
            for m in(64,68,71,74):put(M,bp(saw(m+tr,.1,5000,18),500+260*(q%5),2600),t,.07*g,-.35,b)
        if q in(0,10):
            for m in(56,62,66):put(M,vibe(m+tr,.3,10),t,.07*g,.35,b)
        n+=1
def outd(a,b):
    q=T(b-a);put(X,bp(noise(b-a),1800,7000)*(.4+.6*np.sin(2*np.pi*.15*q)**2)*np.minimum(1,q/.4),a,.022);t=a+.6
    while t<b-.5:bird(t,.03,rg.uniform(-.7,.7));t+=rg.uniform(1.4,3)
o=I('open');s=At('open','smoke');c=At('open','close');outd(o,c);folk(o+.2,s-.1,92,.38);inhale(s,1.1);cough(s+1.2,2,.3);d=End('open')-c+.35;q=T(d);put(X,bp(noise(d),200,1800)*(q/d)**2,c-.35,.35)
o=I('dark');k=At('dark','colour');x=T(k-o);put(M,(np.sin(2*np.pi*41*x)+.5*np.sin(2*np.pi*61.7*x))*np.minimum(1,x/1),o,.12);[heart(o+.6+i*1.5,.28) for i in range(6)];[put(H,vibe(76+i*3,2,2),k+.1+i*.15,.14) for i in range(5)];bloom(k+.1,64,'lyd',.16,3);heaven(k,End('dark')-k,64,'lyd',.26)
dtitle(I('title'),(.3,),52,'lyd',1.2);funk(I('title')+1.15,End('title'),.8)
o=I('again');outd(o,End('again'));folk(o+.3,End('again'),92,.32)
o=I('ridge');b=At('ridge','bee');r=At('ridge','orb');cricket(o,b);buzz(b,r+.5,.1);shimmer(r,End('ridge')-r,64,'dor',.09);chatter(r+.2,End('ridge')-.2,.05,560,.09);pad((40,47,52,56),r,End('ridge')-r+.2,.22,1.5,.1)
o=I('dance');g=At('dance','go');S_=At('dance','sax');[tick(At('dance',0,.12)+i*B_*.62,.8) for i in range(3)];funk(g-.0,End('dance')-.35,1)
R=[(71,.75),(74,.25),(76,1),(74,.25),(71,.25),(69,.5),(71,.5),(0,.5),(76,.25),(78,.25),(80,.5),(78,.25),(76,.25),(74,.5),(76,1.25),(0,.25),(83,.5),(81,.25),(80,.25),(78,.25),(76,.25),(74,.25),(71,.25),(76,1.6)]
n=np.ceil((S_-g)/B_);t=g+n*B_-.0
for m,l in R:
    if m and t+l*B_<End('dance')-.1:sax(m,l*B_*.96,t,.2)
    t+=l*B_
deadstop(End('dance')-.34,.6)
o=I('glow');E_=End('glow');heaven(o,E_-o,52,'lyd',.2);cricket(o+1,E_);snort(o+.7,.25,1);[put(H,vibe([64,68,71,75,76][i%5],2.4,1.6),o+.8+i*1.9,.09) for i in range(8)];[put(X,sweep(180,90,.08)*ex(.08,30),Ze('glow',3,.9)+i*.21+(.07 if i%2 else 0),.4,.6) for i in range(12)];w=Ze('glow',6,.05)
for i,(m,l) in enumerate(((71,.5),(74,.5),(76,1.6))):sax(m,l*.8,w+[0,.42,.84][i],.09)
funk(I('end')+.2,I('end')+4.4,.8)
finish('V',{'K':300,'A':140,'H':95},{'K':-.2,'A':.25,'H':.4},[])
