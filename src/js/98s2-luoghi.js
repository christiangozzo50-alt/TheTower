
/* =========================================================
   I LUOGHI DEGLI ALTRI DODICI EROI (come si scrive una voce: 98s-luoghi.js · forme: modelli/oggetti/luoghi2.py)
   ========================================================= */
const luStelle=(g,w,h,n,R,c)=>{for(let i=0;i<n;i++){g.fillStyle=`rgba(${c||'235,240,255'},${.25+R()*.65})`;const s=R()<.12?3:2;g.fillRect(R()*w,R()*h*.75,s,s);}};
function luCrateri(g,x,y,r,c){g.fillStyle=c;for(const [a,b,q] of [[-.33,-.18,.23],[.28,.26,.18],[.1,-.48,.13],[-.24,.38,.12],[.5,-.1,.10]]){g.beginPath();g.arc(x+a*r,y+b*r,q*r,0,TAU);g.fill();}}
// aurora: tende di luce a strisce verticali
function luAurora(g,w,h,y,c,R,am){for(let x=0;x<w;x+=4){const q=y*h+Math.sin(x*.011+R()*.05)*am+Math.sin(x*.027)*am*.45,l=h*(.13+.07*Math.sin(x*.05)+R()*.04),G_=g.createLinearGradient(0,q-l,0,q+l*.4);G_.addColorStop(0,`rgba(${c},0)`);G_.addColorStop(.7,`rgba(${c},.42)`);G_.addColorStop(1,`rgba(${c},0)`);g.fillStyle=G_;g.fillRect(x,q-l,4,l*1.4);}}
const luPini=(g,w,h,y,n,c,R,k)=>{g.fillStyle=c;for(let i=0;i<n;i++){const x=(i+R())*w/n,b=h*(.05+R()*.08)*(k||1);for(let j=0;j<3;j++){g.beginPath();g.moveTo(x-b*(.34-j*.07),y-b*j*.27);g.lineTo(x,y-b*(.55+j*.24));g.lineTo(x+b*(.34-j*.07),y-b*j*.27);g.fill();}}g.fillRect(0,y-1,w,h);};
const luTerra=(base,mac,a,b,n)=>(g,w)=>{const R=luRnd(9);g.fillStyle=base;g.fillRect(0,0,w,w);luMacchie(g,w,n||420,mac,a,b,R);};
// luci di quasi tutti i luoghi: chiave calda, due tagli col colore dell'eroe, il cuore del luogo, due piccole ai lati, riempimento
const luLuci=(ch,cuore,fc,lati,fl,k)=>c=>[[1.8,3.6,4.2,ch,k||.50,10],[-2.3,3.2,-1.2,c,.55,6],[2.3,3.2,-1.2,c,.55,6],[cuore[0],cuore[1],cuore[2],cuore[3],fc,5.5],[-3.0,1.6,-1.8,lati,fl,4],[3.0,1.6,-1.8,lati,fl,4],[0,4.6,-6.2,ch,.30,8]];
const luCoppia=(a,n,x,z,ry,k,k2)=>{a(n,{p:[-x,0,z],r:[0,ry,0],k});a(n,{p:[x,0,z-.4],r:[0,-ry,0],k:k2||k});};
const luSpecchio=(a,n,x,z,ry,k)=>{a(n,{p:[-x,0,z],r:[0,ry,0],k});a(n,{p:[x,0,z-.5],r:[0,Math.PI-ry,0],k});};

