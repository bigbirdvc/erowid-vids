// Shared by the second batch of films: camera helpers, outfits, sets, and frame().
// A film's scenes.js sets CAST, F (scenes) and optionally VOX (who has the real voice).
let VOX='V';
let SHOT=[0,0,1e9];
const shots=(t,L)=>{let s=L[0],n=0;L.forEach((q,i)=>{if(t>=q[0]){s=q;n=i}});SHOT=[n,n?L[n][0]:0,L[n+1]?L[n+1][0]:1e9];return[s[1]+(s[5]||0)*(t-s[0]),s[2],s[3]+(s[4]||0)*(t-s[0])]};
const EXH={beanie:118,bun:122,afro:128,curls:110,bed:100,quiff:98,pony:92,dreads:92};
const pp=(c,t,h)=>{const r=person(c,t,h);r.id=c.id;return r};
const top=r=>{const o=CAST[r.id];return[r.cx+(r.hd[0]-r.cx)*r.Q,628+(r.hd[1]-(o.ex||EXH[o.cut]||94)-628)*r.Q+(r.yy||0)*r.Q]};
const P_=(id,t,o,h)=>{if(o.sh!==0)shadow(o.x,o.sit?92:64,632);return top(pp(act(id,t,o),t,h))};
const shadow=(x,w=70,y=632)=>{g.globalAlpha*=.25;el(x,y,w,10,ink,0);g.globalAlpha*=4};
const h1=(n,k=1)=>{const v=S(n*127.1*k+k*311.7)*43758.5453;return v-Math.floor(v)};
const col=(a,b,k)=>mixc(a,b,cl(k));
const env=t=>ENV?ENV[Math.max(0,Math.min(ENV.length-1,Math.round((SC.t0+t)*30)))]:0;
const vm=t=>line(VOX,t)?env(t):0;
const ctext=(tx,x,y,sz,c=ink,al='center')=>{g.font=sz+'px "Lilita One"';g.textAlign=al;g.textBaseline='middle';g.fillStyle=INK?ink:c;g.fillText(tx,x,y);g.textAlign='left'};
const boing=(t,a,d=.6)=>t>a&&t<a+d?Math.exp(-(t-a)*6)*S((t-a)*40):0;
const fill=(c,x=-60,y=-60,w=1400,h=840)=>{g.fillStyle=fc(c);g.fillRect(x,y,w,h)};
const alpha=(a,f)=>{const o=g.globalAlpha;g.globalAlpha=o*cl(a);f();g.globalAlpha=o};
const hx=(c)=>c; const wrap=(x,w,o=200)=>((x+o)%w+w)%w-o;
const starp=(x,y,r,c,rot=0,lw=4,n=5,q=.45)=>at(x,y,rot,1,()=>path(()=>{for(let i=0;i<n*2;i++){const a=i*PI/n-PI/2,R=i%2?r*q:r;g.lineTo(R*C(a),R*S(a))}g.closePath()},c,lw));
const blobp=(x,y,rx,ry,n,am,t,c,lw=6)=>path(()=>{for(let i=0;i<=48;i++){const a=i/48*TAU,k=1+am*S(a*n+t);g.lineTo(x+rx*k*C(a),y+ry*k*S(a))}g.closePath()},c,lw);
const rays=(x,y,n,c,t,w=.5)=>{for(let i=0;i<n;i++){const a=i*TAU/n+t,b=TAU/n*w;poly([[x,y],[x+1500*C(a),y+1500*S(a)],[x+1500*C(a+b),y+1500*S(a+b)]],c,0)}};
const rainbow=(x,y,R,w,cs=RB,lw=0)=>cs.forEach((c,i)=>path(()=>{g.arc(x,y,R-i*w,PI,TAU)},0,w+1,c));
const say=(l,h,t,o)=>bubble(l,h,t,o);
/* ---------- outfits: CAST.x.deco ---------- */
const DECO={
 tee:(ch,txt,c2=ink)=>q=>{path(()=>{g.moveTo(q.x-20,q.y-3);g.quadraticCurveTo(q.x+q.d*2,q.y+20,q.x+20,q.y-3)},q.o.skin,5);if(txt)ctext(txt,q.x+q.d*4,q.y+66,ch,c2)},
 stripes:(c,c2)=>q=>{g.save();g.beginPath();q.body();g.clip();g.fillStyle=c;for(let i=0;i<4;i++)g.fillRect(q.x-90,q.y+26+i*32,180,15);g.restore();path(()=>{g.moveTo(q.x-20,q.y-3);g.quadraticCurveTo(q.x+q.d*2,q.y+20,q.x+20,q.y-3)},q.o.skin,5)},
 hoodie:(c,c2='#f3e6d2')=>q=>{const{x,y,h}=q;rr(x-40,y-12,80,28,14,c,5);path(()=>{g.moveTo(x-26,h-8);g.lineTo(x-34,h-44);g.lineTo(x+34,h-44);g.lineTo(x+26,h-8);g.closePath()},c,5);path(()=>{for(const p of[-10,12]){g.moveTo(x+p,y+14);g.lineTo(x+p+2*S(q.t*3),y+44)}},0,5,c2)},
 aloha:(c,c2)=>q=>{const{x,y,d,e}=q;poly([[x-24,y-6],[x+d*2,y+34],[x+24,y-6]],q.o.skin,5);path(()=>{g.moveTo(x+d*2,y+34);g.lineTo(x+d*2,e)},0,5);for(const[a,b]of[[-30,42],[28,56],[-26,96],[26,108]]){for(let i=0;i<5;i++)el(x+a+8*C(i*TAU/5),y+b+8*S(i*TAU/5),6,6,c,0);el(x+a,y+b,4,4,c2,0)}},
 tie:(shirt,tie)=>q=>{const{x,y,d,e}=q;poly([[x-24,y-6],[x+d*2,y+46],[x+24,y-6]],shirt,5);poly([[x+d*2-7,y+4],[x+d*2+7,y+4],[x+d*2+11,y+56],[x+d*2,y+70],[x+d*2-11,y+56]],tie,4);path(()=>{g.moveTo(x+d*2,y+70);g.lineTo(x+d*2,e)},0,5)},
 dung:(c)=>q=>{const{x,y,h}=q;rr(x-34,y+40,68,h-y-34,8,c,5);for(const s of[-1,1]){limb([x+s*26,y+4],[x+s*27,y+22],[x+s*24,y+44],8,c);el(x+s*24,y+48,5,5,'#ffd35c',3)}rr(x-16,y+62,32,26,5,0,4)},
 vneck:(c)=>q=>{const{x,y,d}=q;poly([[x-24,y-6],[x+d*2,y+30],[x+24,y-6]],c,5)},
 open:(under,edge)=>q=>{const{x,y,d,e}=q;path(()=>{g.moveTo(x-20,y-2);g.quadraticCurveTo(x-12,y+70,x-16,e);g.lineTo(x+16,e);g.quadraticCurveTo(x+12,y+70,x+20,y-2);g.closePath()},under,5)},
 star:(c)=>q=>{path(()=>{g.moveTo(q.x-20,q.y-3);g.quadraticCurveTo(q.x+q.d*2,q.y+20,q.x+20,q.y-3)},q.o.skin,5);starp(q.x+q.d*3,q.y+66,27,c,0,5)},
 bare:()=>q=>{path(()=>{g.moveTo(q.x-22,q.y+44);g.quadraticCurveTo(q.x-10,q.y+52,q.x-2,q.y+44);g.moveTo(q.x+22,q.y+44);g.quadraticCurveTo(q.x+10,q.y+52,q.x+2,q.y+44)},0,4,'rgba(29,22,48,.55)');el(q.x+q.d*3,q.y+98,3,4,ink,0)}};
