/* =========================================================
   COMBATTIMENTI PENSATI (prima torre, da soli e in co-op)
   Prima i nemici comparivano tutti insieme e il piano diventava una mischia. Ora arrivano a gruppi piccoli, ognuno con uno schema,
   e in ogni gruppo ciascuno ha il suo compito:
   - scudo:    avanza parando i colpi da davanti. Si scavalca, si rompe la guardia con tre colpi, si para o si prende alle spalle
   - spalle:   ti salta dietro mentre pensi agli altri
   - tiratore: resta in alto o dietro gli scudi
   - cura:     guarisce i compagni. Colpirlo interrompe la cura
   Il numero dei nemici per piano resta lo stesso di prima. Nell'orda e nei PvP non cambia niente.
   In co-op i gruppi li manda chi ospita, più grandi quanti più si è; agli altri arriva chi ha lo scudo e chi cura (un numero in fondo alla fotografia dei nemici).
   ========================================================= */
const OND={P:null,n:0,t:0,sc:0,FINO:100};
const vivo=()=>G.scene==='tower'&&!G.tutorial&&!G.pvp&&!G.horde&&!G.safe&&!MP.ghost&&!SPEC.on&&!(FERRO&&T2.on)&&G.floor<=OND.FINO;
const ondCapo=()=>!MP.live()||MP.host,ondMul=()=>MP.live()?mpCapMul():1;
// chi sta puntando quel nemico: in co-op può essere un altro giocatore
function ondBers(e){if(MP.live()){const R=e&&e.tg>=0&&MP.players.get(e.tg);if(R&&mpTargetable(R))return R;if(P.dead)for(const q of MP.players.values())if(mpTargetable(q))return q;}return P;}
/* ---------- gli schemi, piano per piano ----------
   tipo:ruolo@posto · tipi: s melma, g guardia, m stregone, b pipistrello · ruoli: c scudo, r spalle, t tiratore, h cura
   posto: F davanti, D dietro, C dal soffitto (sopra o quasi), P sulla piattaforma più vicina. Il numero è la distanza */
// la parata e la scaraventata valgono in tutti i piani, anche nell'orda
const mosseOn=()=>G.scene==='tower'&&!G.tutorial&&!G.pvp&&!G.safe&&!MP.ghost&&!SPEC.on;
const OND_T={s:'slime',g:'guard',m:'mage',b:'bat'},OND_R={c:'scudo',r:'spalle',t:'tiratore',h:'cura'};
const OND_L=[null,
 's@F8 s@F11|s@F8 s@D8 s@F12|s@C3 s@C-3 s@F9',
 's@F8 s@D8|s@F8 s@F10 s@P|s@C3 s@C-3 s@D9',
 'g@F9 s@F11|g:c@F8 s@F11 s@F13|s@C3 s@D8|g:r@F8 g:c@F10',
 'm:t@P s@F8|g:c@F8 m:t@F12|s@C3 s@C-3|g:r@F8 s@D9 m:t@P',
 null,
 'b@F7 b@D7|g:c@F8 m:t@F12 s@F10|g:r@F8 b@F6|m:t@P s@D8 g:c@F9',
 'g:c@F8 m:h@F12|b@F7 b@D7 s@F9|g:r@F8 m:t@P|g:c@F8 g@F10 m:h@F13',
 's@C3 s@C-3 s@F9|g:c@F8 m:h@F12 m:t@P|b@F7 g:r@F8|g:c@F8 g:r@D9',
 'g:c@F8 g:c@D8|b@F7 b@D7 m:t@P|g:r@F8 m:h@F12 s@C3|g:c@F8 g:r@F10 m:h@F13',null];
const ondLeggi=q=>{const m=/^(\w)(?::(\w))?@([FDCP])(-?\d+)?$/.exec(q);return {k:OND_T[m[1]],r:OND_R[m[2]]||null,p:m[3],d:+(m[4]||9)};};
/* ---------- gli altri piani (e quando un avvenimento cambia i nemici) ----------
   Gli stessi nemici che il piano avrebbe avuto, divisi in gruppi: chi sta davanti, chi tira e chi disturba si distribuiscono uno per gruppo,
   poi ogni gruppo prende uno schema. Lo stesso schema non capita due volte di fila. */
