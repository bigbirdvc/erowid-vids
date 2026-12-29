// Erowid1Design engine: puppets, sets and bubbles drawn on a 1280x720 canvas 2D context.
// Expects: cv (canvas), SCENES (scenes.json), ENV (loudness per frame for the voiced character, or null).
const PI=Math.PI,TAU=PI*2,S=Math.sin,C=Math.cos,A=Math.abs;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const K=(t,ks)=>{if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const a=ks[i-1],b=ks[i],k=sm((t-a[0])/(b[0]-a[0]));return Array.isArray(a[1])?a[1].map((v,j)=>mix(v,b[1][j],k)):mix(a[1],b[1],k)}return ks[ks.length-1][1]};
const ik=(a,b,l1,l2,s)=>{let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,m=(l1+l2)*.995;if(d>m){b=[a[0]+dx/d*m,a[1]+dy/d*m];dx=b[0]-a[0];dy=b[1]-a[1];d=m}const q=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-q*q));return[[a[0]+dx/d*q-s*dy/d*h,a[1]+dy/d*q+s*dx/d*h],b]};
const rig=(c,P,kk=0,t=0)=>{const d=c.dir,x=c.x*P.u+(P.ox||0),wb=c.wk*A(S(c.ph))*P.leg*.06;
  const hip=[x,P.floor-P.leg*.97+c.bob*P.s-wb],ch=[x+d*c.wk*P.torso*.1,hip[1]-P.torso],hd=[ch[0]+d*c.tilt*P.R*.25,ch[1]-P.neck-P.R];
  const st=P.leg*.42*c.wk,ft=(p,o)=>[x+d*st*C(p)+(1-c.wk)*o*d,P.floor-Math.max(0,-S(p))*P.leg*.28*c.wk];
  const f1=ft(c.ph,P.foot),f2=ft(c.ph+PI,-P.foot);
  const sy=ch[1]+P.torso*.14-c.up*P.torso*.09,s1=[ch[0]+d*P.sh,sy],s2=[ch[0]-d*P.sh,sy],al=P.arm;
  const tg=(s,r,o)=>{let q=[s[0]+d*r[0]*al,s[1]+r[1]*al];const m=[hd[0]+d*P.R*.55,hd[1]+P.R*.5],e=[hd[0]+o*P.R*.92,hd[1]+P.R*.35];if(o===d){q=[mix(q[0],m[0],c.toMouth),mix(q[1],m[1],c.toMouth)]}return[mix(q[0],e[0],c.cheeks),mix(q[1],e[1],c.cheeks)]};
  const [e1,h1]=ik(s1,tg(s1,c.f,d),al/2,al/2,d*(1)),[e2,h2]=ik(s2,tg(s2,c.b,-d),al/2,al/2,c.b[0]<0?-d:d);
  const kn=(f,h)=>ik(h,f,P.leg/2,P.leg/2,-d);
  const hA=[hip[0]+P.hw,hip[1]],hB=[hip[0]-P.hw,hip[1]];const F=d>0?[hA,hB]:[hB,hA];
  return{d,hip,ch,hd,s1,s2,e1,e2,h1,h2,f1,f2,p1:F[0],p2:F[1],k1:kn(f1,F[0])[0],k2:kn(f2,F[1])[0]}};
const rng=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};
const ink='#1d1630',g=cv.getContext('2d');
const P={u:1,s:1,leg:150,torso:128,arm:142,R:64,neck:4,sh:34,hw:20,foot:26,floor:628};
const path=(f,fill,lw=6,st=ink)=>{g.beginPath();f();if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.stroke()}};
const el=(x,y,a,b,fill,lw=6,r=0)=>path(()=>g.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,0,TAU),fill,lw);
const rr=(x,y,w,h,r,fill,lw=6)=>path(()=>g.roundRect(x,y,w,h,r),fill,lw);
const poly=(p,fill,lw=6)=>path(()=>{p.forEach(q=>g.lineTo(...q));g.closePath()},fill,lw);
const limb=(a,e,b,w,col)=>{const q=[2*e[0]-(a[0]+b[0])/2,2*e[1]-(a[1]+b[1])/2];for(const[W,c]of[[w+12,ink],[w,col]]){g.beginPath();g.moveTo(...a);g.quadraticCurveTo(mix(e[0],q[0],.55),mix(e[1],q[1],.55),...b);g.lineWidth=W;g.strokeStyle=c;g.stroke()}};
const W=(x,a,b)=>x>=a&&x<b, bell=(t,a,b,e=.25)=>sm((t-a)/e)*(1-sm((t-b)/e));
const at=(x,y,r,s,f)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);f();g.restore()};
/* ---------- cast ---------- */
const CAST={
 W:{skin:'#dfa678',hair:'#241c33',top:'#2fb39a',sleeve:'#2fb39a',legs:'#4a4f7c',shoe:'#f3e6d2',brow:'#241c33',cut:'bed',stub:1},
 J:{skin:'#ffd9c0',hair:'#d9622b',top:'#ff9ac0',sleeve:'#ff9ac0',legs:'#ff9ac0',shoe:'#8f6ad0',brow:'#a8431a',cut:'bun',big:.96},
 V:{skin:'#94603f',hair:'#2a1a22',top:'#ffcf33',sleeve:'#ffcf33',legs:'#3b6fb8',shoe:'#f3e6d2',brow:ink,cut:'shaved0',big:1.05},
 X:{skin:'#ffd9c0',hair:'#a9a3b8',top:'#6a5a86',sleeve:'#6a5a86',legs:'#3a3550',shoe:ink,brow:'#6b6478',cut:'bob',glasses:1,lids:1},
 Y:{skin:'#8a5a3c',hair:'#231a2c',top:'#5a6a8a',sleeve:'#5a6a8a',legs:'#3a3550',shoe:ink,brow:ink,cut:'flop',lids:1,big:1.06},
 Z:{skin:'#f0bd94',hair:'#7a4a2a',top:'#8a7a5a',sleeve:'#8a7a5a',legs:'#3a3550',shoe:ink,brow:'#5a3524',cut:'beanie',lids:1}};