LUO.berserker={f:[0x7a6488,15,46],sole:[0xb8b0dc,.50,.42,0xffb890],
  cielo(g,w,h){const R=luRnd(11);luGrad(g,w,h,[[0,'#252448'],[.36,'#51427a'],[.56,'#96587a'],[.72,'#d07e66'],[.84,'#dc9a70'],[1,'#a87070']]);luStelle(g,w,h*.6,80,R);for(const [x,y,r] of [[.25,.50,50],[.72,.46,58],[.50,.58,44]])luNube(g,x*w,y*h,r,'rgba(120,70,110,.45)',R);
    for(const [y,a,c,n,k] of [[.90,.30,'#5d5682',R,9],[.93,.17,'#48466c',R,13]]){luMonti(g,w,h,h*y,h*a,c,n,k);}luPini(g,w,h,h*.93,46,'#2e3450',R);},
  terra:luTerra('#c4cadc',['#b4bcd2','#d2d8e8','#a8b2cc','#dfe4f0'],12,50),
  metti(a){a('casa',{p:[0,0,-2.8],k:.92});luCoppia(a,'abete',4.9,-4.2,.2,1.15,1.3);a('abete',{p:[-7.4,0,-6.2],k:1.5});a('abete',{p:[7.6,0,-6.6],k:1.45});a('prua',{p:[-3.9,0,-2.6],r:[0,.25,0],k:.80});a('pietra',{p:[3.75,0,-2.6],r:[0,-.35,0],k:.98});},
  fiamme:[[-1.75,1.7,-8.5,.9],[1.75,1.7,-8.5,.9]],aria:['neve',110,[0xf4f8ff,0xd8e2f4],.075],luci:luLuci(0xffe2cc,[0,1.6,-8.2,0xff9a4a],.75,0xffa860,.30)};

LUO.lanciere={f:[0xb0a080,18,50],sole:[0xc8d4dc,.52,.52,0xffe0a8],
  cielo(g,w,h){const R=luRnd(23);luGrad(g,w,h,[[0,'#1f5a86'],[.45,'#3f8aa6'],[.70,'#7fb4b0'],[.86,'#d8c898'],[1,'#c8a878']]);for(const [x,y,r] of [[.22,.40,54],[.70,.34,60],[.88,.52,44],[.44,.52,40]]){luNube(g,x*w,y*h,r,'rgba(170,205,205,.40)',R);luNube(g,x*w,y*h-6,r*.6,'rgba(226,232,214,.42)',R);}},
  terra(g,w){const R=luRnd(3);g.fillStyle='#b89468';g.fillRect(0,0,w,w);luMacchie(g,w,420,['#c4a074','#aa875c','#b48e62','#cba97e'],8,34,R);g.strokeStyle='rgba(120,88,56,.35)';g.lineWidth=4;for(let i=0;i<12;i++){g.beginPath();g.arc(w/2,w/2,w*(.17+i*.028),R()*TAU,R()*TAU+2);g.stroke();}},
  metti(a){a('arena',{p:[0,0,-1.6]});luCoppia(a,'insegna',2.75,-2.9,.12,1.0);a('colonna',{p:[-4.4,0,-2.9],r:[0,.3,0],k:1.1});a('colonna',{p:[4.7,0,-3.6],r:[0,2.6,0],k:1.15});a('armi',{p:[5.8,0,-2.4],r:[0,-.6,0],k:1});},
  fiamme:[[-1.15,2.0,-10.2,.8],[1.15,2.0,-10.2,.8]],aria:['pulviscolo',50,[0xffe6b8,0xfff4dc],.05],luci:luLuci(0xfff0d0,[0,1.6,-9.6,0xffb868],.55,0xffe0b0,.28)};

