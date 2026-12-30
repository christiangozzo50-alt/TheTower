
/* =========================================================
   POTENZIA LA CLASSE: livelli al posto delle percentuali, e la potenza delle mosse speciali
   Ogni livello della classe dà 1 punto, 70 al massimo: si spende, fino a 20 per statistica, per alzare di un livello una statistica o una mossa speciale.
   ========================================================= */
const AB_MAX=10,AB_STEP=0.1;   // ogni livello di potenza: +10% danno della mossa (non mostrato, si vedono solo i livelli)
const AB_SLOTS=[[1,'ability','ab1',1],[2,'ability2','ab2',LV_ABIL2],[3,'ability3','ab3',LV_ABIL3]];
const abLv=(cls,n)=>G.pvp?0:(prog(cls.id).alloc['ab'+n]||0);
const abCost=l=>2+Math.floor(l/2);   // le mosse costano più delle statistiche e salgono di prezzo a ogni livello
const PST_HINT={hp:'più punti vita',dmg:'colpi più forti',spd:'attacchi più rapidi',arm:'subisci meno danni',crit:'più colpi critici',stam:'più stamina per schivate e salti',move:'corri più veloce'};
const pips=(n,max)=>{const m=max||10,f=Math.min(m,n%m||(n?m:0)),rounds=Math.floor((n-1)/m);
  return `<span class="pips${rounds>0?' r'+Math.min(3,rounds):''}" aria-hidden="true">${Array.from({length:m},(_,i)=>`<i${i<f?' class="on"':''}></i>`).join('')}</span>`;};
ptsHTML=function(cls,allowReset){const pr=prog(cls.id),spent=Object.values(pr.alloc).reduce((a,b)=>a+b,0),lv=pr.lv,can=pr.pts>0;
  return `<div class="pts-head"><span>Punti da spendere <b>${pr.pts}</b></span>${allowReset&&spent?'<button class="mini" data-reset="1">Azzera</button>':''}</div>
  <div class="pts-tot"><div><span>Punti dell'eroe</span><b>${ptTot(lv)}<i>/${PT_TOT}</i></b></div><div class="pts-bar"><i style="width:${ptTot(lv)/PT_TOT*100}%"></i></div><small>${ptTot(lv)>=PT_TOT?`Hai raggiunto il massimo: ${PT_TOT} punti. Scegli bene dove metterli.`:`Il massimo è <b>${PT_TOT} punti per eroe</b>: non bastano per tutto, scegli il tuo stile.`}</small></div>
  <p class="pts-help">Ogni livello della classe ti dà <b>1 punto</b>. Toccando <b>+</b> alzi una statistica (al massimo ${PT_MAX}) o la potenza di una mossa speciale.${lv>CRE_DA?` Dal livello 41 cresci anche da solo: <b>+${CRE_HP*creLiv(lv)} vita, +${String(+(CRE_DMG*creLiv(lv)*100).toFixed(1)).replace('.',',')}% danno, +${String(+(CRE_ARM*creLiv(lv)*100).toFixed(1)).replace('.',',')}% armatura</b>.`:' Dal livello 41 l\'eroe diventa più forte anche da solo.'}</p>
  <div class="pts-sec">Statistiche</div>
  <div class="pts2">${PSTATS.map(s=>{const n=pr.alloc[s.id]||0;return `<div class="pt-row"><div class="pt-n"><b>${s.name}</b><small>${PST_HINT[s.id]||''}</small></div>${pips(n,PT_MAX)}<em>${n>=PT_MAX?'Max':n+'/'+PT_MAX}</em><button data-pt="${s.id}" ${can&&n<PT_MAX?'':'disabled'} aria-label="Alza ${s.name} al livello ${n+1}">+</button></div>`;}).join('')}<div class="pt-row tot"><div class="pt-n"><b>Punti dell'eroe</b></div><em>${ptTot(lv)}/${PT_TOT} massimo</em><div class="pts-bar"><i style="width:${ptTot(lv)/PT_TOT*100}%"></i></div></div></div>
  <div class="pts-sec">Mosse speciali <small>più livelli, più danno · costano di più, e ogni livello costa un po' più del precedente</small></div>
  <div class="pts2">${AB_SLOTS.map(([n,k,id,need])=>{const ab=cls[k];if(!ab)return '';const l=pr.alloc[id]||0,lock=lv<need,full=l>=AB_MAX,cost=abCost(l),ok=pr.pts>=cost;
    return `<div class="pt-row ab${lock?' locked':''}"><div class="pt-n"><span class="ico">${svg(ab.icon)}</span><b>${ab.name}</b><small>${lock?'si sblocca al livello '+need:'potenza della mossa'}</small></div>${pips(l,AB_MAX)}<em>${lock?'—':full?'Max':'Liv. '+l+'/'+AB_MAX}</em><button class="ab-buy" data-pt="${id}" ${ok&&!lock&&!full?'':'disabled'} aria-label="Alza la potenza di ${ab.name}: costa ${cost} punti">+<small>${lock||full?'':cost+' pt'}</small></button></div>`;}).join('')}</div>`;};
