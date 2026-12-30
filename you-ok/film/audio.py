from aya import *
o=I('open');engine(o,2.4,.25);[put(X,lp(noise(.1)*ex(.1,30),900),o+x,.5) for x in np.arange(.1,2,.17)];strings(o+.1,End('open'),104,57,'min',.8);creak(o+2.2,.6,.1)
o=I('hut');rat(o,At('hut','drink'),96,.06);hum((45,52,57,60),o,SX['hut']['dur'],.13);slurp(At('hut','drink',.1),.3);strings(At('hut',1),End('hut'),92,57,'min',.5);frogs(o,End('hut'),.02)
atitle(I('title'),(.35,.9));strings(I('title')+1.2,End('title'),112,57,'min',.9,1);acard('c1')
o=I('lie');song(o,Ze('lie',1),57,'min',92,1);lights(o+.3);dead(Ze('lie',1,.1),.3);whistle(76,.9,At('lie',2),.05);song(At('lie',3),End('lie'),57,'min',92,1)
o=I('ask');strings(o,Ze('ask',3),88,57,'min',.5,1,rt=0);laugh(Ze('ask',2,.05),At('ask',3),180,.1);slurp(At('ask','again',.1),.3)
def woof(t,f=240,g=.3,pan=0):put(X,lp(np.tanh(4*sweep(f*1.5,f*.7,.13)),1500)*hann(.13)[:len(T(.13))],t,g,pan);put(X,bp(noise(.08)*ex(.08,40),500,2500),t,g*.5,pan)
o=I('dogs')
for i in range(44):
    q=o+i*.17+rg.uniform(0,.1)
    if q<End('dogs')-.4:woof(q,float(rg.choice([180,260,340,460])),.26 if q<o+1.8 else .1,float(rg.uniform(-.8,.8)))
[drum(o+i*.33,.3,70) for i in range(int(SX['dogs']['dur']/.33))]
o=I('talk');dead(o+.1,.4);room(o,End('talk'),.012);frogs(o+1,End('talk'),.018);strings(At('talk',2),Ze('talk',5),84,57,'dor',.55,2);hum((45,52,57,62,66),At('talk',6),End('talk')-At('talk',6),.18,.5)
o=I('light');vision(o,SX['light']['dur'],57,'maj',1);b=At('light','back');whoosh(b,.25,.8);put(X,sweep(900,180,.8)*hann(.8)[:len(T(.8))],b,.1)
o=I('dawn');birds(o,End('dawn'));strings(o,Ze('dawn',1),92,57,'maj',.7,1,(0,5,7,0),mel=1);dead(Ze('dawn',2,.1),.25);woof(End('dawn')-.35,300,.22);twinkle(At('dawn',4),5)
aend(57,'maj',ch=(0,5,7,0))
finish('V',{'N':210,'F':300,'M':150},{'N':.2,'F':.35,'M':-.3},[(Ze('lie',1,.1),At('lie',2)),(Ze('dawn',2,.1),At('dawn',3))])
