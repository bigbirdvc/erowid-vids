// There Is No Why. Each scene: cam(t)->[cx,cy,zoom], draw(t)->{who:[headX,headTopY]}, over(t), grade(t)->[saturation,tint,tintAmount]
const shots=(t,L)=>{let s=L[0];for(const q of L)if(t>=q[0])s=q;return[s[1]+(s[5]||0)*(t-s[0]),s[2],s[3]+(s[4]||0)*(t-s[0])]};
const EX={T:94,R:122,J:90};
const pp=(c,t,h)=>{const r=person(c,t,h);r.id=c.id;return r};
const top=r=>[r.cx+(r.hd[0]-r.cx)*r.Q,628+(r.hd[1]-EX[r.id]-628)*r.Q+(r.yy||0)*r.Q];
const shadow=(x,w=70,y=632)=>{g.globalAlpha=.25;el(x,y,w,10,ink,0);g.globalAlpha=1};
const h1=(n,k=1)=>{const v=S(n*127.1*k+k*311.7)*43758.5453;return v-Math.floor(v)};
const col=(a,b,k)=>mixc(a,b,cl(k));
const wavy=(pts,w,c0)=>{for(const[l,c]of[[w+10,ink],[w,c0]])path(()=>pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p)),0,l,c)};
const env=t=>ENV?ENV[Math.max(0,Math.min(ENV.length-1,Math.round((SC.t0+t)*30)))]:0;
/* ---------- ducks: origin on the waterline ---------- */
const duck=(x,y,s,d,t,o={})=>at(x,y,o.r||0,1,()=>{g.scale(s*d,s);const m=o.m||0,b=2*S(t*2);g.translate(0,b);
  if(o.feet)for(const q of[-14,16])limb([q,-6],[q,10],[q+6*S(t*9+q),24],7,'#ff9a3d');
  path(()=>{g.moveTo(-96,-46);g.quadraticCurveTo(-66,-34,-40,-44);g.quadraticCurveTo(6,-58,34,-40);g.quadraticCurveTo(66,-20,44,4);g.lineTo(-44,4);g.quadraticCurveTo(-84,-6,-96,-46);g.closePath()},'#a8794e');
  path(()=>{g.moveTo(-70,-32);g.quadraticCurveTo(-30,-50,14,-34);g.quadraticCurveTo(10,-6,-26,-8);g.quadraticCurveTo(-54,-10,-70,-32);g.closePath()},'#87583a',5);rr(-44,-26,26,11,4,'#3f7bff',4);path(()=>{for(const q of[-8,4]){g.moveTo(q,-32);g.quadraticCurveTo(q+5,-22,q-3,-14)}},0,4);
  g.save();g.translate(44,-62);g.rotate(o.nod||0);path(()=>{g.moveTo(-20,36);g.quadraticCurveTo(-18,10,-20,-10);g.lineTo(18,-10);g.quadraticCurveTo(22,16,18,40);g.closePath()},'#a8794e');rr(-22,14,44,9,4,'#f3e6d2',4);g.fillStyle='#a8794e';
  path(()=>{g.moveTo(18,-18+m*2);g.lineTo(56,-10+m*11);g.quadraticCurveTo(54,m*12,20,-2+m*4);g.closePath()},'#d9742a',5);el(0,-24,30,28,'#a8794e');path(()=>{g.moveTo(-22,-40);g.quadraticCurveTo(0,-58,22,-40);g.quadraticCurveTo(0,-44,-22,-40)},'#87583a',4);
  path(()=>{g.moveTo(20,-34);g.quadraticCurveTo(46,-30,62,-20-m*5);g.quadraticCurveTo(58,-10-m*3,20,-14);g.closePath()},'#ff9a3d',5);
  for(const q of[-9,13]){el(q,-30,11,12,'#fff',4.5);el(q+(o.look??3),-28,4,5,ink,0);g.save();g.beginPath();g.ellipse(q,-30,11,12,0,0,TAU);g.clip();const bl=(t+(o.bk||0))%3.4<.13;g.fillStyle='#87583a';g.fillRect(q-14,-46,28,bl?30:12);path(()=>{g.moveTo(q-14,bl?-18:-34);g.lineTo(q+14,bl?-18:-34)},0,4);g.restore()}
  g.restore()});
const chick=(x,y,s,d,t,n=0,o={})=>at(x,y+2*S(t*3+n),0,1,()=>{g.scale(s*d,s);if(o.feet)for(const q of[-6,7])limb([q,-2],[q,6],[q+4*S(t*13+q+n),13],4,'#ff9a3d');path(()=>{g.moveTo(-30,-18);g.quadraticCurveTo(-8,-22,12,-20);g.quadraticCurveTo(28,-8,16,3);g.lineTo(-14,3);g.quadraticCurveTo(-28,-2,-30,-18);g.closePath()},'#ffd84d',5);el(12,-26,15,14,'#ffd84d',5);poly([[24,-30],[38,-24],[24,-19]],'#ff9a3d',4);el(14,-29,5,6,'#fff',3);el(15.5,-28,2.4,3,ink,0);path(()=>{g.moveTo(8,-40);g.quadraticCurveTo(8,-48,15,-50)},0,4)});
const ripple=(x,y,w,t)=>{g.globalAlpha=.8;for(const q of[1,1.45])path(()=>g.ellipse(x,y,w*q+4*S(t*3),w*q*.17,0,.15,PI-.15),0,4,'#eaf6f8');g.globalAlpha=1};
/* ---------- the worries ---------- */
const WR=['RENT','WORK','30','NEWS'];
const worry=(x,y,s,i,t,o={})=>at(x,y,(o.r||0)+.08*S(t*5+i),s,()=>{const w=i===2?30:42;
  if(o.fly)for(const q of[-1,1])at(q*w*.75,-22,q*(.5+.5*S(t*46+i)),1,()=>el(q*17,-6,20,9,'#eef4fb',4));
  if(o.walk)for(const q of[-12,12])limb([q,20],[q,30],[q+6*S(t*13+q*.2+i),41],6,ink);
  path(()=>{g.moveTo(-w,-24);g.lineTo(w-12,-24);g.lineTo(w,-12);g.lineTo(w,26);g.lineTo(-w,26);g.closePath()},o.c||'#d7d3e3',5);
  g.font=(i===2?32:28)+'px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle=ink;g.fillText(WR[i],0,9);g.textAlign='left';
  for(const q of[-1,1]){el(q*11,-28,10,10,'#fff',4);el(q*11+(o.look??2),-27,3.6,4,ink,0);if(!o.calm)path(()=>{g.moveTo(q*20,-44);g.lineTo(q*5,-38)},0,5)}});