LUO.arciere={f:[0x4a7a5c,13,42],sole:[0xa8d0b0,.52,.46,0xfff0b0],
  cielo(g,w,h){const R=luRnd(41);luGrad(g,w,h,[[0,'#1c4844'],[.45,'#2f7058'],[.72,'#7fa868'],[.86,'#c4c478'],[1,'#5c8450']]);for(let i=0;i<7;i++){const x=w*(.1+R()*.8);g.fillStyle='rgba(240,250,180,.07)';g.beginPath();g.moveTo(x,0);g.lineTo(x+40,0);g.lineTo(x+190,h);g.lineTo(x+60,h);g.fill();}
    for(const [c,n,l] of [['#3f7258',24,16],['#2c5a48',17,24],['#1f463c',11,34]]){g.fillStyle=c;for(let i=0;i<n;i++){const x=(i+R())*w/n;g.fillRect(x,0,l*(.6+R()*.6),h);}for(let i=0;i<n*2;i++){g.beginPath();g.ellipse(R()*w,R()*h*.28,50+R()*50,26+R()*22,0,0,TAU);g.fill();}}},
  terra:luTerra('#3f6a3c',['#4a7a44','#355c36','#56864a','#6a7a3c','#7a6a40'],6,28,520),
  metti(a){a('grande',{p:[0,0,-2.6],k:.90});luCoppia(a,'betulla',4.8,-3.8,.3,1.12);a('betulla',{p:[-7.3,0,-6],r:[0,2,0],k:1.3});a('betulla',{p:[7.4,0,-6.4],r:[0,1,0],k:1.3});a('bersaglio',{p:[-3.4,0,-2.4],r:[0,.45,0],k:.92});a('bersaglio',{p:[3.7,0,-2.9],r:[0,-.5,0],k:.95});},
  aria:['fuochi',56,[0xffe89a,0xd8ff9a],.09],luci:luLuci(0xfff4d8,[0,1.6,-7.2,0xffd070],.60,0xffe07a,.45)};

LUO.assassino={f:[0x2c2850,13,42],sole:[0x9a94d8,.48,.34,0xc8c0ff],
  cielo(g,w,h){const R=luRnd(53);luGrad(g,w,h,[[0,'#0e0d26'],[.42,'#221d4c'],[.70,'#4a3878'],[.88,'#7a5490'],[1,'#4a3a6c']]);luStelle(g,w,h*.8,170,R);luDisco(g,w*.625,h*.41,44,'#e6defc','rgba(180,160,255,.36)');luCrateri(g,w*.625,h*.41,44,'rgba(170,156,214,.6)');for(const [x,y,r] of [[.30,.44,54],[.66,.47,46],[.46,.56,50]])luNube(g,x*w,y*h,r,'rgba(44,36,84,.62)',R);
    for(const [c,y,k] of [['#2b2556',.90,30],['#1c1840',.95,22]]){for(let i=0;i<k;i++){const x=(i+R()*.6)*w/k,b=w/k*(.8+R()*.5),a=h*(.06+R()*.12);g.fillStyle=c;g.fillRect(x,h*y-a,b,h);g.beginPath();g.moveTo(x-4,h*y-a);g.lineTo(x+b/2,h*y-a-b*.7);g.lineTo(x+b+4,h*y-a);g.fill();g.fillStyle='rgba(255,206,110,.75)';for(let j=0;j<3;j++)if(R()<.5)g.fillRect(x+b*(.2+j*.25),h*y-a+8+R()*16,4,6);}}},
  terra(g,w){const R=luRnd(6);g.fillStyle='#201d38';g.fillRect(0,0,w,w);const C=['#38345a','#322e52','#403a66','#2d2a4a'];for(let y=0;y<w;y+=26)for(let x=-20;x<w;x+=40){g.fillStyle=C[Math.floor(R()*4)];const o=(y/26%2)*20;g.beginPath();g.moveTo(x+o+1,y);g.lineTo(x+o+38,y);g.lineTo(x+o+38,y+18);g.quadraticCurveTo(x+o+20,y+30,x+o+1,y+18);g.fill();}},
  metti(a){a('case',{p:[0,0,-1.6]});a('torre',{p:[0,0,-2.4],k:.80});luCoppia(a,'gargolla',3.35,-2.4,.4,.98);a('comignolo',{p:[-4.9,0,-3.4],r:[0,.3,0],k:1.15});a('comignolo',{p:[5.1,0,-3.9],r:[0,-.35,0],k:1.15});},
  aria:['pulviscolo',36,[0xb8a8ff,0xe0d8ff],.05],luci:luLuci(0xf4eaff,[0,3.2,-7.0,0xffc868],.70,0x9a8aff,.35,.95)};

