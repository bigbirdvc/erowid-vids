"""Can I Help You?: shop music from another dimension, and a song nobody knows the words to."""
from dmt import *
def aria(a,b,g=.13):   # the voice in the panel
    t=a;k=0;L=[69,73,76,75,73,69,68,71]
    while t<b-.5:d=[.9,.45,1.4][k%3];put(H,choir((L[k%8]+12,),min(d+.25,b-t),.1,.2),t,g,.2);t+=d;k+=1
def home(a,b,g=.5):bossa(a,b,96,g,1)
o=I('open');home(o+.2,End('open'),.5);ratchet(At('open','plug',.1),6,.07,.4);ding(At('open','plug',.75),86,.14)
dtitle(I('title'),(.3,.7,1.1),60,'maj');bossa(I('title')+1.6,End('title'),118,.8,1)
o=I('pulls');room(o,End('pulls'),.012);b=[At('pulls','one'),At('pulls','two'),At('pulls','three'),At('pulls','close')]
for i,x in enumerate(b[:3]):inhale(x,.8,.12);exhale(x+.9);pad((45+i*2,52+i*2,57+i*2),x+.7,b[i+1]-x-.6,.13+.05*i,.6,.3);shimmer(x+1,b[i+1]-x-1.1,57+i*2,'lyd',.04+.02*i)
takeoff(b[3],End('pulls')-b[3],57)
o=I('panel');hyper(o,At('panel','wave'),120,57,'lyd',.75);aria(o+.4,At('panel','wave',-.1));w=At('panel','wave');put(X,lp(np.tanh(3*np.sin(2*np.pi*46*T(2.1))),500)*hann(2.1),w,.5);bloom(w+1.5,60,'maj',.16)
o=I('store');bossa(o+.3,End('store'),104,.62,1);shimmer(o,End('store')-o,69,'maj',.035);ding(At('store',1,-.5),88,.16);ding(At('store',1,-.3),93,.14)
o=I('toys');m=At('toys','morph');a=At('toys','all');shimmer(o,m-o,57,'whole',.07);[ratchet(o+.6+i*1.15,5,.05,.35,70+i) for i in range(4)];[ratchet(m+.1+i*.42,6,.05,.4,72+i*2) for i in range(5)]
for i in range(26):
    t=At('toys','laugh')+i*.27
    if t<a-.1:put(X,bone(76+[0,3,-2,5][i%4]),t,.16,.6);tick(t,.4)
giggle(Ze('toys',2),Ze('toys',2)+1,.06,330,-.4);hyper(a,End('toys'),132,60,'lyd',1.1,1);giggle(a+.2,End('toys')-.2,.08,330,-.2);chatter(a,End('toys'),.05,420,.07);aria(a,End('toys'),.1)
home(I('back')+.4,End('back'),.45);giggle(I('back')+.1,I('back')+1.1,.06,330,-.2);dcard('c1',60,'maj')
o=I('real');bossa(o,End('real'),104,.3,1);giggle(At('real','giggle'),At('real','giggle',1.4),.09,360,-.2);[put(H,glass(84+[0,4,7,12][i],1.2,4),At('real','wink')+.15*i,.13) for i in range(4)]
bossa(I('end'),I('end')+4.4,118,.8,1)
finish('V',{'J':130,'B':190,'S':300,'T':90},{'J':-.25,'B':.3,'S':.3,'T':.4},[])
