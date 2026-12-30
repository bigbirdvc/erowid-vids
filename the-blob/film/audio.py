"""The Blob: lonely synth lounge, and somebody who squelches."""
from dmt import *
def sq(t,g=.3,f=180,d=.28):q=T(d);p=2*np.pi*np.cumsum(f*(1+.8*np.sin(np.pi*q/d))*(1+.12*np.sin(2*np.pi*22*q)))/SR;put(X,(np.sin(p)+.35*np.sin(2*p)+.2*bp(rg.normal(size=len(q)),300,1800))*hann(d)[:len(q)],t,g,.25)
def lounge(a,b,g=1,bpm=98,tr=0):   # soft jam-band noodling
    bt=60/bpm/2;n=0;C=[(45,57,61,64,68),(50,57,62,66,69),(45,57,61,64,66),(52,56,59,64,68)];L=[76,78,81,85,83,81,78,76,73,76,78,81,80,78,76,73]
    while a+n*bt<b:
        t=a+n*bt;q=n%8;c=C[(n//8)%4]
        if q in(0,3,6):put(M,bass(c[0]-12+(7 if q==6 else 0)+tr,.4),t,.36*g,0,b)
        if q in(2,5):
            for m in c[1:]:put(M,vibe(m+tr,.6,6),t,.06*g,-.3,b)
        put(M,bp(noise(.05)*hann(.05),5000,12000),t,.07*g,.3,b)
        if q in(4,):put(M,bp(noise(.08)*ex(.08,45),1200,4500),t,.2*g,.1,b)
        if (n*7+n//5)%5 in(0,2):put(M,pluck(L[(n*3//2)%16]+tr,.7,5),t,.12*g,.25,b)
        n+=1
o=I('open');s=At('open','smoke');q_=At('open','squirm');e=At('open','eyes');lounge(o+.2,q_,.6);inhale(s,1.1);exhale(s+1.1);[creak(q_+.1+i*.33,.25,.09) for i in range(5)];hyper(q_,At('open',2,-.05),104,57,'dor',.4);deadstop(At('open',2,-.05),.35);[pop(e+[0,.15,.3,.45,.6,.7][i],.3) for i in range(6)];hyper(e+.2,End('open'),104,57,'dor',.45)
dtitle(I('title'),(.3,.85),57);sq(I('title')+1.5,.5,130,.5);lounge(I('title')+1.6,End('title'),.9)
o=I('river');water(o,End('river')-o,.1);lounge(o+.2,End('river'),.6);shimmer(o,End('river')-o,69,'maj',.045);b=At('river','blob');sq(b+.4,.3);sq(b+1.0,.35,140,.4)
for sc in('river','hall','bath','rug','dome','sleep'):
    for i,l in enumerate(x for x in SX[sc]['lines'] if x[2]=='V'):sq(I(sc)+l[0]-.2,.2,150+20*(i%3),.2)
o=I('hall');w=At('hall','walk');[(step(w+.05+i*.49,-.3+.1*i,.4),sq(w+.3+i*.49,.24,170+12*(i%2),.22)) for i in range(6)];room(o,End('hall'),.012);clar(57,.3,.12,w+.05);[clar([57,60,59,57,56,57][i],.4,.12,w+.05+i*.49) for i in range(6)];deadstop(w+3,.3)
o=I('bath');room(o,End('bath'),.02);[plop(o+.4+i*1.3,.14,900) for i in range(7)];m=At('bath','many');[pop(m+x_,.35) for x_ in(0,.12,.25,.35,.45,.5,.6,.7)]
o=I('rug');BT=1/.9/2;n=0
while o+.4+n*BT/2<End('rug')-.1:
    t=o+.4+n*BT/2;put(M,bass([45,52,45,52,50,57,52,40][n%8],.22),t,.42) if n%2==0 else strum((57,61,64),t,.09,.2)
    m=[69,73,76,73,74,71,69,0,69,73,76,81,80,76,73,0][n%16]
    if m:put(M,pluck(m+12,.3,10),t,.14,.25);put(M,bp(noise(.05)*ex(.05,60),2000,9000),t,.14,-.3)
    n+=1
o=I('dome');heaven(o,End('dome')-o,57,'lyd',.3);shimmer(o+.4,End('dome')-o-.8,57,'lyd',.07);bloom(o+.2,57,'lyd',.12,4)
o=I('sleep');cricket(o,End('sleep'));lounge(At('sleep',2,-.3),End('sleep'),.28,72);m=At('sleep','mole');[powder(m+i*.16,.25) for i in range(4)];snort(At('sleep',6,-.1),.12,1);[snort(At('sleep',6,1.2+i*1.3),.08,1) for i in range(2)]
lounge(I('end')+.2,I('end')+4.4,.8)
finish('V',{'D':190,'M':95},{'D':-.25,'M':.45},[])