const BASE={dir:1,x:0,y:0,rot:0,wk:0,ph:0,mouth:0,blink:0,wide:0,brow:.2,tilt:0,f:[.1,.96],b:[-.15,.96],toMouth:0,cheeks:0,up:0,bob:0,k:0,look:0};
let SC=null; // scene being drawn
const line=(id,t)=>SC.lines.find(l=>l[2]===id&&!l[4]&&t>=l[0]&&t<l[1]);
const talk=(id,t)=>{const l=line(id,t);return l&&t<l[1]-.25?.25+.75*A(S(t*15)*.7+S(t*23)*.4):0};
const act=(id,t,o)=>{const n=id.charCodeAt(0),c={...BASE,...o},l=line(id,t);c.id=id;c.f=[...c.f];c.b=[...c.b];
  c.mouth=Math.max(c.mouth,talk(id,t));if(!c.noBlink)c.blink=((t+n*.37)%(2.6+n%3*.3))<.12?1:0;c.bob+=S(t*2.4+n)*2;
  if(l&&!o.still){const a=bell(t,l[0],l[1]-.3,.18);c.f=[mix(c.f[0],.6+.08*S(t*7),a),mix(c.f[1],.42+.06*S(t*9),a)];c.tilt+=a*.35*S(t*4);c.brow+=a*.35}
  if(c.wk>0){c.f=[c.f[0]+c.wk*.45*C(c.ph+PI),c.f[1]-.06*c.wk];c.b=[c.b[0]+c.wk*.45*C(c.ph),c.b[1]-.06*c.wk]}return c};