LUO.monaco={f:[0x9ab0c4,15,48],sole:[0xc0cce0,.50,.46,0xffd8a0],
  cielo(g,w,h){const R=luRnd(61);luGrad(g,w,h,[[0,'#2a4a80'],[.40,'#4f7ca6'],[.62,'#a89aa8'],[.76,'#e0a880'],[.88,'#d8b494'],[1,'#a8b4c4']]);luMonti(g,w,h,h*.80,h*.32,'#7088a8',R,8);g.fillStyle='rgba(200,206,216,.35)';for(let i=0;i<6;i++)luNube(g,R()*w,h*.76,70,'rgba(206,206,216,.35)',R);luMonti(g,w,h,h*.92,h*.24,'#4f6888',R,11);for(let i=0;i<12;i++)luNube(g,(i+.5)*w/12,h*(.88+R()*.06),62,'rgba(214,214,224,.60)',R);},
  terra(g,w){const R=luRnd(8);luLastre(g,w,['#5a5664','#8c8892','#807c88','#96929a','#78747f'],R,12);luMacchie(g,w,60,['rgba(80,120,84,.45)'],4,16,R);},
  metti(a,L){a('tempio',{p:[0,0,-2.5],k:.86});a('gong',{p:[-3.5,0,-2.5],r:[0,.4,0],k:1.08});a('incenso',{p:[3.35,0,-2.3],r:[0,-.3,0],k:1.05});luCoppia(a,'pino',5.0,-4.0,.2,1.08,1.18);a('bandiere',{p:[-5.4,5.1,-5.4],r:[0,.35,-.10],k:.95});a('bandiere',{p:[5.6,5.2,-5.6],r:[0,-.35,.10],k:.95});},
  aria:['petali',34,[0xffd8b8,0xf0b888,0xe8e4d8],.08],luci:luLuci(0xfff0dc,[0,2.4,-7.8,0xffc070],.55,0xffd8a0,.30)};

LUO.druido={f:[0x35605c,11,38],sole:[0x8cc4b8,.48,.36,0xc8ffd8],
  cielo(g,w,h){const R=luRnd(71);luGrad(g,w,h,[[0,'#0c2434'],[.42,'#1a4a54'],[.68,'#3a7a6c'],[.84,'#82a880'],[1,'#3c6a5c']]);luStelle(g,w,h*.7,120,R,'220,255,235');luDisco(g,w*.38,h*.40,40,'#e4ffe8','rgba(160,255,210,.32)');luCrateri(g,w*.38,h*.40,40,'rgba(168,214,190,.6)');for(const [x,y,r] of [[.62,.46,54],[.30,.54,46]])luNube(g,x*w,y*h,r,'rgba(110,170,160,.30)',R);luMonti(g,w,h,h*.90,h*.10,'#244f50',R,12);luPini(g,w,h,h*.93,40,'#163838',R,1.2);},
  terra:luTerra('#345c40',['#3f6c48','#2b4e38','#4a7a50','#5a6a48'],6,30,520),
  metti(a){a('cerchio',{p:[0,0,-1.5]});luSpecchio(a,'quercia',5.6,-4.6,.2,1.05);luCoppia(a,'totem',3.15,-2.4,.35,1.0);},
  aria:['fuochi',60,[0x9dffb0,0xe0ffc0],.10],luci:luLuci(0xeafff0,[0,2.2,-8.0,0x7dffa0],.85,0x9dffb0,.45)};

