
/* =====================================================================
   TAGLIE: due al giorno e una a settimana (la settimana comincia di lunedì), nella bacheca delle missioni.
   La prima del giorno chiede un eroe che usi poco: serve a far girare tutti gli eroi. Si compiono in scalata, da soli o in co-op.
   Il giorno è quello vero (ORA, 98z3). Quelle compiute e non riscosse si pagano da sole quando cambiano.
   ===================================================================== */
const TG=Object.assign({d:0,w:0,L:[]},store.get('taglie',{}));let tgSporco=false;const tgSalva=()=>{tgSporco=false;store.set('taglie',TG);};
const TG_NEM={slime:'melme',guard:'guardie d\'ossa',mage:'stregoni',bat:'pipistrelli',archer:'arcieri scheletro',knight:'cavalieri neri',imp:'folletti esplosivi',wraith:'spettri',brute:'bruti',shaman:'negromanti',spider:'ragni',fungus:'funghi',gargoyle:'gargoyle',shade:'ombre',scorpion:'scorpioni',salamander:'salamandre',eye:'occhi volanti',minotaur:'minotauri'};
const tgEroi=()=>CLASSES.filter(c=>!c.ferro&&isUnlocked(c));
const tgCls=id=>CLASSES.find(c=>c.id===id)||G.cls;
// n traguardo · x eroe o nemico · r rubini · cr cassa
const TG_TESTO={kc:t=>[`Caccia con ${tgCls(t.x).name}`,`Sconfiggi ${t.n} nemici con ${tgCls(t.x).name}`],pc:t=>[`In salita con ${tgCls(t.x).name}`,`Supera ${t.n} piani con ${tgCls(t.x).name}`],gc:t=>[`Guardiano per ${tgCls(t.x).name}`,`Batti un guardiano con ${tgCls(t.x).name}`],
  nt:t=>[`Troppi ${TG_NEM[t.x]}`,`Sconfiggi ${t.n} ${TG_NEM[t.x]}`],el:t=>['Pezzi grossi',`Sconfiggi ${t.n} nemici élite`],sp:t=>['Occhio e gambe',`Fai ${t.n} schivate perfette`],ks:t=>['Pulizie di giornata',`Sconfiggi ${t.n} nemici`],
  ws:t=>['Squadra al completo',`Sconfiggi ${t.n} nemici: al massimo ${t.m} contano per ogni eroe`],wp:t=>['Settimana in salita',`Supera ${t.n} piani, con qualsiasi eroe`],wg:t=>['Ammazzaguardiani',`Batti ${t.n} guardiani`]};
TG_TESTO.nt=t=>{const f=/^(melme|guardie|ombre|salamandre)/.test(TG_NEM[t.x]||'');return [`${f?'Troppe':'Troppi'} ${TG_NEM[t.x]||'nemici'}`,`Sconfiggi ${t.n} ${TG_NEM[t.x]||'nemici'}`];};
function tgGiorno(vecchi){const best=Math.max(5,STATS.best||1),E=tgEroi(),usati=c=>(prog(c.id).lv||1),prima=(vecchi.find(t=>t.g===1&&!t.w)||{}).x;
  // l'eroe: fra i tre che hai allenato meno, mai lo stesso di ieri
  let L=E.slice().sort((a,b)=>usati(a)-usati(b)).slice(0,3).filter(c=>c.id!==prima);if(!L.length)L=E;const c=pick(L)||G.cls,bc=Math.max(1,STATS.byClass[c.id]||0);
  const a=pick(bc>=9||best>=30?['kc','pc','gc']:['kc','pc']),n={kc:best<15?40:60,pc:best<15?6:9,gc:1}[a];
  // l'altra: nemici che hai già incontrato e che trovi entro il tuo piano migliore
  const N=Object.keys(TG_NEM).filter(k=>TYPES[k]&&TYPES[k].from<=Math.max(4,best*.7)&&TYPES[k].from>=best*.05-8&&k!==(vecchi.find(t=>t.k==='nt')||{}).x),K=['nt','nt','ks','sp'].concat(best>=12?['el']:[]),b=pick(K);
  const B=b==='nt'?{k:'nt',x:pick(N)||'slime',n:best<15?15:25}:b==='el'?{k:'el',n:3}:b==='sp'?{k:'sp',n:best<15?5:8}:{k:'ks',n:best<15?60:100};
  return [{g:1,k:a,x:c.id,n,q:0,r:150},Object.assign({g:1,q:0,r:120},B)];}
