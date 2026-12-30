"""Homework: a shopping centre, and an examination hall the size of space."""
from dmt import *
def fugue(a,b,g=1,bpm=96,root=50):   # stern glass, two voices in step
    bt=60/bpm/4;n=0;L=[0,2,3,5,7,5,3,2,8,7,5,3,2,3,5,-2]
    while a+n*bt<b:
        t=a+n*bt;put(M,glass(root+24+L[n%16],.5,7,1.5),t,.085*g,-.4,b)
        if n>=8:put(M,glass(root+12+L[(n-8)%16]+7,.5,7,1.5),t,.07*g,.4,b)
        if n%8==0:put(M,bass(root-12+[0,-4,-7,-2][(n//8)%4],.6),t,.4*g,0,b);put(H,choir((root+[0,-4,-7,-2][(n//8)%4],),bt*8,.1,.2),t,.1*g)
        n+=1
def home(a,b,g=.4):swing(a,b,88,g,1,1,2)
home(I('open')+.2,End('open'),.42)
o=I('one');carrier(o-.0,.5,.08);popin(o+.45,.3);e=At('one',1,-.2);bloom(o+.5,57,'lyd',.14);hyper(o+.5,e,110,57,'lyd',.55);dead(e,.3)
o=I('two');popin(o,.4);folk(o,End('two'),132,.35);hyper(o,End('two'),132,48,'maj',.7);chatter(o,End('two'),.05,520,.07);kids(o,End('two'),.02);whoosh(At('two',1,-.4),.3,.5);b=At('two','orb');[put(H,glass(m,1.4,3),b+.1+i*.16,.14) for i,m in enumerate((72,76,79,84))]   # information desk chime
dtitle(I('title'),(.3,),50,'min',1.2);fugue(I('title')+.9,End('title'),1.1,112)
o=I('three');A_=[At('three',k) for k in('a1','a2','click','fetch','a3','close')];room(o,End('three'),.012)
for i in(0,1):inhale(A_[i],.7,.12);pad((45+3*i,52+3*i,57+3*i),A_[i]+.6,1.2,.14,.4,.4)
[(tick(A_[2]+i*.45,.9),put(X,bp(noise(.06),3000,9000)*hann(.06),A_[2]+.05+i*.45,.25)) for i in range(4)];dead(A_[2]-.05,.3)
[step(A_[3]+i*.13,.3+.1*i,.4) for i in range(6)];[tick(A_[3]+.85+i*.18,.3,) for i in range(5)];[step(A_[4]-1.1+i*.13,.9-.1*i,.4) for i in range(6)];tick(A_[4]-.35,.9);inhale(A_[4],1.1,.14);takeoff(A_[5]-.1,End('three')-A_[5]+.1,50,'min')
o=I('hall');heaven(o,At('hall',1)-o,50,'min',.24);thud(At('hall',1,-.05),.8);fugue(At('hall',1),At('hall',5,-.1),.5);x=At('hall',5,-.1);deadstop(x,.4);[tick(x+.5+i*.5,.35) for i in range(int((At('hall',11)-x-.5)/.5))];c=At('hall','confer');chatter(c,c+1,.07,300,.07);chatter(At('hall',9,1.2),At('hall',10,-.2),.05,300,.08);pad((38,45,50),c,At('hall',10)-c,.12);fugue(At('hall',11),Ze('hall',13),.4);deadstop(Ze('hall',13),.3);bloom(Ze('hall',14,-.5),50,'maj',.16)
home(At('back',1),End('back'),.35);[put(X,bone(70+i%3),I('back')+.1+i*.075,.05) for i in range(40)];dcard('c1',50,'min')
o=I('desk');home(o+.1,At('desk','peek'),.4);[put(X,bp(noise(.09),2500,7000)*hann(.09),o+.3+i*.21,.1) for i in range(18)];p=At('desk','peek');popin(p,.35);fugue(p+.3,End('desk'),.6)
fugue(I('end')+.1,I('end')+4.3,1,112)
finish('V',{'M':210,'C':290,'S':520,'O':430,'K':150,'L':170},{'M':-.25,'C':.3,'S':.1,'O':.2,'K':.1,'L':.4},[])
