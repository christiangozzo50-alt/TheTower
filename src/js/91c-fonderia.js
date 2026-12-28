/* =========================================================
   LA FONDERIA (piani 111-120): altiforni, convertitori che si inclinano, siviere piene che viaggiano sotto il soffitto.
   - Pericolo della zona: le colate. Una bocca sul soffitto gocciola, poi versa metallo fuso: brucia te e anche i nemici che ci sono sotto.
   - Nemici nuovi: il Crogiolo (dal 111) lancia metallo e, da vicino, si rovescia; il Tizzone (dal 112) rotola addosso, scoppia e lascia brace.
   - Guardiano del 120: l'Altoforno, lento e devastante. Dopo ogni mossa si ferma a sfiatare: è il momento di colpirlo.
   Forme: eroi/c_fonderia (programma: modelli/oggetti/fonderia.py).
   ========================================================= */
const FON={gru:[],pere:[],pozze:[],col:0xff7a1e};
const fonQui=f=>T2.on&&f>110&&f<=120,fonPronta=()=>AV.dati.has('fonderia.forno');
/* ---------- la stanza ---------- */
function fonderiaStanza(f){const L=levelGroup,A=(n,o)=>{const X=o.p[0];o.p=[t2X(X),o.p[1],o.p[2]];const g=arr(L,n.includes('.')?n:'fonderia.'+n,o);if(o.w)g.userData.mob=[o.c==null?X:o.c,o.w];return g;},boss=isBossFloor(f),q=f%3,R=x=>x+rand(-.25,.25);
  for(const x of WIN_X)A('ferro.ghisa',{p:[x,7.03,-3.10]});for(const x of [-22.4,-5.2,18.9])A('ferro.pilastro',{p:[x,0,-2.86]});
  A('ferro.tuboV',{p:[-29.6,0,-2.95],k:[1,2.1,1]});A('ferro.tuboV',{p:[24.4,0,-2.95],k:[1,2.1,1]});
  // la gru: un binario lungo quanto la sala e due siviere piene che vanno e vengono
  const YR=CEIL-.75;for(let i=-5;i<5;i++)A('rotaia',{p:[i*6+1,YR,-2.05]});
  for(const [x,a,b,v] of boss?[[-15,-24,-9,.55],[13,8,22,.5]]:[[[-13,8,-19][q],-26,-3,.6],[[16,20,12][q],4,23,.5]]){const c=A('carrello_gru',{p:[x,YR-.02,-2.05]}),s=A('siviera',{p:[x,YR-.24,-2.05]}),x0=c.position.x,k=t2X(1)-t2X(0);G.props.push({o:c},{o:s});FON.gru.push({c,s,x0,a:(a-x)*k,b:(b-x)*k,v,f:rand(0,6),px:x});}
  const forno=x=>{A('forno',{p:[x,0,-2.35],w:1.9});const m=new THREE.Mesh(new THREE.PlaneGeometry(4.6,3.2),new THREE.MeshBasicMaterial({map:hzSfuma(),color:0xff6a1e,transparent:true,opacity:.30,depthWrite:false,blending:THREE.AdditiveBlending}));m.position.set(t2X(x),1.35,-1.30);m.userData.skipOl=true;m.userData.mob=[x,1.9];L.add(m);G.props.push({o:m});FON.pere.push({al:m,f:rand(0,9)});},
    pera=x=>{A('pera_piede',{p:[x,0,-2.2],w:1.6});const p=A('pera',{p:[x,1.92,-2.2],w:1.6});G.props.push({o:p});FON.pere.push({o:p,x,f:rand(0,8)});},
    S=boss?{fo:[-18.6,14.8],pe:[-12.6],ca:[],li:[9.2,-26],st:[21.8],cb:[],at:[]}:[{fo:[-18.2],pe:[-1.4],ca:[12.3],li:[-13.2,6.3],st:[-26],cb:[21.6],at:[3.0]},{fo:[14.7],pe:[-17.9],ca:[-1.2],li:[-25.8,8.7],st:[4.6],cb:[-11.6],at:[21.8]},{fo:[-1.5],pe:[14.6],ca:[-16.6],li:[-10.6,22],st:[9.4],cb:[-26.4],at:[3.6]}][q];
  S.fo.forEach(forno);S.pe.forEach(pera);for(const x of S.ca)A('canale',{p:[x,0,-1.95],w:2.2});for(const x of S.li)A('lingotti',{p:[R(x),0,-2.15],r:[0,rand(-.15,.15),0],w:.9});for(const x of S.st)A('stampi',{p:[x,0,-2.05],w:1});for(const x of S.cb)A('carbonaia',{p:[x,0,-2.15],w:1.8});for(const x of S.at)A('attrezzi',{p:[x,.45,-3.0],w:1.2});
  if(boss){A('ferro.quadro',{p:[-8.2,5.8,-3.06]});gira_(A('ferro.ruota',{p:[2.2,8.2,-3.0],k:1.25}),.4);gira_(A('ferro.ruotina',{p:[4.9,8.98,-2.94],r:[0,0,.12],k:1.25}),-.4*22/14);}
  else{const g=A('ferro.gabbiaventola',{p:[[8.6,-8.8,-9.2][q],[9.1,8.9,9.3][q],-3.0]});gira_(arr(g,'ferro.ventola',{}),4.2);A('ferro.quadro',{p:[[-8.8,-7.6,19.6][q],5.4,-3.06]});}
  for(const x of [-14.9,11.8])G.props.push({o:A('ferro.gancio',{p:[x,CEIL-.2,-1.5]}),swing:.05});
  const wood=toon(0x5a4030),metal=toon(0x3c4048);for(const x of [-21.4,2.0,17.6])if(Math.random()<.65)addBarrel(t2X(x+rand(-.3,.3)),-1.7,wood,metal);
  const z=ZONES[zoneIndex(f)];roomLight.color.setHex(boss?bossFor(f).color:z.light);roomLight.intensity=boss?.95:.52;}
