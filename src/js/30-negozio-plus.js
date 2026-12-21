
/* =========================================================
   NEGOZIO ARRICCHITO
   - Cosmetici (scheda nuova): scie dell'arma, effetti quando uccidi, aure, titoli, cornici del nome, compagni
   - Oggetti per una scalata: Amuleto, Chiave d'oro, Pergamena, Tonico (si preparano e si consumano a inizio scalata)
   - Offerta della settimana, garanzia sulle casse leggendarie, rinnovo delle skin di oggi, pacchetti
   ========================================================= */

/* ---------- cosmetici ---------- */
const COS_CATS=[['trail','Scie dell\'arma','il colore del fendente'],['kill','Effetti uccisione','quando finisci un nemico'],['aura','Aure','intorno al tuo eroe'],
  ['pet','Compagni','ti seguono ovunque, solo per bellezza'],['title','Titoli','sotto il tuo nome'],['frame','Cornici','intorno al tuo nome']];
const COS_LIST=[
  {id:'tr_brace',cat:'trail',n:'Scia di brace',d:'Fendenti color fuoco',r:1,col:0xff7a2e},
  {id:'tr_gelo',cat:'trail',n:'Scia gelida',d:'Fendenti azzurro ghiaccio',r:1,col:0x8fdcff},
  {id:'tr_veleno',cat:'trail',n:'Scia velenosa',d:'Fendenti verde acido',r:1,col:0x7fe08a},
  {id:'tr_ombra',cat:'trail',n:'Scia d\'ombra',d:'Fendenti viola profondo',r:2,col:0xb88cff},
  {id:'tr_oro',cat:'trail',n:'Scia d\'oro',d:'Fendenti d\'oro puro',r:2,col:0xffd27a},
  {id:'tr_arc',cat:'trail',n:'Scia arcobaleno',d:'Il colore cambia di continuo',r:4,rain:true},
  {id:'kf_pira',cat:'kill',n:'Pira',d:'Il nemico brucia in una colonna di fuoco',r:2,col:0xff7a2e},
  {id:'kf_gelo',cat:'kill',n:'Frantumi',d:'Spuntoni di ghiaccio e schegge',r:2,col:0x8fdcff},
  {id:'kf_cori',cat:'kill',n:'Coriandoli',d:'Festa a ogni nemico sconfitto',r:1,col:0xffd27a},
  {id:'kf_anime',cat:'kill',n:'Anime',d:'Lo spirito sale verso il soffitto',r:2,col:0xb88cff},
  {id:'kf_fulmine',cat:'kill',n:'Fulmine del cielo',d:'Un fulmine colpisce il nemico caduto',r:3,col:0xfff27a},
  {id:'kf_buco',cat:'kill',n:'Buco nero',d:'Il nemico viene risucchiato in un vortice',r:4,col:0x7a4aff},
  {id:'au_brace',cat:'aura',n:'Aura di brace',d:'Scintille che salgono',r:2,col:0xff7a2e},
  {id:'au_neve',cat:'aura',n:'Aura di neve',d:'Fiocchi che cadono intorno a te',r:2,col:0xe8f6ff},
  {id:'au_ombra',cat:'aura',n:'Aura d\'ombra',d:'Fumo viola ai tuoi piedi',r:3,col:0x7a4aff},
  {id:'au_lucciole',cat:'aura',n:'Lucciole',d:'Piccole luci che ti girano intorno',r:3,col:0xd8ff7a},
  {id:'au_stelle',cat:'aura',n:'Polvere di stelle',d:'Stelle d\'oro e bianche che brillano',r:4,col:0xffe08a},
  {id:'pet_luc',cat:'pet',n:'Lucciola',d:'Una lucina che ti svolazza accanto',r:2,col:0xd8ff7a},
  {id:'pet_slime',cat:'pet',n:'Melmina',d:'Una piccola melma amica che saltella',r:2,col:0x7fe08a},
  {id:'pet_gufo',cat:'pet',n:'Gufetto',d:'Sbatte le ali e ti tiene d\'occhio',r:3,col:0xc9a06a},
  {id:'pet_teschio',cat:'pet',n:'Teschietto',d:'Un teschio con una fiammella viola',r:3,col:0xb88cff},
  {id:'pet_drago',cat:'pet',n:'Draghetto',d:'Un drago in miniatura, raro',r:4,col:0xff4a2e},
  {id:'ti_scal',cat:'title',n:'Scalatore',d:'Per chi sale senza fermarsi',r:1},
  {id:'ti_senza',cat:'title',n:'Senza paura',d:'Nessun guardiano ti spaventa',r:1},
  {id:'ti_drago',cat:'title',n:'Ammazzadraghi',d:'Per chi ha visto la cima',r:2},
  {id:'ti_combo',cat:'title',n:'Maestro di combo',d:'Colpi a raffica',r:2},
  {id:'ti_re',cat:'title',n:'Re della torre',d:'Il titolo più ambito',r:3},
  {id:'fr_oro',cat:'frame',n:'Cornice d\'oro',d:'Bordo dorato',r:1,col:'#ffd27a'},
  {id:'fr_gelo',cat:'frame',n:'Cornice di ghiaccio',d:'Bordo azzurro',r:1,col:'#8fdcff'},
  {id:'fr_brace',cat:'frame',n:'Cornice di brace',d:'Bordo che arde',r:2,col:'#ff7a2e'},
  {id:'fr_reale',cat:'frame',n:'Cornice regale',d:'Bordo viola e oro',r:3,col:'#b88cff'},
  {id:'fr_neon',cat:'frame',n:'Cornice neon',d:'Bordo rosa che pulsa',r:4,col:'#ff4dd8'}];