const OND_F=new Set(['guard','knight','brute','fungus','scorpion','minotaur','salamander']),OND_S=new Set(['archer','mage','shaman','eye']),OND_G={brute:3,minotaur:3,fungus:2,knight:2};
const ondCap=f=>(f<11?3.4:f<25?3.8:f<40?4.3:f<70?4.8:5)*ondMul();
function ondDividi(q,f){const n=Math.max(1,Math.ceil(q.length/ondCap(f))),W=Array.from({length:n},()=>[]),cl=k=>OND_F.has(k)?0:OND_S.has(k)?1:2,mesc=A=>{for(let i=A.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[A[i],A[j]]=[A[j],A[i]];}return A;};
  // i più grossi per primi, sempre nel gruppo che per ora ha meno di quel genere
  const Q=mesc(q.slice()).sort((a,b)=>cl(a)-cl(b)||(OND_G[b]||1)-(OND_G[a]||1)),peso=(A,k)=>A.filter(x=>cl(x)===cl(k)).length*3+A.length+A.reduce((t,x)=>t+(OND_G[x]||0),0)*.4+(A.includes(k)?.5:0);
  for(const k of Q){let b=W[0],m=1e9;for(const A of W){const p_=peso(A,k);if(p_<m){m=p_;b=A;}}b.push(k);}
  W.sort((a,b)=>a.reduce((t,x)=>t+(OND_G[x]||1),0)-b.reduce((t,x)=>t+(OND_G[x]||1),0));   // si comincia dal gruppo più leggero
  let pr='';const dal=mesc(W.map((_,i)=>i)).filter(i=>W[i].includes('mage')&&W[i].some(k=>OND_F.has(k))).slice(0,f<20?1:2);
  return W.map((A,g)=>{const fr=A.filter(k=>cl(k)===0).length,ti=A.filter(k=>cl(k)===1).length,L=[];if(fr&&ti)L.push('muro','torre');if(A.length>2)L.push('tenaglia');if(A.some(k=>/^(slime|spider|shade|imp)$/.test(k)))L.push('agguato');if(!L.length)L.push('muro');
    const sch=pick(L.length>1?L.filter(x=>x!==pr):L);pr=sch;let sc=A.includes('knight'),cu=false,a=0,b=0;
    return A.map((k,j)=>{const c=cl(k);let r=null,p='F',d;
      if(k==='guard'){r=sc?(b++?null:'spalle'):'scudo';sc=true;}
      if(k==='mage'){r=!cu&&dal.includes(g)?'cura':'tiratore';if(r==='cura')cu=true;}else if(k==='archer')r='tiratore';
      if(c===0)d=7.5+(a++)*2.2;else if(c===1){d=12+(j%3);if(sch==='torre'&&r!=='cura')p='P';}else d=8+(j%3)*2;
      if(sch==='tenaglia'&&j%2&&r!=='cura')p='D';
      if(sch==='agguato'&&/^(slime|spider|shade|imp)$/.test(k)){p='C';d=(j%2?-1:1)*(3+j%3);}
      return {k,r,p,d};});});}
function ondPiano(f){OND.P=null;OND.n=0;if(!vivo()||!ondCapo()||!G.queue.length||G.queue[0]==='boss')return;
  const S_=OND_L[f],P_=S_&&!G.event&&!MP.live()?S_.split('|').map(w=>w.split(' ').map(ondLeggi)):ondDividi(G.queue,PD(f));
  OND.P=P_;G.queue=P_.flat().map(e=>e.k);OND.t=Math.max(.9,Math.min(6,G.spawnT||0));OND.sc=0;G.spawnT=1e9;}
function ondPosto(o){const P=ondBers(null),L=-HALF+2,R=GATE_X-2,s=P.x-L>R-P.x?-1:1;   // "davanti" è il lato con più spazio
  if(o.p==='P'){const S_=G.solids.filter(q=>q.x2-q.x1>2&&q.y2<3.5).map(q=>({q,d:Math.abs((q.x1+q.x2)/2-P.x)})).filter(z=>z.d>4).sort((a,b)=>a.d-b.d)[0];if(S_){const q=S_.q;return {x:clamp(P.x+s*9,q.x1+.9,q.x2-.9),y:q.y2,q};}return {x:clamp(P.x+s*11,L,R),y:0};}
  if(o.p==='C')return {x:clamp(P.x+o.d,L,R),y:8.6};
  const v=o.p==='D'?-s:s,x=P.x+v*o.d;if(x<L||x>R)return o.p==='D'?{x:clamp(P.x-v*o.d*.5,L,R),y:8.6}:{x:clamp(x,L,R),y:0};return {x,y:0};}