const head=(c,r,o,t)=>{const d=r.d,sk=c.sick?mixc(o.skin,'#8fc46a',c.sick):o.skin,k=c.k;g.save();g.translate(...r.hd);g.rotate(d*c.tilt*.16);g.scale(1+k*.12*S(t*4),1+k*.18*S(t*4+2));
  if(o.cut==='afro')el(0,-46,92,78,o.hair);
  if(o.cut==='long'){path(()=>{g.moveTo(-74,98);g.bezierCurveTo(-92,-50,-60,-96,0,-94);g.bezierCurveTo(60,-96,92,-50,74,98);g.quadraticCurveTo(56,112,38,94);g.lineTo(44,46);g.lineTo(-44,46);g.lineTo(-38,94);g.quadraticCurveTo(-56,112,-74,98);g.closePath()},o.hair);path(()=>{for(const q of[-1,1]){g.moveTo(q*62,10);g.quadraticCurveTo(q*70,50,q*58,88)}},0,4,'#9c2a5a')}
  if(o.cut==='curls'){const q=[[-58,-8],[-64,-36],[-50,-64],[-26,-84],[4,-90],[32,-82],[54,-62],[64,-34],[56,-6]];for(const[x,y]of q)el(x,y,21,21,o.hair);el(0,-40,58,46,o.hair,0)}
  if(o.cut==='quiff')path(()=>{g.moveTo(-52,6);g.bezierCurveTo(-76,-40,-60,-92,0,-88);g.bezierCurveTo(60,-92,76,-40,54,8)},o.hair);
  if(o.cut==='bed')path(()=>{g.moveTo(-54,4);for(let i=0;i<=10;i++){const a=PI+i/10*PI,R=i%2?96:74;g.lineTo(R*C(a)*.8,R*S(a)-4)}g.lineTo(54,4)},o.hair);
  if(o.cut==='bob')path(()=>{g.moveTo(-64,44);g.bezierCurveTo(-86,-60,-56,-96,0,-94);g.bezierCurveTo(56,-96,86,-60,64,44);g.closePath()},o.hair);
  if(o.cut==='flop')path(()=>{g.moveTo(-60,30);g.bezierCurveTo(-84,-50,-50,-90,0,-86);g.bezierCurveTo(50,-90,84,-50,60,30);g.closePath()},o.hair);
  if(o.cut==='bun'){el(-d*8,-92,27,24,o.hair);path(()=>{g.moveTo(-56,10);g.bezierCurveTo(-70,-82,70,-82,56,10);g.closePath()},o.hair)}
  if(o.cut==='beanie')path(()=>{g.moveTo(-56,16);g.lineTo(-58,-30);g.lineTo(58,-30);g.lineTo(56,16);g.closePath()},o.hair);
  rr(-52,-62,104,124,50,sk);el(-d*50,8,12,16,sk);
  if(o.cut==='quiff')path(()=>{g.moveTo(-54*d,-26);g.bezierCurveTo(-60*d,-86,-10*d,-96,-20*d,-84);g.bezierCurveTo(70*d,-104,86*d,-50,40*d,-44);g.bezierCurveTo(20*d,-60,-30*d,-34,-54*d,-26);g.closePath()},o.hair);
  if(o.cut==='mop')path(()=>{g.moveTo(-56,-4);g.bezierCurveTo(-70,-70,-30,-92,0,-84);g.bezierCurveTo(40,-98,72,-56,54,-14);g.lineTo(40,-40);g.lineTo(24,-24);g.lineTo(8,-44);g.lineTo(-10,-24);g.lineTo(-28,-42);g.lineTo(-44,-14);g.closePath()},o.hair);
  if(o.cut==='bed')path(()=>{g.moveTo(-50,-20);g.lineTo(-40,-58);g.lineTo(0,-68);g.lineTo(42,-58);g.lineTo(50,-20);g.lineTo(30,-42);g.lineTo(12,-30);g.lineTo(-8,-46);g.lineTo(-28,-28);g.closePath()},o.hair);
  if(o.cut==='bob')path(()=>{g.moveTo(-54,6);g.bezierCurveTo(-60,-78,-24,-80,0,-78);g.bezierCurveTo(24,-80,60,-78,54,6);g.lineTo(46,-26);g.quadraticCurveTo(0,-40,-46,-26);g.closePath()},o.hair);
  if(o.cut==='afro')path(()=>{g.moveTo(-52,2);g.bezierCurveTo(-56,-74,56,-74,52,2);g.quadraticCurveTo(46,-40,18,-44);g.quadraticCurveTo(0,-38,-18,-44);g.quadraticCurveTo(-46,-40,-52,2);g.closePath()},o.hair);
  if(o.cut==='long')path(()=>{g.moveTo(-54,14);g.bezierCurveTo(-60,-78,-24,-82,0,-80);g.bezierCurveTo(24,-82,60,-78,54,14);g.quadraticCurveTo(48,-34,-d*14,-58);g.quadraticCurveTo(-48,-34,-54,14);g.closePath()},o.hair);
  if(o.cut==='curls'){for(const[x,y]of[[-46,-34],[-26,-50],[0,-54],[24,-52],[44,-36]])el(x,y,16,15,o.hair);el(0,-62,44,15,o.hair,0)}
  if(o.cut==='shaved0')path(()=>{g.moveTo(-51,-14);g.bezierCurveTo(-55,-80,55,-80,51,-14);g.quadraticCurveTo(40,-46,0,-46);g.quadraticCurveTo(-40,-46,-51,-14);g.closePath()},o.hair,5);
  if(o.cut==='shaved'){path(()=>{g.moveTo(-50,-18);g.bezierCurveTo(-54,-78,54,-78,50,-18);g.quadraticCurveTo(0,-58,-50,-18);g.closePath()},'#d39f7d',5);el(-d*50,24,6,6,'#ffd35c',4)}
  if(o.cut==='flop')path(()=>{g.moveTo(-55,0);g.bezierCurveTo(-64,-70,-20,-84,4,-78);g.bezierCurveTo(46,-84,64,-50,55,0);g.quadraticCurveTo(50,-46,d*6,-56);g.quadraticCurveTo(-50,-46,-55,0);g.closePath()},o.hair);
  if(o.cut==='bun')path(()=>{g.moveTo(-53,-8);g.bezierCurveTo(-58,-76,58,-76,53,-8);g.quadraticCurveTo(30,-50,0,-50);g.quadraticCurveTo(-30,-50,-53,-8);g.closePath()},o.hair);
  if(o.cut==='beanie'||c.hat){const q=c.hat?'#f3e6d2':'#2fa7a0',q2=c.hat?'#ff9ac0':'#24857f';if(c.hat)el(0,-108,20,20,q2);path(()=>{g.moveTo(-58,-34);g.bezierCurveTo(-62,-112,62,-112,58,-34);g.closePath()},q);rr(-64,-50,128,26,12,q2)}
  if(o.stub){g.save();g.beginPath();g.roundRect(-49,-59,98,118,47);g.clip();g.globalAlpha=.3;path(()=>{g.moveTo(-60,14);g.quadraticCurveTo(-30,22,d*13-26,24);g.quadraticCurveTo(d*13,14,d*13+26,24);g.quadraticCurveTo(40,22,60,14);g.lineTo(60,80);g.lineTo(-60,80);g.closePath()},o.hair,0);g.restore();g.globalAlpha=1}
  if(o.beard)path(()=>{g.moveTo(-54,-2);g.bezierCurveTo(-60,70,-34,94,0,94);g.bezierCurveTo(34,94,60,70,54,-2);g.bezierCurveTo(48,22,34,22,d*13,18);g.bezierCurveTo(-34,22,-48,22,-54,-2);g.closePath()},o.hair);
  const ex=d*13,w=1+c.wide*.35;for(const s of[-1,1]){const x=ex+s*19;el(x,-8,16*w,18*w,o.god?'#fff6c9':'#fff',5);
    if(o.god){el(x+c.look*6,-8+(c.lookY||0)*6,8,9,'#ff4f8b',0);el(x+c.look*6,-8+(c.lookY||0)*6,3.5,4,ink,0)}
    else if(k>.3){g.beginPath();for(let a=0;a<18;a++){const R=a*.9;g.lineTo(x+R*C(a*.75-t*6*s),-8+R*S(a*.75-t*6*s))}g.lineWidth=3;g.strokeStyle='#ff4f8b';g.stroke()}
    else el(x+d*5+c.look*7,-7+(c.lookY||0)*7,5.5,6.5,ink,0);
    if(c.blink||(o.lids&&k<.2&&c.wide<.5)){g.save();g.beginPath();g.ellipse(x,-8,16*w,18*w,0,0,TAU);g.clip();g.fillStyle=sk;g.fillRect(x-24,-32,48,c.blink?62:17);g.lineWidth=5;g.strokeStyle=ink;g.beginPath();g.moveTo(x-24,c.blink?1:-15);g.lineTo(x+24,c.blink?1:-15);g.stroke();g.restore()}
    if(o.glasses)path(()=>g.ellipse(x,-8,21,22,0,0,TAU),0,5,'#c0392b');
    if(!(c.hat||o.cut==='beanie'))path(()=>{g.moveTo(x-13,-34-c.brow*9+s*d*-3+(o.beard?-s*c.cross||0:0));g.lineTo(x+13,-34-c.brow*9+s*d*4+(o.beard?s*c.cross||0:0))},0,o.beard?12:8,o.brow)}
  path(()=>{g.moveTo(ex+2*d,4);g.quadraticCurveTo(ex+24*d,14,ex+3*d,18)},sk,5);
  const m=Math.max(c.mouth,c.cheeks*(c.shut?0:.9),c.toMouth*.5);if(c.grin&&m<.3){path(()=>{g.moveTo(ex-24,28);g.quadraticCurveTo(ex,34,ex+24,28);g.quadraticCurveTo(ex+18,56,ex,56);g.quadraticCurveTo(ex-18,56,ex-24,28);g.closePath()},'#fff',5);path(()=>{for(const q of[-10,0,10]){g.moveTo(ex+q,33);g.lineTo(ex+q*.9,53)}},0,3)}else if(m>.08){path(()=>g.ellipse(ex,38,10+m*7,3+m*13,0,0,TAU),'#6d1f3b',5);if(m>.5)el(ex,38+m*8,7,4,'#ff7d8e',0)}else path(()=>{g.moveTo(ex-13,37);g.quadraticCurveTo(ex,o.tash?46:c.sad?31:c.smile?50:38,ex+13,o.tash?34:37)},0,5,o.beard?'#f3c9a8':ink);
  if(c.balls)for(const s of[-1,1]){if(s>0&&c.balls<2)continue;const x=ex+s*20;poly([[x-30,-20],[x+30,-14],[x+30,-2],[x-30,-6]],'#cfd6e4',4);el(x,-8,21,21,'#fff',5);el(x-7,-15,5,4,'#ffd9e0',0);if(c.balls===3)el(x,-8,21,21,'#ff8a94',5)}
  if(c.phones){path(()=>{g.moveTo(-58,0);g.bezierCurveTo(-66,-104,66,-104,58,0)},0,17);path(()=>{g.moveTo(-58,0);g.bezierCurveTo(-66,-104,66,-104,58,0)},0,7,'#ffcf33');for(const s of[-1,1])rr(s*56-14,-18,28,46,11,'#ffcf33',5)}
  if(c.foam)for(const[a,b,r]of[[-10,40,8],[2,46,9],[13,40,7]])el(ex+a,b,r,r*.8,'#fff',3);
  if(c.powder)for(let i=0;i<11;i++)el(ex-18+(i*13)%38,28+(i*7)%22,3.5,3,'#8a5128',0);
  if(c.tears)for(const s of[-1,1])for(let i=0;i<2;i++){const u=(t*.6+i*.5+(s>0?.2:0))%1;path(()=>{const X=ex+s*22,Y=10+u*46;g.moveTo(X,Y-9);g.quadraticCurveTo(X+8,Y+5,X,Y+6);g.quadraticCurveTo(X-8,Y+5,X,Y-9)},'#8fd8ff',3)}
  if(o.tash)path(()=>{g.moveTo(ex-20,30);g.quadraticCurveTo(ex-8,20,ex,26);g.quadraticCurveTo(ex+8,20,ex+20,30)},0,6,o.brow);
  if(c.milk)path(()=>{g.moveTo(ex-17,30);g.quadraticCurveTo(ex-8,22,ex,27);g.quadraticCurveTo(ex+8,22,ex+17,30)},0,9,'#fff');g.restore()};