const COS_R=[null,{n:'Comune',css:'#c9c1b0'},{n:'Raro',css:'#5aa9ff'},{n:'Epico',css:'#c27bff'},{n:'Leggendario',css:'#ffb347'}];
const COS_P=[0,1500,3200,5800,9500];
const COS_BY={};for(const c of COS_LIST){c.p=COS_P[c.r];COS_BY[c.id]=c;}
// ogni giorno il Mercante porta 6 cosmetici: 2 comuni, 2 rari, 1 epico, 1 leggendario (uguali per tutti)
const COS_DAY=[[1,2],[2,2],[3,1],[4,1]];
function cosToday(){let s=((dayNo()*2246822519)^0x5bd1e995)>>>0;const rnd=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};const out=[];
  for(const [r,n] of COS_DAY){const pool=COS_LIST.filter(c=>c.r===r);for(let i=0;i<n&&pool.length;i++)out.push(pool.splice(Math.floor(rnd()*pool.length),1)[0]);}
  return out;}
const COS=Object.assign({own:[],sel:{}},store.get('cosm',{}));const saveCos=()=>store.set('cosm',COS);
const cosOwn=id=>COS.own.includes(id);let cosOf=cat=>{const id=COS.sel[cat];return id&&cosOwn(id)?COS_BY[id]:null;};
const hexCss=h=>typeof h==='string'?h:'#'+(h||0).toString(16).padStart(6,'0');

/* ---------- oggetti per una scalata ---------- */
const RUN_ITEMS=[
  {id:'amu',n:'Amuleto del mercante',d:'+50% rubini raccolti per tutta la scalata',p:220,col:'#ff4d6a'},
  {id:'key',n:'Chiave d\'oro',d:'Il primo forziere che apri dà sempre un oggetto almeno Epico',p:650,col:'#ffd27a'},
  {id:'scr',n:'Pergamena del sapere',d:'Appena entri nella torre scegli un potenziamento su tre',p:450,col:'#c7a8ff'},
  {id:'ton',n:'Tonico del viandante',d:'+25% vita massima finché non batti il primo guardiano',p:180,col:'#7fe08a'}];
const RI_MAX=5;
const RI=Object.assign({n:{},prep:{}},store.get('runitems',{}));const saveRI=()=>store.set('runitems',RI);
const riN=id=>RI.n[id]||0;
const RUN_PACK_P=Math.round(RUN_ITEMS.reduce((s,o)=>s+o.p,0)*0.75);

/* ---------- garanzia sulle casse leggendarie e rinnovo delle skin ---------- */
const PITY_N=10;let PITY=store.get('crpity',0);
const SKRR_P=150,SKRR_MAX=3;let SKRR=store.get('skrr',{d:0,n:0});const skrrN=()=>SKRR.d===dayNo()?SKRR.n:0,skrrMax=()=>rubGratis()?Infinity:SKRR_MAX;   // zero rinnova quanto vuole
// stesse skin per tutti finché non le rinnovi tu
dailySkins=function(){let s=((dayNo()*2654435761)+skrrN()*0x9E3779B1)>>>0;const rnd=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};
  const cls=CLASSES.filter(c=>SKINS[c.id]&&SKINS[c.id].length).map(c=>c.id),vs=Object.keys(VARS).filter(v=>v!=='venom'&&!VARS[v].premio),out=[];
  while(out.length<3&&cls.length){const cid=cls.splice(Math.floor(rnd()*cls.length),1)[0];const v=vs.splice(Math.floor(rnd()*vs.length),1)[0];
    out.push(sKey(cid,Math.floor(rnd()*Math.min(3,SKINS[cid].length)),v));}
  return out;};
// le casse: la leggendaria è sicura dopo 9 senza
function crateRoll(cr){const f=Math.max(5,STATS.best||1);let r=Math.max(cr.min,rollRarity(f,0));if(cr.leg&&Math.random()<cr.leg)r=4;
  if(cr.id==='leggenda'){if(PITY>=PITY_N-1)r=4;PITY=r>=4?0:PITY+1;store.set('crpity',PITY);}
  r=Math.min(4,r);const o=Math.random()<0.5?makeWeapon(G.cls.weapon,r,f):makeGear(pick(Object.keys(GEAR)),r,f);invAdd(o);saveInv();return o;}
openCrate=function(cr){const o=crateRoll(cr);crateShow(cr,o);return o;};

/* ---------- disegni per le schede del negozio ---------- */
function cosPic(c){const col=hexCss(c.col||'#ffd27a');
  if(c.cat==='trail'){const st=c.rain?'url(#rg-'+c.id+')':col;
    return `<svg class="cos-pic" viewBox="0 0 100 100" aria-hidden="true">${c.rain?`<defs><linearGradient id="rg-${c.id}" x1="0" x2="1"><stop offset="0" stop-color="#ff4d6a"/><stop offset=".25" stop-color="#ffd27a"/><stop offset=".5" stop-color="#7fe08a"/><stop offset=".75" stop-color="#8fdcff"/><stop offset="1" stop-color="#b88cff"/></linearGradient></defs>`:''}
      <path d="M14 78 Q30 20 86 22" fill="none" stroke="${st}" stroke-width="13" stroke-linecap="round" opacity=".35"/><path d="M18 74 Q34 26 84 24" fill="none" stroke="${st}" stroke-width="6" stroke-linecap="round"/><path d="M22 70 Q38 32 82 26" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".8"/>
      <rect x="66" y="58" width="5" height="30" rx="2" fill="#c9cdd6" transform="rotate(-40 68 73)"/><rect x="60" y="80" width="17" height="5" rx="2" fill="#8a6a3a" transform="rotate(-40 68 82)"/></svg>`;}
  if(c.cat==='kill'){const cs=c.id==='kf_cori'?['#ff4d6a','#ffd27a','#7fe08a','#8fdcff','#b88cff']:[col,'#fff',col];let s='';
    for(let i=0;i<12;i++){const a=i/12*Math.PI*2,r1=14,r2=34+(i%2)*8;s+=`<line x1="${50+Math.cos(a)*r1}" y1="${52+Math.sin(a)*r1}" x2="${50+Math.cos(a)*r2}" y2="${52+Math.sin(a)*r2}" stroke="${cs[i%cs.length]}" stroke-width="${i%2?3:5}" stroke-linecap="round"/>`;}
    if(c.id==='kf_buco')s=`<circle cx="50" cy="52" r="30" fill="none" stroke="${col}" stroke-width="3" stroke-dasharray="6 5"/><circle cx="50" cy="52" r="20" fill="none" stroke="#c7a8ff" stroke-width="4" stroke-dasharray="10 6"/><circle cx="50" cy="52" r="10" fill="#0b0614" stroke="#fff" stroke-width="1.5"/>`;
    return `<svg class="cos-pic" viewBox="0 0 100 100" aria-hidden="true">${s}<circle cx="50" cy="52" r="9" fill="${c.id==='kf_buco'?'#0b0614':'#fff'}" opacity=".9"/></svg>`;}
  if(c.cat==='aura')return `<span class="cos-aura" style="--ac:${col}"><i></i><i></i><i></i><i></i><i></i><i></i><b></b></span>`;
  if(c.cat==='title')return `<span class="cos-tagp"><b>${esc(MP.name())}</b><small>${esc(c.n)}</small></span>`;
  if(c.cat==='frame')return `<span class="cos-tagp fr" data-fr="${c.id}" style="--fc:${col}"><b>${esc(MP.name())}</b></span>`;
  if(c.cat==='pet'){const im=petThumb(c.id);return im?`<img class="cos-petimg" src="${im}" alt="">`:`<span class="cos-aura" style="--ac:${col}"><b></b></span>`;}
  return '';}