LUO.criomante={f:[0x36588c,12,42],sole:[0xa0c0f0,.50,.38,0xd8ecff],
  cielo(g,w,h){const R=luRnd(83);luGrad(g,w,h,[[0,'#071230'],[.45,'#12305c'],[.75,'#2c5c8c'],[1,'#6a98bc']]);luStelle(g,w,h,200,R);luAurora(g,w,h,.42,'110,255,214',R,34);luAurora(g,w,h,.52,'150,130,255',R,28);luMonti(g,w,h,h*.90,h*.24,'#34588a',R,11);luMonti(g,w,h,h*.94,h*.12,'#24446e',R,17);},
  terra(g,w){const R=luRnd(4);g.fillStyle='#86b0d4';g.fillRect(0,0,w,w);luMacchie(g,w,260,['#94bcdc','#78a2c8','#a4cae6'],14,56,R);g.strokeStyle='rgba(226,244,255,.6)';g.lineWidth=3;for(let i=0;i<34;i++){let x=R()*w,y=R()*w,a=R()*TAU;g.beginPath();g.moveTo(x,y);for(let k=0;k<5;k++){a+=(R()-.5)*1.4;x+=Math.cos(a)*34;y+=Math.sin(a)*34;g.lineTo(x,y);}g.stroke();}},
  metti(a){a('palazzo',{p:[0,0,-2.6],k:.84});luCoppia(a,'cristalli',4.7,-3.6,.3,1.35);a('statua',{p:[-3.4,0,-2.5],r:[0,.35,0],k:.98});a('cristalli',{p:[3.3,0,-2.3],r:[0,-.5,0],k:.85});a('abete',{p:[-7.0,0,-5.6],k:1.4});a('abete',{p:[7.0,0,-5.8],k:1.45});},
  aria:['neve',100,[0xffffff,0xc4e8ff],.07],luci:luLuci(0xe8f4ff,[0,2.0,-8.0,0x9ae8ff],.70,0x8ad4ff,.35)};

LUO.mago={f:[0x5a2420,11,38],sole:[0xc08878,.42,.32,0xffa060],
  cielo(g,w,h){const R=luRnd(97);luGrad(g,w,h,[[0,'#170a14'],[.45,'#3c1420'],[.66,'#8e2e1e'],[.86,'#d8641f'],[1,'#7a2414']]);
    // il vulcano in fondo, con la colata
    {const G_=g.createRadialGradient(w*.36,h*.44,4,w*.36,h*.44,150);G_.addColorStop(0,'rgba(255,150,50,.75)');G_.addColorStop(1,'rgba(255,110,30,0)');g.fillStyle=G_;g.fillRect(w*.36-160,h*.44-160,320,320);}g.fillStyle='#1e0c14';g.beginPath();g.moveTo(w*.10,h*.95);g.quadraticCurveTo(w*.28,h*.78,w*.325,h*.47);g.lineTo(w*.345,h*.485);g.lineTo(w*.375,h*.48);g.lineTo(w*.395,h*.47);g.quadraticCurveTo(w*.44,h*.78,w*.62,h*.95);g.fill();g.fillStyle='#12070d';g.beginPath();g.moveTo(w*.37,h*.485);g.lineTo(w*.395,h*.47);g.quadraticCurveTo(w*.44,h*.78,w*.62,h*.95);g.lineTo(w*.42,h*.95);g.fill();g.fillStyle='#ffb040';g.beginPath();g.ellipse(w*.36,h*.476,w*.034,h*.012,0,0,TAU);g.fill();g.strokeStyle='#ff8420';g.lineJoin='round';for(const [l,P_] of [[8,[[.352,.485],[.346,.56],[.358,.62],[.338,.70],[.350,.78],[.320,.90]]],[5,[[.372,.485],[.378,.57],[.370,.64],[.392,.72],[.386,.80],[.415,.92]]],[4,[[.350,.60],[.330,.68],[.305,.76]]]]){g.lineWidth=l;g.beginPath();P_.forEach((p,i)=>g[i?'lineTo':'moveTo'](p[0]*w,p[1]*h));g.stroke();}
    for(let i=0;i<9;i++)luNube(g,w*(.34+(R()-.3)*.35),h*(.16+i*.03),48+i*2,'rgba(58,24,32,.40)',R);for(let i=0;i<150;i++){g.fillStyle=`rgba(255,${120+R()*110|0},50,${.3+R()*.6})`;g.fillRect(R()*w,h*(.25+R()*.6),2,2);}luMonti(g,w,h,h*.94,h*.12,'#200c14',R,20);},
  terra(g,w){const R=luRnd(5);g.fillStyle='#2a1a20';g.fillRect(0,0,w,w);luMacchie(g,w,360,['#34222a','#221519','#3c2830'],10,40,R);for(const [l,c] of [[13,'#8a2410'],[7,'#ff7a20'],[3,'#ffd060']]){const Q=luRnd(77);g.strokeStyle=c;g.lineWidth=l;g.lineCap='round';for(let i=0;i<20;i++){let a=i/20*TAU,x=w/2+Math.cos(a)*w*.15,y=w/2+Math.sin(a)*w*.15;g.beginPath();g.moveTo(x,y);for(let k=0;k<9;k++){a+=(Q()-.5)*1.1;x+=Math.cos(a)*44;y+=Math.sin(a)*44;g.lineTo(x,y);}g.stroke();}}},
  metti(a){a('porta',{p:[0,0,-2.2],k:.88});luCoppia(a,'guglia',4.8,-3.7,.3,1.15);luCoppia(a,'braciere',2.95,-2.3,.3,.95);a('guglia',{p:[-7.4,0,-5.6],r:[0,2,0],k:1.3});a('guglia',{p:[7.4,0,-6],r:[0,1,0],k:1.3});},
  fiamme:[[-2.95,1.62,-2.3,1.15],[2.95,1.62,-2.7,1.15]],aria:['braci',90,[0xffb040,0xff6a20,0xffe08a],.07],luci:luLuci(0xffdcc0,[0,1.8,-7.6,0xff6a1a],1.0,0xff8a30,.60)};