function ondEntra(){const W=OND.P[OND.n++];OND.sc=0;let alto=false;
  for(const o of W){G.queue.shift();const p=ondPosto(o),e=spawnEnemy(o.k,{x:p.x});if(!e)continue;e.ond=OND.n;if(p.y>5)alto=true;if(!e.fly&&p.y)e.y=p.y;if(p.q&&!e.fly)e.posto=p.q;if(o.r)ruoloDai(e,o.r);}
  if(alto){sfx('swing');ntip('agguato');}G.spawnT=1e9;}
const _sfOnd=startFloor;startFloor=function(f){OND.P=null;const r=_sfOnd.apply(this,arguments);try{ondPiano(G.floor);}catch(e){console.warn('ondate',e);OND.P=null;if(G.spawnT>1e6)G.spawnT=.9;}return r;};
// il gruppo dopo entra quando di quello prima resta al massimo uno, con un attimo di respiro
const _ufOnd=updFloor;updFloor=function(dt){if(OND.P&&vivo()&&ondCapo()&&(!P.dead||MP.live()&&mpAnyAlive())){
    if(OND.n>=OND.P.length||!G.queue.length)OND.P=null;
    else if(!scenaFerma()){const v=G.enemies.filter(e=>!e.dead&&!e.thief&&!e.champ).length;OND.sc+=dt;G.spawnT=1e9;
      if(OND.n===0){if((OND.t-=dt)<=0)ondEntra();}else if(v<=Math.round((PD(G.floor)<25?1:2)*ondMul())&&OND.sc>1.5||OND.sc>(PD(G.floor)<25?22:16)&&v<=3*ondMul()){if(OND.t<=0)OND.t=v?1.1:.75;else if((OND.t-=dt)<=0){OND.t=0;ondEntra();}}}}
  return _ufOnd.apply(this,arguments);};

/* ---------- i ruoli ---------- */
if(EV.on)setTimeout(()=>cvCarica('z_armeria'),2500);
const RUO_V=new THREE.Color(0x3fd07a);
// croce verde sopra chi cura: si riconosce anche in mezzo agli altri
const CRO={};function ruoCroce(){if(!CRO.g){const h=new THREE.Shape(),a=.10,b=.28;[[-a,-b],[a,-b],[a,-a],[b,-a],[b,a],[a,a],[a,b],[-a,b],[-a,a],[-b,a],[-b,-a],[-a,-a]].forEach(([x,y],i)=>h[i?'lineTo':'moveTo'](x,y));CRO.g=new THREE.ShapeGeometry(h);CRO.g.userData.keep=true;CRO.m=new THREE.MeshBasicMaterial({color:0x6affa0});CRO.n=new THREE.MeshBasicMaterial({color:0x0c2a18});CRO.m.userData.keep=CRO.n.userData.keep=true;}
  const g=new THREE.Group(),n=new THREE.Mesh(CRO.g,CRO.n),m=new THREE.Mesh(CRO.g,CRO.m);n.scale.setScalar(1.35);n.position.z=-.01;for(const q of [n,m]){q.userData.skipOl=true;g.add(q);}g.position.set(0,2.75,.3);return g;}
function ruoloDai(e,r){e.ruolo=r;e.saltoCd=rand(1.2,2.4);e.curaCd=rand(1.5,2.5);
  if(r==='scudo'){ntip('scudo');const s=e.scudoG=new THREE.Group();e.parts.root.add(s);arr(s,'z_armeria.n_scudo',{k:SCU.k,col:{stoffa:0x9a2f26}});s.userData.skipOl=true;scudoMetti(e);}
  if(r==='cura'){ntip('curatore');e.croce=ruoCroce();e.parts.root.add(e.croce);for(const m of e.parts.mats){m.userData.baseE=RUO_V;m.userData.baseI=.55;}}
  if(r==='spalle'){ntip('spalle');e.speed*=1.15;}}
