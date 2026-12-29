"""You and You: a sunny finger-picked folk day with a small moon tune under it. At night the moon gets the tune to itself."""
from snd import *
MT=[(0,76,1.5),(1.5,74,.5),(2,72,1),(3,79,1),(4,81,2),(6,79,1),(7,76,1),(8,77,1.5),(9.5,76,.5),(10,74,1),(11,72,1),(12,74,3)]
CH=[((48,55,60,64,67),36),((45,57,60,64,69),33),((41,53,57,60,65),29),((43,55,59,62,67),31)]
def mel(a,b,bpm=88,g=1,oct=0,k=2.4):
    bt=60/bpm;c=0
    while a+c*16*bt<b:
        for q,m,d in MT:
            t=a+(c*16+q)*bt
            if t<b-.15:put(H,vibe(m+oct,1.8,k),t,.12*g,.2*np.sin(m));put(H,vibe(m+oct+12,1.2,4),t,.035*g,-.3)
        c+=1
def day(a,b,bpm=100,g=1,dr=1,tune_=1,tr=0):   # fingerpicking, brushes, bass
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        q=n%8;t=a+n*bt;c,bs=CH[(n//8)%4]
        put(M,pluck(c[[0,3,2,4,1,3,2,4][q]]+tr,.9,4.5),t,.2*g,-.25,b);put(M,pluck(c[[0,3,2,4,1,3,2,4][q]]+12+tr,.5,8),t,.04*g,.3,b)
        if q in(0,4):put(M,bass(bs+tr+(7 if q else 0),.5),t,.34*g,0,b);dr and kick(t,.18*g,b)
        if dr and q in(2,6):snare(t,.1*g,b)
        if dr:hat(t,.05*g,b)
        n+=1
    if tune_:mel(a,b,bpm,.9*g)
def moonp(a,b,g=1,ms=((48,55,64,71),(45,52,60,67),(41,48,57,64),(43,50,59,62))):
    i=0
    while a+i*3.2<b-.4:d=min(3.9,b-a-i*3.2);pad(ms[i%4],a+i*3.2,d,.17*g,.9,.7);put(H,choir(tuple(m+12 for m in ms[i%4]),d,.9,.6),a+i*3.2,.1*g);i+=1
def hum(a,b,g=1):   # the moon being looked at
    mel(a,b,66,.8*g,0,1.8)
o=I('open');mel(o+.1,At('open',1,-.2),76,.55);[bird(o+x,.04,.4) for x in(.5,2.6)];day(At('open',1,-.1),At('open','take'),92,.42,0,0);gulp(At('open','take',.45),.9);day(At('open','take',.6),End('open'),92,.4,0,0)
o=I('title');riser(o,.5,.12);thud(o+.5,.8);thud(o+1.4,.9);moonp(o,End('title')+.2,1);day(o+.5,End('title'),116,.9);[ding(o+1.4+i*.09,[84,88,91,96,100][i],.12) for i in range(5)];cardhit('c1',(72,76,79),36)
o=I('names');la=At('names','laugh');d=At('names','drop');[bird(o+x,.05,.5) for x in(.3,2.9)]
for q in(.0,1.9):thud(o+q+.05,.35)
for i in range(4):thud(At('names','kick')+i*1.25,.35)
day(o+.1,la-.1,100,.35,0,0);giggle(la,At('names',3,-.1),.14,260,.3);giggle(la+.1,At('names',3,-.1),.14,330,-.3);giggle(Ze('names',4,-.2),At('names',5,-.2),.12,330,-.3);day(la+.2,d-.1,108,.42)
for q in(.67,1.12):thud(d+q,1.2);put(X,lp(noise(.3)*ex(.3,14),400),d+q,.8)
day(At('names',7,-.2),At('names',11,-.3),100,.42,1,0);mel(At('names',11,-.2),End('names'),76,.6)
o=I('melon')
for i in range(12):t=o+.08+i*.165;squelch(t,.3);put(X,bp(noise(.05)*ex(.05,60),1500,6000),t,.35)
day(At('melon',0,-.1),At('melon','neigh'),104,.45);dead(At('melon','neigh'),.5);put(X,np.sin(2*np.pi*np.linspace(180,420,int(.5*SR)).cumsum()/SR)*hann(.5),At('melon','neigh',.05),.08);[plop(At('melon','neigh',x),.14,520) for x in(.8,2.9,3.3)]
clar(50,.3,.12,Ze('melon',4,.1));clar(46,.6,.13,Ze('melon',4,.4));bird(Ze('melon',5,.15),.05,-.5);day(At('melon',6,-.1),End('melon'),100,.42);cardhit('c2',(79,72,76),41)
o=I('ball');s1=At('ball','s1');s3=At('ball','s3');u=At('ball','out')
day(o+.1,s1-.15,100,.42)
def dash(a,d):   # silent-film dash
    for i in range(int(d/.09)):put(M,pluck([72,75,78,81,84,81,78,75][i%8],.16,18),a+i*.09,.16);i%2==0 and put(M,bass([36,43][(i//2)%2],.12),a+i*.09,.3)
    for i in range(int(d/.14)):step(a+i*.14,.6*np.sin(i),.3)
dash(s1-.05,1.4)
[tick(At('ball',2,-.1)+i*.55,.4) for i in range(6)];dash(s3-.05,1.4);day(At('ball',4,-.1),u,100,.4);creak(u+.05,.35,.14);[step(u+.1+i*.16,.4,.35) for i in range(7)];mel(At('ball',6,-.2),End('ball'),76,.6);room(u+1.2,End('ball'),.012)
o=I('walk');zw=Ze('walk',1,.05);day(o,zw,108,.55)
for i in range(int((At('walk',3)-o)/.38)):put(X,bp(noise(.12)*hann(.12),900,5000),o+.1+i*.38,.2,.3*(-1)**i)
for i in range(3):put(H,np.tanh(3*pluck([64,65,66][i],.3,10)),zw+.12+i*.27,.14);thud(zw+.1+i*.27,.5)
q=T(2.2);put(M,np.sin(2*np.pi*np.cumsum(170*(1+.2*np.sin(2*np.pi*3*q)))/SR)*hann(2.2),At('walk',3,-.1),.07);day(At('walk',4,-.1),At('walk','dog'),108,.42)
w=At('walk',5)
for i in range(3):
    x=T(.2);put(X,lp(np.tanh(4*np.sin(2*np.pi*np.cumsum(300*np.exp(-x*5)+110)/SR))*ex(.2,12)+.5*noise(.2)*ex(.2,18),1500),w+.05+i*.34,.4,.4)
[put(M,vibe(m,1.6,2.4),At('walk',6,-.1)+i*.4,.12) for i,m in enumerate((72,76,79,83,81))];plop(At('walk',7),.2,500);day(At('walk',8,-.1),End('walk'),108,.42)
o=I('beach');w=At('beach','wade');d=At('beach','dunk');b7=At('beach',7,-.35);waves(o,d-o+.4,.08);gulls(o+.4,.05,-.4);gulls(w+1,.05,.5);horn(o+.6,1.3,.05,(131,165))
day(o+.2,w-.1,92,.42,0);[plop(w+.2+i*.42,.16,300+40*(i%3)) for i in range(int((d-w)/.42))];day(w,d,92,.36,0,0)
crash(d+.1,.7);plop(d+.08,.6,240);n=b7-d-.45;put(X,lp(noise(n),420),d+.45,.22);wub(d+.5,b7,140,.3,29);put(H,choir((60,66,69,75,78),n,.1,.1),d+.45,.3);[put(H,vibe(int(rg.integers(72,96)),.7,5),d+.5+i*.09,.07,rg.uniform(-.8,.8)) for i in range(int(n/.09))]
dead(b7,.6);waves(b7,End('beach')-b7,.05);[plop(b7+.3+i*.31,.12,700+60*(i%4)) for i in range(7)]
o=I('moon');waves(o,End('moon')-o,.05);cricket(o,At('moon',3,-.4));moonp(o,At('moon',3,-.4),.45);l=At('moon',3,-.5);put(H,choir((64,67,71,76),2.2,.3,1.2),l,.22);moonp(l,End('moon'),.62);hum(l+1.2,At('moon',9,-1.2),.7);e=At('moon',9,.7);[put(H,vibe(m,3,1.4),e+i*.24,.12) for i,m in enumerate((72,76,79,84,88))]
o=I('pizza');put(H,vibe(76,1.2,3),o+.08,.3);put(H,vibe(72,1.6,2.6),o+.45,.3);cricket(o+.9,At('pizza',6,-.2));day(o+1,At('pizza',4,-.2),84,.3,0,0);clar(52,.4,.1,At('pizza',4,-.35));clar(48,.6,.1,Ze('pizza',4,-.1));plop(At('pizza',5,-.3),.25,420)
b=At('pizza',6);fanfare(b-.05,.18);applause(b,1.2,.05);z=Ze('pizza',6,.12);mel(z,End('pizza'),80,.7);moonp(z,End('pizza'),.5)
o=I('end');day(o,o+4.6,108,1.0);[ding(o+4.4+i*.08,[84,88,91,96][i],.1) for i in range(4)]
finish('V',{'S':330,'M':190,'N':240,'P':150,'D':110,'B':280},{'S':-.25,'M':.2,'N':.45,'P':.3,'D':.5,'B':0},[(b7,b7+.4)],wet_=.8)
