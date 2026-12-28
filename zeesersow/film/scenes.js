// Each scene: cam(t)->[cx,cy,zoom], draw(t)->{who:[headX,headTopY]}, over(t,screen)
const shots=(t,L)=>{let s=L[0];for(const q of L)if(t>=q[0])s=q;return[s[1]+(s[5]||0)*(t-s[0]),s[2],s[3]+(s[4]||0)*(t-s[0])]};
const top=r=>[r.hd[0],r.hd[1]-88];
const shadow=x=>{g.globalAlpha=.25;el(x,632,70,10,ink,0);g.globalAlpha=1};
const F={
four:{cam:t=>shots(t,[[0,640,360,1,.02],[4.2,820,300,1.6,.05],[5.4,465,300,1.6,.04],[7.0,650,335,1.22,.03],[8.8,462,300,1.5,.03],[10.4,640,330,1.12,.015],[13.8,820,300,1.6,.04],[15.7,640,335,1.1],[16.35,215,200,2.4]]),
 draw(t){dorm(t,{sun:t>15.9?(W(t,16.75,16.95)?2:1):0});shadow(K(t,[[0,-90],[2.2,430]]));shadow(850);
  const I=act('I',t,{dir:-1,x:850,brow:.3,f:K(t,[[4.1,[.25,.85]],[4.4,[.95,.42]],[9.2,[.95,.42]],[9.6,[.25,.85]]]),b:K(t,[[0,[-.42,.55]],[7,[-.42,.55]],[7.3,[-.8,-.05]],[8.5,[-.8,-.05]],[8.9,[-.42,.55]],[14,[-.42,.55]],[14.3,[-.75,.1]],[15.2,[-.75,.1]],[15.5,[-.42,.55]]]),up:bell(t,7.1,8.4)*.8,still:t<9.5});
  const L=act('L',t,{x:K(t,[[0,-90],[2.2,430]]),wk:K(t,[[1.9,1],[2.3,0]]),ph:t*8.5,wide:K(t,[[9.3,0],[9.8,1],[11.6,1],[12,.3]]),brow:K(t,[[9.4,.2],[9.9,1],[11.7,1],[12,.4]]),up:bell(t,5.6,6.6),still:t>5&&t<10,look:t>15.9?-1.4:bell(t,10.6,11.1,.1)-bell(t,11.2,11.6,.1)*2,
   f:K(t,[[5.4,[.12,.95]],[5.7,[.75,.25]],[6.7,[.75,.25]],[7,[.12,.95]],[8.8,[.15,.95]],[9.2,[1.02,.42]],[10.1,[.6,.2]],[10.5,[.12,.95]]]),b:K(t,[[5.4,[-.15,.96]],[5.7,[-.75,.3]],[6.7,[-.75,.3]],[7,[-.15,.96]]]),toMouth:K(t,[[9.2,0],[9.5,1],[9.85,1],[10.2,0]])});
  const ri=person(I,t,W(t,4.2,9.2)&&'tabs');hookah(t);const rl=person(L,t,W(t,9.2,9.55)&&'held');return{L:top(rl),I:top(ri)}},
 over(t,s){for(let n=1;n<6;n++){const q=n*PI/8.5;word('tap',s([-90+520*sm(q/2.2)+(n%2?46:-30),0])[0],575+(n%2)*26,48,n%2?.15:-.15,q,q+.34,t,'#ffe14d')}word('GULP!',905,235,120,-.12,9.55,10.3,t,'#34d1a6');word('blink',700,120,64,.1,16.75,17.2,t,'#ffe14d')}},
title:{cam:()=>[640,360,1],draw(t){rings(t+2,RB,640,360,2);[...'ZEESERSOW'].forEach((c,i)=>{const p=t-.08-i*.09;if(p<0)return;const k=1+.6*Math.exp(-p*12)*Math.cos(p*28);at(150+i*122+(i>6?6:0),330+S(t*5+i)*10,S(i*2.3)*.12+S(t*4+i)*.04,k,()=>big(c,180,RB[(i+2)%6]))});if(t>1.2)at(640,560,0,Math.min(1,(t-1.2)*8),()=>big('how much is normal?',54,'#fff'));return{}}},
nothing:{cam:t=>shots(t,[[0,640,360,1,.015],[4.7,300,320,1.5,.05],[6.2,440,310,1.45,.03],[8.3,700,340,1.2,.03],[11.5,640,350,1.05],[12.0,640,345,1.12,.02],[14.8,830,300,1.6,.04],[16.5,560,470,1.6,.02],[18.3,440,330,1.35,.03]]),
 draw(t){const br=K(t,[[0,.15],[2,.5],[8,.8],[11.5,.5],[21,1]]),brk=sm((t-10.95)/.5);dorm(t,{br,sun:W(t%3.1,1.5,1.62)?2:1,sway:br*.08*S(t*3)});[430,850,240].forEach(shadow);
  const stare=bell(t,11.5,12.9,.1);
  const p=person(act('P',t,{x:240,brow:.4,wide:stare,look:t>4.5&&t<6.4?-1:t>11.4?.8:0,lookY:t>11.4&&t<13?1:0}),t);
  const i=person(act('I',t,{dir:-1,x:850,wide:stare*.9,still:1,f:K(t,[[8.4,[.25,.85]],[8.8,[.5,-.1]],[10.5,[.7,-.2]],[10.95,[1.05,.35]],[11.3,[.9,.6]],[12.8,[.25,.85]]]),b:K(t,[[8.4,[-.42,.55]],[8.8,[-.85,-.1]],[10.9,[-.85,-.1]],[11.4,[-.42,.55]],[14.9,[-.42,.55]],[15.1,[-.3,.7]]]),brow:t>14.8?.9:.3}),t);
  hookah(t,{gone:t>11.45,fall:brk});
  const l=person(act('L',t,{x:430,k:0,wide:stare*.8+.15,look:t>4.7&&t<6.3?-1.4:0,lookY:W(t,11.4,13)||W(t,16.5,18.4)?1:0,brow:.3}),t);
  if(t>11.45){const r=rng(5);for(let n=0;n<9;n++){const a=r()*TAU,q=sm((t-11.45)/.3),R=30+r()*70;if(n===0)continue;at(560+q*R*C(a),648+q*R*.3*S(a)-60*q*(1-q),a+q*3,1,()=>poly([[-12,8],[2,-14],[13,7]],n%3?'#3f7bff':'#ffd35c',5))}
   const u=K(t,[[16.6,0],[17.2,1],[19.6,1],[20.2,0]]);if(u>0){const hy=655-u*120,hx=560+S(t*5)*5;g.save();g.beginPath();g.rect(0,0,1280,655);g.clip();limb([560,700],[552+S(t*4)*8,620],[hx,hy],30,'#d98f4e');if(t<18.4){at(hx,hy-14,.05*S(t*6),1,()=>poly([[-24,-24],[24,-24],[14,-2],[-14,-2]],'#f26b4e'));for(let n=0;n<4;n++)limb([hx-15+n*10,hy],[hx-16+n*11,hy-8],[hx-17+n*11,hy-16],7,'#d98f4e')}else limb([hx+2,hy],[hx+2,hy-22],[hx,hy-40],10,'#d98f4e');rr(hx-22,hy-14,44,36,14,'#d98f4e');path(()=>{for(let n=0;n<3;n++){g.moveTo(hx-20,hy-4+n*9);g.lineTo(hx+4,hy-4+n*9)}},0,3);g.restore();el(560,655,44,8,'#bd7638',5)}}
  return{L:top(l),I:top(i),P:top(p)}},
 over(t){word('CRASH!',640,470,170,-.08,11.45,12.1,t,'#ff4f8b')}},
chess:{cam:t=>t<19.2?shots(t,[[0,800,340,1.35,.02],[5.0,560,350,1.12,.02],[8.0,800,340,1.35,.03],[10.2,560,350,1.12,.02],[14.0,650,280,1.9,.14],[16.0,280,300,1.6,.04],[17.8,740,330,1.3,.02]]):[640,360,1+.5*sm((t-19.2)/1.3)],
 draw(t){const fl=t>19.2;g.fillStyle='#2a1a55';g.fillRect(0,0,1280,720);g.fillStyle='#35226b';for(let x=0;x<1280;x+=80){g.beginPath();for(let y=0;y<=500;y+=25)g.lineTo(x+10*S(y*.012+t*1.4),y);for(let y=500;y>=0;y-=25)g.lineTo(x+40+10*S(y*.012+t*1.4+1),y);g.fill()}
  if(fl)rings(t*2,RB,640,360,2);
  for(let i=0;i<4;i++)at(150+i*330,190+18*S(t*1.3+i*2),.14*S(t+i),.42,()=>{g.translate(0,-490);door(0,RB[(i*2+1)%6],.3*(1+S(t*2+i))/2,'','#ffe14d')});
  if(!fl)checker(t,{a:'#c9a8ff',b:'#4a2a8c',sp:.15,w:16});
  const kx=t<2.2?640:t<2.8?mix(640,970,sm((t-2.2)/.6)):t<8?970:t<8.5?mix(970,640,sm((t-8)/.5)):640,slide=W(t,2.2,2.8)||W(t,8,8.5),kd=(t<2.4||t>8.3)?1:-1,flip=sm((t-18.1)/.7),drop=fl?(t-19.2)*(t-19.2)*500:0;
  const kn=act('K',t,{dir:kd,x:kx,noBlink:1,wk:slide?1:0,ph:t*26,glow:W(t,14.1,16),tilt:W(t,14,16)?.9:.3*S(t*2),still:t<2||W(t,17.6,19.3),y:0,f:t<2?K(t,[[.2,[.4,.5]],[.7,[.95,.32]],[1.1,[.95,.42]],[1.6,[.3,.7]]]):W(t,3,4.8)?[.25,-.25]:t>17.7?K(t,[[17.7,[.6,.6]],[18.05,[.8,.65]],[18.4,[.6,-.7]]]):[.25,.8],b:W(t,8.6,10)?[-.7,-.2]:[-.3,.6]});
  g.save();g.translate(0,-drop*.2);const rk=bones(kn,t);g.restore();
  g.save();if(flip>0){g.translate(805-flip*120,500-flip*380+flip*flip*140);g.rotate(-flip*4);g.translate(-805,-500)}rr(710,500,190,18,6,'#8a4f35');for(let i=0;i<8;i++){g.fillStyle=i%2?'#f8f1ff':ink;g.fillRect(715+i*22.5,490,22.5,10)}rr(715,488,180,12,2,0,4);if(!flip)[['rook',735,'#f8f1ff'],['pawn',765,'#f8f1ff'],['king',t<1?795:t<1.05?795:812,'#f8f1ff'],['pawn',845,'#ff4f8b'],['rook',875,'#ff4f8b']].forEach(q=>piece(q[1],488,q[0],q[2]));g.restore();
  if(flip>0){['rook','pawn','king','pawn','rook','pawn'].forEach((q,i)=>{const p=t-18.1;piece(740+i*26+(i-2.5)*170*p,488-(520+i*40)*p+620*p*p,q,i%2?'#ff4f8b':'#f8f1ff',p*(6+i),1.1)})}
  if(!fl||drop<500){limb([740,520],[736,570],[730,640],10,'#8a4f35');limb([870,520],[874,570],[880,640],10,'#8a4f35')}
  const f=sm((t-19.2)/.3);const l=person(act('L',t,{x:K(t,[[4,-80],[5,250],[19.2,250],[20.4,560]]),wk:K(t,[[4.7,1],[5.05,0]]),ph:t*9,rot:fl?(t-19.2)*5:0,y:fl?-(t-19.2)*90:0,wide:t>16.5?.8:.2,cheeks:0,mouth:fl?1:0,brow:t>14?.8:.3,f:fl?[.7,-.5+.3*S(t*20)]:[.1,.96],b:fl?[-.7,-.5+.3*C(t*20)]:[-.15,.96]}),t);
  return{L:top(l),K:[rk.hd[0],rk.hd[1]-74]}},
 over(t){word('clack',700,470,60,.1,1.1,1.6,t,'#fff');word('zip!',640,520,80,-.1,2.25,2.8,t,'#ffe14d');word('zip!',640,520,80,.1,8.0,8.5,t,'#ffe14d');word('FLIP!',560,420,150,-.12,18.1,18.8,t,'#ffe14d')}},
god:{cam:t=>{const sh=bell(t,.55,.8,.1)*10+(W(t,39.7,40.7)?14*(1-(t-39.7)):0);const c=shots(t,[[0,640,360,1.05],[1.8,640,360,1,.02],[4.7,760,300,1.15,-.05],[7.4,640,360,1,.01],[10.2,360,340,1.55,.03],[12.2,640,360,1,.015],[17.7,360,340,1.55,.03],[20.0,640,290,1.3,.02],[22.5,350,320,1.8,.03],[23.1,640,290,1.3,.03],[26.3,350,320,1.8,.03],[27.9,660,250,1.7,.08],[31.0,640,360,1],[37.4,500,340,1.35,.03],[39.6,680,230,2.1],[41.2,420,320,1.5,.25]]);return[c[0]+sh*S(t*80),c[1]+sh*C(t*67),c[2]]},
 draw(t){const gd=sm((t-4.8)/2.4);rings(t,gd>.4?GOLD:RB,gd>.4?700:640,gd>.4?230:290,gd>.4?.7:1.2);
  if(gd>.05)at(700,230,t*.12,1,()=>{g.globalAlpha=.35*gd;for(let i=0;i<14;i++){g.rotate(TAU/14);poly([[0,0],[900,-70],[900,70]],'#fff6c9',0)}g.globalAlpha=1});
  const bl=gd>.4?'#6a2a8c':'#5b3bb0';for(const[x,y,w]of[[-20,330,170],[160,390,120],[1010,380,110],[1120,310,190]]){rr(x,y,w,190,4,bl);for(let i=0;i<w/40-1;i++)for(let j=0;j<(500-y)/42-1;j++)rr(x+16+i*38,y+18+j*42,18,22,2,(i+j+Math.floor(t*2))%3?'#ffe14d':'#2a1a55',4)}
  checker(t,{sp:.25,w:6});const run=W(t,31.2,37.2);if(t>30.6&&t<38.5){const u=bell(t,30.6,38,.3);g.save();g.translate(0,(1-u)*300);door(1180,'#34d1a6',bell(t,32.1,37,.2),'EXIT','#fff');door(110,'#34d1a6',bell(t,32.6,37,.2),'EXIT','#fff');g.restore()}
  // friend, then his head becomes God
  const px=870,rise=sm((t-4.8)/2.2);let hp=[px,276];
  if(t<8.2){const sink=sm((t-6.2)/1.4)*520;const c=act('P',t,{dir:-1,x:px,noHead:t>4.75,y:sink,f:[.15,.95]});g.save();const r=person(c,t);g.restore();hp=top(r)}
  if(t>4.75){const x=mix(px-3,700,rise),y=mix(284,232,rise)+8*S(t*1.6)*rise-60*S(rise*PI),s=mix(1,2.45,rise)*(1+(W(t,39.7,40.8)?.12:0)),m=ENV?ENV[Math.min(ENV.length-1,Math.round((SC.t0+t)*30))]:0;
   at(x,y,.03*S(t),s,()=>head({...BASE,id:'G',mouth:t>7.4?m:0,wide:.4,brow:t>7?.1+.5*m:.8,tilt:0,look:t<31.2?-1:run?cl((LX(t)-700)/350,-1,1):-1,lookY:.8},{d:-1,hd:[0,0]},CAST.G,t))}
  const x=LX(t),land=t<.55;const l=person(act('L',t,{x,dir:1,y:land?-620*(1-t/.55):0,rot:land?(1-t/.55)*2:0,wk:run&&!W(t,31,31.3)?1:0,ph:t*19,wide:t>4.8?1:.5,noBlink:t<1,brow:t>4.8?.9:.5,mouth:land?1:run?.5:t>41.3?1:0,look:t>5&&t<31?1:0,lookY:t>5&&t<31?-.9:0,
   f:t>41.1?[.45,-.8]:W(t,37.5,39.4)?[.35,.1]:W(t,26.4,27.8)?[.3,.35]:run?[.4,.5]:[.12,.95],b:t>41.1?[-.45,-.8]:W(t,37.5,39.4)?[.2,.15]:[-.15,.96],still:t>26,bob:land?0:16*Math.exp(-(t-.55)*9)}),t);
  return{L:top(l),P:hp}},
 over(t){word('THUD',360,560,110,-.08,.55,1.2,t,'#fff');word('EXIT!',860,470,90,.08,31.5,32.1,t,'#34d1a6');word('EXIT!!',640,440,110,-.08,33.3,33.8,t,'#ffe14d');word('EXIT!!!',640,470,130,.06,34.9,35.4,t,'#ff4f8b')}},
lamp:{cam:t=>shots(t,[[0,860,330,1.6,-.01],[1.4,740,350,1.1],[3.0,480,300,1.6,.03],[4.95,800,320,1.5,.03],[7.1,640,350,1.1,.02]]),
 draw(t){dorm(t+3,{hat:1});shadow(480);const lx=K(t,[[8.9,760],[10.2,150]]),w=bell(t,8.85,11,.15);shadow(lx);
  const i=person(act('I',t,{x:480,still:t>7,f:t>7.1?K(t,[[7.1,[.25,.85]],[7.4,[.6,.3]],[8.6,[.6,.3]],[9,[.25,.85]]]):[.45,.45],b:t>7.1?K(t,[[7.1,[-.42,.55]],[7.5,[-1,.1]],[8.8,[-1,.1]],[9.2,[-.42,.55]]]):[-.42,.55],brow:.7}),t);
  const l=person(act('L',t,{x:lx,dir:t<4.9&&t>1.5?(t<2.4?1:-1):t<1.5?1:-1,wk:w,ph:t*9,wide:t<2?1:.4,brow:.8,mouth:t<.25?1:0,f:K(t,[[1.6,[.45,-.8]],[2.4,[.12,.95]]]),b:K(t,[[1.6,[-.45,-.8]],[2.4,[-.15,.96]]])}),t);
  return{L:top(l),I:top(i)}}},
milk:{cam:t=>shots(t,[[0,420,350,1.2,.02],[2.5,545,230,2.2],[3.4,745,190,2.4],[4.2,905,300,1.9],[5.1,300,310,1.6,.04],[6.8,1010,400,1.5,.05],[8.4,700,350,1.08],[10.3,860,310,1.7,.07],[13.1,860,310,1.5,.02],[15.1,960,340,1.25,.02],[17.1,880,310,1.6,.03],[18.9,960,335,1.2]]),
 draw(t){const op=K(t,[[6.8,0],[7.5,1],[12.8,1],[13.2,.4]]),gl=t<13?1:0;g.fillStyle='#f0dfb8';g.fillRect(0,0,1280,430);g.fillStyle='#8fae7c';g.fillRect(0,430,1280,80);rr(-10,424,1300,12,0,'#f8f1ff');rr(-10,498,1300,16,0,'#f8f1ff');g.fillStyle='#6d7fa8';g.fillRect(0,510,1280,210);g.fillStyle='#62739c';for(let i=0;i<9;i++)g.fillRect(i*160+(0),510,80,210);
  for(let i=0;i<4;i++)rr(120+i*330,18,150,18,6,'#fff',5);
  const aura=(x,y,a)=>{if(t<a||!gl)return;const p=.5+.5*S(t*8);for(let i=0;i<10;i++){const q=i/10*TAU+t;path(()=>{g.moveTo(x+(92+p*8)*C(q),y+(74+p*6)*S(q));g.lineTo(x+(112+p*16)*C(q),y+(92+p*14)*S(q))},0,7,'#ffb13d')}};
  door(230,'#c2533f',0,'4');aura(545,230,2.6);rr(485,175,120,110,4,'#c98f5a');rr(497,188,46,36,2,'#fff',4);rr(552,190,42,30,2,'#ffe14d',4);path(()=>{g.moveTo(502,254);g.lineTo(580,254);g.moveTo(562,240);g.lineTo(582,254);g.lineTo(562,268)},0,9,'#ff4f8b');
  aura(745,190,3.5);rr(680,160,130,60,6,'#34a06a');at(733,191,0,1,()=>{g.font='38px "Lilita One"';g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText('EXIT',-2,0);g.textAlign='left'});poly([[782,180],[800,191],[782,202]],'#fff',0);
  aura(885,290,4.3);rr(830,225,110,132,3,'#9fdcf2');rr(844,290,82,56,0,'#7cc36a',0);el(885,282,34,24,'#fff',5);el(872,276,9,8,ink,0);el(885,308,18,14,'#f8a8c0',5);el(879,307,2.5,3,ink,0);el(891,307,2.5,3,ink,0);for(const s of[-1,1])el(885+s*32,272,10,6,'#fff',4,s*.4);el(876,292,3,3,ink,0);el(894,292,3,3,ink,0);path(()=>{g.moveTo(832,357);g.lineTo(938,357)},0,6);
  // fridge
  if(op>.05&&gl){g.globalAlpha=.4*op;at(1060,480,t*.3,1,()=>{for(let i=0;i<12;i++){g.rotate(TAU/12);poly([[0,0],[700,-60],[700,60]],'#fff6c9',0)}});g.globalAlpha=1}
  rr(990,360,140,268,10,'#e6edf5');rr(1002,372,116,244,4,op>.05?'#fffbe0':'#e6edf5',4);if(op>.05){path(()=>{g.moveTo(1002,500);g.lineTo(1118,500)},0,5);if(t<10.1)carton(1060,464,0,1.1);el(1035,590,14,14,'#f26b4e',4);rr(1070,560,30,44,4,'#34d1a6',4)}
  const dw=140*(1-op*1.55);poly([[1130,360],[1130-dw,360-op*8*0],[1130-dw,628],[1130,628]],'#cfdbe8');if(op<.4)rr(1006,440,10,90,5,'#8fa3b8',4);
  const lx=K(t,[[0,330],[8.5,330],[10,900],[13,900]]);shadow(lx);
  const l=person(act('L',t,{x:lx,wk:bell(t,8.5,9.8,.15),ph:t*9,wide:t<13?.8:.1,brow:t<13?.8:.3,look:W(t,2.4,6.8)?.8:0,lookY:W(t,2.4,5)?-.8:0,milk:t>12.7,noBlink:W(t,10.5,12.8),toMouth:K(t,[[10.4,0],[10.8,1],[12.5,1],[12.9,0]]),still:t>9,f:K(t,[[9.6,[.12,.95]],[10,[1,.3]],[10.4,[.7,.3]],[13,[.6,.45]],[19,[.6,.45]]])}),t,t>10.1&&'milk');
  const rx=K(t,[[14.6,1400],[15.3,1200]]);let r=null;if(t>14.6){shadow(rx);r=person(act('R',t,{dir:-1,x:rx,wk:bell(t,14.5,15.1,.15),ph:t*9,brow:t>18.9?1:.1,f:[.2,.7],b:[-.42,.55],wide:t>18.9?.7:0}),t)}
  return{L:top(l),...(r?{R:top(r)}:{})}},
 over(t){word('SLAM!',330,470,140,-.1,.03,.7,t,'#ff4f8b');word('!',1040,430,190,.1,2.65,3.35,t,'#ffe14d');word('!!',430,430,190,-.1,3.5,4.15,t,'#ffe14d');word('MOO!!!',900,560,150,.08,4.3,5.0,t,'#ffe14d');[10.9,11.5,12.1].forEach((q,i)=>word('GLUG',[300,960,320][i],[260,180,420][i],100,i%2?.12:-.12,q,q+.5,t,'#3f7bff'))}},
night:{cam:t=>shots(t,[[0,640,360,1.15,.05]]),draw(t){return bed(t,0)}},
sunday:{cam:t=>shots(t,[[0,760,350,1,.01],[2.3,690,320,1.7,.06],[7.35,620,330,1.25,.03]]),draw(t){return bed(t,1)}},
end:{cam:()=>[640,360,1],draw(t){g.fillStyle=ink;g.fillRect(0,0,1280,720);at(640,270,-.03+.01*S(t*3),1,()=>big('ZEESERSOW',150,'#ffe14d'));if(t>.5){g.font='32px "Lilita One"';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#f8f1ff';g.fillText('Based on "Zeesersow" by Kuato, a trip report on Erowid.',640,440);g.fillStyle='#b9a8e0';g.fillText('Dialogue invented. The lamp is fine.',640,494);g.textAlign='left'}return{}}}
};
const LX=t=>t<31.2?330:t<32.4?mix(330,1180,(t-31.2)/1.2):t<32.8?1180:t<34.2?mix(110,1180,(t-32.8)/1.4):t<34.5?1180:t<35.6?mix(110,1180,(t-34.5)/1.1):t<35.8?1180:mix(110,470,sm((t-35.8)/1.4));
const bed=(t,day)=>{g.fillStyle='#3a9c95';g.fillRect(0,0,1280,720);g.fillStyle='#348c87';for(let x=0;x<1280;x+=64)g.fillRect(x,0,32,720);
  rr(170,80,190,190,8,'#f3e6d2');rr(184,94,162,162,4,day?'#9fdcf2':'#232a5c');el(300,140,day?26:18,day?26:18,day?'#ffd35c':'#ffe28a',day?5:0);path(()=>{g.moveTo(265,94);g.lineTo(265,256);g.moveTo(184,175);g.lineTo(346,175)},0,7,'#f3e6d2');if(day){g.globalAlpha=.25;poly([[190,256],[350,256],[620,720],[300,720]],'#fff6c9',0);g.globalAlpha=1}
  rr(400,190,520,420,26,'#8a4f35');rr(440,230,440,180,18,'#a3663f',5);rr(590,330,270,130,40,'#fff');rr(425,340,220,120,40,'#fff');
  const pop=day?sm((t-7.35)/.3):0;if(pop>0)skull(520,470-pop*100,.12*S(t*3),talk('K',t)*12,t);
  const say=line('L',t),think=day&&W(t,2.2,4.7);const c={...BASE,id:'L',mouth:talk('L',t),blink:(t%2.3<.12)||(!day&&t>6)?1:0,wide:day?.1:.9,brow:day?.4+(think?.5:0):.9,tilt:day?.3*S(t*1.5):0,look:think?(t<3.4?-1:.9):day&&t<2.2?.9:pop?-1.4:0,lookY:think?-.8:0,sad:1};head(c,{d:1,hd:[725,372]},CAST.L,t);
  path(()=>{g.moveTo(390,452);g.quadraticCurveTo(640,416+S(t*1.6)*5,930,452);g.lineTo(950,740);g.lineTo(370,740);g.closePath()},'#7d5bd0');path(()=>{g.moveTo(390,452);g.quadraticCurveTo(640,416+S(t*1.6)*5,930,452);g.lineTo(934,496);g.quadraticCurveTo(640,462,386,496);g.closePath()},'#f3e6d2');
  let ri=null;if(day){shadow(1070);ri=person(act('I',t,{dir:-1,x:1070,f:[.45,.45],brow:.5}),t);rr(ri.h1[0]-20,ri.h1[1]-36,32,34,5,'#ffe14d',5)}
  if(!day){g.globalAlpha=.5;g.fillStyle='#141040';g.fillRect(0,0,1280,720);g.globalAlpha=1;if(t>5){g.fillStyle='#0c0820';g.fillRect(0,0,1280,720);for(const s of[-1,1]){const x=738+s*19;if(t<6)
{el(x,364,21,24,'#fff',0);el(x+3+6*S(t*9),365,6,7,ink,0)}else if(t<6.5)path(()=>{g.moveTo(x-15,366);g.lineTo(x+15,366)},0,5,'#fff')}}}
  return{L:[725,292],K:[520,300],...(ri?{I:top(ri)}:{})}};
let T0=0;SCENES.forEach(s=>{s.t0=T0;T0+=s.dur});
const card=(t,tx)=>{const k=Math.floor(t*10);g.fillStyle=ink;g.fillRect(0,0,1280,720);at(640,360,-.03+.012*S(k*9),1+.03*Math.exp(-t*8),()=>big(tx,tx.length>16?100:124,'#ffe14d'))};
const frame=(id,t)=>{SC=SCENES.find(s=>s.id===id);const Z=cv.width/1280;g.lineCap='round';g.lineJoin='round';g.textAlign='left';
  if(SC.card){g.setTransform(Z,0,0,Z,0,0);card(t,SC.card);return}
  const f=F[id],[cx,cy,z]=f.cam(t),X=cl(cx,640/z,1280-640/z),Y=cl(cy,360/z,720-360/z);g.setTransform(Z*z,0,0,Z*z,Z*(640-X*z),Z*(360-Y*z));const H=f.draw(t),s=p=>[(p[0]-X)*z+640,(p[1]-Y)*z+360];
  g.setTransform(Z,0,0,Z,0,0);g.lineCap='round';if(f.over)f.over(t,s);
  const l=SC.lines.find(l=>t>=l[0]&&t<l[1]);if(l){if(l[2]==='G')caption(l,t);else if(H[l[2]])bubble(l,s(H[l[2]]),t,l[3].startsWith('PLEE')?{size:92,fill:'#ffe14d',shake:1}:l[3]==='Zeesersow.'?{fill:'#ff9ac0',shake:1}:{})}
  if(id==='four'&&t<.4){g.globalAlpha=1-t/.4;g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1}if(id==='end'&&t>3){g.globalAlpha=cl((t-3)/.5);g.fillStyle=ink;g.fillRect(0,0,1280,720);g.globalAlpha=1}};
