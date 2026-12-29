/* =====================================================================
   SANTUARI CHE SALVANO, BENEDIZIONI DEL SIGILLO, PARTENZE INSIEME
   1) Checkpoint: arrivando a un santuario la scalata si salva da sola. Se muori riparti dall'ultimo, coi potenziamenti che avevi arrivando
      (e quello che indossi adesso). Una scalata nuova dal piano 1 lo cancella; anche battere la cima. Il tempo perso resta nel conto.
   2) Il Sigillo si usa all'altare: una benedizione fra tre, forte, fino al santuario dopo. Se cadi prima, ripartendo ce l'hai ancora.
   3) Co-op: chi ha creato la partita raduna tutti prima di partire (messaggi 'rad' e 'radok'): chi ha una finestra aperta se la vede chiudere.
   ===================================================================== */
/* ---------- 1 · checkpoint ---------- */
const CHK={riprende:false},chkVale=()=>G.scene==='tower'&&!G.tutorial&&!G.pvp&&!G.horde&&!SPEC.on;
// i vecchi salvataggi fatti in co-op passano nel loro posto
for(const k of ['runsave'])try{const s=store.get(k,null);if(s&&s.coop){store.set('runsavec',s);store.set(k,null);}}catch(e){}
const chkScrivi=()=>{saveRun();const k=svPosto(),s=store.get(k,null);if(s){s.ben=BEN.id&&!BEN.finita?{id:BEN.id,f:BEN.f}:null;s.rip=G.riparti|0;store.set(k,s);}};
const _sfCk=startFloor;startFloor=function(f){const r=_sfCk.apply(this,arguments);BEN.colpi=3;if(!chkVale()||!G.safe)return r;
  if(!CHK.riprende){if(BEN.id&&BEN.f!==f){const n=BEN_L[BEN.id].n;benTogli();later(1.2,()=>toast('Nuovo santuario',`${n} finisce qui: all'altare puoi sceglierne un'altra`));}chkScrivi();}return r;};
const _sbCk=restBed;restBed=function(){const r=_sbCk.apply(this,arguments);setTimeout(()=>{if(chkVale()&&G.safe)chkScrivi();},4200);return r;};
const _rrCk=resumeRun;resumeRun=function(sv){CHK.riprende=true;BEN.id=null;let r;try{r=_rrCk.apply(this,arguments);}finally{CHK.riprende=false;}G.riparti=sv.rip|0;if(sv.ben&&BEN_L[sv.ben.id])benMetti(sv.ben.id,sv.ben.f,true);P.hp=S.maxHp;return r;};
// scalata nuova: il checkpoint di prima se ne va
const _srCk=startRun;startRun=function(){if(!RESUMING)BEN.id=null;const r=_srCk.apply(this,arguments);if(G.scene==='tower'&&!RESUMING&&!G.pvp&&!G.horde&&!G.tutorial&&G.state!=='raduno'){G.riparti=0;clearSave(MP.live());}return r;};
const _wgCk=winGame;winGame=function(){clearSave();return _wgCk.apply(this,arguments);};
const _ecCk=enterCellar;enterCellar=function(){BEN.id=null;benHud();return _ecCk.apply(this,arguments);};
/* la schermata di fine partita: prima «dal santuario», poi «dal piano 1» */
function chkFine(){const b=$('overChk'),a=$('againBtn'),n=PN(TORRE===2?101:1);let sv=null,ok=false,d='';
  if(chkVale()){if(G.runCoop){if(MP.live()){sv=getSave(true);if(sv&&MP.host){const c=coopCanResume(sv);ok=c.ok;if(!ok)d=c.why==='crew'?'Per ripartire dal santuario servono gli stessi compagni':'Per ripartire dal santuario devono esserci arrivati tutti';}else if(sv)d=`Chi ha creato la partita può ripartire dal santuario del piano ${PN(sv.f)}`;}}else{sv=getSave(false);ok=!!sv;}}
  b.hidden=!ok;if(ok)b.textContent=`Riparti dal piano ${PN(sv.f)}`;a.textContent=ok?`Dal piano ${n}`:'Riprova';a.classList.toggle('big',!ok);a.classList.toggle('ghost',ok);
  let p=$('overChkN');if(!p){p=document.createElement('p');p.id='overChkN';p.style.cssText='margin:0;font-size:13px;color:var(--ink-2);text-align:center';b.parentNode.after(p);}p.textContent=d;p.hidden=!d;return ok;}
