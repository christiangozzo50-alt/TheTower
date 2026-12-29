/* =========================================================
   SPETTATORE: TUTTO QUELLO CHE VEDE CHI GIOCA
   Chi guarda vede lo schermo dell'amico, non una versione ridotta:
   - la sua telecamera (anche filmato d'entrata dei guardiani, zoom sull'ultimo colpo, morte), con le scosse e il rallentatore;
   - la sua interfaccia: vita, stamina, combo, mosse speciali con le ricariche, contatore dei nemici, barra del guardiano,
     cartelli, avvisi, voto di fine piano, la schermata dei potenziamenti con le carte tra cui sceglie;
   - il lampo rosso quando lo colpiscono, i suoni propri delle mosse, le pose delle mosse speciali;
   - le trappole e gli oggetti del piano (spuntoni, barili, lampadari, muri segreti);
   - ciò che gli sta intorno: famiglio, lame rotanti, aura e animaletto dei cosmetici; gli effetti che lo seguono restano attaccati a lui.
   L'interfaccia arriva come copia di quella vera (solo gli elementi che cambiano); da chi guarda non si può toccare,
   e quando si esce torna la propria, intatta.
   ========================================================= */
const SPT={ui:new Map(),full:0,salvati:null,camOk:false,cp:new THREE.Vector3(),cl:new THREE.Vector3(),hzFl:-1};
const SPT_RADICI=['hud','abilMed','abilMed2','abilMed3','abilBar','toast','banner','hint','combo','gateMsg','fightMsg','pickMsg','cine','upgrade','bossVig','darkFx','curseFx',
  'deathFx','unlockFx','evHud','gradeFx','lowHp','pdFx','chestFlash','xray','cfBan','comboBar'];
const sptGuardato=()=>(SPB.conns.length>0||RL.on)&&!SPEC.on;
{const st=document.createElement('style');st.textContent='.spt-specchio,.spt-specchio *{pointer-events:none!important}'+
  // con l'interfaccia dell'amico in alto al centro c'è il suo piano e il tempo: il riquadro di chi guarda scende sotto, i potenziamenti a sinistra sotto la sua vita
  'body.spt-on #specBar{top:calc(74px + env(safe-area-inset-top,0px));padding:5px 8px 5px 10px}body.spt-on #specPerks{left:12px;top:calc(72px + env(safe-area-inset-top,0px));bottom:auto;transform:none;max-width:min(46vw,420px)}';document.head.appendChild(st);}

/* ---------- chi scala: posa, cosmetici, telecamera e tempo vanno con lo stato dell'eroe ---------- */
const _msSpt=mpMyState;mpMyState=function(){const s=_msSpt.apply(this,arguments);
  if(typeof msInPosa==='function'&&msInPosa()){s.mo=P.mossaId;s.mt=r2(G.time-P.mossaT0);s.md=P.mossaDur;}
  if(P.msN&&G.time-P.msS<.5)s.mn=[P.msN,P.msC,r2(G.time-P.msS)];
  try{const pe=cosOf('pet'),au=cosOf('aura');if(pe)s.pe=pe.id;if(au)s.au=au.id;}catch(e){}
  if(sptGuardato()){s.cam=[r2(camPos.x),r2(camPos.y),r2(camPos.z),r2(camLook.x),r2(camLook.y),r2(camLook.z)];s.csh=r2(camShake.v);s.cpu=r2(G.camPunch||0);
    s.ts=G.killcam?0.18:G.finT>0?0.22:G.deathSlow>0?0.3:G.abilSlow>0?0.35:1;}
  return s;};
// interfaccia: per ogni elemento, solo i pezzi cambiati; ogni 3 secondi tutto (per chi arriva a metà)
function sptUiMsg(tutto){const r=[],c=[];
  for(const id of SPT_RADICI){const el=document.getElementById(id);if(!el||el.parentElement!==document.body)continue;
    const k=SPT.ui.get(id)||{f:'',n:-1,h:[],tx:null},f=(el.hidden?1:0)+'|'+el.className+'|'+el.style.cssText,ch=el.children,n=ch.length,full=tutto||n!==k.n;
    if(full||f!==k.f){r.push([id,el.hidden?1:0,el.className,el.style.cssText,n]);k.f=f;}
    if(n===0){const tx=el.textContent;if(full||tx!==k.tx){k.tx=tx;c.push([id,-1,tx]);}}
    else if(full){k.h=[];for(let i=0;i<n;i++){const h=ch[i].outerHTML;k.h[i]=h;c.push([id,i,h]);}}
    else for(let i=0;i<n;i++){const h=ch[i].outerHTML;if(h!==k.h[i]){k.h[i]=h;c.push([id,i,h]);}}
    k.n=n;SPT.ui.set(id,k);}
  return r.length||c.length?{t:'ui',r,c}:null;}
