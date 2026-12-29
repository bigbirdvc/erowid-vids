"""It Can Be Whatever I Want It to Be: dubstep, then a slow funk bass, then ink scratches, then every colour at once."""
from snd import *
def funk(a,b,bpm=78,g=1,lead=0,dr=1):
    bt=60/bpm/4;n=0;B_={0:33,3:45,4:33,6:36,7:38,10:33,11:43,12:45,14:40}
    while a+n*bt<b:
        q=n%16;t=a+n*bt+(bt*.16 if n%2 else 0);sh=[0,0,5,3][(n//16)%4]
        if q in B_:put(M,np.tanh(1.7*bass(B_[q]+sh,.34)),t,.36*g,0,b)
        if dr:
            if q in(0,7,10):kick(t,.4*g,b)
            if q in(4,12):snare(t,.24*g,b)
            if q%2==0:hat(t,.08*g,b)
        if q in(2,8,11):
            for m in(57,60,64,67):put(M,np.tanh(1.5*pluck(m+sh,.14,18)),t,.05*g,-.3,b)
        if lead and q in(4,9,14):put(M,vibe([69,72,74,76,72,67][(n//16*3+[4,9,14].index(q))%6]+sh,1,4),t,.08*g,.3,b)
        n+=1
o=I('open');mf=new()
b0=len(M);wub(o+.1,End('open'),140,.42);M[int(o*SR):int(End('open')*SR)]=np.stack([lp(M[int(o*SR):int(End('open')*SR),c],240) for c in(0,1)],1)*.7;put(X,lp(noise(14),400),o,.03);gulp(At('open','take',.78),.8);[tick(At('open',4)+.1+i*.07,.35) for i in range(4)]
o=I('title');scribble(o+.05,o+1.2,.6,.1);[thud(o+q_,.5) for q_ in(.2,.7,1.8)];thud(o+1.28,1);[ding(o+1.3+i*.05,[72,76,79,84,88,91][i],.1) for i in range(6)];funk(o+1.28,o+3.2,92,1);cardhit('c1',(69,72,76),33)
o=I('show');wb=At('show','wob');wub(o,At('show',0,-.05),140,1.1);wub(At('show',0,-.05),wb,140,.6);wub(wb,At('show',3,-.2),140,1.1,34);wub(At('show',3,-.2),End('show'),140,.34)
for i in range(20):put(X,bp(noise(.6),500,2600)*hann(.6),o+i*.95,.05,rg.uniform(-.8,.8))
o=I('car');d=SX['car']['dur'];q=T(d);put(X,lp(np.tanh(2*np.sin(2*np.pi*58*q)+np.sin(2*np.pi*117*q)),420),o,.1);put(X,bp(noise(d),200,1400),o,.05);a,b=At('car','out'),At('car',5,-.3);put(X,bp(noise(b-a),500,7000)*hann(b-a)**.3,a,.3);funk(o+.1,a,84,.4,1,0);[whoosh(o+.6+i*1.0,.05,.4) for i in range(14)]
for i in range(8):put(H,vibe([64,67,71,74,76,74,71,67][i],1.4,3),a+.3+i*.3,.11)
funk(b,End('car'),84,.4,1,0);cardhit('c2',(72,69,64),33)
# home: one note
o=I('home');room(o,End('home'),.012);n=At('home','bass')+.9;q=T(3.4);p=2*np.pi*hz(33)*q;put(M,np.tanh(2.2*(np.sin(p)+.6*np.sin(2*p)*ex(3.4,2)+.4*np.sin(3*p)*ex(3.4,3)))*ex(3.4,1.1),n,.62);put(H,np.sin(2*p)*ex(3.4,2),n,.25);w=At('home','wake');put(X,bp(noise(.4),800,4000)*hann(.4),w,.2);[put(H,vibe(m,1.6,2.6),w+.1+i*.08,.1) for i,m in enumerate((57,60,64,69))]
funk(At('home',1,-.2),At('home',6,-.3),76,.36,0,1);put(M,np.tanh(2*bass(33,1.4)),Ze('home',6,-.15),.55)
o=I('word');room(o,End('word'),.012)
for i in range(11):put(M,vibe([57,60,64,67,69,72,76,79,81,84,88][i],.6,6),At('word',0)+.2+i*.05,.16)
od=At('word','odd');tune([64,66,67,70,72,70,67,66,64,63,64,66,67,70,73,72],od,.3,.1);funk(od,At('word','look'),76,.3,0,0);l=At('word','look');put(X,sweep(900,200,.35)*hann(.35),l,.25);thud(l+.3,.5);put(H,sum(np.sin(2*np.pi*hz(m)*T(1.6)) for m in(52,53,58))*ex(1.6,2),l+.3,.1);funk(At('word',4),At('word',5,-.1),76,.3,0,0);clar(45,1.1,.18,At('word',5)+.2)
o=I('honey');q=T(1.1);put(X,bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(90+260*q/1.1)/SR))+.5*rg.normal(size=len(q)),200,1500)*hann(1.1),o+.45,.35);squelch(o+1.5,.4);funk(o+1.8,End('honey'),76,.5,1)
o=I('mirror');m_=At('mirror','mir');drip=lambda t:plop(t,.25,700);[drip(o+x) for x in(.3,3.7,9.1)];thud(m_,.8);put(H,(np.sin(2*np.pi*hz(66)*T(2.4))+np.sin(2*np.pi*hz(67)*T(2.4))+.6*np.sin(2*np.pi*hz(73)*T(2.4)))*ex(2.4,1.3),m_,.2)
for i in range(24):
    t=At('mirror',0,.2)+i*.42
    if t<At('mirror',4,-.3):put(M,pluck([45,52,46,53][i%4],.5,7),t,.14)
for i,m in enumerate((60,64,67,72,76,72,67,64,60)):put(M,vibe(m,1.6,2.6),At('mirror',4)+i*.4,.14)
pad((48,55,60,64),At('mirror',4),4.2,.14,.8,.6)
o=I('draw');funk(o+.1,At('draw','ink',-.1),76,.3,0,0);k=At('draw','ink');scribble(k,At('draw',1,-.25),.6,.11);put(M,np.tanh(1.6*bass(33,.5)),k,.4)
for i in range(16):put(M,pluck([57,64,69,72,76,72,69,64][i%8]+(3 if i>7 else 0),.6,6),k+i*.21,.13,.4*np.sin(i))
scribble(At('draw',2),Ze('draw',4),.16,.3);dead(At('draw',5,-.2),.5);wind(At('draw',5,-.2),End('draw')-At('draw',5,-.2),.02)
# dawn: silence, ink, then colour
o=I('dawn');s=At('dawn','sun');wind(o,s-o,.03);[bird(o+x,.05,p) for x,p in((.6,.5),(1.9,-.5))]
D_=End('dawn')-s;riser(s-.2,.9,.12)
for i,(ms,b_) in enumerate((((57,60,64,69),33),((57,60,65,69),29),((60,64,67,72),36),((62,67,71,74),31),((64,69,72,76,81),33))):
    t=s+i*1.15;pad(ms,t,min(1.7,End('dawn')-t),.32,.35,.45);put(M,bass(b_+12,1.0),t,.4);put(H,choir(ms,min(1.5,End('dawn')-t),.4,.4),t,.18)
    for j in range(8):put(H,vibe(ms[j%len(ms)]+12+(12 if j>4 else 0),1.2,3.4),t+j*.14,.075,.7*np.sin(j+i))
[ding(s+.6+i*.28,[93,96,88,100,91,98][i%6],.05) for i in range(16)];[bird(s+x,.06,p) for x,p in((1,.6),(2.4,-.6),(3.6,.3),(5.2,-.3))]
o=I('morning');[bird(o+x,.04,p) for x,p in((.5,.6),(3.2,-.5))];funk(o+.1,At('morning',3,-.7),84,.5,1);funk(At('morning',4),End('morning'),84,.45,0,0);put(M,np.tanh(2*bass(33,1.2)),Ze('morning',3,.02),.5)
o=I('end');funk(o,o+4.1,92,1,1);put(M,np.tanh(2*bass(33,.7)),o+4.12,.5)
finish('V',{'B':200,'N':330},{'B':.15,'N':-.3},[(At('draw',5,-.15),At('dawn','sun',-.3)),(I('honey'),I('honey')+.3)])