const _goCk=gameOver;gameOver=function(){const r=_goCk.apply(this,arguments);try{if(chkVale()){const k=svPosto(),s=store.get(k,null);if(s){s.runTime=Math.max(s.runTime||0,G.runTime);s.rip=(s.rip|0)+1;store.set(k,s);}}}catch(e){}
  chkFine();clearInterval(CHK.iv);CHK.iv=setInterval(()=>{if(G.state!=='over'){clearInterval(CHK.iv);return;}const era=$('overChk').hidden;if(chkFine()&&era)$('overChk').focus();},500);
  setTimeout(()=>{if(G.state==='over'&&!$('overChk').hidden)$('overChk').focus();},1060);return r;};
$('overChk').onclick=()=>{if(G.state!=='over')return;sfx('ui');$('over').hidden=true;$('deathFx').classList.remove('on');G.deathSlow=0;
  if(MP.live()){$('caResume').onclick();return;}const sv=getSave(false);G.state='menu';if(!sv)return $('againBtn').onclick();fadeThen(()=>{resumeRun(sv);G.fadeTarget=0;});};
/* ---------- 2 · benedizioni ---------- */
const BEN={id:null,f:0,dh:0,colpi:0,finita:false,of:null,ofF:-1};
const BEN_L={
  lama:{n:'Lama sacra',icon:'fist',c:'#ff8a5a',d:'+30% danno con tutto',su(){S.dmgMul+=.3;},giu(){S.dmgMul-=.3;}},
  gigante:{n:'Cuore del gigante',icon:'heart',c:'#ff5a7a',d:'+40% della vita del tuo eroe',su(){BEN.dh=Math.round(classStats(G.cls,prog(G.cls.id)).maxHp*.4);S.maxHp+=BEN.dh;},giu(){S.maxHp-=BEN.dh;P.hp=Math.min(P.hp,S.maxHp);}},
  vento:{n:'Passo del vento',icon:'boot',c:'#8fdcff',d:'Attacchi e ti muovi il 18% più in fretta',su(){S.atkSpd*=1.18;S.speed*=1.18;},giu(){S.atkSpd/=1.18;S.speed/=1.18;}},
  clessidra:{n:'Clessidra d\'oro',icon:'spin',c:'#ffd27a',d:'Le mosse speciali si ricaricano il 40% prima',su(){S.cdMul*=.6;},giu(){S.cdMul/=.6;}},
  calice:{n:'Calice della vita',icon:'drop',c:'#ff7ab8',d:'Ogni nemico che batti ti cura del 3% della vita'},
  egida:{n:'Egida celeste',icon:'shield',c:'#7fd0ff',d:'A ogni piano i primi 3 colpi non ti fanno niente'},
  fenice:{n:'Piuma di fenice',icon:'star',c:'#ffb347',d:'Una volta, invece di cadere, rinasci sul posto con metà vita'},
  fortuna:{n:'Cornucopia',icon:'gem',c:'#7fe08a',d:'Rubini ed esperienza raddoppiati sui piani'}};
