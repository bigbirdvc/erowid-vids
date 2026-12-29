"""Captain Acid Hat: seaside surf guitar, and a naval fanfare whenever the Captain is on form."""
from snd import *
def navy(t,g=.22):fanfare(t,g,((60,64,67),(60,64,67),(67,71,74),(72,76,79)),.13);[snare(t+i*.065,.1) for i in range(6)]
# morning at the festival
o=I('open');folk(o+.2,At('open','crunch'),112,.8,mel=[0,0,76,0,79,0,76,0,74,0,72,0,71,0,0,0]);[bird(o+x,.05,p) for x,p in((.5,.5),(3.1,-.4))]
c=At('open','crunch')
for i in range(9):tick(c+.05+i*.11,.7);put(X,bp(noise(.05)*ex(.05,50),900,5000),c+.05+i*.11,.4,.6*np.sin(i*2))
wind(c+1.1,2.6,.03)
o=I('title');thud(o+.4,.6);thud(o+.8,.8);surf(o+.05,o+3.1,176,1);waves(o,3.4,.08);navy(o+1.05,.2);cardhit('c1',(67,71,74),43)
# beach
o=I('beach');waves(o,SX['beach']['dur'],.1);gulls(o+1.2);gulls(o+9.5,.04,-.4);z=At('beach',2,-.25)
surf(o+.1,z,150,.55);dead(z+.03,.4);[ding(o+.7+i*.33,[91,96,93,98][i%4],.035) for i in range(7)]
for i,m in enumerate((72,76,79,84)):put(H,vibe(m,1.4,3),z+.3+i*.12,.12)
surf(At('beach',5,-.4),End('beach'),150,.55)
# forest: dreamy, then nettles
o=I('forest');pad((53,57,60,64,67),o,At('forest','ow1')-o,.2,.6,.05)
for i in range(int((At('forest','ow1')-o)/.24)):put(H,vibe([77,81,84,88,86,84][i%6],1.2,4),o+i*.24,.06,.6*np.sin(i))
for k in('ow1','ow2'):t=At('forest',k);put(X,sweep(300,1500,.16)*hann(.16),t,.5);[tick(t+i*.03,.5) for i in range(5)];put(X,sweep(1200,500,.2)*hann(.2),t+.35,.2)
[bird(o+x,.05,.3) for x in(1,2.6,7.4,9.6)]
# the hat
o=I('hat');waves(o,SX['hat']['dur'],.07)
for i in range(3):tick(Ze('hat',i,-.25),.5);put(M,pluck([57,60,64][i],.7,5),At('hat',i),.25)
folk(o+.1,At('hat','on'),96,.35);w=At('hat','wake');whoosh(At('hat','on')+.05,.3,.45);pop(At('hat','on')+.5,.6);riser(At('hat','on')+.6,.4,.2);navy(w+.1,.34);thud(w+.1,.6)
pad((48,55,60,64,67),w+.6,6,.14,.4,1.2);navy(Ze('hat',6,-.3),.24);swing(At('hat',8,-.2),At('hat',10,-.2),110,.45,1,0)
surf(At('hat',10),End('hat'),168,.6);[put(X,bp(noise(.5),500,2500)*hann(.5),At('hat',11)+.1,.25)]
# leap
o=I('leap');waves(o,SX['leap']['dur'],.08);L_=At('leap','leap')
for i in range(int((L_-o)/.12)):snare(o+i*.12,.05+.05*(i*.12/(L_-o)))
surf(L_,End('leap'),184,.8)
for x in(.0,.15,.35,.59,.74,.94,1.18,1.33,1.55):put(X,sweep(220,700,.2)*hann(.2),L_+x,.3);[step(L_+x+.55,0,.4) for x in(0,.15,.35,.59)]
plop(L_+1.8,.8,240);put(X,bp(noise(.7)*ex(.7,6),500,6000),L_+1.82,.5)
# cabin
o=I('cabin');n=At('cabin','inside');wind(o,n-o,.1);pad((38,45,51,56),o,n-o,.3,.8,.1);creak(o+.6,1.2,.16);creak(n-1.0,.9,.16);[bone and put(M,bone(m),o+.4+i*.5,.12) for i,m in enumerate((62,61,56,62,61,57,62,61))]
step(n+.1,0,.6);room(n,End('cabin'),.012);snip(At('cabin',2,-.2),.7)
clar(57,.4,.13,Ze('cabin',4,.02));clar(53,.8,.13,Ze('cabin',4,.42));put(X,bp(noise(.3),1200,6000)*hann(.3),At('cabin','note')+.1,.25)
for i in range(16):
    t=At('cabin',5)+i*.62
    if t<At('cabin',9):put(M,pluck([50,57,53,56][i%4],.6,6),t,.2)