function gira_(g,v){G.props.push({o:g,spin:v,ax:'z'});return g;}
const _taFo=t2Arredi;t2Arredi=function(f){FON.gru=[];FON.pere=[];if(fonQui(f)&&!isSafeFloor(f)&&fonPronta()){T2.telai=[];return fonderiaStanza(f);}return _taFo.apply(this,arguments);};
function fonTick(dt){const t=G.time;
  for(const g of FON.gru){const u=(Math.sin(t*g.v*.33+g.f)+1)/2,x=g.x0+lerp(g.a,g.b,u),v=(x-g.c.position.x)/Math.max(dt,1e-3);g.c.position.x=g.s.position.x=x;g.r=(g.r||0)+(clamp(-v*.07,-.22,.22)-(g.r||0))*Math.min(1,dt*2.2);g.s.rotation.z=g.r+Math.sin(t*1.9+g.f)*.018;}
  for(const p of FON.pere){if(p.al){p.al.material.opacity=.25+.07*Math.sin(t*7+p.f)+.05*Math.sin(t*17.3+p.f*2);continue;}const c=(t*.11+p.f*.12)%1,k=c<.25?eS(c/.25):c<.6?1:c<.85?1-eS((c-.6)/.25):0;p.o.rotation.x=.10+k*.95;if(k>.9&&Math.random()<.25&&Math.abs(P.x-p.x)<14)burst(p.x+rand(-.2,.2),2.35,Math.random()<.5?0xff8a2e:0xffd070,1,1.5,1,.7,-1.1);}
  for(let i=FON.pozze.length-1;i>=0;i--){const w=FON.pozze[i];w.t+=dt;const u=w.t/w.d,n=Math.min(1,w.t*7),o=u>.75?Math.max(0,(1-u)/.25):1,pu=1+.05*Math.sin(t*7+i);w.a.scale.set(w.r*n,w.r*.58*n,1);w.b.scale.set(w.r*.74*n*pu,w.r*.38*n*pu,1);w.a.material.opacity=.85*o;w.b.material.opacity=.8*o;
    if(Math.random()<.3)burst(w.x+rand(-w.r,w.r)*.8,.1,Math.random()<.5?0xff8a2e:0xffd070,1,1,3,.1);
    if(w.viva&&u<.85&&Math.random()<dt*4.5)fonFiamma(w.x+rand(-w.r,w.r)*.75,rand(.55,1.05),.17);
    if(u>=1||G.scene!=='tower'){scene.remove(w.g);w.a.material.dispose();w.b.material.dispose();FON.pozze.splice(i,1);continue;}
    if(w.dmg&&w.t>.15&&(w.k=(w.k||0)-dt)<=0&&!P.dead&&Math.abs(P.x-w.x)<w.r*.88+P.w/2&&P.y<.9&&!(P.invul>0)){w.k=.55;hurtPlayer(w.dmg,w.x,'burn');}}}
