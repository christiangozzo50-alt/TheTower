/* =========================================================
   LE DUE TORRI: quale si sale, e tutto ciò che cambia con lei
   - Torre dei Re: piani 1-100. Torre di Ferro: piani 101-200, si apre battendo il piano 100 e ogni scalata riparte dal 101.
   - Ogni torre ha il suo armadio (inv / inv2) e il suo salvataggio al letto (runsave / runsave2). Livelli, rubini ed eroi sono in comune.
   - Nella seconda torre vita e danno dell'eroe hanno una scala più grande, perché ce l'hanno anche i nemici:
     FE_HP e FE_DMG (file 10) per gli oggetti, FE.vita per l'eroe. Vita e danno di base dei nemici seguono la formula della prima torre, che continua oltre il 100.
   - Il resto riparte da capo (PD, file 03): al 101 ci sono 8 nemici, niente élite e velocità bassa, come al piano 1; poi si sale con lo stesso ritmo.
   - Classifica unica: conta il piano più alto, da 1 a 200.
   - In co-op sceglie chi ospita. Chi non ha ancora aperto la torre può giocare da ospite: niente sblocchi, record o classifica.
   ========================================================= */
const FE={vita:3,bonus:64,ospite:false,kit:['elmo','corazza','guanti']};
const t2Aperta=()=>T2.pronta&&((STATS.wins||0)>0||(STATS.best||0)>100);
/* ---------- due armadi, due salvataggi ---------- */
const TOR={inv:{1:INV_COPIA(),2:Object.assign({items:[],eq:{}},store.get('inv2',{}))}};
function INV_COPIA(){return {items:INV.items,eq:INV.eq};}
{const g=store.get,s=store.set,due=k=>TORRE===2&&(k==='runsave'||k==='runsavec');store.get=function(k,d){return g.call(store,due(k)?k+'2':k,d);};store.set=function(k,v){return s.call(store,due(k)||TORRE===2&&k==='inv'?k+'2':k,v);};}
function torreMetti(n){n=n===2?2:1;if(n===TORRE)return false;TOR.inv[TORRE]=INV_COPIA();TORRE=n;TOP_FLOOR=n===2?200:100;const i=TOR.inv[n];INV.items=i.items;INV.eq=i.eq;for(const k in ARMA_BASE)delete ARMA_BASE[k];
  if(n===2){t2Carica();if(!store.get('fe-kit',false)){store.set('fe-kit',true);feKit(G.cls);}}
  wrSel=null;wrTry=null;fgSel=null;return true;}