const benOn=id=>BEN.id===id&&!BEN.finita&&G.scene==='tower'&&!G.pvp&&!MP.ghost;
function benMetti(id,f,zitto){benTogli();BEN.id=id;BEN.f=f;BEN.finita=false;BEN.colpi=3;const b=BEN_L[id],h=S.maxHp;if(b.su)b.su();P.hp=clamp(P.hp+Math.max(0,S.maxHp-h),1,S.maxHp);benHud();if(!zitto)chkScrivi();}
function benTogli(){const b=BEN_L[BEN.id];if(b&&b.giu)b.giu();BEN.id=null;benHud();}
// le statistiche si ricalcolano da zero ogni tanto (prove dell'armadio, punti spesi): la benedizione si rimette sopra
const _rsBe=resetStats;resetStats=function(){const r=_rsBe.apply(this,arguments),b=BEN_L[BEN.id];if(b&&b.su&&!G.pvp&&G.scene==='tower')b.su();return r;};
const _keBe=killEnemy;killEnemy=function(e){const v=e&&!e.dead,r=_keBe.apply(this,arguments);if(v&&e.dead&&!e.summon&&e.pvp==null&&benOn('calice')&&!P.dead)heal(Math.max(1,Math.round(S.maxHp*.03)),true);return r;};
const _huBe=hurtPlayer;hurtPlayer=function(){if(BEN.colpi>0&&benOn('egida')&&!(MP.redir>=0)&&!COMP.redir&&G.state==='play'&&!P.dead&&P.invul<=0&&P.dashT<=0&&P.shieldT<=0&&!P.dragon&&!G.safe){BEN.colpi--;P.invul=.8;popNum(P.x,P.y+2.4,BEN.colpi?`Egida: ancora ${BEN.colpi}`:'Egida finita','info');fxRing(P.x,1.1,0,0x7fd0ff,2.8,.4);burst(P.x,P.y+1.1,0x7fd0ff,18,5,3,.2);sfx('block');benHud();return;}return _huBe.apply(this,arguments);};
const _pdBe=playerDie;playerDie=function(){if(P.rebirth)return;if(benOn('fenice')&&!P.dead&&G.state==='play'&&!G.tutorial){BEN.finita=true;P.hp=0;benHud();toast('Piuma di fenice','Rinasci dalle tue ceneri');burst(P.x,P.y+1,0xffb347,50,7,5,.2);startRebirth();return;}return _pdBe.apply(this,arguments);};
const _gxBe=gainXP;gainXP=function(v){if(benOn('fortuna')&&typeof v==='number')v*=2;return _gxBe.call(this,v);};
const _acBe=addCoins;addCoins=function(n,x,y){return _acBe.call(this,x!=null&&benOn('fortuna')?n*2:n,x,y);};
/* l'altare: al suo posto, uguale in tutti gli ambienti del santuario */
const ALT_X=-21.4;
const _bsBe=buildSafeRoom;buildSafeRoom=function(){const r=_bsBe.apply(this,arguments);if(G.pvp||!SA.g)return r;const casa=SA.g;
  cvCarica('sigillo').then(()=>{if(SA.g!==casa||!CV_PAL.sigillo||!casa.parent)return;
    // gli arredi di quel punto lasciano il posto all'altare: arrivano un po' alla volta, quindi si ricontrolla per qualche secondo
    let n=0;const B=new THREE.Box3(),sgombra=()=>{if(SA.g!==casa||!casa.parent)return;for(const c of casa.children){if(c===BEN.g||!c.visible)continue;B.setFromObject(c);if(B.isEmpty()||B.max.x-B.min.x>9||B.min.y>3.4||B.max.y<.1||B.max.z<-2.95)continue;if(B.max.x>ALT_X-1.5&&B.min.x<ALT_X+1.5)c.visible=false;}if(++n<12)setTimeout(sgombra,350);};
    const g=BEN.g=new THREE.Group();g.position.set(ALT_X,0,-1.7);casa.add(g);arr(g,'sigillo.altare',{k:.92});const s=BEN.s=new THREE.Group();s.position.set(0,1.86,-.06);g.add(s);BEN.lu=avvAlone(g,1.5,0x7fd0ff,0,1.86,.1,.0);
    sgombra();
    const met=()=>{if(BEN.g!==g)return;const m=boModello(...BO_M.seal);m.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(m),z=b.getSize(new THREE.Vector3()),c=b.getCenter(new THREE.Vector3()),k=.95/Math.max(z.x,z.y,.01);m.scale.multiplyScalar(k);m.position.sub(c.multiplyScalar(k));s.add(m);};if(CV_PAL.merce)met();else cvCarica('merce').then(()=>{if(CV_PAL.merce)met();});});
  G.safeInter.push({x:ALT_X,y:3.6,name:'Altare del Sigillo',safe:1,sub:()=>BEN.id&&BEN.f===G.floor?`Sei benedetto: ${BEN_L[BEN.id].n}`:WARP.n?`Hai ${WARP.n} Sigill${WARP.n===1?'o':'i'}: scegli una benedizione`:'Serve un Sigillo: lo lasciano i guardiani',act:()=>benApri()});return r;};