// pozza di metallo o brace a terra; dmg = quanto fa a te (0 = solo da vedere)
const fonGeo=new THREE.CircleGeometry(1,24);fonGeo.userData.keep=true;
function fonPozza(x,r,d,dmg,viva){const m=(c,y)=>{const q=new THREE.Mesh(fonGeo,new THREE.MeshBasicMaterial({color:c,transparent:true,depthWrite:false}));q.rotation.x=-Math.PI/2;q.position.y=y;q.userData.skipOl=true;return q;},g=new THREE.Group(),a=m(0xe8480e,.022),b=m(0xffc050,.032);g.add(a,b);g.position.set(x,0,.05);scene.add(g);if(FON.pozze.length>13)FON.pozze[0].d=0;FON.pozze.push({g,a,b,x,r,d,dmg:dmg||0,viva:viva||dmg>0,t:0});}
const fonVia=()=>{for(const w of FON.pozze){scene.remove(w.g);w.a.material.dispose();w.b.material.dispose();}FON.pozze.length=0;};
const _tkFo=t2Tick;t2Tick=function(dt){_tkFo.apply(this,arguments);if(T2.on)fonTick(dt);else if(FON.pozze.length)fonVia();};
const _sfFo=startFloor;startFloor=function(f){fonVia();const r=_sfFo.apply(this,arguments);fonEntrata();return r;};
/* ---------- le colate dal soffitto ----------
   ciclo di 7 secondi: ferma, gocciola per 1,3 (avviso), versa per 1. In co-op il tempo è quello dell'orologio, come per gli spuntoni. */
const COLA={T:7,A:3.9,V:5.2,F:6.2,R:1.0},colaM=()=>COLA.m||(COLA.m=[0xff6a12,0xffd87a].map(c=>{const m=new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:c===0xff6a12?.95:.95,depthWrite:false});m.userData.keep=true;return m;}));
COLA.g=(()=>{const g=new THREE.CylinderGeometry(1,1.12,1,14,6,true);g.translate(0,-.5,0);g.userData.keep=true;return g;})();
COLA.f=(()=>{const g=new THREE.LatheGeometry([[.62,0],[1,.12],[.94,.30],[.66,.55],[.34,.80],[0,1]].map(p=>new THREE.Vector2(...p)),12);g.userData.keep=true;return g;})();
function buildColata(x){const g=new THREE.Group(),Y=CEIL-.02;g.position.set(x,0,0);levelGroup.add(g);arr(g,'fonderia.bocca',{p:[0,Y,-.1]});arr(g,'fonderia.griglia',{p:[0,0,-.1]});const [M1,M2]=colaM(),c1=new THREE.Mesh(COLA.g,M1),c2=new THREE.Mesh(COLA.g,M2);for(const c of [c1,c2]){c.position.set(0,Y-1.0,-.1);c.visible=false;c.userData.skipOl=true;g.add(c);}c2.position.z=.34;c1.renderOrder=3;c2.renderOrder=4;
  const al=new THREE.Mesh(new THREE.PlaneGeometry(5,3.4),new THREE.MeshBasicMaterial({map:hzSfuma(),color:0xff6a1e,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending}));al.position.set(0,1.45,-1.0);al.userData.skipOl=true;g.add(al);
  const an=new THREE.Mesh(fonGeo,new THREE.MeshBasicMaterial({color:0xff5a1e,transparent:true,opacity:0,depthWrite:false}));an.rotation.x=-Math.PI/2;an.position.set(0,.075,0);an.scale.set(COLA.R+.15,.62,1);an.userData.skipOl=true;g.add(an);return {k:'colata',x,g,c1,c2,al,an,Y:Y-1.0,state:2,hit:null,fase:0};}
const _wzFo=buildWallHz;buildWallHz=function(x,rw){return rw==='colata'?buildColata(x):_wzFo.apply(this,arguments);};
const _phFo=planHazards;planHazards=function(f){let r=_phFo.apply(this,arguments);if(!fonQui(f)||isBossFloor(f)||isSafeFloor(f)||G.horde||!fonPronta())return r;const via=[GATE_X-1,G.entry?G.entry.x:-HALF+3],X=[],n=f>=115?3:2;if(merchant)via.push(merchant.x);
  for(let i=0;i<n;i++)for(let k=0;k<30;k++){const x=lerp(-HALF+6,GATE_X-6,(i+Math.random())/n);if(via.every(u=>Math.abs(u-x)>4)&&X.every(u=>Math.abs(u-x)>5)){X.push(x);break;}}
  r=r.filter(h=>h[0]!=='spuntoni'&&X.every(x=>Math.abs(x-h[1])>(h[0]==='muro'?3.2:2.6)));for(const x of X)r.push(['colata',x,'colata']);if(X.length)ntip('colate','Colate di metallo','Quando una bocca sul soffitto gocciola, sta per versare. Il metallo brucia te ma anche i nemici.');return r;};
