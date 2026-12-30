"""Just Coming Through: birdsong and a slow flute; the spider walks in eight-legged pizzicato."""
from mush import *
def legs(a,b,g=1,r=.085):   # eight little boots
    n=0;L=[69,72,76,72,74,71,67,71]
    while a+n*r<b:put(M,bone(L[n%8]+(12 if n%16>7 else 0)),a+n*r,.16*g,.4*np.sin(n));n%2==0 and tick(a+n*r,.16*g);n%4==0 and put(M,bass([45,45,40,43][(n//16)%4],.25),a+n*r,.3*g);n+=1
o=I('open');wood(o+.2,At('open','eat',-.05),92,57,'maj',.55,1,.4);twinkle(At('open',5,.1),6,69);[tick(At('open','eat',.35+i*.13),.35) for i in range(5)];mcard('c0',57)
o=I('telly');chip(o,At('telly','knock'),124,.35);[knock(At('telly','knock',x),.8) for x in(.05,.35)];creak(At('telly','knock',.8),.4,.1);wood(At('telly',1),End('telly'),120,57,'lyd',.8,2,1);birds(At('telly',1),End('telly'))
o=I('title');mtitle(o,(.4,1.0),57,'lyd');legs(o+1.2,o+3.3,1.0);birds(o+1,o+3.4)
o=I('path');birds(o,End('path'),.05,1.3);leaves(o,17,.03);wood(o+.1,At('path','paper'),88,57,'lyd',.55,0,.4,1);p=At('path','paper');[put(X,bp(noise(.5)*hann(.5),1500,9000),p+.1+i*.42,.11,.7*np.sin(i*2)) for i in range(8)];hum((45,57,61,64,68),p,3.7,.24,.6);twinkle(p+1.2,14,69,'lyd',.07,.13);wood(At('path',3),End('path'),88,57,'lyd',.55,0,.4)
o=I('dome');d=End('dome')-o;birds(o,End('dome'),.06,.9);leaves(o,d,.03);hum((45,57,61,64,68,71),o+.4,d-.2,.28,1.5);[flute(m,l,o+1.2+x,.11) for m,l,x in((76,1.2,0),(80,.8,1.1),(83,2.0,1.8),(81,.8,3.8),(80,.8,4.5),(76,2,5.2))];buzz(o+2,o+8,.008)
o=I('vines');leaves(o,26,.05);birds(o,End('vines'),.03,2.4);hum((45,57,61,64),o,26,.12,1);[put(H,kal(note(69,'maj',k),2.4,2.2),o+.4+i*.8,.1,.5*np.sin(i)) for i,k in enumerate((0,2,4,3,1,0,2,1,4,3,2,0,1,2,4,5,3,2,1,0,2,4,3,1,0,2,1,0,2,4,3))];legs(At('vines',1,-1.0),At('vines',1,-.15),.8)
o=I('arm');birds(o,End('arm'),.03,2.6);leaves(o,24,.03);hum((45,57,61,64),o,24,.09,1);legs(At('arm','cross'),At('arm',2,-.1),1.15);legs(At('arm','cross2'),At('arm','cross2',2.3),1.15);[flute(m,1.2,At('arm',8,-.6)+i*.9,.08) for i,m in enumerate((69,73,76,81))]
o=I('lake');water(o,15,.05);birds(o,End('lake'),.025,3);wood(o+.1,End('lake')-.2,76,57,'dor',.4,1,0,1);m=At('lake','minnow');[plop(m+r*1.1+i*.05,.16,620+30*(i%5)) for r in range(3) for i in range(16)]
o=I('sky');wind(o,8,.05);[flute(m,1.4,o+.3+i*1.7,.06) for i,m in enumerate((64,62,60,57))];q=At('sky','glow');riser(q-.2,1.2,.05);hum((45,57,61,64,69,73),q+.2,3.4,.38,.9);hum((42,57,61,66,69,73),q+3.2,2.6,.32,.6);hum((45,57,61,64,69,73),q+5.4,End('sky')-q-5.4,.28,.4);twinkle(q+.8,20,69,'maj',.08,.16);[flute(m,1.0,q+.9+i*.7,.12) for i,m in enumerate((81,85,88,85,90,88))];drum(q+.3,.8,56)
o=I('home');cricket(o,End('home'));wood(o+.1,At('home',1,1.2),92,57,'maj',.4,1,.3);legs(At('home',1,1.3),At('home',1,1.85),.8);wood(Ze('home',2,.1),End('home'),92,57,'maj',.6,1,.5)
o=I('end');wood(o,o+4.5,104,57,'lyd',.9,2,1,1);legs(o+.4,o+4.2,.6,.144)
finish('V',{'L':215,'F':270,'H':320},{'L':-.15,'F':.25,'H':.1},[])
