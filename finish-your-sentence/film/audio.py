from aya import *
M5=(0,5,7,0)
o=I('open');birds(o,End('open'),.02,2);strings(o,At('open','slam'),108,57,'maj',.55,0,M5);cut(At('open','slam'),End('open'));thud(At('open','slam'),1);knock(At('open','slam'),.7)
o=I('glass1');night(o,End('glass1'),.8);strings(o,End('glass1'),90,57,'min',.5,0);slurp(At('glass1','drink',.1),.3);acard('c1')
o=I('glass2');night(o,End('glass2'),.8);strings(o,End('glass2'),90,57,'min',.5,2)
atitle(I('title'),(.35,.85),57,'maj');strings(I('title')+1.2,End('title'),112,57,'maj',.9,1,M5)
o=I('yawn');song(o,End('yawn'),57,'min',88,.7);y=At('yawn','yawn');q=T(1.9);put(X,lp(np.tanh(2*np.sin(2*np.pi*np.cumsum(230+190*np.sin(np.pi*q/1.9))/SR)),1300)*hann(1.9)[:len(q)],y+.2,.14);leaves(y+.3,2,.06)
o=I('vine');hum((33,45,52,57,64),o,SX['vine']['dur'],.22,.6);rat(o,End('vine'),88,.08);[drum(o+.2+i*1.36,.5,56) for i in range(int(SX['vine']['dur']/1.36))];lights(o+.8,.05,9)
def rew(t,d=.9):[put(X,sweep(500+90*(i%5),900+90*(i%5),.06)*hann(.06)[:len(T(.06))],t+i*.07,.14) for i in range(int(d/.07))]
o=I('again');strings(o,At('again',2,-.1),108,57,'maj',.4,0,M5,rt=0);thud(Ze('again',1),.4);rew(At('again','rew'));hum((45,52,57,60),At('again',2),At('again','rew')-At('again',2),.14,.3);strings(At('again',3),Ze('again',4),72,57,'min',.4,0,rt=0);hum((45,52,57,60),At('again',5),End('again')-At('again',5),.16)
o=I('rest');rew(At('rest','rew2'),.8);hum((45,52,57,60,64),At('rest',0),At('rest',1)-At('rest',0),.12);hum((41,53,57,60,65),At('rest',1),End('rest')-At('rest',1),.24,.5);[put(H,nyl(m,2,2.5),At('rest',1,.3+i*.5),.13) for i,m in enumerate((72,69,65,64,65))]
o=I('want');cricket(o,At('want','up'));hum((45,52,57,60),o,At('want','up')-o,.13);u=At('want','up');[(whoosh(u+.2+i*.42,.12),drum(u+.45+i*.42,.4)) for i in range(6)];strings(u+.3,End('want'),100,57,'maj',.8,1,M5,mel=1);hum((45,57,61,64,69),u+.5,End('want')-u-.5,.16)
o=I('home');birds(o,End('home'),.05,1);creak(At('home','door',.1),.7,.12);h=At('home','hug');thud(h,.3);hum((45,57,61,64,69),h,End('home')-h,.22,.4);strings(h+.4,End('home'),80,57,'maj',.45,0,M5,rt=0,dr=.5);acard('c2',57,'maj')
o=I('sand');birds(o,End('sand'),.03,2);strings(o,End('sand'),104,57,'maj',.55,1,M5,mel=.6);tick(Ze('sand',0,.2),.4)
aend(57,'maj',ch=M5)
finish('V',{'B':195,'K':290,'P':145,'X':215,'Y':170},{'B':-.1,'K':.2,'P':.3,'X':-.3,'Y':-.4},[(At('open','slam',.35),End('open'))])
