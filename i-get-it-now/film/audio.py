"""I Get It Now: a rainy music box that wakes up; the plant gets one shy flute note at a time."""
from mush import *
def shy(t,g=.1,n=2):[flute(m,.6 if i<n-1 else 1.1,t+i*.42,g) for i,m in enumerate((67,71,74,79)[:n])]
o=I('open');rain(o,SX['open']['dur'],.03);wood(o+.2,At('open','take',-.05),80,55,'maj',.5,1,0);gulp(At('open','take',.3),.7);wood(At('open',6),End('open'),80,55,'maj',.5,1,0)
o=I('title');mtitle(o,(.35,.95),55,'lyd');[grow(o+.2+i*.16,.14,150+30*i) for i in range(7)];wood(o+1.1,o+3.1,120,55,'lyd',1.0,2);mcard('c1',55)
o=I('car');rain(o,3,.012);wood(o+.1,At('car','hee',-.4),84,55,'maj',.5,1,.2);h=At('car','hee');laugh(h-.25,h+1.85,250,.13,0);room(h+1.9,End('car'),.012)
o=I('window');v=At('window','van');wood(o+.2,v,92,55,'lyd',.75,2,.6,1);hum((43,55,62,66,71),o,v-o,.13,1)
def van(a,d,bump):
    put(X,lp(np.tanh(2*np.sin(2*np.pi*62*T(d))+.6*np.sin(2*np.pi*93*T(d))),380)*hann(d),a,.22);put(X,sweep(190,560,.5)*(1+.5*np.sin(2*np.pi*17*T(.5)))*ex(.5,4),bump+.12,.45);thud(bump+.1,.25);thud(bump+.32,.18)
van(v,3.6,At('window','bump',-.25));laugh(At('window','bump',.45),At('window',3,-.1),250,.12);wood(At('window',3),At('window','bump2',-.4),92,55,'lyd',.7,2,.8);van(At('window','bump2',-.7),2.2,At('window','bump2',.0));laugh(At('window','bump2',.6),End('window'),250,.13)
o=I('god');hum((43,55,59,62,66),o,6.6,.2,1);hum((40,55,59,64,67),o+6.2,7,.2,1);f=At('god','off')
for i in range(5):thud(o+.1+i*.33,.45);thud(f+.05+i*.33,.45-.05*i)
for i,m in enumerate((79,78,74,71,74,78,79,83)):put(H,kal(m,2.2,2.4),o+1.7+i*1.15,.12,.5*np.sin(i))
o=I('wall');c=At('wall','chalk');w=At('wall','wake');b=At('wall','breathe');room(o,c,.01);scribble(c,w,.3,.16);wood(c+.2,w,88,55,'lyd',.45,0,0)
wood(w,b,104,55,'lyd',.95,2,1.3,1);[drum(w+i*.29,.32 if i%4 else .6,70 if i%4==0 else 104) for i in range(int((b-w)/.29))];grow(w+.6,.25);grow(w+1.1,.25,210);grow(w+1.4,.2,260)
q=T(3.4);put(X,bp(noise(3.4),250,1400)*(.5-.5*np.cos(2*np.pi*q/3.4))*1.0,b,.22);hum((43,55,62,66,71),b,3.4,.22,1)
o=I('plant');room(o,Ze('plant',9),.01);laugh(o+2.25,o+3.4,250,.08);dead(At('plant',4,-.1),.3);shy(At('plant',5,-.95),.1,2);shy(At('plant',7,-.6),.09,3);shy(At('plant',9,-1.5),.13,4);hum((43,55,59,62,66),At('plant',9,-1.5),4.6,.17,1)
o=I('kitchen');leaves(o,SX['kitchen']['dur'],.05);birds(o,End('kitchen'),.05,1.0);wood(o+.1,At('kitchen',4,-.1),100,55,'dor',.6,3,1.2);[put(X,bp(np.tanh(4*np.sin(2*np.pi*np.cumsum(900+500*np.sin(2*np.pi*9*T(.3)))/SR)),700,4000)*hann(.3),At('kitchen',4,-.1+i*.4),.16) for i in range(3)];wood(At('kitchen',5),End('kitchen'),100,55,'dor',.6,3,1)
o=I('draw');scribble(o,At('draw',1),.14,.2);wood(o+.1,End('draw'),76,55,'maj',.5,1,0,1);shy(At('draw',2,-.6),.09,2);shy(Ze('draw',3,.1),.12,4);mcard('c2',55)
o=I('flat');birds(o,End('flat'),.03);wood(o+.1,End('flat')-.3,116,55,'maj',.8,2,1);scribble(o,At('flat',1),.12,.2);shy(Ze('flat',2,.1),.12,3)
wood(I('end'),I('end')+4.4,116,55,'lyd',1,2,1,1)
finish('V',{'G':180,'J':300,'S':95,'P':520},{'G':-.1,'J':.25,'S':-.3,'P':.4},[])