const COS_CAT1={trail:'Scia dell\'arma',kill:'Effetto uccisione',aura:'Aura',pet:'Compagno',title:'Titolo',frame:'Cornice'};
function shPay(p){if(rubDisp()<p)return false;COINS.n-=rubSpesa(p);saveCoins();coinHud();sfx('pick');tributo(p);return true;}
$('shop').addEventListener('click',e=>{
  const cb=e.target.closest('[data-cbuy]');if(cb&&!cb.disabled){const c=COS_BY[cb.dataset.cbuy];if(!c||cosOwn(c.id)||!cosToday().includes(c))return;if(!shPay(c.p))return;
    COS.own.push(c.id);COS.sel[c.cat]=c.id;saveCos();cosApply();toast('Nuovo cosmetico!',c.n+' · già in uso');renderShop();return;}
  const cw=e.target.closest('[data-cwear]');if(cw){const c=COS_BY[cw.dataset.cwear];if(!c||!cosOwn(c.id))return;if(COS.sel[c.cat]===c.id)delete COS.sel[c.cat];else COS.sel[c.cat]=c.id;saveCos();cosApply();sfx('equip');renderShop();return;}
  const rb=e.target.closest('[data-ribuy]');if(rb&&!rb.disabled){const o=RUN_ITEMS.find(x=>x.id===rb.dataset.ribuy);if(!o||riN(o.id)>=RI_MAX)return;if(!shPay(o.p))return;
    RI.n[o.id]=riN(o.id)+1;RI.prep[o.id]=true;saveRI();toast(o.n,`Ne hai ${RI.n[o.id]} · pronto per la prossima scalata`);renderShop();return;}
  const rp=e.target.closest('[data-riprep]');if(rp){const id=rp.dataset.riprep;RI.prep[id]=!RI.prep[id];saveRI();sfx('ui');renderShop();return;}
  const bd=e.target.closest('[data-bundle]');if(bd&&!bd.disabled){const k=bd.dataset.bundle;
    if(k==='run'){if(!RUN_ITEMS.every(o=>riN(o.id)<RI_MAX)||!shPay(RUN_PACK_P))return;for(const o of RUN_ITEMS){RI.n[o.id]=riN(o.id)+1;RI.prep[o.id]=true;}saveRI();toast('Pacchetto della scalata','4 oggetti pronti per la prossima scalata');renderShop();return;}
}
  const rr=e.target.closest('[data-rr]');if(rr&&!rr.disabled){if(skrrN()>=skrrMax()||!shPay(SKRR_P))return;SKRR={d:dayNo(),n:skrrN()+1};store.set('skrr',SKRR);toast('Skin rinnovate','Il mercante tira fuori altre 3 skin');renderShop();return;}
});

/* ---------- oggetti per la scalata: si consumano quando entri nella torre ---------- */
G.rb=null;
const _srRI=startRun;
startRun=function(){const was=G.scene;G.rb=null;const r=_srRI.apply(this,arguments);
  if(G.scene==='tower'&&was!=='tower'&&!G.pvp&&!G.tutorial&&!RESUMING){
    const used=RUN_ITEMS.filter(o=>RI.prep[o.id]&&riN(o.id)>0);
    if(used.length){G.rb={};for(const o of used){RI.n[o.id]--;if(!RI.n[o.id])RI.prep[o.id]=false;G.rb[o.id]=true;}saveRI();
      if(G.rb.ton){const add=Math.round(S.maxHp*0.25);S.maxHp+=add;P.hp=S.maxHp;G.rb.ton=add;}
      if(G.rb.scr)G.rbScroll=1.1;
      setTimeout(()=>toast('Oggetti della scalata',used.map(o=>o.n).join(' · ')),1800);}}
  return r;};
const _ecRI=enterCellar;enterCellar=function(){G.rb=null;G.rbScroll=0;return _ecRI.apply(this,arguments);};
// Amuleto: +50% rubini raccolti nella torre
const _acRI=addCoins;addCoins=function(n,x,y){if(G.rb&&G.rb.amu&&G.scene==='tower'&&x!=null&&n>0)n=Math.round(n*1.5);return _acRI(n,x,y);};
// Chiave d'oro: il primo forziere che apri dà un oggetto almeno Epico
// (il forziere prima fa la sua animazione: il bottino si decide in chestBurst, lì si alza la rarità)
let KEYC=false;
const _rrRI=rollRarity;rollRarity=function(f,m){const r=_rrRI.apply(this,arguments);return KEYC?Math.max(3,r):r;};
const _ocRI=openChest;openChest=function(c){if(c&&!c.open&&!c.fx&&G.rb&&G.rb.key){G.rb.key=false;c.gkey=true;}return _ocRI.apply(this,arguments);};
const _cbRI=chestBurst;chestBurst=function(c){if(!c||!c.gkey)return _cbRI.apply(this,arguments);c.gkey=false;c.bonus=true;KEYC=true;
  try{return _cbRI.apply(this,arguments);}finally{KEYC=false;popNum(c.x,c.y+2.4,'Chiave d\'oro!','crit');sfx('legend');}};