const swarm=(x,y,t,front,o={})=>{for(let i=0;i<4;i++){const a=t*2.1+i*TAU/4,z=S(a);if((z>0)!==front)continue;worry(x+(o.w||128)*C(a),y+22+(z>0?84:70)*z+8*S(t*7+i*2),(.66+.14*z)*(o.s||1),i,t,{fly:1})}};
/* ---------- the flat ---------- */
const tree=(x,y,s,c)=>{rr(x-5*s,y-16*s,10*s,18*s,1,'#5b3a46',4);for(let i=0;i<3;i++)poly([[x-(40-i*9)*s,y-(12+i*30)*s],[x+(40-i*9)*s,y-(12+i*30)*s],[x,y-(66+i*30)*s]],c,5)};
const carpet=(t,h,blue,part)=>{const A0=['#c9563f','#e27a52'],B0=['#2c6f9f','#3f92b8'];for(let j=0;j<9;j++){if(part===0&&j>4||part===1&&j<=4)continue;const y=512+j*26,w=54+j*7,wv=x=>y-h*(12+j*2.6)*(S(x*.011+j*1.3+t*1.9)+.5*S(x*.023-t*1.4+j)+.35);
  path(()=>{g.moveTo(-20,760);for(let x=-20;x<=1300;x+=14)g.lineTo(x,wv(x));g.lineTo(1300,760);g.closePath()},col(A0[j%2],B0[j%2],blue),h>.05?5:4,h>.05?ink:col('#a8432f','#1f5379',blue));
  for(let x=-w+(j%2)*w/2;x<1300;x+=w){const yy=wv(x+w/2)+18;path(()=>{g.moveTo(x+6,yy-6);g.quadraticCurveTo(x+w/2,yy+14,x+w-6,yy-6)},0,4,col('#f7c59a','#d5f0f5',blue))}}};
const sofa=(x,w=440)=>{rr(x-w/2,410,w,130,26,'#3f4f94');for(const q of[-1,1])rr(x+q*w/4-w/4+8,424,w/2-16,100,18,'#4d60ad',5);rr(x-w/2+10,520,w-20,62,14,'#4d60ad');for(const q of[-1,1])rr(x+q*(w/2)-26,470,52,124,20,'#3f4f94');for(const q of[-1,1])rr(x+q*(w/2-30)-7,592,14,22,3,'#8a4f35',5)};
const flat=(t,o={})=>{const n=o.night;g.fillStyle='#5c8a63';g.fillRect(0,0,1280,520);for(let j=0;j<8;j++)for(let i=0;i<17;i++){const x=i*80+(j%2)*40-20,y=30+j*62;g.save();g.translate(x,y);g.rotate((o.br||0)*.5*S(t*2+i+j));path(()=>{g.moveTo(0,-15);g.quadraticCurveTo(15,0,0,15);g.quadraticCurveTo(-15,0,0,-15)},'#6b9b70',0);g.restore()}
  // window: rain, hills, evergreens
  rr(470,70,340,210,8,'#f3e6d2');rr(488,88,304,174,3,n?'#1c2350':o.sky||'#aeb9c8');g.save();g.beginPath();g.rect(490,90,300,170);g.clip();poly([[560,262],[650,130],[740,262]],n?'#39407a':'#8c9ab4',4);poly([[630,160],[650,130],[671,161],[656,154],[645,165]],'#fff',3);for(let i=0;i<8;i++)tree(500+i*42,266,.62+.2*h1(i),n?'#1d3a44':'#3f6a58');if(!o.dry)path(()=>{for(let i=0;i<30;i++){const x=490+h1(i)*310,y=90+((h1(i,2)*170+t*260)%170);g.moveTo(x,y);g.lineTo(x-5,y+16)}},0,3,'#e4ecf5');if(o.win)o.win();g.restore();path(()=>{g.moveTo(640,88);g.lineTo(640,262)},0,8,'#f3e6d2');rr(456,272,368,18,5,'#f3e6d2',5);
  // shelf, lamp, plants, picture
  rr(960,110,250,16,3,'#8a4f35',5);let x=972,k=0;while(x<1120){const w=14+h1(k,3)*15,h=44+h1(k,4)*26;rr(x,110-h,w,h,2,['#f26b4e','#ffd35c','#7d5bd0','#e8f0e8','#3f7bff'][k%5],4);x+=w;k++}pot(1170,110,.8,t);
  rr(1010,180,150,120,5,'#f3e6d2');rr(1024,194,122,92,2,'#9fd0dc',4);chick(1078,262,1.3,1,0);
  rr(120,120,14,400,4,'#5b2f2a',5);poly([[84,60],[170,60],[196,136],[58,136]],'#ffd98a');if(n){g.globalAlpha=.18;el(127,130,170,170,'#ffd98a',0);g.globalAlpha=1}pot(300,520,1.5,t+2);
  rr(-10,500,1300,18,0,'#f3e6d2');carpet(t,o.h||0,o.blue||0,0);if(o.sofa)sofa(o.sofa,o.sw);if(!o.split)carpet(t,o.h||0,o.blue||0,1)};
const pot=(x,y,s,t)=>at(x,y,0,s,()=>{for(let i=0;i<6;i++){const a=-PI/2+(i-2.5)*.36+.04*S(t*1.4+i),L=54+8*(i%2);path(()=>{g.moveTo(0,-26);g.quadraticCurveTo(L*.5*C(a)-10,-26+L*.5*S(a)-6,L*C(a),-26+L*S(a));g.quadraticCurveTo(L*.5*C(a)+10,-26+L*.5*S(a)+6,0,-26)},i%2?'#3f9a5b':'#58b86c',4)}poly([[-22,-30],[22,-30],[16,0],[-16,0]],'#f3e6d2',5)});
/* ---------- the lake ---------- */
const lakeBack=(t,o={})=>{const k=o.sun||0;g.fillStyle=col('#b4bfcc','#8fd6ee',k);g.fillRect(0,0,1280,400);if(k>.3){el(1060,110,58,58,'#ffe27a');for(let i=0;i<12;i++){const a=i*TAU/12+t*.2;path(()=>{g.moveTo(1060+74*C(a),110+74*S(a));g.lineTo(1060+94*C(a),110+94*S(a))},0,8,'#ffe27a')}}
  for(let i=0;i<5;i++)at(((i*310+t*9)%1560)-130,70+(i%3)*44,0,.9+.2*(i%2),()=>path(()=>{g.moveTo(-70,20);g.bezierCurveTo(-96,-14,-44,-34,-26,-20);g.bezierCurveTo(-10,-54,44,-44,42,-14);g.bezierCurveTo(88,-20,84,24,58,20);g.closePath()},col('#cfd6df','#ffffff',k),5));
  poly([[560,320],[760,130],[960,320]],col('#8e9bb3','#8a9ae0',k));poly([[712,176],[760,130],[812,180],[784,170],[762,190],[738,168]],'#fff',5);
  for(let i=0;i<20;i++)tree(20+i*68,330,.75+.35*h1(i,5),col('#5d7a72','#2f9a66',k*(.8+.2*h1(i))));
  g.fillStyle=col('#7f9fae','#3fb2d8',k);g.fillRect(0,326,1280,400);path(()=>{g.moveTo(0,326);g.lineTo(1280,326)},0,6);
  for(let j=0;j<11;j++){const y=350+j*30,w=60+j*9;for(let x=-w+((j*47+t*(10+j*2))%w);x<1300;x+=w*1.5){path(()=>{g.moveTo(x,y);g.quadraticCurveTo(x+w*.25,y-9,x+w*.5,y);g.quadraticCurveTo(x+w*.75,y+9,x+w,y)},0,4,col('#a9c2cc','#bdeef7',k))}}};