// lo scudo sta davanti al petto, un po' di tre quarti così si vede; quando colpisce lo scosta
const SCU={k:1.25};
function scudoMetti(e){const s=e.scudoG,f=e.face>=0?1:-1,giu=e.state==='strike'||e.state==='rest'||e.stunT>0;s.userData.q=approach(s.userData.q||0,giu?1:0,.12);const q=s.userData.q;s.position.set(f*(.62-.30*q),1.12-.28*q+Math.sin(G.time*3+e.seed)*.015,.34);s.rotation.set(0,f*(.85+.35*q),f*-.10*(1+q*3));}
function scudoVia(e){const s=e.scudoG;if(!s)return;e.scudoG=null;e.ruolo=null;if(s.parent)s.parent.remove(s);burst(e.x+e.face*.6,e.y+1.2,0x8a2f28,14,6,2,.5);burst(e.x+e.face*.6,e.y+1.2,0xd8c8a0,8,5,2,.5);sfx('eqRotto');}
const ruoLibero=e=>!(e.spawnT>0)&&!(e.stunT>0)&&!(e.hitstun>0)&&!(e.kbT>0)&&!(e.brk>0);
function ruoTempi(e,dt){e.t+=dt;e.cd-=dt;e.touchCd-=dt;e.flash-=dt;e.flinch-=dt;e.landT-=dt;e.castT-=dt;e.immT-=dt;if(e.slowT>0)e.slowT-=dt;}
// torna true se per questo fotogramma il nemico l'ha già mosso il suo ruolo
function ruoloMuovi(e,dt){const r=e.ruolo,P=ondBers(e);
  if(r==='spalle'){if(e.salto){const S_=e.salto;ruoTempi(e,dt);S_.t+=dt;if(!ruoLibero(e)){e.salto=null;return false;}
      if(!S_.via){e.vx=approach(e.vx,0,40*dt);e.vy+=GRAV*dt;moveBody(e,dt);if(S_.t>.38){S_.via=true;S_.t=0;const lato=e.x<P.x?1:-1,x=clamp(P.x+lato*2.1,-HALF+1.2,GATE_X-1.4);e.vy=15.5;e.vx=clamp((x-e.x)/.72,-15,15);e.onGround=false;sfx('jump');burst(e.x,e.y+.1,0xb9ad98,8,4,1);}}
      else{e.vy+=GRAV*dt;moveBody(e,dt);if(e.onGround&&S_.t>.2){e.salto=null;e.vx=0;e.face=P.x>=e.x?1:-1;e.landT=.2;e.state='move';e.t=0;e.cd=Math.min(e.cd,.30);e.saltoCd=rand(4,5.5);sfx('land');}}
      return true;}
    e.saltoCd-=dt;const d=Math.abs(P.x-e.x);if(e.saltoCd<=0&&e.state==='move'&&e.onGround&&ruoLibero(e)&&d>2.2&&d<6.5&&Math.abs(P.y-e.y)<1.5&&P.onGround){e.salto={t:0,via:false};e.landT=.38;e.face=P.x>=e.x?1:-1;popNum(e.x,e.y+e.h+.5,'!','crit');return true;}}
  else if(r==='cura'){e.curaCd-=dt;const C=e.cura;
    if(C){ruoTempi(e,dt);const a=C.a;if(!ruoLibero(e)||a.dead){e.cura=null;e.curaCd=3.2;if(!a.dead)popNum(e.x,e.y+e.h+.5,'Cura interrotta','info');return false;}
      C.t+=dt;e.vx=approach(e.vx,0,30*dt);e.vy+=GRAV*dt;e.face=a.x>=e.x?1:-1;e.castT=.2;moveBody(e,dt);const k=Math.random();burst(lerp(e.x+e.face*.6,a.x,k),lerp(e.y+2.2,a.y+a.h*.6,k),0x6affa0,1,.6,.4,-.1);
      if(C.t>1.35){const n=Math.min(a.maxHp-a.hp,a.maxHp*.22);a.hp+=n;popNum(a.x,a.y+a.h+.4,'+'+Math.round(n),'xp');fxRing(a.x,a.y+.1,.1,0x6affa0,1.6,.45);burst(a.x,a.y+a.h*.5,0x6affa0,14,3,3,-.2);sfx('pick');e.cura=null;e.curaN=(e.curaN||0)+1;e.curaCd=e.curaN>=3?1e9:rand(5.5,6.5);e.cd=Math.max(e.cd,.8);}
      return true;}
    if(e.curaCd<=0&&e.state==='move'&&ruoLibero(e)){let b=null,m=.86;for(const o of G.enemies)if(o!==e&&!o.dead&&!(o.spawnT>0)&&o.type!=='boss'&&Math.abs(o.x-e.x)<13){const q=o.hp/o.maxHp;if(q<m){m=q;b=o;}}if(b){e.cura={t:0,a:b};sfx('orb');return true;}e.curaCd=.4;}
    // finché ha qualcuno da curare non attacca: attacca solo quando resta solo
    if(e.state==='move'&&e.cd<.3&&G.enemies.some(o=>o!==e&&!o.dead&&o.type!=='bat'))e.cd=.3;}
  return false;}