// Tonico: resta finché non batti il primo guardiano (entri nel piano dopo); vale anche se ricalcoli l'equipaggiamento
const _alRI=applyLoadout;applyLoadout=function(){const r=_alRI.apply(this,arguments);if(G.rb&&typeof G.rb.ton==='number'&&G.scene==='tower')S.maxHp+=G.rb.ton;return r;};
const _sfRI=startFloor;startFloor=function(f){if(G.rb&&typeof G.rb.ton==='number'&&f>1&&isBossFloor(f-1)){S.maxHp=Math.max(1,S.maxHp-G.rb.ton);P.hp=Math.min(P.hp,S.maxHp);G.rb.ton=false;setTimeout(()=>toast('Il tonico svanisce','Torni alla tua vita normale'),900);}
  return _sfRI.apply(this,arguments);};
// Pergamena: appena sei nella torre (e non c'è già un'altra scelta aperta) scegli un potenziamento
const _upRI=update;update=function(dt){_upRI(dt);
  if(G.rbScroll>0&&G.state==='play'&&!P.dead&&!(G.warpPick>0)&&G.scene==='tower'){G.rbScroll-=dt;if(G.rbScroll<=0){G.rbScroll=0;openUpgrade();$('upEyebrow').textContent='Pergamena del sapere';$('upNext').textContent='Scegli un potenziamento: vale fino alla fine della scalata.';}}};

/* ---------- scie dell'arma ---------- */
function trailCol(){const c=cosOf('trail');if(!c)return null;return c.rain?null:c.col;}
const _rbPlus=ribbonUpd;ribbonUpd=function(R){const c=R===hero?cosOf('trail'):null;RIB_LIFE=c?0.26:RIB_LIFE0;_rbPlus(R);RIB_LIFE=RIB_LIFE0;
  const rib=ribOf(R),mu=rib.m.material.uniforms;if(!c){if(mu.uOp)mu.uOp.value=1;rib.m.material.blending=THREE.NormalBlending;return;}
  if(c.rain)mu.uColor.value.setHSL((G.time*0.7)%1,0.95,0.6);else mu.uColor.value.setHex(c.col);
  // scia del negozio: nastro pieno e luminoso, con scintille del suo colore lungo la lama
  if(mu.uOp)mu.uOp.value=2.2;if(rib.m.material.blending!==THREE.AdditiveBlending){rib.m.material.blending=THREE.AdditiveBlending;rib.m.material.needsUpdate=true;}
  if(rib.m.visible&&P.atk&&rib.s.length){const s=rib.s[rib.s.length-1],col=mu.uColor.value.getHex();burst(s.p.x,s.p.y,col,2,1.6,0.6,0,s.p.z);if(Math.random()<0.5)burst((s.p.x+s.b.x)/2,(s.p.y+s.b.y)/2,0xffffff,1,1,0.4,0,s.p.z);}};
const _utPlus=updTrail;updTrail=function(dt){const r=_utPlus(dt);const c=cosOf('trail');if(c&&trailMat&&streakMat){const col=c.rain?new THREE.Color().setHSL((G.time*0.7)%1,0.9,0.62).getHex():c.col;
  trailMat.uniforms.uColor.value.setHex(col);streakMat.uniforms.uColor.value.setHex(col);}return r;};

/* ---------- effetti quando uccidi ---------- */
const _heCos=hitEnemy;hitEnemy=function(e){if(e&&!e.dead)e._mh=G.time;return _heCos.apply(this,arguments);};
const _keCos=killEnemy;killEnemy=function(e){const was=e&&e.dead,r=_keCos.apply(this,arguments);
  if(e&&!was&&e.dead&&G.scene==='tower'&&e.pvp==null&&G.time-(e._mh!=null?e._mh:-9)<0.8){const c=cosOf('kill');if(c)try{killFx(c,e.x,e.y+(e.h||1)*0.5,e.type==='boss');}catch(err){}}
  return r;};
function killFx(c,x,y,big){const k=big?1.8:1;
  switch(c.id){
  case 'kf_pira':fxPillar(x,0,0,0xff7a2e,0.55*k,5*k,0.7);burst(x,y,0xff7a2e,22*k,6,6,-0.3);burst(x,y,0xffd27a,12*k,4,5,-0.2);break;
  case 'kf_gelo':fxSpikes(x,0,0,0x8fdcff,8,0.9*k,1.1*k,0.8);burst(x,y,0xdff4ff,22*k,7,3);burst(x,y,0x8fdcff,10,5,2);break;
  case 'kf_cori':for(const col of [0xff4d6a,0xffd27a,0x7fe08a,0x8fdcff,0xb88cff])burst(x,y+0.3,col,6*k,7,6,0.6);break;
  case 'kf_anime':fxPillar(x,0,0,0xb88cff,0.3*k,6,0.9);burst(x,y,0xb88cff,14*k,2,7,-0.6);burst(x,y+0.5,0xffffff,6,1.5,6,-0.5);fxRing(x,0.06,0,0xb88cff,1.6*k,0.5);break;
  case 'kf_fulmine':lightning(x+rand(-1.2,1.2),CEIL-0.4,x,y);burst(x,y,0xfff27a,20*k,8,3);fxRing(x,0.06,0,0xfff27a,2*k,0.4);sfx('zap');break;
  case 'kf_buco':fxRing(x,y,0,0x7a4aff,2.4*k,0.6,true,0);fxRing(x,y,0,0xc7a8ff,1.4*k,0.45,true,0);for(let i=0;i<10;i++){const a=i/10*TAU;burst(x+Math.cos(a)*1.4,y+Math.sin(a)*1.1,0x7a4aff,2,1.5,0,-0.2);}burst(x,y,0x0b0614,16*k,3,1,0);break;}}

