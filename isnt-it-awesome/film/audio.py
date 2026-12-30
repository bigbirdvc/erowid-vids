"""Isn't It Awesome?: quiet woods, a modem, and a lady with a brass section."""
from dmt import *
def fan(t,g=.2,root=60):   # ta-daaa
    for q,ms,d in((0,(0,4,7),.14),(.17,(0,4,7),.14),(.34,(5,9,12),.2),(.58,(7,12,16),1.1)):
        for k in ms:put(H,saw(root+k,d+.25,2400,3),t+q,g*.5,.2*(k-7)/7);put(H,glass(root+12+k,d+.6,4),t+q,g*.35)
def woods(a,b):leaves_(a,b-a);t=a+.5
def leaves_(a,d,g=.03):put(X,bp(noise(d),2200,8000)*(.35+.65*np.maximum(0,np.sin(2*np.pi*.19*T(d)+1))**2)*np.minimum(1,T(d)/.4)*np.minimum(1,(d-T(d))/.2),a,g);[bird(a+.6+i*2.3,.035,.6*np.sin(i*2)) for i in range(int(d/2.4))]
o=I('open');q=At('open','go');leaves_(o,q-o+1,.035);folk(o+.2,q-.1,88,.3);inhale(q-.1,1);exhale(q+.95);creak(q+1.1,1.4,.07);takeoff(q+1.4,End('open')-q-1.4,60)
dtitle(I('title'),(.3,.85),60,'maj');fan(I('title')+1.5,.22,60)
o=I('race');z=At('race','zoom');hyper(o,z,152,57,'lyd',.9,2);whoosh(o,.2,.8);[creak(o+1.3+i*1.83,.35,.08) for i in range(6)];whoosh(z,.4,1.2);put(X,sweep(300,1800,1.1)*hann(1.1),z,.12)
o=I('lost');h=At('lost','hum');m=At('lost','modem');leaves_(o,h-o,.035);inhale(At('lost','go2'),1);exhale(At('lost','go2',1.1));dur=m-h
x=T(dur+.9);put(M,(np.tanh(2*np.sin(2*np.pi*46*x))+.5*np.sin(2*np.pi*92.6*x))*np.minimum(1,x/1.2)*(.7+.3*np.sin(2*np.pi*5*x)),h,.17)
r=np.random.default_rng(5);t=m
while t<m+2.35:   # modem
    dd=r.uniform(.05,.16);f=r.choice([980,1180,1650,1850,2100,2250,1200,2400]);put(X,np.sign(np.sin(2*np.pi*f*T(dd)))*.3+bp(noise(dd),900,3200)*.6,t,.15+.06*(t-m),r.uniform(-.5,.5));t+=dd
put(X,sweep(80,900,2.3)*np.minimum(1,T(2.3)/1),m,.2)
o=I('room');f=At('room','fin');l=At('room','leap');rs=At('room','rise');lo=At('room','loops');put(H,glass(84,2.4,2),o+.9,.1);shimmer(o+1.4,f-o-1.4,60,'lyd',.05);water(f,l-f,.1);[plop(f+.6+i*1.5,.2,300) for i in range(3)];plop(l-.02,.6,240);whoosh(l,.25,1);bloom(l+.9,60,'maj',.14);hyper(l+1.1,rs,118,60,'maj',.5);put(X,lp(noise(1.3),260)*hann(1.3),rs,.8);fan(rs+1.15,.25,60);hyper(At('room',4),lo,118,60,'maj',.45);hyper(lo,lo+2.6,150,60,'lyd',1);[whoosh(lo+.1+i*.62,.2,.6) for i in range(4)];hyper(lo+2.6,At('room','both'),118,60,'maj',.45);b=At('room','both');fan(b-.1,.28,60);hyper(b+.9,End('room'),140,60,'maj',.9)
o=I('woods');leaves_(o,11,.035);folk(o+1,Ze('woods',3),88,.25);put(H,glass(84,2,2.5),Ze('woods',3,.35),.06);dcard('c1',60,'maj')
o=I('fruit');folk(o+.2,Ze('fruit',1),88,.35);b=Ze('fruit',2,.1);[put(X,bp(noise(.1),900,3000)*hann(.1),b+.1+i*.01,.0) for i in(0,)];bloom(b+.1,60,'maj',.13);fan(Ze('fruit',3,-.2),.14,60)
fan(I('end')+.2,.2,60);hyper(I('end')+1.3,I('end')+4.4,118,60,'maj',.8)
finish('V',{'D':190,'L':270,'B':520},{'D':-.2,'L':.25,'B':.4},[])
