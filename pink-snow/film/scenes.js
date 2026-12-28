// Pink Snow. Each scene: cam(t)->[cx,cy,zoom], draw(t)->{who:[headX,headTopY]}, over(t,screen), grade(t)->[saturation,tint,tintAmount]
const shots=(t,L)=>{let s=L[0];for(const q of L)if(t>=q[0])s=q;return[s[1]+(s[5]||0)*(t-s[0]),s[2],s[3]+(s[4]||0)*(t-s[0])]};
const top=r=>[r.cx+(r.hd[0]-r.cx)*r.Q,628+(r.hd[1]-(88)-628)*r.Q+(r.yy||0)*r.Q];
const shadow=(x,w=70)=>{g.globalAlpha=.25;el(x,632,w,10,ink,0);g.globalAlpha=1};
const h1=(n,k=1)=>{const v=S(n*127.1*k+k*311.7)*43758.5453;return v-Math.floor(v)};
const KC=['#8f45e6','#ff3b4e','#ff9a3d','#ffe14d','#34d1a6','#3f7bff','#ff8ad0'];
const PK=['#ff4f9b','#ff8ad0','#ffc4e4','#ffe14d','#8fe6f2','#c79bff'];
const laugh=(t,a,b)=>W(t,a,b)?{mouth:.6+.4*A(S(t*14)),bob:9*A(S(t*13)),noBlink:1,blink:1,brow:.8,tilt:.5*S(t*6)}:{};
const flake=(x,y,r,col,rot=0,lw=0)=>at(x,y,rot,1,()=>{const f=()=>{for(let i=0;i<3;i++){const a=i*PI/3;g.moveTo(-r*C(a),-r*S(a));g.lineTo(r*C(a),r*S(a))}};if(lw)path(f,0,r*.45+lw*2,ink);path(f,0,Math.max(2,r*.45),col)});
const star=(x,y,r,col,rot=0,lw=4)=>at(x,y,rot,1,()=>path(()=>{for(let i=0;i<8;i++){const a=i*PI/4,q=i%2?r*.34:r;g.lineTo(q*C(a),q*S(a))}g.closePath()},col,lw));
const wavy=(pts,w,col)=>{for(const[l,c]of[[w+10,ink],[w,col]])path(()=>pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p)),0,l,c)};
/* ---------- the pink piano ---------- */
const toy=(x,y,s,lit,t,o={})=>at(x,y,o.r||0,s,()=>{if(lit>=0&&o.glow!==0){g.globalAlpha=.3;el(0,-10,110,60,KC[lit],0);g.globalAlpha=1}
  rr(-86,-46,172,62,16,'#ff7fb0');for(const q of[-1,1]){el(q*56,-32,9,9,'#fff6c9',4);path(()=>{g.moveTo(q*56,-32);g.lineTo(q*56+4,-38)},0,3)}rr(-26,-39,52,13,6,'#a83a72',4);path(()=>{for(let i=-1;i<2;i++){g.moveTo(i*12,-37);g.lineTo(i*12,-29)}},0,3);
  for(let i=0;i<7;i++){rr(-75+i*21.5,-20,21,30,4,'#fff',3.5);el(-64.5+i*21.5,1,5.5,5.5,i===lit||lit===99?KC[i]:'#d8cfe6',2.5)}});
/* ---------- basement ---------- */
const rug=(t,h=0,x0=350,x1=930)=>{const n=11,cs=['#b8405a','#f0a53a','#f3e6d2','#2f8f8a','#6a4fc0'];for(let j=0;j<n;j++){const y=566+j*11,sk=(n-j)*7,a=x0+sk,b=x1-sk;path(()=>{g.moveTo(a,y+14);for(let i=0;i<=40;i++){const u=i/40,x=mix(a,b,u);g.lineTo(x,y-h*26*Math.max(0,S(u*17+j*.9+t*1.1)*S(u*5-j*.5+t*.6)+.25)*S(u*PI))}g.lineTo(b,y+14);g.closePath()},cs[[0,1,2,2,3,4,3,2,2,1,0][j]],4)}
  path(()=>{for(let i=0;i<22;i++){const x=mix(x0,x1,i/21);g.moveTo(x,690);g.lineTo(x+4*S(i+t*h*3),702)}},0,4,'#f3e6d2')};
const base=(t,o={})=>{const n=o.night;g.fillStyle='#6f7fb8';g.fillRect(0,0,1280,520);
  const r=rng(11);for(let j=0;j<11;j++)for(let i=-1;i<11;i++){const q=r();if(q<.4){g.fillStyle=q<.2?'#6573ab':'#7989c2';g.beginPath();g.roundRect(i*126+(j%2)*63+4,70+j*40+4,118,32,4);g.fill()}}
  g.fillStyle='#cdbba6';g.fillRect(0,500,1280,220);g.lineWidth=4;g.strokeStyle='#b7a48e';for(let i=0;i<4;i++){g.beginPath();g.moveTo(0,540+i*50);g.lineTo(1280,540+i*50);g.stroke()}
  rr(-10,490,1300,18,0,'#4d5a92');
  g.fillStyle='#e6ddd0';g.fillRect(0,0,1280,56);for(let i=0;i<8;i++)rr(-40+i*190,-10,46,72,4,'#a3663f',5);rr(-10,52,1300,14,0,'#8a4f35',5);path(()=>{g.moveTo(-10,92);g.lineTo(430,92);g.quadraticCurveTo(452,92,452,70)},0,20,ink);path(()=>{g.moveTo(-10,92);g.lineTo(430,92);g.quadraticCurveTo(452,92,452,64)},0,9,'#c98f5a');
  // high window, snow outside
  rr(520,100,250,120,8,'#f3e6d2');rr(536,114,218,92,4,n?'#232a5c':'#b9cbe6');g.save();g.beginPath();g.roundRect(536,114,218,92,4);g.clip();for(let i=0;i<22;i++){const x=536+((h1(i)*218+12*S(t+i))%218),y=114+((h1(i,2)*100+t*(18+h1(i,3)*16))%100);el(x,y,3.5,3.5,o.pinkFlake&&i%3===0?'#ff8ad0':'#fff',0)}path(()=>{g.moveTo(530,212);g.lineTo(530,184);g.quadraticCurveTo(580,168,640,184);g.quadraticCurveTo(700,196,760,176);g.lineTo(760,212)},'#fff',4);g.restore();path(()=>{g.moveTo(645,114);g.lineTo(645,206)},0,7,'#f3e6d2');
  // poster
  rr(96,130,150,190,4,'#34344a');el(171,205,42,42,'#ffd35c',5);path(()=>g.ellipse(171,205,68,14,-.3,0,TAU),0,7,'#ff7fb0');g.font='24px "Lilita One"';g.textAlign='center';g.fillStyle='#f3e6d2';g.fillText('LOUD MOON',171,296);g.textAlign='left';
  // fairy lights
  path(()=>{g.moveTo(270,110);g.quadraticCurveTo(390,190,520,120);g.moveTo(770,120);g.quadraticCurveTo(900,200,1040,104)},0,4);for(const[a,b,c]of[[270,390,520],[770,900,1040]])for(let i=1;i<7;i++){const u=i/7,x=(1-u)*(1-u)*a+2*u*(1-u)*b+u*u*c,y=(1-u)*(1-u)*(a<500?110:120)+2*u*(1-u)*(a<500?190:200)+u*u*(a<500?120:104);if(o.fairy){g.globalAlpha=.25*o.fairy;el(x,y+9,20,20,KC[i%7],0);g.globalAlpha=1}el(x,y+9,7,9,o.fairy?KC[i%7]:'#cfd3e6',4)}
  // stairs
  for(let i=0;i<7;i++)rr(1010+i*46,596-i*52,320,60,3,i%2?'#a3663f':'#8a4f35',5);path(()=>{g.moveTo(1000,470);g.lineTo(1290,140)},0,20,ink);path(()=>{g.moveTo(1000,470);g.lineTo(1290,140)},0,9,'#c98f5a');rr(990,460,22,160,5,'#c98f5a',5);
  // record player on a crate, speaker
  if(!o.noCrate){rr(812,470,150,140,6,'#a3663f');for(let i=0;i<9;i++)rr(824+i*14,494,11,100,2,['#f26b4e','#ffd35c','#7d5bd0','#e8f0e8','#34a06a'][i%5],3);rr(806,440,162,34,6,'#f3e6d2');el(874,440,56,13,ink,3);el(874,440,20,5,['#ff4f8b','#ffe14d'][Math.floor(t*(o.spin?6:0))%2],0);path(()=>{g.moveTo(950,428);g.lineTo(916,438)},0,6,'#8c94b8')}
  // bed
  rr(-30,400,60,230,12,'#8a4f35');rr(-30,520,400,76,14,'#4d5a92');rr(-30,470,396,76,26,'#f3e6d2');path(()=>{g.moveTo(110,470);g.quadraticCurveTo(240,452,366,474);g.lineTo(370,560);g.quadraticCurveTo(320,580,280,558);g.quadraticCurveTo(220,584,170,556);g.quadraticCurveTo(130,574,104,552);g.closePath()},'#d9604f');rr(16,430,96,60,24,'#fff');rr(330,590,24,44,4,'#8a4f35',5);
  rug(t,o.rug||0);if(o.toy!==undefined)toy(...o.toy)};
