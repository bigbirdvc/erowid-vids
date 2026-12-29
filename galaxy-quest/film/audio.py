"""Galaxy Quest: a music-box lullaby for something very small, that turns out to be very big."""
from snd import *
def box(m,d=1.6,k=3):q=T(d);f=hz(m);return(np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*3.01*q)*ex(d,9)+.15*np.sin(2*np.pi*f*6.2*q)*ex(d,22))*ex(d,k)
LUL=[(0,76,1),(1,79,.5),(1.5,83,1.5),(3,81,1),(4,79,1),(5,76,.5),(5.5,74,1.5),(7,71,1),(8,72,1),(9,76,.5),(9.5,79,1.5),(11,78,1),(12,76,2),(14,71,2)]
LC=[((52,59,64,67),40),((50,57,62,66),38),((48,55,60,64),36),((47,54,59,63),35)]
def lull(a,b,bpm=84,g=1,full=0,oct=0):   # tune + slow chords
    bt=60/bpm;bar=16*bt;k=0
    while a+k*bar<b:
        o_=a+k*bar
        for q,m,d in LUL:
            if o_+q*bt<b-.1:put(H,box(m+oct,1.8),o_+q*bt,.15*g,.2*np.sin(m));full and put(H,box(m+12,1.4),o_+q*bt,.06*g,-.3)
        for i,(c,bs) in enumerate(LC):
            t=o_+i*4*bt
            if t<b-.3:
                d=min(4*bt+.4,b-t);pad(c,t,d,.13*g*(1+full),.5,.4)
                for j in range(8):
                    if t+j*bt/2<b-.1:put(M,pluck(c[j%4]+(12 if j>3 else 0),1.2,3.4),t+j*bt/2,.08*g,.5*np.sin(j))
                if full:put(M,bass(bs,1.6),t,.45*g,0,b);put(H,choir(tuple(m+12 for m in c),d,.8,.5),t,.2*g)
        k+=1
def pulse(a,b,bpm=112,g=1):   # student-night synth
    bt=60/bpm/2;n=0
    while a+n*bt<b:
        q=n%16;t=a+n*bt;c,bs=LC[(n//16)%4];put(M,saw(bs,bt*.9,480,5),t,.3*g,0,b);put(M,lp(saw(c[[0,1,2,3,2,1,3,2][n%8]]+12,.2,2000,12),3000),t,.08*g,.5*np.sin(n),b)
        if q%4==0:kick(t,.32*g,b)
        if q%8==4:snare(t,.16*g,b)
        if q%2:hat(t,.08*g,b)
        n+=1
o=I('open');pulse(o+.2,At('open','eat',-.05),112,.62);[gulp(At('open','eat',.55+i*.13),.45) for i in range(5)]
o=I('title');riser(o,.5,.2);thud(o+.5,.8);thud(o+1.0,.9);pulse(o+.5,o+3.2,124,1.1);[put(H,box(m),o+1.0+i*.09,.13) for i,m in enumerate((76,79,83,88,91,95))];cardhit('c1',(71,76,79),40)
o=I('campus');b=At('campus','blow');cricket(o,b);pulse(o+.1,b-.1,112,.35);put(X,bp(noise(1.3),500,3000)*hann(1.3),b,.12);[pop(b+.3+i*.13,.16) for i in range(9)];[put(H,box([88,91,95,93,86][i%5],.8,6),b+.2+i*.17,.05) for i in range(12)]
[pop(b+2.6+h*.27,.22) for h in range(8)];cricket(At('campus',2),End('campus'))
o=I('dark');c=At('dark','crack');p=At('dark','pour');put(X,lp(noise(c-o),160),o,.12);[plop(o+x,.12,600) for x in(.6,4.6,7.6)];[tick(o+x,.25) for x in(.35,.5,.62,.8,.9)]
for x in(.12,.3,.55,.75,.95):tick(c+x,.9);put(X,bp(noise(.08)*ex(.08,40),1200,6000),c+x,.6)
for i in range(20):put(H,box([64,67,71,76,79,83][i%6],1.4,4),c+.4+i*.34,.07,.6*np.sin(i))
pad((52,59,64,67),c+.4,End('dark')-c-.4,.13,1,.6);[plop(p+.2+i*.17,.28,300+40*(i%4)) for i in range(12)];[ding(p+.35+i*.38,[88,91,95,98,100][i],.1) for i in range(5)]
o=I('hands');lull(o+.3,End('hands')-.4,84,.8);riser(o+.4,2.1,.06)
[pop(At('hands',i)-.05,.12) for i in(0,2,3,5,6,8,10,11)]
o=I('paint');lull(o,End('paint')-.3,112,1.15,1);[ding(o+.2+i*.24,[88,91,95,98,100,103][int(h_)],.045) for i,h_ in enumerate(rg.integers(0,6,22))];whoosh(o+3.5,.25,1.4)
o=I('creek');l=At('creek','let');s=At('creek','shoes');put(X,(bp(noise(24),300,1800)*(.6+.4*np.sin(2*np.pi*.7*T(24)))),o,.045,0,End('creek'));cricket(o,At('creek',1,-.2))
for i in range(12):
    t=At('creek',1,-.3)+i*.62
    if t<l-.2:put(H,box([76,79,83,81,79,76,74,71,72,76,79,78][i],2,2.4),t,.12)
pad((48,55,60,64),At('creek',1,-.3),l-At('creek',1,-.3),.12,1,.4);riser(l-.5,.5,.12);lull(l,s-.1,92,1.35,1);[ding(l+.5+i*.3,[91,95,98,100,103,107][i%6],.05) for i in range(20)]
clar(64,.5,.14,Ze('creek',6,-.05));clar(59,.9,.16,Ze('creek',6,.4));plop(s+.3,.3,240);cardhit('c2',(72,76,79),36)
o=I('grad');c=At('grad','clap')
fanfare(o+.05,.16,((60,64,67),(64,67,72),(67,72,76),(72,76,79)),.13);[bird(o+x,.05,.5) for x in(1.8,6.5)]
for i in range(int(4.8/.09)):put(X,bp(noise(.05)*ex(.05,60),900,5000),c+.05+i*.09+rg.uniform(0,.06),.3*(1 if i*.09<2.6 else max(0,1-(i*.09-2.6)/2.2)),rg.uniform(-.7,.7))
l=At('grad',2,-.3);lull(l,End('grad')-.2,84,.8)
o=I('end');lull(o,o+4.4,132,1.1,1)
finish('V',{'B':300,'M':160,'K':215,'W':270,'D':330,'E':120},{'B':-.2,'M':0,'K':-.1,'W':.25,'D':.35,'E':.3},[(I('dark'),I('dark')+.4)])
