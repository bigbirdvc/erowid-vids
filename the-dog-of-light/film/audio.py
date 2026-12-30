from aya import *
o=I('open');strings(o+.1,End('open'),94,57,'maj',.6,0,(0,5,7,0))
o=I('birds');rain(o,SX['birds']['dur'],.02);birds(o,End('birds'),.05,.8);strings(o,End('birds')-1.3,108,57,'maj',.7,1,(0,5,7,0),mel=.6);birds(At('birds','tweet'),End('birds'),.09,.25)
atitle(I('title'),(.35,.9),57,'maj');strings(I('title')+1.2,End('title'),112,57,'maj',.9,1,(0,5,7,0))
o=I('mug');hum((45,52,57,61),o,SX['mug']['dur'],.12);slurp(At('mug','drink',.1),.3);dead(At('mug','sick',-.15),.4);blurgh(At('mug','sick',.1),.4,1,210,.4)
o=I('cats');strings(o,End('cats'),84,57,'dor',.6,2);lights(o+.4,.04)
def meow(t,p=0):put(X,lp(np.tanh(2*np.sin(2*np.pi*np.cumsum(620+260*np.sin(np.pi*T(.5)/.5))/SR)),2400)*hann(.5)[:len(T(.5))],t,.07,p)
meow(o+.5,-.5);meow(At('cats',1,-.4),.5)
o=I('creek');stream(o,SX['creek']['dur'],.05);night(o,End('creek'),.8);strings(o,At('creek','dog'),88,57,'maj',.5,1,(0,5,7,0));d=At('creek','dog');lights(d,.08,10,69);hum((57,64,69,73,76),d,End('creek')-d,.2,.6);[put(H,kal(m,2,3),d+1.2+i*.62,.06,.5*np.sin(i)) for i,m in enumerate([81,85,88,85,78,81,85,83]*3) if d+1.2+i*.62<End('creek')]
o=I('loo');blurgh(o+.2,.45,2,190);room(o,At('loo','prince'),.012);p=At('loo','prince');q=At('loo','cut');vision(p,q-p,57,'maj',1);birds(p,q,.04,1);cut(q-.02,q+.3);dead(q,.4);strings(At('loo',5),End('loo'),88,57,'maj',.5)
o=I('stick');hum((45,52,57,60),o,At('stick','drop')-o,.13);d=At('stick','drop');knock(d+.6,.5);tick(d+.75,.4);lights(At('stick',6,-.3),.07,10);strings(At('stick',6),At('stick','throw'),100,57,'maj',.7,1,(0,5,7,0),mel=.8);whoosh(At('stick','throw'),.3,.8);whistle(88,.5,At('stick','throw',.2),.05)
aend(57,'maj',ch=(0,5,7,0))
finish('V',{'S':200,'E':310},{'S':-.15,'E':.2},[(At('loo','cut',-.05),At('loo','cut',.2))])
