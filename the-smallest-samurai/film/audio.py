from aya import *
M5=(0,5,7,0)
def shing(t,g=.12,p=0):put(X,(np.sin(2*np.pi*3100*T(.5))+.6*np.sin(2*np.pi*4270*T(.5)))*ex(.5,9),t,g*.5,p);put(X,bp(noise(.12),3000,11000)*hann(.12)[:len(T(.12))],t,g,p)
o=I('open');strings(o,Ze('open',1),90,57,'min',.5,0);strings(At('open',2),End('open'),90,57,'min',.5,0);slurp(At('open','drink',.1),.3)
atitle(I('title'),(.35,.85));strings(I('title')+1.2,End('title'),112,57,'min',.9,1);shing(I('title')+1.78,.2)
o=I('cold');hum((45,52,57,60),o,SX['cold']['dur'],.1);i=At('cold','ice');[ding(i+.05+k*.07,88+k*2,.06) for k in range(7)];[tick(i+.2+k*.09,.2) for k in range(13)];b=At('cold','boil');put(X,bp(noise(1.6),1500,9000)*hann(1.6),b-.2,.12);[plop(b+k*.16,.15,300+60*(k%4)) for k in range(8)];strings(At('cold',2),End('cold'),92,57,'maj',.4,0,M5)
o=I('grey');buzz(o,End('grey'),.05);strings(o,End('grey'),108,57,'min',.5,2,rt=0);[pop(At('grey',4,k*.05),.16) for k in range(20)]
o=I('hero');l=At('hero','land');buzz(o,At('hero','chop'),.03);put(X,sweep(1500,500,.35),l+.2,.08);tick(l+.55,.9);cut(l,l+1.4);hum((45,52,57,60),At('hero',0),At('hero','chop')-At('hero',0),.14);c=At('hero','chop');strings(c,c+2.5,144,57,'min',1.1,1,mel=1);[shing(c+.1+k*.11,.13,.6*np.sin(k)) for k in range(20)];dead(c+2.55,.4);knock(c+2.6,.6);strings(At('hero',4),End('hero'),92,57,'maj',.45,0,M5)
o=I('rope');wind(o,SX['rope']['dur'],.08);[tick(o+k*.5,.2) for k in range(int(SX['rope']['dur']*2))];w=At('rope','wob');creak(w,.8,.12);creak(w+.8,.8,.12);hum((45,52,57,60),o,At('rope',3)-o,.14);strings(At('rope',3,-.2),End('rope'),116,57,'maj',.9,1,M5,mel=1)
o=I('mum');hum((45,52,57,61),o,At('mum','let')-o,.13);strings(o,At('mum','let'),88,57,'maj',.35,0,M5,rt=0,dr=.4);u=At('mum','let');vision(u+.2,End('mum')-u-.2,57,'maj',.9,84);lights(u+.3,.06,10)
o=I('soup');strings(o,Ze('soup',2),100,57,'maj',.55,1,M5)
for q in('lol','lol2'):
    l=At('soup',q)
    for f,p in((250,-.4),(330,.2),(200,.5)):laugh(l+rg.uniform(0,.2),l+1.7,f,.1,p)
dead(At('soup',3,-.15),.3);strings(At('soup',4),End('soup'),92,57,'maj',.5,0,M5)
aend(57,'maj',ch=M5)
finish('V',{'H':175,'N':300,'D':210,'R':145,'G':120},{'H':-.15,'N':.3,'R':.35,'G':.2},[(At('soup',3,-.15),At('soup',3))])
