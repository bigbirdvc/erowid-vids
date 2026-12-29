"""Where Is Mark?: hand drums, a desert flute, one didgeridoo and a canyon that hums along."""
from mush import *
def didg(a,d,g=.4,m=33):
    q=T(d);p=2*np.pi*hz(m)*q+.4*np.sin(2*np.pi*3*q);x=np.tanh(2.5*sum(np.sin(h*p)/h for h in range(1,14)));w=.5+.5*np.sin(2*np.pi*(1.6+.5*np.sin(2*np.pi*.2*q))*q);x=lp(x,240)+bp(x,300,700)*w*1.5+bp(x,900,1700)*w**2*1.2
    put(M,x*np.minimum(1,q/.15)*np.minimum(1,(d-q)/.2),a,g)
def desert(a,b,bpm=96,g=1,fl=1):
    wood(a,b,bpm,57,'min',g,3,1.3,0,(0,0,-1,-3))
    if fl:
        bt=60/bpm;t=a+bt;ms=[76,79,81,79,76,74,72,69];i=0
        while t+bt*3<b:flute(ms[i%8],bt*(3 if i%4==3 else 1.4),t,.08*g);t+=bt*(4 if i%4==3 else 1.5);i+=1
o=I('open');desert(o+.2,At('open','eat',-.05),98,.7);[tick(At('open','eat',.35+i*.13),.35) for i in range(6)];g_=At('open','go');desert(At('open',4,-.1),g_+1.4,98,.6,0);[step(g_+i*.33,.4+i*.1,.4) for i in range(6)]
o=I('title');mtitle(o,(.3,.95),57,'min');didg(o+.95,2.1,.16);desert(o+1.1,o+3.1,120,1.0,0);grow(o+1.7,.3)
o=I('river');stream(o,SX['river']['dur'],.06);desert(o+.1,At('river',2,-.1),92,.6);s=At('river',2);thud(s,.4);[put(M,bone(57+i%3*3),At('river',3,-.2)+i*.21,.14) for i in range(22)];b=At('river','by');[plop(b+i*.4,.12,500) for i in range(4)];mcard('c1',57,'min')
o=I('baby');stream(o,SX['baby']['dur'],.05);birds(o,o+6);[put(H,kal(m,1.4,4),o+.3+i*.42,.12) for i,m in enumerate((81,84,88,84,86,81,84,79,81,84,88,91))];drum(At('baby',2),.9,60);thud(At('baby',2),.5);u=At('baby','up');put(X,sweep(520,95,2.3)*hann(2.3),u,.2);wind(u,3.6,.12);hum((45,57,60,64),At('baby',4,-.2),End('baby')-At('baby',4,-.2),.17,.5);didg(At('baby',7,-.1),1.8,.12)
put(H,choir((45,52,57),1.4,.2,.8),Ze('baby',8,.05),.2)
o=I('mars');[step(o+i*.11,.6-.05*i,.4) for i in range(9)];desert(o+.7,At('mars',4,-.1),134,.75,0);twinkle(At('mars',3,.1),9,69,'min',.08,.16);wood(At('mars',4),End('mars'),92,57,'min',.5,3)
o=I('didge');stream(o,SX['didge']['dur'],.03);hum((45,57,60,64),o,At('didge',3)-o,.12,1);b=At('didge','blow');u=At('didge','duet');didg(b,u-b+.1,.3);didg(u,5.5,.26);hum((45,52,57,60,64),u,5.6,.26,.8);hum((41,53,57,60,65),u+2.8,2.8,.22,.6)
for i in range(18):drum(u+i*.3,.45 if i%3==0 else .22,70 if i%3==0 else 100)
for i,m in enumerate((69,72,76,79,81,79,76,72)):flute(m,.7,u+.3+i*.62,.09)
put(H,kal(69,2,2),At('didge',5),.15);mcard('c2',57,'min')
o=I('storm');d=SX['storm']['dur'];rain(o,d,.055);stream(o,d,.05);wind(o,d,.05)
for k,g in(('bolt',1),('bolt2',.8)):
    t=At('storm',k,.45);put(X,lp(noise(2.6)*ex(2.6,1.5),260)*(1+.6*np.sin(2*np.pi*3.1*T(2.6))),t,1.5*g);thud(t,1.0*g);put(X,bp(noise(.5)*ex(.5,8),500,4000),t,.4*g)
drum(At('storm',3,-.1),.6,60);[drum(At('storm',3,.6+i*.6),.3,64) for i in range(3)]
o=I('morning');birds(o,End('morning'),.045,1.5);stream(o,20,.03);[snort(o+.2+i*.8,.08,1) for i in range(2)];desert(At('morning',0,-.3),At('morning',5,-.1),92,.6);didg(At('morning',5,-.1),3.4,.08);wood(At('morning',6),End('morning')-1.6,92,57,'min',.5,1);desert(At('morning',7),End('morning'),132,.95,0)
desert(I('end'),I('end')+4.6,112,1.1)
finish('V',{'W':190,'E':310,'D':260,'Z':215,'C':340,'M':165,'T':420},{'W':0,'E':-.2,'D':-.35,'Z':.2,'C':.3,'M':.4},[])
