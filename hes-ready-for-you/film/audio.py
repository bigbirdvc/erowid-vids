"""He's Ready For You: orange, a very keen carpet, then harps."""
from dmt import *
def harp(a,n=14,root=60,g=.09,sp=.055,dn=0,sc='maj'):[put(H,pluck(note(root,sc,(n-1-i) if dn else i),1.8,2.4),a+i*sp,g,.8*(i/n)-.4) for i in range(n)]
def cheer(a,d,g=.2):
    q=T(d);e=np.minimum(1,q/.25)*np.minimum(1,(d-q)/.5);put(X,(bp(noise(d),600,2600)+.5*bp(noise(d),2600,6000))*e*(.7+.3*np.sin(2*np.pi*7*q)),a,g);[put(X,np.sin(2*np.pi*np.cumsum(rg.uniform(500,900)*(1+.35*np.sin(np.pi*T(.7)/.7)))/SR)*hann(.7),a+rg.uniform(0,max(.05,d-.8)),.03,rg.uniform(-.8,.8)) for _ in range(12)]
def cloudy(a,b,g=1,bpm=84):
    bt=60/bpm/2;n=0;C=[(48,60,64,67,71),(45,60,64,69,72),(41,57,60,65,69),(43,59,62,67,71)]
    while a+n*bt<b:
        c=C[(n//8)%4];put(H,pluck(c[1+[0,1,2,3,2,1,3,2][n%8]]+12,1.6,2.8),a+n*bt,.075*g,.5*np.sin(n));
        if n%8==0:pad(c,a+n*bt,min(bt*9,b-a-n*bt+.2),.17*g,.8,.8)
        n+=1
o=I('open');s=At('open','smoke');r=At('open','orange');reggae(o+.2,s-.1,76,.45);inhale(s,1);exhale(s+1.05);q=T(End('open')-r);put(M,(np.sin(2*np.pi*55*q)+.6*np.sin(2*np.pi*82.6*q)+.3*np.sin(2*np.pi*165.5*q))*(q/q[-1])**1.2,r,.2);shimmer(r,End('open')-r,57,'dor',.07)
o=I('hands');l=At('hands','lift');popin(o,.4);funky=hyper(o,l,108,45,'dor',.75);[creak(o+.3+i*.4,.3,.05) for i in range(5)];cheer(At('hands',2,-.1),l-At('hands',2)+1.8,.2);wind(l,End('hands')-l,.16);put(X,sweep(200,900,2.1)*hann(2.1),l,.1)
dtitle(I('title'),(.3,.95),60,'maj');harp(I('title')+1.3,16);cloudy(I('title')+1.5,End('title'),.8)
o=I('cloud');harp(o,18,60,.08);cloudy(o+.3,End('cloud'),.85);pp=At('cloud',5);[ding(At('cloud',4,.1),84,.08),ding(pp+.1,88,.1)];tn=At('cloud','turn');put(M,lp(noise(1.4),160)*(T(1.4)/1.4),tn,1.2)
o=I('face');heaven(o,End('face')-o,48,'maj',.26);put(H,choir((48,55,60),3,1.4,1),o,.2);l=At('face','leg');v=At('face','vap');n_=At('face','on');cloudy(o+1.6,l,.5);plop(l+.12,.9,210);popin(l+.15,.4);harp(l+.3,12,60,.06)
for i in range(5):put(X,bp(noise(1.6),500,3000)*hann(1.6),v+i*.62,.09,.3);put(H,glass([64,67,71,74,69][i],2.2,1.8),v+i*.62+.1,.1);quack(v+4*.62+.3,.1,170) if i==4 else 0
harp(n_,12,60,.06,.05,1);tick(n_+.72,.9);thud(n_+.72,.35);harp(n_+.85,16,60,.09);cloudy(n_+1,End('face'),.8)
o=I('back');reggae(o+.3,End('back'),76,.42);dcard('c1',60,'maj')
o=I('walk');folk(o,End('walk'),112,.55,mel=[76,0,79,0,81,79,76,0,74,0,76,0,72,0,0,0]);[bird(o+.7+i*1.7,.04,.5*(-1)**i) for i in range(4)];[step(o+.1+i*.44,.15*(-1)**i,.18) for i in range(17)];put(X,lp(noise(.07)*hann(.07),1200),Ze('walk',2,.4),.35);plop(Ze('walk',2,.35),.2,500)
harp(I('end')+.2,16);cloudy(I('end')+.5,I('end')+4.4,.8)
finish('V',{'J':190,'P':150,'S':230,'M':310,'N':420,'C':500},{'J':-.25,'P':0,'S':.25,'M':.15,'N':.35,'C':.2},[])