LUO.tempesta={f:[0x2c3858,12,40],sole:[0x94a8dc,.46,.34,0xc8dcff],
  cielo(g,w,h){const R=luRnd(101);luGrad(g,w,h,[[0,'#0a1022'],[.45,'#1c2848'],[.78,'#3c4c78'],[1,'#56688e']]);for(let i=0;i<34;i++)luNube(g,R()*w,h*(.12+R()*.42),50+R()*40,['rgba(22,30,56,.55)','rgba(58,72,112,.40)','rgba(36,46,82,.5)'][i%3],R);
    const f=(x,y,l,s,a)=>{g.lineWidth=l;g.beginPath();g.moveTo(x,y);const T=[];for(let k=0;k<s;k++){a+=(R()-.5)*1.2;a=Math.max(.7,Math.min(2.4,a));x+=Math.cos(a)*24;y+=Math.sin(a)*24;g.lineTo(x,y);if(R()<.3)T.push([x,y,a+(R()<.5?-.7:.7)]);}g.stroke();if(l>2)for(const q of T)f(q[0],q[1],l*.5,4,q[2]);};for(const [x,l] of [[.33,5],[.66,5],[.84,3],[.16,3]]){g.shadowColor='#7ab0ff';g.shadowBlur=16;g.strokeStyle='#dcecff';f(w*x,h*.30,l,13,1.57);}g.shadowBlur=0;luMonti(g,w,h,h*.94,h*.13,'#1c2440',R,16);},
  terra(g,w){const R=luRnd(12);luLastre(g,w,['#262c40','#4c556e','#454d66','#565f78','#3e465e'],R,12);luMacchie(g,w,46,['rgba(150,180,225,.35)'],10,40,R);},
  metti(a,L){a('torre',{p:[0,0,-2.2],k:.86});luCoppia(a,'palo',3.05,-2.4,.2,1.08);a('rovina',{p:[-5.0,0,-3.7],r:[0,.35,0],k:1.15});a('rovina',{p:[5.2,0,-4.1],r:[0,2.8,0],k:1.2});
    // il lampo: il cielo schiarisce per un attimo, ogni tanto
    let q=3,f=0;L.anim.push(dt=>{if((q-=dt)<0){q=rand(4,9);f=1;}f=Math.max(0,f-dt*2.6);L.cielo.material.color.setScalar(1+f*f*.75);hemi.intensity=.46+f*f*.5;});},
  aria:['pioggia',130,[0xa8c4f0,0x7a98cc],.055],luci:luLuci(0xe4ecff,[0,5.6,-7.6,0x9ac8ff],.95,0x9ac8ff,.50)};

