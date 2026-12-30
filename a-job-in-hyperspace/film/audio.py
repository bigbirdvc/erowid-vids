"""A Job in Hyperspace: office waltz on wood and glass, and one small song."""
from dmt import *
def clerkly(a,b,bpm=108,g=1,root=50):   # wooden waltz
    bt=60/bpm/2;n=0;L=[0,4,7,4,2,5,9,5,0,4,7,12,11,7,5,2]
    while a+n*bt<b:
        t=a+n*bt;q=n%6;put(M,bone(root+24+L[(n*5//2)%16]),t,.13*g,.5*np.sin(n),b)
        if q==0:tuba(root-12+[0,5,7,0][(n//6)%4],.28,t,.3*g)
        if q in(2,4):tick(t,.35*g);put(M,pluck(root+12+[4,7][q//4],.2,16),t,.12*g,.2,b)
        n+=1
def home(a,b,g=.5):swing(a,b,92,g,1,1,-2)
o=I('open');c=At('open','close');home(o+.2,c-.8);inhale(c-.7,.9);takeoff(c+.2,End('open')-c-.2,50)
dtitle(I('title'),(.3,.85),50);clerkly(I('title')+1.5,End('title'),120,1,50)
o=I('wait');clerkly(o,At('wait','num'),104,.7,50);s=At('wait','swap');creak(s,.5,.1);plop(s+.15,.3,300);whoosh(s+.3,.15,.7);knock(s+1.2,.5);n=At('wait','num');ratchet(n-.05,7,.05,.35);shimmer(n+.2,2.6,62,'lyd',.09);ding(n,90,.16);clerkly(At('wait',6,-.2),End('wait'),104,.6,50)
o=I('desk');pad((38,45,50,53),o,At('desk','drawers')-o,.12,1.5,.1);[tick(o+.3+i*.9,.3 if i%2 else .42) for i in range(20)];[creak(At('desk',i,-.3),.35,.05) for i in(2,4,6)];d=At('desk','drawers');[(put(X,bp(noise(.16)*ex(.16,14),200,1800),d+i*.12,.4),put(H,glass([62,66,69,74,78,81][i],1.6,3),d+i*.12+.08,.13)) for i in range(6)];clerkly(d+.9,End('desk'),116,.6,50);heaven(d,3.5,50,'lyd',.2);creak(At('desk',7,.2),.3,.04)
o=I('lunch');s=At('lunch','sing');j=At('lunch','jar');heaven(o,s-o,57,'maj',.2);clerkly(o+.2,At('lunch','feed'),104,.35,57);plop(At('lunch','feed',1.1),.3,260);[put(X,lp(noise(.08)*hann(.08),900),At('lunch','feed',1.4)+i*.22,.3) for i in range(3)]
for i,(m,dd) in enumerate(((69,.6),(73,.6),(76,.9),(74,.4),(73,.4),(71,.7),(69,.5),(73,.5),(78,1.0))):   # her song
    a=s+sum((.6,.6,.9,.4,.4,.7,.5,.5)[:i])*.98;put(H,choir((m,),dd+.3,.08,.2),a,.3,-.05);put(H,choir((m-12,m-5),dd+.3,.1,.2),a,.1);put(H,glass(m+12,1,4),a,.06)
heaven(s,j-s+1.4,57,'maj',.14);[ding(s+2.4+i*.31,[81,85,88,90,93][i%5],.05) for i in range(11)];knock(j+.25,.4)
o=I('back');home(o+.5,At('back','open2',-.1),.45);x=At('back','open2');shimmer(x,1.3,69,'lyd',.08);deadstop(x-.05,.3)
dcard('c1',50);o=I('office');room(o,End('office'),.02);[tick(o+i*.5,.12) for i in range(17)];snort(At('office',0,-.55),.25,1);snort(Ze('office',2,.05),.25,2);p=At('office','pop');plop(p+.1,.6,300);clerkly(p+.4,End('office'),116,.7,50)
clerkly(I('end'),I('end')+4.4,116,.9,50)
finish('V',{'W':290,'P':200,'E':420,'F':360,'O':250,'H':85},{'W':-.25,'P':.25,'E':.1,'F':.4,'O':.3,'H':.35},[])
