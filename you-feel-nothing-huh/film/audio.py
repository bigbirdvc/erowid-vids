from aya import *
M5=(0,5,7,0)
o=I('open');cricket(o,End('open'));strings(o+.1,End('open'),96,57,'maj',.6,0,M5)
for c,s in(('c1','two'),('c2','three')):acard(c,57,'maj');cricket(I(s),End(s));strings(I(s),End(s),96,57,'maj',.5,0,M5);gulp(End(s)-.35,.5)
atitle(I('title'),(.35,.85,1.7),57,'maj');strings(I('title')+1.2,End('title'),116,57,'maj',.8,1,M5)
o=I('stars');cricket(o,At('stars','hit'));h=At('stars','hit');cut(h-.05,h);whoosh(h,.35,1);vision(h+.1,End('stars')-h-.1,57,'lyd',.9,116);l=At('stars','legs');put(X,np.sin(2*np.pi*np.cumsum(180+500*T(1)+90*np.sin(2*np.pi*14*T(1)))/SR)*ex(1,3),l+.2,.2)
o=I('grass');leaves(o,SX['grass']['dur'],.05);cricket(o,End('grass'));hum((45,52,57,61,64),o,SX['grass']['dur'],.17,.8);strings(o+.4,End('grass'),80,57,'maj',.45,2,M5,rt=0,dr=0)
o=I('dads');vision(o,SX['dads']['dur'],57,'dor',.7,100,3);[put(X,sweep(500-i*20,430-i*20,.12)*hann(.12),o+.2+i*.09,.06,.6*np.sin(i)) for i in range(11)]
o=I('melt');hum((40,47,52,55),o,At('melt',1)-o,.24,.4);heart(o+.3);heart(o+1.1);b=Ze('melt',3,.1);hum((45,52,57,61),At('melt',1),b-At('melt',1),.17);squelch(o+1.8,.2);vision(b,End('melt')-b,57,'maj',1.1,112);lights(b,.07,12)
o=I('hug');hum((45,57,61,64,69),o,At('hug',2,-.3)-o,.24,.5);twinkle(o+.4,8);dead(At('hug',2,-.3),.25);cricket(At('hug',2),End('hug'));strings(At('hug',5),End('hug'),120,57,'maj',.9,1,M5,mel=1)
o=I('home');birds(o,End('home'),.04,1.6);strings(o,Ze('home',2,.1),92,57,'maj',.5,0,M5);dead(Ze('home',2,.1),.25);strings(At('home',4),End('home'),92,57,'maj',.5,0,M5)
aend(57,'maj',ch=M5)
finish('V',{'L':215,'R':300,'P':150,'Q':260,'K':290},{'L':-.15,'R':.25,'P':.3,'Q':.25,'K':.2},[(Ze('home',2,.1),At('home',3))])
