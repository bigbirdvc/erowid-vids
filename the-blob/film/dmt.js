// ErowidDMTDesign: small changes on top of Erowid1Design. Loaded after common.js, before scenes.js.
// Same puppets, line, lettering and bubbles. What changes: ordinary rooms go quiet, then tiles close over them and there is a jewelled, mirrored, machine-exact place full of somebody.
window.DMT=1;
const DR=['#ff3d9a','#ff8a2a','#ffe04a','#3df08a','#22c8f5','#8a4bff'];   // jewel
const VOID='#150a30',LIME='#c4ff4d',ICE='#e6f7ff',GLD='#ffc93d',UV='#6a2cf0',HOT='#ff3d9a',CY='#22c8f5';
const CSET={jewel:DR,lime:['#c4ff4d','#5fe05a','#0fae7a','#0b6f78','#2a2f8a','#f4ffd0'],gold:['#ffe99a','#ffc93d','#f08a24','#c8412e','#7a1f52','#fff7d6'],ice:['#e6f7ff','#9fe3ff','#4aa8ff','#4a5cf0','#7a3cf0','#d8c6ff'],rose:['#ffd6ec','#ff8ac4','#ff3d9a','#b8248c','#5a1c86','#ffe04a'],dark:['#1d0f42','#28145a','#341a72','#1a1c5c','#22104c','#3c1c80'],fire:['#ffe04a','#ff8a2a','#ff4a3d','#c21f5a','#5e1668','#ffd9a0'],teal:['#0c3b5e','#0f6f86','#17a89a','#5fe0b0','#d6ffe0','#2a2f8a']};
const grp=(cs,n,f,lw=0)=>{for(let c=0;c<cs.length;c++)path(()=>f(c),cs[c],lw)};
// the chrysanthemum: rings of interlocking triangles opening from the middle, each ring turning against the next. k = how far open
const chrys=(t,o={})=>{const{x=640,y=350,k=1,n=14,R=940,cs=DR,sp=.42,rings=10,tw=.13,lw=3,p=1.75}=o,f=(t*sp)%1,b=Math.floor(t*sp),rad=i=>R*k*Math.pow(Math.max(0,(i+f)/rings),p);
  for(let i=rings;i>=0;i--){const q=i-b,r1=rad(i),r0=rad(i-1),ro=(q%2?1:-1)*t*tw+q*PI/n,m=((q%6)+6)%6;if(r1<2)continue;el(x,y,r1,r1,cs[m],lw);
    path(()=>{for(let j=0;j<n;j++){const a=ro+j*TAU/n,w=PI/n;g.moveTo(x+r1*C(a),y+r1*S(a));g.lineTo(x+r0*C(a+w),y+r0*S(a+w));g.lineTo(x+r0*C(a-w),y+r0*S(a-w));g.closePath()}},cs[(m+2)%6],lw);
    path(()=>{for(let j=0;j<n;j++){const a=ro+j*TAU/n,w=PI/n*.42,rm=mix(r0,r1,.42),ri=mix(r0,r1,.08),rt=mix(r0,r1,.78);g.moveTo(x+rt*C(a),y+rt*S(a));g.lineTo(x+rm*C(a+w),y+rm*S(a+w));g.lineTo(x+ri*C(a),y+ri*S(a));g.lineTo(x+rm*C(a-w),y+rm*S(a-w));g.closePath()}},cs[(m+4)%6],0)}};
// a wall of triangles. f(x,y) picks the colour (any number), z(x,y) the size 0-1
const lat=(o={})=>{const{s=92,cs=DR,f=(x,y)=>(x+y)*.01,z=()=>1,lw=3,x0=-60,y0=-60,x1=1340,y1=780}=o,h=s*.866,B=cs.map(()=>[]);let r=0;
  for(let y=y0;y<y1;y+=h,r++)for(let i=0,x=x0-(r%2?s/2:0);x<x1+s;x+=s/2,i++){const up=i%2===0,cx=x+s/2,cy=y+(up?h*.62:h*.38),k=cl(z(cx,cy));if(k<=.02)continue;const c=((Math.floor(f(cx,cy))%cs.length)+cs.length)%cs.length;B[c].push([cx,cy,up?1:-1,k])}
  B.forEach((L,c)=>L.length&&path(()=>{for(const[X,Y,u,k]of L){const a=s*.5*k+.5,H=h*k;g.moveTo(X,Y-u*H*.62);g.lineTo(X+a,Y+u*H*.38);g.lineTo(X-a,Y+u*H*.38);g.closePath()}},cs[c],lw))};