const sptManda=m=>{m.pt=Math.round(performance.now());try{specSend(m);}catch(e){}if(RL.on){(RL.ui||(RL.ui=[])).push(m);if(RL.ui.length>10)RL.ui.splice(0,RL.ui.length-10);}};
setInterval(()=>{if(!sptGuardato()||document.hidden)return;
  if(G.scene!=='tower'){if(SPT.inTorre){SPT.inTorre=false;SPT.ui.clear();sptManda({t:'ui',via:1});}return;}   // tornato in cantina: chi guarda riprende la sua schermata d'attesa
  SPT.inTorre=true;const now=Date.now(),tutto=now-SPT.full>3000;if(tutto)SPT.full=now;
  const m=sptUiMsg(tutto);if(!m)return;sptManda(m);},140);
const _rpSpt=relayPut;relayPut=function(b){if(b&&RL.ui&&RL.ui.length)b.ui=RL.ui.splice(0);return _rpSpt.apply(this,arguments);};
// lampo rosso quando lo colpiscono
const _hpSpt=hurtPlayer;hurtPlayer=function(){const h0=P.hp,r=_hpSpt.apply(this,arguments);if(P.hp<h0&&fxRec())fxPush(['H']);return r;};
// trappole e oggetti del piano
const _pmSpt=specPropsMsg;specPropsMsg=function(){const m=_pmSpt.apply(this,arguments);
  m.hz=(G.haz||[]).map(h=>[h.i,h.k,f2(h.x),h.k==='botte'?h.base:h.rw||'',h.state||0]);return m;};

/* ---------- chi guarda ---------- */
FXF.H=()=>{const h=$('hurt');if(!h)return;h.style.transition='none';h.style.opacity=1;requestAnimationFrame(()=>{h.style.transition='opacity .45s';h.style.opacity=0;});};
FXF.S=id=>{try{msSuona(id);}catch(e){}};
RKEYS.push('mossaId','mossaT0','mossaDur','msN','msS','msC');
const _riSpt=mpRecvInto;mpRecvInto=function(R,m){_riSpt.apply(this,arguments);
  if(m.mo){R.mossaId=m.mo;R.mossaT0=G.time-(m.mt||0);R.mossaDur=m.md||1;}else if(R.mossaId&&G.time-R.mossaT0>R.mossaDur)R.mossaId=null;
  // la mossa può essere già partita con il messaggio 'afx': in quel caso non riparte
  if(Array.isArray(m.mn)&&R.msV!==m.mn[1]){R.msV=m.mn[1];if(!(R.msN===m.mn[0]&&G.time-R.msS<.8)){R.msN=String(m.mn[0]);R.msS=G.time-(+m.mn[2]||0);}}
  R.pe=m.pe||'';R.au=m.au||'';R.cam=m.cam||null;R.csh=m.csh||0;R.cpu=m.cpu||0;
  if(SPEC.on&&R===SPEC.R)G.specTs=m.ts==null?1:m.ts;};
// l'interfaccia dell'amico al posto della propria (la propria si mette da parte e torna uguale all'uscita)
function sptPulisci(fr){for(const el of fr.querySelectorAll('script,iframe,object,embed,link,meta,base'))el.remove();
  for(const el of fr.querySelectorAll('*'))for(const a of [...el.attributes]){const n=a.name.toLowerCase(),v=a.value.trim().toLowerCase();if(n.startsWith('on')||((n==='href'||n==='src'||n==='xlink:href'||n==='action')&&v.startsWith('javascript')))el.removeAttribute(a.name);}}
function sptRadice(id){let s=SPT.salvati&&SPT.salvati.get(id);if(s)return s.el;if(!SPT_RADICI.includes(id))return null;let el=document.getElementById(id),nuovo=false;
  if(!el){el=document.createElement('div');el.id=id;document.body.appendChild(el);nuovo=true;}if(el.parentElement!==document.body)return null;
  if(!SPT.salvati){SPT.salvati=new Map();document.body.classList.add('spt-on');}const fr=document.createDocumentFragment();while(el.firstChild)fr.appendChild(el.firstChild);
  s={el,h:el.hidden,c:el.className,s:el.style.cssText,fr,inert:el.inert,nuovo};SPT.salvati.set(id,s);el.inert=true;return el;}
