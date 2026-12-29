"""Skating Through the Fractal Trees: game-show brass, then bright electro-pop at skateboard speed."""
from snd import *
def brass(ms,d,t,g=.12):
    for m in ms:put(H,saw(m,d,3200,1.5 if d>.4 else 5)*np.minimum(1,T(d)/.02),t,g);put(M,saw(m,d,2200,3),t,g*.5)
def show(a,b,bpm=138,g=1):   # studio band
    bt=60/bpm/2;n=0;W_=[36,40,43,45,46,45,43,40,41,45,48,50,43,47,50,53]
    while a+n*bt<b:
        q=n%16;t=a+n*bt+(bt*.3 if n%2 else 0)
        if n%2==0:put(M,bass(W_[(n//2)%16],.24),t,.36*g,0,b)
        hat(t,.1*g,b)
        if q%4==2:snare(t,.18*g,b)
        if q%8==0:kick(t,.3*g,b)
        if q in(3,6,11) and t<b-.1:
            c=[(60,64,67,70),(65,69,72,75)][(n//16)%2]
            for m in c:put(M,saw(m,.12,2600,14),t,.055*g,.2,b)
        n+=1
JG=[(0,(60,64,67),.13),(.16,(60,64,67),.13),(.32,(65,69,72),.13),(.48,(67,71,74),.13),(.64,(72,76,79),.7)]
def jingle(t,g=.1):
    for q,c,d in JG:brass(c,d,t+q,g)
    kick(t,.5);snare(t+.64,.5);put(X,bp(noise(.9)*ex(.9,4),4000,12000),t+.64,.2)
PC=[((57,60,64,69),33),((53,57,60,65),29),((60,64,67,72),36),((55,59,62,67),31)]
def pop_(a,b,bpm=124,g=1,lead=1,dr=1):   # skating music
    bt=60/bpm/4;n=0;L=[76,0,0,79,0,81,0,79,76,0,74,0,72,0,74,0,76,0,0,79,0,84,0,83,81,0,79,0,76,0,0,0]
    while a+n*bt<b:
        q=n%16;t=a+n*bt;c,bs=PC[(n//32)%4]
        if dr:
            if q%4==0:kick(t,.5*g,b)
            if q%8==4:snare(t,.24*g,b)
            if q%2==0:hat(t,.1*g,b)
        if q%4!=0 or not dr:put(M,saw(bs+(12 if q%8>5 else 0),bt*.9,700,7),t,.2*g,0,b)
        put(M,saw(c[[0,1,2,3,2,1][n%6]]+12,.14,2800,16),t,.045*g,.6*np.sin(n*.5),b)
        if n%32==0:pad(c,t,min(32*bt+.3,b-t),.12*g,.1,.25)
        if lead and L[n%32]:put(H,vibe(L[n%32],.6,6)*.6+.4*lp(saw(L[n%32],.6,3000,6),3500),t,.1*g,.2)
        n+=1
def reveal(t):put(X,bp(noise(.15),800,5000)*hann(.15),t,.3);[ding(t+.1+i*.07,m,.16) for i,m in enumerate((84,88,91,96))]
def wheels(a,b,g=.05):d=b-a;put(X,bp(noise(d),180,900)*(.8+.2*np.sin(2*np.pi*9*T(d))),a,g,0,b);[tick(a+i*.42,g*4) for i in range(int(d/.42))]
def coo(t,g=.25):
    for i,(d,f) in enumerate(((.14,430),(.34,520))):q=T(d);put(X,np.sin(2*np.pi*np.cumsum(f*(1+.06*np.sin(2*np.pi*22*q)))/SR)*hann(d),t+i*.17,g,.35)
o=I('open');l=At('open','lights');[snip(l+i*.09,.5) for i in range(4)];jingle(l+.35,.11);applause(l+.3,2.2,.16);show(l+1.4,At('open','spin',-.1),138,.38);dead(At('open',5,-.05),.35);clar(53,.6,.13,Ze('open',5,-.1));s_=At('open','spin');wheel(s_-.1,1.6,.45,26)
o=I('title');pop_(o+.1,o+3.3,132,1.1);[thud(o+x,.6) for x in(.4,.85,1.25)];cardhit('c1',(69,72,76),33)
o=I('home');room(o,End('home'),.01);pop_(o+.2,At('home',2,-.2),96,.28,0,0);[plop(At('home',2)+i*.3,.18,500+90*i) for i in range(3)];pop_(At('home',3),At('home','take'),96,.28,0,0);gulp(At('home','take',.5),1);dead(At('home',4,-.15),.5)
for i in range(6):put(M,vibe([60,64,67,72,67,64][i],.8,5),At('home',4)+i*.5,.12)
o=I('glide');f=At('glide','fr');a=At('glide',1,-.15);wheels(o,f,.07);pop_(o,f-.1,124,1.05);riser(f-.7,.6,.2);thud(f-.05,.7);pop_(f-.05,a,124,1.25);wheels(a,End('glide'));pop_(a,End('glide'),124,.7)
for i in range(7):t=f+[0,.45,.9,1.35,1.8,2.25,2.8][i];[put(H,vibe(72+[0,3,5,7,10,12,15][i]+j*12,.8,5),t,.1) for j in(0,1)]
reveal(At('glide','letA',-1.05))
o=I('web');s_=At('web','splat');[squelch(o+.3+i*.25,.35) for i in range(8)];pop_(o,s_,140,.5,0);put(X,bp(noise(.35)*ex(.35,10),1500,9000),s_,.6);put(X,sweep(200,500,.5)*hann(.5),s_,.25);[put(M,pluck(m,.5,7),s_+.1+i*.05,.2) for i,m in enumerate((76,71,64,59,52))]
for i in range(9):put(M,pluck([64,67,71,67][i%4],.5,7),s_+1.1+i*.45,.09)
reveal(At('web',2,.15))
o=I('hill');r2=At('hill','roll2');fl=At('hill','fall');[knock(o+.6+i*.28,.9) for i in range(4)];wheels(r2,fl+.35,.08);pop_(r2,fl+.33,124,.6);t=fl+.35;put(X,bp(noise(.5)*ex(.5,8),500,5000),t,.8);put(X,sweep(300,900,.9)*hann(.9),t,.2);thud(t+.95,1.2);[tick(t+1.0+i*.13,.4*(.8**i)) for i in range(8)];[ding(t+1.4+i*.16,[88,91,95,93][i%4],.05) for i in range(9)];[bird(t+2.2+i*2.2,.05,.3) for i in range(4)]
clar(45,.8,.15,Ze('hill',6,-.1));reveal(At('hill',7,.15));folk(At('hill',3),At('hill',6,-.1),104,.32)
o=I('camp');d=SX['camp']['dur'];put(X,lp(noise(d),180),o,.1);[car(o+x,.1,1.8,1) for x in(.5,3.6,7.2)];pop_(o+.1,End('camp'),92,.3,0,0);coo(At('camp',1)+.05);coo(At('camp',3)+.05);cardhit('c2',(76,72,69),33)
o=I('pie');room(o,End('pie'),.012);[put(M,vibe(m,1.4,2.8),o+.4+i*.6,.12) for i,m in enumerate((72,69,65,64,60))];t=At('pie','drop',.95);squelch(t,.7);thud(t,.6);[put(H,vibe(m,2,1.6),t+.7+i*.12,.1) for i,m in enumerate((60,66,72,78,84))]
o=I('studio');jingle(o+.05,.11);applause(o,1.6,.16);ck=At('studio','check');gr=At('studio','green');show(o+1.3,At('studio',2,.6),138,.36)
for i in range(int((ck-At('studio',2,.9))/.5)):tick(At('studio',2,.9)+i*.5,.35)
[put(X,bp(noise(.06),2500,8000)*hann(.06),ck+.2+i*.13,.12) for i in range(5)]
[ding(gr+i*.2,91,.25) for i in range(8)];applause(gr,2.4,.22);put(H,choir((60,64,67,72,76),2.2,.15,.6),gr,.5);jingle(gr+1.4,.1)
for i in range(9):t=At('studio',6,.1)+i*.5;t<At('studio',8,-.1) and tick(t,.35)
dead(At('studio',8,-.1),.45);w=At('studio',9);jingle(w,.13);applause(w,4.2,.22);show(w+1.4,End('studio')-.05,150,.55);clar(60,.25,.12,Ze('studio',10,.0));clar(55,.5,.12,Ze('studio',10,.28))
o=I('wake');[bird(o+x,.05,.4) for x in(.3,2.0)];put(M,bass(33,.5),At('wake',0,-.05),.4);dead(Ze('wake',1,.05),.5);plop(At('wake',1,-.3),.3,600);ding(Ze('wake',1,.4),84,.12)
o=I('end');pop_(o,o+4.3,124,1);kick(o+4.35,.6)
finish('V',{'S':165,'F':420,'P':340,'X':120,'Q':300},{'S':.1,'F':.35,'P':.4,'X':.3,'Q':.35},[(I('wake'),I('wake')+.3)])