/* ---------- props ---------- */
const cloud=(x,y,s,c='#fff',lw=5)=>at(x,y,0,s,()=>path(()=>{g.moveTo(-80,20);g.bezierCurveTo(-110,20,-108,-22,-70,-20);g.bezierCurveTo(-66,-58,-14,-62,2,-34);g.bezierCurveTo(26,-56,72,-40,66,-10);g.bezierCurveTo(104,-14,104,20,76,20);g.closePath()},c,lw));
const sunny=(x,y,r,t,c='#ffe14d',f=0)=>{path(()=>{for(let i=0;i<12;i++){const a=i*TAU/12+t*.15;g.moveTo(x+(r+14)*C(a),y+(r+14)*S(a));g.lineTo(x+(r+30)*C(a),y+(r+30)*S(a))}},0,8,c);el(x,y,r,r,c);if(f){for(const s of[-1,1])el(x+s*r*.32,y-r*.08,5,7,ink,0);path(()=>{g.moveTo(x-r*.3,y+r*.25);g.quadraticCurveTo(x,y+r*.55,x+r*.3,y+r*.25)},0,5)}};
const tree=(x,y,s,c='#4fae62',c2='#3f9a56',t=0,br=0)=>at(x,y,0,s,()=>{path(()=>{g.moveTo(-18,0);g.quadraticCurveTo(-8,-80,-14,-150);g.lineTo(14,-150);g.quadraticCurveTo(8,-80,22,0);g.closePath()},'#8a5a3c');blobp(0,-220,104*(1+br*.06*S(t*2)),96*(1+br*.08*S(t*2+1)),7,.05,t*br,c);if(br>0)for(let i=0;i<4;i++)blobp(0,-220,(84-i*20)*(1+br*.06*S(t*2+i)),(76-i*19)*(1+br*.08*S(t*2+i)),7,.05,t*br+i,0,4);else path(()=>{g.moveTo(-50,-210);g.quadraticCurveTo(-34,-190,-16,-206);g.moveTo(20,-250);g.quadraticCurveTo(36,-232,54,-250);g.moveTo(10,-180);g.quadraticCurveTo(28,-160,46,-178)},0,5,c2)});
const pine=(x,y,s,c='#2f8a66')=>at(x,y,0,s,()=>{rr(-9,-40,18,42,2,'#7a4a34',5);for(let i=0;i<3;i++)poly([[-70+i*14,-34-i*58],[70-i*14,-34-i*58],[0,-150-i*52]],c)});
const bush=(x,y,s,c='#4fae62')=>at(x,y,0,s,()=>path(()=>{g.moveTo(-80,0);g.bezierCurveTo(-110,-50,-60,-80,-40,-56);g.bezierCurveTo(-30,-100,40,-100,42,-58);g.bezierCurveTo(76,-80,108,-40,80,0);g.closePath()},c));
const tufts=(n,y0,y1,c,scr=0,sd=1)=>path(()=>{for(let i=0;i<n;i++){const x=wrap(h1(i,sd)*1400-scr,1400,60),y=mix(y0,y1,h1(i,sd+1));g.moveTo(x,y);g.lineTo(x+4,y-14);g.moveTo(x+8,y);g.lineTo(x+16,y-12)}},0,4,c);
const flowers=(n,y0,y1,t,scr=0,sd=3)=>{for(let i=0;i<n;i++){const x=wrap(h1(i,sd)*1400-scr,1400,60),y=mix(y0,y1,h1(i,sd+1));path(()=>{g.moveTo(x,y);g.lineTo(x+2*S(t+i),y-22)},0,4,'#2f7a4a');for(let k=0;k<5;k++)el(x+2*S(t+i)+6*C(k*TAU/5+t*.3),y-26+6*S(k*TAU/5+t*.3),4.5,4.5,['#ff8ad0','#fff','#ffcf33','#c9b0ff'][i%4],0);el(x+2*S(t+i),y-26,3.5,3.5,'#ff7a3d',0)}};
const stars=(t,n=90,y1=460,c='#fff')=>{for(let i=0;i<n;i++)alpha(.45+.55*A(S(t*1.3+i*2.1)),()=>el(h1(i,5)*1320-20,h1(i,6)*y1,1.6+h1(i,7)*2.2,1.6+h1(i,7)*2.2,c,0))};
const hills=(y,am,c,sd,scr=0,lw=6)=>path(()=>{g.moveTo(-40,780);for(let x=-40;x<=1320;x+=20){const u=x+scr;g.lineTo(x,y+am*S(u*.006+sd)+am*.5*S(u*.013+sd*2))}g.lineTo(1320,780);g.closePath()},c,lw);
const floorP=(y,c,c2,t=0,br=0)=>{fill(c,-60,y,1400,800);path(()=>{for(let i=0;i<5;i++){g.moveTo(-60,y+36+i*44);for(let x=-60;x<1340;x+=40)g.lineTo(x,y+36+i*44+br*9*S(x*.012+t*3+i))}},0,4,c2);path(()=>{g.moveTo(-60,y);g.lineTo(1340,y)},0,6)};
const wall=(c,c2,t=0,br=0,y=500,w=80)=>{fill(c,-60,-60,1400,y+60);g.fillStyle=INK?'#ece9f2':c2;for(let i=-1;i<18;i++){const x=i*w;g.beginPath();for(let v=-60;v<=y;v+=40)g.lineTo(x+br*18*S(v*.012+t*2.4+i*.4),v);for(let v=y;v>=-60;v-=40)g.lineTo(x+w/2+br*18*S(v*.012+t*2.4+i*.4+.6),v);g.fill()}};
const skirting=(y,c='#f3e6d2')=>rr(-60,y-14,1400,20,0,c);
const windowP=(x,y,w,h,day,t=0,o={})=>{rr(x-14,y-14,w+28,h+28,6,'#f3e6d2');rr(x,y,w,h,2,day===2?'#ffb27a':day?'#9fdcf2':'#1c2350',4);g.save();g.beginPath();g.rect(x+2,y+2,w-4,h-4);g.clip();if(day){cloud(x+w*.3+6*S(t*.3),y+h*.35,.45,'#fff',4);if(o.tree)tree(x+w*.72,y+h+70,.72,'#4fae62','#3f9a56',t,o.tree===2?1:0)}else{el(x+w*.7,y+h*.3,18,18,'#ffe9a8',0);for(let i=0;i<9;i++)el(x+h1(i)*w,y+h1(i,2)*h,2.2,2.2,'#fff',0)}g.restore();path(()=>{g.moveTo(x+w/2,y);g.lineTo(x+w/2,y+h);g.moveTo(x,y+h/2);g.lineTo(x+w,y+h/2)},0,7,'#f3e6d2')};
const sofaB=(x,w,c,c2)=>{rr(x-w/2,410,w,150,28,c);for(let i=0;i<2;i++)rr(x-w/2+26+i*(w-52)/2,430,(w-60)/2,96,18,c2,5)};
const sofaF=(x,w,c,c2)=>{for(const s of[-1,1])rr(x+s*(w/2+4)-34,462,68,156,26,c2);};
const sofaS=(x,w,c,c2)=>{rr(x-w/2+10,520,w-20,92,18,c);path(()=>{g.moveTo(x,524);g.lineTo(x,566)},0,5);for(const q of[-w/2+30,w/2-46])rr(x+q,606,18,22,2,'#5b2f2a',4)};
const table=(x,y,w=180,c='#8a4f35')=>{for(const q of[-w/2+18,w/2-32])rr(x+q,y+12,14,Math.max(20,632-y-12),2,c,4);rr(x-w/2,y,w,20,6,c)};
const plantP=(x,y,s,t,o={})=>at(x,y,0,s,()=>{for(let i=0;i<9;i++){const a=-PI/2+(i-4)*.33+.05*S(t*1.6+i),L=o.L||120,ex=L*C(a),ey=L*S(a)+A(i-4)*12;path(()=>{g.moveTo(0,-40);g.quadraticCurveTo(ex*.5,-50+ey*.95,ex,-40+ey*.7)},0,12);path(()=>{g.moveTo(0,-40);g.quadraticCurveTo(ex*.5,-50+ey*.95,ex,-40+ey*.7)},0,5,o.c||'#4fae62');for(let k=1;k<6;k++){const u=k/6,bx=2*u*(1-u)*ex*.5+u*u*ex,by=-40*(1-u)*(1-u)+2*u*(1-u)*(-50+ey*.95)+u*u*(-40+ey*.7);el(bx,by+7,5.5*(1.2-u*.5),11*(1.2-u*.5),o.c||'#4fae62',3,a+PI/2)}}poly([[-38,-46],[38,-46],[28,14],[-28,14]],o.pot||'#e8604a');rr(-44,-56,88,18,5,o.pot||'#e8604a')});
const eyesP=(x,y,s,o={})=>{for(const q of[-1,1]){const X=x+q*20*s;el(X,y,15*s,(o.shut?2:17)*s,'#fff',4.5);if(!o.shut){el(X+(o.look||0)*5*s,y+(o.lookY||0)*6*s,5.5*s,6.5*s,ink,0);if(o.lid){g.save();g.beginPath();g.ellipse(X,y,15*s,17*s,0,0,TAU);g.clip();g.fillStyle=o.lidc||'#7fae8a';g.fillRect(X-20*s,y-22*s,40*s,22*s*o.lid);path(()=>{g.moveTo(X-20*s,y-22*s+22*s*o.lid);g.lineTo(X+20*s,y-22*s+22*s*o.lid)},0,4);g.restore()}}}};
const mouthP=(x,y,m,s=1,smile=1)=>m>.08?el(x,y,(8+m*7)*s,(3+m*11)*s,'#6d1f3b',4.5):path(()=>{g.moveTo(x-12*s,y-1);g.quadraticCurveTo(x,y+7*s*smile,x+12*s,y-1)},0,5);
// lying back; hip at (X,Y), feet to the right
const lie=(id,X,Y,s,r,t,o={},h,under)=>{let R0;at(X,Y,r,s,()=>{if(under)under();g.save();g.translate(-657,-505);R0=pp(act(id,t,{x:600,y:-70,rot:-.5,lounge:1,bob:107.5,f:[.5,.7],b:[-.3,.8],...o}),t,h);g.restore()});const q=[-86,-262];return[X+s*(q[0]*C(r)-q[1]*S(r)),Y+s*(q[0]*S(r)+q[1]*C(r))]};
const tab=(x,y,s=1,c='#ff4f8b')=>at(x,y,.1,s,()=>{rr(-12,-12,24,24,3,'#fff',4);el(0,0,6,6,c,0)});
const mug=(x,y,c='#ffcf33')=>{path(()=>g.ellipse(x+18,y-20,11,12,0,0,TAU),0,6);rr(x-24,y-42,40,44,6,c,5)};
const telly=(x,y,s,f,on=1)=>at(x,y,0,s,()=>{path(()=>{g.moveTo(-30,-200);g.lineTo(-66,-256);g.moveTo(0,-200);g.lineTo(44,-256)},0,7);rr(-150,-206,300,206,20,'#7a5236');rr(-134,-190,226,172,20,on?'#fff':'#231d38',5);if(on){g.save();g.beginPath();g.roundRect(-131,-187,220,166,18);g.clip();g.translate(-21,-104);f();g.restore()}for(const q of[-160,-124])el(120,q,11,11,'#ffcf33',4);path(()=>{for(let i=0;i<4;i++){g.moveTo(106,-90+i*14);g.lineTo(134,-90+i*14)}},0,4)});
const endcard=(t,o)=>{const x=o.x||470;at(x,150,-.02+.008*S(t*3),1,()=>{const L=o.title;L.forEach((s,i)=>{g.save();g.translate(0,(i-(L.length-1)/2)*(o.sz||100)*1.0);big(s,o.sz||100,o.c||'#ffcf33');g.restore()})});g.textAlign='center';g.textBaseline='middle';const l=(a,y,sz,c)=>a.forEach((s,i)=>{g.font=sz+'px "Lilita One"';g.fillStyle=c;g.fillText(s,x,y+i*(sz+11))});l(o.by,o.y||310,31,o.c1||'#fff');l([o.made||'Names and dialogue are invented.'],(o.y||310)+114,31,o.c2||'#ffe9a8');l(o.note,(o.y||310)+184,27,o.c3||'#b9c6ee');g.textAlign='left'};
/* ---------- filming ---------- */
let T0=0;SCENES.forEach(s=>{s.t0=T0;T0+=s.dur});
let CARDC='#ffcf33',CARDB=ink;
const card=(t,tx)=>{if(window.CARD)return window.CARD(t,tx);const k=Math.floor(t*10);fill(CARDB);at(640,360,-.03+.012*S(k*9),(1+.03*Math.exp(-t*8))*Math.min(1,17/tx.length),()=>big(tx,124,CARDC))};
// lowers the camera for a whole shot when a bubble in it would cover the speaker's face
// every drawing starts from the cast as first defined, so nothing a scene changes can leak into another
let CAST0=null,RESET=null;const fresh=()=>{if(!CAST0)CAST0=Object.fromEntries(Object.entries(CAST).map(([k,v])=>[k,{...v}]));for(const k in CAST)delete CAST[k];for(const k in CAST0)CAST[k]={...CAST0[k]};INK=0;if(RESET)RESET();g.globalAlpha=1};
const NEED={};const lift=(id,f,Z)=>{SHOT=[0,0,1e9];f.cam(LT);const[n,s0,s1]=SHOT,k=id+n;if(k in NEED)return NEED[k];let d=0;for(const l of SC.lines){if(l[2]===VOX||l[1]<=s0+.1||l[0]>=s1-.1)continue;const q=Math.min(s1-.05,Math.max((l[0]+l[1])/2,s0+.05)),[cx,cy,z0]=f.cam(q),z=Math.max(1,z0),X=cl(cx,640/z,1280-640/z),Y=cl(cy,360/z,720-360/z);g.setTransform(Z*z,0,0,Z*z,Z*(640-X*z),Z*(360-Y*z));fresh();const H=(f.draw(q)||{})[l[2]];if(H)d=Math.max(d,((l[3].length>24&&l[4]!=='loud'?172:l[4]?146:124)-((H[1]-Y)*z+360))/z)}return NEED[k]=d};let LT=0;
const frame=(id,t)=>{LT=t;SC=SCENES.find(s=>s.id===id);const Z=cv.width/1280;g.globalAlpha=1;g.globalCompositeOperation='source-over';g.lineCap='round';g.lineJoin='round';g.textAlign='left';
  if(SC.card){g.setTransform(Z,0,0,Z,0,0);card(t,SC.card);return}
  const f=F[id],[cx,cy,z0]=f.cam?f.cam(t):[640,360,1],z=Math.max(1,z0),X=cl(cx,640/z,1280-640/z),Y=cl(cl(cy,360/z,720-360/z)-(f.cam?lift(id,f,Z):0),360/z,720-360/z);g.setTransform(Z*z,0,0,Z*z,Z*(640-X*z),Z*(360-Y*z));fresh();const H=f.draw(t)||{},s=p=>[(p[0]-X)*z+640,(p[1]-Y)*z+360];
  g.setTransform(Z,0,0,Z,0,0);g.globalAlpha=1;
  if(f.grade){const[a,c,k]=f.grade(t);if(a<1){g.globalCompositeOperation='saturation';g.globalAlpha=1-a;g.fillStyle='#808080';g.fillRect(0,0,1280,720)}if(k>0){g.globalCompositeOperation='multiply';g.globalAlpha=k;g.fillStyle=c;g.fillRect(0,0,1280,720)}g.globalCompositeOperation='source-over';g.globalAlpha=1}
  g.lineCap='round';if(f.over)f.over(t,s);
  const l=!window.NOBUB&&SC.lines.find(l=>t>=l[0]&&t<l[1]);if(l){if(l[2]===VOX)caption(l,t);else if(H[l[2]])l[4]===1?think(l,s(H[l[2]]),t):bubble(l,s(H[l[2]]),t,l[4]==='loud'?{size:60,fill:'#ffe14d',shake:1}:{});else if(!window.warned)console.log(window.warned='NO HEAD '+id+' '+l[3])}
  const fk=a=>{g.globalAlpha=cl(a);g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1};if(id===SCENES[0].id&&t<.35)fk(1-t/.35);if(id==='end'&&t>SC.dur-.8)fk((t-SC.dur+.8)/.45)};
// times from the script: a(i) start of line i, z(i) its end, m('name') a named moment; on(i) while line i shows
const a_=i=>SC.lines[i][0],z_=i=>SC.lines[i][1],m_=k=>SC.m[k],on_=(t,i,j=i)=>t>=a_(i)-.15&&t<z_(j)+.1;