const _ueOnd=updEnemy;updEnemy=function(e,dt){if(!e||e.net||e.dead||e.pvp!=null||!e.ond&&!e.lancio)return _ueOnd.apply(this,arguments);
  if(e.lancio){if(mosseOn())return lancioMuovi(e,dt);e.lancio=null;}
  if(!vivo())return _ueOnd.apply(this,arguments);
  if(e.spawnT>0||scenaFerma())return _ueOnd.apply(this,arguments);
  if(e.scende){if(e.y<1){e.scende=0;e.giuT=0;}else if(e.state==='move'&&ruoLibero(e)){ruoTempi(e,dt);e.face=e.scende;e.vx=e.scende*3.6;e.vy+=GRAV*dt;moveBody(e,dt);return;}}
  if(e.ruolo&&ruoloMuovi(e,dt))return;
  const r=_ueOnd.apply(this,arguments);
  if(!e.dead&&!e.fly&&e.state==='move'&&e.onGround&&e.type!=='slime'){
    // non si ammucchiano: chi sta dietro tiene un passo di distanza da chi ha davanti
    for(const o of G.enemies)if(o!==e&&!o.dead&&!o.fly&&Math.abs(o.y-e.y)<1){const d=(o.x-e.x)*e.face;if(d>0&&d<1.5){e.vx*=.2;break;}}
    // chi sta in alto scende quando resta l'ultimo (o dopo un po'): non bisogna andarlo a cercare
    if(e.y>1&&!e.scende&&(e.giuT=(e.giuT||0)+dt*(G.queue.length||G.enemies.some(o=>o!==e&&!o.dead)?1:4))>12){const P=ondBers(e),q=G.solids.find(q=>e.x>q.x1-.6&&e.x<q.x2+.6&&Math.abs(q.y2-e.y)<.4);e.posto=null;e.scende=q?(P.x<(q.x1+q.x2)/2?-1:1):P.x<e.x?-1:1;}
    if(e.posto&&Math.abs(e.y-e.posto.y2)<.4){const q=e.posto;if(e.x<q.x1+.6&&e.vx<0||e.x>q.x2-.6&&e.vx>0)e.vx=0;e.x=clamp(e.x,q.x1+.5,q.x2-.5);}}
  return r;};
// lo scudo: i colpi da davanti rimbalzano, il terzo lo spacca
const scudoFerma=(e,dir,unb)=>e.scudoG&&!e.dead&&!(e.spawnT>0)&&(e.state==='move'||e.state==='wind')&&!(e.stunT>0)&&!e.lancio&&e.face===-dir&&!unb&&vivo();
function scudoSuona(e){e.flash=.05;popNum(e.x,e.y+e.h+.3,'Parato','info');sfx('block');burst(e.x+e.face*.6,e.y+1.2,0xffe2a0,7,5,1);}
function scudoPara(e,dir){e.blockN++;e.vx=dir*2.2;e.kbT=.1;scudoSuona(e);if(e.blockN>=3){scudoVia(e);e.warn=0;e.state='move';e.t=0;e.stunT=1.6;popNum(e.x,e.y+e.h+.8,'Scudo spezzato!','crit');shake(.15);}}
const _heOnd=hitEnemy;hitEnemy=function(e,base,dir,o){
  if(e&&base>0&&!(o&&o.env)&&!G.inAbil&&scudoFerma(e,dir,o&&o.unblockable)){if(o&&o.melee)G.hitstop=Math.max(G.hitstop,.04);
    if(e.net){scudoSuona(e);MP.send({t:'hit',f:G.floor,id:e.id,d:1,dir,kb:2});}else scudoPara(e,dir);return true;}
  return _heOnd.apply(this,arguments);};