/* ---------- aure ---------- */
let auraT=0;
function auraTick(dt){const c=cosOf('aura');if(!c||!hero||!hero.root.visible||(SPEC.on&&!G.specCos))return;const st=G.state;if(st!=='play'&&st!=='cellar'&&st!=='climb'&&st!=='enter'&&!(st==='shop'&&CV.on))return;
  auraT-=dt;if(auraT>0)return;auraT=0.075;const x=P.x,y=P.y,z=P.z||0;
  switch(c.id){
  case 'au_brace':burst(x+rand(-0.45,0.45),y+rand(0.05,0.8),Math.random()<0.7?0xff7a2e:0xffd27a,1,0.6,2.2,-0.25,z+rand(-0.3,0.3));break;
  case 'au_neve':burst(x+rand(-0.8,0.8),y+rand(1.8,2.4),0xe8f6ff,1,0.4,0,0.12,z+rand(-0.4,0.4));break;
  case 'au_ombra':burst(x+rand(-0.5,0.5),y+0.1,Math.random()<0.6?0x7a4aff:0x2a1a4a,1,0.8,1.2,-0.1,z+rand(-0.3,0.3));break;
  case 'au_lucciole':{const a=G.time*2.2+Math.random()*TAU,r=0.7;burst(x+Math.cos(a)*r,y+0.9+Math.sin(G.time*3+a)*0.5,0xd8ff7a,1,0.15,0.2,0,z+Math.sin(a)*r*0.6);break;}
  case 'au_stelle':burst(x+rand(-0.7,0.7),y+rand(0.3,2.2),Math.random()<0.5?0xffe08a:0xffffff,1,0.3,0.4,0,z+rand(-0.4,0.4));break;}}

/* ---------- compagni: un piccolo modello che ti segue ---------- */
function petModel(id){const g=new THREE.Group(),bm=c=>new THREE.MeshBasicMaterial({color:c}),add=(c,o)=>new THREE.MeshBasicMaterial(Object.assign({color:c,transparent:true,opacity:0.35,depthWrite:false,blending:THREE.AdditiveBlending},o||{}));
  const parts={};
  if(id==='pet_luc'){mesh(sph(0.11,14,10),bm(0xf6ffb0),0,0,0,g,true);const h=mesh(sph(0.26,14,10),add(0xd8ff7a),0,0,0,g,true);parts.halo=h;
    for(const s of [-1,1]){const w=mesh(new THREE.PlaneGeometry(0.16,0.09),add(0xffffff,{opacity:0.6,side:THREE.DoubleSide}),s*0.1,0.06,0,g,true);w.rotation.z=s*0.5;(parts.wings=parts.wings||[]).push(w);}}
  else if(id==='pet_slime'){const m=toon(0x7fe08a,{emissive:0x1a5a2a,emissiveIntensity:0.4});const b=outline(mesh(sph(0.26,18,12),m,0,0.2,0,g),1.08);b.scale.set(1.1,0.8,1);parts.body=b;
    for(const s of [-1,1]){mesh(sph(0.055,10,8),bm(0xffffff),s*0.09,0.27,0.21,g,true);mesh(sph(0.03,8,6),bm(0x111111),s*0.09,0.27,0.255,g,true);}mesh(sph(0.07,10,8),bm(0xd8ffd0),0.08,0.36,0.12,g,true);}
  else if(id==='pet_gufo'){const br=toon(0x8a6a3a),lt=toon(0xe8d6b0);const b=outline(mesh(sph(0.22,16,12),br,0,0,0,g),1.08);b.scale.set(1,1.15,0.9);
    mesh(sph(0.14,14,10),lt,0,-0.04,0.12,g,true).scale.set(1,1.2,0.6);
    for(const s of [-1,1]){mesh(sph(0.075,12,10),bm(0xfff2c0),s*0.085,0.08,0.17,g,true);mesh(sph(0.04,10,8),bm(0x1a1208),s*0.085,0.08,0.235,g,true);
      const ear=mesh(new THREE.ConeGeometry(0.05,0.12,6),br,s*0.12,0.24,0,g);ear.rotation.z=-s*0.3;
      const w=outline(mesh(sph(0.12,12,8),br,s*0.2,-0.02,-0.02,g),1.1);w.scale.set(0.45,1,0.8);(parts.wings=parts.wings||[]).push(w);}
    mesh(new THREE.ConeGeometry(0.03,0.07,6),toon(0xffb347),0,0.0,0.22,g).rotation.x=Math.PI/2;}
  else if(id==='pet_teschio'){const bn=toon(0xf3ead7);const s=outline(mesh(sph(0.2,16,12),bn,0,0.04,0,g),1.08);s.scale.set(1,0.95,0.95);
    const j=mesh(rbox(0.22,0.09,0.18,0.03),bn,0,-0.13,0.03,g);parts.jaw=j;
    for(const k of [-1,1])mesh(sph(0.055,10,8),bm(0x14081e),k*0.075,0.05,0.165,g,true);
    for(const k of [-1,1])mesh(sph(0.025,8,6),bm(0xc7a8ff),k*0.075,0.05,0.2,g,true);
    const f=mesh(new THREE.ConeGeometry(0.1,0.32,10),add(0xb88cff,{opacity:0.75}),0,0.36,0,g,true);parts.flame=f;
    mesh(new THREE.ConeGeometry(0.05,0.18,8),add(0xffffff,{opacity:0.7}),0,0.31,0.01,g,true);}
  else if(id==='pet_drago'){const rd=toon(0xd8402a),bl=toon(0xffc56b);const b=outline(mesh(sph(0.17,16,12),rd,0,0,0,g),1.08);b.scale.set(1.3,1,0.9);
    const hd=outline(mesh(sph(0.13,14,10),rd,0.2,0.12,0,g),1.1);mesh(rbox(0.12,0.07,0.1,0.03),rd,0.31,0.09,0,g);mesh(sph(0.1,12,8),bl,0.02,-0.06,0.07,g,true).scale.set(1.2,0.7,0.6);
    for(const k of [-1,1]){mesh(sph(0.03,8,6),bm(0xffe08a),0.27,0.16,k*0.07,g,true);const hn=mesh(new THREE.ConeGeometry(0.025,0.1,6),bl,0.16,0.25,k*0.05,g);hn.rotation.z=0.5;
      const w=new THREE.Mesh(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0,0,0),new THREE.Vector3(-0.18,0.3,0),new THREE.Vector3(-0.36,0.04,0)]),toon(0xff7a5a,{side:THREE.DoubleSide}));
      w.geometry.setIndex([0,1,2]);w.geometry.computeVertexNormals();w.position.set(0,0.08,k*0.08);w.rotation.x=k*0.6;g.add(w);(parts.wings=parts.wings||[]).push(w);}
    const t=mesh(new THREE.ConeGeometry(0.06,0.3,8),rd,-0.3,-0.02,0,g);t.rotation.z=Math.PI/2+0.3;mesh(new THREE.ConeGeometry(0.05,0.08,4),bl,-0.45,0.02,0,g).rotation.z=Math.PI/2;}
  g.userData.parts=parts;return g;}
