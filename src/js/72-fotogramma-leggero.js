
/* =========================================================
   FOTOGRAMMA LEGGERO: lavoro inutile tolto, stesso risultato
   ========================================================= */
/* ---------- schermi a 120 Hz su telefono: si disegna un fotogramma sì e uno no (60 al secondo), così non scalda e non rallenta ---------- */
if(isTouch){let l0=0,m=16.7,salta=false;const f0=frame;frame=function(now){const d=now-l0;l0=now;if(d>2&&d<60)m+=(d-m)*.04;if(m<10.2&&(salta=!salta)){requestAnimationFrame(frame);return;}f0(now);};}
/* ---------- ciò che è spento non si ricalcola: il seminterrato mentre sei nella torre, la torre mentre sei nel seminterrato ---------- */
scene.matrixAutoUpdate=false;
for(const g of [cellarG,towerG,levelGroup]){const u=g.updateMatrixWorld;g.updateMatrixWorld=function(f){if(this.visible||f)u.call(this,f);};}
/* ---------- la pagina non va toccata se il testo o lo stato sono già quelli: ogni tocco fa rifare i conti al browser ---------- */
{const P=HTMLElement.prototype,d=Object.getOwnPropertyDescriptor(P,'hidden');if(d&&d.set&&d.configurable)Object.defineProperty(P,'hidden',{get:d.get,set(v){if(typeof v!=='boolean'||d.get.call(this)!==v)d.set.call(this,v);},configurable:true,enumerable:d.enumerable});
  const N=Node.prototype,t=Object.getOwnPropertyDescriptor(N,'textContent');if(t&&t.configurable)Object.defineProperty(N,'textContent',{get:t.get,set(v){if(this.nodeType===1){const c=this.firstChild;if(c&&c.nodeType===3&&c===this.lastChild&&c.data===String(v==null?'':v))return;}t.set.call(this,v);},configurable:true,enumerable:t.enumerable});}
/* ---------- niente blocchi quando compare un nemico ----------
   La prima volta che un materiale va a schermo il telefono deve preparare il suo programma grafico, e il gioco si ferma per un attimo.
   Succedeva in mezzo al combattimento, e di nuovo ogni volta che l'ultimo nemico di quel tipo moriva (il programma veniva buttato).
   Ora si preparano mentre lo schermo è ancora nero, all'ingresso del piano, e restano pronti. */
const PRONTI={f:new WeakSet(),n:0,boss:null};
function prTieni(){for(const q of renderer.info.programs||[])if(!PRONTI.f.has(q)&&PRONTI.n<220){PRONTI.f.add(q);PRONTI.n++;q.usedTimes++;}}
const _bpPr=bossParts;bossParts=function(d){const b=PRONTI.boss;if(b&&b.k===JSON.stringify(d)){PRONTI.boss=null;return b.p;}return _bpPr(d);};
function prPiano(){if(PRONTI.boss){disposeObj(PRONTI.boss.p.root);PRONTI.boss=null;}if(G.scene!=='tower'||G.pvp)return;const g=new THREE.Group(),fatti=[];g.position.set(camera.position.x,Math.max(1,camera.position.y-1.5),0);
  const metti=p=>{if(!p||!p.root)return;p.root.position.set(0,0,0);g.add(p.root);};
  for(const t of new Set(G.queue||[])){if(t==='boss'||!BUILD[t])continue;try{const p=enemyParts(t);metti(p);fatti.push([t,p]);}catch(e){}}
  if(isBossFloor(G.floor)&&(G.queue||[]).includes('boss'))try{const d=bossFor(G.floor),k=JSON.stringify(d),p=_bpPr(d);metti(p);PRONTI.boss={k,p};}catch(e){}
  scene.add(g);lfxConta();try{renderer.shadowMap.needsUpdate=true;pixRender();}finally{scene.remove(g);for(const [t,p] of fatti){g.remove(p.root);if(OPT.tpl.get(t)===null){const l=FPOOL.m.get(t)||[];l.push(p);FPOOL.m.set(t,l);}else disposeObj(p.root);}if(PRONTI.boss)g.remove(PRONTI.boss.p.root);prTieni();}}
{const _sfPr=startFloor;startFloor=function(f){const r=_sfPr.apply(this,arguments);try{prPiano();}catch(e){console.warn('preparazione',e);}return r;};
  const _prPr=pixRender;let n=0;pixRender=function(){_prPr();if(++n%30===0)prTieni();};}