LUO.ninja={f:[0x1f3a44,12,40],sole:[0x86b0b8,.46,.34,0xffc8b8],
  cielo(g,w,h){const R=luRnd(113);luGrad(g,w,h,[[0,'#081420'],[.45,'#12303c'],[.75,'#285458'],[1,'#3c6a62']]);luStelle(g,w,h*.7,110,R);luDisco(g,w*.625,h*.40,56,'#e0503c','rgba(255,90,60,.36)');luCrateri(g,w*.625,h*.40,56,'rgba(176,52,44,.55)');for(const [x,y,r] of [[.64,.46,54],[.34,.44,50],[.48,.58,60]])luNube(g,x*w,y*h,r,'rgba(24,50,58,.60)',R);luMonti(g,w,h,h*.88,h*.16,'#183840',R,10);
    for(const [c,n] of [['#1c444a',46],['#12323a',30]]){g.strokeStyle=c;for(let i=0;i<n;i++){const x=(i+R())*w/n;g.lineWidth=5+R()*4;g.beginPath();g.moveTo(x,h);g.quadraticCurveTo(x+6,h*.7,x+(R()-.5)*50,h*(.50+R()*.2));g.stroke();}}},
  terra(g,w){const R=luRnd(14);g.fillStyle='#34483e';g.fillRect(0,0,w,w);luMacchie(g,w,420,['#3c5446','#2c3e36','#46604c','#4c5448'],6,30,R);for(let i=0;i<60;i++){const y=w/2-30-R()*w*.46,x=w/2+(R()-.5)*150;g.fillStyle=R()<.5?'#6a7480':'#5a6470';g.beginPath();g.ellipse(x,y,15+R()*13,10+R()*7,R(),0,TAU);g.fill();}},
  metti(a){a('casa',{p:[0,0,-2.4],k:.86});luCoppia(a,'bambu',4.7,-3.5,.2,1.05,1.12);a('bambu',{p:[-7.2,0,-5.2],r:[0,1.2,0],k:1.2});a('bambu',{p:[7.2,0,-5.6],r:[0,2,0],k:1.2});a('palo',{p:[-3.2,0,-2.3],r:[0,.3,0],k:1.08});a('lanterna',{p:[3.05,0,-2.4],k:.95});},
  aria:['petali',40,[0x7ab87a,0xa8cc80,0x5a9a68],.085],luci:luLuci(0xfff0e4,[0,2.2,-7.4,0xffb050],.60,0xffa050,.38,.95)};

LUO.paladino={f:[0xc09a78,15,48],sole:[0xb8b0d0,.42,.34,0xffd8a8],
  cielo(g,w,h){const R=luRnd(127);luGrad(g,w,h,[[0,'#3a3a6c'],[.40,'#6a5c8c'],[.64,'#b8887c'],[.82,'#e4b478'],[1,'#d09c70']]);for(let i=0;i<9;i++){const a=(i-4)*.20;g.fillStyle='rgba(255,226,160,.10)';g.beginPath();g.moveTo(w*.5,h*.62);g.lineTo(w*.5+Math.sin(a-.05)*w,h*.62-Math.cos(a-.05)*w);g.lineTo(w*.5+Math.sin(a+.05)*w,h*.62-Math.cos(a+.05)*w);g.fill();}for(let i=0;i<22;i++){const y=h*(.42+R()*.5);luNube(g,R()*w,y,46+R()*34,y>h*.7?'rgba(250,206,150,.45)':'rgba(226,166,150,.38)',R);}},
  terra(g,w){const R=luRnd(15);luLastre(g,w,['#8a6c44','#c4bab2','#b4aaa6','#ccc2b8','#a89e9e'],R,11);const q=w/2;g.strokeStyle='#c89a48';for(const r of [.30,.52,.86]){g.lineWidth=9;g.beginPath();g.arc(q,q,q*r,0,TAU);g.stroke();}},
  metti(a){a('abside',{p:[0,0,-2.0],k:.90});luCoppia(a,'angelo',4.15,-3.2,.42,1.18);luCoppia(a,'candelabro',2.85,-2.3,.2,.98);},
  aria:['pulviscolo',80,[0xffe8a8,0xfff6dc],.06],luci:luLuci(0xf0f0ff,[0,3.0,-7.4,0xffc060],.35,0xffd090,.24,.42)};