const bank=(t,k,x1=640)=>{path(()=>{g.moveTo(-20,548);g.quadraticCurveTo(x1*.6,530,x1-60,566);g.quadraticCurveTo(x1+10,590,x1-10,740);g.lineTo(-20,740);g.closePath()},col('#7d9a6a','#6cc25a',k));path(()=>{for(let i=0;i<26;i++){const x=h1(i,6)*(x1-90),y=572+h1(i,7)*130;g.moveTo(x,y);g.lineTo(x+4,y-12);g.lineTo(x+9,y)}},0,4,col('#5f7c50','#3f9a45',k))};
/* ---------- the street ---------- */
const house=(x,i,t,k)=>{const me=i===1,c=['#b7a3c9','#7fa8c4','#d99a86'][i];rr(x,250,250,290,4,c);for(let j=0;j<7;j++)path(()=>{g.moveTo(x+4,282+j*38);g.lineTo(x+246,282+j*38)},0,3,mixc(c,ink,.18));poly([[x-24,258],[x+125,120],[x+274,258]],['#5b4a6e','#38506e','#7a4038'][i]);
  rr(x+26,300,76,82,4,k>.5?'#ffe9a0':'#e3ecf2');path(()=>{g.moveTo(x+64,300);g.lineTo(x+64,382);g.moveTo(x+26,341);g.lineTo(x+102,341)},0,5);rr(x+148,356,72,184,4,me?'#ffcf33':'#8a4f35');el(x+206,452,5,5,'#fff',4);rr(x+136,532,98,16,3,'#cfc9d6',5);
  if(me){duck(x+125,122,.8,1,t,{look:2});g.font='30px "Lilita One"';g.textAlign='center';g.fillStyle='#fff';g.fillText('24',x+64,424);g.textAlign='left'}};
const street=(t,scr,k)=>{g.fillStyle=col('#b4bfcc','#ffb45e',k);g.fillRect(0,0,1280,560);if(k>.02)el(980,mix(-90,170,cl(k)),70,70,'#fff0b0');for(let i=0;i<24;i++){const x=((i*90-scr*.35)%2160+2160)%2160-120;tree(x,470,1.7+.7*h1(i,3),col('#5d7a72','#9a6a4e',k*.7))}
  for(let q=-1;q<3;q++)for(let i=0;i<3;i++){const x=q*1080+i*360+60-(scr%1080);if(x>-320&&x<1320)house(x,i,t,k)}
  g.fillStyle=col('#7d9a6a','#c9a24a',k*.6);g.fillRect(0,540,1280,50);path(()=>{g.moveTo(0,540);g.lineTo(1280,540)},0,5);g.fillStyle=col('#c5c3cf','#f1c9a0',k*.7);g.fillRect(0,586,1280,140);path(()=>{g.moveTo(0,586);g.lineTo(1280,586);for(let i=-1;i<9;i++){const x=i*180-(scr%180);g.moveTo(x+40,586);g.lineTo(x,720)}},0,5,col('#9a98a8','#c98f6a',k*.7))};
/* ---------- space ---------- */
const stars=(t,n=150)=>{g.fillStyle='#10123a';g.fillRect(0,0,1280,720);for(let b=0;b<5;b++){g.globalAlpha=.5;path(()=>{for(let i=0;i<=40;i++){const x=i*34-20;g.lineTo(x,150+b*84+70*S(x*.004+b*.5+t*.12)+i*4)}for(let i=40;i>=0;i--){const x=i*34-20;g.lineTo(x,210+b*84+80*S(x*.004+b*.5+.5+t*.12)+i*4)}g.closePath()},['#1a2358','#232a6c','#2c2f7c','#232a6c','#1a2358'][b],0)}g.globalAlpha=1;for(let i=0;i<n;i++){const x=(h1(i)*1320+t*(3+h1(i,4)*5))%1320-20,y=h1(i,2)*720,r=1.5+h1(i,3)*3;g.globalAlpha=.55+.45*S(t*(1+h1(i,5)*3)+i);el(x,y,r,r,i%5?'#fff6dd':'#ffd35c',0)}g.globalAlpha=1};
const spark=(x,y,r,c='#fff6dd')=>path(()=>{for(let i=0;i<8;i++){const a=i*PI/4,q=i%2?r*.32:r;g.lineTo(x+q*C(a),y+q*S(a))}g.closePath()},c,0);
const DK=[[-300,-60],[-190,-24],[-70,-52],[60,-44],[96,-90],[84,-190],[130,-262],[206,-262],[244,-208],[232,-140],[214,-60],[226,20],[160,96],[-20,120],[-180,86]];
const bigDuck=(t,k,m,o={})=>at(700,390+8*S(t*.8),0,1.12,()=>{const n=DK.length,sh=cl(k*1.4-.3);g.globalAlpha=sh*.55;path(()=>{DK.forEach(p=>g.lineTo(...p));g.closePath()},'#3a45a8',0);g.globalAlpha=1;
  const seg=(a,b,u,w=5)=>{if(u>0)path(()=>{g.moveTo(...a);g.lineTo(mix(a[0],b[0],cl(u)),mix(a[1],b[1],cl(u)))},0,w,'#aab8ff')};DK.forEach((p,i)=>seg(p,DK[(i+1)%n],k*n*1.2-i));
  if(k>.7){const q=cl((k-.7)*4);g.globalAlpha=q;const up=[[240,-222],[318,-214-m*14],[352,-196-m*20]],lo=[[236,-160],[300,-158+m*32],[352,-190+m*30]];path(()=>{up.forEach(p=>g.lineTo(...p));g.lineTo(240,-186);g.closePath()},'#c98a2c',5,'#ffd98a');path(()=>{lo.forEach(p=>g.lineTo(...p));g.lineTo(240,-186);g.closePath()},'#a8641c',5,'#ffd98a');[...up,...lo].forEach(p=>spark(p[0],p[1],10,'#ffd35c'));
   seg([-130,-10],[10,-6],1);seg([10,-6],[-40,56],1);seg([-40,56],[-130,-10],1);
   for(const e of[146,200]){el(e,-212,26,28,'#fff6dd',5);el(e+(o.look??-8),-206,10,12,ink,0);el(e+(o.look??-8)+3,-211,3,3,'#fff',0);g.save();g.beginPath();g.ellipse(e,-212,26,28,0,0,TAU);g.clip();const b=t%3.7<.14;g.fillStyle='#3a45a8';g.fillRect(e-30,-246,60,b?64:22);path(()=>{g.moveTo(e-30,b?-182:-224);g.lineTo(e+30,b?-182:-224)},0,5);g.restore()}g.globalAlpha=1}
  DK.forEach((p,i)=>{if(k*n*1.2>i-.3)spark(p[0],p[1],(i%3?13:19)*(1+.25*S(t*4+i)))})});
