"""The Flip: a nursery, a welcome committee, and a circus for one second."""
from dmt import *
def happy(a,b,g=1,bpm=138,root=60):   # everybody is thrilled
    bt=60/bpm/2;n=0;C=[(0,4,7),(5,9,12),(7,11,14),(0,4,7),(9,12,16),(5,9,12),(7,11,14),(7,11,14)];L=[12,16,19,16,21,19,16,14,17,21,24,21,19,17,16,14]
    while a+n*bt<b:
        t=a+n*bt;q=n%4;c=C[(n//8)%8]
        if q==0:put(M,bass(root-24+c[0],.3),t,.42*g,0,b);kick(t,.45*g,b)
        if q==2:put(M,bass(root-17+c[0]%12,.24),t,.3*g,0,b);snare(t,.26*g,b)
        if q%2:
            for m in c:put(M,glass(root+m,.18,14,1.3),t,.07*g,-.3,b)
        hat(t,.1*g,b);put(M,glass(root+12+L[(n*3//2)%16],.4,7,1.5),t,.11*g,.3*np.sin(n),b)
        if n%32 in(28,29,30,31):put(M,snare(t+bt/2,.2*g,b) or np.zeros(1),t,0)
        n+=1
def mobile(a,b,g=.1):
    n=0;L=[72,76,79,84,83,79,77,74]
    while a+n*.42<b:put(H,vibe(L[n%8]+12,1.2,4),a+n*.42,g,.3*np.sin(n));n+=1
def cym(t,g=.4):put(X,bp(noise(1.6)*ex(1.6,3),3000,15000),t,g)
o=I('open');c=At('open','close');mobile(o+.2,c-.4);room(o,c,.01);[creak(At('open',1,-.3)+i*.4,.25,.07) for i in(0,1)];whoosh(At('open','mask'),.15,.5);tick(At('open','mask',.6),.5);[step(At('open',5,1.4)+i*.32,.3+.1*i,.3) for i in range(5)];takeoff(c-.8,End('open')-c+.75,60,'maj')
dtitle(I('title'),(.3,),60,'maj');whoosh(I('title')+.85,.3,.9);thud(I('title')+1.75,.8);cym(I('title')+1.75,.2);happy(I('title')+1.8,End('title'),.9)
o=I('hello');a=At('hello','all');bloom(o+.1,60,'maj',.14);[pop(a+i*.05,.16) for i in range(26)];happy(a+.1,End('hello')-.02,.85);kids(a,End('hello'),.03);chatter(a,End('hello'),.05,760,.05);cheer=T(2);put(X,bp(noise(2),700,3200)*hann(2),At('hello',1,-.1),.14);s=At('hello','song')
for i,(m,d) in enumerate(((67,.45),(69,.45),(72,.9),(71,.45),(69,.45),(72,.9))):put(H,choir((m,m+4,m-12),d+.3,.06,.2),s+sum((.45,.45,.9,.45,.45)[:i]),.3)
o=I('yard');[bird(o+.3+i*1.4,.05,.4*(-1)**i) for i in range(4)];x=T(1.6);put(X,lp(.5*np.sin(2*np.pi*np.cumsum(210*(1+.2*np.sin(np.pi*x/1.6)))/SR)+.3*rg.normal(size=len(x)),420)*hann(1.6),o+.05,.4,-.6);wind(o,End('yard')-o,.03)
o=I('poke');hyper(o,End('poke'),100,50,'dor',.45);shimmer(o,End('poke')-o,62,'dor',.05)
for i,q in((0,.42),(3,.42),(7,.55)):plop(At('poke',i,q),.5,340);put(X,sweep(300,900,.12)*hann(.12),At('poke',i,q),.25)
g_=At('poke','tug');[put(X,sweep(260,520,.16)*hann(.16),g_+.1+i*.39,.18) for i in range(5)]
o=I('bye');happy(o,At('bye',4,-.15),.5,112);deadstop(At('bye',4,-.15),.3);shimmer(At('bye',4),3,60,'maj',.06);heaven(At('bye',6,-.2),End('bye')-At('bye',6),60,'maj',.26);q=T(1.5);put(X,sweep(200,2400,1.5)*(q/1.5)**2*np.minimum(1,(1.5-q)/.03),End('bye')-1.5,.12)
o=I('flip');r=At('flip','run');j=At('flip','jump');l=At('flip','land');w=At('flip','two');h=At('flip','thud')
def roll(a,b):
    t=a
    while t<b:put(X,bp(noise(.05)*ex(.05,45),900,6000),t,.09+.16*(t-a)/(b-a),rg.uniform(-.2,.2));t+=.036
knock(o+.45,.8);[bird(o+.6+i*1.2,.04,-.4) for i in range(2)];[step(r+i*.235,-.6+.05*i,.4) for i in range(13)];roll(r+1.4,j);put(X,sweep(260,1000,1.5)*hann(1.5)*1,j+.1,.12);put(X,sweep(900,300,1.5)*hann(1.5),j+1.6,.1);heaven(j,3.2,67,'maj',.3);[whoosh(j+.4+i*.8,.2,.7) for i in range(3)];thud(l,.9);cym(l,.35)
for q_,ms in((0,(60,64,67,72)),(.2,(60,64,67,72)),(.4,(67,71,74,79)),(.62,(72,76,79,84))):[put(H,saw(m,.5,2600,4),l+.05+q_,.06,.2) for m in ms]
happy(l+1.3,w-1.6,.45);roll(w-1.4,w+.05);put(X,sweep(260,700,.8)*hann(.8),w+.1,.14);deadstop(h-.02,.3);thud(h,1.2);put(X,sweep(180,60,.5)*ex(.5,6),h,.7);quack(h+.5,.12,190);[bird(h+1.2+i*1.1,.05,.3) for i in range(3)]
happy(I('end')+.2,I('end')+4.4,.8)
finish('V',{'B':200,'F':150,'G':300,'I':620,'N':250},{'B':-.25,'F':.2,'G':.35,'I':.0,'N':.3},[])