const _upBe=update;update=function(dt){const r=_upBe.apply(this,arguments);if(G.scene!=='tower')return r;if(G.safe&&BEN.s&&BEN.g.parent){const si=WARP.n>0||BEN.id&&BEN.f===G.floor;BEN.s.visible=si;BEN.s.rotation.y+=dt*1.2;BEN.s.position.y=1.86+Math.sin(G.time*1.8)*.06;if(si&&Math.random()<dt*7)burst(ALT_X+rand(-.8,.8),rand(1.1,2.9),0x7fd0ff,1,.4,1,-.12,-1.4);}
  else if(BEN.id&&!BEN.finita&&!P.dead&&G.state==='play'&&!G.safe&&Math.random()<dt*2.2)burst(P.x+rand(-.5,.5),P.y+rand(.2,1.8),new THREE.Color(BEN_L[BEN.id].c).getHex(),1,.4,1.2,-.1);return r;};
/* la finestra: tre benedizioni, una sola volta per santuario */
const benBox=document.createElement('section');benBox.className='screen';benBox.id='benBox';benBox.hidden=true;benBox.setAttribute('role','dialog');benBox.setAttribute('aria-label','Altare del Sigillo');document.body.appendChild(benBox);
function benOfferte(){if(BEN.of&&BEN.ofF===G.floor)return BEN.of;const L=Object.keys(BEN_L);for(let i=L.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[L[i],L[j]]=[L[j],L[i]];}BEN.ofF=G.floor;return BEN.of=L.slice(0,3);}
const benFine=()=>{let f=G.floor+1;while(f<G.floor+30&&!isSafeFloor(f))f++;return isSafeFloor(f)&&f<=TOP_FLOOR?f:0;};
function benDisegna(){const gia=BEN.id&&BEN.f===G.floor,no=!WARP.n,z=benFine();benBox.innerHTML=`<div class="panel ben-p"><div class="eyebrow">Altare del Sigillo</div><h2 style="margin:0">${gia?'Sei già benedetto':'Scegli una benedizione'}</h2>
  <p class="ig-lead" style="margin:0">${gia?`${BEN_L[BEN.id].n}: ${BEN_L[BEN.id].d.toLowerCase()}. `:''}Dura ${z?`fino al santuario del piano ${PN(z)}`:'fino alla fine della scalata'}. ${gia?'':no?'Ti serve un Sigillo: ogni tanto lo lasciano i guardiani, dal piano 15.':`Consuma un Sigillo: ne hai ${WARP.n}.`}</p>
  <div class="ben-g">${(gia?[BEN.id]:benOfferte()).map(id=>{const b=BEN_L[id];return `<article class="ben-c" style="--rc:${b.c}"><span class="ben-i">${svg(b.icon)}</span><b>${b.n}</b><p>${b.d}</p>${gia?'<em>Attiva</em>':`<button data-ben="${id}" ${no?'disabled':''}>Scegli</button>`}</article>`;}).join('')}</div><div class="row"><button class="mini" id="benChiudi">Chiudi</button></div></div>`;}