// cambio dal seminterrato: anche la stanza cambia abito
function torreVai(n,zitto){if(!torreMetti(n))return;if(!zitto)store.set('torre',n);if(G.scene==='cellar'){cantinaStile(CANT.scegli());applyLoadout();try{cellarAmbience();atmApply();}catch(e){}renderClassChip();}torreScritte();}
function torreScritte(){const p=document.querySelector('#cellarHud .place span');if(p)p.textContent=TORRE===2?'Fucina della Torre di Ferro':'Seminterrato del castello';}
/* ---------- oggetti di ferro ---------- */
// il piano conta sempre dentro la torre a cui appartiene l'oggetto (le casse usano il record, che può essere dell'altra)
const fePiano=f=>TORRE===2?Math.max(101,f||101):G.horde?f:Math.min(100,f);
const FE_GN={elmo:['Coppola da operaio','Caschetto di lamiera','Elmo a vapore','Elmo da palombaro','Elmo del Mastro','Elmo della Grande Macchina','Corona della Ciminiera'],corazza:['Grembiule da operaio','Panciotto rivettato','Corazza a vapore','Scafandro blindato','Armatura del Mastro','Corazza della Grande Macchina','Manto della Ciminiera'],guanti:['Guanti da lavoro','Guantoni di cuoio','Guanti a pistone','Manopole isolate','Mani del Mastro','Pugni della Grande Macchina','Mani della Ciminiera']};
const _mgFe=makeGear;makeGear=function(slot,r,f,mod){if(TORRE!==2)return _mgFe(slot,r,fePiano(f),mod);const g=_mgFe(slot,r,fePiano(f),0);g.fe=1;delete g.set;delete g.mod;g.name=FE_GN[slot][r];if(g.hp)g.hp=Math.round(g.hp*feHp(r));feVesti(g,mod);return g;};
let feVesti=g=>g;   // il modello del pezzo (file degli oggetti di ferro)
const _mwFe=makeWeapon;makeWeapon=function(type,r,f,v){const w=_mwFe(type,r,fePiano(f),v);if(TORRE===2&&w){w.fe=1;w.dmg=Math.round(w.dmg*FE_DMG*FE_MUL[r]/RARITY[r].mul);}return w;};
// la prima volta: un completo da operaio, già indosso
function feKit(c){const e=INV.eq[c.id]||(INV.eq[c.id]={});for(const k of FE.kit){const i=invAdd(makeGear(k,0,101));if(!e[k])e[k]=i.id;}const w=invAdd(makeWeapon(c.weapon,1,101,0));if(!e.weapon)e.weapon=w.id;store.set('inv',INV);}
/* ---------- quanto vale l'eroe nella seconda torre ---------- */
// Gli eroi nati qui partono già pronti per il piano 101: al livello 1 hanno un vantaggio che si riassorbe salendo di livello (all'80 valgono come gli altri)
const feBonus=(cls,pr)=>cls&&cls.ferro?FE.bonus*(1-clamp(((pr&&pr.lv)||1)-1,0,79)/79):0;
const _csFe=classStats;classStats=function(cls,pr){const s=_csFe.apply(this,arguments);if(TORRE!==2)return s;const b=feBonus(cls,pr);s.maxHp=Math.round((s.maxHp+10*b*.5)*FE.vita);s.lvDmg+=.04*b*.75;s.armor+=.0023*b;s.crit+=.0021*b;return s;};
// i nemici seguono la stessa formula della prima torre, che continua; in più crescono loro quello che nella scalata crescono carte e oggetti.
// Misurato con i giocatori simulati (strumenti/bot.mjs): al 101 si perde poca vita, come al piano 1; a parità di mostri il 197 costa circa il doppio del 97.
const FE_N=f=>Math.pow(clamp((f-101)/99,0,1),.7),FE_NV=f=>1+2.6*FE_N(f),FE_ND=f=>1+2*FE_N(f);
const _seFe=spawnEnemy;spawnEnemy=function(){const e=_seFe.apply(this,arguments);if(e&&FERRO&&!e.fe&&!G.pvp&&!G.horde&&!(MP.live()&&!MP.host)){e.fe=1;const q=e.type==='boss'?.45:1,k=1+(FE_NV(G.floor)-1)*q;e.hp*=k;e.maxHp*=k;e.dmg*=1+(FE_ND(G.floor)-1)*q;}return e;};
/* ---------- entrare, salire, uscire ---------- */
const _sfFe=startFloor;startFloor=function(f){if(FERRO&&!G.tutorial&&f<=100)f+=100;if(!FE.ospite)return _sfFe.call(this,f);const b=UNL.best;UNL.best=1e9;try{return _sfFe.call(this,f);}finally{UNL.best=b;}};
const _srFe=startRun;startRun=function(){if(!MP.live()||MP.host)FE.ospite=TORRE===2&&!t2Aperta()&&!FE.prova;t2Metti(TORRE===2&&!G.hordeNext&&!G.pvp);return _srFe.apply(this,arguments);};
const _rrFe=resumeRun;resumeRun=function(sv){const n=sv&&sv.f>100?2:1;if(n!==TORRE)torreVai(n);t2Metti(n===2);return _rrFe.apply(this,arguments);};
const _ecFe=enterCellar;enterCellar=function(){const r=_ecFe.apply(this,arguments);t2Metti(false);FE.ospite=false;if(FE.torna!=null){const n=FE.torna;FE.torna=null;torreVai(n,true);}torreScritte();return r;};
const _nfFe=nextFloor;nextFloor=function(){if(FERRO&&G.floor>=T2.piani&&T2.piani<200){if(!FE.ospite){endRun();submitRun();}enterCellar();G.fadeTarget=0;toast('Torre di Ferro','Per ora si sale fino al piano '+PN(T2.piani)+': il resto è in costruzione');return;}return _nfFe.apply(this,arguments);};
// un ospite non segna record, classifica o sblocchi
const _erFe=endRun;endRun=function(){if(!FE.ospite)return _erFe.apply(this,arguments);const b=STATS.best,k=G.cls.id,c=STATS.byClass[k];STATS.best=1e9;STATS.byClass[k]=1e9;try{return _erFe.apply(this,arguments);}finally{STATS.best=b;if(c==null)delete STATS.byClass[k];else STATS.byClass[k]=c;saveStats();}};
const _suFe=submitRun;submitRun=function(){if(FE.ospite)return;return _suFe.apply(this,arguments);};
const _scFe=spawnCage;spawnCage=function(){if(FE.ospite)return;return _scFe.apply(this,arguments);};
const _ubFe=addFragment;addFragment=function(){if(FE.ospite)return;return _ubFe.apply(this,arguments);};
// Orda e duelli si giocano sempre con l'equipaggiamento della prima torre
const _pbFe=pvpBegin;pvpBegin=function(){if(TORRE===2){FE.torna=2;torreVai(1,true);}return _pbFe.apply(this,arguments);};
/* ---------- co-op: la torre la sceglie chi ospita ---------- */
const _mmFe=mpMsg;mpMsg=function(m,from){if(m&&m.t==='start'&&!MP.host){const n=m.tf===2||m.resume>100?2:1;if(n!==TORRE){if(FE.torna==null)FE.torna=TORRE;torreVai(n,true);}FE.ospite=n===2&&!t2Aperta();if(FE.ospite)toast('Ospite nella Torre di Ferro','Giochi con il gruppo, ma senza sblocchi, record e classifica');
    if(n===2){const a=arguments,q=this;t2Carica().finally(()=>_mmFe.apply(q,a));return;}}
  return _mmFe.apply(this,arguments);};
