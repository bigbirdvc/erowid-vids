"""Paydirt: a big slow wobble heard first through a wall, then through a door, then in person."""
from mush import *
def club(a,b,bpm=132,g=1,muf=0,mel=1):
    """the DJ's track; muf: heard through a wall"""
    global M
    keep=M;import snd;tmp=new();snd.M=tmp;bt=60/bpm;n=0
    while a+n*bt<b:
        t=a+n*bt;r=[33,33,36,31][(n//8)%4];kick(t,.62,b);n%2 and snare(t,.24,b);hat(t+bt/2,.16,b)
        q=T(bt);ph=2*np.pi*hz(r)*q;x=np.tanh(3*sum(np.sin(h*ph)/h for h in range(1,12)));lf=.5-.5*np.cos(2*np.pi*[2,3,4,2][n%4]*q/bt);snd.put(tmp,(lp(x,220)*.8+bp(x,240,900)*lf*1.2)*np.minimum(1,(bt-q)/.02),t,.34,0,b)
        if mel:
            for i,m in enumerate(((57,60,64),(57,60,64),(60,64,67),(55,59,62))[(n//8)%4]):
                if n%4 in(0,3):snd.put(tmp,kal(m+12,.6,7),t+i*.0+bt*(.5 if n%4==3 else 0),.12,.3*i-.3,b)
        n+=1
    snd.M=keep;i,j=int(a*SR),min(N,int(b*SR)+100);seg=tmp[i:j]
    if muf:seg=np.stack([lp(seg[:,c],170) for c in(0,1)],1)*1.5
    keep[i:j]+=seg*g
o=I('open');wood(o+.2,Ze('open',6),88,57,'dor',.5,1,.5);[gulp(x,.45) for x in(At('open',1,1.1),At('open',2,.6),At('open',4,1.3),At('open',4,1.7),At('open',5,1.4))];dead(Ze('open',6),.4);[tick(Ze('open',6,.2+i*.5),.7) for i in range(3)];wood(At('open',7,-.05),End('open'),88,57,'dor',.6,3,.6)
o=I('title');riser(o,.4,.2);thud(o+.4,1.0);wub(o+.5,o+3.2,132,.75,33);mcard('c1',57,'min')
o=I('floor');t=At('floor','tree');w=At('floor','wob');club(o,w,132,.62);applause(o,1.5,.05);hum((45,57,60,64),t,6,.14,1.2);[grow(t+i*.3,.12,130+20*i) for i in range(7)];twinkle(At('floor',4,-.2),9,69,'min',.06);q=T(1.6);club(w,End('floor'),104,.6);put(X,sweep(300,80,1.6)*hann(1.6),w,.2)
o=I('aid');d=At('aid','door');club(o,d+.2,132,.42,1);room(o,End('aid'),.014);tick(d+.2,.7);creak(d+.25,.5,.08);club(d+.35,End('aid'),132,.34,0,1);hum((45,57,60,64,69),d+.6,End('aid')-d-.6,.16,.8);put(H,kal(88,2,2.4),d+1.9,.14)
o=I('feet');club(o,End('feet'),132,.4,0);[step(o+i*.35,0,.4) for i in range(5)];[put(M,bone(69+i%4*3),At('feet',1)+i*.227,.14,.4) for i in range(19)]
o=I('drop');r=At('drop','rise');da=At('drop','dance');bo=At('drop','boom');club(o,r,132,.5);riser(r,2.6,.3);thud(r+2.7,1.2)
hum((45,52,57,60,64,69),r+2.7,da-r-2.7,.2,.4);[drum(r+2.7+i*60/66,.6,55) for i in range(int((da-.6-r-2.7)/(60/66)))]
for a,b in((da,At('drop',7,-.1)),(bo,End('drop'))):
    thud(a,1.2);wub(a,b,132,.8,33);hum((57,60,64,69,72),a,b-a,.24,.1,.2);bt=60/132;L=[81,84,88,84,86,83,79,76];n=0
    while a+n*bt/2<b:put(H,kal(L[(n//2)%8]-(12 if n%2 else 0),.9,6),a+n*bt/2,.12,.6*np.sin(n));n+=1
hum((45,57,60,64),At('drop',7,-.1),bo-At('drop',7),.12,.2);[drum(At('drop',7)+i*60/66,.5,55) for i in range(6)]
o=I('street');club(o,End('street'),132,.22,1);wind(o,12,.03);wood(At('street',3,-.2),Ze('street',5),80,57,'maj',.55,1,.2,1);engine(o+.2,2.5,.08);club(At('street',6,-.2),End('street'),132,.3)
o=I('end');club(o,o+4.6,132,.85);twinkle(o+.5,12,69,'min',.07,.2)
finish('V',{'R':290,'H':150,'F':250,'M':330,'S':420},{'R':0,'H':-.25,'F':.25,'M':.3,'S':.4},[])