function tgSettimana(vecchi){const best=Math.max(5,STATS.best||1),E=tgEroi().length,p=(vecchi.find(t=>t.w)||{}).k,K=['wp','wg'].concat(E>=2?['ws','ws']:[]).filter(k=>k!==p),k=pick(K);
  const o=k==='ws'?{n:E>=3?450:300,m:150,per:{}}:k==='wp'?{n:best<20?40:70}:{n:best<20?3:6};return Object.assign({w:1,k,q:0,r:600,cr:'eroe'},o);}
function tgPaga(t){t.pr=1;if(t.r)addCoins(t.r);if(t.cr)return CRATES.find(c=>c.id===t.cr);return null;}
function tgCambia(){if(!ORA.ok||!ruoAperta()||G.scene!=='cellar'||G.state!=='cellar')return;const g=oraGiorno(),w=oraSett(g);if(TG.d===g&&TG.w===w||TG.d>g&&TG.d-g<=2)return;const v=TG.L.slice(),via=v.filter(t=>t.w?TG.w!==w:TG.d!==g);let tot=0;
  for(const t of via)if(t.ok&&!t.pr){const cr=tgPaga(t);tot++;if(cr)crateRoll(cr);}
  TG.L=(TG.d!==g?tgGiorno(v):v.filter(t=>!t.w)).concat(TG.w!==w?[tgSettimana(v)]:v.filter(t=>t.w));TG.d=g;TG.w=w;tgSalva();
  if(tot)toast('Taglie di prima pagate',tot===1?'Ne avevi una da riscuotere: il premio è già tuo':`Ne avevi ${tot} da riscuotere: i premi sono già tuoi`);if(!$('board').hidden&&bdTab==='tag')renderBoard();}

/* ---------- contare ---------- */
const tgVale=()=>G.scene==='tower'&&!G.tutorial&&!G.pvp&&!SPEC.on;
function tgPiu(f,quanto){for(const t of TG.L){if(t.ok)continue;let n=f(t);if(!n)continue;if(t.k==='ws'){const c=G.cls.id,a=t.per[c]||0;n=Math.min(n,t.m-a);if(n<=0)continue;t.per[c]=a+n;}t.q=Math.min(t.n,t.q+n);tgSporco=true;
  if(t.q>=t.n){t.ok=1;tgSalva();toast('Taglia compiuta: '+TG_TESTO[t.k](t)[0],'Riscuoti il premio alla bacheca del seminterrato');sfx('lvl');}}}
const _keTg=killEnemy;killEnemy=function(e){const era=e&&e.dead,r=_keTg.apply(this,arguments);if(e&&!era&&e.dead&&e.pvp==null&&tgVale()){const b=e.type==='boss',el=e.elite&&!e.summon,c=G.cls.id;tgPiu(t=>t.k==='ks'||t.k==='ws'?1:t.k==='kc'?t.x===c:t.k==='nt'?e.type===t.x:t.k==='el'?el:t.k==='gc'?b&&t.x===c:t.k==='wg'?b:0);}return r;};
const _pdTg=perfectDodge;perfectDodge=function(){const r=_pdTg.apply(this,arguments);if(tgVale())tgPiu(t=>t.k==='sp');return r;};
let tgPiani=STATS.floors;setInterval(()=>{const n=STATS.floors-tgPiani;tgPiani=STATS.floors;if(n>0&&n<4&&tgVale()&&!G.horde){const c=G.cls.id;tgPiu(t=>t.k==='wp'||t.k==='pc'&&t.x===c?n:0);}if(tgSporco&&(tgPiu.t=(tgPiu.t||0)+1)%8===0)tgSalva();tgCambia();},700);
document.addEventListener('visibilitychange',()=>{if(document.hidden&&tgSporco)tgSalva();});
const _erTg=endRun;endRun=function(){if(tgSporco)tgSalva();return _erTg.apply(this,arguments);};