/* ---------- la finestra della scala: scegli la torre ---------- */
const torBox=document.createElement('div');torBox.id='torri';torBox.setAttribute('role','group');torBox.setAttribute('aria-label','Scegli la torre');$('caText').before(torBox);
const TOR_DIS=[`<svg viewBox="0 0 80 64" shape-rendering="crispEdges" aria-hidden="true"><rect width="80" height="64" fill="#1a1430"/><rect x="56" y="8" width="10" height="10" fill="#f4e6b8"/><path d="M0 64V50h14v-6h10v8h32v-6h12v6h12v12z" fill="#0f0c1c"/><path d="M28 62V24h24v38z" fill="#5c5878"/><path d="M26 24v-6h6v4h5v-4h6v4h5v-4h6v6z" fill="#726d92"/><path d="M34 62V50h12v12z" fill="#1a1020"/><path d="M33 30h5v7h-5zM43 38h5v7h-5z" fill="#ffc56b"/><path d="M39 18V4h2v14zM41 5h11v6H41z" fill="#c84a32"/></svg>`,
  `<svg viewBox="0 0 80 64" shape-rendering="crispEdges" aria-hidden="true"><rect width="80" height="64" fill="#2a1a18"/><path d="M0 0h80v26H0z" fill="#4a2a20"/><path d="M48 2h20v6H48zM56 8h20v6H56zM8 6h18v6H8z" fill="#6a4a40"/><path d="M0 64V48l10-8v8l10-8v24zM60 64V48l10-8v8l10-8v24z" fill="#150e10"/><path d="M27 62V26h26v36z" fill="#80432f"/><path d="M27 34h26v3H27zM27 48h26v3H27z" fill="#3c4048"/><path d="M30 26V10h7v16zM42 26V14h7v12z" fill="#4a4e58"/><path d="M29 8h9v3h-9zM41 12h9v3h-9z" fill="#d9a13a"/><path d="M33 39h5v6h-5zM43 39h5v6h-5z" fill="#ffb45a"/><path d="M35 62v-8h10v8z" fill="#1a0e0c"/></svg>`];