/* ---------- co-op ---------- */
// i colpi degli ospiti: lo scudo lo decide chi ospita
const _rhOnd=mpRemoteHit;mpRemoteHit=function(m){if(G.scene==='tower'&&m.f===G.floor){const e=G.enemies.find(x=>x.id===m.id&&!x.dead);if(e&&!m.stun&&scudoFerma(e,m.dir,m.unb)){scudoPara(e,m.dir);return;}}return _rhOnd.apply(this,arguments);};
// chi ha lo scudo (1), chi cura (2) e chi sta curando (3)
const _msOnd=mpSnap;mpSnap=function(){const s=_msOnd.apply(this,arguments),V=G.enemies.filter(e=>!e.dead);s.l.forEach((r,i)=>{const e=V[i];r[32]=!e?0:e.scudoG?1:e.croce?(e.cura?3:2):0;});return s;};
const _elOnd=eqLeggi;eqLeggi=function(e,a){const r=_elOnd.apply(this,arguments),c=a[32]|0;try{if(c===1&&!e.scudoG)ruoloDai(e,'scudo');else if(c!==1&&e.scudoG)scudoVia(e);if(c>1&&!e.croce)ruoloDai(e,'cura');if(e.croce)e.cura=c===3?{a:null}:null;}catch(x){}return r;};
// una parata riuscita (stordimento lungo) fa cadere anche lo scudo, da qualunque giocatore arrivi
const _csOnd=cbStordisci;cbStordisci=function(e,s){if(s>1.05&&e.scudoG&&!e.net)scudoVia(e);return _csOnd.apply(this,arguments);};
const _keOnd=killEnemy;killEnemy=function(e){if(e&&!e.dead){if(e.scudoG)scudoVia(e);if(e.croce){if(e.croce.parent)e.croce.parent.remove(e.croce);e.croce=null;}}return _keOnd.apply(this,arguments);};
const _seOnd=syncEnemy;syncEnemy=function(e){const r=_seOnd.apply(this,arguments);if(e.scudoG)scudoMetti(e);if(e.croce){const c=e.cura?1.35+Math.sin(G.time*16)*.15:1;e.croce.scale.setScalar(c);e.croce.position.y=2.75+Math.sin(G.time*3+e.seed)*.05;}return r;};

