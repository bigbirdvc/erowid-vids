"""Textures Are Our Friends: soft shuffling bossa on thumb piano; the carpet has a sleepy clarinet."""
from mush import *
def rugt(t,g=.1,tr=0):[clar(m+tr,d,g,t+x) for x,m,d in((0,53,.5),(.45,57,.45),(.85,60,.9))]
o=I('open');bossa(o+.2,At('open','gulp',-.1),104,.6,0);wood(o+.2,At('open','gulp',-.1),104,53,'maj',.45,1,0);gulp(At('open','gulp',.35),.8);grow(At('open','gulp',.9),.3,200);wood(At('open',7),End('open'),132,53,'lyd',.9,2);[tick(At('open','eat',.35+i*.13),.35) for i in range(6)]
o=I('title');mtitle(o,(.3,.8,1.3),53,'lyd');bossa(o+1.4,o+3.2,118,.9,1);mcard('c1',53)
o=I('wall');w=At('wall','turn');wood(o+.1,w-.05,92,53,'lyd',.55,1,.3);dead(w-.05,.35);put(X,sweep(260,90,1.3)*hann(1.3),w,.3);creak(w,1.2,.08);wood(At('wall',3),Ze('wall',4),92,53,'lyd',.5,1,.3);b=At('wall',5,-.15);put(X,sweep(90,210,1.1)*hann(1.1),b,.3);creak(b,1,.07)
o=I('touch');wood(o+.1,At('touch','three',.5),108,53,'lyd',.7,2,.9);[put(X,bp(noise(.35)*hann(.35),2000,7000),At('touch','one',.35+i*.3),.14) for i in range(3)];[squelch(At('touch','two',.4+i*.32),.3) for i in range(3)];c=At('touch','three',.55);[put(H,kal(m,.4,14),c+i*.03,.2) for i,m in enumerate((88,95,91))];thud(c,.4);room(c+.4,At('touch','lol'),.012);heart(At('touch',4,.6),.3);heart(At('touch',5,.1),.3)
l=At('touch','lol')
for f,p in((300,-.4),(210,-.2),(260,0),(170,.4),(360,-.5)):laugh(l+.02,l+1.6,f,.08,p)
wood(At('touch',6,-.1),End('touch'),104,53,'lyd',.7,1,.8)
o=I('rug');hum((41,57,60,64),o,End('rug')-o,.12,1,1);rugt(o+.1,.12);rugt(At('rug',2,-.6),.06);wood(At('rug',3),At('rug','stroke'),76,53,'maj',.4,1,.4);s=At('rug','stroke')
for i in range(5):put(X,bp(noise(.9)*hann(.9),700,3800),s+.1+i*1.05,.13,-.2)
wood(s,End('rug'),76,53,'lyd',.6,0,.4,1);rugt(s+.3,.1,12)
o=I('cry');[flute(m,1.2,o+.2+i*1.1,.07) for i,m in enumerate((72,69,65,64,60))];hum((41,60,65,69),o,6.4,.12);h=At('cry','hug');twinkle(At('cry',3,.2),7,65);folk(h-.3,End('cry')-.1,96,.6,((41,53,57,60,65),(46,53,58,62,65),(48,55,60,64,67),(41,53,57,60,65)));[put(X,lp(noise(.2)*ex(.2,14),600),h+x,.4) for x in(.1,.25,.35)]
o=I('half');l=At('half','lol2')
for i in range(int((l-o)/.5)):tick(o+i*.5,.35);put(M,kal([65,69,72,76,72,69][i%6],.45,9),o+i*.5,.12);i%2==0 and put(M,bass(41 if i%8<4 else 46,.4),o+i*.5,.26)
for f,p in((300,-.3),(230,.2),(260,.4)):laugh(l+.02,l+1.1,f,.09,p)
o=I('flower');wood(o+.1,At('flower','bite',.3),98,53,'lyd',.6,3,.8);[put(X,bp(noise(.07)*ex(.07,40),900,7000),At('flower','bite',.35+i*.19),.5) for i in range(4)];wood(At('flower',3),At('flower','tea'),98,53,'lyd',.55,3,.8);ding(At('flower','tea',.2),86,.08);laugh(At('flower','tea',.9),At('flower','tea',1.6),330,.11,-.2);laugh(At('flower','tea',.9),At('flower','tea',1.6),260,.07,.4);wood(At('flower',5),End('flower'),98,53,'lyd',.6,3,.8)
o=I('grape');p=At('grape','pop');c=At('grape','cosmos');room(o,p,.015);riser(p-.6,.8,.12);pop(p+.05,.5);put(H,kal(100,1.5,3),p+.05,.3);hum((41,53,60,65,69,72),c,5.4,.4,.1,.3);hum((46,58,62,65,69,74),c+2.6,2.9,.3,.6,.3);[put(H,kal(note(77,'lyd',int(k)),2.2,2.6),c+.05+i*.16,.1,.7*np.sin(i)) for i,k in enumerate(rg.integers(0,14,32))];thud(c,.6)
room(c+5.4,End('grape'),.012);flute(65,.9,Ze('grape',2,.02),.06)
o=I('morning');birds(o,End('morning'),.05,1.3);[snort(o+.3+i*1.7,.1,1) for i in range(4)];wood(o+.4,End('morning')-.1,80,53,'maj',.5,1,.2,.8);rugt(At('morning',0,-.9),.08)
wood(I('end'),I('end')+4.4,112,53,'lyd',1,2,1,1);bossa(I('end'),I('end')+4.4,112,.5,0)
finish('V',{'M':290,'T':240,'J':165,'K':270,'A':330,'R':180},{'M':0,'T':.1,'J':.2,'K':.25,'A':-.3},[])