LUO.astromante={f:[0x2a2058,13,44],sole:[0xa89ae0,.48,.36,0xe0d0ff],
  cielo(g,w,h){const R=luRnd(139);luGrad(g,w,h,[[0,'#07061c'],[.5,'#1a1244'],[.85,'#3c2470'],[1,'#5a3a88']]);
    // la via lattea in diagonale e due nebulose
    for(let i=0;i<260;i++){const u=R(),d=(R()+R()+R()-1.5)*.16,x=u*w,y=h*(.72-.42*u+d),r=10+R()*34,G_=g.createRadialGradient(x,y,0,x,y,r),c=['150,110,255','255,130,200','110,170,255'][i%3];G_.addColorStop(0,`rgba(${c},.13)`);G_.addColorStop(1,`rgba(${c},0)`);g.fillStyle=G_;g.fillRect(x-r,y-r,r*2,r*2);}
    for(let i=0;i<520;i++){const u=R(),d=(R()+R()+R()-1.5)*.20;g.fillStyle=`rgba(255,${225+R()*30|0},255,${.3+R()*.7})`;const s=R()<.1?3:2;g.fillRect(u*w,h*(.72-.42*u+d),s,s);}luStelle(g,w,h*1.3,220,R);
    g.strokeStyle='rgba(190,210,255,.55)';g.lineWidth=2;for(const K of [[[.29,.42],[.33,.36],[.37,.41],[.41,.37],[.40,.47]],[[.60,.36],[.64,.42],[.69,.39],[.67,.49],[.62,.50]]]){g.beginPath();K.forEach((p,i)=>g[i?'lineTo':'moveTo'](p[0]*w,p[1]*h));g.stroke();for(const p of K){g.fillStyle='#fff';g.fillRect(p[0]*w-3,p[1]*h-3,6,6);}}},
  terra(g,w){const R=luRnd(16),q=w/2;g.fillStyle='#221c48';g.fillRect(0,0,w,w);luMacchie(g,w,200,['#282154','#1e183f','#2e265e'],14,50,R);g.strokeStyle='#b08a48';for(const r of [.32,.50,.70,.92]){g.lineWidth=5;g.beginPath();g.arc(q,q,q*r,0,TAU);g.stroke();}g.lineWidth=3;for(let i=0;i<24;i++){const a=i/24*TAU;g.beginPath();g.moveTo(q+Math.cos(a)*q*.70,q+Math.sin(a)*q*.70);g.lineTo(q+Math.cos(a)*q*.92,q+Math.sin(a)*q*.92);g.stroke();}g.fillStyle='#ffe9a0';for(let i=0;i<90;i++){const a=R()*TAU,r=q*(.3+R()*.68);g.fillRect(q+Math.cos(a)*r,q+Math.sin(a)*r,5,5);}},
  metti(a,L){a('cupola',{p:[0,0,-2.4],k:.80});luCoppia(a,'sfera',3.2,-2.4,.3,1.08);const G_=[a('pianeta',{p:[-5.6,4.9,-7.0],r:[.35,0,.30],k:.95}),a('pianeta',{p:[6.2,5.6,-9.0],r:[.5,.4,-.35],k:.60,col:{bocca:0x6ab8d8,stoffa3:0x3a78b0,oro:0xb8a8ff}}),a('isola',{p:[-4.7,2.2,-4.0],k:.95}),a('isola',{p:[4.9,2.8,-4.6],r:[0,2,0],k:1.05}),a('isola',{p:[-7.4,3.6,-7.4],r:[0,1,0],k:1.1})],y0=G_.map(o=>o.position.y);
    L.anim.push((dt,t)=>G_.forEach((o,i)=>{o.position.y=y0[i]+Math.sin(t*.6+i*1.7)*(i<2?.08:.16);o.rotation.y+=dt*(i<2?.22:.10);}));},
  aria:['fuochi',60,[0xffe9a0,0xb8a8ff,0xffffff],.075],luci:luLuci(0xf0e8ff,[0,2.6,-7.0,0xffd880],.65,0xb098ff,.42)};
