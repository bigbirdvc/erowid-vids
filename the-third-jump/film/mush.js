// ErowidMushroomDesign: small changes on top of Erowid1Design. Loaded after common.js, before scenes.js.
// Same puppets, line, lettering and bubbles. What changes: earthier colours, gills for rings, moss for checkerboard, breathing for spinning, things that sprout.
window.MUSH=1;
const MR=['#d9654a','#eda04a','#f6dc8a','#8fb565','#3f8f86','#875c9e'];  // clay, honey, cream, moss, lichen, dusk
const LOAM='#2b231f',CREAM='#fbefd6',HONEY='#f0b04a',GOLDC='#d99a45',MOSS='#86ad58',MOSS2='#6a9147',BRUISE='#6fa8b8';
const br_=(t,a=.03,p=0)=>1+a*S(t*.95+p);      // the slow breath everything shares
// a gold-capped mushroom, foot at x,y. o.g growth 0-1, o.face, o.m mouth, o.look, o.r lean
const shroom=(x,y,s,t=0,o={})=>{const G=cl(o.g??1);if(G<=.02)return;const k=1+.12*S(G*PI)*(G<1?1:0),c=o.c||GOLDC;at(x,y,(o.r||0)+.045*S(t*1.05+x*.05),s*G,()=>{g.scale(2-k,k*br_(t,.02,x));
  path(()=>{g.moveTo(-15,2);g.quadraticCurveTo(-8,-40,-13,-84);g.lineTo(13,-84);g.quadraticCurveTo(8,-40,17,2);g.closePath()},CREAM,5);path(()=>{g.moveTo(-7,-14);g.quadraticCurveTo(-4,-26,-7,-36)},0,5,BRUISE);
  path(()=>{g.moveTo(-54,-78);g.quadraticCurveTo(0,-56,54,-78);g.quadraticCurveTo(0,-96,-54,-78);g.closePath()},'#8a6248',4);path(()=>{for(let i=-3;i<4;i++){g.moveTo(i*5,-84);g.lineTo(i*14,-71+A(i)*-.8)}},0,3);
  path(()=>{g.moveTo(-58,-78);g.bezierCurveTo(-56,-124,-22,-142,0,-146);g.bezierCurveTo(22,-142,56,-124,58,-78);g.quadraticCurveTo(0,-98,-58,-78);g.closePath()},c,5);path(()=>{g.moveTo(-26,-118);g.quadraticCurveTo(-14,-131,2,-134)},0,6,'#f3cd86');
  if(o.face){eyesP(0,-46,.42,{look:o.look||0,lookY:o.lookY||0,shut:(t+x*.01)%3.3<.12});mouthP(0,-29,o.m||0,.5,1.4)}})};
// sprout list: [[x,y,size,when],...] each pops up with a stretch
const sprouts=(t,L)=>L.forEach(([x,y,s,w,o])=>{const u=(t-w)/.7;if(u>0)shroom(x,y,s,t,{...o,g:u>=1?1:sm(u)*(1+.18*S(u*PI))})});
// growth rings and gills: the deep-trip background (LSD version: rings)
const gills=(t,cs=MR,cx=640,cy=400,sp=.32)=>{for(let i=15;i>=0;i--){const r=((i+(t*sp)%1)*72),q=i-Math.floor(t*sp);path(()=>{for(let a=0;a<=80;a++){const th=a/80*TAU,R=r*(1+.055*S(th*3+q*1.7)+.03*S(th*7+q*2.3+t*.4));g.lineTo(cx+R*1.25*C(th),cy+R*S(th))}g.closePath()},cs[(q%6+6)%6],0)}
  const o=g.globalAlpha;g.globalAlpha=.13*o;path(()=>{for(let k=0;k<76;k++){const th=k/76*TAU+.03*S(t*.7+k*.6);g.moveTo(cx+70*C(th),cy+56*S(th));g.quadraticCurveTo(cx+500*C(th+.05),cy+420*S(th+.05),cx+1300*C(th+.16),cy+1050*S(th+.16))}},0,6,LOAM);g.globalAlpha=o};