/* ---------- nella bacheca: la prima scheda ---------- */
const tgDaPrendere=()=>TG.L.filter(t=>t.ok&&!t.pr).length;
{const b=document.createElement('button');b.className='tab bo-tab';b.dataset.tab='tag';b.setAttribute('role','tab');b.innerHTML='<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 1v5M12 18v5M1 12h5M18 12h5"/></svg><span>Taglie</span>';$('bdTabs').prepend(b);}
const _rbTg=renderBoard;renderBoard=function(){const r=_rbTg.apply(this,arguments);if(bdTab!=='tag')return r;const box=$('bdBody'),t=$('bdTag'),n=tgDaPrendere(),f=TG.L.filter(x=>x.ok).length;
  t.hidden=false;t.style.setProperty('--rc','#ffd27a');t.innerHTML=`<small>${n?(n===1?'Un premio da ritirare':n+' premi da ritirare'):'Taglie'}</small><b>${TG.L.length?`${f} su ${TG.L.length}`:'—'}</b>`;
  if(!ruoAperta()){box.innerHTML=`<p class="tg-no">Le taglie si sbloccano al piano ${RUO_PIANO}.</p>`;return r;}if(!TG.L.length){box.innerHTML='<p class="tg-no">Le taglie arrivano dalla rete: collegati e riapri la bacheca.</p>';return r;}
  const carta=(x,i)=>{const [a,b]=TG_TESTO[x.k](x),eroe=['kc','pc','gc'].includes(x.k)?tgCls(x.x):null,pc=Math.round(x.q/x.n*100);
    return `<article class="tg${x.ok?x.pr?' fatta':' ok':''}">${eroe?`<img src="${heroThumb(eroe)}" alt="">`:x.k==='nt'&&TG_VISO(x.x)?`<img src="${TG_VISO(x.x)}" alt="">`:`<i aria-hidden="true">${x.w?'★':'✕'}</i>`}<div><h3>${esc(a)}</h3><p>${esc(b)}</p>${x.k==='ws'?`<p class="tg-e">${Object.entries(x.per).map(([c,q])=>`${esc(tgCls(c).name)} ${q}/${x.m}`).join(' · ')||'Serve più di un eroe'}</p>`:''}<div class="tg-b"><span><u style="width:${pc}%"></u></span><b>${x.q}/${x.n}</b></div></div>
      <div class="tg-r">${x.pr?'<em>Riscossa</em>':x.ok?`<button class="big" data-tg="${i}">Riscuoti</button>`:''}<b>${x.r} ◆</b>${x.cr?'<small>+ Cassa dell\'eroe</small>':''}</div></article>`;};
  const g=ORA.ok?oraDura(oraMezz()).replace(/:\d\d$/,''):'',l=ORA.ok?oraLun():0,I=TG.L.map((x,i)=>[x,i]);
  box.innerHTML=`<h4 class="tg-h">Di oggi <small>${g?`cambiano tra ${g.includes(':')?g.replace(':',' h ')+' min':g+' min'}`:''}</small></h4>${I.filter(q=>!q[0].w).map(q=>carta(...q)).join('')}<h4 class="tg-h">Della settimana <small>${l?l===1?'cambia domani':`cambia tra ${l} giorni`:''}</small></h4>${I.filter(q=>q[0].w).map(q=>carta(...q)).join('')}`;return r;};
// il ritratto del mostro si disegna un attimo dopo: quando è pronto la scheda si aggiorna
const TG_VISO=k=>{const im=BEST_IMG[k];if(typeof im==='string'&&im)return im;if(im==null){if(!bestImgQ.includes(k))bestImgQ.push(k);bestPump();clearTimeout(TG_VISO.t);TG_VISO.n=(TG_VISO.n||0)+1;if(TG_VISO.n<12)TG_VISO.t=setTimeout(()=>{if(!$('board').hidden&&bdTab==='tag'&&!document.activeElement.dataset.tg)renderBoard();},500);}return '';};
$('board').addEventListener('click',e=>{const b=e.target.closest('[data-tg]');if(!b)return;const t=TG.L[+b.dataset.tg];if(!t||!t.ok||t.pr)return;const cr=tgPaga(t);tgSalva();sfx('lvl');trFesta();toast(`+${t.r} rubini`,TG_TESTO[t.k](t)[0]);renderBoard();if(cr)setTimeout(()=>{try{openCrate(cr);}catch(x){console.warn('taglia',x);}},500);});
{const b=INTER.find(i=>i.id==='board');b.act=()=>openBoard(ruoAperta()&&(tgDaPrendere()||!troToClaim().length)?'tag':'tro');b.sub=()=>{const n=tgDaPrendere()+troToClaim().length;return n?(n===1?'Un premio da ritirare':n+' premi da ritirare'):'Taglie, missioni e classifica';};}

