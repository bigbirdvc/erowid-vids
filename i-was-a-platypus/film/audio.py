"""I Was a Platypus: Christmas bells played on thumb piano, a bubbly swamp shuffle, and one very quiet nothing."""
from mush import *
def bells(a,b,bpm=100,g=1):   # a small Christmassy round of its own
    bt=60/bpm;L=[72,76,79,76,74,77,81,77,76,79,84,79,74,71,67,71];n=0
    while a+n*bt/2<b:
        t=a+n*bt/2;put(H,kal(L[n%16]+12,1.2,4.5),t,.09*g,.4*np.sin(n));n%2==0 and shake(t,.1*g,b)
        if n%4==0:put(M,bass([48,50,48,43][(n//4)%4]-12,.6),t,.34*g,0,b);put(M,kal([60,62,60,55][(n//4)%4],1,4),t,.1*g,0,b)
        n+=1
def swamp(a,b,bpm=112,g=1):
    wood(a,b,bpm,53,'maj',g,3,1.2,0,(0,2,0,1));bt=60/bpm;n=0
    while a+n*bt<b:
        if n%4 in(1,3):plop(a+n*bt+bt/2,.16*g,420+80*(n%3))
        n+=1
o=I('open');bells(o+.2,At('open','eat',-.05),96,.6);[tick(At('open','eat',.35+i*.13),.35) for i in range(5)]
o=I('title');mtitle(o,(.3,.9),53);swamp(o+1.1,o+3.1,126,1.1);quack(o+1.5,.12,190,.3,2)
o=I('wait');room(o,At('wait','rings'),.012);[put(H,kal(m,2,2.6),o+.2+i*1.3,.06) for i,m in enumerate((84,79,76,79,81,77,74,71,72))];put(X,lp(noise(.8),500)*hann(.8),o,.5);hum((41,53,57,60,64),At('wait','rings'),4.2,.24,1,.3);riser(At('wait','rings'),1.2,.05)
o=I('plat');p=At('plat','pop');s=At('plat','swim');b=At('plat','bee');q=At('plat','goo');swamp(o+.1,p,100,.5);pop(p+.05,.7);grow(p,.3,140);swamp(At('plat',3,-.1),s,112,.7);put(X,lp(noise(b-s),700)*np.minimum(1,T(b-s)/.3),s,.06);swamp(s,At('plat',5,-.05),124,1.05);flute(77,.8,s+.4,.08);flute(81,.8,s+1.3,.08);dead(At('plat',5,-.05),.3)
buzz(b+.05,q,.09);put(X,sweep(200,900,.4)*hann(.4),b,.25);swamp(b+.3,At('plat',6,-.1),132,.8);swamp(At('plat',7),q,132,.7);squelch(q+.05,.9);squelch(q+.4,.6);swamp(q+.6,End('plat')-.2,92,.8);hum((41,53,57,60,65),At('plat',9),End('plat')-At('plat',9),.16,.6);[squelch(At('plat',9,x),.18) for x in(.2,1.6,3.2,4.4)]
o=I('void');i_=At('void',4,-.1);put(X,sweep(46,40,i_-o)*np.minimum(1,T(i_-o)/2),o,.16);[put(H,kal(48,3,1.4),o+.6+k*3.1,.07) for k in range(4)];thud(i_,.7);hum((41,53,60,65,69),i_,End('void')-i_,.26,.1);twinkle(i_+.1,8,65)
o=I('heads');put(M,np.zeros(10),o,0);[drum(o+.3+i*.55,.7,52) for i in range(24)];hum((41,48,53),o,At('heads',2)-o,.22,1);hum((41,48,53),At('heads',2),End('heads')-At('heads',2),.12,.5);[put(H,kal(m,1.6,3),Ze('heads',5,-.3)+i*.16,.12) for i,m in enumerate((84,88,91,96))]
o=I('comb');c=At('comb','chant');buzz(o,Ze('comb',0),.02);hum((41,53,60,65),o,2,.16,.3)
for z in(-1.45,.15,1.35,2.55):
    t=c+z
    if t>o:thud(t,.5);[put(H,saw(m,.55,1700,3)*np.minimum(1,T(.55)/.03),t+k*.0,.09,.3*k-.4) for k,m in enumerate((53,57,60,65))]
for x in np.arange(0,3.6,.6):drum(c+.15+x,.5,70);tapd(c+.45+x,.3)
dead(At('comb',1,-.25),.4);room(At('comb',1,-.2),End('comb'),.014)
o=I('yog');[step(o+i*.17,-.8+i*.12,.45) for i in range(9)];creak(o+1.5,.4,.08);room(o+1.8,End('yog'),.02);[creak(At('yog','tug',.3+i*.5),.35,.07) for i in range(3)];pop(At('yog','lid',.15),.8);tick(At('yog','lid',.8),.5);squelch(At('yog','spoon',.5),.3);drum(At('yog',1,-.15),.8,56);tick(At('yog','back',.7),.7);thud(At('yog','back',.9),.3);wood(o+.2,o+2,150,53,'min',.6,3);mcard('c1',53)
o=I('phone');bells(o+.1,End('phone')-.4,100,.6);phone(o-.0,.0001,1)
bells(I('end'),I('end')+4.5,112,1.0);swamp(I('end'),I('end')+4.5,112,.6)
finish('V',{'O':250,'K':200,'X':90,'Y':100,'D':170},{'O':-.25,'K':.35,'X':-.3,'Y':.3,'D':.3},[])
