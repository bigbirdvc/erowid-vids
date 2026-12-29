"""Probability Alteration: lazy sunny groove, plus a full cartoon-robot theme every time somebody plays the card."""
from snd import *
def lazy(a,b,bpm=90,g=1,lead=1):
    bt=60/bpm/2;n=0;C_=[((60,64,67,71),36),((57,61,64,67),33),((62,65,69,72),38),((59,62,65,67),31)];L=[76,0,79,76,0,74,72,0,73,0,76,79,0,81,0,79,77,0,76,74,0,72,74,0,71,0,74,77,0,79,0,0]
    while a+n*bt<b:
        q=n%8;t=a+n*bt+(bt*.22 if n%2 else 0);c,bs=C_[(n//8)%4]
        if q in(0,3,6):put(M,bass(bs+(12 if q==6 else 0),.4),t,.36*g,0,b)
        if q in(1,4,7):
            for m in c:put(M,np.tanh(1.4*pluck(m,.16,16)),t,.06*g,-.3,b)
        if q==0:kick(t,.32*g,b)
        if q==4:snare(t,.18*g,b)
        hat(t,.07*g,b)
        if lead and L[n%32]:put(M,vibe(L[n%32],.5,6),t,.1*g,.3,b)
        n+=1
def brs(ms,d,t,g=.1):
    for m in ms:put(H,saw(m,d,3400,1.2 if d>.4 else 5)*np.minimum(1,T(d)/.015),t,g);put(M,saw(m,d,2400,2.5),t,g*.6)
def robot(a,b,bpm=152,g=1):   # cartoon theme, minor and heroic
    bt=60/bpm/2;n=0;L=[69,0,69,72,0,74,76,0,0,0,77,76,74,0,72,0,71,0,71,74,0,76,77,0,0,0,76,74,72,0,71,0]
    while a+n*bt<b:
        q=n%8;t=a+n*bt;r=[33,33,31,28][(n//8)%4]
        put(M,np.tanh(2*bass(r+(12 if n%2 else 0),.18)),t,.32*g,0,b)
        if q in(0,3):kick(t,.45*g,b)
        if q in(2,6):snare(t,.3*g,b)
        hat(t,.1*g,b)
        if L[n%32] and t<b-.15:
            for d_ in(0,-12):put(H,saw(L[n%32]+d_,.22,3200,6),t,.1*g)
        n+=1
def pa(t):   # the card is played
    riser(t-.35,.35,.35);thud(t,1.1);brs((57,64,69,72),.16,t,.12);brs((57,65,69,74),.16,t+.2,.12);brs((57,64,69,76,81),1.3,t+.4,.13);[snare(t+i*.066,.16+.03*i) for i in range(6)];put(X,bp(noise(1.2)*ex(1.2,3),3500,12000),t+.4,.3)
o=I('open');lazy(o+.2,At('open','take',.1),90,.6);gulp(At('open','take',.45),.9);lazy(At('open',3,-.1),End('open'),90,.55)
o=I('title')
for i in range(9):knock(o+.1+i*.16*(1-.03*i)+.0,.8-.05*i)
ding(o+1.35,84,.2);ding(o+1.45,88,.2);pa(o+1.95);robot(o+3.0,End('title'),152,.6);cardhit('c1',(67,71,76),36)
o=I('toys');cr=At('toys','crash');lazy(o+.1,cr-.05,90,.42)
for k,m0 in(('cube',72),('ball',76)):[put(H,vibe(m0+i*4,1.2,3.4),At('toys',k)+i*.09,.1) for i in range(5)]
th=At('toys','throw')
for i in range(5):put(X,sweep(500,1100,.4)*hann(.4),th+i*.87,.1,(-.5)**(i%2));put(H,vibe([79,76][i%2],.8,5),th+i*.87+.4,.1)
for i in range(12):put(H,vibe([60,64,67,71,72,76,79,83,84,88,91,95][i],1,4),At('toys','build')+i/4.6,.11)
for i in range(16):put(H,vibe(int(rg.integers(72,100)),1.0,4),cr+.05+rg.uniform(0,.9),.1,rg.uniform(-.8,.8))
put(X,bp(noise(1)*ex(1,5),3500,9000),cr+.05,.2);clar(55,.3,.12,cr+1.2);clar(51,.6,.12,cr+1.5)
o=I('show');b_=At('show','boom');robot(o,At('show',1,-.1),140,.45);robot(At('show',1),At('show','pa'),140,.35);pa(At('show','pa',.22));robot(b_-.6,At('show',3,-.15),160,.75);crash(b_,.6);put(H,choir((69,72,76,81),1.6,.1,.6),b_,.3);lazy(At('show',3),End('show'),90,.45)
o=I('milk');put(X,np.sin(2*np.pi*100*T(15.3))+.4*np.sin(2*np.pi*200*T(15.3)),o,.02,0,End('milk'));creak(o+.15,.4,.1);p=At('milk',3,-.1);[put(M,vibe(m,.6,5),o+.7+i*.45,.13) for i,m in enumerate((67,64,67,64,62,60))];clar(48,.7,.14,Ze('milk',1,.05));pa(p);m=At('milk','milk');[ding(m+i*.07,[84,88,91,96,100][i],.12) for i in range(5)];put(H,choir((60,64,67,72),1.6,.2,.8),m,.35);lazy(At('milk',4),End('milk'),90,.45)
o=I('twenty');lazy(o+.1,At('twenty',3,.7),84,.5)
for i in range(int((At('twenty',4)-Ze('twenty',3))/.33)):tick(Ze('twenty',3)+i*.33,.4)
brs((57,60,63),.9,At('twenty',4,-.15),.05);cardhit('c2',(76,71,67),36)
o=I('half');lazy(o+.1,At('half',3,-.1),84,.45);t=At('half',3,-.2);d=End('half')-t;q=T(d);put(M,np.sin(2*np.pi*np.cumsum(180*(3.2)**(q/d)*(1+.01*np.sin(2*np.pi*6*q)))/SR)*np.minimum(1,q/.2),t,.16);pad((57,64,69,73),t,d,.18,.6,.1)
o=I('inside');a1=At('inside',0,-.2);o2=At('inside','out2');a3=At('inside',3,-.2)
def spiral(a,b,g=1):   # each room a third higher, for ever
    d=b-a;q=T(d);x=0
    for k in range(6):
        f=55*2**(((k+q*.35)%6));w=np.exp(-((np.log2(f/330))**2)/2.2);x=x+np.sin(2*np.pi*np.cumsum(f)/SR)*w
    put(M,x*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.1),a,.14*g)
    for i in range(int(d/.14)):put(H,vibe(60+[0,4,7,11,14,16][i%6]+(i//6)%12,.6,6),a+i*.14,.07*g,.8*np.sin(i*.4))
spiral(o,a1,1);spiral(o2,a3,1);[whoosh(o+.1+i*2.6,.15,1.6) for i in range(2)];[whoosh(o2+i*1.1,.13,1) for i in range(6)];pad((57,60,66),a1,o2-a1,.1,.4,.2);dead(a3,.5)
room(a3,End('inside'),.015);tick(End('inside')-.45,.6)
o=I('zed');be=At('zed','better');[bird(o+x,.04,-.4) for x in(1.5,6)];q=T(9.2);put(X,bp(noise(9.2),2000,8000),o,.03);[put(M,pluck(m,1.2,3),o+.4+i*.62,.14) for i,m in enumerate((57,60,64,63,57,60,62,60,57,55,53))];pa(At('zed',4,-.05));[ding(be+.2+i*.08,[84,88,91,96][i],.12) for i in range(4)];lazy(be+.3,End('zed'),96,.6);[bird(be+x,.06,.4) for x in(.6,1.7,3)]
o=I('ring');r=At('ring','ring');phone(r+.1,.16,1);phone(r+.85,.16,1);phone(At('ring',1,-.35),.12,1);lz=At('ring','listen');[put(M,vibe(m,.8,4),At('ring',1)+i*.4,.08) for i,m in enumerate((57,60,63))]
brs((57,64,69),.12,At('ring',2,1.0),.03);giggle(lz+.3,lz+2.1,.05,300,.3);[ding(At('ring',3)+i*.08,[84,88,91,96][i],.1) for i in range(4)];lazy(At('ring',3),At('ring',5,-.4),96,.45);dead(At('ring',5,-.35),.4);robot(At('ring',6,-.2),End('ring'),152,.55)
o=I('end');robot(o,o+4.1,152,.9);brs((57,64,69,76),.6,o+4.15,.1)
finish('V',{'A':250,'J':180,'G':95,'Z':140},{'A':-.25,'J':.2,'G':0,'Z':.35},[(a3,a3+.5)],wet_=.75)