navy(Ze('cabin',9,-.05),.2);cardhit('c2',(64,62,57),45)
# bluff
o=I('bluff');wind(o,SX['bluff']['dur'],.04);reggae(o+.1,At('bluff','arm',-.6),70,.6);t=At('bluff','arm');dead(t-.55,.5)
q=T(1.2);put(X,bp(noise(1.2),2500,10000)*np.minimum(1,q/.05)*(1.2-q)/1.2,t,.35);[tick(t+rg.uniform(0,1.1),.4) for _ in range(14)]
for i,m in enumerate((53,57,60,64,65,64,60,57,53,57,60,65,69,72)):put(M,pluck(m,1.3,3),At('bluff',7)+i*.44,.17)
pad((53,57,60,64),At('bluff',7),6.4,.16,1,.4);clar(72,1.0,.1,At('bluff',9));clar(74,.6,.1,At('bluff',9,1.0));clar(77,1.6,.12,At('bluff',9,1.6))
o=I('sleeve');waves(o,7.3,.08);plop(o+.2,.9,260);plop(o+.7,.7,300);[plop(o+.35+i*.12,.3,400+40*i) for i in range(5)];whoosh(o+1.45,.35,.7);pop(o+2.1,.5);navy(o+2.25,.2);folk(At('sleeve',0),End('sleeve'),112,.6)
# cabin, happy
o=I('cabin2');[bird(o+x,.06,p) for x,p in((.4,.5),(3.2,-.5),(8,.4))];w=At('cabin2','write')
folk(o+.1,w,108,.7,mel=[76,0,79,0,84,0,79,0,77,0,81,0,79,0,0,0]);scribble(w,w+1.2,.4);folk(At('cabin2',3),End('cabin2'),108,.5)
# nude beach
o=I('nude');waves(o,SX['nude']['dur'],.08);s=At('nude','see',-.1)
folk(o,s,126,.9,mel=[84,0,83,84,86,0,84,0,81,0,79,81,83,0,79,0],drums=1);dead(s,.6);gulls(s+.5,.05)
clar(60,.2,.14,At('nude','pan')+.1);bossa(At('nude','pan')+.1,At('nude','sign'),124,.8);dead(At('nude','sign'),.5);ding(At('nude','sign')+.2,76,.2)
gulls(Ze('nude',3,.1),.05,-.4);tuba(45,.4,Ze('nude',4,.05),.35);clar(53,.5,.12,Ze('nude',5,.02));f=At('nude','off')
snare(f+.1,.2);navy(f+.35,.3);surf(f+.95,End('nude'),180,.9);whoosh(f+.95,.5,.6);applause(f+1.0,1.8,.2)
o=I('end');surf(o,o+4.3,164,.8);put(M,strumend:=bass(45,.8),o+4.35,.5);waves(o,5.4,.08);ding(o+4.35,88,.15)
finish('V',{'N':255,'M':185,'D':350,'O':140,'B':120},{'N':-.1,'M':.2,'D':-.35,'O':.4,'B':.3},[(At('open','crunch',1.0),At('open',3)),(I('beach'),I('beach')+.3)])
