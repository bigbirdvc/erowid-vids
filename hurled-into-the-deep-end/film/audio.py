"""Hurled Into the Deep End: a sleepy electric-piano lounge, honey, and one very large chord in E flat."""
from snd import *
def ep(m,d=1.2,k=3.2):q=T(d);f=hz(m);return(np.sin(2*np.pi*f*q+1.1*np.sin(2*np.pi*f*q)*ex(d,6))+.25*np.sin(2*np.pi*f*14*q)*ex(d,40))*ex(d,k)*(1+.18*np.sin(2*np.pi*4.5*q))
LCH=[(41,57,60,64,67),(46,56,60,62,67),(39,55,58,62,65),(36,56,58,64,68)]
def lounge(a,b,bpm=88,g=1,wob=0,mel=1,drums=1):
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        q=n%8;t=a+n*bt;c=LCH[(n//8)%4];d=wob*np.sin(n*.4)
        if q in(0,3):
            for m in c[1:]:put(M,ep(m+d,.9 if q else 1.4),t+.01*(m%3),.085*g,-.2,b)
        if q in(0,5,6):put(M,bass(c[0]+(0 if q<6 else 7)+d,.5),t,.36*g,0,b)
        if drums:
            if q==0:kick(t,.3*g,b)
            if q==4:snare(t,.16*g,b)
            hat(t+(bt*.2 if n%2 else 0),.07*g,b)
        if mel and q in(2,4,7):put(M,ep([72,75,79,77,74,72,70,67,72,70,68,67][(n//8*3+[2,4,7].index(q))%12]+d,.8,4),t,.075*g,.35,b)
        n+=1
o=I('open');lounge(o+.2,At('open','sip',-.1),88,.7);put(X,sweep(900,1500,.07)*hann(.07),o+1.1,.4);plop(o+1.15,.35,600);room(o,End('open'),.01)
for i in range(4):gulp(At('open','sip',.1+i*.06),.35)
lounge(At('open',4,-.1),End('open'),88,.6)
o=I('title');creak(o+.05,.35,.2);put(X,sweep(300,1200,.8)*hann(.8),o+.4,.3);t=o+1.3;put(X,sweep(260,60,.9)*ex(.9,4),t,.9);put(X,lp(noise(.8)*ex(.8,6),500),t,.7);[plop(t+.3+i*.16,.5,200+40*i) for i in range(4)]
thud(o+.5,.6);thud(o+1.7,.8);lounge(o+1.7,o+3.2,104,1);cardhit('c1',(67,70,74),39)
o=I('floor');lounge(o+.1,At('floor','c1',-.4),84,.6,.15);t=At('floor','c1');dead(t-.35,.4);squelch(t,.9);put(X,sweep(300,700,.3)*hann(.3),t,.25);clar(55,.5,.12,At('floor',7,-.45));lounge(At('floor',5),End('floor'),84,.5,.2)
o=I('review');lounge(o+.1,At('review',6,-.2),92,.6,.25);dead(At('review',6,-.15),.4);pad((39,46,53),At('review',6),4.6,.18,.6,.3)
def stars_(t,n,g=.13):
    pop(t,.3);[ding(t+.35+i*.12,[79,82,84,87,91][i],g) for i in range(n)]
stars_(At('review',2)+.7,5);stars_(At('review',5)+.2,4);pop(At('review',8)+.2,.3);clar(48,.9,.18,At('review',8)+.5)
o=I('fern');w=At('fern','wake');lounge(o+.1,w-.2,84,.4,.3,0);put(X,bp(noise(.5),1500,7000)*hann(.5),w+.1,.25);creak(w+.2,.5,.1);[put(M,pluck(m,1.4,3),w+.35+i*.1,.2) for i,m in enumerate((51,55,58,62))]
lounge(At('fern',1),At('fern',5,-.5),84,.3,.2,0);stars_(At('fern',2)+.3,5);squelch(At('fern',4,-.25),.4);dead(At('fern',5,-.4),.45);ding(At('fern',5)+.45,63,.2);ding(At('fern',5)+.57,60,.2);clar(43,1.0,.16,At('fern',5)+1.0)
o=I('time')
for i in range(int(SX['time']['dur']/.75)):tick(o+.2+i*.75,.45-.02*(i%2));put(H,vibe([63,67,70,74,72,70][i%6],2.2,1.6),o+.2+i*.75,.1,.5*np.sin(i))
pad((39,46,55,58,62),o,SX['time']['dur'],.16,1.5,.5)
o=I('honey');t=o+.35;put(X,sweep(240,50,1.1)*ex(1.1,3),t,.9);[plop(t+.4+i*.3,.35,160+30*(i%5)) for i in range(6)];d=SX['honey']['dur']
pad((27,39,46,55,62,65),o+.6,d-.6,.26,1.2,.4)
for i in range(int((d-1.5)/.6)):put(H,lp(ep([51,58,62,65,63,58][i%6],2,1.5),900),o+1.5+i*.6,.13,.5*np.sin(i*.8));i%3==0 and plop(o+1.6+i*.6,.16,130+20*(i%4))
b=At('honey',4)+1.7;creak(b-.15,.4,.12)
for i in range(11):step(b+.45+i*.16,.1+i*.06,.22);put(X,sweep(700+30*i,1000,.05)*hann(.05),b+.45+i*.16,.14,.4)
o=I('park');folk(o+.1,At('park','bike',-.1),112,.6,((51,55,58,63,67),(46,58,62,65,70),(48,55,60,63,67),(44,56,60,63,68)),[0,0,75,0,79,0,82,0,80,79,75,0,77,0,0,0]);[pop(o+(i*4.4/6),.35) for i in range(1,7)];[ding(o+i*4.4/6+.03,84+i*2,.08) for i in range(1,7)]
def bell_(t,g=.2):[put(X,(np.sin(2*np.pi*2300*T(.3))+.5*np.sin(2*np.pi*3700*T(.3)))*ex(.3,9)*(.6+.4*np.sign(np.sin(2*np.pi*28*T(.3)))),t+i*.35,g,.1) for i in(0,1)]
b=At('park','bike');bell_(b+.3);pad((63,67,70,75),b,2.3,.2,.4,.5);[tick(b+i*.05,.12) for i in range(40)];folk(At('park',3),At('park',5,-.1),112,.5,((51,55,58,63,67),(46,58,62,65,70)));dead(At('park',5,1.0),.5);n=At('park','normal');[tick(n+i*.06,.14) for i in range(28)];put(X,(np.sin(2*np.pi*2300*T(.35)))*ex(.35,9),n+.75,.12);cricket(n,n+1.8)
# the record: one chord, slowly
o=I('music');room(o,At('music','needle'),.01);n=At('music','needle');s=At('music','swell');e=At('music',1,-.35)
put(X,bp(noise(.12),300,3000)*ex(.12,20),n+.65,.7);[tick(n+.8+rg.uniform(0,e-n-.8),.13) for _ in range(50)];put(X,bp(noise(e-n-.7),1500,7000),n+.7,.012)
L_=e-s;q=T(L_)
for m,g_,a in((27,.5,.3),(34,.32,1.6),(39,.28,2.4)):p=2*np.pi*hz(m)*q;put(M,np.tanh(1.3*(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,np.maximum(0,q/a))*np.minimum(1,(L_-q)/.5),s,g_*.55)
def hn(m,t,d,g):
    if t<e-.2:
        d=min(d,e-t);z=T(d);p=2*np.pi*np.cumsum(hz(m)*(1+.003*np.sin(2*np.pi*5*z)))/SR;put(H,lp(np.sin(p)+.5*np.sin(2*p)+.28*np.sin(3*p)+.12*np.sin(4*p),1500)*np.minimum(1,z/.12)*np.minimum(1,(d-z)/.25),t,g,rg.uniform(-.6,.6))
ARP=[39,46,51,55,58,63,67,70]
for v in range(6):
    for i,m in enumerate(ARP):hn(m+(12 if v>3 else 0),s+.5+v*1.15+i*(.46-.04*v),1.3,.12+.02*v)
for i in range(int((L_-3)/.11)):put(H,ep([63,67,70,75,79,82,87,82,79,75,70,67][i%12],.7,4),s+3+i*.11,.02+.05*(i*.11/(L_-3)),.8*np.sin(i*.25))
pad((63,67,70,75,79),s+4,L_-4,.25,3,.4,H);put(H,choir((63,67,70,75),L_-5,2.5,.4),s+5,.35);cut(e,e+.02)
for i in range(6):put(M,ep([63,67,70,74,70,67][i],1.4),At('music',1)+i*.75,.09)
o=I('postcard');[put(M,ep([63,70,67,75,72,67,65,70][i%8],1.5,2.4),o+.2+i*.62,.12,.3*np.sin(i)) for i in range(16)];pad((51,58,63),o,10.2,.1,1,.5);w=At('postcard',2,-.3);waves(w,2.0,.08);gulls(w+.2,.04);z=Ze('postcard',3,.15);waves(z,1.3,.09);ding(z+.2,87,.12);ding(z+.34,91,.12);cardhit('c2',(63,67,70),39)
o=I('pasta');room(o,End('pasta'),.012);lounge(o+.1,At('pasta','fork',-.05),84,.45);tick(At('pasta','fork',.6),.5);[put(X,bp(noise(.08),500,2500)*hann(.08),At('pasta','fork',.95+i*.2),.18) for i in range(5)]
cricket(At('pasta',1),At('pasta',2));dead(At('pasta',2,-.1),.35);[put(M,ep(m,1.8,2),At('pasta',5)+i*.5,.12) for i,m in enumerate((63,67,70))]
lounge(At('pasta','fern2'),At('pasta',8,-.25),84,.4,0,0);ding(At('pasta',8)+.5,75,.15);ding(At('pasta',8)+.62,79,.15);ding(At('pasta',8)+.74,82,.2)
o=I('end');lounge(o,o+4.1,92,1)
finish('V',{'K':285,'S':215,'C':135,'H':360},{'K':-.1,'S':-.35,'C':.2,'H':.35},[(At('pasta',2,-.1),At('pasta',3)),(At('park','normal',-.3),End('park'))])
