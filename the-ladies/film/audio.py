"""The Ladies: tea dance for several thousand cubes; a very large temple; one chair."""
from dmt import *
def tea(a,b,g=1,bpm=120,tr=0):   # polite foxtrot on glass and tuba
    bt=60/bpm/2;n=0;L=[76,79,83,81,79,76,74,76,72,76,79,78,76,74,71,74];B=[48,43,45,43,41,48,43,48]
    while a+n*bt<b:
        t=a+n*bt;q=n%4
        if q==0:tuba(B[(n//4)%8]-12+tr,.2,t,.34*g)
        if q==2:
            for m in(60,64,67):put(M,glass(m+tr,.2,14,1.2),t,.06*g,-.2,b)
            tick(t,.35*g)
        if n%2==0 or n%16 in(5,13):put(M,glass(L[(n//2)%16]+tr,.5,6,1.4),t,.12*g,.25,b)
        n+=1
def home(a,b,g=.4):reggae(a,b,74,g)
o=I('open');s=At('open','smoke');c=At('open','close');home(o+.2,s-.1,.38);inhale(s,1.1);exhale(s+1.1);takeoff(c-1.3,End('open')-c+1.25,60)
dtitle(I('title'),(.3,.85),60,'maj');tea(I('title')+1.5,End('title'),1,132)
o=I('grid');h=At('grid','hand');tea(o,h,.75,112);giggle(Ze('grid',1),Ze('grid',1)+.5,.05,560,.5);giggle(Ze('grid',5),Ze('grid',5)+.4,.05,600,-.5);put(X,lp(noise(.7),300)*hann(.7),h,.9);heaven(h+.4,At('grid',7)-h,60,'maj',.18);tea(At('grid',7),At('grid','wipe'),.6,112);creak(At('grid','wipe'),.9,.2);whoosh(At('grid','wipe'),.35,.95)
o=I('house');r=At('house','run');bossa(o,r,110,.6);surf(r,At('house',2,-.05),176,.8);[step(r+i*.24,0,.3) for i in range(9)];deadstop(At('house',2,-.05),.4);room(At('house',2),End('house'),.015)
o=I('chair');put(H,vibe(72,1.6,2.5),o+.1,.1);room(o,End('chair'),.02);x=T(End('chair')-o);put(M,(np.sin(2*np.pi*110*x)+np.sin(2*np.pi*116.5*x))*np.minimum(1,x/6)*.5,o,.09);creak(At('chair',3,1.6),.5,.12);l=At('chair','lean');creak(l+.1,1.4,.16);[put(X,bone(84+i%2),l+.2+i*.13,.12) for i in range(8)];tick(At('chair','shut'),.8)
o=I('temple');f=At('temple','flags');a=At('temple','arms');[thud(o+.3+i*.42,.5) for i in range(4)];pad((36,43,48,55),o,End('temple')-o,.3,1,1);put(H,choir((60,67,72,76),End('temple')-o-.3,1.5,1),o+.3,.16);[(whoosh(f+i*.14,.2,.4),put(H,glass(72+[0,2,4,7,9,12][i],2,2.4),f+i*.14+.3,.1)) for i in range(6)]
for i in range(20):
    t=a+i*.45
    if t<End('temple')-.4:put(M,sweep(110,48,.4)*ex(.4,8),t,.7);put(M,bp(noise(.1)*ex(.1,40),900,4000),t+.225,.22);tuba(36 if i%4 else 43,.3,t,.4)
q=T(3);put(H,sum(np.sin(2*np.pi*f_*q)*ex(3,.9) for f_ in(1320,1984,2637))/3,a+1.2,.13)
o=I('after');home(o+.4,At('after','her',-.1),.35);h=At('after','her');heaven(h,1.55,72,'maj',.3);shimmer(h,1.5,72,'maj',.09);home(At('after',3,-.2),At('after','blink'),.35);b=At('after','blink');tick(b+.5,.7);tick(b+1.1,.5);tick(b+1.3,.5);creak(b+.55,.3,.08)
tea(I('end')+.2,I('end')+4.4,.9,120)
finish('V',{'G':200,'J':290,'Q':110},{'G':-.25,'J':.2,'Q':.1},[])
