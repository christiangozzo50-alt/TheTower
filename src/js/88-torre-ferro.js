/* =========================================================
   LA TORRE DI FERRO: la seconda torre, ai tempi della rivoluzione industriale. Si apre battendo il piano 100 della prima.
   Non tocca la Torre dei Re: quando si entra si cambiano le tabelle (zone, nemici, guardiani, frasi) e quando si esce tornano com'erano.
   Gli abitanti si comportano come i loro antenati medievali ma hanno corpo, nome e suoni loro: eroi/c_automi · arredi: eroi/c_ferro.
   Per ora c'è l'esempio completo della prima zona (piani 1-5): finché T2.pronta è false nel gioco pubblicato non si vede.
   ========================================================= */
const T2={on:false,scelta:false,pronta:false,piani:5,anim:[],vap:[]};
const T2_ZONE=[
  {name:'Filanda',             wall:'#80432f',mortar:'#24150f',floor:'#50545c',light:0xffb45a,accent:0x2f6a5c,sky:['#4a3a34','#d09a5a']},
  {name:'Fonderia',            wall:'#5c3a30',mortar:'#1a100c',floor:'#3e3a3a',light:0xff8a3a,accent:0x8a2a1a,sky:['#2a1a18','#c8602a']},
  {name:'Stazione',            wall:'#6a5a48',mortar:'#221a12',floor:'#565a60',light:0xffd08a,accent:0x7a2a2a,sky:['#38404a','#a8a090']},
  {name:'Miniera',             wall:'#4a4642',mortar:'#161412',floor:'#38342e',light:0xffc46a,accent:0x6a5a2a,sky:['#16161c','#3a3a44']},
  {name:'Arsenale',            wall:'#4c5a66',mortar:'#141a20',floor:'#4a4e54',light:0xffe0a8,accent:0x2a4a6a,sky:['#2a3a4a','#8aa0a8']},
  {name:'Serra di vetro',      wall:'#4a6a58',mortar:'#14221a',floor:'#5a5a50',light:0xe8ffb0,accent:0x3a7a3a,sky:['#3a5a5a','#b8d0a0']},
  {name:'Centrale elettrica',  wall:'#4a4858',mortar:'#14121c',floor:'#44464e',light:0x9ad8ff,accent:0x2a5a8a,sky:['#141a2c','#4a6a9a']},
  {name:'Torre dell\'orologio',wall:'#6a5638',mortar:'#20180c',floor:'#4e4638',light:0xffdc8a,accent:0x8a6a2a,sky:['#241c30','#9a6a5a']},
  {name:'Grande Esposizione',  wall:'#7a6a70',mortar:'#241c20',floor:'#6a5048',light:0xfff0c8,accent:0x8a2a4a,sky:['#2a2038','#8a5a7a']},
  {name:'Ciminiera',           wall:'#3c3a40',mortar:'#0e0c10',floor:'#34343a',light:0xff7a3a,accent:0x5a2a1a,sky:['#0c0a10','#5a2a1e']},
].map(z=>Object.assign({stars:0,clouds:false,decor:'ferro',ferro:1},z));
const T2_NOMI={slime:'Morchia',guard:'Automa',mage:'Lampista',bat:'Corvo meccanico'},T2_DA={slime:1,guard:1,bat:2,mage:3};
const T2_BOSS=[[5,'golem','Il Capofficina',0xff9a3a,{adds:'bat'}]];
const T2_FRASI={5:['Padrone della prima sirena','Il turno è cominciato. E tu sei in ritardo.']};
const T2_SANGUE={slime:[0x2a2430,0x12101a],guard:[0xffb45a,0x3c4048],mage:[0xffc46a,0x2f4a52],bat:[0xffb45a,0x8d949e],golem:[0xffb45a,0x5a2018]};
/* ---------- scambio delle tabelle ---------- */
const T1={z:ZONES.slice(),b:BOSS_LIST.slice(),n:Object.assign({},TYPE_NAMES),da:Object.fromEntries(Object.keys(TYPES).map(k=>[k,TYPES[k].from])),fr:BOSS_INTRO[5],s:Object.fromEntries(Object.keys(T2_SANGUE).map(k=>[k,BLOOD[k]])),me:{}};
for(const k of ['guard','mage','bat','golem'])T1.me[k]=MAT_E[k];
const t2Carica=()=>Promise.all([cvCarica('automi'),cvCarica('ferro'),cvCarica('melma')]);
function t2Scorte(){for(const t in T2_NOMI){OPT.tpl.delete(t);for(const q of FPOOL.m.get(t)||[])disposeObj(q.root);FPOOL.m.delete(t);}PRONTI.boss=null;}
function t2Metti(on){if(on===T2.on)return;T2.on=on;T2.anim=[];T2.vap=[];
  ZONES.splice(0,ZONES.length,...(on?T2_ZONE:T1.z));for(const k in zoneCache)delete zoneCache[k];G.zoneBuilt=-1;
  BOSS_LIST.splice(0,BOSS_LIST.length,...(on?T2_BOSS:T1.b));BOSS_INTRO[5]=on?T2_FRASI[5]:T1.fr;
  for(const k in TYPE_NAMES)if(T2_NOMI[k])TYPE_NAMES[k]=on?T2_NOMI[k]:T1.n[k];if(on)Object.assign(TYPE_NAMES,T2_NOMI);else for(const k in T2_NOMI)if(!(k in T1.n))delete TYPE_NAMES[k];
  for(const k in TYPES)TYPES[k].from=on?(T2_DA[k]||999):T1.da[k];for(const k in T2_SANGUE)BLOOD[k]=on?T2_SANGUE[k]:T1.s[k];
  for(const k in T1.me)if(on)MAT_E[k]='plate';else if(T1.me[k]===undefined)delete MAT_E[k];else MAT_E[k]=T1.me[k];
  if(on)BOSS_KITS[5]=T2_KIT5;else delete BOSS_KITS[5];t2Scorte();
  for(const l of T2.lampade||[])l.visible=on;if(on&&!T2.lampade)T2.lampade=towerTorches.map(t=>{const g=arr(towerG,'ferro.lampione',{p:[t.flame.position.x,t.flame.position.y-.44,t.flame.position.z-.46],k:1.25});return g;});}