const _spPot=spendPoint;spendPoint=function(id){if(!/^ab[123]$/.test(id))return _spPot.apply(this,arguments);
  const n=+id[2],s=AB_SLOTS[n-1],pr=prog(G.cls.id),l=pr.alloc[id]||0,cost=abCost(l);if(pr.lv<s[3]||l>=AB_MAX||pr.pts<cost)return;
  pr.abSpent=pr.abSpent||{};if(pr.abSpent[id]==null)pr.abSpent[id]=l;   // i livelli presi prima costavano 1 punto
  pr.pts-=cost;pr.alloc[id]=l+1;pr.abSpent[id]+=cost;store.set('prog',PROG);sfx('pick');};
// azzera: restituisce tutti i punti spesi davvero (anche quelli in più delle mosse)
const _rpPot=resetPoints;resetPoints=function(){const pr=prog(G.cls.id);let extra=0;if(pr.abSpent)for(const id in pr.abSpent)extra+=Math.max(0,pr.abSpent[id]-(pr.alloc[id]||0));
  const r=_rpPot.apply(this,arguments);pr.pts+=extra;pr.abSpent={};store.set('prog',PROG);return r;};
// potenza: si applica ai colpi della mossa, anche a quelli che arrivano dopo (proiettili, zone, colpi ritardati)
G.abSlot=0;
const abMul=()=>1+AB_STEP*(G.cls?abLv(G.cls,G.abSlot||1):0);
const _usPot=useSlot;useSlot=function(n){const was=G.abSlot;G.abSlot=n;try{return _usPot.apply(this,arguments);}finally{G.abSlot=was;}};
const _ltPot=later;later=function(t,fn){if(G.inAbil&&G.abSlot){const s=G.abSlot,f=fn;fn=()=>{const w=G.abSlot;G.abSlot=s;try{f();}finally{G.abSlot=w;}};}return _ltPot(t,fn);};
const _hePot=hitEnemy;hitEnemy=function(e,base,dir,o){if(G.inAbil&&G.abSlot&&typeof base==='number')base*=abMul();return _hePot.call(this,e,base,dir,o);};
const _sjPot=spawnProj;spawnProj=function(o){if(o&&G.inAbil&&G.abSlot&&typeof o.dmg==='number'&&o.owner!=='e')o.dmg*=abMul();return _sjPot.apply(this,arguments);};
const _azPot=addZone;addZone=function(o){if(o&&G.inAbil&&G.abSlot&&typeof o.dmg==='number')o.dmg*=abMul();return _azPot.apply(this,arguments);};
// schermata delle classi: la scheda si chiama «Potenzia», e nelle Abilità c'è il livello di potenza con il +
const _rsPot=renderSelect;renderSelect=function(){_rsPot.apply(this,arguments);const box=$('cstats');if(!box)return;const c=G.cls;if(!c||!isUnlocked(c))return;const pr=prog(c.id);
  const tb=box.querySelector('[data-tab="pt"]');if(tb){tb.textContent='Potenzia'+(pr.pts?' ('+pr.pts+')':'');tb.classList.toggle('glow',pr.pts>0);}
  if(G.selTab!=='pt'&&pr.pts>0){const tabs=box.querySelector('.cs-tabs');if(tabs)tabs.insertAdjacentHTML('afterend',`<button class="pts-cta" data-tab="pt">Hai ${pr.pts} ${pr.pts===1?'punto':'punti'}: potenzia la classe</button>`);}
  if(G.selTab==='ab'){const rows=box.querySelectorAll('.cs-abil');AB_SLOTS.forEach(([n,k,id,need],i)=>{const el=rows[i];if(!el)return;const l=pr.alloc[id]||0,lock=pr.lv<need,full=l>=AB_MAX,cost=abCost(l);
    el.querySelector('div').insertAdjacentHTML('beforeend',`<div class="ab-pow">${pips(l,AB_MAX)}<em>${lock?'Potenza —':'Potenza '+(full?'max':'liv. '+l+'/'+AB_MAX)}</em>${lock||full?'':`<button class="mini" data-pt="${id}" ${pr.pts>=cost?'':'disabled'} aria-label="Alza la potenza di ${c[k].name}: costa ${cost} punti">+ ${cost} punti</button>`}</div>`);});
    if(!pr.pts)box.insertAdjacentHTML('beforeend','<div class="cs-grow">Per potenziare le mosse servono punti: ne ottieni 1 a ogni livello della classe, 70 al massimo.</div>');}};