const cap=(d,col)=>{path(()=>{g.moveTo(-56,-24);g.bezierCurveTo(-60,-98,60,-98,56,-24);g.closePath()},col);path(()=>{g.moveTo(-d*50,-30);g.quadraticCurveTo(-d*84,-30,-d*88,-12);g.quadraticCurveTo(-d*66,-18,-d*48,-16);g.closePath()},col);el(0,-80,7,5,'#fff',5);path(()=>{g.moveTo(-18,-26);g.quadraticCurveTo(0,-46,18,-26)},'#f3e6d2',5)};
const tabs=(x,y)=>{for(let i=0;i<4;i++)rr(x-15+(i%2)*15,y-15+(i>>1)*15,14,14,1,['#ffe14d','#ff4f8b','#34d1a6','#ff9a3d'][i],3)};
const carton=(x,y,r=0,s=1)=>at(x,y,r,s,()=>{rr(-20,-22,40,56,3,'#fff',5);poly([[-20,-22],[-10,-44],[10,-44],[20,-22]],'#3f7bff',5);rr(-20,-2,40,18,0,'#3f7bff',4);el(0,24,5,5,'#ff4f8b',0)});
const person=(c,t,hold)=>{const o=CAST[c.id];if(c.sit)c.bob+=P.leg*.97-38;const Q=(c.sc||1)*(o.big||1);g.save();g.translate(c.x,628);g.scale(Q,Q);g.translate(-c.x,-628);if(c.rot||c.y){g.translate(c.x,470+c.y);g.rotate(c.rot);g.translate(-c.x,-470)}const r=rig(c,P),d=r.d;r.Q=Q;r.cx=c.x;r.yy=c.y;
  if(!c.noArms){limb(r.s2,r.e2,r.h2,24,o.sleeve);el(...r.h2,15,15,o.skin)}
  if(c.noLegs);else if(c.lounge){const[hx,hy]=r.hip,L=(X,Y)=>{const dx=X,dy=Y,q=-c.rot;return[hx+dx*C(q)-dy*S(q),hy+dx*S(q)+dy*C(q)]};for(const s of[0,1]){const w=s?0:1,wg=(c.wig||0)*S(t*9+s*2)*10,H0=L(8,2+w*-8),K0=L(112,-44+w*-14+wg*.4),F0=L(226,-4-w*16+wg);limb(H0,K0,F0,32,o.legs);const f=L(236,-20-w*16+wg);el(...f,14,27,o.shoe,6,c.rot*-1+.15)}}
  else if(c.sit){const[hx,hy]=r.hip;for(const s of[-d,d]){limb([hx+s*20,hy+4],[hx+s*98,hy-6],[hx-s*26,618],32,o.legs);el(hx-s*34,618,26,13,o.shoe)}}else for(const[p,kn,f]of[[r.p2,r.k2,r.f2],[r.p1,r.k1,r.f1]]){limb(p,kn,[f[0],f[1]-10],30,o.shorts?o.skin:o.legs);if(o.shorts)limb(p,[(p[0]*2+kn[0])/3,(p[1]*2+kn[1])/3],[(p[0]+kn[0]*4)/5,(p[1]+kn[1]*4)/5],46,o.legs);path(()=>{g.moveTo(f[0]-16,f[1]-16);g.lineTo(f[0]+16,f[1]-16);g.quadraticCurveTo(f[0]+d*44,f[1]-10,f[0]+d*38,f[1]+6);g.lineTo(f[0]-d*18,f[1]+6);g.closePath()},o.shoe)}
  if(o.shorts&&!c.lounge&&!c.sit){const[hx,hy]=r.hip;path(()=>{g.moveTo(hx-54,hy-10);g.lineTo(hx-56,hy+58);g.lineTo(hx-3,hy+60);g.lineTo(hx,hy+34);g.lineTo(hx+3,hy+60);g.lineTo(hx+56,hy+58);g.lineTo(hx+54,hy-10);g.closePath()},o.legs)}
  const[x,y]=r.ch,h=r.hip[1],e=h+(o.robe?44:14),fw=o.fat||1,body=()=>{g.moveTo(x-36,y+6);g.quadraticCurveTo(x,y-12,x+36,y+6);g.bezierCurveTo(x+56*fw,y+50,r.hip[0]+52*fw,h-20,r.hip[0]+46*fw,e);if(o.fat)g.quadraticCurveTo(r.hip[0],e+14,r.hip[0]-46*fw,e);else g.lineTo(r.hip[0]-46,e);g.bezierCurveTo(r.hip[0]-52*fw,h-20,x-56*fw,y+50,x-36,y+6);g.closePath()};if(!c.noTorso){path(body,o.top);
  if(o.robe){poly([[x-22,y],[x+d*6,y+70],[x+22,y]],'#f3e6d2');poly([[x-12,y+4],[x+12,y+4],[x+8,y+30],[x-8,y+30]],'#ffd35c',5);rr(r.hip[0]-49,h-26,98,16,4,'#ffd35c',5)}
  else if(c.id==='W'){rr(x-40,y-12,80,28,14,'#24917d',5);path(()=>{g.moveTo(x-26,h-8);g.lineTo(x-34,h-44);g.lineTo(x+34,h-44);g.lineTo(x+26,h-8);g.closePath()},'#24917d',5);path(()=>{for(const q of[-10,12]){g.moveTo(x+q,y+14);g.lineTo(x+q+2*S(t*3),y+44)}},0,5,'#f3e6d2');if(c.dust)for(let i=0;i<9;i++)el(x-26+i*7,y+22+(i*17)%40,4,3,'#8a5128',0)}
  else if(c.id==='J'){if(c.work){poly([[x-24,y-4],[x+d*2,y+40],[x+24,y-4]],'#fff',5);path(()=>{g.moveTo(x+d*2,y+40);g.lineTo(x+d*2,e)},0,5)}else{poly([[x-24,y-6],[x+d*2,y+24],[x+24,y-6]],o.skin,5);for(let i=0;i<3;i++)el(x+d*4,y+44+i*28,5,5,'#fff',4);for(const[a,b]of[[-28,40],[26,60],[-22,96],[30,104]])at(x+a,y+b,.2,1,()=>path(()=>{for(let i=0;i<10;i++){const w=i*PI/5-PI/2,r=i%2?5:11;g.lineTo(r*C(w),r*S(w))}g.closePath()},'#fff3b0',3))}}
  else if(c.id==='V'){rr(x-38,y-12,76,24,12,'#f3e6d2',5);g.font='56px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle=ink;g.fillText('7',x+d*4,y+74);g.textAlign='left'}
  else{poly([[x-24,y-6],[x+d*2,y+34],[x+24,y-6]],'#f3e6d2',5);path(()=>{g.moveTo(x+d*2,y+34);g.lineTo(x+d*2,e)},0,5)}}
  if(c.snowy)for(const q of[-32,-16,16,32])el(x+q,y+4-A(q)*-.1,11,7,'#fff',3);
  if(!c.noHead)head(c,r,o,t);
  if(c.noArms){g.restore();return r}
  limb(r.s1,r.e1,r.h1,24,o.sleeve);
  if(typeof hold==='function')hold(r.h1,r);if(hold==='tabs')tabs(r.h1[0]+d*6,r.h1[1]-32);if(hold==='held')tabs(r.h1[0]+d*6,r.h1[1]-20);if(hold==='milk')carton(r.h1[0]+d*10,r.h1[1]-14,-d*c.toMouth*1.1);
  el(...r.h1,16,16,o.skin);g.restore();return r};
/* ---------- the skeleton ---------- */
const BONE='#f8f1ff';
const skull=(x,y,rot,jaw,t,glow=0)=>at(x,y,rot,1.12,()=>{rr(-26,26+jaw,52,26,8,BONE);el(0,-4,50,46,BONE);el(-19,-4,15,16,ink,0);if(glow)el(-19,-4,10+3*S(t*20),10+3*S(t*20),'#ff4f8b',0);el(-17+4*S(t*2),-4,6,6,'#ffe14d',0);path(()=>{g.moveTo(12,-12);g.lineTo(30,4);g.moveTo(30,-12);g.lineTo(12,4)},0,6);path(()=>{g.moveTo(0,10);g.lineTo(-6,20);g.lineTo(6,20);g.closePath()},ink,2);path(()=>{for(let i=-1;i<2;i++){g.moveTo(i*12,30+jaw);g.lineTo(i*12,48+jaw)}},0,4)});
const bones=(c,t,hold)=>{const r=rig(c,P),d=r.d,[x,y]=r.ch,h=r.hip;limb(r.s2,r.e2,r.h2,11,BONE);el(...r.h2,10,10,BONE,5);
  for(const[p,k,f]of[[r.p2,r.k2,r.f2],[r.p1,r.k1,r.f1]]){limb(p,k,[f[0],f[1]-4],12,BONE);rr(f[0]-(d>0?10:34),f[1]-8,44,13,6,BONE,5)}
  limb([x,y],[(x+h[0])/2,(y+h[1])/2],h,13,BONE);for(let i=0;i<4;i++)limb([x-42+i*4,y+30+i*21],[x,y+18+i*21],[x+42-i*4,y+30+i*21],9,BONE);path(()=>{g.moveTo(h[0]-36,h[1]-14);g.quadraticCurveTo(h[0],h[1]+6,h[0]+36,h[1]-14);g.quadraticCurveTo(h[0]+30,h[1]+22,h[0],h[1]+16);g.quadraticCurveTo(h[0]-30,h[1]+22,h[0]-36,h[1]-14);g.closePath()},BONE);
  skull(r.hd[0],r.hd[1]-4,d*c.tilt*.16,c.mouth*12,t,c.glow);limb(r.s1,r.e1,r.h1,11,BONE);if(hold)hold(r.h1);el(...r.h1,11,11,BONE,5);return r};
const piece=(x,y,type,col,r=0,s=1)=>at(x,y,r,s,()=>path(()=>{if(type==='rook'){g.moveTo(-14,0);g.lineTo(-9,-28);g.lineTo(-14,-30);g.lineTo(-14,-44);g.lineTo(14,-44);g.lineTo(14,-30);g.lineTo(9,-28);g.lineTo(14,0)}else if(type==='king'){g.moveTo(-15,0);g.lineTo(-8,-36);g.lineTo(-14,-52);g.lineTo(-4,-48);g.lineTo(0,-64);g.lineTo(4,-48);g.lineTo(14,-52);g.lineTo(8,-36);g.lineTo(15,0)}else{g.moveTo(-13,0);g.quadraticCurveTo(-4,-12,-6,-22);g.arc(0,-30,10,2.2,.9);g.quadraticCurveTo(4,-12,13,0)}g.closePath()},col,5));
/* ---------- sets ---------- */
const lamp=(x,on=1,hat=0,sway=0)=>{if(on){g.globalAlpha=.16;el(x,330,150,150,'#ffe28a',0);g.globalAlpha=1}rr(x-7,360,14,262,4,'#5b2f2a',5);el(x,626,46,11,'#5b2f2a');at(x,360,sway,1,()=>{poly([[-34,-72],[34,-72],[58,6],[-58,6]],on?'#ffe28a':'#c9a25a');if(hat)at(0,-46,-.08,.92,()=>cap(1,'#f26b4e'))})};
const dorm=(t,o={})=>{const br=o.br||0,wob=(x,y)=>br*16*S(y*.013+t*3+x*.01),wv=(x,y0,y1)=>{for(let y=y0;y0<y1?y<=y1:y>=y1;y+=y0<y1?25:-25)g.lineTo(x+wob(x,y),y)};
  g.fillStyle='#3a9c95';g.fillRect(0,0,1280,500);g.fillStyle=br>0?mixc('#348c87','#7d5bd0',br*.5):'#348c87';for(let x=0;x<1280;x+=64){g.beginPath();const p=br*14*S(t*3+x*.02);wv(x-p,0,500);wv(x+32+p,500,0);g.fill()}
  g.fillStyle='#d98f4e';g.fillRect(0,500,1280,220);g.lineWidth=4;g.strokeStyle='#bd7638';for(let i=0;i<5;i++){g.beginPath();for(let x=0;x<=1280;x+=40)g.lineTo(x,528+i*44+br*7*S(x*.012+t*3+i));g.stroke()}
  rr(-10,488,1300,22,0,'#f3e6d2');
  rr(560,70,190,170,8,'#f3e6d2');rr(574,84,162,142,4,o.day?'#9fdcf2':'#232a5c');el(700,120,18,18,o.day?'#ffb84d':'#ffe28a',0);if(br>.3){el(694,117,2.5,3.5,ink,0);el(706,117,2.5,3.5,ink,0);path(()=>{g.moveTo(693,125);g.quadraticCurveTo(700,131,707,125)},0,3)}path(()=>{g.moveTo(655,84);g.lineTo(655,226);g.moveTo(574,155);g.lineTo(736,155)},0,7,'#f3e6d2');
  rr(90,90,150,200,4,'#f26b4e');el(165,170,44,44,'#ffd35c');path(()=>{for(let i=0;i<10;i++){const a=i*TAU/10+t*(.2+br);g.moveTo(165+52*C(a),170+52*S(a));g.lineTo(165+64*C(a),170+64*S(a))}},0,6);rr(112,250,106,14,4,'#f3e6d2',0);
  if(o.sun){const sh=o.sun===2;for(const s of[-1,1]){sh?path(()=>{g.moveTo(165+s*16-7,162);g.lineTo(165+s*16+7,162)},0,4):(el(165+s*16,162,8,9,'#fff',3),el(165+s*16+5,163,4,4,ink,0))}path(()=>{g.moveTo(147,180);g.quadraticCurveTo(165,200,183,180)},0,5)}
  g.save();g.translate(960,170);for(const s of[-1,1]){g.save();g.rotate(s*(.75+br*.5*S(t*4)));path(()=>{g.moveTo(-9,20);g.quadraticCurveTo(-14,-50,6,-92);g.quadraticCurveTo(14,-40,9,20);g.closePath()},'#dfe7ee',5);rr(-22,18,44,10,4,'#ffd35c',5);rr(-7,28,14,38,5,'#8c3b2e',5);g.restore()}g.restore();
  rr(1080,210,230,300,6,'#8a4f35');for(let j=0;j<3;j++){rr(1096,226+j*94,220,80,3,'#5b2f2a',4);let x=1104,n=0;const r=rng(7+j*31);while(x<1270){const w=14+r()*16,h=44+r()*24;rr(x,304+j*94-h-br*9*A(S(t*5+n++)),w,h,2,['#f26b4e','#ffd35c','#7d5bd0','#e8f0e8'][r()*4|0],4);x+=w}}
  rr(-30,420,270,120,16,'#7d5bd0');rr(-30,400,110,60,22,'#f3e6d2');rr(-30,520,270,36,6,'#8a4f35');lamp(985,1,o.hat,o.sway||0)};
const mixc=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));a=h(a);b=h(b);return'rgb('+a.map((v,i)=>Math.round(mix(v,b[i],k)))+')'};
const RB=['#ff4f8b','#ff9a3d','#ffe14d','#34d1a6','#3f7bff','#8f45e6'],GOLD=['#fff3c4','#ffe14d','#ffb13d','#ff7a3d','#c93a8a','#5b2a9c'];
const rings=(t,cs,cx=640,cy=290,sp=1.2)=>{for(let i=17;i>=0;i--){const r=((i+(t*sp)%1)*62);g.beginPath();for(let a=0;a<=64;a++){const th=a/64*TAU,R=r*(1+.09*S(th*6+t*2+i*.35));g.lineTo(cx+R*C(th)*1.15,cy+R*S(th))}g.fillStyle=cs[((i-Math.floor(t*sp))%6+6)%6];g.fill()}};
const checker=(t,o={})=>{g.fillStyle=o.a||'#f8f1ff';g.fillRect(0,500,1280,220);g.fillStyle=o.b||ink;const sc=(t*(o.sp??.8))%2;for(let r=-2;r<16;r++)for(let q=-16;q<16;q++){if((r+q)&1)continue;const z=v=>Math.max(.75,1+(v-sc)*.42),X=(u,Z)=>640+(u*150+(o.px||0))/Z+S(t*3+Z*2)*(o.w??10)/Z,z1=z(r),z2=z(r+1);if(z1===z2)continue;g.beginPath();g.moveTo(X(q,z1),500+220/z1);g.lineTo(X(q+1,z1),500+220/z1);g.lineTo(X(q+1,z2),500+220/z2);g.lineTo(X(q,z2),500+220/z2);g.fill()}};
const eyes=(t,n=5)=>{for(let i=0;i<n;i++){const a=t*.5+i*TAU/n;at(640+500*C(a),240+150*S(a),S(t+i)*.5,1,()=>{el(0,0,40,26+6*S(t*4+i),'#fff');el(8*S(t*2+i),0,15,15,RB[i%6],0);el(8*S(t*2+i),0,7,7,ink,0)})}};
const hookah=(t,o={})=>{rr(530,548,220,20,8,'#8a4f35');limb([560,570],[556,610],[552,650],10,'#8a4f35');limb([722,570],[726,610],[730,650],10,'#8a4f35');if(o.gone)return;
  g.save();if(o.fall){g.translate(640-o.fall*70,546+o.fall*o.fall*90);g.rotate(-o.fall*1.7);g.translate(-640,-546)}
  path(()=>{g.moveTo(606,546);g.bezierCurveTo(576,520,606,486,630,480);g.lineTo(654,480);g.bezierCurveTo(678,486,706,520,676,546);g.closePath()},'#3f7bff');rr(632,410,18,72,4,'#ffd35c');poly([[618,392],[664,392],[654,412],[628,412]],'#f26b4e');
  for(const[lw,c]of[[16,ink],[7,'#ff4f8b']])path(()=>{g.moveTo(652,452);g.bezierCurveTo(740,440,700,520,740,538)},0,lw,c);g.restore();
  if(!o.fall)for(let i=0;i<4;i++){const u=(t*.4+i/4)%1;g.globalAlpha=(1-u)*.7;el(641+S(u*7+i)*18,384-u*130,8+u*22,8+u*20,'#fff',0);g.globalAlpha=1}};