/* ---------- muri, pavimenti e cielo ---------- */
const _mbT2=makeBrick;makeBrick=function(z){if(!z.ferro)return _mbT2(z);const [c,g]=cv(256,256);g.fillStyle=z.mortar;g.fillRect(0,0,256,256);
  for(let r=0;r<14;r++){const off=r%2?16:0;for(let i=-1;i<9;i++){const b=Math.random();g.fillStyle=shade(z.wall,b<.08?.55:b<.16?1.25:rand(.82,1.10));g.fillRect(i*32+off+1,r*16+1,30,14);g.fillStyle='rgba(255,255,255,.07)';g.fillRect(i*32+off+1,r*16+1,30,2);g.fillStyle='rgba(0,0,0,.20)';g.fillRect(i*32+off+1,r*16+13,30,2);}}
  // una cintura di ghisa con i rivetti ogni quattro metri
  g.fillStyle='#22252b';g.fillRect(0,224,256,32);g.fillStyle='#3c4048';g.fillRect(0,227,256,25);g.fillStyle='rgba(255,255,255,.12)';g.fillRect(0,227,256,3);for(let i=0;i<8;i++){g.fillStyle='#1a1c20';g.fillRect(i*32+11,235,10,10);g.fillStyle='#6a707a';g.fillRect(i*32+12,235,7,7);}
  for(let i=0;i<5;i++){const x=rand(0,250),gr=g.createLinearGradient(0,20,0,200);gr.addColorStop(0,'rgba(0,0,0,.26)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x,0,rand(4,14),200);}
  grime(g,256,256,900,.16);return tex(c,.24,.25);};
const _mfT2=makeFloor;makeFloor=function(z){if(!z.ferro)return _mfT2(z);const [c,g]=cv(256,256);g.fillStyle='#15161a';g.fillRect(0,0,256,256);
  for(let r=0;r<2;r++)for(let i=0;i<2;i++){const x=i*128+2,y=r*128+2;g.fillStyle=shade(z.floor,rand(.88,1.08));g.fillRect(x,y,124,124);g.fillStyle='rgba(255,255,255,.10)';g.fillRect(x,y,124,3);g.fillStyle='rgba(255,255,255,.085)';for(let a=0;a<7;a++)for(let b=0;b<7;b++){g.save();g.translate(x+14+a*16,y+14+b*16);g.rotate((a+b)%2?.8:-.8);g.fillRect(-5,-1.5,10,3);g.restore();}
    for(const [a,b] of [[7,7],[117,7],[7,117],[117,117]]){g.fillStyle='#1a1c20';g.fillRect(x+a-4,y+b-4,8,8);g.fillStyle='#8a909a';g.fillRect(x+a-3,y+b-4,5,5);}}
  for(let i=0;i<9;i++){g.fillStyle=`rgba(150,70,30,${rand(.06,.18)})`;g.beginPath();g.ellipse(rand(0,256),rand(0,256),rand(8,28),rand(5,14),0,0,TAU);g.fill();}grime(g,256,256,600,.18);return tex(c,10,2);};
const _msT2=makeSky;makeSky=function(z){if(!z.ferro)return _msT2(z);const [c,g]=cv(128,200);g.beginPath();g.moveTo(8,200);g.lineTo(8,62);g.arc(64,62,56,Math.PI,0);g.lineTo(120,200);g.closePath();g.save();g.clip();
  const gr=g.createLinearGradient(0,0,0,200);gr.addColorStop(0,z.sky[0]);gr.addColorStop(1,z.sky[1]);g.fillStyle=gr;g.fillRect(0,0,128,200);g.fillStyle='rgba(255,226,170,.55)';g.beginPath();g.arc(84,104,15,0,TAU);g.fill();
  for(let i=0;i<16;i++){g.fillStyle=`rgba(40,30,30,${rand(.06,.16)})`;g.beginPath();g.ellipse(rand(0,128),rand(20,130),rand(18,42),rand(5,13),0,0,TAU);g.fill();}
  // tetti a dente di sega e ciminiere che fumano
  const citta=(y,col,n)=>{g.fillStyle=col;for(let i=0;i<n;i++){const x=i*(128/n)+rand(-4,4),h=rand(40,84),w=rand(6,10);g.fillRect(x,y-h,w,h+90);g.fillRect(x-1.5,y-h,w+3,4);for(let k=0;k<6;k++){g.globalAlpha=.16;g.beginPath();g.arc(x+w/2+k*7+rand(-2,2),y-h-5-k*6,4+k*2.4,0,TAU);g.fill();g.globalAlpha=1;}}g.beginPath();g.moveTo(0,200);for(let x=0;x<=128;x+=16){g.lineTo(x,y-14);g.lineTo(x+16,y);}g.lineTo(128,200);g.fill();};
  citta(152,'#5a4640',4);citta(174,'#2c2224',3);g.fillStyle='#ffcf7a';for(let i=0;i<9;i++)g.fillRect(rand(6,118),rand(178,194),3,4);g.restore();g.lineWidth=4;g.strokeStyle='#14161c';g.beginPath();g.moveTo(8,200);g.lineTo(8,62);g.arc(64,62,56,Math.PI,0);g.lineTo(120,200);g.stroke();return new THREE.CanvasTexture(c);};
/* ---------- la filanda ---------- */
// le posizioni sono quelle vere della stanza: buildLevel poi le allarga come per le stanze vecchie, quindi qui si fa il conto al contrario
const t2X=x=>(x+HALF)/DSC-18;
function t2Arredi(f){const L=levelGroup,A=(n,o)=>{o.p=[t2X(o.p[0]),o.p[1],o.p[2]];return arr(L,'ferro.'+n,o);},boss=isBossFloor(f),R=x=>x+rand(-.35,.35),gira=(g,v)=>G.props.push({o:g,spin:v,ax:'z'}),q=f%2;
  for(const x of WIN_X)A('ghisa',{p:[x,7.03,-3.10],k:[1.0,1.0,1]});
  for(const x of [-22.4,-5.2,18.9])A('pilastro',{p:[x,0,-2.86]});
  for(const x of [-29.4,5.4,23.4])A('tuboV',{p:[x,0,-2.95],k:[1,2.1,1]});for(let i=-5;i<5;i++)A('tuboO',{p:[i*6+1,11.9,-2.85]});
  // treno di ingranaggi che gira insieme: denti e velocità in proporzione
  const treno=(x,y,s,k)=>{k=k||1;gira(A('ruota',{p:[x,y,-2.98],k}),.5*s);gira(A('ruotina',{p:[x+2.16*k,y+.62*k,-2.94],r:[0,0,.12],k}),-.5*s*22/14);gira(A('ruotina',{p:[x-1.55*k,y-1.62*k,-2.94],r:[0,0,.3],k}),-.5*s*22/14);};
  const ventola=(x,y,v)=>{const g=A('gabbiaventola',{p:[x,y,-3.0]});G.props.push({o:arr(g,'ferro.ventola',{}),spin:v,ax:'z'});};
  const caldaia=(x,k)=>{A('caldaia',{p:[x,0,-2.3],k:k||1});T2.vap.push([x+1.36*(k||1),.35,-2.1,2.6]);};
  const maglio=x=>{A('maglio',{p:[x,0,-2.35]});T2.anim.push({o:A('magliotesta',{p:[x,1.1,-2.32]}),x,f:f*.37});};
  if(boss){treno(-1.6,8.4,1,1.25);gira(A('ruota',{p:[-17.6,8.3,-3.0],k:1.2}),-.42);caldaia(-15.2,1.15);caldaia(16.8,1.15);A('quadro',{p:[-8.3,6.4,-3.06]});A('quadro',{p:[2.6,5.2,-3.06]});ventola(-21,3.6,5);ventola(21.2,8.8,5);}
  else if(q){treno(-.8,8.6,1);caldaia(-15.6);maglio(17.2);A('quadro',{p:[1.2,5.5,-3.06]});ventola(22.2,9.2,3.4);}
  else{treno(-18.2,8.6,-1);caldaia(17.1);maglio(.9);A('quadro',{p:[-21.2,5.4,-3.06]});ventola(2.4,9.3,3.4);}
  const posti=boss?[-27.5,9.4,24]:q?[-27.6,-24,-8.6,8.4,12.6,21.4]:[-27.6,-19.6,-9.4,8.4,12.8,21.4];posti.forEach((x,i)=>{const k=(i+f)%3;if(k===0){A('cassa',{p:[R(x),0,-2.3],r:[0,rand(-.3,.3),0]});A('cassa',{p:[x+.2,.90,-2.4],r:[0,rand(-.5,.5),0],k:.8});A('cassa',{p:[x+1.15,0,-2.2],r:[0,rand(-.3,.3),0],k:.86});}
    else if(k===1){A('balla',{p:[x-.3,0,-2.25]});A('balla',{p:[x+1.05,0,-2.35],r:[0,.3,0]});A('balla',{p:[x+.4,.68,-2.35],r:[0,-.15,0]});}else A('carrello',{p:[R(x),0,-2.1],r:[0,rand(-.12,.12),0]});});
  for(const x of [-13.6,-2.6,10.8])G.props.push({o:A('gancio',{p:[x,CEIL-.2,-1.9]}),swing:.05});
  // barili: quelli veri, da rompere, restano
  const wood=toon(0x5a4030),metal=toon(0x3c4048);for(const x of [-14.6,2.4,9.9])if(Math.random()<.7)addBarrel(x+rand(-.5,.5),-2.05,wood,metal);
  const z=ZONES[zoneIndex(f)];roomLight.color.setHex(boss?bossFor(f).color:z.light);roomLight.intensity=boss?1:.42;}
const _rvT2=riempiVuoti;riempiVuoti=function(){if(T2.on)return;return _rvT2.apply(this,arguments);};
const _bdT2=buildDecor;buildDecor=function(f){if(!T2.on||G.tutorial||G.pvp)return _bdT2.apply(this,arguments);T2.anim=[];T2.vap=[];return t2Arredi(f);};
// il maglio batte, i tubi sfiatano
function t2Tick(dt){if(!T2.on||G.scene!=='tower')return;const t=G.time;for(const m of T2.anim){const u=(t*.42+m.f)%1,y=u<.72?easeInOutCubic(u/.72):1-Math.pow((u-.72)/.10,2);m.o.position.y=1.08+Math.max(0,u>.82?0:y)*1.25;if(u>.82&&!m.giu){m.giu=1;burst(m.x,1.05,0xffb45a,9,4,2,.2,-2);if(Math.abs(P.x-m.x)<9&&!G.safe){shake(.06);}}if(u<.7)m.giu=0;}
  for(const v of T2.vap){v[4]=(v[4]||rand(0,v[3]))-dt;if(v[4]<0){v[4]=v[3]*rand(.7,1.5);v[5]=.5;}if(v[5]>0){v[5]-=dt;burst(v[0]+rand(-.1,.1),v[1],0xdfe4e8,2,1.2,3.2,-.35,v[2]);}}}
const _upT2=update;update=function(dt){const r=_upT2.apply(this,arguments);t2Tick(dt);return r;};
/* ---------- gli abitanti ---------- */
const T2_COL={mt:{acciaio:.4,acciaio2:.35,oro:.55,stoffa3:.45}};
function t2Corpo(s,k){if(!s.ev)evSpoglia(s,'automa',null);s.ev=null;s.segs=null;s.tick=null;s.cape=null;s.evOk=true;s.cvPadre=s.rig.model;return s;}   // la pelle sta sotto il modello: quando il nemico si specchia per girarsi, si specchia anche lei
const t2Arti=(m,R,p)=>{R.arms.forEach((a,i)=>{const sx=i?1:-1;m(a.sh,p+'braccio',{sx});m(a.el,p+'avamb',{sx});});};
const T2_F={
  guard(b){const s=t2Corpo(b()),R=s.rig;return cvVesti(s,'automi',T2_COL,'automa',new Set(),m=>{m(R.pelvis,'a_bacino');m(R.torso,'a_busto');m(R.head,'a_testa',{k:1/(R.head.scale.x||1)});t2Arti(m,R,'a_');R.legs.forEach((l,i)=>{const sx=i?1:-1;m(l.hip,'a_coscia',{sx});m(l.knee,'a_stinco',{sx});m(l.foot,'a_piede',{sx});});const c=m(R.arms[0].wr,'a_chiave',{p:[0,-.08,0]});if(c)c.rotation.x=Math.PI;});},
  mage(b){const s=t2Corpo(b()),R=s.rig,tieni=new Set([s.orb,s.circle].filter(Boolean));if(s.circle)s.circle.traverse(o=>tieni.add(o));if(s.orb){s.orb.traverse(o=>tieni.add(o));s.orbM.color.setHex(0xffb45a);s.orbM.emissive&&s.orbM.emissive.setHex(0xff9a3a);}
    return cvVesti(s,'automi',T2_COL,'lampista',tieni,m=>{m(R.pelvis,'l_cappotto');m(R.torso,'l_busto');m(R.head,'l_testa',{k:1/(R.head.scale.x||1)});t2Arti(m,R,'l_');m(R.arms[0].wr,'l_asta',{p:[0,-.06,0]});});},
  bat(b){const s=b();s.tick=null;return cvVesti(s,'automi',T2_COL,'corvo',new Set(),m=>{m(s.body,'c_corpo');(s.wings||[]).forEach((g,i)=>m(g,'c_ala',{sx:i%2?1:-1}));});},
  slime(b){const s=b();s.blob.material.color.setHex(0x1d1a26);if(s.blob.material.emissive){s.blob.material.emissive.setHex(0x1a1630);s.blob.material.emissiveIntensity=.5;s.blob.material.userData.baseE=s.blob.material.emissive.clone();s.blob.material.userData.baseI=.5;}
    if(avPezzo('automi.m_bulloni')){const P_=Object.assign({mt:T2_COL.mt},CV_PAL.automi,{});const g=new THREE.Group();s.blobG.add(g);avMesh(avPezzo('automi.m_bulloni'),P_,'ferraglia',g,s.cvMat);}return s;}};
for(const t in T2_F){const b=BUILD[t];BUILD[t]=function(){if(!T2.on||!CV_PAL.automi)return b.apply(this,arguments);try{return T2_F[t](()=>b.apply(this,arguments));}catch(e){console.warn('automa',t,e);return b.apply(this,arguments);}};}
{const b=BOSSB.golem;BOSSB.golem=function(d){const s=b.apply(this,arguments);if(!T2.on||!CV_PAL.automi)return s;try{s.sculpt=1;const r=cvVesti(s,'automi',T2_COL,'capo',new Set(s.core?[]:[]),m=>{m(s.body,'b_bacino',{p:[0,1.42,0]});m(s.torso,'b_busto');m(s.head,'b_testa',{k:1.12});m(s.arms[0],'b_maglio',{sx:-1});m(s.arms[1],'b_tenaglia');s.legs.forEach((l,i)=>m(l,'b_gamba',{sx:i?1:-1}));});if(!s.core||!s.core.emissive)s.core=s.cvMat;return r;}catch(e){console.warn('capofficina',e);return s;}};}
/* ---------- il Capofficina: tre mosse sue, più il fischio quando si arrabbia ---------- */
const t2Vapore=(e,x,w,mul)=>{sfx('boom');for(let k=0;k<3;k++)burst(x+rand(-w/3,w/3),.3+k*.8,0xe4ecf0,9,3,9,-.2);bkCol(e,x,w,mul,0xe4ecf0,'burn');};
const T2_KIT5=[
  {n:'Colpo di maglio',p:'slamWind',w:.6,r:1,f(e,d,sp,rg){shake(.6);sfx('slam');e.landT=.25;const x0=e.x+e.face*2.4;burst(x0,.2,0xffb45a,30,9,3);bkAoe(()=>{if(!P.dead&&Math.abs(P.x-x0)<2+P.w/2&&P.y<2.4)hurtPlayer(e.dmg*1.25,x0,null);});for(const s of [-1,1])bkShock(e,x0+s*1.2,s*11,.7,{h:1.2});if(rg)bkLater(.45,()=>{if(e.dead)return;shake(.4);sfx('slam');for(const s of [-1,1])bkShock(e,x0+s*1.2,s*14,.6,{h:.9});});}},
  {n:'Sfiato di vapore',p:'volleyWind',w:.5,r:1.1,f(e,d,sp,rg){sfx('zap');const n=rg?7:5,pari=Math.random()<.5?0:1;for(let i=0;i<n;i++){const x=bkX(P.x+(i-(n-1)/2)*3.1);bkWarn(x,1.7,.75+((i+pari)%2)*.6,()=>{if(!e.dead)t2Vapore(e,x,1.7,.8);},0xe4ecf0);}}},
  {n:'Nastro trasportatore',p:'chargeWind',w:.5,r:1.6,f(e,d){sfx('roar');e.pull={t:1.7,f:6.2};bkSeq(e,9,.19,i=>{const s=P.x>=e.x?1:-1,x=bkX(e.x+s*rand(5,13));bkP(e,'bone',x,CEIL-.5,-s*2,-9,.45,{g:16,w:.6,h:.6,life:1.6});if(i%3===0)sfx('arrow');});bkLater(1.75,()=>{if(e.dead)return;shake(.6);sfx('boom');fxRing(e.x,.1,0,0xffb45a,4.6,.5);bkAoe(()=>{if(!P.dead&&Math.abs(P.x-e.x)<3.6&&P.y<2.6)hurtPlayer(e.dmg*1.2,e.x,null);});});}},
];
const _ubT2=updBoss;updBoss=function(e,dt){if(T2.on&&e.def&&e.def.floor===5&&!e.fischio&&e.hp<e.maxHp*.6&&e.state==='move'){e.fischio=1;sfx('legend');popNum(e.x,e.y+e.h+1.2,'Fischio di fine turno!','crit');for(const s of [-1,1]){burst(e.x+s*.5,e.y+4.4,0xe4ecf0,24,3,8,-.2);spawnEnemy('guard',{x:bkX(e.x+s*4),summon:true});}}return _ubT2.apply(this,arguments);};
/* ---------- quanto è dura: comincia dove finisce la prima torre ---------- */
const T2_F0=70,_seT2=spawnEnemy;spawnEnemy=function(t,o){const e=_seT2.apply(this,arguments);if(e&&T2.on&&!T2.facile&&!e.t2){e.t2=1;const f=G.floor,a=hpMul(f+T2_F0)/hpMul(f)*crowdK(f+T2_F0)/crowdK(f),b=dmgMul(f+T2_F0)/dmgMul(f)*(1+(crowdK(f+T2_F0)-1)*.5)/(1+(crowdK(f)-1)*.5);e.hp*=a;e.maxHp*=a;e.dmg*=b;}return e;};
/* ---------- entrare e uscire ---------- */
const _srT2=startRun;startRun=function(){const si=!!T2.scelta&&!G.hordeNext&&!G.pvp&&!MP.live();t2Metti(si);return _srT2.apply(this,arguments);};
const _ecT2=enterCellar;enterCellar=function(){const r=_ecT2.apply(this,arguments);t2Metti(false);return r;};
const _rrT2=resumeRun;resumeRun=function(){T2.scelta=false;return _rrT2.apply(this,arguments);};
const _nfT2=nextFloor;nextFloor=function(){if(T2.on&&G.floor>=T2.piani){T2.scelta=false;toast('Torre di Ferro','L\'anteprima finisce qui: il resto è in costruzione');enterCellar();G.state='cellar';G.fadeTarget=0;return;}return _nfT2.apply(this,arguments);};
// aperta a chi ha battuto il piano 100 (e solo quando la torre sarà pronta)
const t2Aperta=()=>T2.pronta&&(STATS.wins>0||STATS.best>=TOP_FLOOR);