const TOR_LUC='<svg class="luc" viewBox="0 0 16 18" shape-rendering="crispEdges" aria-hidden="true"><path d="M4 8V4h2V2h4v2h2v4" fill="none" stroke="#d8dbe4" stroke-width="2"/><path d="M2 8h12v9H2z" fill="#ffb347"/><path d="M2 15h12v2H2z" fill="#b8741e"/><path d="M7 10h2v4H7z" fill="#2a1608"/></svg>';
function torriDisegna(){const q=T2.pronta&&(!MP.live()||MP.host);torBox.hidden=!q;if(!q)return;const ap=t2Aperta();
  torBox.innerHTML=[[1,'Torre dei Re','Dal piano 1-1 al 100-1',true],[2,'Torre di Ferro',ap?'Dal piano 1-2 al 100-2':'Bloccata: prima finisci la Torre dei Re',ap]].map(([n,t,s,ok],i)=>`<button type="button" class="tor${ok?'':' no'}" data-torre="${n}" aria-pressed="${TORRE===n}" ${ok?'':'aria-disabled="true"'}>${TOR_DIS[i]}${ok?'':TOR_LUC}<b>${t}</b><small>${s}</small></button>`).join('');}
const _ocFe=openClimbAsk;openClimbAsk=function(){const r=_ocFe.apply(this,arguments);if(G.state!=='climbask')return r;torriDisegna();if(TORRE===2){$('caHorde').hidden=true;}return r;};
torBox.addEventListener('click',e=>{const b=e.target.closest('[data-torre]');if(!b)return;const n=+b.dataset.torre;if(b.classList.contains('no')){sfx('block');b.classList.remove('scuoti');void b.offsetWidth;b.classList.add('scuoti');return;}if(n===TORRE)return;sfx('gate');
  fadeThen(()=>{torreVai(n);G.state='cellar';openClimbAsk();G.fadeTarget=0;const k=torBox.querySelector(`[data-torre="${n}"]`);if(k&&(PAD.on||!isTouch))k.focus();});});
{const st=document.createElement('style');st.textContent=`#torri{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:4px 0 10px}#torri[hidden]{display:none}
.tor{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:center;gap:0 12px;padding:8px 10px;text-align:left;background:rgba(0,0,0,.32);border:2px solid #4a4658;color:inherit;cursor:pointer}.tor svg{grid-area:1/1/3/2;width:76px;display:block}.tor b{align-self:end;font-family:var(--f-display,monospace);font-weight:400;font-size:17px;line-height:1.1}.tor small{align-self:start;opacity:.8;font-size:12.5px;line-height:1.25}
.tor[aria-pressed=true]{border-color:#3fcfc0;background:rgba(63,207,192,.12)}.tor.no{cursor:not-allowed}.tor.no svg{filter:grayscale(1) brightness(.55)}.tor.no b{opacity:.75}.tor .luc{grid-area:1/1/3/2;place-self:center;width:30px;filter:none!important;z-index:1}.tor.no small{opacity:1;color:#ffcf8a}.tor:focus-visible{outline:3px solid #ffb347;outline-offset:2px}.tor.scuoti{animation:torno .3s}@keyframes torno{25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
@media (max-height:430px){.tor{grid-template-columns:54px minmax(0,1fr);padding:5px 8px}.tor svg{width:54px}.tor .luc{width:24px}.tor b{font-size:15px}.tor small{font-size:11.5px}#torri{margin:0 0 5px}}@media (prefers-reduced-motion:reduce){.tor.scuoti{animation:none}}`;document.head.appendChild(st);}
// chi vince la prima torre scopre che non è finita
const _swFe=showWin;showWin=function(){const prima=!t2Aperta(),r=_swFe.apply(this,arguments);if(G.state==='win'&&TORRE===2)$('winText').textContent=`${G.cls.name} ha sconfitto ${bossFor(200).name} in cima alla Torre di Ferro. Cento piani di fumo e vapore, ${G.kills} nemici, e adesso le sirene tacciono.`;
  else if(G.state==='win'&&T2.pronta&&prima)$('winText').textContent+=' Ma oltre le mura si alza del fumo: si è aperta la Torre di Ferro. La scegli dalla scala del seminterrato.';return r;};
// si riapre con la torre usata l'ultima volta
if(store.get('torre',1)===2&&t2Aperta()){torreMetti(2);cantinaStile(CANT.scegli());try{applyLoadout();}catch(e){console.warn('torre',e);}}
torreScritte();