/* ---------- i consigli ---------- */
Object.assign(CN_I,{scudo:'<path d="M12 2 20 5v7c0 5-4 8.500-8 10-4-1.500-8-5-8-10V5z" fill="#8a2f28" stroke="#e8d4a8" stroke-width="1.6"/><path d="M12 5v14M7 10h10" stroke="#e8d4a8" stroke-width="1.8"/>',
 cura:'<circle cx="12" cy="12" r="10" fill="#1d4a30" stroke="#6affa0" stroke-width="1.4"/><path d="M12 6.500v11M6.500 12h11" stroke="#6affa0" stroke-width="3.2"/>',
 salto:'<path d="M3 19c1-12 14-14 17-3" fill="none" stroke="#ffd27a" stroke-width="2.4"/><path d="m16 13.500 4.300 3.500 1.200-5.500" fill="none" stroke="#ffd27a" stroke-width="2.4"/><circle cx="11.500" cy="18.500" r="2.600" fill="#7ff0e4"/>',
 parata:'<path d="M4 20 18 6M14.500 4.500l5 5" stroke="#dfe5ec" stroke-width="2.800"/><path d="M6 4l1.500 3M3 8.500l3.200 1M10.500 2.500v3.200" stroke="#ffe14a" stroke-width="2"/>',
 botte:'<circle cx="13" cy="13" r="8" fill="#8a5a34" stroke="#3c3c44" stroke-width="2"/><path d="M13 5v16M5 13h16" stroke="#5a3820" stroke-width="1.400"/><path d="M1 9h3M0 13h3.500M1 17h3" stroke="#ffd27a" stroke-width="1.800"/>',
 bombarda:'<path d="M3 13 17 6l3 5-13 7z" fill="#8a8f99" stroke="#3c3c44" stroke-width="1.4"/><circle cx="8" cy="18" r="4" fill="#8a5a34" stroke="#3c3c44" stroke-width="1.6"/><path d="m20 3 .8 2.600M23 6l-2 1" stroke="#ffc35a" stroke-width="1.800"/>',libreria:'<path d="M5 3h13v18H5z" fill="#7a5230" stroke="#3a2614" stroke-width="1.400"/><path d="M7 5h2v4H7zM10 5h2v4h-2zM14 5h2v4h-2zM8 11h2v4H8zM12 11h3v4h-3zM7 17h3v3H7zM13 17h2v3h-2z" fill="#d8a45a"/>',
 cande:'<path d="M12 9v11M7 20.500h10M5 10c0 4 14 4 14 0" fill="none" stroke="#c8ccd8" stroke-width="2"/><path d="M12 1.500c2 2.500 1.800 5 0 6-1.800-1-2-3.500 0-6zM5 4c1.500 2 1.300 4 0 5-1.300-1-1.500-3 0-5zM19 4c1.500 2 1.300 4 0 5-1.300-1-1.500-3 0-5z" fill="#ffc35a"/>',
 farina:'<path d="M7 9c-4 4-4 12 5 12s9-8 5-12z" fill="#d8c49a"/><path d="M8 8.500h8M9 8 7.500 4.500h9L15 8" fill="none" stroke="#a8875a" stroke-width="1.800"/><circle cx="19.500" cy="5" r="2" fill="#f3ead7"/><circle cx="4.500" cy="6" r="1.500" fill="#f3ead7"/>'});
{const inizio={scudo:['scudo','Guardie con lo scudo','Da davanti parano: saltale, colpiscile alle spalle o spezza lo scudo con tre colpi.'],
  curatore:['cura','Stregone verde','Cura i compagni. Colpiscilo per primo: la cura si interrompe.'],spalle:['salto','Occhio alle spalle','Alcune guardie ti saltano dietro: quando vedi il «!» girati o schiva.'],
  agguato:['salto','Agguato!','A volte arrivano dal soffitto: guarda anche in alto.'],botte:['botte','La botte rotola','Colpiscila: travolge tutti quelli che trova davanti.'],farina:['farina','Sacco di farina','Colpiscilo: chi è nella nuvola resta accecato e non attacca.'],
  bombarda:['bombarda','La bombarda è carica','Colpiscila: la palla attraversa la stanza e travolge tutti.'],libreria:['libreria','Libreria pericolante','Colpiscila e spostati: cade in avanti su chi ha davanti.'],
  spore:['farina','Funghi soporiferi','Colpiscili: le spore addormentano chi è nella nuvola.'],candelabro:['cande','Candelabro','Buttalo giù: lascia a terra una striscia di fuoco.'],
  crogiolo:['colata','Il crogiolo','Colpiscilo saltando: versa metallo fuso su chi c\'è sotto.'],cristalli:['farina','Cristalli di gelo','Colpiscili: chi è vicino resta congelato.'],
  meteorite:['stella','Meteorite','Colpiscilo: una pioggia di stelle cade sui nemici.'],colonna:['muro','Colonna incrinata','Colpiscila: cade dalla parte opposta e schiaccia chi trova.'],parafulmine:['abil','Parafulmine','Colpiscilo: il fulmine prende tutti i nemici intorno.']};
 for(const k in inizio){const [i,t,x]=inizio[k];GU_T[k]={d:'inizio',i,t,x:()=>x};}
 GU_T.parata={d:'inizio',i:'parata',t:'Nuova mossa: la parata',x:()=>tkT('Levetta <b>giù</b> + <b>Schivata</b> mentre arriva il colpo: lo respingi e stordisci chi ti ha attaccato.',`<b>Giù</b> + ${kl('dash')} mentre arriva il colpo: lo respingi e stordisci chi ti ha attaccato.`),se:()=>mosseOn()&&G.floor>=2&&!PRY.fatte,tasto:'dash'};
 GU_T.lancio={d:'inizio',i:'botte',t:'Scaraventali!',x:()=>'Colpisci un nemico <b>stordito</b>: vola via e travolge gli altri.',se:()=>mosseOn()&&G.floor>=3&&PRY.fatte>0};
 GU_HZ.botte='botte';GU_HZ.farina='farina';for(const k of ['bombarda','libreria','spore','candelabro'])GU_HZ[k]=k;for(const k of ['crogiolo','cristalli','meteorite','colonna','parafulmine'])GU_HZ[k]=k;}