const face=(x,y,s,i,t)=>at(x,y,0,s,()=>{const sk=['#ffd2b0','#94603f','#f2c49c','#5f3a2a','#e0a878','#c98d62'][i%6],hr=['#8a3f2a','#2a1a22','#262145','#e8e2ee','#f2cf63','#d9622b'][(i*5+2)%6];el(0,-8,25,25,hr,5);el(0,0,20,22,sk,5);for(const q of[-7,7]){el(q,-2,6,7,'#fff',3);el(q+1,-1,2.4,3,ink,0)}path(()=>{g.moveTo(-6,10);g.quadraticCurveTo(0,16,6,10)},0,3)});
const MC=['#ffcf33','#e8604a','#12305e','#f3e6d2','#2c9c9a','#f29a4a'];
const mandala=(t,k,m,lk)=>{const sp=.32,o=(t*sp)%1,b=Math.floor(t*sp);g.fillStyle='#12305e';g.fillRect(0,0,1280,720);
  for(let i=8;i>=0;i--){const id=((i-b)%60+60)%60,R=(i+o)*92*k+40,n=6+i*3,dir=id%2?1:-1,a0=dir*t*.16;if(R<60)continue;
   path(()=>{for(let q=0;q<=n*8;q++){const a=q/(n*8)*TAU,r=R*(1+.035*Math.abs(S(a*n/2+0))*2);g.lineTo(640+r*C(a+a0),350+r*S(a+a0))}g.closePath()},MC[id%6],6);
   if(i<1&&o<.4)continue;const rr0=R-44*k-4;for(let q=0;q<n;q++){const a=q*TAU/n+a0+PI/n*(id%2),x=640+rr0*C(a),y=350+rr0*S(a);if(x<-60||x>1340||y<-60||y>790)continue;const ty=id%4;at(x,y,a+PI/2,.9*k,()=>{if(ty===0)chick(0,12,.95,dir,t,q);else if(ty===1)face(0,0,.95,q+id,t);else if(ty===2)path(()=>{g.moveTo(0,-26);g.quadraticCurveTo(26,0,0,26);g.quadraticCurveTo(-26,0,0,-26)},q%2?'#58b86c':'#ffcf33',5);else{el(0,0,20,20,'#fff',5);el(3*S(t*2+q),0,8,8,ink,0)}})}}
  // her, face on, in the middle of everything
  at(640,350,0,k*(1+.02*S(t*2)),()=>{el(0,0,112,108,'#a8794e');path(()=>{g.moveTo(-84,-62);g.quadraticCurveTo(0,-140,84,-62);g.quadraticCurveTo(0,-84,-84,-62)},'#87583a',5);for(const q of[-1,1]){el(q*38,-24,30,33,'#fff');el(q*38+lk*9,-18,10,12,ink,0);g.save();g.beginPath();g.ellipse(q*38,-24,30,33,0,0,TAU);g.clip();const bl=t%3.1<.13;g.fillStyle='#87583a';g.fillRect(q*38-34,-62,68,bl?76:28);path(()=>{g.moveTo(q*38-34,bl?14:-34);g.lineTo(q*38+34,bl?14:-34)},0,6);g.restore()}
   path(()=>{g.moveTo(-46,34+m*4);g.quadraticCurveTo(0,58+m*62,46,34+m*4);g.closePath()},'#7a2f1c',5);path(()=>{g.moveTo(-54,30);g.quadraticCurveTo(-24,2,0,2);g.quadraticCurveTo(24,2,54,30);g.quadraticCurveTo(0,60-m*8,-54,30);g.closePath()},'#ff9a3d');for(const q of[-9,9])el(q,17,3.5,3,ink,0)})};
