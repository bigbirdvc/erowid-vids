from aya import *
def ribbit(t,g=.3,f=230,pan=0):
    for i,k in enumerate((1,1.45)):q=T(.15);put(X,bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(f*k*(1+.3*q/.15))/SR))*(.55+.45*np.sign(np.sin(2*np.pi*62*q))),250,2600)*hann(.15)[:len(q)],t+i*.17,g,pan)
o=I('open');birds(o,End('open'),.05,1);strings(o+.1,Ze('open',0),100,57,'maj',.6,0,(0,5,7,0));dead(At('open',1),.4);acard('c1',57,'maj')
o=I('yes');birds(o,End('yes'),.04,1.4);strings(o,End('yes'),92,57,'min',.55,0)
o=I('walk');night(o,End('walk'),1);[step(o+i*.38,.2,.3) for i in range(3)];hum((45,52,57,60),o,SX['walk']['dur'],.15);creak(o+.3,.7,.05);giggle(At('walk',0,1.4),End('walk')-.2,.04,300)
atitle(I('title'),(.35,.9),57,'maj');strings(I('title')+1.2,End('title'),116,57,'maj',.9,1,(0,5,7,0));ribbit(I('title')+2,.4)
o=I('glass');frogs(o,End('glass'),.03);strings(o,End('glass'),88,57,'min',.45,2,rt=0);slurp(At('glass','drink',.1),.3)
o=I('swish');s=At('swish','stop');rat(o+.2,s,92,.2);whis(o+.4,s,69,'min',92,.06);hum((45,52,57,60),o+1.5,s-o-1.6,.16);cut(s,s+1);song(s+1.05,End('swish'),57,'min',92,1.3)
o=I('mates');vision(o,SX['mates']['dur'],57,'maj',.75,96);rat(o,End('mates'),92,.06)
o=I('choir');frogs(o,At('choir',1,-.1),.13,.25);frogs(At('choir',1),End('choir'),.03,.9);hum((45,57,64,69,73),o,SX['choir']['dur'],.18,.6)
for i,m in enumerate([69,73,76,81,80,76,73,71]*5):
    if o+.3+i*.42<End('choir'):put(H,kal(m,1.6,3),o+.3+i*.42,.06,.5*np.sin(i))
ribbit(At('choir',5,-.05),.25)
o=I('down');wind(o,1.4,.2);put(X,sweep(1100,200,1.4),o,.1);crash(o+1.42,.4);[tick(o+1.6+i*.13,.15) for i in range(5)];strings(At('down',0),End('down'),88,57,'min',.5,2)
o=I('leg');night(o,End('leg'),1.1);strings(o,At('leg','look'),84,57,'min',.45,0,rt=0);dead(At('leg','look'),.3);pop(At('leg','look',.1),.4);twinkle(At('leg',1),6);strings(At('leg',3),Ze('leg',5),92,57,'maj',.45,1,(0,5,7,0));ribbit(End('leg')-.55,.3)
aend(57,'maj',ch=(0,5,7,0))
finish('V',{'C':170,'J':140,'O':210},{'C':.1,'J':-.3,'O':.3},[(s,s+1)])