function sptUiApplica(m){if(!SPEC.on||!SPEC.built)return;
  for(const [id,h,cl,css,n] of m.r||[]){const el=sptRadice(id);if(!el)continue;el.hidden=!!h;el.className=(cl||'')+' spt-specchio';el.style.cssText=css||'';while(el.children.length>n)el.lastElementChild.remove();}
  for(const [id,i,html] of m.c||[]){const el=sptRadice(id);if(!el)continue;if(i<0){el.textContent=html;continue;}
    const t=document.createElement('template');t.innerHTML=html;sptPulisci(t.content);const nu=t.content.firstElementChild;if(!nu)continue;
    const old=el.children[i];if(old)old.replaceWith(nu);else{while(el.children.length<i)el.appendChild(document.createElement('span'));el.appendChild(nu);}}}
function sptUiRipristina(){if(!SPT.salvati)return;for(const s of SPT.salvati.values()){const el=s.el;if(s.nuovo){el.remove();continue;}el.textContent='';el.appendChild(s.fr);el.hidden=s.h;el.className=s.c;el.style.cssText=s.s;el.inert=s.inert;}SPT.salvati=null;document.body.classList.remove('spt-on');}
const _smSpt=specMsg;specMsg=function(m){if(m&&m.t==='ui'){if(m.via)sptUiRipristina();else sptUiApplica(m);return;}return _smSpt.apply(this,arguments);};
const _srmSpt=specRelayMsg;specRelayMsg=function(b){const r=_srmSpt.apply(this,arguments);if(SPEC.on&&b&&Array.isArray(b.ui))for(const m of b.ui)specQueue(m);return r;};
const _seSpt=specExit;specExit=function(){try{sptUiRipristina();}catch(e){console.warn('spettatore ui',e);}G.specTs=null;SPT.camOk=false;SPT.hzFl=-1;sptCompagniaVia();return _seSpt.apply(this,arguments);};
// con l'interfaccia vera dell'amico, le barre doppie del riquadro spettatore non servono
const _sbSpt=specBars;specBars=function(R){if(SPT.salvati&&SPT.salvati.has('hud')){$('sbBars').hidden=true;return;}return _sbSpt.apply(this,arguments);};
// la sua telecamera, con le sue scosse
const sptV1=new THREE.Vector3(),sptV2=new THREE.Vector3();
const _ucSpt=updCamera;updCamera=function(dt){_ucSpt(dt);const R=SPEC.on&&SPEC.R;
  if(!R||!R.cam||G.state!=='spec'||!SPEC.built||!['play','bossintro','upgrade','over','loot'].includes(R.st)||R.fl!==G.floor){SPT.camOk=false;return;}
  const c=R.cam;sptV1.set(c[0],c[1],c[2]);sptV2.set(c[3],c[4],c[5]);
  if(!SPT.camOk||SPT.cp.distanceTo(sptV1)>10){SPT.cp.copy(sptV1);SPT.cl.copy(sptV2);SPT.camOk=true;}else{const k=damp(dt,14);SPT.cp.lerp(sptV1,k);SPT.cl.lerp(sptV2,k);}
  camPos.copy(SPT.cp);camLook.copy(SPT.cl);camShake.v=Math.max(camShake.v,R.csh||0);G.camPunch=Math.max(G.camPunch||0,R.cpu||0);
  const s=(reduced||!SETTINGS.shake)?0:camShake.v*camShake.v*0.9*(SETTINGS.calm?0.4:1),st=camShake.t||0,pz=G.camPunch*G.camPunch*6;
  camera.position.set(camPos.x+s*(Math.sin(st*1.7)*0.7+Math.sin(st*3.1+1)*0.4),camPos.y+s*(Math.sin(st*2.3+2)*0.7+Math.sin(st*3.7)*0.4),camPos.z-pz);camera.lookAt(camLook);if(s>0)camera.rotateZ(s*0.035*Math.sin(st*1.3));};
// trappole e oggetti del piano: stessi posti, stessi stati; si muovono da soli ma non fanno male a nessuno
const _spSpt=specProps;specProps=function(m){_spSpt.apply(this,arguments);if(!SPEC.built||G.state!=='spec'||m.f!==G.floor||!Array.isArray(m.hz))return;
  if(SPT.hzFl!==G.floor){SPT.hzFl=G.floor;for(const h of G.haz||[])if(h.g&&h.g.parent)h.g.parent.remove(h.g);G.haz=[];
    for(const [i,k,x,rw] of m.hz){try{const h=hzCrea(k,x,rw);h.i=i;G.haz.push(h);}catch(e){}}}
  for(const [i,k,x,rw,st] of m.hz){const h=G.haz.find(q=>q.i===i);if(!h||(h.state||0)===st)continue;
    try{if(k==='barile'){if(st===1&&h.state===0){h.state=1;h.t=99;try{scMiccia(h);}catch(e){}}else if(st>=2)sptBarile(h);}
      else if(k==='lampadario'){if(st===1&&h.state===0){h.state=1;h.vy=0;}else if(st>=2&&h.state<2)sptLampadario(h);}
      else if((k==='botte'||k==='farina')&&h.state===0&&st===1)hzTrigger(h,x<0?1:-1,null,true);
      else if(k==='muro'&&h.state===0&&st>=1){h.state=st;if(h.slab){h.g.remove(h.slab);burst(h.x,1.5,0x8a8279,36,8,3,0.6,-2.7);}}}catch(e){}}};
