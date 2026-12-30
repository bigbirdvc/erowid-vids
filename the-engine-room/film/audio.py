"""The Engine Room: a heartbeat, a pop, and a brass-and-clockwork works band."""
from dmt import *
def band(a,b,bpm=112,g=1,root=48):   # works band: tuba, clogs, cornets
    bt=60/bpm/2;n=0;L=[0,4,7,12,7,4,9,7,5,9,12,9,7,4,2,0]
    while a+n*bt<b:
        t=a+n*bt;q=n%4;r=root+[0,0,5,7][(n//8)%4]
        if q==0:tuba(r-12,.24,t,.36*g)
        if q==2:tuba(r-5,.22,t,.28*g)
        if q in(1,3):put(M,bone(r+24),t,.1*g,-.3,b);tick(t,.4*g);put(M,bp(noise(.05)*ex(.05,60),900,3500),t,.16*g,.2,b)
        if n%2==0 or n%8==5:put(M,saw(root+12+L[(n//2)%16],.24,2300,7)+.6*glass(root+24+L[(n//2)%16],.24,9),t,.1*g,.25,b)
        n+=1
o=I('open');h=At('open','heart');s=At('open','smoke');c=At('open','crackle');p=At('open','pop');cricket(o,s);room(o,p,.012);t=h
while t<At('open',2,.9):heart(t,.85);t+=.46
[heart(At('open',2,1.1)+i*.85,.45) for i in range(2)];inhale(s,1.5,.12);exhale(s+1.6);r=np.random.default_rng(4);t=c-1.2
while t<p:put(X,bp(noise(.03)*ex(.03,120),1500,9000),t,.2+.35*max(0,(t-c)/1.6),r.uniform(-.6,.6));t+=r.uniform(.015,.09)
q=T(p-c+1.2);put(M,np.tanh(3*np.sin(2*np.pi*np.cumsum(30+16*(q/q[-1])**2)/SR))*(q/q[-1]),c-1.2,.22);popin(p,.9);thud(p,.6);bloom(p+.05,60,'maj',.14)
dtitle(I('title'),(.3,.95),48,'maj');band(I('title')+1.4,End('title'),126,.9)
o=I('dome');d=At('dome','drop');heaven(o,d-o,60,'lyd',.28);shimmer(o+.2,d-o-.3,60,'lyd',.06);[ratchet(o+.5+i*2.38/1,4,.05,.25,66) for i in range(4)];put(X,sweep(1300,160,1.5)*hann(1.5),d,.2);whoosh(d,.3,1.4)
o=I('works');k=At('works','touch');thud(o,.7);band(o+.3,k,112,.5);[tick(o+i*.268,.25) for i in range(int((k-o)/.268))];ding(At('works',0,-.1),84,.14);snort(At('works','sleep',.2),.12,1)
creak(k+.35,.4,.14);heaven(k+.5,3.1,64,'maj',.5);harp=[put(H,glass(note(64,'maj',i%12),1.8,2.2),k+.5+i*.085,.09,.7*np.sin(i)) for i in range(32)];wh=[whistle([88,92,95,92][i],.65,k+.8+i*.6,.05) for i in range(4)];put(X,sweep(700,200,.4)*hann(.4),k+3.25,.2);thud(k+3.6,.4);band(k+4.1,End('works'),104,.42)
o=I('gold');pad((48,55,60,64,67),o,End('gold')-o,.26,1.5,1.5);put(H,choir((55,60,64),End('gold')-o,2,1.5),o,.13);[heart(o+.4+i*1.05,.3) for i in range(9)];[put(H,glass(m,2.6,1.4),o+.5+i*1.18,.09) for i,m in enumerate((72,76,79,84,83,79,76,72))]
o=I('back');shimmer(o,5,60,'lyd',.05);cricket(o+3,End('back'));[tick(At('back','phone',.1)+i*.13,.3) for i in range(9)];r=At('back','rumble');q=T(1.1);put(X,lp(np.tanh(3*np.sin(2*np.pi*np.cumsum(62+28*np.sin(2*np.pi*3.1*q)+12*np.sin(2*np.pi*9*q))/SR)),420)*hann(1.1),r,.6)
o=I('toast');swing(o+.1,End('toast'),104,.4);c=At('toast','crunch');[put(X,bp(noise(.05)*ex(.05,50),900,7000),c+.12+i*.05,.5-.06*i) for i in range(5)];[put(X,bp(noise(.05)*ex(.05,50),700,4000),c+.6+i*.24,.22) for i in range(3)];ding(At('toast',0,-.1),91,.16);tuba(48,.14,Ze('toast',1,-.1),.3);tuba(60,.3,Ze('toast',1,.08),.3)
band(I('end')+.2,I('end')+4.4,120,.8)
finish('V',{'A':190,'X':430,'Y':380},{'A':-.2,'X':-.4,'Y':.35},[])
