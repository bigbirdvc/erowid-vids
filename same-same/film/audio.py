"""Same, Same: basement calm, a television, then a proper drop."""
from dmt import *
BPM=132;B_=60/BPM
def rave(a,b,g=1):
    trance(a,b,BPM,g,((45,57,60,64),(41,57,60,65),(48,60,64,67),(43,59,62,67)));n=0
    while a+n*B_/2<b:
        t=a+n*B_/2;q=n%16
        if q%2 and True:put(M,saw([33,29,36,31][(n//8)%4],.18,700,6),t,.42*g,0,b)
        if q in(0,3,6,8,11,14):
            for m in([69,72,76],[69,72,77],[67,72,76],[67,71,74])[(n//8)%4]:put(M,saw(m,.22,4200,7),t,.085*g,.3 if q%2 else -.3,b)
        if q%4==2:put(M,bp(noise(.12)*ex(.12,22),1200,8000),t,.4*g,.1,b)
        n+=1
def bowl(t,m=62,g=.16):q=T(5);put(H,sum(np.sin(2*np.pi*hz(m)*r*q)*np.exp(-q*(.5+.4*i))*(1+.2*np.sin(2*np.pi*3*q)) for i,r in enumerate((1,2.71,5.1))),t,g)
o=I('open');bowl(o+.2);bowl(o+5.4,57,.12);pad((45,52,57,61),o,At('open','smoke')-o,.1);put(X,bp(noise(1.2),500,2500)*hann(1.2),At('open',0,.9),.07);s=At('open','smoke');inhale(s,1.1);cough(s+1.25,1,.2);[ding(At('open',5)+i*.62,76+i*2,.07) for i in range(3)];takeoff(At('open','close')-.9,End('open')-At('open','close')+.85,62,'whole')
o=I('much');b=At('much','board');x=T(b-o);put(M,np.tanh(2*np.sin(2*np.pi*58*x))*(.7+.3*np.sign(np.sin(2*np.pi*11*x))),o,.13);folk(o,b,190,.55);chatter(o,b,.06,800,.06);whoosh(b-.1,.35,.5);thud(b+.25,.5);[put(X,bp(noise(.12),2500,7000)*hann(.12),b+.5+i*.17,.12) for i in range(7)];theremin=T(At('much','off')+1.5-At('much',2));put(H,np.sin(2*np.pi*np.cumsum(520+90*np.sin(2*np.pi*.7*theremin)+14*np.sin(2*np.pi*6*theremin))/SR)*np.minimum(1,theremin/.3)*np.minimum(1,(theremin[-1]-theremin)/.4),At('much',2),.06)
bowl(At('much',5,-.3),62,.13);dtitle(I('title'),(.3,1.0),57,'maj');giggle(I('title')+1.8,I('title')+3,.07,180)
o=I('buddha');d=At('buddha','drop');bowl(o+.1);heaven(o,d-3-o,50,'maj',.2);shimmer(o+.5,d-3.2-o,62,'maj',.05);giggle(Ze('buddha',0),Ze('buddha',0)+.5,.05,170,.3)
for i in range(22):put(M,bp(noise(.09)*ex(.09,28),900,7000),d-2.6+2.6*(1-(1-i/22)**1.0)*.985,.1+.018*i)
q=T(2.5);put(M,sweep(180,1500,2.5)*(q/2.5)**2,d-2.55,.14);thud(d,1);rave(d,End('buddha')-.02,1);giggle(d+3.4,d+4.4,.06,170,.3)
o=I('stop');put(H,bp(noise(1.2)*ex(1.2,5),200,3000),o,.3);room(o+.2,End('stop'),.02)
o=I('lizard');b=At('lizard','beat');r=At('lizard','robot')
def boots(a,z,g=1):
    n=0
    while a+n*.175<z:
        t=a+n*.175;q=n%8
        if q in(0,3,6):put(X,sweep(150,48,.16)*ex(.16,14)+.4*bp(noise(.16)*ex(.16,60),400,2000),t,.7*g,.35)
        if q in(2,):put(X,bp(noise(.12)*ex(.12,28),1100,5200),t,.55*g,.35)
        if q in(4,):put(X,bp(noise(.13)*ex(.13,24),1300,5600),t,.6*g,.35)
        if q%2:put(X,bp(noise(.05)*ex(.05,70),5500,12000),t,.3*g,.35)
        n+=1
boots(b+.1,b+2.4);boots(r,End('lizard'),.8);shimmer(o,End('lizard')-o,62,'dor',.04);t=r
while t<End('lizard')-.2:put(X,np.sign(np.sin(2*np.pi*rg.choice([330,440,550,660])*T(.07)))*hann(.07),t,.07,-.35);put(X,saw(50,.1,900,10),t+.1,.1,-.35);t+=.45
o=I('after');bowl(o+.2);pad((45,52,57,61),o,End('after')-o,.12);ding(At('after','wink',.5),86,.16);bowl(At('after',3),62,.1)
rave(I('end')+.2,I('end')+4.4,.55)
finish('V',{'W':300,'B':150,'S':340,'T':260,'L':520},{'W':-.25,'B':.3,'S':.05,'T':.3,'L':.2},[])