/* ---------- ceiling ---------- */
const blob=(x,y,s,t,k)=>at(x,y,0,s,()=>{const f=(R,w)=>()=>{for(let a=0;a<=60;a++){const q=a/60*TAU;g.lineTo(R*(1.25+.14*S(q*3+1)+.09*S(q*5+2)+w*S(q*4+t*2))*C(q),R*(1+.12*S(q*4)+w*S(q*3+t*2))*S(q))}g.closePath()};path(f(108,k*.05),'#c9ad84',5,'#a88a60');path(f(72,k*.05),'#b8986a',4,'#a88a60');
  if(k>.45)for(const s of[-1,1]){const b=t%2.3<.12;el(s*26,-6,17,b?2:19,'#fff',5);if(!b)el(s*26+4*S(t*1.3),-4,7,8,ink,0)}if(k>.6)path(()=>{g.moveTo(-18,28);g.quadraticCurveTo(0,44,18,28)},0,5)});
const ceil=(t,k)=>{g.fillStyle='#e9e0d2';g.fillRect(0,0,1280,720);path(()=>{for(let i=1;i<6;i++){g.moveTo(0,i*120);g.lineTo(1280,i*120)}},0,4,'#d3c7b4');path(()=>{for(let i=0;i<6;i++)for(let j=0;j<3;j++){const x=j*460+(i%2)*230+90;g.moveTo(x,i*120);g.lineTo(x,i*120+120)}},0,4,'#d3c7b4');
  if(k>0){for(let i=9;i>=0;i--){const r=(120+((i+t*.45)%10)*82)*k,a=Math.min(1,k*3)*cl((r-90)/60);if(a<=0)continue;g.globalAlpha=a;for(const[w,c]of[[20,ink],[9,RB[((i-0)%6+6)%6]]])path(()=>{for(let q=0;q<=90;q++){const th=q/90*TAU,R=r*(1+.1*S(th*(5+i%3)+t*1.6+i));g.lineTo(640+R*1.2*C(th),330+R*S(th))}},0,w,c);g.globalAlpha=1}
   for(let i=0;i<14;i++){const a=t*(.5+h1(i)*.7)+i*TAU/14,R=(200+h1(i,2)*330)*k,tl=(i%3)*.4,p=q=>{const c=R*1.25*C(q),s=R*.5*S(q);return[640+c*C(tl)-s*S(tl),330+c*S(tl)+s*C(tl)]};const pts=[];for(let q=0;q<9;q++)pts.push(p(a-q*.05));wavy(pts,5,PK[i%6]);const e=p(a);el(e[0],e[1],13,13,KC[i%7],5)}}
  blob(640,330,1+.12*k*S(t*2),t,k)};
/* ---------- rug landscape ---------- */
const RC=['#2f8f8a','#f3e6d2','#b8405a','#f0a53a','#6a4fc0','#f3e6d2'];
const hy=(x,j,t)=>{const p=j/13;return 372+j*j*1.75+j*6-(30+p*62)*(S(x*.0052*(1.5-p*.7)+j*1.7+t*.35)+.55*S(x*.0117-j*1.1+t*.5))};
const hill=(j,t)=>{const pts=[];for(let x=-20;x<=1300;x+=16)pts.push([x,hy(x,j,t)]);path(()=>{g.moveTo(-20,760);pts.forEach(p=>g.lineTo(...p));g.lineTo(1300,760);g.closePath()},RC[j%6],6);path(()=>{for(let x=-10;x<1290;x+=13){const y=hy(x,j,t);g.moveTo(x,y+7);g.lineTo(x+3*S(x+t*2),y+17+j)}},0,3,mixc(RC[j%6].length>6?RC[j%6]:'#ffffff',ink,.28));if(j%3===1)path(()=>{for(let x=-20,i=0;x<1300;x+=26,i++){const y=hy(x,j,t)+30+(i%2)*14;i?g.lineTo(x,y):g.moveTo(x,y)}},0,7,RC[(j+2)%6])};
const sheep=(x,y,s,d,t,n)=>at(x,y,0,s,()=>{for(const q of[-14,12])limb([q,-8],[q,0],[q,10],4,ink);path(()=>{for(let i=0;i<8;i++){const a=i*TAU/8;g.moveTo(26*C(a)*.8+12,-20+16*S(a)*.7);g.arc(26*C(a)*.8,-20+16*S(a)*.7,12,0,TAU)}},'#fff',5);el(0,-20,24,16,'#fff',0);const dn=S(t*1.5+n)>.2?10:0;el(d*32,-22+dn,11,13,'#34344a',4);el(d*35,-25+dn,2.5,2.5,'#fff',0)});
/* ---------- giant piano ---------- */
const kx=(i,y)=>640+(i-3)*mix(148,252,(y-500)/220),FY=628;
const giant=(t,o)=>{rings(t*.8,o.fin?RB:['#ffc4e4','#ff9ac0','#ffd9f0','#c79bff','#ffb3d9','#a88af0'],640,250,o.fin?2.4:.9);
  const b=4*S(t*1.6);at(640,240+b,0,1,()=>{rr(-480,-222,960,520,70,'#ff7fb0');rr(-440,-190,880,56,28,'#ffb3d2',5);g.font='34px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#a83a72';g.fillText('TINY MAESTRO',0,-161);g.textAlign='left';
   for(const s of[-1,1]){el(s*270,-22,92,92,'#e0508e');el(s*270,-22,72,72,'#fff6c9');for(let i=0;i<9;i++){const a=PI*.75+i*PI*1.5/8;path(()=>{g.moveTo(s*270+80*C(a),-22+80*S(a));g.lineTo(s*270+89*C(a),-22+89*S(a))},0,4,'#fff')}
    const bl=t%3.1<.13;if(bl)path(()=>{g.moveTo(s*270-50,-18);g.quadraticCurveTo(s*270,2,s*270+50,-18)},0,9);else{el(s*270+(o.lx||0)*24,-22+24,25,29,ink,0);el(s*270+(o.lx||0)*24+9,-22+12,8,9,'#fff',0)}el(s*400,82,34,20,'#ff4f8b',0)}
   const m=o.m;path(()=>{const w=150+m*14,h=26+m*74;g.moveTo(-w,40-m*10);g.quadraticCurveTo(0,58-m*46,w,40-m*10);g.quadraticCurveTo(w*.8,56+h,0,58+h);g.quadraticCurveTo(-w*.8,56+h,-w,40-m*10);g.closePath()},'#7a1f52');g.save();g.beginPath();{const w=150+m*14,h=26+m*74;g.moveTo(-w,40-m*10);g.quadraticCurveTo(0,58-m*46,w,40-m*10);g.quadraticCurveTo(w*.8,56+h,0,58+h);g.quadraticCurveTo(-w*.8,56+h,-w,40-m*10)}g.clip();path(()=>{for(let i=-6;i<7;i++){g.moveTo(i*24,0);g.lineTo(i*24,200)}},0,6,'#c44a86');g.restore()});
  for(let i=0;i<7;i++){const dn=o.dn[i]||0,f=480+dn*10,q=[[kx(i-.5,500),f],[kx(i+.5,500),f],[kx(i+.5,760),760],[kx(i-.5,760),760]];if(dn>.05){g.globalAlpha=.55*dn;poly([[kx(i-.4,500),500],[kx(i+.4,500),500],[kx(i,500)+(i-3)*30+130,-20],[kx(i,500)+(i-3)*30-130,-20]],KC[i],0);g.globalAlpha=1}poly(q,dn>.05?mixc('#ffffff',KC[i],dn*.45):'#ffffff',7);at(kx(i,524),526+dn*8,0,1,()=>{el(0,0,32,13,o.on===i||dn>.05||o.fin?KC[i]:'#d8cfe6',5)})}
  for(const i of[0,1,3,4,5])poly([[kx(i+.32,500),470],[kx(i+.68,500),470],[kx(i+.68,570),566],[kx(i+.32,570),566]],ink,4)};