// the take-off: tiles grow in from the edges until nothing of the room is left (k 0-1)
const close_=(t,k,cs=DR,x=640,y=340,o={})=>{if(k<=0)return;lat({s:o.s||104,cs,f:(X,Y)=>Math.hypot(X-x,Y-y)*.011-t*1.1+Math.atan2(Y-y,X-x)*.95,z:(X,Y)=>(k*1.9-(1-Math.hypot(X-x,(Y-y)*1.3)/900)*1.0)*2.2,lw:4})};
// nested turning polygons rushing past
const tunnel=(t,o={})=>{const{x=640,y=350,n=8,cs=DR,sp=.9,tw=.35,R=1500,lw=4,q=.7,N=13}=o,f=(t*sp)%1,b=Math.floor(t*sp);for(let i=0;i<N;i++){const u=i-f,r=R*Math.pow(q,u),r2=R*Math.pow(q,u+1),id=i+b,a0=id*.2+t*tw*.5,a1=(id+1)*.2+t*tw*.5;for(const e of[0,1])path(()=>{for(let j=e;j<n;j+=2){const A0=j*TAU/n,A1=(j+1)*TAU/n;g.moveTo(x+r*C(A0+a0),y+r*S(A0+a0));g.lineTo(x+r*C(A1+a0),y+r*S(A1+a0));g.lineTo(x+r2*C(A1+a1),y+r2*S(A1+a1));g.lineTo(x+r2*C(A0+a1),y+r2*S(A0+a1));g.closePath()}},cs[((id+e*3)%6+6)%6],lw)}};
// f drawn n times round x,y, each with its mirror image
const mir=(n,x,y,rot,f)=>{for(let i=0;i<n;i++)at(x,y,rot+i*TAU/n,1,()=>{f(i);g.scale(1,-1);f(i)})};
// turning solids, flat colours per face. kind: cube octa ico tetra prism
const SOL=(()=>{const p=(1+Math.sqrt(5))/2,I=[[-1,p,0],[1,p,0],[-1,-p,0],[1,-p,0],[0,-1,p],[0,1,p],[0,-1,-p],[0,1,-p],[p,0,-1],[p,0,1],[-p,0,-1],[-p,0,1]].map(v=>v.map(q=>q/1.9));return{cube:[[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]].map(v=>v.map(q=>q*.62)),[[0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[1,2,6,5],[0,3,7,4]]],octa:[[[1,0,0],[-1,0,0],[0,1.25,0],[0,-1.25,0],[0,0,1],[0,0,-1]],[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]],tetra:[[[0,-1.1,0],[1,.6,-.6],[-1,.6,-.6],[0,.6,1.1]],[[0,1,2],[0,2,3],[0,3,1],[1,2,3]]],ico:[I,[[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]]]}})();
const solid=(kind,x,y,s,rx,ry,cs=DR,lw=5,f)=>{const[V,Fc]=SOL[kind],w=V.map(([a,b,c])=>{const X=a*C(ry)+c*S(ry),Z=-a*S(ry)+c*C(ry),Y=b*C(rx)-Z*S(rx),z=b*S(rx)+Z*C(rx);return[X,Y,z]});Fc.forEach((F_,i)=>{const[a,b,c]=F_.map(j=>w[j]),m=F_.reduce((q,j)=>[q[0]+w[j][0]/F_.length,q[1]+w[j][1]/F_.length,q[2]+w[j][2]/F_.length],[0,0,0]);let nz=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);const nx=(b[1]-a[1])*(c[2]-a[2])-(b[2]-a[2])*(c[1]-a[1]),ny=(b[2]-a[2])*(c[0]-a[0])-(b[0]-a[0])*(c[2]-a[2]);if(nx*m[0]+ny*m[1]+nz*m[2]<0)nz=-nz;if(nz<=0)return;poly(F_.map(j=>[x+s*w[j][0],y+s*w[j][1]]),cs[i%cs.length],lw);if(f)f(i,x+s*m[0],y+s*m[1],m[2])})};
const gems=(t,n=10,cs=DR,sd=1)=>{for(let i=0;i<n;i++){const u=(t*(.03+.03*h1(i,sd))+h1(i,sd+1))%1,a=h1(i,sd+2)*TAU+t*.12,r=60+u*820;solid(['octa','ico','tetra','cube'][i%4],640+r*1.2*C(a),350+r*S(a),12+u*52,t*.7+i,t*.9+i*2,[cs[i%6],cs[(i+1)%6],cs[(i+3)%6]],4)}};
const glow=(x,y,r,c,a=.14)=>{const o=g.globalCompositeOperation;g.globalCompositeOperation='lighter';for(let i=5;i>0;i--)alpha(a*.8,()=>el(x,y,r*i/3.6,r*i/3.6,c,0));g.globalCompositeOperation=o};
const eyeB=(x,y,r,c=CY,lx=0,ly=0,lid=0,rot=0)=>at(x,y,rot,1,()=>{path(()=>{g.moveTo(-r*1.5,0);g.quadraticCurveTo(0,-r*1.75*(1-lid),r*1.5,0);g.quadraticCurveTo(0,r*1.75*(1-lid),-r*1.5,0);g.closePath()},'#fff',4);if(lid<.6){el(lx*r*.5,ly*r*.3,r*.58,r*.58*(1-lid*.6),c,3);el(lx*r*.5,ly*r*.3,r*.26,r*.26,ink,0);el(lx*r*.5+r*.14,ly*r*.3-r*.16,r*.1,r*.1,'#fff',0)}});
const dust=(t,n=60,c=ICE,a=.8)=>{for(let i=0;i<n;i++)alpha(a*(.35+.65*A(S(t*1.1+i*2.1))),()=>{const x=h1(i,41)*1340-30,y=h1(i,42)*760-20,r=1.6+h1(i,43)*3;path(()=>{g.moveTo(x,y-r*2);g.lineTo(x+r,y);g.lineTo(x,y+r*2);g.lineTo(x-r,y);g.closePath()},c,0)})};
// a small delighted somebody. k picks the body (0 diamonds, 1 crowned ball, 2 bell, 3 top), o: c c2 m look lookY arm hat r
const imp=(x,y,s,t,o={})=>at(x,y+6*S(t*2.1+x*.02),(o.r||0)+.06*S(t*1.7+x),s,()=>{const k=(o.k||0)%4,c=o.c||DR[(o.k||0)%6],c2=o.c2||DR[((o.k||0)+2)%6],c3=DR[((o.k||0)+4)%6],ar=o.arm??.5;
  for(const q of[-1,1])limb([q*20,8],[q*46,14-ar*26],[q*(44+8*ar),20-ar*70+5*S(t*5+q)],7,c2),el(q*(44+8*ar),20-ar*70+5*S(t*5+q),8,8,c3,4);
  if(k===0){poly([[0,-4],[30,30],[0,72],[-30,30]],c2,5);poly([[0,8],[15,30],[0,54],[-15,30]],c3,3);poly([[0,-78],[44,-32],[0,14],[-44,-32]],c,5);poly([[0,-116],[13,-92],[0,-68],[-13,-92]],c3,4)}
  if(k===1){path(()=>{for(let i=0;i<20;i++){const a=i*TAU/20-PI/2+t*.3,R=i%2?40:58;g.lineTo(R*C(a),-24+R*S(a))}g.closePath()},c2,5);el(0,-24,38,38,c,5);poly([[-14,18],[14,18],[0,64]],c3,5)}
  if(k===2){path(()=>{g.moveTo(-46,50);g.quadraticCurveTo(-40,-86,0,-90);g.quadraticCurveTo(40,-86,46,50);for(let i=1;i<=6;i++)g.lineTo(46-i*15.3,i%2?66:50);g.closePath()},c,5);path(()=>{for(let i=0;i<3;i++){g.moveTo(-40+i*2,14+i*12);g.lineTo(40-i*2,14+i*12)}},0,4,c3);limb([0,-90],[8*S(t*2),-108],[14*S(t*2),-122],4,c2);el(14*S(t*2),-126,9,9,c2,4)}
  if(k===3){poly([[-44,-60],[44,-60],[50,-20],[0,70],[-50,-20]],c,5);poly([[-50,-20],[50,-20],[0,70]],c2,5);poly([[-22,-60],[0,-104],[22,-60]],c3,5)}
  eyesP(0,-34,.72,{look:o.look||0,lookY:o.lookY||0,shut:(t+x*.013)%3.3<.12});mouthP(0,-10,o.m||0,.85,1.5);if(o.f)o.f()});
