// Don't Answer the Door. Each scene: cam(t)->[cx,cy,zoom], draw(t)->{who:[headX,headTopY]}, over(t), grade(t)->[saturation,tint,tintAmount]
const shots=(t,L)=>{let s=L[0];for(const q of L)if(t>=q[0])s=q;return[s[1]+(s[5]||0)*(t-s[0]),s[2],s[3]+(s[4]||0)*(t-s[0])]};
const EX={G:92,D:94,B:94,M:114};
const pp=(c,t,h)=>{const r=person(c,t,h);r.id=c.id;return r};
const top=r=>[r.cx+(r.hd[0]-r.cx)*r.Q,628+(r.hd[1]-EX[r.id]-628)*r.Q+(r.yy||0)*r.Q];
const shadow=(x,w=70,y=632)=>{g.globalAlpha=.25;el(x,y,w,10,ink,0);g.globalAlpha=1};
const h1=(n,k=1)=>{const v=S(n*127.1*k+k*311.7)*43758.5453;return v-Math.floor(v)};
const col=(a,b,k)=>mixc(a,b,cl(k));
const env=t=>ENV?ENV[Math.max(0,Math.min(ENV.length-1,Math.round((SC.t0+t)*30)))]:0;
const ctext=(tx,x,y,sz,c=ink)=>{g.font=sz+'px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle=c;g.fillText(tx,x,y);g.textAlign='left'};
const IR=['#ffc2e6','#bcd4ff','#b5f5e0','#fff0a8','#ffcfb0','#d8c2ff'];
/* ---------- props ---------- */
const ball=(x,y,r,a=0,ir=0,t=0)=>at(x,y,a,r/30,()=>{el(0,0,30,30,ir?IR[Math.floor(t*6)%6]:'#fff');g.save();g.beginPath();g.arc(0,0,27,0,TAU);g.clip();for(let i=0;i<5;i++){const w=i*TAU/5;path(()=>{for(let q=0;q<5;q++){const z=w+q*TAU/5;g.lineTo(26*C(w)+9*C(z),26*S(w)+9*S(z))}g.closePath()},ir?IR[(Math.floor(t*6)+2+i)%6]:'#3f7bff',4);path(()=>{g.moveTo(9*C(w),9*S(w));g.lineTo(18*C(w),18*S(w))},0,4)}path(()=>{for(let q=0;q<5;q++){const z=q*TAU/5;g.lineTo(10*C(z),10*S(z))}g.closePath()},ir?IR[(Math.floor(t*6)+4)%6]:'#3f7bff',4);g.restore();el(0,0,30,30,null)});
const cat=(x,y,s,d,t,o={})=>at(x,y,0,1,()=>{g.scale(s*d,s);const c='#f59a3d',c2='#d9772a',tl=S(t*1.7)*18;
  path(()=>{g.moveTo(-34,-10);g.bezierCurveTo(-90,-6,-84,-56,-70-tl*.4,-84+A(tl)*.4)},0,24);path(()=>{g.moveTo(-34,-10);g.bezierCurveTo(-90,-6,-84,-56,-70-tl*.4,-84+A(tl)*.4)},0,13,c);
  path(()=>{g.moveTo(-42,0);g.bezierCurveTo(-60,-60,-24,-92,6,-90);g.bezierCurveTo(38,-88,42,-30,38,0);g.closePath()},c);path(()=>{for(const q of[-50,-34,-18]){g.moveTo(-44-q*.1,q);g.lineTo(-22,q+4)}},0,5,c2);el(24,-2,15,8,c,5);el(0,-2,15,8,c,5);
  g.save();g.translate(12+(o.tip||0)*4,-108);g.rotate(o.rot||0);poly([[-38,-14],[-34,-52],[-8,-30]],c);poly([[38,-14],[34,-52],[8,-30]],c);el(0,0,44,36,c);path(()=>{for(const q of[-10,0,10]){g.moveTo(q,-34);g.lineTo(q*.8,-20)}},0,5,c2);
  const w=o.wide||0,bl=o.shut||(!o.stare&&(t+.8)%3.6<.14);for(const q of[-17,17]){el(q,-4,13+w*3,14+w*4,'#eaf7c0',4.5);el(q+(o.look||0)*5,-3+(o.lookY||0)*5,3.5+w*5,8+w*2,ink,0);if(bl||o.lid){g.save();g.beginPath();g.ellipse(q,-4,13+w*3,14+w*4,0,0,TAU);g.clip();g.fillStyle=c;g.fillRect(q-20,-24,40,bl?46:16+6*(o.lid||0));path(()=>{const k=bl?6:-8+6*(o.lid||0);g.moveTo(q-20,k);g.lineTo(q+20,k)},0,4.5);g.restore()}}
  poly([[-5,10],[5,10],[0,16]],'#ff8fa8',4);path(()=>{g.moveTo(-11,20);g.quadraticCurveTo(-5,26,0,17);g.quadraticCurveTo(5,26,11,20)},0,4);path(()=>{for(const q of[-1,1])for(const k of[0,8]){g.moveTo(q*26,10+k);g.lineTo(q*56,6+k*1.8)}},0,3);g.restore()});
// recliner with Gus in it. Seat hinge at (0,0), faces right.
const lounger=(f)=>{if(!f){path(()=>{g.moveTo(-20,14);g.lineTo(-46,106);g.moveTo(190,14);g.lineTo(208,106);g.moveTo(-140,-120);g.lineTo(-104,106)},0,22);path(()=>{g.moveTo(-20,14);g.lineTo(-46,106);g.moveTo(190,14);g.lineTo(208,106);g.moveTo(-140,-120);g.lineTo(-104,106)},0,11,'#d5dcea');
   poly([[-14,-4],[-150,-206],[-122,-226],[24,-16]],'#f4f7fc');path(()=>{for(let i=0;i<5;i++){g.moveTo(-32-i*24,-40-i*36);g.lineTo(-6-i*24,-58-i*36)}},0,4,'#b9c4d9');rr(-20,-8,290,24,10,'#f4f7fc')}
  else{path(()=>{g.moveTo(-66,-66);g.lineTo(66,-66);g.quadraticCurveTo(82,-66,80,-46);g.lineTo(76,8)},0,22);path(()=>{g.moveTo(-66,-66);g.lineTo(66,-66);g.quadraticCurveTo(82,-66,80,-46);g.lineTo(76,8)},0,11,'#f4f7fc')}};
const chairGus=(X,Y,s,r,t,o={},_t,h,extra)=>{let hx,hy;at(X,Y,r,s,()=>{lounger(0);if(!o.empty){g.save();g.translate(-657,-505);
   const c=act('G',t,{x:600,y:-70,rot:-.5,lounge:1,bob:107.5,f:[.55,.62],b:[-.3,.8],...o});c.sit=0;const R0=pp(c,t,h);g.restore()}lounger(1);if(extra)extra()});
  const q=[-86,-272];return[X+s*(q[0]*C(r)-q[1]*S(r)),Y+s*(q[0]*S(r)+q[1]*C(r))]};
/* ---------- sets ---------- */
const cloud=(x,y,s,c='#fff')=>at(x,y,0,s,()=>path(()=>{g.moveTo(-70,20);g.bezierCurveTo(-96,-14,-44,-34,-26,-20);g.bezierCurveTo(-10,-54,44,-44,42,-14);g.bezierCurveTo(88,-20,84,24,58,20);g.closePath()},c,5));
const sun=(x,y,t,c='#ffe27a',r=54)=>{el(x,y,r,r,c);for(let i=0;i<12;i++){const a=i*TAU/12+t*.25;path(()=>{g.moveTo(x+(r+16)*C(a),y+(r+16)*S(a));g.lineTo(x+(r+34)*C(a),y+(r+34)*S(a))},0,8,c)}};
const tuft=(x,y,h,t,c)=>path(()=>{for(let i=-2;i<3;i++){const w=S(t*1.6+x*.02+i)*5;g.moveTo(x+i*8-5,y);g.quadraticCurveTo(x+i*9,y-h*.6,x+i*13+w,y-h*(1-.12*A(i)));g.quadraticCurveTo(x+i*9+5,y-h*.5,x+i*8+5,y)}},c,4);
const flower=(x,y,h,i,t)=>{const w=S(t*1.4+i)*6;path(()=>{g.moveTo(x,y);g.quadraticCurveTo(x,y-h/2,x+w,y-h)},0,6,'#2f8a4c');for(let q=0;q<6;q++){const a=q*TAU/6+t*.2;el(x+w+11*C(a),y-h+11*S(a),8,8,['#ff7fb8','#fff','#ffcf33','#b58aff'][i%4],4)}el(x+w,y-h,7,7,'#ff9a3d',4)};
const yard=(t,o={})=>{const k=o.glow||0,n=o.dusk||0,sk=n?'#4a4a98':col('#8fd6ee','#a8f0ff',k);g.fillStyle=sk;g.fillRect(0,0,1280,520);
  if(n){for(let i=0;i<4;i++){g.fillStyle=['#6a4f9f','#a85a94','#e8787a','#ffa866'][i];g.fillRect(0,150+i*62,1280,300)}for(let i=0;i<30;i++)el(h1(i)*1280,h1(i,2)*150,2+S(t*2+i),2+S(t*2+i),'#fff6dd',0)}
  else{sun(1130,95,t*(1+k*2));if(k)for(let i=0;i<4;i++)path(()=>g.arc(1130,95,100+((i+t*.6)%4)*60,0,TAU),0,7,RB[i%6])}
  for(let i=0;i<4;i++)cloud(((i*370+t*8)%1500)-110,80+(i%3)*42,.8+.2*(i%2),n?'#d890a8':k?col('#fff',IR[i%6],.6+.4*S(t*2+i)):'#fff');
  // the school
  const bc=n?'#7a4460':'#d9785a';rr(660,190,420,260,4,bc);poly([[640,194],[1100,194],[1060,136],[680,136]],n?'#4a3560':'#7a4a6a');rr(830,84,80,70,4,bc);poly([[818,88],[922,88],[870,38]],n?'#4a3560':'#7a4a6a');el(870,118,22,22,'#fff',5);path(()=>{g.moveTo(870,118);g.lineTo(870+15*S(t*.2),118-15*C(t*.2));g.moveTo(870,118);g.lineTo(880,122)},0,4);for(let i=0;i<5;i++)rr(684+i*78,224,54,62,3,n?(i===3?'#ffe28a':'#3a3560'):'#c8ecf8',5);ctext('SCHOOL',870,172,28,'#fff');
  // tree
  const bs=k*.05*S(t*2.4);limb([190,520],[176,400],[196,290],46,n?'#4a3040':'#8a5a3a');for(const[x,y,r]of[[110,250,84],[270,250,88],[190,180,104]])el(x,y,r*(1+bs),r*(1-bs*.5),n?'#3a4a6a':col('#4aa85a','#46d67a',k));if(k)path(()=>{for(const[x,y]of[[110,250],[270,240],[190,170]])for(let r=22;r<70;r+=22){g.moveTo(x+r,y);g.arc(x,y,r+4*S(t*3+r),0,TAU)}},0,5,'#a8ffb8');
  if(o.behind)o.behind();
  // fence
  for(let i=0;i<17;i++){const x=i*80-20,h=k*8*S(t*2.2+i*.6),c=n?(i%2?'#8a5a6a':'#7d5062'):(i%2?'#f0c990':'#e6b978');path(()=>{g.moveTo(x,540);g.lineTo(x,384+h);g.lineTo(x+36,358+h);g.lineTo(x+72,384+h);g.lineTo(x+72,540);g.closePath()},c,5)}
  // lawn: it breathes
  const br=k?10*S(t*1.9):0;path(()=>{g.moveTo(-20,740);for(let x=-20;x<=1300;x+=40)g.lineTo(x,500-br*(.6+.6*S(x*.006+1)));g.lineTo(1300,740);g.closePath()},n?'#3f6a6a':col('#6cc25a','#5fe06a',k));
  for(let i=0;i<22;i++)tuft(30+i*60,520+h1(i,4)*26-br*.8,(26+h1(i,5)*14)*(1+br*.035),t*(1+k),n?'#335a5c':i%2?'#4aa84a':col('#58b850','#a0ff70',k));
  for(let i=0;i<7;i++)flower([360,420,520,610,980,1060,1190][i],526+6*S(i*3)-br*.6,(54+i%3*16)*(1+k*.15*S(t*1.9)),i,t*(1+k));
  // deck
  g.fillStyle=n?'#7a5068':'#c98d5a';g.fillRect(-20,566,1320,200);path(()=>{g.moveTo(-20,566);g.lineTo(1300,566);for(let i=0;i<4;i++){g.moveTo(-20,600+i*36);for(let x=-20;x<=1300;x+=40)g.lineTo(x,600+i*36+k*5*S(x*.012+t*2.4+i))}},0,5,n?'#553650':'#96603a');path(()=>{g.moveTo(-20,566);g.lineTo(1300,566)},0,6)};
/* ---------- the door ---------- */
const THING=[(t)=>{el(0,0,17,17,'#ff9a3d',4);path(()=>g.ellipse(0,0,29,8,-.3,0,TAU),0,4)},(t)=>{path(()=>{g.moveTo(-20,0);g.quadraticCurveTo(0,-18,16,0);g.lineTo(28,-11);g.lineTo(28,11);g.lineTo(16,0);g.quadraticCurveTo(0,18,-20,0);g.closePath()},'#34b1d6',4);el(-9,-3,3,3,ink,0)},(t)=>{path(()=>{g.moveTo(-10,-22);g.lineTo(9,-22);g.lineTo(9,2);g.quadraticCurveTo(28,6,24,18);g.lineTo(-4,18);g.quadraticCurveTo(-12,12,-10,-22);g.closePath()},'#ff4f8b',4)},(t)=>{rr(-14,-14,26,28,5,'#ffe14d',4);path(()=>g.arc(14,0,8,-1.4,1.4),0,4)},(t)=>{path(()=>{for(let i=0;i<10;i++){const a=i*PI/5-PI/2,r=i%2?9:22;g.lineTo(r*C(a),r*S(a))}g.closePath()},'#ffcf33',4)},(t)=>{path(()=>{g.moveTo(0,20);g.bezierCurveTo(-32,-4,-14,-26,0,-8);g.bezierCurveTo(14,-26,32,-4,0,20);g.closePath()},'#e8574a',4)},(t)=>{rr(-19,-13,38,26,3,'#8f6ad0',4);path(()=>{g.moveTo(0,-13);g.lineTo(0,13)},0,4)},(t)=>{poly([[0,-20],[20,14],[-20,14]],'#f5c05a',4);el(-3,4,4,4,'#d9402f',0);el(6,8,3,3,'#d9402f',0)}];
const everything=(x,y,w,h,t)=>{g.save();g.beginPath();g.rect(x,y,w,h);g.clip();const cx=x+w/2,cy=y+h*.45;for(let i=9;i>=0;i--){const R=(i+(t*.9)%1)*Math.max(w,h)*.085;el(cx,cy,R,R*1.25,IR[((i-Math.floor(t*.9))%6+6)%6],0)}
  for(let i=0;i<13;i++){const u=1-((t*.16+h1(i,3))%1),a=i*2.4+t*.35,R=u*Math.max(w,h)*.68;at(cx+R*C(a)*.8,cy+R*S(a),a+t,(.3+u*.95)*Math.max(1,h/420),()=>THING[i%8](t))}el(cx,cy,9,11,'#fff',0);g.restore()};
// k: how open 0..1, f: face 0..1
const column=(x,y,w,h,k,f,m,t,o={})=>{const L=x-w/2,T=y-h/2;for(let i=5;i>=1;i--){g.globalAlpha=.9;const q=i*9+3*S(t*2+i);g.beginPath();g.roundRect(L-q,T-q,w+2*q,h+2*q,18+q);g.fillStyle=IR[((i-Math.floor(t*2.4))%6+6)%6];g.fill()}g.globalAlpha=1;rr(L,T,w,h,14,'#fff',f>.02?6:0);
  if(f<=.02)return;g.save();g.globalAlpha=cl(f);const ey=T+h*.13,lx=(o.look??-1)*8,ly=(o.lookY||0)*8;
  for(const q of[-1,1]){const X=x+q*w*.2;el(X,ey,w*.115,w*.13*cl(f*1.4),'#fff');el(X+lx,ey+3+ly,w*.045,w*.055,ink,0);el(X+lx+3,ey-1+ly,3,3,'#fff',0);const bl=t%4.1<.14;g.save();g.beginPath();g.ellipse(X,ey,w*.115,w*.13,0,0,TAU);g.clip();g.fillStyle=IR[1];g.fillRect(X-50,ey-60,100,bl?120:46-(o.wide||0)*22);path(()=>{const z=bl?ey+12:ey-14-(o.wide||0)*22;g.moveTo(X-50,z);g.lineTo(X+50,z)},0,5);g.restore()}
  // letterbox mouth
  const my=T+h*.29,mw=w*.5;rr(x-mw/2-10,my-19,mw+20,40,8,'#ffd35c',5);rr(x-mw/2,my-10,mw,22,4,ink,0);const fl=22*(1-m*.85);rr(x-mw/2,my-11,mw,fl+2,4,'#ffe9a0',4);
  // doorway in the lower part
  const dx=L+w*.17,dw=w*.66,dy=T+h*.41,dh=h*.59-3;rr(dx,dy,dw,dh,3,'#e8e0f8',6);if(k>.01){everything(dx+3,dy+3,dw-6,dh-4,t)}const W1=dw*(1-k*.86);poly([[dx,dy],[dx+W1,dy+k*16],[dx+W1,dy+dh+k*14],[dx,dy+dh]],'#fbf8ff');if(k<.5){for(const q of[0,1])rr(dx+dw*.17,dy+dh*(.1+q*.46),dw*.62*(1-k),dh*.34,4,'#efe8fb',5)}el(dx+W1-14*(1-k*.6),dy+dh*.52,8,8,'#ffd35c',5);g.restore()};
/* ---------- the dancers ---------- */
const HUE=[[0,'#1f4fb0','#2a62cc'],[4.5,'#1f4fb0','#2a62cc'],[7.4,'#149a7c','#1fb592'],[8.8,'#3fae45','#58c65a'],[9.8,'#e8c02a','#f7d447'],[10.9,'#ee7f2a','#ff9742'],[12.0,'#c62f3a','#dc4450'],[13.6,'#6a1530','#7c1c3a'],[15.3,'#0c0918','#0c0918']];
const hue=(t,j)=>{for(let i=1;i<HUE.length;i++)if(t<HUE[i][0])return col(HUE[i-1][j],HUE[i][j],sm((t-HUE[i-1][0])/(HUE[i][0]-HUE[i-1][0])));return HUE[HUE.length-1][j]};
const dancer=(x,y,s,i,t,o={})=>{const b=t*TAU*1.033+i,hop=-A(S(b/1))*26*(o.e??1),c=[['#5fd0ff','#7dffcf','#a3a0ff','#5df0a0'][i%4],['#ffe14d','#ff9a3d','#ff7fb8','#fff'][i%4]][o.warm?1:0];at(x,y+hop,.16*S(b)*(o.e??1),s,()=>{
  for(const q of[-1,1]){limb([q*18,30],[q*26,54],[q*22+8*S(b+q),78-hop*.6],10,ink);limb([q*36,-6],[q*66,-10-20*S(b)],[q*70,-46*S(b+q*.6)-10],10,ink);el(q*70,-46*S(b+q*.6)-10,9,9,c,5)}
  const k=i%4;if(k===0)poly([[0,-56],[50,38],[-50,38]],c);else if(k===1)rr(-42,-44,84,84,10,c);else if(k===2)el(0,0,48,46,c);else poly([[0,-58],[46,0],[0,46],[-46,0]],c);
  for(const q of[-14,14]){el(q,-2,11,13,'#fff',4.5);el(q+3*S(t*2+i),0,4.5,5.5,ink,0)}const m=o.m||0;m>.1?el(0,22,9,3+8*m,'#6d1f3b',4):path(()=>{g.moveTo(-10,18);g.quadraticCurveTo(0,27,10,18)},0,5)})};
/* ---------- indoors ---------- */
const laptop=(x,y,d,t,c)=>{poly([[x-70,y],[x+70,y],[x+84,y+20],[x-84,y+20]],'#cfd6e4',5);poly([[x-74,y+4],[x+74,y+4],[x+66,y-88],[x-66,y-88]],c,6);el(x,y-42,11,11,'#fff',4)};
const desk=(x,y,w,c)=>{rr(x-w/2+18,y+20,w-36,220,0,c);for(const q of[-1,1])rr(x+q*w*.23-w*.19,y+48,w*.38,80,8,null,5);rr(x-w/2,y,w,28,6,c)};
/* ---------- scenes ---------- */
const boing=(t,a,d=.5)=>t>a&&t<a+d?Math.exp(-(t-a)*6)*S((t-a)*40):0;
const F={
open:{cam:t=>shots(t,[[0,600,380,1.1,.015],[2.35,880,360,1.35,.02],[4.05,640,380,1.06,.02],[5.45,950,330,1.75,.05]]),
 draw(t){g.fillStyle='#8fd6ee';g.fillRect(0,0,1280,560);sun(120,90,t);for(let i=0;i<3;i++)cloud(300+i*160+t*8,70+(i%2)*60,.8);for(let i=0;i<7;i++)el(20+i*90,520,70,60,i%2?'#4aa85a':'#58b868',5);
  rr(720,-40,620,600,0,'#f3e0b8');for(let j=0;j<14;j++)path(()=>{g.moveTo(723,10+j*40);g.lineTo(1300,10+j*40)},0,3,'#dcc490');rr(752,130,110,130,5,'#fff');rr(766,144,82,102,2,'#c8f0ff',4);
  rr(1030,110,190,450,6,'#fff');rr(1048,128,154,430,3,'#3aa0a0');rr(1066,150,118,130,4,'#2f8888',5);rr(1066,430,118,100,4,'#2f8888',5);rr(1080,340,90,30,6,'#ffd35c',5);path(()=>{g.moveTo(1090,355);g.lineTo(1160,355)},0,6);el(1186,400,8,8,'#ffd35c',4);el(1240,340,9,9,'#fff',4);
  g.fillStyle='#6cc25a';g.fillRect(-20,546,1320,190);path(()=>{g.moveTo(-20,546);g.lineTo(1300,546)},0,6);poly([[-20,600],[1300,600],[1300,740],[-20,740]],'#cfcbd8',5);rr(1000,548,250,30,4,'#e6e0ee',5);
  shadow(890);const gp=bell(t,5.75,6.35,.12),wv=W(t,4.1,5.45);const G0=pp(act('G',t,{x:890,dir:-1,brow:t<4?-.2:t>5.4?.7:.4,lids:0,wide:t>5.4?.5:.05,cheeks:t>5.45&&t<5.85?.12:0,up:gp,bob:-gp*10,look:t>5.4?.2:.3,smile:wv,f:wv?[.6,-.4+.25*S(t*13)]:[.1,.96]}),t);
  // the car
  const a=Math.max(0,t-4.25),X=350-a*a*760-0,sh=S(t*38)*1.5;if(X>-420){shadow(X,200,672);at(X,sh,0,1,()=>{path(()=>{g.moveTo(-210,640);g.lineTo(-214,560);g.quadraticCurveTo(-200,520,-130,514);g.lineTo(-76,428);g.quadraticCurveTo(-66,414,-40,414);g.lineTo(110,414);g.quadraticCurveTo(140,414,150,436);g.lineTo(178,512);g.quadraticCurveTo(214,520,212,560);g.lineTo(212,640);g.closePath()},'#ffc23d');rr(-52,432,170,82,12,'#bfe6f5')});
    g.save();g.beginPath();g.rect(X-49,380,164,132);g.clip();const M0=act('M',t,{x:X+36,y:120,sc:.8,dir:1,brow:-.1,noArms:1,look:.4});pp(M0,t);g.restore();at(X,sh,0,1,()=>{rr(-52,432,170,82,12,null);path(()=>{g.moveTo(-60,520);g.lineTo(-60,630);g.moveTo(130,520);g.lineTo(130,630)},0,5);rr(80,540,34,10,5,'#fff',4);for(const q of[-120,122]){el(q,644,44,44,ink,0);at(q,644,-a*20,1,()=>{el(0,0,22,22,'#cfd6e4',5);path(()=>{g.moveTo(-18,0);g.lineTo(18,0);g.moveTo(0,-18);g.lineTo(0,18)},0,4)})}rr(-222,580,26,20,5,'#fff6b0',5);rr(196,580,22,20,4,'#e8403a',5);for(let i=0;i<4;i++)rr(-20+i*28,402-14*(i%2),30,14+14*(i%2),4,['#e8574a','#3f7bff','#7fdcc0','#8f6ad0'][i],4)});
    if(a>0)for(let i=0;i<4;i++){const u=(a*2+i/4)%1;g.globalAlpha=1-u;el(X+230+u*120,630-u*40,10+u*24,10+u*20,'#fff',4);g.globalAlpha=1}}
  return{G:top(G0),M:[X+36,400]}},
 over(t){word('GULP',200,200,125,-.1,5.78,6.8,t,'#8fe6f2')}},
title:{cam:()=>[640,360,1],draw(t){g.fillStyle='#3aa0a0';g.fillRect(0,0,1280,720);const kn=[.12,.32,.52].reduce((a,q)=>a+boing(t,q,.18),0)*8,op=sm((t-2.3)/.9);
  at(640+kn,360,0,1,()=>{rr(-330,-420,660,900,0,'#fff');everything(-300,-400,600,860,t);const w=600*(1-op*.9);g.save();poly([[-300,-390],[-300+w,-390+op*30],[-300+w,400+op*40],[-300,400]],'#2c7f7f');g.beginPath();g.rect(-300,-400,Math.max(0,w),900);g.clip();g.translate(-300,0);g.scale(1-op*.9,1);
   rr(40,-330,520,60,8,'#256c6c',5);rr(40,210,520,130,8,'#256c6c',5);el(560,165,18,18,'#ffd35c');rr(180,236,240,56,10,'#ffd35c',5);path(()=>{g.moveTo(200,264);g.lineTo(400,264)},0,9);
   const L=[["DON'T",150,-190,'#fff'],['ANSWER',128,-60,'#fff'],['THE DOOR',118,72,'#ffcf33']];L.forEach(([x,s,y,c],i)=>{const q=t-.12-i*.2;if(q<0)return;at(300,y,-.03+.02*i,1+.35*Math.exp(-q*12)*C(q*30),()=>big(x,s,c))});g.restore()});
  if(op>.02){g.globalAlpha=op*.35;poly([[640-300+600*(1-op*.9),0],[940,0],[1280,720],[640-300+600*(1-op*.9),720]],'#fff8d8',0);g.globalAlpha=1}return{}}},
deck:{cam:t=>shots(t,[[0,640,380,1.06,.012],[2.85,560,470,2.0,.04],[5.3,620,420,1.3,.02],[7.5,640,360,1.08,.01],[10.5,640,360,1.03,.02]]),
 draw(t){const bx=t<8.05?mix(980,480,cl((t-7.45)/.6)):t<8.5?mix(480,700,cl((t-8.05)/.45)):700,by=t<8.05?360-150*S(cl((t-7.45)/.6)*PI*.8)-0:t<8.5?230+390*Math.pow(cl((t-8.05)/.45),1.6)-60*S(cl((t-8.05)/.45)*PI):600;
  const th=t>10.7,u=(t-10.7)/.75;const hold=W(t,9.6,10.7);yard(t,{behind(){if(!W(t,1.0,1.0)&&t<6.8){const z=(t*.7)%1.6;if(z<1)ball(760+z*160,390-S(z*PI)*110,22,t*4)}if(th&&u>.55&&u<1.15)ball(mix(620,960,u),mix(520,360,u)-S(cl(u)*PI)*320,24,t*8)}});
  shadow(560,230,672);const pad0=W(t,2.6,7.4),bk=t>8.05&&t<8.5?1:0;
  const H=chairGus(560,560,1,0,t,{wig:.5,look:t<2.6?.9:pad0?.3:.2,lookY:t<2.6?.6:pad0?.9:0,brow:bk?-.4:.4,blink:bk,noBlink:bk,tilt:boing(t,8.05)*2,smile:t<3||t>11,f:pad0?[.62,.35+.03*S(t*18)]:th&&t<11?[.5,-.95]:hold?[.75,-.1]:[.55,.62],still:pad0||hold||th||t<2.6,wide:.1},t,h=>{if(pad0)at(h[0]+22,h[1]-44,.5,1,()=>{rr(-62,-52,124,96,4,'#fff8d8',5);g.save();ctext('1. WHO AM I',0,-26,20);if(t>4.0)ctext('2. LUNCH'.slice(0,Math.ceil((t-4)*14)),-14,4,20);g.restore();rr(-66,-60,132,14,4,'#e8574a',5)});if(hold)ball(h[0]+4,h[1]-30,24,0)});
  if(W(t,7.45,9.6))ball(bx,by,24,t<8.5?t*9:0);if(th&&u<=.55)ball(mix(620,960,u),mix(520,360,u)-S(cl(u)*PI)*320,24,t*8);cat(930,650,1.12,-1,t,{look:.5,lookY:-.1,lid:W(t,5.4,7.4)?1:0,wide:W(t,8.05,9)?1:0});return{G:H,F:[960,356]}},
 over(t){word('BONK',300,250,120,-.12,8.07,8.75,t,'#ffe14d')}},
deck2:{grade:t=>t<4?[.75,'#fff',0]:[1,'#fff',0],cam:t=>shots(t,[[0,600,400,1.25,.02],[2.0,480,350,1.7,.03],[3.25,900,560,2.0,.06],[4.05,620,400,1.12,.02],[6.5,500,390,1.45,.02],[8.4,700,430,1.2,.02],[10.45,930,540,2.2,.12],[11.7,500,370,1.45,.04]]),
 draw(t){const k=t>4.05?sm((t-4.05)/.4)*.7+.3*cl((t-4)/8):0,gp=bell(t,2.5,3.0,.12);yard(t,{glow:k});shadow(560,230,672);const cl0=t>13.55;
  const H=chairGus(560,560,1,0,t,{wig:k,look:W(t,8.4,11.6)?.9:W(t,4,8.4)?.8:.2,lookY:W(t,4,6.5)?.5:W(t,8.4,11.6)?.6:0,wide:k?.6:0,brow:k?.8:-.2,smile:t>4&&t<13.6||cl0,cheeks:W(t,2.05,2.6)?.12:0,up:gp,blink:cl0?1:0,noBlink:cl0,f:W(t,6.6,8)?[.5,.75+.06*S(t*8)]:[.55,.62],still:t>13},t);
  cat(930,650,1.12,-1,t,{look:.4,lid:W(t,3.2,4)?1:0,wide:W(t,10.45,11.7)?.35:0,stare:W(t,10.4,11.7)||W(t,3.2,3.5)});if(k>.2)for(let i=0;i<9;i++){const u=(t*.12+h1(i))%1;g.globalAlpha=S(u*PI);el(h1(i,3)*1280+40*S(t+i),600-u*420,6,6,['#ffe14d','#fff','#ff8ad0'][i%3],0);g.globalAlpha=1}return{G:H}},
 over(t){word('GULP',930,220,130,-.1,2.52,3.2,t,'#8fe6f2');const q=sm((t-13.75)/.75);if(q>0){g.fillStyle='#1f2f70';for(const s of[0,1]){g.beginPath();g.moveTo(-10,s?730:-10);g.lineTo(1290,s?730:-10);const y=s?mix(760,350,q):mix(-60,370,q);g.lineTo(1290,y);g.quadraticCurveTo(640,y+(s?1:1)*mix(s?60:-60,30,q)+(s?0:20),-10,y);g.closePath();g.fill();g.lineWidth=10;g.strokeStyle=ink;g.stroke()}}}},
shapes:{cam:t=>shots(t,[[0,640,360,1.0,.015],[2.2,560,360,1.2,.015],[4.45,900,330,1.35,.02],[5.8,470,360,1.35,.03],[7.4,640,360,1.0,.01],[9.05,480,350,1.4,.03],[10.8,640,360,1.0,.008],[13.7,480,350,1.25,.02]]),
 draw(t){const c1=hue(t,1),c2=hue(t,2);g.fillStyle=c1;g.fillRect(0,0,1280,720);const fd=1-sm((t-13.6)/1.6);for(let i=0;i<16;i++){const a=i*TAU/16+t*.25;g.globalAlpha=fd;poly([[640,360],[640+1000*C(a),360+1000*S(a)],[640+1000*C(a+.2),360+1000*S(a+.2)]],c2,0);g.globalAlpha=1}
  const e=t<11.4?1:mix(1,.25,sm((t-11.4)/1)),bt=t*1.033;for(let i=0;i<12;i++){const off=13.4+i*.13;if(i!==1&&t>off)continue;if(i===1&&t>15.1)continue;const a=i*TAU/12+t*.22,X=i===1?930:640+(500+30*S(i))*C(a),Y=i===1?400:340+(235+20*S(i*2))*S(a);dancer(X,Y,(i===1?1.35:.62+.2*h1(i))*sm((t-.1-i*.05)/.3),i===1?2:i,t,{e,warm:t>9.4,m:i===1?talk('S',t):0})}
  const dn=t>7.5&&t<11.5,q=t*TAU*1.033/1,r=dn?.13*S(q/1):.03*S(t*1.2),y=470+(dn?-A(S(q))*34:8*S(t*1.4));const H=chairGus(490,y,.92,r,t,{noBlink:1,wide:dn?.4:.7,brow:.8,look:W(t,2.2,7)?.9:.4,smile:t>7.4,wig:dn?3:.3,f:dn?[.6,-.55+.35*S(q)]:[.55,.62],b:dn?[-.7,-.3-.35*S(q)]:[-.3,.8],still:dn,lookY:t>13.6?-.4:0,sad:t>13.6},t);return{G:H,S:[930,345]}}},
void:{cam:t=>shots(t,[[0,640,360,1.0,.01],[2.4,820,360,1.5,-.12],[4.9,640,360,1.0,.006],[7.95,420,400,1.35,.02],[10.4,900,300,1.35,.015],[13.2,640,360,1.03,.008],[16.2,400,400,1.35,.015],[17.7,950,360,1.3,.05],[19.55,400,400,1.35,.01],[21.2,900,290,1.4,.015],[24.5,640,370,1.0,.01],[29.9,460,390,1.3,.015],[31.8,900,300,1.35,.02],[34.7,640,360,1.02,.012],[37.2,440,360,1.3,.012],[40.6,900,290,1.35,.02],[43.1,500,380,1.4,.02],[44.6,900,260,1.6,.03],[47.4,500,380,1.35,.02],[49.2,640,360,1.02,.012]]),
 draw(t){const m=line('C',t)?env(t):0;g.fillStyle='#0c0918';g.fillRect(0,0,1280,720);const h=K(t,[[3.4,0],[4.7,560]]),w=K(t,[[4.9,14],[6.3,300]]),op=sm((t-12.2)/.9),f=sm((t-6.5)/.5),X=K(t,[[4.5,820],[6.3,900]]);
  if(t>3.4)for(let i=6;i>=1;i--){g.globalAlpha=.1+.07*op;el(X,360,w*.6+i*95+10*S(t+i),h*.5+i*50,i%2?'#6a4be0':'#3f6bff',0);g.globalAlpha=1}for(let i=0;i<40;i++){const u=(h1(i)*1280-t*6*(1+h1(i,3))+12800)%1280;g.globalAlpha=(.3+.3*S(t+i))*cl((t-6)/3);el(u,h1(i,2)*720,2,2,'#fff',0);g.globalAlpha=1}
  if(t>2.5&&t<=4.9){const r=K(t,[[2.5,0],[2.7,9],[3.4,8]]);if(h<20)spk(820,360,r*(1.8+.5*S(t*9)));else{for(let i=3;i>0;i--)rr(X-7-i*6,360-h/2-i*6,14+i*12,h+i*12,10,IR[(i+Math.floor(t*5))%6],0);rr(X-7,360-h/2,14,h,7,'#fff',0)}}
  if(t>4.9){const kn=(boing(t,7.2,.2)+boing(t,7.45,.2)+boing(t,7.7,.2))*7;column(X+kn,360,w,h+20,op,f,m,t,{look:W(t,44.6,46.2)?(t<45.5?1:-1):-1,lookY:W(t,44.6,46.2)?-.7:.35,wide:W(t,37,40.6)||W(t,44.4,46)?.8:0})}
  // our ball
  if(W(t,24.6,26.1)){const u=(t-24.6)/1.5;ball(mix(250,905,sm(u)),mix(640,480,u)-60*S(u*PI),26*mix(1,.35,cl(u*2.2-1.2)),t*3)}
  const pull=sm((t-31)/6)*(1-.75*sm((t-37.4)/1.1))*(1-sm((t-47.6)/1.2)),gx=300+pull*165,gy=470+8*S(t*.9),bk=t>49.2?(t-49.2):0;
  if(pull>.02&&t<48)for(let i=0;i<8;i++){const u=(t*.5+i/8)%1;g.globalAlpha=pull*S(u*PI)*.8;path(()=>{const y=230+i*52;g.moveTo(mix(gx-120,740,u),y);g.lineTo(mix(gx-120,740,u)+70,mix(y,430,.1))},0,5,IR[i%6]);g.globalAlpha=1}
  const mem=bell(t,37.3,44.6,.35);const H=chairGus(gx,gy,.92,.05*S(t*.6)-pull*.05,t,{wide:t<2.4?.3:W(t,13,20)?.6:W(t,34,37.2)?1:.35,brow:W(t,7.9,10)?-.3:.7,look:W(t,37.3,43)?.1:.9,lookY:W(t,37.3,43)?-1:-.1,smile:W(t,34.5,42.9)||t>47.5,noBlink:W(t,34,37),f:W(t,26.2,27.6)?[.9,.1]:W(t,34.6,37.2)?[.95,.05]:[.55,.62],b:[-.3,.8],still:W(t,26.2,27.6)||W(t,34.6,37.2)},t);
  // what he thinks of
  if(mem>.01){const mx=H[0]+245,my=200;g.save();g.translate(mx,my);g.scale(mem,mem);g.translate(-mx,-my);const fl='#dff1ff';for(const[a,b,r]of[[H[0]+62,H[1]+40,9],[H[0]+92,H[1]+22,13]])el(a,b,r,r*.85,fl,5);const N=12;for(const p of[12,0])for(let i=0;i<N;i++){const a=i*TAU/N;el(mx+128*C(a),my+96*S(a),46+3*S(t*2+i),42,fl,p)}el(mx,my,135,104,fl,0);g.save();g.beginPath();g.ellipse(mx,my,150,120,0,0,TAU);g.clip();g.fillStyle='#ffd98a';g.fillRect(mx-200,my-150,400,300);const lf=(W(t,37.6,39.2)||W(t,40.4,42)||W(t,43,44.6))?1:.4;at(mx,my+182,0,.86,()=>{g.translate(-600,-628);pp(act('D',t,{x:600,y:86,blink:1,noBlink:1,mouth:lf*(.5+.5*A(S(t*13))),tilt:lf*.8*S(t*6),bob:lf*8*S(t*13),brow:.8,f:[.35,.35],b:[-.3,.8]}),t)});g.restore();path(()=>g.ellipse(mx,my,150,120,0,0,TAU),0,5);g.restore()}
  return{G:mem>.01?[H[0]-60,H[1]]:H}},
 over(t){word('KNOCK',420,170,96,-.1,7.2,7.95,t,'#ffe14d');word('KNOCK',560,290,96,.06,7.45,7.95,t,'#ffe14d');word('bloop',560,250,90,-.08,26.05,26.7,t,'#8fe6f2');word('snrk',1010,250,64,.12,38.0,38.6,t,'#ff8ad0')}},
back:{cam:t=>shots(t,[[0,640,360,1.0,.1],[1.6,480,350,1.8,.06],[3.0,600,390,1.2,.015],[5.3,680,370,1.08,.01],[7.3,480,360,1.55,.04],[8.4,480,360,1.5,.01]]),
 draw(t){if(t<1.6){const u=t/1.6,cs=['#0c0918','#c62f3a','#ee7f2a','#e8c02a','#3fae45','#149a7c','#2a62cc'];const q=Math.pow(u,1.3);g.fillStyle=cs[0];g.fillRect(0,0,1280,720);for(let i=1;i<7;i++){const R=Math.max(0,(q*8.5-i)*230);if(R>0)el(640,360,R,R,cs[i],10)}if(u<.55)column(640,360-0,150*(1-u*1.7),310*(1-u*1.7),.6,1,0,t,{look:0});return void chairGus(560+t*20,420+t*t*30,.8,t*t*2.4,t,{wide:1,brow:.9,mouth:.9,f:[.6,-.8],b:[-.7,-.8],still:1,noBlink:1,wig:3},t)||{}}
  yard(t,{glow:1});for(let i=0;i<14;i++){const u=(t*.14+h1(i))%1;g.globalAlpha=S(u*PI);el(h1(i,3)*1280+40*S(t+i),620-u*460,7,7,RB[i%6],0);g.globalAlpha=1}shadow(560,230,672);const gs=W(t,1.6,2.7);
  const H=chairGus(560,560,1,0,t,{wide:gs?1:.5,brow:.9,mouth:gs?1:0,noBlink:gs||t>7.3,up:gs?bell(t,1.6,2.4,.2):0,smile:t>2.7&&t<7.3,look:t>5.3&&t<7.3?.9:t>7.3?(t<7.9?.8:-.2):.2,lookY:W(t,3,5)?.6:0,wig:.6,f:W(t,2.7,5.3)?[.45,.5+.04*S(t*6)]:[.55,.62],sad:t>7.3},t,0,()=>{cat(66,-46,.8,-1,t,{look:.4,stare:t<3.6,wide:t<3?.8:.1})});return{G:H,F:[960,356]}},
 over(t){word('HHHHH!',900,200,130,-.06,1.65,2.65,t,'#ffe14d')}},
chat:{cam:()=>[640,360,1],draw(t){const H={};
  g.save();g.beginPath();g.rect(0,0,640,720);g.clip();g.fillStyle='#f0b04a';g.fillRect(0,0,640,720);for(let i=0;i<10;i++){g.fillStyle='#f5bd5e';g.fillRect(i*70,0,35,720)}rr(40,120,130,150,6,'#fff');rr(54,134,102,122,2,'#8fd6ee',4);rr(470,150,190,20,3,'#8a4f35',5);for(let i=0;i<4;i++)rr(486+i*38,112,28,38,6,['#e8574a','#7fdcc0','#fff','#8f6ad0'][i],4);
  const hap=t>17,G0=pp(act('G',t,{x:300,sc:1.22,bob:46,look:.2,lookY:.9,brow:W(t,2.5,14)?.3+.4*(line('D',t)?1:0):.4,wide:.15,smile:W(t,14.8,16.9)||t>19.2,f:[.38,.52+(line('G',t)&&!line('G',t)[4]?.05*S(t*24):0)],b:[-.1,.6],still:1,tilt:W(t,14.6,17)?.5:0}),t);desk(310,560,560,'#8a5a3a');at(375,556,0,1.2,()=>laptop(0,0,1,t,'#5a6a8a'));cat(120,560,.72,1,t,{look:.6,lid:.6});g.restore();
  g.save();g.beginPath();g.rect(640,0,640,720);g.clip();g.fillStyle='#6a5ab0';g.fillRect(640,0,640,720);for(let j=0;j<8;j++)for(let i=0;i<9;i++)el(670+i*80+(j%2)*40,40+j*90,7,7,'#8272c8',0);rr(1090,110,130,170,4,'#f3e6d2');rr(1104,124,102,142,2,'#ff8ad0',4);el(1155,190,30,30,'#ffe14d',5);lampS(720,560);
  const lg=bell(t,19.45,20.75,.12),D0=pp(act('D',t,{x:970,sc:1.3,dir:-1,bob:46+lg*10*A(S(t*15)),look:.1,lookY:.9,brow:lg>.1?.9:-.1,mouth:lg*(.5+.5*A(S(t*14))),blink:lg>.3?1:0,noBlink:lg>.3||W(t,18.9,19.6),wide:0,tilt:lg*S(t*10),cheeks:0,f:lg>.3?[.35,.1]:[.36,.55+(line('D',t)?.05*S(t*26):0)],b:[-.1,.6],still:1,toMouth:0}),t);desk(960,560,560,'#4a3a80');at(900,556,0,1.2,()=>laptop(0,0,1,t,'#e8574a'));rr(1100,520,60,42,8,'#fff',5);path(()=>{g.moveTo(1140,520);g.lineTo(1168,476)},0,6);g.restore();
  path(()=>{g.moveTo(640,-10);g.lineTo(640,730)},0,14);H.G=top(G0);H.D=top(D0);return H},
 over(t){word('SNRK!',1120,130,96,.1,19.45,20.5,t,'#ff8ad0')}},
den:{grade:t=>[1,['#a8c0ff','#c8ffd8','#ffc8e8'][Math.floor(t*3)%3],.16],cam:t=>shots(t,[[0,640,390,1.2,.015],[2.2,480,370,1.4,.02],[3.4,640,390,1.2,.01],[5.2,480,370,1.45,.02],[6.8,800,370,1.4,.03],[8.4,640,390,1.12,.01],[9.5,480,370,1.45,.02],[10.95,640,390,1.12,.01]]),
 draw(t){g.fillStyle='#34528a';g.fillRect(0,0,1280,560);for(let i=0;i<14;i++){g.fillStyle='#3b5c98';g.fillRect(i*100,0,50,520)}rr(150,90,190,240,4,'#ffc23d');dancer(245,220,1.1,1,t*.0,{e:0,warm:0});rr(930,120,250,18,3,'#8a4f35',5);for(let i=0;i<6;i++)rr(946+i*36,120-50-(i%3)*8,26,50+(i%3)*8,2,['#e8574a','#ffd35c','#7fdcc0','#f3e6d2','#8f6ad0','#ff8ad0'][i],4);
  rr(-10,500,1300,20,0,'#f3e6d2');g.fillStyle='#8a5a6a';g.fillRect(-20,520,1320,220);sofa(640,700);const dr=t>8.4;
  const pd=(h,c)=>{rr(h[0]-38,h[1]-20,56,32,14,c,5);el(h[0]-24,h[1]-6,5,5,'#ff4f8b',3);el(h[0]+2,h[1]-6,5,5,'#ffe14d',3)};
  const G0=pp(act('G',t,{x:480,bob:46,look:W(t,2.2,3.4)||W(t,9.5,12)?.8:.1,lookY:t>8.3&&t<9.5?-.8:.1,brow:t>8.3?-.3:.3,sad:t>8.3,f:[.35,.55+.03*S(t*15)],b:[-.05,.62],still:1,wide:.1}),t,h=>pd(h,'#e8e4f4')),B0=pp(act('B',t,{x:810,dir:-1,bob:46+(t<8.2?-8*A(S(t*7)):0),wide:t<8.3?1:.4,brow:t<8.3?1:-.5,mouth:W(t,6.4,7)?.7:0,sad:t>8.3,look:.7,noBlink:t<8,f:dr?K(t,[[10.9,[.35,.6]],[11.6,[.2,.9]]]):[.4,.42+.08*S(t*9)],b:[-.05,.62],still:1,tilt:t>10.95?.9:0}),t,h=>pd(h,'#5a5470'));
  cat(1080,640,1,-1,t,{lid:1,look:.4});return{G:top(G0),B:top(B0)}}},
eve:{cam:t=>shots(t,[[0,520,380,1.22,.012],[7.3,640,360,1.03,.012],[9.2,700,432,1.25,.02],[11.1,600,390,1.15,.01],[12.5,640,360,1.0,0],[14.3,760,340,1.12,.02],[15.75,540,370,1.4,.03]]),
 draw(t){const cb=9999,fall=t-7.7,gr=612;let bx=760,by=-60;if(fall>0){const q=fall;if(q<.55)by=mix(-40,gr,(q/.55)**2);else if(q<1.05)by=gr-150*S((q-.55)/.5*PI);else if(q<1.4)by=gr-50*S((q-1.05)/.35*PI);else by=gr}
  const pick=t>11.6,u=(t-12.75)/1.0,fl=u>0;const P0=[560,330],P1=[930,366],at0=v=>[mix(P0[0],P1[0],v),mix(P0[1],P1[1],v)-S(v*PI)*300];const trail=(a,b)=>{RB.forEach((c,i)=>{path(()=>{for(let v=a;v<=b+.001;v+=.03){const p=at0(v);v===a?g.moveTo(p[0],p[1]+i*9-22):g.lineTo(p[0],p[1]+i*9-22)}},0,10,c)})};
  yard(t,{dusk:1});if(fl&&t<16.6){g.globalAlpha=cl((16.4-t)/1.2)*.95;trail(0,cl(u));g.globalAlpha=1}
  rr(300,610,1,1,0,null,0);shadow(480);const ph=t<7.3;const wd=W(t,8.2,11),bend=bell(t,11.05,11.6,.2);
  const G0=pp(act('G',t,{x:mix(480,650,sm((t-10.6)/.5)*(1-sm((t-11.9)/.5))),wk:W(t,10.6,11.1)||W(t,11.9,12.4)?1:0,ph:t*9,dir:W(t,11.7,12.4)?1:1,bob:bend*60,look:ph?.1:.7,lookY:wd?.8:t>12.8&&t<14?-.8:0,wide:wd?1:.1,brow:wd?.9:ph&&W(t,4.7,6)?.8:.4,smile:t>6&&t<7.6||t>11.4,f:ph?[.32,-.28]:pick&&t<12.75?K(t,[[11.6,[.6,.5]],[12.5,[-.1,-.8]],[12.75,[.7,-.8]]]):t<13.1&&t>12.7?[.9,-.4]:bend>.2?[.8,.95]:[.1,.96],still:1,noBlink:wd}),t,h=>{if(ph){rr(h[0]-13,h[1]-46,28,58,6,ink,4);rr(h[0]-9,h[1]-40,20,40,2,'#8fe6f2',0)}if(pick&&t<12.75)ball(h[0]+4,h[1]-28,26,0,1,t)});
  cat(960,652,1.12,-1,t,{look:wd?.8:.2,lookY:t>12.8&&t<14?-.8:0,wide:wd?1:0});if(fall>0&&!pick){shadow(760,30*cl(by/612),646);for(let i=3;i>0;i--){g.globalAlpha=.25;el(bx,by,26+i*12,26+i*12,IR[(i+Math.floor(t*5))%6],0)}g.globalAlpha=1;ball(bx,by,28,by<gr-1?t*6:0,1,t)}
  if(fl&&u<1)ball(...at0(u),26,t*9,1,t);return{G:top(G0),M:[top(G0)[0]+110,top(G0)[1]+70],F:[960,356]}}},
end:{cam:()=>[640,360,1],draw(t){g.fillStyle='#0c0918';g.fillRect(0,0,1280,720);for(let i=0;i<40;i++)el(h1(i)*1280,h1(i,2)*720,2+S(t*2+i),2+S(t*2+i),'#fff',0);column(1105,350,210,520,.5*(1-sm((t-2.6)/.8)),1,0,t,{look:t<3.4?-1:0,lookY:.3});
  at(500,170,-.02+.008*S(t*3),1,()=>big("DON'T ANSWER THE DOOR",76,'#ffcf33'));g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='31px "Lilita One"';['Based on "The Iridescent Column of Everything"','by Brian, a report on Erowid.'].forEach((s,i)=>g.fillText(s,500,300+i*42));g.fillStyle='#ffe9a8';g.fillText('Names and dialogue invented. The door declined to comment.',500,412);g.fillStyle='#b9c6ee';g.font='27px "Lilita One"';g.fillText("One person's good day. They don't all go like this.",500,474);g.textAlign='left';cat(250,662,.8,1,t,{look:.8});ball(350,640,22,0,1,t);return{}}}
};
const spk=(x,y,r)=>path(()=>{for(let i=0;i<8;i++){const a=i*PI/4,q=i%2?r*.35:r;g.lineTo(x+q*C(a),y+q*S(a))}g.closePath()},'#fff',0);
const lampS=(x,y)=>{rr(x-4,y-90,8,90,2,'#f3e6d2',4);poly([[x-24,y-134],[x+24,y-134],[x+40,y-84],[x-40,y-84]],'#ffe28a',5)};
const sofa=(x,w)=>{rr(x-w/2,400,w,140,28,'#c9563f');for(const q of[-1,1])rr(x+q*w/4-w/4+8,416,w/2-16,106,18,'#de6a50',5);rr(x-w/2+10,520,w-20,66,14,'#de6a50');for(const q of[-1,1])rr(x+q*(w/2)-26,470,52,128,20,'#c9563f')};
let T0=0;SCENES.forEach(s=>{s.t0=T0;T0+=s.dur});
const card=(t,tx)=>{const k=Math.floor(t*10);g.fillStyle=ink;g.fillRect(0,0,1280,720);at(640,360,-.03+.012*S(k*9),1+.03*Math.exp(-t*8),()=>big(tx,124,'#ffcf33'))};
const frame=(id,t)=>{SC=SCENES.find(s=>s.id===id);const Z=cv.width/1280;g.globalAlpha=1;g.lineCap='round';g.lineJoin='round';g.textAlign='left';
  if(SC.card){g.setTransform(Z,0,0,Z,0,0);card(t,SC.card);return}
  const f=F[id],[cx,cy,z0]=f.cam(t),z=Math.max(1,z0),X=cl(cx,640/z,1280-640/z),Y=cl(cy,360/z,720-360/z);g.setTransform(Z*z,0,0,Z*z,Z*(640-X*z),Z*(360-Y*z));const H=f.draw(t),s=p=>[(p[0]-X)*z+640,(p[1]-Y)*z+360];
  g.setTransform(Z,0,0,Z,0,0);
  if(f.grade){const[a,c,k]=f.grade(t);if(a<1){g.globalCompositeOperation='saturation';g.globalAlpha=1-a;g.fillStyle='#808080';g.fillRect(0,0,1280,720)}if(k>0){g.globalCompositeOperation='multiply';g.globalAlpha=k;g.fillStyle=c;g.fillRect(0,0,1280,720)}g.globalCompositeOperation='source-over';g.globalAlpha=1}
  g.lineCap='round';if(f.over)f.over(t,s);
  const l=SC.lines.find(l=>t>=l[0]&&t<l[1]);if(l){if(l[2]==='C')caption(l,t);else if(H[l[2]])l[4]?think(l,s(H[l[2]]),t):bubble(l,s(H[l[2]]),t,/^THIS IS MY/.test(l[3])?{size:62,fill:'#ffe14d',shake:1}:{})}
  const fk=a=>{g.globalAlpha=cl(a);g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1};if(id==='open'&&t<.35)fk(1-t/.35);if(id==='end'&&t>4)fk((t-4)/.45)};
