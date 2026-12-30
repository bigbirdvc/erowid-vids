"""A Very Big Beetle: invented counterpoint on a small organ, played by clockwork."""
from dmt import *
def org(m,d,b=0):   # chamber organ
    q=T(d);f=hz(m);return(np.sin(2*np.pi*f*q)+.55*np.sin(4*np.pi*f*q)+.3*np.sin(8*np.pi*f*q)+.16*np.sin(6*np.pi*f*q))*np.minimum(1,q/.025)*np.minimum(1,(d-q)/.05)
SUB=[0,2,3,5,7,5,8,7,5,3,2,3,5,2,0,-1]   # the subject, in D minor steps (semitones)
def motet(a,b,g=1,bpm=92,root=62,oct2=1,fn=None):   # two voices chase each other over a walking bass; written for this film
    bt=60/bpm/2;n=0;fn=fn or org;BS=[0,-2,-4,-5,-7,-5,-4,-2,0,3,5,7,5,3,2,-5]
    while a+n*bt<b:
        t=a+n*bt;l=min(bt*.94,b-t)
        if l<.06:break
        put(H,fn(root+12+SUB[n%16]+(0 if (n//16)%2==0 else 5),l),t,.06*g,-.3,b)
        if n>=8:put(H,fn(root+SUB[(n-8)%16]+(7 if ((n-8)//16)%2 else 0),l),t,.055*g,.3,b)
        if n%2==0:put(H,fn(root-12+BS[(n//2)%16],min(bt*1.9,b-t)),t,.07*g,0,b)
        n+=1
def hall_(a,b,g=.55):motet(a,b,g)
o=I('open');s=At('open','smoke');f=At('open','fold');hall_(o+.1,f,.55);inhale(s,1);cough(s+1.0,1,.35);x=f;put(X,bp(noise(.3)*ex(.3,10),1200,7000),f+.1,.35);[put(X,bp(noise(.09)*ex(.09,30),1500,8000),f+.3+i*.22,.3) for i in range(4)];motet(f,End('open'),.22,58,50);put(X,sweep(700,120,1.2)*hann(1.2),f,.16)
dtitle(I('title'),(.3,.95),50,'har',1.1);motet(I('title')+1.3,End('title'),1.1,112);[ratchet(I('title')+1.4+i*.6,4,.06,.3,62) for i in range(3)]
o=I('gold');y=At('gold','fly');b=At('gold','beam');room(o,y,.008);put(H,glass(86,4,.8),o+.3,.1);put(H,glass(98,4,1),o+1.4,.05);wind(y,3,.16);heaven(y+1.0,End('gold')-y-1,50,'min',.34);q=T(b-y-2.4)
n=0;t=y+2.4
while t<End('gold')-.1:tick(t,.4 if n%2 else .6);put(X,bone(50+[0,7,3][n%3]),t,.13);n+=1;t+=.25
thud(y+2.6,.9);put(X,sweep(200,2600,.7)*hann(.7),b,.2);shimmer(b+.2,1.7,74,'whole',.1)
o=I('bach');n_=At('bach','note');wash=lambda a,b_:pad((38,45,50,53),a,b_-a,.12,1,.4);wash(o,n_);[put(X,bp(noise(.09),2500,8000)*hann(.09),o+4.5+i*.17,.1) for i in range(27) if o+4.5+i*.17<n_]
for i,l in((2,-.75),(3,-.75)):[put(H,org(m,.32),At('bach',i,l)+k*.24,.09) for k,m in enumerate((74,76,73 if i==2 else 78))]
put(H,org(77,2.2)+.5*org(74,2.2)+.5*org(69,2.2)+.4*org(62,2.2)+.3*org(50,2.2),n_-.05,.13);bloom(n_,62,'maj',.1);motet(At('bach',5,-.1),End('bach'),.5)
o=I('plant');heaven(o,End('plant')-o,53,'maj',.17);[put(H,vibe(m,2,2),o+.3+i*1.1,.1) for i,m in enumerate((77,81,84,86,84,81,79,77,81,84))];cricket(o,End('plant'))
o=I('ram');pad((38,44,50,53),o,At('ram',4)-o,.24,1,.1);[thud(o+.4+i*1.6,.35) for i in range(9) if o+.4+i*1.6<At('ram',4)-.2];snort(o+.5,.35,2)
for k in('one','two','three'):
    a=At('ram',k);put(X,sweep(140,420,1.3)*hann(1.3)*(1+.6*np.sin(2*np.pi*19*T(1.3))),a,.22);[tick(a+.1+i*.045,.22) for i in range(28)]
c=At('ram',4);put(X,np.tanh(3*bp(noise(1.6)*ex(1.6,2.2),120,1400)),c+.1,.5);thud(c+.1,1.1);whoosh(c+.3,.5,1.4);bloom(At('ram','clear',.6),62,'maj',.15,4);heaven(At('ram','clear',.4),End('ram')-At('ram','clear',.4),62,'maj',.26)
o=I('dragon');r=At('dragon','ride');q=T(End('dragon')-o);put(X,bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(92+8*np.sin(2*np.pi*.8*q)+30*np.clip((q-(r-o))/1.5,0,1))/SR)),120,1500)*np.minimum(1,q/.3),o,.07);motet(r,End('dragon')-.1,.95,132,62);wind(r,End('dragon')-r,.12);[ding(o+.2+i*.2,86+i*3,.07) for i in range(3)]
o=I('back');hall_(o+.05,Ze('back',3),.5);dead(Ze('back',3),.3);[tick(Ze('back',3,.25)+i*.4,.3) for i in range(2)];hall_(Ze('back',4,-.1),End('back'),.55)
motet(I('end')+.1,I('end')+4.4,.9,104)
finish('V',{'M':190,'G':120,'T':160,'B':140,'P':330,'R':85,'D':270},{'M':-.25,'G':.3,'T':.1,'B':.25,'P':.2,'R':.35,'D':.25},[])