const _hhFo=hzHitCheck;hzHitCheck=function(){const H=G.haz;if(!H.some(h=>h.k==='colata'))return _hhFo();G.haz=H.filter(h=>h.k!=='colata');try{return _hhFo();}finally{G.haz=H;}};
function colaTick(h,dt,now){const ph=(((now+h.x*.61)%COLA.T)+COLA.T)%COLA.T,avv=ph>COLA.A&&ph<COLA.V,ver=ph>=COLA.V&&ph<COLA.F,vic=Math.abs(P.x-h.x)<17,t=G.time;
  const w=avv?(ph-COLA.A)/(COLA.V-COLA.A):0;h.an.material.opacity=avv?(.25+.45*w)*(.65+.35*Math.sin(t*(12+w*16))):0;h.al.material.opacity+=((ver?.62:avv?.10+.22*w:.03)-h.al.material.opacity)*Math.min(1,dt*9);
  if(avv&&vic){if(h.fase!==1){h.fase=1;if(audioOk()&&Math.abs(P.x-h.x)<9)note(210,{dur:.5,vol:.035,type:'sawtooth',f2:420});}if(Math.random()<dt*(5+w*26))burst(h.x+rand(-.22,.22),h.Y,Math.random()<.5?0xff8a2e:0xffd070,1,.5,-3,1);if(Math.random()<dt*9)burst(h.x+rand(-.7,.7),.15,0xff8a2e,1,1.2,1.5,.6);}
  if(ver){const u=(ph-COLA.V)/(COLA.F-COLA.V),giu=Math.min(1,u/.16),su=u>.82?(u-.82)/.18:0;if(h.fase!==2){h.fase=2;h.hit=new Set();h.pz=0;if(vic){sfx('boom');if(Math.abs(P.x-h.x)<8)shake(.16);}}
    const y0=h.Y*(1-su*su),l=Math.max(.05,h.Y*giu*giu-(h.Y-y0)),k=(1-su*.35)*(1+.05*Math.sin(t*31));h.c1.visible=h.c2.visible=true;h.c1.position.y=h.c2.position.y=y0;h.c1.scale.set(.46*k,l,.42*k);h.c2.scale.set(.22*(2-k),l,.14);h.c1.rotation.y=t*5;h.c2.rotation.y=-t*7;
    if(giu>=1){if(!h.pz){h.pz=1;fonPozza(h.x,1.35,2.2,0);if(vic)sfx('slam');}if(vic&&Math.random()<dt*40){burst(h.x+rand(-.5,.5),.25,Math.random()<.5?0xff8a2e:0xffe08a,3,6,5,.6);}
      if(!P.dead&&!h.hit.has(P)&&Math.abs(P.x-h.x)<COLA.R*.72+P.w/2&&!(P.invul>0)){h.hit.add(P);G.hurtDa='colata';hurtPlayer(Math.round(S.maxHp*.13),h.x,'burn');G.hurtDa=null;}
      if(!MP.live()||MP.host)for(const e of foes())if(!h.hit.has(e)&&Math.abs(e.x-h.x)<COLA.R*.8+e.w/2){h.hit.add(e);const hf=MP.hitFrom;if(MP.live())MP.hitFrom=-1;try{hzHit(e,e.type==='boss'?weaponDamage()*2:Math.max(weaponDamage()*1.6,e.maxHp*.34),e.x>=h.x?1:-1,{kb:5,ky:6,stun:.7,effect:'fuoco'});}finally{MP.hitFrom=hf;}}}}
  else{h.c1.visible=h.c2.visible=false;if(!avv)h.fase=0;}}