const door=(x,col,op,label,inside='#241a3c')=>{rr(x-64,360,128,268,4,'#5b2f2a');rr(x-52,372,104,256,2,inside,4);if(op<.97){const w=104*(1-op*.86);poly([[x-52,372],[x-52+w,372+op*16],[x-52+w,628+op*14],[x-52,628]],col);if(op<.5){el(x-52+w-16,506,6,6,'#ffd35c',4);if(label){g.font='34px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle=ink;g.fillText(label,x-52+w/2,424);g.textAlign='left'}}}};
/* ---------- overlays ---------- */
const word=(tx,x,y,sz,r,a,b,t,col)=>{if(!W(t,a,b))return;const p=(t-a),k=(1+.5*Math.exp(-p*14)*Math.cos(p*34))*Math.min(1,p*14),o=cl((b-t)/.12);g.save();g.globalAlpha=o;g.translate(x+S(t*40)*2,y);g.rotate(r);g.scale(k,k);big(tx,sz,col);g.restore()};
const big=(tx,sz,col)=>{g.font=sz+'px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=sz*.3;g.strokeStyle=ink;g.strokeText(tx,0,0);if(col!=='#fff'&&sz>60){g.lineWidth=sz*.12;g.strokeStyle='#fff';g.strokeText(tx,0,0)}g.fillStyle=col;g.fillText(tx,0,0);g.textAlign='left'};
const bubble=(l,h,t,o={})=>{const p=t-l[0],tx=l[3];g.font=(o.size||44)+'px "Lilita One"';let rows=[tx];if(tx.length>24&&!o.size){const m=tx.length/2;let c=-1;for(let i=0;i<tx.length;i++)if(tx[i]===' '&&(c<0||A(i-m)<A(c-m)))c=i;rows=[tx.slice(0,c),tx.slice(c+1)]}
  const lh=(o.size||44)*1.12,w=Math.max(...rows.map(r=>g.measureText(r).width))+60,hh=lh*rows.length+30,hx=cl(h[0],50,1230),y=cl(h[1]-hh-42,22,560),x=cl(hx-w/2,24,1256-w),q=Math.min(1,p*9)*(1+.18*Math.exp(-p*10)*S(p*30)),f=o.fill||'#fff',ty=y+hh+34,s=hx<640?1:-1;
  g.save();g.lineJoin='round';g.translate(hx,ty);g.scale(q,q);g.translate(-hx,-ty);if(o.shake)g.translate(S(t*50)*4,C(t*43)*4);const tl=cl(hx,x+46,x+w-46);path(()=>{g.moveTo(tl-20,y+hh-8);g.lineTo(hx+s*8,ty);g.lineTo(tl+20,y+hh-8)},f);rr(x,y,w,hh,34,f);g.fillStyle=f;g.fillRect(tl-17,y+hh-14,34,11);g.fillStyle=ink;g.textBaseline='middle';let n=Math.floor(Math.max(0,p-.06)*26)+1;rows.forEach((r,i)=>{g.fillText(r.slice(0,Math.max(0,n)),x+30,y+17+lh*(i+.5));n-=r.length+1});g.restore()};
const caption=(l,t)=>{const p=t-l[0];g.save();g.globalAlpha=cl(p*8)*cl((l[1]-t)*8);g.translate(640,672);g.font='42px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=14;g.strokeStyle=ink;{const w=g.measureText(l[3]).width/2+30;rr(-w,-34,2*w,66,33,ink,0)}g.strokeText(l[3],0,0);g.fillStyle='#ffe14d';g.fillText(l[3],0,0);g.restore()};

const think=(l,h,t)=>{const p=t-l[0],tx=l[3];g.font='42px "Lilita One"';const w=g.measureText(tx).width+70,hh=78,hx=cl(h[0],50,1230),y=cl(h[1]-hh-72,36,560),x=cl(hx-w/2,40,1240-w),q=Math.min(1,p*8),f='#dff1ff';
  g.save();g.globalAlpha=q;for(const[dx,dy,r]of[[0,-16,8],[8,-36,11]])el(hx+dx,h[1]+dy+3*S(t*3+r),r,r*.85,f,5);const c=[],n=Math.round(w/52);for(let i=0;i<=n;i++){c.push([x+i*w/n,y+6]);c.push([x+i*w/n,y+hh-6])}c.push([x-8,y+hh/2],[x+w+8,y+hh/2]);
  c.forEach(([a,b],i)=>el(a,b,31+3*S(t*2+i),25+2*C(t*2+i),f,12));c.forEach(([a,b],i)=>el(a,b,31+3*S(t*2+i),25+2*C(t*2+i),f,0));g.fillStyle=f;g.fillRect(x,y,w,hh);g.fillStyle='#2a4a7c';g.textBaseline='middle';g.textAlign='center';g.fillText(tx,x+w/2,y+hh/2+2);g.textAlign='left';g.restore()};
