"""State Your Emergency: phone-line hold music, rubbery synth funk, and one friendly beep."""
from snd import *
def bleep(m,d=.12):q=T(d);return np.sin(2*np.pi*hz(m)*q+2*np.sin(2*np.pi*hz(m)*2*q)*ex(d,12))*np.minimum(1,(d-q)/.02)
HC=[((60,64,67,71),36),((57,60,64,67),33),((62,65,69,72),38),((59,62,65,69),31)]
def hold(a,b,bpm=96,g=1,mel=1,tel=0):   # cheerful hold music
    bt=60/bpm/2;n=0;buf0=M.copy() if tel else None
    LD=[79,0,76,0,72,74,76,0,0,0,76,74,72,0,69,0,74,0,77,0,81,79,77,0,74,0,71,0,74,0,0,0]
    while a+n*bt<b:
        q=n%8;t=a+n*bt;c,bs=HC[(n//8)%4]
        if q in(0,3,4,7):put(M,bass(bs+(7 if q in(3,7) else 0),.35),t,.32*g,0,b)
        if q in(2,5,6):
            for m in c:put(M,vibe(m,.3,9),t,.05*g,-.3,b)
        put(M,bp(noise(.04)*hann(.04),5000,12000),t,.05*g*(1.6 if q%4==2 else 1),.35,b)
        if q==4:put(M,bp(noise(.05)*ex(.05,70),1200,3500),t,.16*g,.1,b)
        m=LD[n%32]
        if mel and m:put(M,bleep(m,.22)*ex(.22,8),t,.075*g,.25,b)
        n+=1
def sneaky(a,b,bpm=100,g=1):
    bt=60/bpm/2;n=0;L=[45,0,45,48,0,50,51,0,52,0,51,50,48,0,44,0]
    while a+n*bt<b:
        t=a+n*bt;m=L[n%16]
        if m:put(M,bass(m,.24),t,.4*g,0,b);put(M,pluck(m+24,.12,24),t,.12*g,.3,b)
        if n%4==2:put(M,bp(noise(.04)*ex(.04,90),2000,6000),t,.16*g,-.3,b)
        n+=1
def rubber(a,b,bpm=112,g=1):
    bt=60/bpm/4;n=0;B_={0:33,3:33,6:45,8:36,10:38,11:40,14:43}
    while a+n*bt<b:
        q=n%16;t=a+n*bt
        if q in B_:d=.22;z=T(d);p=2*np.pi*np.cumsum(hz(B_[q]+12)*(1+.5*np.exp(-z*40)))/SR;put(M,lp(np.tanh(2*sum(np.sin(h*p)/h for h in range(1,8))),700+900*0)*ex(d,7),t,.34*g,0,b)
        if q in(0,8):kick(t,.4*g,b)
        if q in(4,12):snare(t,.2*g,b)
        if q%2==0:hat(t,.08*g,b)
        if q in(2,5,9,13):put(M,bleep([69,72,76,79,81,76][(n//16+q)%6],.1),t,.06*g,.4,b)
        n+=1
def eek(t,g=.3):
    for i in range(2):q=T(.12);put(X,lp(np.tanh(3*np.sin(2*np.pi*np.cumsum(900+900*np.sin(np.pi*q/.12))/SR)),4000)*hann(.12),t+i*.17,g,.4)
def bus_(sc,g=.02):o=I(sc);d=SX[sc]['dur'];put(X,lp(noise(d),350),o,.04);cricket(o+.3,o+d-.3);put(X,np.sin(2*np.pi*120*T(d)),o,.006)
o=I('open');bus_('open');p=At('open','press');put(X,bleep(88,.35),p+.12,.3);snip(p+.1,.5);phone(p+.6,.06,1);hold(At('open',1,-.2),End('open'),92,.4)
o=I('title');rubber(o+.25,o+3.2,116,1.2);[thud(o+x,.6) for x in(.35,.7,1.1)];[put(X,bleep(m,.16),o+1.2+i*.2,.16) for i,m in enumerate((88,84,88,84,88,84))];cardhit('c1',(67,71,74),36)
o=I('park');w=At('park','whole');folk(o+.1,w-.05,104,.5);[bird(o+x,.05,.4) for x in(1.1,5)];gulp(w+.55,1);dead(w+1.2,.4);folk(At('park',4),End('park'),104,.45)
o=I('river');water(o,SX['river']['dur'],.09);[cricket(o+x,o+x+2) for x in(1,8,15)];m=At('river','monkey');dead(o+.7,.4);riser(m,.6,.25);fanfare(m+.6,.24,((45,48,51),(45,48,51),(44,50,53)),.14);thud(m+.6,.8);sneaky(At('river',1),At('river',2,-.15),108,.7);dead(At('river',2,-.1),.4);sneaky(At('river',3),At('river','blink',-.1),108,.55)
b=At('river','blink');plop(b+.5,.25,900);plop(b+.95,.25,800);thud(At('river',4,-.1),.6);eek(At('river',4),.35);[squelch(At('river',5,-.35)+i*.22,.25) for i in range(5)];sneaky(At('river',5),End('river'),116,.55)
bus_('call1');hold(I('call1'),End('call1'),92,.38)
o=I('egg');e=At('egg','egg');sneaky(o+.1,At('egg',3,-.4),92,.45);[step(At('egg',3,-1.2)+i*.2,.6-.1*i,.4) for i in range(5)]
q=T(2.2);put(M,lp(sum(np.sin(2*np.pi*hz(m_)*q+k) for k,m_ in enumerate((45,52,57,61,64))),1600)*np.minimum(1,q/.5)*np.minimum(1,(2.2-q)/.5)*(1+.4*np.sin(2*np.pi*6*q)),e,.12);[ding(e+.2+i*.1,[81,85,88,93,97,100][i],.08) for i in range(6)]
trance(At('egg',4,-.1),At('egg',8,-.2),126,.42);dead(At('egg',8,-.1),.45);sneaky(At('egg',8),End('egg'),92,.45)
o=I('atoms');pad((45,57,61,64,68),o,SX['atoms']['dur'],.2,1.5,.6)
for i in range(int(SX['atoms']['dur']/.21)):put(H,vibe([69,73,76,80,81,85,80,76][i%8]+(12 if i>40 else 0),1.3,3.6),o+.2+i*.21,.045+.04*(i/70),.8*np.sin(i*.5))
for k in('at1','at2','at3'):t=At('atoms',k);riser(t,.9,.14);[tick(t+rg.uniform(.1,1.2),.2) for _ in range(18)];put(H,choir((57,61,64,69),1.6,.5,.6),t+.4,.25)
giggle(Ze('atoms',3,-.1),Ze('atoms',3,.7),.08,380,-.1)
bus_('call2');hold(I('call2'),At('call2',1,-.2),92,.38);dead(At('call2',1,-.1),.3);hold(Ze('call2',3,.1),End('call2'),92,.42)
o=I('kick');bus_('kick');k=At('kick','kick');whoosh(k+.2,.4,.3);thud(k+.45,1.1);put(X,(np.sin(2*np.pi*310*T(1))+.6*np.sin(2*np.pi*742*T(1)))*ex(1,4),k+.45,.4);buzzer(k+.5,.25,.15)
for i,m in enumerate((60,64,67,71,72,71,67,64,57,60,64,67,69,72,76,79)):put(M,vibe(m,1.8,2.2),At('kick',2)+i*.6,.11) if At('kick',2)+i*.6<End('kick')-.1 else None
o=I('bench');rubber(o,o+4.65,124,1);[(thud(o+.5+i*1.1,.45),knock(o+.5+i*1.1,1)) for i in range(4)];[tick(o+.75+i*.17,.35) for i in range(22)];ding(o+4.7,88,.25);ding(o+4.85,93,.25);bus_('bench');dead(o+4.65,.4)
hold(At('bench',1),At('bench','mon2',-.1),92,.45);m=At('bench','mon2');cricket(m,m+1.6);plop(m+.7,.25,900);eek(At('bench',4),.35);dead(Ze('bench',4,.1),.5)
o=I('end');rubber(o,o+4.1,116,1);put(X,bleep(88,.3),o+4.15,.25)
finish('V',{'N':310,'S':190,'B':120,'K':700},{'N':-.2,'S':.2,'B':.35,'K':.3},[(At('bench','mon2'),At('bench',4))],wet_=.15)