const PET_THUMB={};
function petThumb(id){if(PET_THUMB[id]!=null)return PET_THUMB[id];try{const m=petModel(id);m.scale.setScalar(id==='pet_luc'?3.4:1.75);
  // nelle anteprime le parti luminose si mescolerebbero col colore di sfondo: aloni via, il resto pieno
  m.traverse(o=>{const mt=o.material;if(!mt||!mt.transparent)return;if(mt.opacity<0.5){o.visible=false;return;}o.material=new THREE.MeshBasicMaterial({color:mt.color.clone(),side:mt.side});});m.rotation.y=-0.45;m.position.y=id==='pet_slime'?-0.4:0;
  const u=psURL(psShot(m,72,72,{cx:0,cy:0.05,h:1.5,dist:9}));disposeObj(m);return PET_THUMB[id]=u;}catch(e){return PET_THUMB[id]='';}}
const CPET={id:null,g:null,x:0,y:0,t:0};
function petSet(id){if(CPET.id===id)return;if(CPET.g){scene.remove(CPET.g);disposeObj(CPET.g);CPET.g=null;}CPET.id=id;if(!id)return;
  try{CPET.g=petModel(id);scene.add(CPET.g);CPET.x=P.x;CPET.y=P.y+1.8;CPET.g.position.set(CPET.x,CPET.y,0.4);}catch(e){CPET.g=null;}}
function petTick(dt){const c=cosOf('pet');petSet(c?c.id:null);const g=CPET.g;if(!g)return;
  const show=!!hero&&hero.root.visible&&(!SPEC.on||!!G.specCos)&&!['cine','intro','waking','select','wardrobe','menu'].includes(G.state)&&(G.scene==='tower'||G.scene==='cellar');g.visible=show;if(!show)return;
  CPET.t+=dt;const t=CPET.t,f=P.face||1,slime=CPET.id==='pet_slime';
  const tx=P.x-f*(slime?1.0:0.85),ty=slime?P.y:P.y+1.9+Math.sin(t*2.4)*0.12;
  CPET.x+=(tx-CPET.x)*damp(dt,slime?7:4.5);CPET.y+=(ty-CPET.y)*damp(dt,slime?10:4);
  const hop=slime?Math.abs(Math.sin(t*6))*0.32:0;g.position.set(CPET.x,CPET.y+hop,(P.z||0)+0.45);
  // guarda sempre dove va: quando cambia verso si gira (passando col muso dalla parte di chi guarda), non va mai all'indietro
  const dx=tx-CPET.x,vx=(CPET.x-(CPET.px==null?CPET.x:CPET.px))/Math.max(dt,.004);CPET.px=CPET.x;CPET.v=(CPET.v||0)+(clamp(vx,-12,12)-(CPET.v||0))*damp(dt,10);
  if(Math.abs(CPET.v)>.5)CPET.d=CPET.v>0?1:-1;else if(Math.abs(dx)<.3)CPET.d=f;const dr=CPET.d||f,co=Math.min(1,Math.abs(CPET.v)/4);
  // il draghetto è scolpito di profilo (muso a destra): a sinistra è mezzo giro; gli altri guardano avanti e si voltano di lato quanto più corrono
  const ry=CPET.id==='pet_drago'?(dr>0?-.28:-Math.PI+.28):dr*(.40+.75*co);g.rotation.y+=(ry-g.rotation.y)*damp(dt,CPET.id==='pet_drago'?9:8);
  const pp=g.userData.parts;
  if(pp.wings)pp.wings.forEach((w,i)=>{const s=i?1:-1;if(CPET.id==='pet_drago')w.rotation.x=s*(0.6+Math.sin(t*12)*0.5);else if(CPET.id==='pet_gufo')w.rotation.z=s*(0.2+Math.sin(t*14)*0.35);else w.rotation.z=s*(0.5+Math.sin(t*30)*0.6);});
  if(pp.halo){const k=1+Math.sin(t*5)*0.15;pp.halo.scale.setScalar(k);if(Math.random()<dt*6)burst(CPET.x,CPET.y,0xd8ff7a,1,0.2,0,0.1,0.45);}
  if(pp.body){const s=1-hop*0.6;pp.body.scale.set(1.1/s*0.92,0.8*s+0.05,1);}
  if(pp.flame){pp.flame.scale.set(1,1+Math.sin(t*14)*0.18,1);if(Math.random()<dt*5)burst(CPET.x,CPET.y+0.45,0xb88cff,1,0.3,1,-0.2,0.45);}
  if(pp.jaw)pp.jaw.position.y=-0.13-Math.max(0,Math.sin(t*3))*0.03;}
const _uhvCos=updHeroVisual;updHeroVisual=function(dt){_uhvCos(dt);try{auraTick(dt);petTick(dt);}catch(e){}if(SPEC.on&&SPEC.R&&SPEC.R.tag)cosTag(SPEC.R);};
function cosApply(){const c=cosOf('pet');petSet(c?c.id:null);heartbeat();}

