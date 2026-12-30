"""Touching the Veil: a warm slow tune, a waltz for two, a fairground ride, and a round of applause."""
from mush import *
def waltz(a,b,bpm=96,root=62,g=1,drums=1):
    bt=60/bpm;n=0;CH=[(0,4,7),(5,9,12),(7,11,14),(0,4,7),(9,12,16),(5,9,12),(7,11,14),(0,4,7)];ML=[12,16,19,21,19,16,14,17,21,19,16,12,16,21,24,23,19,16,14,17,19,12,12,16]
    while a+n*bt<b:
        t=a+n*bt;c=CH[(n//3)%8]
        if n%3==0:put(M,bass(root-24+c[0]%12,bt*1.4),t,.42*g,0,b)
        else:[put(H,kal(root+q,.8,5),t,.09*g,.3*(q%3-1),b) for q in c]
        put(H,kal(root+ML[n%24],1.4,3.4),t,.16*g,.2*np.sin(n),b)
        if n%6==0:flute(root+ML[n%24]-0,bt*2.4,t,.05*g)
        if drums:(tapd if n%3 else drum)(t,.22*g if n%3 else .4*g)
        n+=1
o=I('open');wood(o+.2,At('open',5,-.3),80,60,'maj',.5,1,.35);hum((48,55,60,64),At('open',5,-.3),End('open')-At('open',5,-.3),.16,.8);[put(H,kal(m,2,2.6),At('open',6,-.45+i*.16),.14) for i,m in enumerate((79,84,88))]
o=I('blanket');room(o,End('blanket'),.01);p=At('blanket','pile');[(whoosh(p+i*.62,.09,.3),put(X,lp(noise(.3)*ex(.3,14),420),p+.42+i*.62,.55+.06*i),put(H,kal(60+[0,2,4,7,9,12][i],.9,4),p+.42+i*.62,.13)) for i in range(6)];wood(At('blanket',1),Ze('blanket',1),80,60,'maj',.4,3,.4);dead(Ze('blanket',1),.25);grow(Ze('blanket',1,.3),.15,200)
o=I('title');mtitle(o,(.35,.95),60);[put(H,kal(m,1.6,3),o+1.5+i*.2,.12) for i,m in enumerate((76,79,84))]
o=I('under');s=At('under','sky');[step(o+.3+i*.42,-.4+.1*i,.4) for i in range(6)];hum((48,55,60,67),o,s-o+.5,.13,1.2);wood(o+3,s,70,60,'lyd',.4,3,.3);put(X,sweep(200,900,2.2)*hann(2.2),s,.05);whoosh(s+.3,.16,1.6);hum((48,55,60,64,67,72,76),s+.5,End('under')-s-.5,.3,1.4,.6);wood(s+1.2,End('under'),84,60,'maj',1.0,1,.9);birds(s+1.4,End('under'),.07,.7);twinkle(s+.4,14,72,'maj',.07)
o=I('lights');w=At('lights','waltz');hum((45,52,57,60,64),o,w-o+.4,.18,1.2);twinkle(o+.3,8,69,'min',.05,.3);waltz(w,At('lights',5,-.2),92,60,.85);hum((48,55,60,64,67),w,End('lights')-w,.13,1);waltz(At('lights',5,-.1),End('lights'),76,60,.7,0)
o=I('ride');g_=At('ride','go');l=At('ride','loop');e=End('ride');[tick(o+i*.19,.75) for i in range(int((g_-o)/.19))];hum((43,50,55,59,62),o,g_-o,.14,.5);riser(o+1,2.6,.16)
waltz(g_,e,190,62,1.05,1);hum((50,57,62,66,69),g_,e-g_,.17,.3);whoosh(g_,.2,.9);[whoosh(g_+1.2+i*1.7,.12,.6) for i in range(6)];put(X,lp(noise(e-g_),300)*(.5+.5*np.sin(2*np.pi*9*T(e-g_)))*hann(e-g_)**.3,g_,.3);put(X,sweep(260,1200,3.2)*hann(3.2),l,.05);laugh(l+1.2,.35)
o=I('stage');wood(o+.1,At('stage',1,-.1),80,60,'maj',.45,3,.4);b=At('stage','beat');dead(At('stage',1,-.1),.3);hum((45,52,57,60),At('stage',1),b-At('stage',1),.12,.5);[drum(b+i*.1,.12+.06*i,58) for i in range(11)];thud(At('stage',3,-.05),.8);hum((48,55,60,64,67,72),At('stage',3),2.6,.3,.05);[put(H,kal(m,1.4,3),At('stage',3,.05*i),.14) for i,m in enumerate((72,76,79,84))];wood(At('stage',4),Ze('stage',5),80,60,'maj',.5,1,.35);dead(Ze('stage',5),.35);bo=At('stage','bow');applause(bo,3.4,.2);whoop=[put(M,sweep(420,900,.5)*hann(.5),bo+.5+i*.7,.06,.6-i*.6) for i in range(3)];[put(H,kal(m,1.6,3),bo+.1+i*.13,.16) for i,m in enumerate((60,64,67,72,76,79,84))]
o=I('after');wood(o+.2,Ze('after',3),78,60,'maj',.55,1,.35);dead(Ze('after',3),.25);waltz(Ze('after',4),End('after'),84,60,.6,0);room(o,End('after'),.008)
waltz(I('end'),I('end')+5.4,104,60,.95)
finish('V',{'I':270,'D':240,'R':165},{'I':0,'D':-.2,'R':.25},[])