const crowdI=(t,n,y,o={})=>{for(let i=0;i<n;i++)imp(-20+i*1320/(n-1),y+26*S(i*2.3)-(o.hop||0)*30*A(S(t*4+i)),(o.s||.7)*(.85+.3*h1(i,9)),t+i,{k:i,arm:.5+.5*S(t*3+i*1.3),m:o.m?A(S(t*8+i)):0,look:S(i),lookY:o.lookY||0})};
// a person floating, middle of the body at X,Y
const FL=(id,t,X,Y,s=.8,o={},h)=>P_(id,t,{x:X,y:(Y-628)/s+158+8*S(t*1.3)/s,sc:s,sh:0,wk:.3,ph:t*1.6,f:[.75,.2+.1*S(t*2)],b:[-.75,.25+.1*S(t*2+1)],rot:.08*S(t*.9),wide:.5,brow:1,...o},h);
// title words that unfold like a card, then hold still
const flip=(t,q,s,x,y,z,c,r=0)=>{const v=t-q;if(v<=0)return;const k=sm(v/.35)*(1+.12*Math.exp(-v*7)*C(v*22));g.save();g.translate(x,y);g.rotate(r+.008*S(t*2+x));g.scale(k,1);big(s,z,c);g.restore()};
// time card: a lattice border on violet
window.CARD=(t,tx)=>{fill(VOID);lat({s:70,cs:CSET.jewel,f:(x,y)=>(x+y)*.012-t*2,z:(x,y)=>(Math.max(A(x-640)/640,A(y-360)/360)-.8)*6,lw:3});at(640,360,0,(1+.03*Math.exp(-t*8))*Math.min(1,16/tx.length),()=>big(tx,118,LIME))};
const REAL=()=>[.86,'#cfd4e6',.22];          // ordinary life: a touch grey, so the other place can be loud
const LOUD=()=>[1,'#fff',0];
const held=(h,f)=>f(h[0],h[1]);
const pipe=(h,d=1)=>{limb([h[0]-d*2,h[1]-6],[h[0]+d*14,h[1]-14],[h[0]+d*30,h[1]-20],6,'#bfe6ee');el(h[0]+d*36,h[1]-24,12,12,'#d8f4f8',4)};
const smoke=(t,a,x,y,d=1,n=9,c='#eef2fb')=>{const u=t-a;if(u<0||u>2.6)return;for(let i=0;i<n;i++){const v=u-i*.07;if(v>0)alpha((1-v/2.4)*.85,()=>el(x+d*(v*120+14*S(i*3)),y-v*34+16*S(i*2+v*2),10+v*30,9+v*26,c,0))}};
const endD=(t,o)=>{fill(o.bg||'#1b0f3d');chrys(t,{x:1110,y:330,R:250,rings:6,n:12,cs:o.cs||DR,sp:.3,lw:3});dust(t,40);endcard(t,{c:LIME,c2:'#ffd9f0',c3:'#b9c6ee',y:300,sz:104,x:440,...o})};
// shorthand for people in rooms
const SIT=(id,t,x,o={},h)=>P_(id,t,{x,chair:150,sh:0,y:-6,f:[.3,.7],b:[-.3,.7],...o},h);
const FLR=(id,t,x,o={},h)=>P_(id,t,{x,sit:1,f:[.45,.75],b:[-.45,.75],...o},h);
const puff=(t,a,d=1.1)=>bell(t,a,a+d-.3,.25);           // 0-1: hand to mouth
const roomD=(t,w,w2,f,f2,sk='#e6ded4')=>{wall(w,w2);skirting(500,sk);floorP(500,f,f2)};
const calm=(x,y,r,c=VOID,a=.82)=>alpha(a,()=>el(x,y,r,r,c,0));   // a quiet disc behind someone, so they read against the pattern
const fuzz=(x,y,rx,ry,t,c,n=22,am=.055)=>path(()=>{for(let i=0;i<n*2;i++){const a=i/(n*2)*TAU,k=i%2?1+am*(1+.3*S(t*3+i)):1-am;g.lineTo(x+rx*k*C(a),y+ry*k*S(a))}g.closePath()},c,5);
SOL.slab=[SOL.cube[0].map(([a,b,c])=>[a,b*.33,c]),SOL.cube[1]];
const stair=(u)=>Math.floor(u)+sm((u-Math.floor(u))*1.7);   // turns that click: move, hold, move, hold
const bedB=(t,x,y,w,h,c,c2='#f3e6d2')=>{rr(x,y-90,40,h+130,12,'#7a5a48');rr(x+w-34,y-20,34,h+60,10,'#7a5a48');rr(x+20,y,w-40,h,14,c2);rr(x+36,y-46,170,66,28,'#fff')};
const stream_=(t,x0,y0,x1,y1,n,f)=>{for(let i=0;i<n;i++){const u=(t*.5+i/n)%1;f(mix(x0,x1,u)+20*S(u*9+i),mix(y0,y1,u)+26*S(u*6+i*2),i,u)}};