// [time landed, key]
const HOPS=[[0,3],[9.35,2],[9.9,1],[16.2,3],[16.75,5],[17.3,3],[17.75,4],[18.15,2],[18.55,4],[18.95,1],[19.35,3],[19.8,3]];
const hop=t=>{let i=0;while(i+1<HOPS.length&&t>=HOPS[i+1][0]-.36)i++;const q=HOPS[i];if(i===0||t>=q[0])return{k:q[1],air:0,dir:0,land:t-q[0]};const u=(t-q[0]+.36)/.36,p=HOPS[i-1][1];return{k:mix(p,q[1],u),air:4*u*(1-u),dir:Math.sign(q[1]-p)}};
/* ---------- outside ---------- */
const outside=(t,p)=>{g.fillStyle=mixc('#3a4478','#5a2f8c',p);g.fillRect(0,0,1280,720);el(1060,120,54,54,mixc('#e8eefc','#ffd9f0',p));el(1044,108,10,8,'#c9d2ea',0);el(1078,136,14,11,'#c9d2ea',0);
  const c1=mixc('#2c3566','#41206e',p);path(()=>{g.moveTo(-10,470);for(let i=0;i<=26;i++)g.lineTo(i*50,420-46*A(S(i*1.7))-(i%2)*34);g.lineTo(1300,560);g.lineTo(-10,560)},c1);
  rr(-40,210,330,330,4,'#8c5a4a');for(let j=0;j<8;j++)path(()=>{g.moveTo(-40,246+j*38);g.lineTo(290,246+j*38)},0,3,'#774838');poly([[-60,222],[120,80],[320,222]],'#5b2f3a');poly([[-60,222],[120,80],[320,222],[300,196],[120,58],[-60,190]],'#fff',5);rr(36,300,96,96,4,'#ffe28a');path(()=>{g.moveTo(84,300);g.lineTo(84,396);g.moveTo(36,348);g.lineTo(132,348)},0,6);rr(28,392,112,16,6,'#fff',5);rr(186,340,84,200,4,'#ffe28a');g.globalAlpha=.25;poly([[186,540],[270,540],[420,720],[190,720]],'#ffe28a',0);g.globalAlpha=1;
  for(let i=0;i<12;i++)rr(330+i*84,470,16,90,3,'#a3663f',5);rr(320,488,980,14,3,'#a3663f',5);for(let i=0;i<12;i++)el(338+i*84,468,14,8,'#fff',4);
  for(const[x,s]of[[1190,1.1]]){limb([x,560],[x+8,440],[x-4,300],24,'#5b3a46');limb([x,400],[x-50,350],[x-90,330],12,'#5b3a46');limb([x+2,370],[x+40,330],[x+76,270],12,'#5b3a46');path(()=>{g.moveTo(x-88,322);g.lineTo(x-50,340);g.moveTo(x+44,316);g.lineTo(x+74,262)},0,8,'#fff')}
  g.fillStyle=mixc('#dfe7f8','#ffc9e6',p);path(()=>{g.moveTo(-10,560);g.quadraticCurveTo(300,526,640,552);g.quadraticCurveTo(960,574,1290,540);g.lineTo(1290,730);g.lineTo(-10,730);g.closePath()},g.fillStyle);
  g.globalAlpha=.5;for(let i=0;i<9;i++)path(()=>{const x=h1(i,4)*1200,y=600+h1(i,5)*100;g.moveTo(x,y);g.quadraticCurveTo(x+40,y-10,x+90,y)},0,4,mixc('#b4c3e6','#f08ac4',p));g.globalAlpha=1};
const fall=(t,p,n,s0,seed)=>{for(let i=0;i<n;i++){const v=60+h1(i,seed)*70,x=(h1(i,seed+1)*1320-20)+22*S(t*.8+i),y=((h1(i,seed+2)*780+t*v)%780)-30,r=(4+h1(i,seed+3)*5)*s0,col=PK[i%6];if(p>.05){const L=(50+h1(i,seed+4)*90)*p*s0;const gr=[[1,.35],[.55,.6]];for(const[k,a]of gr){g.globalAlpha=a*p;path(()=>{g.moveTo(x,y);g.quadraticCurveTo(x+8*S(t*3+i),y-L*k*.5,x-12*S(t*.8+i),y-L*k)},0,r*.9,col)}g.globalAlpha=1;if(i%5===0&&S(t*5+i*2)>.3)star(x+14,y-L*.8,r*2.2,i%2?'#ffe14d':'#fff',t*2+i,3)}flake(x,y,r*1.5,mixc('#ffffff',col,p),t+i)}};
const pov=t=>{g.fillStyle='#2a1450';g.fillRect(0,0,1280,720);const cx=640,cy=330;for(let i=6;i>=0;i--){g.globalAlpha=.35;el(cx,cy,90+i*110+10*S(t*2+i),80+i*96+10*S(t*2+i),['#ff8ad0','#e0509e','#a83a9c','#7a2f9c','#55288c','#3f2078','#331a62'][i],0)}g.globalAlpha=1;
  for(let b=0;b<9;b++){const T=.35+b*.55,u=(t-T)/1.5;if(u<0||u>1)continue;const x=170+h1(b,7)*940,y=90+h1(b,8)*460,R=230*(1-(1-u)*(1-u)*(1-u));g.globalAlpha=1-u*u;for(let i=0;i<14;i++){const a=i*TAU/14+b,c=PK[(b+i%2)%6],q=R*(i%2?.7:1);for(const[w,cc]of[[13,ink],[6,c]])path(()=>{g.moveTo(x+q*(.35+u*.4)*C(a),y+q*(.35+u*.4)*S(a));g.lineTo(x+q*C(a),y+q*S(a)+u*u*30)},0,w,cc);el(x+q*C(a),y+q*S(a)+u*u*30,7,7,c,4)}g.globalAlpha=1}
  const L=[];for(let i=0;i<230;i++){const u=(t*(.22+h1(i,3)*.12)+h1(i))%1;L.push([u,i])}L.sort((a,b)=>a[0]-b[0]);for(const[u,i]of L){const a=h1(i,2)*TAU+.25*S(t*.7),r=Math.pow(u,1.9)*900+14,r0=Math.pow(Math.max(0,u-.09),1.9)*900+14,s=4+u*u*30,c=PK[i%6],p=q=>[cx+q*C(a+u*.35),cy+q*S(a+u*.35)];g.globalAlpha=Math.min(1,u*6)*.75;path(()=>{g.moveTo(cx+r0*C(a+(u-.09)*.35),cy+r0*S(a+(u-.09)*.35));g.lineTo(...p(r))},0,s*.55,c);g.globalAlpha=Math.min(1,u*6);const e=p(r);flake(e[0],e[1],s,i%3?'#fff':c,t+i,u>.45?4:0)}g.globalAlpha=1};