const _htFo=hzTick;hzTick=function(dt){const r=_htFo.apply(this,arguments);if(G.haz&&G.scene==='tower'){const now=Date.now()/1000;for(const h of G.haz)if(h.k==='colata')colaTick(h,dt,now);}return r;};
/* ---------- Crogiolo e Tizzone ---------- */
const FON_MT={mt:{acciaio:.42,acciaio2:.36,oro:.55}},fonSn=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g;};
const fonBuild={
  fungus(s){const N=s.fon={m:fonSn(s.cap,0,.05,0),b:[-1,1].map(q=>fonSn(s.cap,q*.42,.05,.05)),g:[-1,1].map(q=>fonSn(s.g,q*.20,.70,0))};s.g.scale.setScalar(1);
    return cvVesti(s,'fonderia',FON_MT,'crogiolo',new Set(),m=>{m(s.cap,'k_corpo');m(N.m,'k_manico');N.b.forEach((g,i)=>m(g,'k_braccio',{sx:i?1:-1}));N.g.forEach((g,i)=>m(g,'k_gamba',{sx:i?1:-1}));});},
  imp(s){const N=s.fon={r:fonSn(s.g,0,.62,0),f:fonSn(s.g,0,.62,.05)};return cvVesti(s,'fonderia',FON_MT,'tizzone',new Set(),m=>{m(N.r,'t_ruota');m(N.f,'t_faccia');});}};
for(const t in fonBuild){const b=BUILD[t];BUILD[t]=function(){const s=b.apply(this,arguments);if(!T2.on||!CV_PAL.fonderia)return s;try{return fonBuild[t](s);}catch(e){console.warn('fonderia',t,e);return s;}};}
const _syFo=syncEnemy;syncEnemy=function(e,dt){const r=_syFo.apply(this,arguments),N=e.parts&&e.parts.fon;if(!N||e.dead||MOS.on)return r;const t=G.time+(e.seed||0),sp=Math.abs(e.vx||0),w=e.warn>0?clamp(e.warn,0,1):0;
  if(e.type==='imp'){const fu=e.state==='fuse';N.a=(N.a||0)-(e.vx||0)*e.face*dt/.66-(fu?dt*22:sp<.3?dt*.8:0);N.r.rotation.z=N.a;N.f.rotation.z=Math.sin(t*5)*.10+(fu?Math.sin(t*50)*.10:0);N.f.position.y=.62+Math.sin(t*9)*.02;if(!(e.spawnT>0)&&Math.random()<dt*(fu?40:9))burst(e.x+rand(-.35,.35),e.y+.5+rand(0,.5),Math.random()<.5?0xff7a1e:0xffc04a,1,1,2.2,-.2);return r;}
  const mv=sp>.25&&e.onGround!==false,ph=(N.ph=(N.ph||0)+dt*Math.max(3,sp*4.4)),ln=e.castT>0?e.castT/.35:0;
  N.g.forEach((g,i)=>{g.rotation.x=mv?Math.sin(ph+i*Math.PI)*.55:0;});N.b.forEach((g,i)=>{const q=i?1:-1;g.rotation.x=-1.7*w+.9*ln+(mv?-Math.sin(ph+i*Math.PI)*.35:Math.sin(t*2+i)*.06);g.rotation.z=q*(.12+.35*w);});
  N.m.rotation.x=Math.sin(t*2.3)*.10+(mv?Math.sin(ph*2)*.10:0)-.5*w+.9*ln;e.parts.cap.rotation.x=(e.mode==='puff'?.15:-.42)*w+.75*ln;e.parts.cap.rotation.z=mv?Math.sin(ph)*.07:0;
  if(w>.2&&Math.random()<dt*22)burst(e.x+rand(-.3,.3),e.y+1.5,Math.random()<.5?0xff8a2e:0xffd070,1,1.5,3,.5);return r;};
// il Crogiolo attacca con il metallo al posto delle spore: stessi tempi del fungo, così parate e avvisi restano giusti
function croAttacca(e){if(e.mode==='puff'){burst(e.x,e.y+1.4,0xff7a1e,30,7,4,.7);burst(e.x,e.y+1.4,0xffd070,14,5,5,.7);sfx('slam');shake(.2);fxRing(e.x,e.y+.06,0,0xff7a1e,3.3,.4);fonPozza(e.x+e.face*1.3,1.5,1.8,0);if(!P.dead&&Math.abs(P.x-e.x)<3.3&&Math.abs(P.y-e.y)<2.6)hurtPlayer(e.dmg,e.x,'burn');}
  else{const ox=e.x+e.face*.5,oy=e.y+1.7;for(let i=-1;i<=1;i++){const tt=.85+i*.12,tx=P.x+i*1.9;spawnProj({x:ox,y:oy,vx:(tx-ox)/tt,vy:(.3-oy)/tt+8*tt,g:16,w:.5,h:.5,dmg:e.dmg*.7,owner:'e',eff:'burn',life:3,kind:'fire',sz:.8,cola:1});}burst(ox,oy,0xff8a2e,14,4,3,.4);sfx('orb');}}