function benApri(){if(G.state!=='play'||!G.safe||P.dead)return;G.state='altare';clearInput();['prompt','bUse','touch'].forEach(id=>$(id).hidden=true);benDisegna();benBox.hidden=false;sfx('ui');setTimeout(()=>{const b=benBox.querySelector('button:not([disabled])');if(b&&(PAD.on||!isTouch))b.focus();},50);}
function benChiudi(){benBox.hidden=true;if(G.state==='altare'){G.state='play';$('touch').hidden=!isTouch;clearInput();canvas.focus();}}
benBox.addEventListener('click',e=>{const b=e.target.closest('[data-ben]');if(b&&!b.disabled&&G.state==='altare'&&WARP.n>0&&!(BEN.id&&BEN.f===G.floor)){WARP.n--;saveWarp();const id=b.dataset.ben,c=new THREE.Color(BEN_L[id].c).getHex();benChiudi();benMetti(id,G.floor);sfx('chestEpic');for(let i=0;i<5;i++)later(i*.12,()=>{burst(lerp(ALT_X,P.x,i/4),lerp(1.9,1.2,i/4),c,22,3,3,.1,lerp(-1.5,0,i/4));if(i===4){fxRing(P.x,.08,0,c,3.4,.8);fxRing(P.x,1.1,0,c,2.4,.6,true,0);burst(P.x,P.y+1.1,0xffffff,24,5,4,.2);}});toast(BEN_L[id].n,BEN_L[id].d);}else if(e.target.closest('#benChiudi')||e.target===benBox){sfx('ui');benChiudi();}});
addEventListener('keydown',e=>{if(G.state==='altare'&&e.key==='Escape'){e.preventDefault();e.stopPropagation();benChiudi();}},true);
const _pbBe=padBack;padBack=function(){if(G.state==='altare'){benChiudi();return true;}return _pbBe.apply(this,arguments);};
const benH=document.createElement('div');benH.id='benHud';benH.hidden=true;document.body.appendChild(benH);
function benHud(){const b=BEN_L[BEN.id];benH.dataset.on=b&&!BEN.finita?1:'';if(b){benH.style.setProperty('--rc',b.c);benH.innerHTML=`${svg(b.icon)}<b>${b.n}</b>${BEN.id==='egida'?`<i>${BEN.colpi}</i>`:''}`;}}
setInterval(()=>{const v=benH.dataset.on&&G.scene==='tower'&&G.state==='play'&&!G.pvp&&!SPEC.on;if(benH.hidden===!!v)benH.hidden=!v;if(v&&BEN.id==='egida')benHud();},300);
{const st=document.createElement('style');st.textContent=`#benHud{position:fixed;right:calc(14px + env(safe-area-inset-right,0px));top:calc(50% - 104px);z-index:20;display:flex;align-items:center;gap:6px;padding:4px 9px;background:rgba(12,9,18,.72);border:1px solid var(--rc);color:var(--rc);font-size:12px;pointer-events:none}#benHud[hidden]{display:none}#benHud svg{width:15px;height:15px}#benHud b{font-weight:700}#benHud i{font-style:normal;color:#fff}
@media (max-height:500px){#benHud b{display:none}}
.ben-p{width:min(820px,100%);gap:12px}.ben-g{display:flex;justify-content:center;gap:12px;width:100%}.ben-c{flex:0 1 240px;display:flex;flex-direction:column;align-items:center;gap:7px;padding:16px 14px;background:rgba(18,18,28,.94);border:2px solid var(--rc);min-width:0}
.ben-i{display:grid;place-items:center;width:76px;height:76px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--rc) 42%,transparent),transparent 70%);color:var(--rc)}.ben-i svg{width:46px;height:46px}.ben-c b{font-size:17px;color:var(--ink);text-align:center}.ben-c p{flex:1;margin:0;font-size:14px;line-height:1.4;color:var(--ink-2);text-align:center}.ben-c em{font-style:normal;font-weight:700;color:var(--rc)}
.ben-c button{width:100%;min-height:42px;border:0;background:var(--rc);color:#17101c;font-weight:700;font-size:15px;cursor:pointer}.ben-c button:disabled{opacity:.4}
@media (max-height:500px){.ben-p{gap:7px}.ben-p h2{font-size:19px}.ben-p .ig-lead{font-size:12px}.ben-c{padding:8px;gap:4px}.ben-i{width:46px;height:46px}.ben-i svg{width:28px;height:28px}.ben-c b{font-size:14px}.ben-c p{font-size:12px;line-height:1.3}.ben-c button{min-height:36px}}
@media (max-width:560px){.ben-g{flex-direction:column}.ben-c{flex:none}}`;document.head.appendChild(st);}
/* ---------- 3 · co-op: ci si raduna, poi si parte ---------- */
const RAD={cb:null,ok:new Set(),t0:0,via:false,mia:0};
const radSu=(b,s)=>{const w=$('mpWait');w.querySelector('b').textContent=b;w.querySelector('span').textContent=s;w.hidden=false;};
function radGiu(){RAD.cb=null;$('mpWait').hidden=true;}
const radManca=()=>[...MP.players.values()].filter(R=>!RAD.ok.has(R.pid));
function raduna(cb){RAD.cb=cb;RAD.ok.clear();RAD.t0=performance.now();RAD.ch=0;G.state='raduno';clearInput();['prompt','bUse','touch','climbAsk'].forEach(id=>$(id).hidden=true);radTick();}
function radTick(){if(!RAD.cb)return;if(G.state!=='raduno'||G.scene!=='cellar'){radGiu();return;}const M=MP.live()?radManca():[],ora=performance.now();
  if(!M.length||ora-RAD.t0>7000){const cb=RAD.cb;radGiu();G.state='menu';RAD.via=true;try{cb();}finally{RAD.via=false;}return;}
  if(ora-RAD.t0>250)radSu(`Aspettiamo ${M.map(R=>R.name||'il compagno').join(' e ')}…`,'Si parte tutti insieme');if(ora>=RAD.ch){RAD.ch=ora+700;MP.bcast({t:'rad'});}}