/* ---------- il riquadro in alto: ruota e taglie in due righe ---------- */
const sgEl=document.createElement('div');sgEl.id='semOggi';sgEl.hidden=true;$('interLabels').before(sgEl);
setInterval(()=>{const on=G.scene==='cellar'&&G.state==='cellar'&&!SALA.on&&!G.ctut&&ruoAperta()&&ORA.ok&&RU.d>0;sgEl.hidden=!on;if(!on)return;const n=ruoPronti(),q=ruoProssimo(),f=TG.L.filter(t=>t.ok).length,d=tgDaPrendere();
  const h=`<span${n?' class="si"':''}>Ruota <b>${n?(n===1?'1 giro pronto':n+' giri pronti'):oraDura(q.ms)}</b></span>${TG.L.length?`<span${d?' class="si"':''}>Taglie <b>${d?(d===1?'1 premio':d+' premi'):`${f}/${TG.L.length}`}</b></span>`:''}`;if(sgEl._h!==h)sgEl.innerHTML=sgEl._h=h;},500);
{const st=document.createElement('style');st.textContent=`#semOggi{position:fixed;left:calc(16px + env(safe-area-inset-left,0px));top:calc(62px + env(safe-area-inset-top,0px));z-index:5;display:flex;flex-direction:column;gap:3px;pointer-events:none;font-size:13px;color:var(--ink-2)}#semOggi[hidden]{display:none}#semOggi b{color:var(--ink);font-variant-numeric:tabular-nums;font-weight:700}#semOggi .si b{color:#ffd27a}
body.in-regalo #semOggi,body.in-sala #semOggi{visibility:hidden}
.tg-h{width:fit-content;padding:3px 10px;background:rgba(14,11,18,.88);display:flex;align-items:baseline;gap:10px;margin:14px 0 8px;font-size:16px;color:var(--ink)}.tg-h:first-child{margin-top:2px}.tg-h small{font-size:13px;font-weight:400;color:var(--ink-2)}.tg-no{color:var(--ink);font-size:15px;padding:10px 12px;background:rgba(14,11,18,.88)}
.tg{display:grid;grid-template-columns:62px minmax(0,1fr) auto;gap:12px;align-items:center;padding:10px 12px;margin-bottom:8px;background:rgba(28,21,17,.92);border:1px solid #6b4a2c}.tg img,.tg>i{width:62px;height:62px;object-fit:contain;image-rendering:pixelated}.tg>i{display:grid;place-items:center;font-style:normal;font-size:28px;color:#d8a944;background:rgba(255,255,255,.05)}
.tg h3{margin:0 0 2px;font-size:16px;color:#ffd27a}.tg p{margin:0;font-size:14px;line-height:1.3;color:var(--ink)}.tg .tg-e{font-size:12.5px;color:var(--ink-2)}.tg-b{display:flex;align-items:center;gap:9px;margin-top:6px}.tg-b span{flex:1;height:8px;background:rgba(255,255,255,.1)}.tg-b u{display:block;height:100%;background:#d8a944}.tg-b b{font-size:13px;color:var(--ink);font-variant-numeric:tabular-nums}
.tg-r{display:grid;justify-items:end;gap:4px;font-size:14px;text-align:right}.tg-r b{color:#ff8aa0;white-space:nowrap}.tg-r small{font-size:12px;color:var(--ink-2)}.tg-r .big{min-height:40px;padding:6px 14px;font-size:14px}.tg-r em{font-style:normal;color:var(--xp)}.tg.ok{border-color:#ffd27a;box-shadow:0 0 0 1px #ffd27a}.tg.fatta{opacity:.55}
@media (max-height:500px){#semOggi{top:calc(54px + env(safe-area-inset-top,0px));font-size:12px;gap:1px;padding:3px 8px;margin-left:-8px;background:rgba(12,14,19,.72)}.tg{grid-template-columns:44px minmax(0,1fr) auto;gap:9px;padding:6px 9px;margin-bottom:5px}.tg img,.tg>i{width:44px;height:44px}.tg h3{font-size:14px}.tg p{font-size:12.5px}.tg-b{margin-top:3px}.tg-h{margin:7px 0 4px;font-size:14px}.tg-r .big{min-height:36px}}`;document.head.appendChild(st);}
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{TG,tgPiu});