function sptBarile(h){if(h.state===2)return;h.state=2;levelGroup.remove(h.g);try{scScoppio(h);}catch(e){}}
function sptLampadario(h){h.state=2;h.g.position.y=0.15;h.g.rotation.z=0.12;h.t=4;}
const _sfSpt=specFloor;specFloor=function(){G.haz=[];SPT.hzFl=-1;SPT.camOk=false;return _sfSpt.apply(this,arguments);};
function sptHzTick(dt){if(!G.haz||!G.haz.length)return;const bk=[hurtPlayer,hitEnemy,barrelBoom,chandCrash];
  hurtPlayer=()=>{};hitEnemy=()=>{};barrelBoom=h=>{h.t=99;};chandCrash=sptLampadario;
  try{hzTick(dt);}catch(e){}finally{[hurtPlayer,hitEnemy,barrelBoom,chandCrash]=bk;}}
// chi gli sta intorno: famiglio, lame rotanti, aura e animaletto dei cosmetici
const _cosSpt=cosOf;cosOf=function(cat){const R=G.specCos||(SPEC.on&&SPEC.R);if(R){if(cat==='pet')return COS_BY[R.pe]||null;if(cat==='aura')return COS_BY[R.au]||null;return null;}return _cosSpt.apply(this,arguments);};
function sptLame(){const ll=lvC('lame');if(!ll){if(BLADES.g)BLADES.g.visible=false;return;}if(!BLADES.g)BLADES.g=bladesBuild();try{msLameNuove();}catch(e){}BLADES.g.visible=true;
  const n=ll>1?3:2,Rr=ll>1?1.9:1.6,sc=ll>1?1.25:1,now=G.time;BLADES.list.forEach((b,i)=>{b.visible=i<n;if(i>=n)return;const a=now*4+i*Math.PI*2/n;b.position.set(P.x+Math.cos(a)*Rr,P.y+1+Math.sin(a)*Rr*0.8,0.4);b.rotation.z=a+Math.PI/2;b.scale.setScalar(sc);});}
function sptCompagnia(dt){const R=SPEC.R;if(!R||!R.hero||!R.hero.root.visible||!R.cls)return;
  const K=['x','y','z','face','vx','vy','onGround','dead'],bk={hero,cls:G.cls,lv:G.lv,st:G.state,p:{}};for(const k of K)bk.p[k]=P[k];
  hero=R.hero;G.cls=R.cls;G.lv=SPEC.lv||{};G.state='play';P.x=R.x;P.y=R.y;P.z=R.z||0;P.face=R.face||1;P.vx=R.vx||0;P.vy=R.vy||0;P.onGround=R.onGround;P.dead=!!R.dead;G.specCos=R;
  try{try{famTick(dt);}catch(e){}try{auraTick(dt);}catch(e){}try{petTick(dt);}catch(e){}try{sptLame();}catch(e){}}
  finally{hero=bk.hero;G.cls=bk.cls;G.lv=bk.lv;G.state=bk.st;for(const k of K)P[k]=bk.p[k];G.specCos=null;}}
function sptCompagniaVia(){try{famVia();}catch(e){}if(BLADES.g)BLADES.g.visible=false;try{petSet(null);}catch(e){}}
const _uhvSpt=updHeroVisual;updHeroVisual=function(dt){_uhvSpt(dt);if(!SPEC.on||!SPEC.built||G.state!=='spec')return;
  try{if(audioOk())msSuoniCarica();}catch(e){}sptHzTick(dt);sptCompagnia(dt);};
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{specQueue:m=>specQueue(m),specExit:(...a)=>specExit(...a),startFloor:f=>startFloor(f),SPT:()=>SPT,specInfo:()=>specInfo(),
  guardato:send=>{const c={open:true,send,close(){}};SPB.conns.push(c);send(specInfo());},hurtPlayer:(...a)=>hurtPlayer(...a),openUpgrade:()=>openUpgrade()});