setInterval(()=>{radTick();if(G.state==='raduno'&&!RAD.cb&&performance.now()-RAD.mia>9000){$('mpWait').hidden=true;G.state='cellar';$('touch').hidden=!isTouch;}},100);
const _srRa=startRun;startRun=function(){if(MP.live()&&MP.host&&G.scene==='cellar'&&!RAD.via&&!PAR.via&&!RESUMING&&!G.pvp&&!MP.netStart&&MP.players.size){raduna(()=>{startRun();G.fadeTarget=0;});return;}return _srRa.apply(this,arguments);};
// chi è ospite: si chiude quello che c'è aperto e si risponde. Nei filmati, o mentre lo schermo sta cambiando, si aspetta il richiamo dopo
function radLibero(){if(G.scene!=='cellar'||['intro','waking','cine','partenza','menu'].includes(G.state)||G.ctut)return false;if(G.state==='raduno')return true;
  if(G.state!=='cellar'){if(ASK.on)return false;if(G.state==='wardrobe')closeWardrobe();for(const e of document.querySelectorAll('.screen'))if(e.id!=='account'&&e.id!=='nameGate')e.hidden=true;['climbAsk','online','coop'].forEach(id=>{const e=$(id);if(e)e.hidden=true;});if(SALA.on)salaChiudi();enterCellar();G.fadeTarget=0;}
  RAD.mia=performance.now();G.state='raduno';clearInput();['prompt','bUse','touch'].forEach(id=>$(id).hidden=true);radSu('Si parte!','Tutti insieme');return true;}
const _mmRa=mpMsg;mpMsg=function(m,from){if(m&&m.t==='rad'){if(!MP.host&&radLibero())MP.send({t:'radok',pid:MP.myPid});return;}if(m&&m.t==='radok'){if(MP.host)RAD.ok.add(from);return;}
  if(m&&(m.t==='part'||m.t==='start')&&!MP.host)$('mpWait').hidden=true;return _mmRa.apply(this,arguments);};
// al primo piano i nemici aspettano che siano arrivati tutti (al massimo sei secondi)
const _sfRa=startFloor;startFloor=function(f){const r=_sfRa.apply(this,arguments);RAD.pt=MP.live()&&MP.host&&!G.pvp&&f%100===1?performance.now():0;return r;};
setInterval(()=>{if(!RAD.pt||G.scene!=='tower'||performance.now()-RAD.pt>6000||!G.queue.length){RAD.pt=0;return;}for(const R of MP.players.values())if(R.sc!=='tower'||R.fl!==G.floor){G.spawnT=Math.max(G.spawnT,.6);return;}},100);
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{BEN,BEN_L,CHK,RAD,benMetti,benApri,merchOffers});