/* ---------- titolo e cornice: li vedono gli altri (co-op, santuario, spettatori, amici) ---------- */
const _msCos=mpMyState;mpMyState=function(){const s=_msCos.apply(this,arguments);const ti=cosOf('title'),fr=cosOf('frame');if(ti)s.ti=ti.id;if(fr)s.fr=fr.id;return s;};
const _riCos=mpRecvInto;mpRecvInto=function(R,m){_riCos(R,m);R.ti=m.ti||'';R.fr=m.fr||'';};
function cosTag(R){const el=R.tag;if(!el)return;const ti=COS_BY[R.ti],fr=COS_BY[R.fr],tv=ti?ti.n:'',fv=fr?fr.id:'';
  if(el.dataset.ti!==tv){if(tv)el.dataset.ti=tv;else delete el.dataset.ti;R.tagW=0;}
  if(el.dataset.fr!==fv){if(fv){el.dataset.fr=fv;el.style.setProperty('--fc',fr.col);}else{delete el.dataset.fr;el.style.removeProperty('--fc');}}}
const _ptCos=mpPlaceTags;mpPlaceTags=function(){for(const R of [...MP.players.values(),...HUB.players.values()])if(R.tag)cosTag(R);return _ptCos.apply(this,arguments);};
// nella lista amici e nel profilo: titolo sotto il nome
const _hbCos=heartbeat;heartbeat=function(){_hbCos.apply(this,arguments);if(!fbOn()||!store.get('nameok',false))return;const ti=cosOf('title'),fr=cosOf('frame');
  fbPatch('players/'+encodeURIComponent(nameKey(MP.name())),{n:MP.name(),pid:PID,t:Date.now(),ti:ti?ti.id:'',fr:fr?fr.id:''}).catch(()=>{});};
const _slCos=statLine;statLine=function(p){const s=_slCos(p),ti=p&&COS_BY[p.ti];return ti?`<i class="cos-ti">${esc(ti.n)}</i> `+s:s;};

/* ---------- anteprima dei cosmetici: una scena vera su un piano della torre (la inquadra il file 60) ----------
   Il tuo eroe (quello vero, nel seminterrato dietro al negozio) corre verso un nemico, lo colpisce con tre
   fendenti e lo sconfigge; poi torna indietro e il nemico ricompare. Scia, effetto uccisione, aura e compagno
   sono quelli del gioco; titolo e cornice compaiono sopra la testa. */
const CV={c:null,on:false,t:0,ph:'run',pt:0,hits:0,base:0,dir:1,ex:0,e:null,cam:null,bk:null,respawn:0};
const _cosOfCv=cosOf;cosOf=function(cat){if(CV.on&&CV.c&&CV.c.cat===cat)return CV.c;return _cosOfCv(cat);};
function cvEnemy(){cvEnemyOff();try{const n=G.enemies.length;spawnEnemy('guard',{x:CV.ex,summon:true});const e=G.enemies[n];if(!e)return;
  e.cvPrev=true;e.face=-CV.dir;e.x=CV.ex;e.y=0;e.state='idle';e.sc=(e.sc||1)*1.1;CV.e=e;}catch(err){CV.e=null;}}
function cvEnemyOff(){const e=CV.e;CV.e=null;if(!e)return;e.dead=true;try{scene.remove(e.parts.root);disposeObj(e.parts.root);}catch(err){}const i=G.enemies.indexOf(e);if(i>=0)G.enemies.splice(i,1);}
function cvKill(){const e=CV.e;if(!e)return;const x=e.x,y=e.y+(e.h||2)*0.5,col=e.color||0xe8e0cc;cvEnemyOff();
  const k=cosOf('kill');if(k)try{killFx(k,x,y,false);}catch(err){}
  burst(x,y,col,18,6,5);sfx('die');for(let i=0;i<5;i++){const mm=new THREE.Mesh(chunkGeo,chunkMat(col));mm.scale.setScalar(rand(0.25,0.45));mm.position.set(x,y,0);scene.add(mm);G.chunks.push({m:mm,vx:rand(-4,4),vy:rand(4,8),vz:rand(-1,1.5),rx:rand(-10,10),rz:rand(-10,10),t:0});}
  CV.respawn=CV.c&&CV.c.cat==='kill'?1.15:1.6;}
/* Scie ed effetti uccisione: niente camminate, l'effetto si deve vedere subito e di continuo.
   Scia: un fendente dietro l'altro contro un nemico che regge. Uccisione: un colpo, il nemico cade, ne arriva un altro.
   Chi combatte da lontano tira davvero, e il tiro porta il colore della scia. */
const CVT=[];
function cvColpito(){const e=CV.e;if(!e)return;e.flash=0.10;e.flinch=0.2;burst(e.x,e.y+0.9,0xffffff,5,4,2);sfx('hit');if(CV.c&&CV.c.cat==='kill')cvKill();}
function cvTiro(){const tr=cosOf('trail'),arco=WTYPES[G.weapon.type].cast.kind==='arrow',col=tr?sciaCol(tr):(G.cls.fx||0xb48cff),M=boltMats(col),m=new THREE.Mesh(arco?arrowGeo:boltGeo,arco?(tr?M.halo:arrowMat):M.core);
  if(!arco||tr){const h=new THREE.Mesh(haloGeo,M.halo);h.scale.setScalar(arco?.8:1.25);m.add(h);m.add(new THREE.Mesh(boltTailGeo,M.tail));}m.position.set(P.x+P.face*.9,P.y+1.35,0);scene.add(m);CVT.push({m,tr,vx:9*P.face});}
function cvTiri(dt){for(let i=CVT.length-1;i>=0;i--){const q=CVT[i],p=q.m.position;p.x+=q.vx*dt;if(q.tr)burst(p.x-.2,p.y,sciaCol(q.tr),2,1.2,.5,0,0);if(!CV.on||!CV.e||p.x*CV.dir>=(CV.ex-.25*CV.dir)*CV.dir){scene.remove(q.m);CVT.splice(i,1);if(CV.on)cvColpito();}}}
function cvColpi(dt,cat){const lontano=!!WTYPES[G.weapon.type].cast;P.x=CV.base+CV.dir*(lontano?.1:1.2);P.vx=0;P.face=CV.dir;CV.ph='atk';CV.pt-=dt;
  if(CV.colpo>0){CV.colpo-=dt;if(CV.colpo<=0){if(lontano)cvTiro();else cvColpito();}}
  if(CV.pt<=0&&!P.atk&&CV.e&&!(CV.e.spawnT>0)){try{startAttack(true);}catch(e){}const A=P.atk;CV.colpo=A?A.wind+A.act*.45:.15;CV.hits++;CV.pt=cat==='kill'?.8:CV.hits%6===0?.5:.06;}}