/* ---------- scenes ---------- */
const jump=(t,a)=>t>a&&t<a+.4?-34*S((t-a)/.4*PI):0;
const F={
open:{grade:t=>[.6,'#9fb0b8',.16],cam:t=>shots(t,[[0,600,340,1.62,.05],[1.35,600,330,1.18,.02],[3.2,900,340,1.4,.02],[4.9,640,430,1.5,.05],[6.15,640,190,2.1,.25]]),
 draw(t){const dk=t>6.1;flat(t,{win:dk?()=>duck(640,mix(330,250,sm((t-6.2)/.25)),1.15,1,t,{look:0,bk:1}):0});
  const pt=t>4.9&&t<6.15;if(pt){const o=sm((t-5.25)/.2)*(1-sm((t-5.95)/.12));if(o>.02)for(const q of[-1,1]){el(640+q*22,598,17,19*o,'#fff',5);if(o>.6)el(640+q*22,600,7,8,ink,0)}if(o>.5)path(()=>{g.moveTo(622,630);g.quadraticCurveTo(640,640,658,630)},0,5)}
  const gp=bell(t,.55,1.1,.12),x=600;let T0r=null,R0,J0;if(!pt&&!dk){[350,x,900].forEach(q=>shadow(q));R0=pp(act('R',t,{x:350,wide:t<1.35?.4:.1,cheeks:t<.6?.1:0,up:gp,bob:-gp*10,look:.6}),t);J0=pp(act('J',t,{dir:-1,x:900,up:gp,bob:-gp*10,brow:-.1,look:.3}),t);
   const c=act('T',t,{x,wide:.6,brow:.7,up:gp,bob:-gp*10});swarm(x,300,t,false);T0r=pp(c,t);swarm(x,300,t,true);return{T:top(T0r),J:top(J0)}}return{}},
 over(t){word('GULP',930,220,130,-.1,.55,1.3,t,'#8fe6f2');word('quack',900,520,84,-.08,6.6,7.55,t,'#ffe14d')}},
title:{grade:t=>[K(t,[[0,.6],[2.4,1]]),'#9fb0b8',K(t,[[0,.16],[2.4,0]])],cam:()=>[640,360,1],draw(t){lakeBack(t+3,{sun:sm((t-.8)/1.8)*.9});
  const L=[['THERE IS',128,250],['NO WHY',216,440]];let n=0;for(const[tx,sz,y]of L){g.font=sz+'px "Lilita One"';const W0=[...tx].map(c=>g.measureText(c).width+(sz>200?16:9)),tot=W0.reduce((a,b)=>a+b);let x=640-tot/2;[...tx].forEach((c,i)=>{const q=t-.1-n*.06;n++;const cx=x+W0[i]/2;x+=W0[i];if(c===' '||q<0)return;const fall=1-Math.pow(1-cl(q*2.4),3),bob=q>.4?7*S(t*2.6+cx*.01):0;const tug=y>400&&i>2&&t>2.2?(t-2.2)*(t-2.2)*26:0;at(cx+tug,mix(-140,y-28,fall)+bob,S(i*2.3+n)*.05+.02*S(t*2+i),1+.3*Math.exp(-q*8)*C(q*20),()=>big(c,sz,sz>200&&i>2?'#ffcf33':'#fff'))})}
  const X=mix(-140,1100,cl((t-.4)/3.1));duck(X,672,1.2,1,t);ripple(X,676,80,t);for(let i=0;i<7;i++){const x=X-130-i*62;chick(x,672+6*S(i*2),1.05,1,t,i);ripple(x,676,26,t+i)}return{}}},
lake:{grade:t=>[K(t,[[0,.62],[14,.7],[23,.9]]),'#a9b8bd',.1],cam:t=>shots(t,[[0,640,370,1.02,.015],[2.1,310,350,1.4,.02],[3.7,540,340,1.4,.02],[6.9,960,500,1.75,.03],[8.5,640,360,1.08,.01],[9.9,500,340,1.5,.02],[13.0,740,400,1.22,.02],[15.8,960,490,1.6,.03],[18.8,560,350,1.12,.02]]),
 draw(t){lakeBack(t,{sun:sm((t-14)/9)*.55});const go=t>18.1?(t-18.1)*(t-18.1)*26+(t-18.1)*30:0,X=950+go,D=t>18.1?1:-1,m=line('D',t)?env(t):0;
  const far=[[1150,470],[1090,452],[1220,500],[1190,540],[1100,520],[1030,478]];
  for(let i=0;i<6;i++){const f=sm((t-16.7-(5-i)*.07)/1.5);const x=mix(far[i][0]+14*S(t*.7+i*2),X-(110+i*56),f),y=mix(far[i][1],566,f);chick(x,y,1,f>.97?1:f>.03?-1:(i%2?-1:1),t,i);ripple(x,y+3,24,t+i)}
  const seventh=()=>{if(t<=7.85)return;const u=sm((t-7.85)/.2),f=sm((t-17.2)/1.0),x=mix(860,X-110-6*56,f),y=mix(630,566,f);if(t<8.4)for(const q of[-1,1])path(()=>{g.moveTo(860+q*20,620);g.quadraticCurveTo(860+q*40,580,860+q*(50+(t-7.85)*60),600+(t-7.85)*40)},0,6,'#eaf6f8');chick(x,mix(y+46,y,u),1.05,f>.03&&f<.97?-1:1,t,6);ripple(x,y+4,26,t)};
  duck(X,580,1.45,D,t,{m,bk:.9,look:t>6.9&&t<8.6?0:3,nod:t>15.8&&t<18.4?.04*S(t*5):0});ripple(X,586,90,t);seventh();bank(t,sm((t-14)/9)*.6,700);
  [160,312].forEach(q=>shadow(q));const kn=sm((t-12.9)/.4)*(1-sm((t-18.8)/.4));const R0=pp(act('R',t,{x:160,wide:t>19?.6:.1,look:.6}),t),J0=pp(act('J',t,{x:312,look:t>11.5&&t<13?.7:.4}),t);
  const xT=mix(540,600,kn);shadow(xT);const c=act('T',t,{x:xT,bob:kn*46,wide:W(t,7.2,13)?.9:.3,brow:W(t,7.2,13)?.9:.4,look:t>10&&t<12.8?-.6:.6,lookY:kn*.4,dir:W(t,9.6,12.8)||t>19.3?-1:1,noBlink:W(t,7.2,9.8)});swarm(xT,300+kn*40,t,false,{s:.85,w:112});const T1=pp(c,t);swarm(xT,300+kn*40,t,true,{s:.85,w:112});return{T:top(T1),R:top(R0),J:top(J0)}}},
walk:{grade:t=>[K(t,[[0,.7],[11,1]]),'#fff',0],cam:t=>shots(t,[[0,560,390,1.25,.01],[2.5,640,360,1.05,.01],[6.3,560,380,1.3,.02],[7.7,640,360,1.0,.008]]),
 draw(t){const v=350,stop=9.25,scr=140+(t<stop?t*v:stop*v+(t-stop>0?v*.22*(1-Math.exp(-(t-stop)/.22)):0)),wk=t<stop?1:Math.max(0,1-(t-stop)*4),k=sm(t/10);street(t,scr,k);
  const ph=t*8;[360,560,760].forEach(q=>shadow(q));const R0=pp(act('R',t,{x:360,wk:wk*.9,ph,smile:1,look:t>stop?.4:0}),t),L=t<stop?1:0;
  const J0=pp(act('J',t,{x:760,wk:wk*.9,ph:ph+2,dir:t>stop?-1:1,lookY:t>9.4&&t<11.8?-.8:0}),t);
  const c=act('T',t,{x:560,wk:wk*1.35,ph:ph*1.25+1,tilt:-.7*L,wide:.6,brow:.7,lookY:t<3?1:0,bob:L*-6,f:[.35,.55],b:[-.45,.5],dir:1});const y=300;swarm(560,y,t,false,{s:.78,w:104});const T1=pp(c,t);swarm(560,y,t,true,{s:.78,w:104});return{T:top(T1),R:top(R0),J:top(J0)}},
 over(t){[1.75,4.83,7.9].forEach((a,i)=>word('quack',[820,860,830][i],120,58,.08*(i-1),a,a+.6,t,'#ffe14d'))}},
carpet:{grade:()=>[1,'#fff',0],cam:t=>shots(t,[[0,560,370,1.3,.02],[2.5,640,430,1.35,.06],[4.5,500,390,1.35,.02],[5.9,900,380,1.35,.02],[7.3,640,360,1.0,.012],[8.7,480,380,1.35,.02],[10.6,960,370,1.45,.02],[12.4,560,360,1.12,.02]]),
 draw(t){const h=sm((t-2.5)/2.6)*1.05,bl=sm((t-4.2)/4);flat(t,{h,blue:bl,sofa:960,sw:430,split:1,br:h,dry:1,sky:'#c98fa8'});const wd=t>10.7;
  const duckAt=(i,x,y)=>{chick(x,y,1,1,t,i)};if(t>7.2){const u=(t-7.2),X=-120+u*135;const y=q=>585-h*18*S(q*.011+4*1.3+t*1.9);duck(X+150,y(X+150),1,1,t);for(let i=0;i<5;i++)duckAt(i,X+50-i*52,y(X+50-i*52))}
  const R0=pp(act('R',t,{x:880,dir:-1,bob:46,f:[.3,.75],lookY:t>7.4&&t<8.8?.7:0,look:.3}),t),J0=pp(act('J',t,{x:1040,dir:-1,sit:wd?1:0,y:wd?-84:0,bob:wd?0:46,wide:t>7.4?1:.1,brow:t>7.4?.8:.1,f:wd?[.3,.5]:[.3,.75],b:wd?[-.2,.5]:[-.15,.96]}),t);
  const tip=t>3&&t<12.4?1:0,sw=t>12.4;const c=act('T',t,{x:470,y:tip*-16+(sw?28:0)+h*7*S(470*.011+6.5+t*1.9)*-1,wide:t>2.8?1:.3,brow:.8,lookY:W(t,2.7,8.6)?1:0,f:sw?[.8,.1+.3*S(t*6)]:tip?[.8,.25]:[.1,.96],b:sw?[-.8,.1+.3*S(t*6+PI)]:tip?[-.8,.25]:[-.15,.96],still:tip||sw,smile:sw,look:W(t,8.7,12)?.8:0});swarm(470,300,t,false,{s:.8});const T1=pp(c,t);swarm(470,300,t,true,{s:.8});
  carpet(t,h,bl,1);return{T:top(T1),R:top(R0),J:top(J0)}},
 over(t){word('slosh',930,560,96,-.06,3.0,3.9,t,'#8fe6f2')}},
bath:{grade:()=>[.95,'#f3d9a8',.12],cam:t=>shots(t,[[0,480,400,1.25,.02],[2.0,640,390,1.12,.015],[3.2,420,420,1.55,.03],[5.3,820,380,1.35,.02]]),
 draw(t){g.fillStyle='#d9a05f';g.fillRect(0,0,1280,520);for(let i=0;i<22;i++){g.fillStyle='#e0ad70';g.fillRect(i*64,0,32,500)}rr(-10,496,1300,20,0,'#f3e6d2');g.fillStyle='#7a5a86';g.fillRect(0,514,1280,220);for(let i=0;i<14;i++)path(()=>{g.moveTo(i*100-20,514);g.lineTo(i*130-200,720)},0,4,'#6a4c76');
  for(const[x,i]of[[560,0],[1130,1]]){rr(x-50,150,100,120,4,'#f3e6d2');rr(x-38,162,76,96,2,['#9fd0dc','#e8604a'][i],4);i?face(x,212,1.2,1,t):duck(x-6,238,.55,1,0)}
  at(330,628,0,1.55,()=>{g.translate(-330,-628);door(330,'#4f8f8a',0,'');});rr(290,318,80,40,8,'#fff',5);g.font='26px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle=ink;g.fillText('LOO',330,339);g.textAlign='left';
  g.globalAlpha=.45;poly([[250,622],[410,622],[430,640],[230,640]],'#fff3b0',0);g.globalAlpha=1;for(const q of[300,350])el(q+3*S(t*5),626,14,5,ink,0);
  shadow(760);shadow(960);const R0=pp(act('R',t,{x:760,dir:t>6.8?1:-1,look:.4,brow:t>7?.8:.3,f:[.3,.6]}),t),J0=pp(act('J',t,{x:960,dir:-1,brow:.4,f:[.42,.42],b:[-.02,.5]}),t);return{T:[380,330],R:top(R0),J:top(J0)}},
 over(t){word('plip',300,470,70,-.08,8.65,9.35,t,'#8fe6f2')}},
sofa:{grade:t=>[1,'#ffb37a',.1],cam:t=>{const s=shots(t,[[0,640,380,1.2,.015],[2.9,700,440,1.5,.03],[4.8,440,350,1.5,.01],[6.4,640,370,1.12,.01],[9.7,440,350,1.5,.03],[11.7,640,370,1.12,.008],[13.2,440,350,1.7,.05],[14.0,640,370,1.12,.01]]);return s},
 draw(t){flat(t,{sofa:640,sw:720,br:.5,h:.12,blue:.25,dry:1,sky:'#e8946a'});const j=jump(t,13.32),sc=t>13.3&&t<14.4;
  const e=W(t,4.0,4.8);const tO=l=>!sc;const R0=pp(act('R',t,{x:860,bob:46,y:j*1.1,f:[.35,.75],wide:sc?1:.05,look:sc?-.8:0,brow:sc?1:.3,noBlink:sc}),t);
  const T1=pp(act('T',t,{x:400,bob:46,f:t>3.2&&t<4.85?K(t,[[3.2,[.35,.75]],[3.6,[.85,.3]],[3.9,[.85,.3]],[4.2,[.5,.2]]]):[.3,.75],toMouth:t>3.9&&t<4.9?sm((t-3.9)/.4):0,wide:t>4.9?.9:.3,brow:t>4.9?.9:.4,look:W(t,4.9,13)?.9*(S(t*2)>-.3?1:-.2):.2,shut:1}),t,h=>{if(t>3.75&&t<4.6)berry(h[0]+4,h[1]-20,1,t)});
  const J0=pp(act('J',t,{x:630,dir:-1,bob:46,y:j,f:t>2.95&&t<4.0?K(t,[[2.95,[.3,.75]],[3.4,[.85,.4]],[3.75,[.85,.4]],[4,[.3,.75]]]):[.3,.75],wide:sc?1:0,brow:sc?.9:.1,look:sc?.8:0,noBlink:sc,blink:!sc&&t<9?0:0}),t,h=>{if(t<=3.75&&t>3.0)berry(h[0]-4,h[1]-20,1,t)});
  // bowl
  rr(560,640,330,22,6,'#8a4f35');for(let i=0;i<7;i++)berry(672+i*16+(i%2)*4,622-(i%3)*12,.8,t+i,(i-3)*.2);path(()=>{g.moveTo(646,614);g.quadraticCurveTo(656,656,690,658);g.lineTo(750,658);g.quadraticCurveTo(784,656,794,614);g.closePath()},'#f3e6d2');return{T:top(T1),R:top(R0),J:top(J0)}}},
arms:{grade:()=>[1,'#e08ab0',.08],cam:t=>shots(t,[[0,640,410,1.35,.02],[2.6,640,370,1.08,.01],[4.4,640,400,1.4,.02],[6.1,640,340,1.0,0]]),
 draw(t){flat(t,{sofa:640,sw:760,br:.8,h:.2,blue:.5,night:t>6,dry:1,sky:'#b06a98'});const R0=pp(act('R',t,{x:900,dir:-1,bob:46,y:-26,f:[.3,.75],lookY:0}),t),J0=pp(act('J',t,{x:370,bob:46,y:-26,f:[.3,.75],brow:.4}),t);shadow(640,120,650);
  const u=sm((t-.3)/2.2),w=.06*S(t*4),ar={f:[mix(.4,.55,u),mix(.7,-.8,u)+w],b:[mix(-.4,-.55,u),mix(.7,-.8,u)-w]},up=t>6.1,q=t-6.1;const T1=pp(act('T',t,{x:640,sit:1,...ar,still:1,wide:.4,blink:up?1:0,noBlink:up,smile:t>4.4,lookY:up?0:-.6,look:up?0:.6*S(t*1.6),brow:.7}),t);
  if(!up){swarm(640,360,t,true,{s:.75,w:190})}else{const y=-(q*q*150);path(()=>{for(const a of[-70,-24,24,70]){const y0=650+y*.55;g.moveTo(640+a,650+y);g.lineTo(640+a,Math.min(650,650+y+Math.min(190,-y*.8)))}},0,7,'#fff3b0');pp(act('T',t,{x:640,sit:1,y,...ar,still:1,wide:.8,smile:1,lookY:1,brow:.9,noBlink:1}),t);swarm(640,360+y,t,true,{s:.75,w:190})}return{T:top(T1),J:top(J0),R:top(R0)}},
 over(t){word('fwoop',250,400,100,-.1,6.3,7.3,t,'#ffe14d')}},
space:{grade:()=>[1,'#fff',0],cam:t=>{const s=shots(t,[[0,640,360,1.0,.01],[2.5,330,400,1.3,.02],[4.7,760,330,1.15,.02],[6.8,330,400,1.4,.02],[8.7,640,350,1.0,.012],[11.3,300,380,1.6,.05],[13.1,900,230,1.55,.02],[15.6,640,350,1.0,.012],[19.9,300,380,1.6,.02],[23.7,640,360,1,0]]);return s},
 draw(t){const m=line('D',t)?env(t):0,B=24.0;if(t<B){stars(t);const k=cl((t-2.8)/1.9);if(k>0)bigDuck(t,k,m,{});
   const x=250+14*S(t*.7),y=-150+18*S(t*1.1),rf=t>19,sd=t>21.6;const wy=430+y*.0;const go=t>21.6?(t-21.6):0;const wpos=i=>{const a=t*.5+i*TAU/4,R=t<4?mix(420,215,sm(t/3)):215;return[x+(R+go*go*160)*C(a),370+(110+go*go*90)*S(a)+18*S(t+i)]};
   const dr=f=>{for(let i=0;i<4;i++){const a=t*.5+i*TAU/4;if((S(a)>0)===f){const p=wpos(i),s=(1.0+.25*S(a))*Math.max(.0,1-go*.4);worry(p[0],p[1],s,i,t,{r:.25*S(t*.8+i),c:rf?'#ffe9a8':'#d7d3e3',calm:rf,look:C(a)>0?-3:3})}}};dr(false);
   const T1=pp(act('T',t,{x,y,sc:.72,rot:.12*S(t*.6),f:t>11.3&&t<13.4?[.7,-.7]:[.75,.2+.15*S(t*1.4)],b:t>11.3&&t<13.4?[-.7,-.7]:[-.75,.2+.15*C(t*1.4)],still:1,wide:t>19?.9:.6,brow:t>16&&t<19.9?1:.7,noBlink:W(t,16,20),smile:t>21,look:.7,lookY:-.4,sad:0}),t);dr(true);return{T:top(T1)}}
  const q=t-B,k=mix(.05,1,1-Math.pow(1-cl(q/1.5),3)),en=t>35;mandala(q+2,k,m,S(t*.9));const y=en?(t-35)**2*900:0;const X=230,yy=-90+14*S(t*1.3)+y;g.globalAlpha=1;
  const c=act('T',t,{x:X,y:yy,sc:.95,rot:.1*S(t*.8)+(en?(t-35)*2:0),wide:en?1:.7,brow:.9,smile:1,look:.7,lookY:-.2,f:[.75,-.1+.25*S(t*2)],b:[-.75,-.1+.25*C(t*2)],still:1,mouth:en?1:0});if(!en){g.globalAlpha=.9;const h=[X,yy+440];el(h[0],h[1],170,220,'#ffe9a8',0);g.globalAlpha=1;path(()=>g.ellipse(h[0],h[1],170,220,0,0,TAU),0,6)}const T1=pp(c,t);if(t>35.85){g.fillStyle=ink;g.fillRect(-20,-20,1320,760)}return{T:top(T1)}},
 over(t){word('THUD',640,360,220,-.06,35.95,36.7,t,'#ffe14d')}},
film:{grade:t=>t<2.95||W(t,6.95,8.6)?[1,'#fff',0]:[.6+.12*S(t*9)*S(t*3.1),'#5a6ad0',.5+.08*S(t*7)],cam:t=>shots(t,[[0,640,360,1,.02],[2.95,640,400,1.12,.01],[5.1,430,370,1.45,.02],[6.95,640,360,1.04,.02],[8.6,780,370,1.4,.03]]),
 draw(t){if(t<2.95||W(t,6.95,8.6)){g.fillStyle='#12101f';g.fillRect(0,0,1280,720);rr(110,40,1060,620,56,'#34344a',8);g.save();g.beginPath();g.roundRect(150,80,980,520,46);g.clip();for(let i=0;i<9;i++){g.fillStyle=['#7a2f6a','#a83a6a','#d9506a','#f0705a','#ff9a4a','#ffc25a','#ffe27a','#ffc25a','#ff9a4a'][i];g.fillRect(150,80+i*44,980,46)}el(640,400,130,130,'#fff3b0',0);for(let i=0;i<5;i++){g.fillStyle='#ffc25a';g.fillRect(500,420+i*22,280,6+i*2)}g.fillStyle='#4a2560';g.fillRect(150,470,980,140);
    const lp=t%1.2,b=6*A(S(t*5.2));for(const[x,d,c]of[[350,1,'#34d1a6'],[930,-1,'#ff8ad0']])at(x,520-b,.06*d*S(t*5.2),1,()=>{rr(-34,-60,68,100,20,c);rr(-30,-130,60,66,26,'#e9c39a');path(()=>{g.moveTo(-38,-60);g.quadraticCurveTo(-50,-150,0,-146);g.quadraticCurveTo(50,-150,38,-60);g.lineTo(24,-100);g.lineTo(-24,-100);g.closePath()},d>0?'#f2cf63':'#5b2f2a');rr(-24,-104,48,13,5,ink,0);path(()=>{g.moveTo(-9,-78);g.quadraticCurveTo(0,-70,9,-78)},0,4);limb([d*30,-40],[d*64,-50],[d*58,-98],14,c);el(d*58,-104,11,11,'#e9c39a')});
    at(640,190,-.02,1,()=>big('DUDE PLANET 2',104,'#ffe14d'));['PLAY','SCENES','LANGUAGE'].forEach((w,i)=>{const on=i===0;if(on)rr(530,304+i*56-26,220,52,12,'#ff4f8b',5);g.font='38px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle=on?'#fff':ink;g.fillText(w,640,306+i*56);g.textAlign='left'});g.globalAlpha=.08;for(let y=80;y<600;y+=8){g.fillStyle='#000';g.fillRect(150,y,980,3)}g.restore();g.globalAlpha=1;el(1090,632,7,7,'#ff3b4e',3);return{T:[420,900],R:[800,900]}}
  flat(t,{night:1,dry:1,sofa:640,sw:760,h:.05});const J0=pp(act('J',t,{x:890,dir:1,bob:46,noBlink:1,blink:1,tilt:1.1,f:[.3,.75]}),t),R0=pp(act('R',t,{x:660,dir:t<8?-1:1,bob:46,f:[.35,.75],wide:t>8.6?.8:.05,brow:t>8.6?.8:.1}),t),T1=pp(act('T',t,{x:420,bob:46,f:[.35,.72],wide:1,brow:.8,smile:1,noBlink:1}),t);path(()=>{g.moveTo(300,585);g.quadraticCurveTo(640,548,1000,585);g.lineTo(1040,730);g.lineTo(260,730);g.closePath()},'#e8604a');for(let i=0;i<6;i++)path(()=>{g.moveTo(330+i*120,576);g.lineTo(300+i*132,730)},0,6,'#ffc23d');return{T:top(T1),R:top(R0),J:top(J0)}},
 over(t){word('z z z',1080,150,54,.1,3.0,5.0,t,'#fff')}},
step:{grade:()=>[1,'#fff',0],cam:t=>shots(t,[[0,560,370,1.1,.012],[2.7,570,350,1.5,.02],[4.5,400,400,1.35,.02],[5.7,570,350,1.55,.02],[7.0,930,370,1.3,.03]]),
 draw(t){g.fillStyle='#8fd6ee';g.fillRect(0,0,1280,560);el(1100,90,50,50,'#ffe27a');for(let i=0;i<3;i++)at(720+i*230+t*6,110+(i%2)*60,0,.9,()=>path(()=>{g.moveTo(-70,20);g.bezierCurveTo(-96,-14,-44,-34,-26,-20);g.bezierCurveTo(-10,-54,44,-44,42,-14);g.bezierCurveTo(88,-20,84,24,58,20);g.closePath()},'#fff',5));for(let i=0;i<9;i++)tree(700+i*76,500,1.4+.4*h1(i,3),'#2f9a66');
  rr(-40,-20,640,570,0,'#7fbfe8');for(let j=0;j<14;j++)path(()=>{g.moveTo(-40,20+j*40);g.lineTo(598,20+j*40)},0,3,'#66a5cf');rr(110,150,170,150,6,'#fff');rr(124,164,142,122,2,'#c8f0ff',4);rr(350,180,170,370,6,'#fff');rr(366,196,138,354,3,'#ffcf33');el(480,390,8,8,'#fff',4);g.font='40px "Lilita One"';g.fillStyle=ink;g.textAlign='center';g.fillText('24',435,260);g.textAlign='left';
  g.fillStyle='#6cc25a';g.fillRect(0,546,1280,180);path(()=>{g.moveTo(0,546);g.lineTo(1280,546)},0,6);poly([[340,560],[660,560],[760,730],[260,730]],'#e6e0ee',5);rr(170,548,440,36,4,'#cfc9d6');rr(150,580,480,40,4,'#dcd6e4');
  // hedge
  path(()=>{g.moveTo(1010,640);for(let i=0;i<=9;i++)g.quadraticCurveTo(1000-10+(i%2)*6,640-i*44-22,1014+i*3,640-(i+1)*38);for(let i=0;i<5;i++)g.quadraticCurveTo(1064+i*56,232-14*S(i),1092+i*56,262);g.lineTo(1330,640);g.closePath()},'#2f9a55');for(let i=0;i<34;i++){const x=1040+h1(i,2)*230,y=300+h1(i,3)*310;path(()=>{g.moveTo(x-9,y);g.quadraticCurveTo(x,y-10,x+9,y)},0,4,'#58c46c')}for(let i=0;i<5;i++)el(1060+h1(i,8)*180,330+h1(i,9)*240,9,9,'#ff8ad0',4);
  shadow(260,100);shadow(606);shadow(900);const R0=pp(act('R',t,{x:250,bob:46,y:-18,f:[.42,.42],b:[-.2,.75],brow:t>4.4?.8:.3,look:.7,wide:t>4.4?.5:.1}),t,(h)=>{rr(h[0]-4,h[1]-32,34,34,5,'#f26b4e',5);path(()=>{const u=(t*.7)%1;g.moveTo(h[0]+12,h[1]-40-u*10);g.quadraticCurveTo(h[0]+24,h[1]-54-u*10,h[0]+12,h[1]-68-u*10)},0,4,'#fff')});
  const T1=pp(act('T',t,{x:606,dir:-1,smile:1,brow:.6,wide:.15}),t),J0=pp(act('J',t,{x:900,wide:1,brow:.9,noBlink:t<7,smile:1,look:.4+.3*S(t*2),f:[.65,.2+.05*S(t*3)]}),t);return{T:top(T1),R:top(R0),J:top(J0)}}},
path:{grade:()=>[1,'#fff',0],cam:t=>shots(t,[[0,640,360,1.04,.01],[1.9,560,360,1.35,.03],[4.9,640,370,1.0,.0],[8.1,890,410,1.33,.02],[11.3,640,380,1.2,.0],[12.8,640,360,1.12,-.05]]),
 draw(t){lakeBack(t,{sun:1});const mv=t<1.9?t*70:1.9*70,X=t<4.9?430+mv:563+(t-4.9)*56*(t>8&&t<12.6?0:1)-(t>12.6?0:0),x=t<4.9?X:t<8?563+(t-4.9)*56:t<12.7?737:737+(t-12.7)*150,wk=t<1.8||W(t,4.9,8)||t>12.7?1:0;
  const dx=t<5?1500:t<8.1?mix(1480,1070,sm((t-5)/3.1)):t<12.2?1070-(t-8.1)*4:1054-(t-12.2)*(t-12.2)*46-(t-12.2)*60,m=line('D',t)?env(t):0;for(let i=0;i<7;i++){const q=dx+128+i*52;chick(q,506,.95,-1,t,i);ripple(q,509,23,t+i)}duck(dx,512,1.35,-1,t,{m,look:3});ripple(dx,518,84,t);
  path(()=>{g.moveTo(-20,556);g.quadraticCurveTo(320,540,640,552);g.quadraticCurveTo(960,566,1300,548);g.lineTo(1300,740);g.lineTo(-20,740);g.closePath()},'#6cc25a');path(()=>{g.moveTo(-20,604);g.quadraticCurveTo(640,592,1300,604);g.lineTo(1300,664);g.quadraticCurveTo(640,654,-20,664);g.closePath()},'#f1d9a8',5);for(let i=0;i<14;i++){const q=h1(i,6)*1280,y=690+h1(i,7)*20;el(q,y,7,7,['#fff','#ffcf33','#ff8ad0'][i%3],4)}
  const ar=sm((t-1.0)/1.0);
  const T=act('T',t,{x,wk,ph:t*8,dir:W(t,2.2,4.9)?-1:1,wide:W(t,2,3.2)?.8:.2,brow:.6,smile:t>3.2,look:W(t,7.8,12.7)?.8:.3});shadow(x);
  for(let i=0;i<4;i++){const lx=x-112-i*88,ln=sm((t-3.7-i*.22)/.45);if(ar<=0)break;const fx=mix(-160-i*60,x-150-i*70+26*S(t*3+i*2),ar),fy=mix(140,300+46*S(t*4+i*1.7),ar);const w=wk&&t>4.8;if(ln>0)shadow(mix(fx,lx,ln),34*ln);worry(mix(fx,lx,ln),mix(fy,592,ln)-(w&&ln===1?5*A(S(t*13+i)):0),mix(.8,.92,ln),i,t,{fly:ln<.9,walk:ln>=.9,calm:ln>.5,c:col('#d7d3e3','#ffe9a8',ln),look:3})}
  const T1=pp(T,t);return{T:top(T1)}}},
end:{grade:()=>[1,'#fff',0],cam:()=>[640,360,1],draw(t){lakeBack(t+20,{sun:1});g.globalAlpha=.55;g.fillStyle='#12305e';g.fillRect(0,0,1280,720);g.globalAlpha=1;at(640,190,-.02+.008*S(t*3),1,()=>big('THERE IS NO WHY',116,'#ffcf33'));rr(170,300,940,214,30,'#1d1630',0);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='32px "Lilita One"';g.fillText('Based on "There is No Why" by Cosmic Muser,',640,340);g.fillText('a report on Erowid.',640,380);g.fillStyle='#ffe9a8';g.fillText('Names and dialogue invented. So is the duck\'s advice.',640,428);g.fillStyle='#b9c6ee';g.font='27px "Lilita One"';g.fillText('One person\'s good day. They don\'t all go like this.',640,480);g.textAlign='left';
  const X=t*150-60;duck(X+300,640,1,1,t);ripple(X+300,644,64,t);for(let i=0;i<7;i++){const x=X+205-i*50;chick(x,640,.9,1,t,i);ripple(x,643,22,t+i)}return{}}}
};
const berry=(x,y,s,t,r=0)=>at(x,y,r,s,()=>{path(()=>{g.moveTo(0,22);g.bezierCurveTo(-26,4,-22,-16,0,-14);g.bezierCurveTo(22,-16,26,4,0,22);g.closePath()},'#f0384e',5);poly([[-13,-13],[-5,-22],[0,-15],[6,-23],[13,-13],[0,-8]],'#58b86c',4);for(const[a,b]of[[-7,-1],[6,0],[0,9]])el(a,b,1.6,2.4,'#ffe9a8',0)});
let T0=0;SCENES.forEach(s=>{s.t0=T0;T0+=s.dur});
const card=(t,tx)=>{const k=Math.floor(t*10);g.fillStyle=ink;g.fillRect(0,0,1280,720);at(640,360,-.03+.012*S(k*9),1+.03*Math.exp(-t*8),()=>big(tx,124,'#ffcf33'))};
const frame=(id,t)=>{SC=SCENES.find(s=>s.id===id);const Z=cv.width/1280;g.globalAlpha=1;g.lineCap='round';g.lineJoin='round';g.textAlign='left';
  if(SC.card){g.setTransform(Z,0,0,Z,0,0);card(t,SC.card);return}
  const f=F[id],[cx,cy,z0]=f.cam(t),z=Math.max(1,z0),X=cl(cx,640/z,1280-640/z),Y=cl(cy,360/z,720-360/z);g.setTransform(Z*z,0,0,Z*z,Z*(640-X*z),Z*(360-Y*z));const H=f.draw(t),s=p=>[(p[0]-X)*z+640,(p[1]-Y)*z+360];
  g.setTransform(Z,0,0,Z,0,0);
  if(f.grade){const[a,c,k]=f.grade(t);if(a<1){g.globalCompositeOperation='saturation';g.globalAlpha=1-a;g.fillStyle='#808080';g.fillRect(0,0,1280,720)}if(k>0){g.globalCompositeOperation='multiply';g.globalAlpha=k;g.fillStyle=c;g.fillRect(0,0,1280,720)}g.globalCompositeOperation='source-over';g.globalAlpha=1}
  g.lineCap='round';if(f.over)f.over(t,s);
  const l=SC.lines.find(l=>t>=l[0]&&t<l[1]);if(l){if(l[2]==='D')caption(l,t);else if(H[l[2]])l[4]?think(l,s(H[l[2]]),t):bubble(l,s(H[l[2]]),t,/^SORRY/.test(l[3])?{size:80,fill:'#ffe14d',shake:1}:{})}
  const fk=a=>{g.globalAlpha=cl(a);g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1};if(id==='open'&&t<.35)fk(1-t/.35);if(id==='end'&&t>4)fk((t-4)/.45)};