// moss floor (LSD version: checker)
const mossF=(t,y=500,c=MOSS,c2=MOSS2,n=60)=>{path(()=>{g.moveTo(-60,800);g.lineTo(-60,y);for(let x=-60;x<1340;x+=56)g.quadraticCurveTo(x+28,y-22-7*S(x*.7+t*.9),x+56,y);g.lineTo(1340,800);g.closePath()},c);for(let i=0;i<n;i++){const x=h1(i,21)*1340-20,Y=y+14+h1(i,22)*(700-y);path(()=>{g.arc(x,Y,8+h1(i,23)*12*br_(t,.1,i),PI,TAU)},0,4,c2)}};
const spores=(t,n=46,c=CREAM,a=.7)=>{for(let i=0;i<n;i++){const u=(t*(.03+.03*h1(i,31))+h1(i,32))%1;alpha(a*S(u*PI),()=>el(h1(i,33)*1340-30+34*S(t*.5+i),760-u*820,2.5+h1(i,34)*4,2.5+h1(i,34)*4,c,0))}};
// a thread of mycelium from a to b, drawn as far as k, with little side roots
const thread=(a,b,k,t,c=CREAM,w=5,sag=40)=>{if(k<=0)return;const N=26,q=u=>[mix(a[0],b[0],u)+9*S(u*17+a[0]),mix(a[1],b[1],u)+sag*S(u*PI)+7*S(u*23+t*.8)];const n=Math.ceil(N*cl(k));for(const[W,cc]of[[w+6,ink],[w,c]])path(()=>{for(let i=0;i<=n;i++)g.lineTo(...q(Math.min(k,i/N)));for(let i=3;i<n;i+=4){const p=q(i/N),s=i%8<4?1:-1;g.moveTo(...p);g.quadraticCurveTo(p[0]+12,p[1]+s*12,p[0]+16+6*S(i),p[1]+s*28)}},0,W,cc)};
const fern=(x,y,s,t,c='#5c9a55',f=1)=>at(x,y,.05*S(t*.9+x),s,()=>{g.scale(f,1);path(()=>{g.moveTo(0,0);g.quadraticCurveTo(20,-90,96,-128)},0,7,c);for(let i=1;i<9;i++){const u=i/9,X=2*u*(1-u)*20+u*u*96,Y=-(2*u*(1-u)*90+u*u*128),L=34*(1-u*.7);for(const q of[-1,1])limbL(X,Y,X+L*.5+q*L*.6,Y+q*L*.5-4,c)}});
const limbL=(x,y,X,Y,c)=>{path(()=>{g.moveTo(x,y);g.lineTo(X,Y)},0,13);path(()=>{g.moveTo(x,y);g.lineTo(X,Y)},0,6,c)};
// title words that land one at a time, then breathe
const drop=(t,q,s,x,y,z,c,r=-.03)=>{const v=t-q;if(v>0)at(x,y,r,(1+.22*Math.exp(-v*8)*C(v*24))*Math.min(1,v*6)*br_(t,.012,x),()=>big(s,z,c))};
// the black time card, grown: loam brown, cream letters, two mushrooms coming up
window.CARD=(t,tx)=>{fill(LOAM);at(640,350,-.02+.006*S(t*3),(1+.03*Math.exp(-t*8))*Math.min(1,17/tx.length),()=>big(tx,124,CREAM));mossF(t,664,MOSS2,'#547a3a',26);sprouts(t,[[150,676,.8,.12,{r:-.1}],[226,682,.5,.3],[1120,680,.62,.22,{r:.12}],[1190,676,.95,.42]])};
const WARM=()=>[1,'#ffe3b4',.34];
const T_=(L,t,k=.3)=>K(t,L);
const held=(h,f)=>f(h[0],h[1]);
const glowM=(x,y,r,c,a=.16)=>{const o=g.globalCompositeOperation;g.globalCompositeOperation='lighter';for(let i=5;i>0;i--)alpha(a*.8,()=>el(x,y,r*i/3.6,r*i/3.6,c,0));g.globalCompositeOperation=o};
const endM=(t,o)=>{fill(o.bg||'#33402e');spores(t,40);mossF(t,646,o.moss||MOSS2,'#547a3a',40);sprouts(t+1,[[46,664,.62,.3],[112,676,.42,.5,{r:-.08}],[800,676,.5,.7,{r:.1}],[1230,668,.7,.6]]);endcard(t,{c:HONEY,c2:'#d6e6a8',c3:'#d9cdb4',y:290,sz:104,...o})};