function sciaCol(c){return c.rain?SCIA7[Math.floor(G.time*9)%SCIA7.length]:c.col;}
const SCIA7=[0xff5a5a,0xffa53a,0xffe14a,0x6ee06a,0x4ad8ff,0x6a8cff,0xd06aff];
// in partita: frecce e colpi magici prendono il colore della scia scelta (prima la scia si vedeva solo con le armi da mischia)
const _spScia=spawnProj;spawnProj=function(o){const c=o&&o.owner==='p'&&!o.ghost&&(o.kind==='bolt'||o.kind==='arrow')&&G.scene==='tower'?cosOf('trail'):null;if(c&&o.kind==='bolt')o.col=sciaCol(c);const r=_spScia.apply(this,arguments);
  if(c&&o.mesh){o.scia=c;if(o.kind==='arrow'){const M=boltMats(sciaCol(c));o.mesh.material=M.halo;o.mesh.add(new THREE.Mesh(boltTailGeo,M.tail));}}return r;};
const _upScia=updProjs;updProjs=function(dt){const r=_upScia.apply(this,arguments);for(const p of G.projs)if(p.scia&&!p.dead&&p.mesh)burst(p.mesh.position.x,p.mesh.position.y,sciaCol(p.scia),1,1,.45,0,0);return r;};
// aure, compagni, titoli, cornici: attacca tre volte, il nemico cade, corre indietro, corre avanti, ricomincia
function cvTick(dt){if(!CV.on)return;if(G.scene!=='cellar'||G.state!=='shop'){cvStop();return;}CV.t+=dt;
  P.landT-=dt;if(P.atk){P.atk.t+=dt;if(P.atk.t>=P.atk.wind+P.atk.act+P.atk.rec)P.atk=null;}
  if(CV.respawn>0){CV.respawn-=dt;if(CV.respawn<=0)cvEnemy();}
  // il nemico: nel negozio il gioco non lo aggiorna, quindi comparsa, lampo e sobbalzo vanno avanti qui
  {const e=CV.e;if(e){if(e.spawnT>0)e.spawnT=Math.max(0,e.spawnT-dt);if(e.flash>0)e.flash=Math.max(0,e.flash-dt);if(e.flinch>0)e.flinch=Math.max(0,e.flinch-dt);e.t=(e.t||0)+dt;}}
  cvTiri(dt);const cat=CV.c&&CV.c.cat;if(cat==='trail'||cat==='kill')return cvColpi(dt,cat);
  CV.pt-=dt;const near=CV.base+CV.dir*1.2,sp=4;
  if(CV.ph==='atk'){P.vx=0;P.face=CV.dir;if(CV.pt<=0&&!P.atk){if(CV.hits<3&&CV.e){try{startAttack(true);}catch(err){}CV.hits++;CV.pt=0.38;
        const e=CV.e;if(e){setTimeout(()=>{if(CV.e===e){e.flash=0.12;e.flinch=0.2;burst(e.x,e.y+0.5,0xffffff,5,4,2);sfx('hit');if(CV.hits>=3)cvKill();}},180);}}
      else if(!CV.e&&CV.hits>=3&&CV.pt<=-1.2){CV.ph='back';CV.hits=0;}}}
  else if(CV.ph==='back'){P.face=-CV.dir;P.vx=-CV.dir*sp;P.x+=P.vx*dt;if((P.x-CV.base)*CV.dir<=0){P.x=CV.base;P.vx=0;CV.ph='wait';CV.pt=0.7;}}
  else if(CV.ph==='wait'){P.vx=0;if(CV.pt<=0&&CV.e){CV.ph='fwd';}}
  else if(CV.ph==='fwd'){P.face=CV.dir;P.vx=CV.dir*sp;P.x+=P.vx*dt;if((P.x-near)*CV.dir>=0){P.x=near;P.vx=0;CV.ph='atk';CV.pt=0.15;CV.hits=0;}}
  if(CV.ph==='atk'&&CV.hits===0&&(P.x-near)*CV.dir<0){/* prima volta: l'eroe è ancora alla base */CV.ph='fwd';}}
function cvStop(){if(!CV.on)return;CV.on=false;CV.colpo=0;cvTiri(0);cvEnemyOff();if(CV.bk){P.x=CV.bk.x;P.y=CV.bk.y;P.face=CV.bk.face;}P.vx=0;P.atk=null;CV.c=null;
  const pc=cosOf('pet');petSet(pc?pc.id:null);}
const _uhvCv=updHeroVisual;updHeroVisual=function(dt){try{cvTick(dt);}catch(e){}return _uhvCv(dt);};
const _csCv=closeShop;closeShop=function(){cvStop();return _csCv.apply(this,arguments);};

/* ---------- Venom: non si vende più; è del giocatore «zero» ---------- */
function venomZero(){if(nameKey(MP.name())!=='zero'||!store.get('nameok',false))return;const k=VENOM_K;if(!OWNS.includes(k)){OWNS.push(k);store.set('shopskins',OWNS);toast('Skin Venom','È tua: la trovi tra le skin dell\'eroe');}}
setInterval(venomZero,15000);

/* ---------- avvio ---------- */
setTimeout(()=>{try{cosApply();venomZero();}catch(e){}},1500);
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{COS,RI,cosApply,openShop,renderShop,killFx,CPET,crateRoll,setShTab:t=>{shTab=t;renderShop();},rib:()=>{const r=ribOf(hero);return {vis:r.m.visible,n:r.s.length,col:r.m.material.uniforms.uColor.value.getHexString()};},CV:()=>CV,coins:n=>{COINS.n=n;saveCoins();coinHud();}});