const _ueFo=updEnemy;updEnemy=function(e,dt){if(T2.on&&e.type==='fungus'&&e.parts&&e.parts.fon&&!e.net&&!e.dead&&e.state==='wind'&&!(e.spawnT>0)&&!(e.stunT>0)&&!(e.hitstun>0)&&e.t+dt*(e.slowT>0?.55:1)>=(e.mode==='puff'?.6:.75)){croAttacca(e);e.state='rest';e.t=0;e.warn=0;e.castT=.35;}return _ueFo.apply(this,arguments);};
// le gocce lanciate restano a terra un momento, solo da vedere
const _upFo=updProjs;updProjs=function(){const L=T2.on?G.projs.filter(p=>p.cola&&!p.dead):null,r=_upFo.apply(this,arguments);if(L)for(const p of L)if(p.dead&&p.y<.7)fonPozza(p.x,.6,.9,0);return r;};
const _ibFo=impBoom;impBoom=function(e){const q=T2.on&&e.parts&&e.parts.fon,x=e.x,y=e.y,d=e.dmg,r=_ibFo.apply(this,arguments);if(q&&y<1.2)fonPozza(clamp(x,-HALF+1,GATE_X-1),1.25,2.4,Math.round(d*.28));return r;};
/* ---------- l'Altoforno: la figura ---------- */
{const b=BOSSB.golem;BOSSB.golem=function(d){const s=b.apply(this,arguments);if(!T2.on||!d||d.floor!==120||!CV_PAL.fonderia)return s;
  try{const T=s.arms[0].parent;s.arms.forEach((a,i)=>a.position.set((i?1:-1)*1.12,2.45,.10));s.head.position.set(0,3.10,0);s.legs.forEach((l,i)=>l.position.set((i?1:-1)*.62,1.25,0));s.fornace={j:fonSn(T,0,1.06,1.0)};s.sculpt=1;
    const r=cvVesti(s,'fonderia',FON_MT,'altoforno',new Set(),m=>{m(s.torso,'h_corpo');m(s.head,'h_testa');m(s.fornace.j,'h_mascella');s.arms.forEach((a,i)=>cvSn(s,m(a,'h_braccio',{sx:i?1:-1,k:1.10}),'braccioH'));s.legs.forEach((l,i)=>cvSn(s,m(l,'h_gamba',{sx:i?1:-1}),'gambaB'));});if(!s.core||!s.core.emissive)s.core=s.cvMat;return r;}catch(e){console.warn('altoforno',e);return s;}};}
const _syAl=syncEnemy;syncEnemy=function(e,dt){const r=_syAl.apply(this,arguments),F=e.parts&&e.parts.fornace;if(!F||e.dead)return r;const st=e.state||'',t=G.time,intro=enIn(e),u=intro?Math.max(0,G.bi.t-1.35):0,ap=intro?(u>1.12&&u<2.5?.75:0):st==='soffio'?.78+Math.sin(t*30)*.04:st==='volleyWind'||st==='chargeWind'?.55*clamp(e.warn||0,0,1):st==='recover'?.16+.10*Math.sin(t*3.4):.05+.04*Math.sin(t*2);
  F.a=(F.a||0)+(ap-(F.a||0))*Math.min(1,(dt||.016)*13);if(e.parts.body)e.parts.body.rotation.y*=lerp(.60,1,intro?1:clamp(e.enW||0,0,1));   // di tre quarti: si vedono gli occhi e la bocca
  F.j.rotation.x=F.a;F.j.position.y=1.06-F.a*.16;
  if(Math.random()<(dt||0)*(e.hp<e.maxHp*.5?26:11))burst(e.x+rand(-.5,.5),e.y+4.4*(e.sc||1),Math.random()<.4?0xff8a2e:0x4a4248,1,1,3,-.3);
  // mentre sfiata si piega in avanti e perde vapore: è scoperto
  if(st==='recover'&&!intro){F.v=(F.v||0)-dt;if(F.v<0){F.v=.16;for(const s of [-1,1])t2Nuvola(e.x+s*1.3,e.y+2.6,-.2,{n:1,r:.34,w:.3,vy:2.2,vx:s*1.6,d:.8});}}return r;};
