"""Non-Smoking Elf Machines: a clockwork workshop: ticks, tiny hammers and a music box."""
from mush import *
def works(a,b,bpm=120,root=60,g=1,sc='maj',ham=1):   # the night shift
    bt=60/bpm/2;n=0;L=[0,2,4,2,5,4,2,1,0,4,3,1,2,4,6,4]
    while a+n*bt<b:
        t=a+n*bt;put(H,kal(note(root+12,sc,L[n%16]),.9,6),t,.11*g,.4*np.sin(n));tick(t,(.3 if n%2 else .5)*g*ham)
        if n%4==0:put(M,bass(root-24+[0,5,-3,7][(n//16)%4],.35),t,.36*g,0,b);put(M,bone(root+12),t+bt*1.5,.12*g*ham,.4,b)
        if n%4==2:put(M,bass(root-17+[0,5,-3,7][(n//16)%4],.3),t,.26*g,0,b);put(M,bone(root+19),t,.14*g*ham,-.4,b)
        n+=1
o=I('open');wood(o+.2,At('open','drink',-.05),84,57,'dor',.55,1,.5);d=At('open','drink');gulp(d+.3,.8);[tick(d+.75+i*.16,.4) for i in range(4)];wood(At('open',5),At('open',7),84,57,'dor',.5,3,.5);thud(At('open',7,.7),.4);put(X,bp(noise(.4)*ex(.4,9),500,5000),At('open',7,.7),.25);dead(Ze('open',7),.3)
o=I('title');mtitle(o,(.3,.85,1.35),60);works(o+1.5,o+3.3,132,60,1.1);[grow(o+1.6+i*.12,.14,190+30*i) for i in range(5)];mcard('c1',60)
o=I('shadow');hum((45,52,57,60,64),o,End('shadow')-o,.13,1);[put(X,bp(noise(.05)*ex(.05,50),2500,8000),o+.2+i*.17,.12,.7*np.sin(i)) for i in range(20)];wood(At('shadow',1,-.1),At('shadow',3,-.1),84,57,'dor',.5,3,.5);[step(At('shadow',2,.6+i*.38),-.3-.1*i,.4) for i in range(6)]
o=I('bed');room(o,o+2,.01);l=At('bed','lights');put(H,kal(84,2,2.4),At('bed',0,-.3),.14);put(H,kal(91,2,2.4),At('bed',0,-.1),.12);[ding(l+i*.095,[84,88,91,93,96,100][i%6],.045) for i in range(24)];works(l+.2,End('bed'),104,60,.6,'lyd',.5);hum((48,55,60,64,67),l,End('bed')-l,.16,1)
o=I('smoke');r=At('smoke','roll');works(o,r,104,60,.4,'maj',.7);put(X,lp(noise(1.4),190)*hann(1.4),r,1.1);[thud(r+.1+i*.22,.3) for i in range(6)];b=At('smoke',2,-.25);put(X,lp(noise(1.6)*ex(1.6,2),700),b,.7);[tick(b+i*.05,.5) for i in range(26)];room(b+1.6,End('smoke'),.012);flute(64,.8,Ze('smoke',5,.02),.08);flute(60,1.0,Ze('smoke',5,.02)+.0,.0001)
o=I('paint');p=At('paint','paint');works(o+.1,p,104,60,.45,'maj',.6);works(p,End('paint'),138,60,1.15,'lyd',.8);hum((48,55,60,64,67,71),p,5.4,.28,1);[put(X,bp(noise(.5)*hann(.5),900,5000),p+.2+i*.42,.17,.8-i*.15) for i in range(11)];birds(p+3,End('paint'),.05,1)
o=I('wrap');w=At('wrap','wrap');aw=At('wrap','away');birds(o,End('wrap'),.035,1.8);hum((48,55,60,64,67),o,w-o+3,.14,1)
for i,(m,d) in enumerate(((67,1),(67,.5),(72,1.5),(71,1),(69,.5),(67,1.5),(65,1),(65,.5),(69,1.5),(67,1),(65,.5),(64,1.5))):   # a lullaby of its own
    put(H,kal(m+12,2.2,2.2),w+.2+sum((1,.5,1.5,1,.5,1.5,1,.5,1.5,1,.5,1.5)[:i])*.52,.14)
whoosh(w+.3,.18,1);works(aw-.4,End('wrap'),150,60,.9,'maj',1)
o=I('back');wood(o+.1,Ze('back',3),84,57,'dor',.5,1,.5);dead(Ze('back',3),.35);thud(At('back',4,.8),.3);wood(Ze('back',4),End('back'),84,57,'dor',.5,1,.5);mcard('c2',60)
o=I('step');birds(o,End('step'),.045,1.3);leaves(o,10,.02);a=At('step','open2');creak(a+.4,.3,.08);put(H,kal(96,1,5),a+.7,.1);tick(At('step','shut2',.2),.8);thud(At('step','shut2',.2),.2);wood(At('step','shut2',.5),End('step'),92,60,'maj',.6,1,.4,1)
works(I('end'),I('end')+4.6,132,60,1.1)
finish('V',{'B':190,'T':280,'C':240,'S':310},{'B':-.25,'T':0,'C':.2,'S':.35},[])