/* ---------- potenziare gli oggetti dall'armadio ----------
   Con i rubini ogni arma o pezzo d'armatura sale fino a +10: +5% delle sue statistiche a livello, partendo sempre dai valori di base (b0).
   Il fabbro alza la rarità e il livello resta; nella fusione resta il livello più alto dei cinque. */
// Il prezzo segue la rarità e cresce a ogni livello. Riferimento: una scalata fino al piano 30 rende circa 1.600 rubini, fino al 50 circa 3.500.
const UP_COSTO=[15,35,80,170,340,650,1200],UP_CAMPI=['dmg','hp','armor','atkSpd','crit'];
const upCosto=o=>{const v=UP_COSTO[o.rarity]*Math.pow((o.up||0)+1,1.6),q=v<200?5:v<2000?10:50;return Math.round(v/q)*q;};
function upMetti(o,n){if(!o.b0){o.b0={};for(const k of UP_CAMPI)if(typeof o[k]==='number')o.b0[k]=o[k];}
  for(const k in o.b0)o[k]=k==='dmg'||k==='hp'?Math.max(o.b0[k]+(n?1:0)*(k==='dmg'?1:0),Math.round(o.b0[k]*(1+UP_K*n))):+(o.b0[k]*(1+UP_K*n)).toFixed(4);if(n)o.up=n;else{delete o.up;delete o.b0;}return o;}
function upHTML(it,o){const n=o.up||0,p=upCosto(o),si=rubDisp()>=p,col=RARITY[o.rarity].css;
  return `<div class="wr-up" style="--rc:${col}"><div class="pips">${Array.from({length:UP_MAX},(_,i)=>`<i${i<n?' class="on"':''}></i>`).join('')}</div>${n>=UP_MAX?'<span class="mx">Potenziamento al massimo</span>':`<button data-up="${it.id}" ${si?'':'disabled'}><b>Potenzia a +${n+1}</b><span><i class="cn" aria-hidden="true"></i> ${fmtC(p)}</span></button>${si?'':'<small>Ti mancano '+fmtC(p-COINS.n)+' rubini</small>'}`}</div>`;}
function upPaga(id){const it=itemById(id);if(!it)return false;const o=it.w||it.g,p=upCosto(o);if((o.up||0)>=UP_MAX||rubDisp()<p)return false;COINS.n-=rubSpesa(p);saveCoins();coinHud();tributo(p);upMetti(o,(o.up||0)+1);
  sfx(o.up>=UP_MAX?'legend':'lvl');SALA.gesto={k:wrSlot,t:0,d:1.25};salaLampo(RARITY[o.rarity].hex,true);if(o.up>=UP_MAX)toast(`${o.name} +${o.up}`,'Potenziamento al massimo');return true;}
const _uiUp=upgradeItem;upgradeItem=function(o){const n=o.up||0;if(n)upMetti(o,0);const r=_uiUp.apply(this,arguments);if(n)upMetti(o,n);return r;};
// chi aveva speso più di 70 punti li ha riavuti: glielo si dice una volta, nel seminterrato
setInterval(()=>{if(G.state!=='cellar'||!G.cls)return;const p=prog(G.cls.id);if(!p.rifatti)return;delete p.rifatti;store.set('prog',PROG);resetStats();toast(`${G.cls.name}: punti da ridistribuire`,`Ora il massimo è ${PT_TOT} punti per eroe. Li trovi in Potenzia.`);},1500);