/* ---------- l'Altoforno: le mosse, lente e pesanti ---------- */
const FON_KIT=[
  {n:'Pugno di ghisa',p:'slamWind',w:1.0,r:1.9,f(e,d,sp,rg){const colpo=(x0,k)=>{shake(.9);sfx('slam');sfx('boom');G.camPunch=.5;e.landT=.25;burst(x0,.2,0xffb45a,34,11,4,.6);burst(x0,.2,0x6a5a52,30,8,5,1);fxRing(x0,.06,0,0xff7a1e,3.2,.45);bkAoe(()=>{if(!P.dead&&Math.abs(P.x-x0)<2.5+P.w/2&&P.y<2.7)hurtPlayer(e.dmg*1.7*k,x0,null);});for(const s of [-1,1])bkShock(e,x0+s*1.6,s*9.5,.75*k,{h:1.35});};
    const x0=e.x+e.face*2.5;colpo(x0,1);if(rg)bkLater(.75,()=>{if(!e.dead)colpo(bkX(e.x+e.face*2.5),.9);});}},
  {n:'Colata a terra',p:'volleyWind',w:.9,r:2.1,f(e,d,sp,rg){sfx('roar');const f=e.face,n=rg?5:4;for(let i=0;i<n;i++)bkLater(.10+i*.24,()=>{if(e.dead)return;const x=bkX(e.x+f*(3.0+i*3.0));sfx('slam');burst(e.x+f*1.6,1.4,0xff8a2e,8,5,2,.6);burst(x,.3,0xff7a1e,18,6,4,.6);fonPozza(x,1.15,3.2,0,1);bkSeq(e,7,.42,()=>bkAoe(()=>{if(!P.dead&&Math.abs(P.x-x)<1.0+P.w/2&&P.y<.9)hurtPlayer(e.dmg*.55,x,'burn');}));});}},
  {n:'Fiato di fornace',p:'chargeWind',w:1.05,r:2.3,f(e,d,sp,rg){const f=e.face,T=rg?2.0:1.6;sfx('roar');sfx('boom');let k=0;bkHold(e,'soffio',T,dt=>{e.face=f;k-=dt;shake(.06);if(k>0)return;k=.075;const a=Math.sin(e.t*2.6)*.16-.06,v=rand(13,16);bkP(e,'fire',e.x+f*1.7,e.y+1.45,f*Math.cos(a)*v,Math.sin(a)*v,.5,{w:.8,h:.8,life:.72,sz:1.25,eff:'burn'});burst(e.x+f*1.9,e.y+1.5,Math.random()<.5?0xff6a1e:0xffc04a,3,7,1,-.1);});}},
  {n:'Colate dal soffitto',p:'volleyWind',w:.8,r:2.0,f(e,d,sp,rg){sfx('ability');const n=rg?5:4;for(let i=0;i<n;i++)bkLater(i*.38,()=>{if(e.dead)return;const x=bkX(i%2?P.x+rand(-1,1):P.x+rand(-6,6));bkWarn(x,2.0,1.05,()=>{if(e.dead)return;fonColonna(x);bkCol(e,x,2.0,1.0,0xff7a1e,'burn');fonPozza(x,1.15,1.2,0);},0xff6a1e);});}}];
// getto di metallo che cade una volta sola (lo usa il guardiano)
function fonColonna(x){const [M1,M2]=colaM(),g=new THREE.Group(),a=new THREE.Mesh(COLA.g,M1),b=new THREE.Mesh(COLA.g,M2),H=CEIL;g.add(a,b);b.position.z=.44;a.renderOrder=3;b.renderOrder=4;for(const m of [a,b])m.userData.skipOl=true;g.position.set(x,H,0);
  return fxAdd(g,.45,(m,k)=>{const l=Math.max(.04,H*Math.min(1,k*5)),r=(k>.6?1-(k-.6)/.4:1)*(1+.06*Math.sin(G.time*40))+.02,q=k>.65?(k-.65)/.35:0;g.position.y=H*(1-q);a.scale.set(.54*r,q?H*(1-q)+.04:l,.46*r);b.scale.set(.27*r,q?H*(1-q)+.04:l,.15*r);});}
// lingua di fuoco che sale dal pavimento (Bocca di forno)
function fonFiamma(x,h,w){const [M1,M2]=colaM(),g=new THREE.Group(),a=new THREE.Mesh(COLA.f,M1),b=new THREE.Mesh(COLA.f,M2),s=rand(0,9);g.add(a,b);b.position.z=.5;a.renderOrder=3;b.renderOrder=4;for(const m of [a,b])m.userData.skipOl=true;g.position.set(x,0,rand(-.3,.2));
  return fxAdd(g,.52,(m,k)=>{const y=h*(k<.35?eO(k/.35):1-.35*(k-.35)/.65),r=w*(k<.2?.4+k*3:Math.max(.02,1-Math.pow((k-.2)/.8,2))),o=1+.10*Math.sin(G.time*38+s);a.scale.set(r*o,y,r*.7);b.scale.set(r*.52/o,y*.66,r*.3);g.rotation.z=Math.sin(G.time*23+s)*.05;});}
