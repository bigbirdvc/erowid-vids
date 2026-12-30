"""The Potatoes: warm glass, and a small brass-band tune for the potatoes."""
from dmt import *
def home(a,b,g=.5):swing(a,b,96,g,1,1,0)
o=I('open');s=At('open','smoke');c=At('open','close');home(o+.2,s-.1);inhale(s+.1,.8);exhale(s+1.0,.2);home(s+1.6,c-.1,.35);takeoff(c-.1,End('open')-c+.1,57)
dtitle(I('title'),(.3,.8),57);[plop(I('title')+1.45+i*.12,.3,260+40*i) for i in range(3)];hyper(I('title')+1.2,End('title'),120,57,'lyd',.7)
o=I('curves');heaven(o,End('curves')-o,57,'lyd',.2);shimmer(o+.3,End('curves')-o-.5,57,'lyd',.07)
def spudtune(t,g=.3):
    for i,(m,d) in enumerate(((45,.3),(50,.3),(54,.3),(50,.5))):tuba(m,d,t+[0,.28,.56,.84][i],g)
spudtune(At('curves',2,-1.0));tuba(45,.4,At('curves',4,-.45),.3);hyper(At('curves',0),At('curves',2,-1.0),112,57,'lyd',.55);ding(At('curves','clock'),81,.2);ding(At('curves','clock',.3),81,.2);hyper(At('curves','clock',.6),End('curves'),112,57,'lyd',.45)
o=I('black');room(o,o+2.2,.008)
for a,z in((o+.3,At('black','see')),(At('black','again',.1),At('black',2,-.2)),(At('black','third',.1),At('black',3,-.2))):
    t=a;k=0
    while t<z:step(t,.8-.5*(t-a)/(z-a),.22);put(M,glass([57,64,61,66][k%4],.4,7),t,.09);t+=.39;k+=1
for i,(l,p) in enumerate(((At('black','see'),'pet'),(At('black',2,-.1),'pet2'),(At('black',3,-.1),'pet3'))):
    [put(H,glass(76+k*4,1,4),l+k*.06,.1) for k in(0,1,2)];q=At('black',p);[step(q-.62+j*.2,.3-j*.1,.3) for j in range(3)];heaven(q-.1,[4,2.6,End('black')-q][i],[57,59,62][i],'lyd',.3)
    [put(X,lp(noise(.22)*hann(.22),1600),q+.3+j*.5,.12) for j in range(4)]
shimmer(At('black','pet3'),End('black')-At('black','pet3'),62,'lyd',.05);spudtune(At('black',6,-.9),.16)
o=I('back');put(H,glass(81,2,2),o+.1,.12);home(At('back',1,.1),Ze('back',1),.35);home(At('back',2),End('back'),.5)
o=I('eat');home(o,At('eat',2,-.2),.5);cricket(o,End('eat'));heaven(At('eat','wave'),2.6,62,'lyd',.16);spudtune(Ze('eat',2,-.1),.3)
hyper(I('end'),I('end')+4.4,120,57,'lyd',.8)
finish('V',{'A':210,'R':160,'C':420},{'A':-.2,'R':.25,'C':.2},[])
