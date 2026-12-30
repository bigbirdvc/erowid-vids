from aya import *
M5=(0,5,7,0)
def doom(a,b,bt=.42,g=.6):
    n=0
    while a+n*bt<b:drum(a+n*bt,g*(1.2 if n%4==0 else .8),62 if n%2==0 else 80);n+=1
def ooh(a,d,g=.1):   # wordless low voices on the CD
    q=T(d)
    for m,p in((45,-.2),(52,.1),(57,.3)):put(X,lp(np.tanh(1.6*np.sin(2*np.pi*np.cumsum(hz(m)*(1+.008*np.sin(2*np.pi*4*q)))/SR)),700)*(.6+.4*np.sin(2*np.pi*1.19*q))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.2),a,g,p)
for s in('open','fire','drums','rice','forget','horse'):waves(I(s),SX[s]['dur'],.06)
o=I('open');gulls(o+.6);strings(o,Ze('open',2),92,57,'maj',.55,1,M5);dead(At('open',3),.25)
o=I('fire');cricket(o,End('fire'));tick(At('fire','music',.2),.7);strings(At('fire','music',.4),End('fire'),100,57,'maj',.6,1,M5)
atitle(I('title'),(.35,.85),57,'maj');strings(I('title')+1.2,End('title'),116,57,'maj',.9,1,M5)
o=I('drums');v=At('drums','dive');doom(o,v,.42,.7);ooh(o,v-o,.2);whoosh(v+.1,.25,.4);thud(v+.5,.8);doom(v+.6,Ze('drums',3),.42,.25);ooh(v+.6,Ze('drums',3)-v-.6,.07);cut(Ze('drums',3),At('drums',4));doom(At('drums',4),End('drums')-.4,.42,.2);tick(End('drums')-.35,.7);acard('c1',57,'maj')
o=I('rice');cricket(o,At('rice','hit'));h=At('rice','hit');vision(h+.3,End('rice')-h-.3,57,'maj',1.1,120);lights(h+.3,.08,14)
o=I('dance');strings(o,At('dance',1),126,57,'dor',1.1,1,mel=1);doom(o,At('dance',1),.476,.4);hum((45,52,57,61),At('dance',1),At('dance','pull')-At('dance',1),.17,.4);p=At('dance','pull');squelch(p+.5,.9);pop(p+.6,.6)
o=I('forget');lights(o+.3,.07,10);cut(Ze('forget',1),End('forget'));[tick(Ze('forget',1,.2+i*.6),.3) for i in range(3)];cricket(Ze('forget',1),End('forget'))
o=I('horse');gulls(o+.4);[knock(o+.15+i*.22,.3) for i in range(7)];strings(At('horse',1),Ze('horse',5),84,57,'maj',.5,0,M5);dead(Ze('horse',5,.1),.3);strings(At('horse',6),At('horse',11,-.2),96,57,'maj',.55,1,M5);e=At('horse','eat');[put(X,bp(noise(.09)*ex(.09,30),700,5000),e+.3+i*.2,.4) for i in range(7)];doom(At('horse',11,-.1),End('horse'),.42,.35);ooh(At('horse',11,-.1),End('horse')-At('horse',11,-.1),.07)
aend(57,'maj',ch=M5)
finish('V',{'J':200,'B':165},{'J':-.2,'B':.2},[(Ze('horse',5,.1),At('horse',6))])