const _tmFo=t2Metti;t2Metti=function(on){const r=_tmFo.apply(this,arguments);if(on)BOSS_KITS[120]=FON_KIT;return r;};
const _ubFo=updBoss;updBoss=function(e,dt){if(T2.on&&e.def&&e.def.floor===120&&!e.dead){if(!e.lento){e.lento=1;e.speed*=.62;}
    if(!e.tiraggio&&e.hp<e.maxHp*.5&&e.state==='move'){e.tiraggio=1;sfx('legend');shake(.5);popNum(e.x,e.y+e.h+1.2,'Tiraggio al massimo!','crit');for(let i=0;i<8;i++)burst(e.x+rand(-.6,.6),e.y+4.3,i%2?0xff6a1e:0xffc04a,6,5,8,.2);for(const s of [-1,1])spawnEnemy('imp',{x:bkX(e.x+s*5),summon:true});}}return _ubFo.apply(this,arguments);};
/* ---------- l'entrata: è spento e fermo come un forno qualunque; si accende, spalanca la bocca e picchia i pugni ---------- */
const FON_ENT={f:[[0,{inc:.20,n:.30,sq:.05,gi:.62}],[.55,{inc:.20,n:.30,sq:.05,gi:.62},eS],[.98,{inc:.30,n:.35,sq:.12,a:.10,tr:.5,gi:.62},eS],[1.16,{inc:-.26,n:-.35,sq:-.05,a:-1,gi:.65},eB],[2.05,{inc:-.22,n:-.30,a:-.95,tr:1,gi:.65},eS],[2.22,{inc:.34,n:.1,a:.28,sq:.12,gi:.6},eI],[2.8,{inc:.10,a:-.05,gi:.5},eS]],ev:[[.05,'borbotta'],[.55,'borbotta'],[1.14,'accende'],[2.22,'pugni']]};
Object.assign(ENFX,{borbotta(e){if(audioOk())for(let i=0;i<5;i++)note(58+i*7,{at:AU.ctx.currentTime+i*.09,dur:.22,vol:.09,type:'sawtooth'});burst(e.x-.4,e.y+4.2,0x4a4248,18,2,4,-.3);burst(e.x-1.1,e.y+1.4,0xff7a1e,10,2,2,-.1);shake(.15);},
  accende(e,c){sfx('roar');sfx('boom');shake(.7);G.camPunch=.4;burst(e.x-1.3,e.y+1.5,0xff6a1e,60,10,3,-.1);burst(e.x-1.3,e.y+1.5,0xffe08a,30,7,3,-.1);for(let i=0;i<10;i++)later(i*.08,()=>{burst(e.x+rand(-.5,.5),e.y+4.3,i%2?0xff6a1e:0xffc04a,8,4,10,.1);burst(e.x-1.6,e.y+1.4,0xff8a2e,6,8,1,0);});fxRing(e.x,.06,0,c,4.4,.7);},
  pugni(e,c){ENFX.schianto(e,c);for(const l of T2.lampade||[])l.userData.tr=1;}});
function fonEntrata(){if(!T2.on)return;const q=G.floor===120;ENT2.golem=q?FON_ENT:T2_ENT;ENI.golem=q?[[0,4.9],[0,5.6],[0,4.9]]:[[0,4.6],[0,5.6],[0,4.8]];}
const _ebFo=enBestia;enBestia=function(e,o,w,u){if(!T2.on||e.arch!=='golem'||!e.parts.fornace)return _ebFo.apply(this,arguments);const s=e.parts,L=e.enL,r=(n,ax,v)=>{if(n)enPiu(L,n.rotation,ax,v*w);},tr=o.tr*Math.sin(G.time*44);r(s.body,'y',o.gi);if(o.sq)for(const ax of 'xyz')enPiu(L,s.body.scale,ax,s.body.scale[ax]*(ax==='y'?-o.sq:o.sq*.5)*w);
  s.arms.forEach((a,i)=>{r(a,'x',(o.a<0?o.a*2.5:o.a*1.6)+tr*.04);r(a,'z',(i?1:-1)*Math.max(0,-o.a)*.30);});r(s.torso,'x',o.inc);r(s.head,'x',o.n*.5+tr*.03);};