const hats=(o,t)=>o;
const FIN=30.7;
const F={
tab:{grade:t=>[.34,'#8f9bc0',.22],cam:t=>shots(t,[[0,560,310,1.75,.04],[1.35,560,360,1.12,.02],[3.2,640,340,1.35,.14],[4.6,720,400,1.13,.03]]),
 draw(t){if(W(t,3.2,4.6)){ceil(t,0);if(W(t,3.85,4.3))blob(640,330,1,1,.5);return{}}
  const hit=t>6.45;base(t,{toy:[735,640,.9,hit?3:-1,t]});shadow(560);shadow(880);
  const c=person(act('C',t,{x:250,bob:46,f:[.35,.72],b:[-.2,.8],wide:.1,look:.5}),t);
  const g1=bell(t,.55,1.1,.12),k=t>4.6;const w=person(act('W',t,{x:560,wide:t<1.35?.3:.6,brow:.5,cheeks:t<.6?.12:0,up:g1,bob:-g1*10,look:k?.9:0,lookY:k?.9:t>2.85?-1:0,f:k?K(t,[[4.6,[.4,.8]],[5,[.75,.5]],[5.6,[.75,.5]],[6,[.12,.95]]]):[.1,.96],still:k}),t);
  const m=person(act('M',t,{dir:-1,x:880,noBlink:hit,cross:hit?0:7,brow:hit?.7:-.1,wide:hit?.5:0,look:hit?.7:.2,lookY:hit?1:0,b:[-.45,.55],f:[.3,.75]}),t);
  return{W:top(w),M:top(m)}},
 over(t){word('GULP',930,250,130,-.1,.55,1.3,t,'#8fe6f2');word('plink',600,330,72,-.08,6.45,7.2,t,'#ffe14d')}},
title:{grade:t=>[K(t,[[0,.15],[1.2,.3],[2.2,1]]),'#8f9bc0',K(t,[[0,.25],[2,0]])],cam:()=>[640,360,1],draw(t){const p=sm((t-1)/1.1);g.fillStyle=mixc('#6d7fb0','#5a2f8c',p);g.fillRect(0,0,1280,720);fall(t+3,p,46,1.4,20);
  [...'PINK SNOW'].forEach((c,i)=>{if(c===' ')return;const q=t-.1-i*.08;if(q<0)return;const k=1+.35*Math.exp(-q*9)*Math.cos(q*22),y=mix(-160,320,1-Math.pow(1-cl(q*2.2),3));at(214+i*112-(i===2?14:0)+(i>2?-8:0)+(i>4?-44:0)+(i===8?14:0),y+S(t*3+i)*6,S(i*2.3)*.08,k,()=>{big(c,190,mixc('#ffffff',i%2?'#ff8ad0':'#ff5aa8',p));});});
  fall(t+9,p,16,2.2,40);if(t>1.5)at(640,520,0,Math.min(1,(t-1.5)*8),()=>big('a nice time was had',54,'#fff'));return{}}},
sand:{grade:t=>[.5,'#a8aecb',.14],cam:t=>shots(t,[[0,560,350,1.12,.03],[2.2,1010,320,1.6,.03],[3.4,600,360,1.05,.02],[5.2,700,360,1.12,.03],[10.1,850,400,1.5,.05],[11.5,360,310,1.45,.03],[13.1,860,370,1.2,.04]]),
 draw(t){g.fillStyle='#d9c9a8';g.fillRect(0,0,1280,720);g.fillStyle='#cfbd98';for(let i=0;i<16;i++)for(let j=0;j<5;j++)if((i+j)%2)g.fillRect(i*84,250+j*56,84,56);
  for(const x of[-20,150,900,1070]){rr(x,20,164,190,6,'#6f9c94');rr(x+18,38,128,154,4,'#7fae a5'.replace(' ',''),4);el(x+(x%340>140?30:134),120,7,7,'#ffd35c',4)}
  rr(420,40,380,230,8,'#f3e6d2');rr(438,58,344,194,4,'#b9cbe6');g.save();g.beginPath();g.rect(438,58,344,194);g.clip();for(let i=0;i<34;i++)el(438+((h1(i)*344+16*S(t+i))%344),58+((h1(i,2)*200+t*(30+h1(i,3)*25))%200),4.5,4.5,'#fff',0);path(()=>{g.moveTo(430,260);g.lineTo(430,226);g.quadraticCurveTo(560,204,790,232);g.lineTo(790,260)},'#fff',4);g.restore();path(()=>{g.moveTo(610,58);g.lineTo(610,252)},0,8,'#f3e6d2');
  const L=t>13?laugh(t,13,15):{},c0=t>9?.4+.4*A(S(t*11)):0,dn=t>13.7?sm((t-13.7)/.5)*190:0;
  const c=person(act('C',t,{dir:-1,x:1060,y:dn,wide:.2,mouth:line('C',t)?0:t>4.9?c0*.5:0,brow:.7,f:[.35,.5],b:[-.35,.6],...L}),t);
  const w=person(act('W',t,{x:290,noArms:1,wide:.7,brow:.7,look:.9,lookY:.5,still:1,smile:t>11.5}),t);
  rr(-20,470,1330,290,8,'#8a4f35');for(let i=0;i<5;i++)rr(20+i*260,520,220,220,6,'#a3663f',5);rr(-20,452,1330,34,8,'#f3e6d2');
  // sandwich
  el(820,462,120,16,'#fff');const n=[[2.6,'b'],[6.6,'b'],[8.7,'b'],[9.9,'s'],[11.7,'b'],[12.5,'m']];let y=456;for(const[a,k]of n){if(t<a)break;const q=t-a,dy=-Math.max(0,1-q*4)*160;if(k==='b'){rr(748,y-30+dy,144,28,12,'#f0cf8a');rr(756,y-26+dy,128,12,6,'#fbe9bd',0);y-=28}else if(k==='s'){el(706,y-10+dy,30,12,'#cfd8ea',5);rr(732,y-15+dy,200,10,5,'#cfd8ea',5);y-=16}else{path(()=>{g.moveTo(770,y+dy);g.lineTo(770,y-46+dy);g.quadraticCurveTo(772,y-74+dy,810,y-74+dy);g.quadraticCurveTo(846,y-74+dy,846,y-46+dy);g.lineTo(872,y-50+dy);g.quadraticCurveTo(890,y-30+dy,860,y-18+dy);g.lineTo(846,y+dy);g.closePath()},'#ff6458');y-=70}}
  // very long arms, hands with ideas of their own
  const near=n.reduce((m,q)=>Math.max(m,bell(t,q[0]-.35,q[0]+.05,.2)),0);for(const s of[1,-1]){const ax=290+s*36,ay=360,hx=s>0?940+20*S(t*2.2):690+22*S(t*1.7+1),hy=mix(330+26*S(t*2+s),y-40,near),far=sm(t/1.6);const X=mix(ax+90,hx,far),Y=mix(440,hy,far),pt=[];for(let i=0;i<=26;i++){const u=i/26;pt.push([mix(ax,X,u),mix(ay,Y,u)+S(u*PI)*(s>0?-70:110)+S(u*13-t*5)*16*S(u*PI)])}if(s<0)for(const p of pt)p[1]=Math.min(p[1],446);wavy(pt,23,'#ff6458');const e=pt[26];el(e[0],e[1],19,19,'#c98d62');limb([e[0]-8,e[1]+10],[e[0]-12,e[1]+22],[e[0]-6,e[1]+30+4*S(t*9+s)],7,'#c98d62');limb([e[0]+8,e[1]+10],[e[0]+14,e[1]+22],[e[0]+8,e[1]+30-4*S(t*9+s)],7,'#c98d62')}
  return{W:top(w),C:top(c)}},
 over(t){word('HA',930,170,100,-.12,13.1,13.6,t,'#ffe14d');word('HA HA',560,130,120,.08,13.5,14.1,t,'#ffe14d');word('thud',980,470,80,-.06,14.15,14.8,t,'#fff')}},
moose:{grade:t=>t<8.2?[.55,'#a8aecb',.12]:[mix(.45,1,sm((t-8.6)/1.6)),'#fff',0],cam:t=>shots(t,[[0,800,480,1.5,-.02],[1.1,540,360,1.12,.01],[2.7,250,330,1.6,.03],[4.9,780,440,1.27,.02],[6.9,560,360,1.12,.02],[8.2,640,330,1.5,-.075]]),
 draw(t){if(t>8.2){ceil(t,sm((t-8.8)/3.2));return{W:[520,900],C:[840,900]}}
  const lit=Math.floor(t/.24)%7,pl=t<4.9||t>6.8;base(t,{});shadow(820,120);
  const c=person(act('C',t,{x:170,bob:46,f:[.35,.72],wide:.7,look:.8}),t);const w=person(act('W',t,{x:350,bob:46,f:[.3,.72],wide:.6,look:t>7.3?0:.9,lookY:t>7.3?-1:.3}),t);
  const m=person(act('M',t,{dir:-1,x:820,sit:1,still:1,grin:pl,cross:pl?0:8,brow:pl?.8:-.3,look:pl?0:.4,lookY:pl?1:0,tilt:pl?.6*S(t*6.5):0,f:pl?[.52,.62+.12*S(t*13)]:[.52,.72],b:pl?[.22,.66+.12*C(t*13)]:[.2,.72],noBlink:!pl}),t);
  toy(728,650,1,pl?[1,3,5,3,4,2,6][lit]:-1,t);return{W:top(w),C:top(c),M:top(m)}},
 over(t){for(let i=0;i<9;i++){const a=i*.48+.1;if(a>4.6&&a<6.8)continue;word('plink',t<1.1?[960,330,300][i%3]:[800,1080,860][i%3],[190,230,130][i%3],46,(i%2-.5)*.2,a,a+.4,t,KC[i%7])}for(const a of[6.9,7.35])word('plink',690,270,50,.1,a,a+.4,t,'#ff8ad0')}},
rug:{grade:t=>[t<4.6?.7:1,'#a8aecb',t<4.6?.08:0],cam:t=>shots(t,[[0,520,360,1.15,.02],[1.8,220,340,1.6,.02],[2.8,560,430,1.3,.05],[4.6,640,360,1,.012],[9.4,640,360,1.04,.01],[13.7,640,360,1.04,.0]]),
 draw(t){if(t<4.6){base(t,{rug:sm((t-.6)/3)*1.1,noCrate:0});shadow(560);const c=person(act('C',t,{x:220,bob:46,wide:.2,f:[.35,.72]}),t),w=person(act('W',t,{x:560,wide:1,brow:.9,noBlink:t<3,lookY:1,f:[.75,.35],b:[-.75,.35],still:1}),t);return{W:top(w),C:top(c)}}
  if(t<9.4){const q=t-4.6;g.fillStyle='#8fd0e6';g.fillRect(0,0,1280,720);for(let i=0;i<5;i++)at(((i*330+q*16)%1500)-110,80+(i%3)*50,0,.8+.2*(i%2),()=>{path(()=>{g.moveTo(-60,20);g.bezierCurveTo(-90,-14,-40,-34,-24,-20);g.bezierCurveTo(-10,-54,44,-44,40,-14);g.bezierCurveTo(84,-20,80,24,56,20);g.closePath()},'#fff',5)});
   const ri=sm(q/1.4),c={...BASE,id:'W',mouth:talk('W',t),wide:.9,brow:.9,blink:q%2.2>2.08?1:0,look:.7*S(q*1.1),lookY:.6,smile:1};at(640,mix(640,318,ri),.03*S(q),2.5,()=>head(c,{d:1,hd:[0,0]},CAST.W,t));
   for(let j=0;j<13;j++){hill(j,q);for(const[n,jj,x,s,d]of[[0,2,250,.7,1],[1,4,1010,.95,-1],[2,6,380,1.25,1],[3,8,930,1.6,-1],[4,3,760,.8,1]])if(jj===j){const X=x+d*q*9;sheep(X,hy(X,j,q)-4,s,d,t,n)}
    if(j===5){at(965,268,0,1.2,()=>{path(()=>{for(let i=0;i<5;i++){const u=(q*1.6+i*.3)%1;g.moveTo(-36+i*18,14+u*70);g.lineTo(-38+i*18,26+u*70)}},0,6,'#3f7bff');path(()=>{g.moveTo(-60,20);g.bezierCurveTo(-90,-14,-40,-34,-24,-20);g.bezierCurveTo(-10,-54,44,-44,40,-14);g.bezierCurveTo(84,-20,80,24,56,20);g.closePath()},'#8c94b8',6)})}}
   return{W:[640,110+(1-ri)*300]}}
  // the dragon
  const q=t-9.4;g.fillStyle='#4a3a86';g.fillRect(0,0,1280,720);g.fillStyle='#523f94';for(let i=0;i<9;i++)g.fillRect(i*160,0,80,720);
  const off=t>12.9?t-12.9:0,tip=[830,470];
  RB.forEach((c,i)=>{const p=[];const gr=cl(q*.8);for(let k=0;k<=44;k++){const u=k/44*gr;p.push([tip[0]+20+(i-2.5)*mix(3,70,u)+S(u*7-t*1.8+i*.35)*150*u+S(u*3-t*.7)*90*u,tip[1]-14-u*560])}wavy(p,mix(10,24,gr),c)});
  const lk=t>13.3?.6:.8;const c={...BASE,id:'W',mouth:talk('W',t),wide:.6,brow:t>13?1:.6,look:lk,lookY:.3,blink:t%2.7<.12?1:0,sad:t>13.1};at(270,360,.05*S(t),2.25,()=>head(c,{d:1,hd:[0,0]},CAST.W,t));
  limb([420,760],[560,690],[664,540],64,'#ff6458');const tap=off>0&&off<.25?-14*S(off/.25*PI):0;g.save();g.translate(0,-tap);
  rr(560,455,60,32,10,'#f0b060');rr(610,455,200,32,4,'#fff');rr(800,455,26,32,3,'#ff7a3d');
  g.restore();const dr=off*off*620,ro=off*1.3;if(dr<500){g.save();g.translate(830,471+dr);g.rotate(ro);const sp=[];for(let i=0;i<=9;i++)sp.push([i*27,-S(i*.5+t*1.6)*(8+i*3)*(off?0.6:1)-i*2]);sp.forEach((p,i)=>{if(i&&i<8){path(()=>{g.moveTo(p[0],p[1]);g.quadraticCurveTo(p[0]-12,p[1]+26,p[0]+4,p[1]+38-i*2)},0,13);path(()=>{g.moveTo(p[0],p[1]);g.quadraticCurveTo(p[0]-12,p[1]+26,p[0]+4,p[1]+38-i*2)},0,5,'#e6e0ee')}});wavy(sp,12,'#e6e0ee');sp.forEach((p,i)=>{if(i<9)poly([[p[0]-9,p[1]-7],[p[0]+1,p[1]-25],[p[0]+10,p[1]-7]],'#e6e0ee',4)});
   const h=sp[9],tn=W(t,11.9,13.4)?-1:1;at(h[0]+8,h[1]-6,S(t*1.6)*.1,1,()=>{g.scale(tn,1);path(()=>{g.moveTo(-26,-20);g.quadraticCurveTo(0,-42,26,-20);g.lineTo(66,-8);g.quadraticCurveTo(74,4,62,8);g.lineTo(-10,16);g.quadraticCurveTo(-34,8,-26,-20);g.closePath()},'#f8f1ff',5);poly([[-20,-26],[-34,-52],[-4,-32]],'#e6e0ee',4);el(8,-14,10,11,ink,0);const b=t%1.9<.12;el(9,-14,4.5,b?1:5,'#ffe14d',0);el(56,-4,3,3,ink,0);path(()=>{g.moveTo(-6,16);g.quadraticCurveTo(20,30,56,20);g.lineTo(60,10)},'#f8f1ff',5)});g.restore()}
  el(652,470,34,30,'#c98d62');for(let i=0;i<2;i++)limb([640+i*20,452],[634+i*22,436],[622+i*24,462],20,'#c98d62');
  return{W:[300,150]}},
 over(t){word('baa',930,560,54,.08,5.5,6.2,t,'#fff');word('baa',300,420,44,-.1,8.3,9.0,t,'#fff');word('tap',760,330,80,-.1,12.9,13.3,t,'#ffe14d');word('pff',940,600,70,.06,13.75,14.3,t,'#e6e0ee')}},
piano:{grade:t=>[t<2.4?.8:1,'#fff',0],cam:t=>{const s=shots(t,[[0,640,420,1.3,.02],[1.2,640,520,1.7,.9],[2.4,640,360,1,.01],[5.3,640,470,1.75,.03],[7.1,640,360,1,.01],[9.0,480,400,1.2,.02],[10.7,410,460,1.7,.03],[13.0,640,340,1.0,.02],[15.4,640,360,1.04,0],[20.3,640,480,1.8,.03],[22.1,640,360,1.04,.03],[25.5,640,340,1.05,.03],[27.7,640,480,1.8,.03],[29.4,640,330,1.02,.03],[30.7,640,360,1.0,.05]]);const b=t>FIN?6:0;return[s[0]+b*S(t*38),s[1]+b*C(t*33),s[2]]},
 draw(t){if(t<2.4){base(t,{fairy:.6,rug:.25});shadow(640,110);const w=person(act('W',t,{x:540,sit:1,wide:.6,brow:.6,look:.5,lookY:1,f:[.55,.68],b:[-.3,.6]}),t);toy(660,652,1,[1,3,5,4][Math.floor(t/.3)%4],t);return{W:top(w)}}
  const h=hop(t),fin=t>FIN,dn=KC.map((_,i)=>{let v=0;for(const q of HOPS.slice(1,-1))if(q[1]===i)v=Math.max(v,t<q[0]?0:Math.exp(-(t-q[0])*3.2));if(fin)v=Math.max(v,.5+.5*S(t*11+i*.9));return v});
  const on=W(t,7.2,9.9)?1:W(t,15.5,16.2)?3:W(t,16.2,16.75)?5:W(t,16.75,17.3)?3:W(t,2.6,5)?Math.floor(t/.18)%7:-1;const m=ENV?ENV[Math.min(ENV.length-1,Math.round((SC.t0+t)*30))]:0;
  const X=kx(h.k,FY);giant(t,{m,dn,on,fin,lx:cl((X-640)/400,-1,1)});
  const s=.6,jump=fin?A(S((t-FIN)*7))*120:0,sink=(dn[Math.round(h.k)]||0)*6;g.globalAlpha=.25;el(X,FY+4+sink,44,9,ink,0);g.globalAlpha=1;
  const c=act('W',t,{x:X,sc:s,dir:h.dir||(W(t,16,20)?1:h.k<2.5?1:1),y:-(h.air*170+jump/s)+sink,wide:t<20||fin?.7:.45,brow:.6,mouth:h.air>.05||fin?.9:0,smile:t>24.7,look:W(t,10.7,12.9)?S(t*4):0,lookY:W(t,10.7,12.9)?0:-.6,tilt:W(t,20,24.6)?.5:0,f:fin?[.5,-.75+.2*S(t*20)]:h.air>.05?[.7,-.3]:[.15,.95],b:fin?[-.5,-.75+.2*C(t*20)]:h.air>.05?[-.7,-.3]:[-.2,.95],still:fin});const r=person(c,t);
  if(fin)for(let i=0;i<46;i++){const q=t-FIN,a=h1(i)*TAU,v=300+h1(i,2)*700,x=640+C(a)*v*q*.8,y=440+S(a)*v*q*.6-260*q+320*q*q;star(x,y,12+h1(i,3)*16,KC[i%7],t*4+i,4)}
  return{W:top(r)}},
 over(t){word('zip',640,250,110,-.1,2.1,2.7,t,'#ff8ad0');word('BONG!',560,250,170,-.08,9.9,10.6,t,'#ff3b4e');[['BING!',3,16.2],['BOOP!',5,16.75],['BING!',3,17.3]].forEach(([w,k,a],i)=>word(w,kx(k,560)*.8+130,[230,200,250][i],110,(i-1)*.1,a,a+.42,t,KC[k]))}},
door:{grade:t=>[K(t,[[0,.6],[4.8,.6],[6.4,1]]),'#a8aecb',t<4.8?.08:0],cam:t=>shots(t,[[0,560,480,1.9,-.02],[1.2,980,350,1.35,.03],[3.1,240,340,1.55,.02],[4.7,640,370,1.15,.05],[7.8,980,340,1.4,.03]]),
 draw(t){base(t,{fairy:t>4.8?1:.5,rug:.1});const nx=1010,jx=1150;const pr=t<4.6&&(t%.9)<.3;
  shadow(nx);shadow(jx);const j=person(act('J',t,{dir:-1,x:jx,snowy:1,brow:.3,f:[.2,.9]}),t),n=person(act('N',t,{dir:-1,x:nx,snowy:1,wide:t>4.7?.4:.1,brow:.5}),t);
  const m=person(act('M',t,{x:200,bob:46,f:[.35,.7],brow:.4}),t);const u=sm((t-4.5)/.3),glow=bell(t,4.7,9.3,.3);
  if(glow>.02)at(560,420,0,1,()=>{for(let i=0;i<14;i++){const a=i*TAU/14+t*.8,R=230+18*S(t*9+i);g.globalAlpha=glow;for(const[w,c]of[[14,ink],[7,i%2?'#ffe14d':'#ff8ad0']])path(()=>{g.moveTo(R*.86*C(a),R*S(a));g.lineTo(R*.98*C(a)+10*S(t*20),R*1.12*S(a));g.lineTo(R*1.02*C(a)-6,R*1.2*S(a));g.lineTo(R*1.16*C(a),R*1.36*S(a))},0,w,c);g.globalAlpha=1}});
  shadow(560,90);const w=person(act('W',t,t<4.6?{x:560,sit:1,dir:1,lookY:1,look:.4,wide:.3,f:pr?[.6,.72]:[.6,.55],b:[-.3,.6]}:{x:560,dir:1,bob:-6*A(S(t*9)),wide:1,brow:.9,smile:1,noBlink:1,f:[.75,-.2+.1*S(t*12)],b:[-.75,-.2+.1*C(t*12)],still:1}),t);
  toy(690,655,1,pr?3:-1,t);return{W:top(w),N:top(n),J:top(j),M:top(m)}},
 over(t){for(const a of[0,.9])word('plink',900,330,64,.08,a+.02,a+.5,t,'#ffe14d')}},
snow:{grade:t=>[t<5.2?.5:1,'#8f9bc0',t<5.2?.16:0],cam:t=>shots(t,[[0,660,370,1.05,.012],[2.1,860,330,1.5,.02],[3.3,640,310,1.4,.05],[5.2,640,360,1,.02],[10.4,640,320,1.12,.01],[14.1,1010,330,1.5,.02],[16.0,850,330,1.5,.02],[18.4,860,350,1.2,.02],[19.6,310,330,1.5,.04],[21.3,640,330,1.4,.03],[23.4,310,320,1.7,.03],[24.3,640,370,1.02,.01]]),
 draw(t){if(W(t,5.2,10.4)){pov(t-5.2);return{}}const p=t<5.2?0:1;outside(t,p);fall(t,p,34,1,1);
  const up=W(t,3.6,5.2)||W(t,10.4,12.6),L1=laugh(t,18.2,21.2),La=laugh(t,24.0,28),Ln=laugh(t,23.8,28),U=up?{lookY:-1,wide:.6}:{};const o={hat:0};
  [210,360,640,830,1010].forEach(x=>shadow(x));
  const j=person(act('J',t,{x:360,dir:1,brow:.2,f:[.3,.75],look:W(t,18.4,23.4)?1:0,...(t>10.4?U:{}),...laugh(t,24.3,28)}),t),n=person(act('N',t,{x:210,dir:1,brow:t>23?.8:.2,cheeks:0,f:[.25,.8],look:W(t,18.4,23.4)?1:0,wide:W(t,18.4,23)?.4:0,...(t>10.4?U:{}),...Ln}),t);
  const w=person(act('W',t,{x:640,dir:t<21.2&&t>3?1:-1,hat:1,wide:.7,brow:.7,smile:1,...(W(t,3.4,5.2)||U.lookY?{lookY:-1,look:0}:{}),f:W(t,12.4,14)||W(t,3.4,5.2)?[.5,-.75]:t>21.3&&t<23.4?[.4,.2]:[.2,.9],b:W(t,12.4,14)?[-.5,-.75]:t>21.3&&t<23.4?[.1,.35]:[-.2,.9],still:1,...L1,...La}),t);
  const m=person(act('M',t,{x:830,dir:-1,brow:.3,...(t>10.4?U:{}),smile:t>10,f:[.15,.95],...L1,...La}),t);
  const sh=t<18?3*S(t*46):0,c=person(act('C',t,{x:1010+sh,dir:-1,brow:.8,f:[.42,.3],b:[-.02,.42],still:1,...(t>10.4?U:{}),...L1,...La}),t);
  path(()=>{g.moveTo(-10,640);g.quadraticCurveTo(320,612,640,636);g.quadraticCurveTo(960,652,1290,622);g.lineTo(1290,730);g.lineTo(-10,730);g.closePath()},p?'#ffd9ee':'#eef3fd');
  if(p&&t>24.2)for(let b=0;b<6;b++){const u=(t-24.3-b*.5)/1.2;if(u<0||u>1)continue;const x=120+h1(b,7)*1040,y=70+h1(b,8)*130;g.globalAlpha=1-u*u;for(let i=0;i<12;i++){const a=i*TAU/12,q=130*(1-(1-u)**3);path(()=>{g.moveTo(x+q*.6*C(a),y+q*.6*S(a));g.lineTo(x+q*C(a),y+q*S(a)+u*20)},0,6,PK[(b+i)%6])}g.globalAlpha=1}
  fall(t+5,p,16,1.9,9);return{W:top(w),M:top(m),C:top(c),N:top(n),J:top(j)}},
 over(t){word('HA',930,170,110,-.12,18.5,19.1,t,'#ffe14d');word('HA HA',560,110,120,.08,19.0,19.6,t,'#ffe14d');word('ha ha ha',980,150,60,.06,19.8,21.0,t,'#ffe14d');word('PFFT',800,120,110,-.08,23.75,24.25,t,'#c79bff');word('HA HA HA',640,110,130,-.05,24.5,25.5,t,'#ffe14d');word('HA',290,110,120,.12,25.4,26.4,t,'#ff8ad0');word('HA',1090,120,120,-.1,25.9,27.0,t,'#8fe6f2')}},
volume:{grade:t=>[.95,'#7a6ab8',.14],cam:t=>{const l=LD(t),s=shots(t,[[0,560,360,1.12,.01],[1.8,760,360,1.15,.02],[3.5,560,360,1.12,.01],[6.0,480,350,1.25,.02],[7.4,800,340,1.4,.03]]);return[s[0]+l*7*S(t*61),s[1]+l*7*C(t*53),s[2]]},
 draw(t){const l=LD(t);base(t,{night:1,fairy:.7+.3*l,spin:1,rug:.12});
  if(l)for(let i=0;i<5;i++){const u=(t*1.4+i/5)%1;g.globalAlpha=1-u;for(const[w,c]of[[18,ink],[9,RB[i]]])path(()=>g.ellipse(886,420,80+u*420,60+u*330,0,0,TAU),0,w,c);g.globalAlpha=1}
  shadow(240);shadow(430);const nod=l?{bob:8*A(S(t*8))}:{};
  const n=person(act('N',t,{x:240,brow:.3,wide:l*.5}),t),j=person(act('J',t,{dir:-1,x:430,brow:l?.9:.3,cheeks:l,shut:1,f:[.2,.9],b:[-.2,.9],still:l,mouth:line('J',t)?1:0}),t);
  shadow(730);const tw=l?1:0;const w=person(act('W',t,{x:720,dir:1,still:1,f:[.78,.28],b:l?[-.6,-.3+.2*S(t*9)]:[-.2,.9],smile:l,wide:l?.2:.6,brow:l?.8:.5,blink:l&&t<7.4?1:0,tilt:l*.7*S(t*8),...nod}),t);
  return{W:top(w),N:top(n),J:top(j)}},
 over(t){word('WOMMM',930,150,120,.05,1.85,3.45,t,'#ff8ad0');word('WOMMM',960,160,120,-.05,6.05,7.35,t,'#ffe14d')}},
barrel:{grade:t=>[W(t,1,4.7)?1:.8,'#6a6ab0',W(t,1,4.7)?0:.18],cam:t=>shots(t,[[0,560,400,1.3,.03],[1.0,640,360,1,.0],[4.7,600,370,1.2,.02],[7.2,560,340,1.35,.02],[9.1,790,380,1.5,.03]]),
 draw(t){if(W(t,1,4.7)){const q=t-1,cx=640+14*S(t*1.1),cy=350+10*C(t*.9);g.fillStyle='#0f0a1e';g.fillRect(0,0,1280,720);for(let i=0;i<13;i++){const R=330-i*17;el(cx,cy,R+5*S(t*2+i*.6),R+5*C(t*2+i*.7),RB[((i+Math.floor(t*2.2))%6)],5)}
   g.save();g.beginPath();g.arc(cx,cy,112,0,TAU);g.fillStyle='#6f7fb8';g.fill();g.clip();const c={...BASE,id:'M',mouth:talk('M',t),wide:.1,blink:t%2.2<.12?1:0,brow:.4,smile:1};at(cx,cy+10,.04*S(t),1.05,()=>head(c,{d:-1,hd:[0,0]},CAST.M,t));g.restore();path(()=>g.arc(cx,cy,112,0,TAU),0,7);
   for(let i=0;i<10;i++){const a=i*TAU/10+t*.3;star(cx+ (222+30*S(t*2+i))*C(a),cy+(222+30*S(t*2+i))*S(a),10+4*S(t*5+i),'#fff',t+i,0)}return{W:[330,900],M:[cx,cy-90]}}
  base(t,{night:1,fairy:.8,rug:.35});shadow(560,100);shadow(800,110);
  const c=person(act('C',t,{x:180,bob:46,noBlink:1,blink:1,tilt:.8,brow:.1,f:[.35,.7]}),t);
  const tb=t<1,w=person(act('W',t,{x:560,sit:1,dir:1,wide:.3,brow:.5,lookY:t>6.5?-1:0,look:t>6.5?.7*S(t*2.4):.3,still:1,f:tb?[.5,-.6]:[.45,.6],b:[-.3,.6]}),t,(h,r)=>{at(h[0],h[1],tb?0:-.5,1,()=>{rr(-44,-12,120,24,5,'#34344a',5);rr(66,-15,14,30,4,'#8c94b8',5)})});
  const m=person(act('M',t,{x:810,sit:1,dir:-1,brow:.4,f:[.4,.6],b:[-.3,.6],smile:1}),t);
  if(t>5.4){const e=cl((t-5.4)/1),p=[];for(let i=0;i<=80;i++){const a=t*1.6-i*.115;if(i/80>e)break;p.push([560+(118+16*S(a*3.02))*C(a),272+(38+12*C(a*2.01))*S(a)])}if(p.length>1){wavy(p,8,'#ff8ad0');star(p[0][0],p[0][1],17,'#ffe14d',t*3,5)}}
  if(t<9)if(!W(t,1,4.7))word('z',250,120-14*S(t),50,.1,t<1?0:4.7,99,t,'#fff');const tp=top(w);return{W:t>5.1?[tp[0],tp[1]-40]:tp,M:top(m)}}},
late:{grade:t=>[K(t,[[0,.55],[13.4,.55],[14.2,.95]]),'#b08a78',K(t,[[0,.22],[13.4,.22],[14.4,.08]])],cam:t=>shots(t,[[0,620,380,1.08,.012],[2.8,540,400,1.6,.03],[5.7,860,340,1.4,.02],[7.2,560,390,1.5,.02],[9.5,860,340,1.4,.02],[11.7,620,400,1.15,.03],[13.7,600,500,1.4,.03]]),
 draw(t){base(t,{night:1,fairy:.9,pinkFlake:t>14,rug:0});const lx=K(t,[[0,1130],[1.1,880],[11.7,880],[13.0,1330]]);
  const m=person(act('M',t,{x:120,bob:46,noBlink:1,blink:1,tilt:.9,f:[.35,.7],smile:1}),t),c=person(act('C',t,{x:270,bob:46,dir:-1,noBlink:1,blink:1,tilt:1,f:[.3,.7]}),t);
  shadow(560,100);shadow(lx);const j=person(act('J',t,{dir:t>11.7?1:-1,x:lx,wk:Math.max(bell(t,-.5,1,.15),bell(t,11.7,13.2,.15)),ph:t*9,brow:.3,smile:t>5.6&&t<7.1}),t);
  const w=person(act('W',t,{x:550,sit:1,dir:1,hat:0,wide:W(t,11.6,13.6)?.6:.1,brow:.4,look:t>13?.4:t<11.7?.8:.6,lookY:t>13?1:W(t,2.7,3.8)?-1:0,smile:W(t,4,7.2)||t>15,f:[.45,.6],b:[-.3,.6],still:t>11}),t);
  const lit=t>13.5?(t<15.9?3:t<16.6?6:-1):-1;toy(700,655,1,lit,t);if(t>7.3&&t<9.4&&0)0;return{W:top(w),J:top(j)}},
 over(t){word('z z z',200,130,50,-.1,.2,2.7,t,'#fff');word('plink',820,330,60,.08,13.45,13.95,t,'#ffe14d')}},
end:{cam:()=>[640,360,1],draw(t){g.fillStyle='#2a1450';g.fillRect(0,0,1280,720);fall(t+4,1,30,1.2,60);at(640,240,-.03+.01*S(t*3),1,()=>big('PINK SNOW',150,'#ff8ad0'));if(t>.4){g.fillStyle='rgba(29,22,48,.8)';g.beginPath();g.roundRect(170,372,940,204,30);g.fill();g.font='32px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText('Based on "My Favorite Trip" by Miranda, a report on Erowid.',640,414);g.fillStyle='#ffc4e4';g.fillText('Names and dialogue invented. The piano has no comment.',640,472);g.fillStyle='#c9b8ee';g.font='27px "Lilita One"';g.fillText('One person\'s good day. They don\'t all go like this.',640,532);g.textAlign='left'}return{}}}
};
const LD=t=>W(t,1.8,3.5)||W(t,6.0,9.1)?1:0;
let T0=0;SCENES.forEach(s=>{s.t0=T0;T0+=s.dur});
const card=(t,tx)=>{const k=Math.floor(t*10);g.fillStyle=ink;g.fillRect(0,0,1280,720);at(640,360,-.03+.012*S(k*9),1+.03*Math.exp(-t*8),()=>big(tx,124,'#ff8ad0'))};
const frame=(id,t)=>{SC=SCENES.find(s=>s.id===id);const Z=cv.width/1280;g.globalAlpha=1;g.lineCap='round';g.lineJoin='round';g.textAlign='left';
  if(SC.card){g.setTransform(Z,0,0,Z,0,0);card(t,SC.card);return}
  const f=F[id],[cx,cy,z0]=f.cam(t),z=Math.max(1,z0),X=cl(cx,640/z,1280-640/z),Y=cl(cy,360/z,720-360/z);g.setTransform(Z*z,0,0,Z*z,Z*(640-X*z),Z*(360-Y*z));const H=f.draw(t),s=p=>[(p[0]-X)*z+640,(p[1]-Y)*z+360];
  g.setTransform(Z,0,0,Z,0,0);
  if(f.grade){const[a,c,k]=f.grade(t);if(a<1){g.globalCompositeOperation='saturation';g.globalAlpha=1-a;g.fillStyle='#808080';g.fillRect(0,0,1280,720)}if(k>0){g.globalCompositeOperation='multiply';g.globalAlpha=k;g.fillStyle=c;g.fillRect(0,0,1280,720)}g.globalCompositeOperation='source-over';g.globalAlpha=1}
  g.lineCap='round';if(f.over)f.over(t,s);
  const l=SC.lines.find(l=>t>=l[0]&&t<l[1]);if(l){if(l[2]==='G')caption(l,t);else if(H[l[2]])bubble(l,s(H[l[2]]),t,/^(WHAT|It's PINK)/.test(l[3])?{size:80,fill:l[3][0]==='W'?'#ffe14d':'#ff9ac0',shake:1}:l[3][0]==='T'&&id==='volume'?{size:60,fill:'#ffe14d',shake:1}:{})}
  if(id==='tab'&&t<.35){g.globalAlpha=1-t/.35;g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1}const e=id==='end'?3.8:id==='late'?16.7:99;if(t>e){g.globalAlpha=cl((t-e)/.45);g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1}};
