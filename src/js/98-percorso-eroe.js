/* =========================================================
   IL PERCORSO DELL'EROE: ogni eroe ha i suoi premi, dal livello 10 all'80, sempre più rari
   Casse con un oggetto per lui e quattro skin che non si vendono: Bronzo, Argento, Oro e Ossidiana, coi suoi colori.
   Nessun bonus permanente. Chi ha già superato un livello trova il premio pronto da ritirare al piedistallo (scheda col regalo).
   Ritirati in store 'percorso' {eroe:[livelli]}. Dal livello 50 l'esperienza vale doppio (XP2_LV, file 01 e 09).
   ========================================================= */
Object.assign(VARS,{bronzo:{n:'Bronzo',p:0,c:'#d08a4a',premio:20,r:2},argento:{n:'Argento',p:0,c:'#dfe8f2',premio:40,r:3},oro:{n:'Oro',p:0,c:'#ffcf4a',premio:60,r:4},ossidiana:{n:'Ossidiana',p:0,c:'#b48cff',premio:80,r:5}});
const PRC=[{lv:10,r:1},{lv:20,v:'bronzo',r:2},{lv:30,r:2},{lv:40,v:'argento',r:3},{lv:50,r:3},{lv:60,v:'oro',r:4},{lv:70,r:4},{lv:80,v:'ossidiana',r:5}];
const PRC_OK=store.get('percorso',{});
const prcKey=(c,v)=>sKey(c.id,SKINPICK[c.id]||0,v),prcFatto=(c,x)=>!!(PRC_OK[c.id]&&PRC_OK[c.id].includes(x.lv));
const prcPronti=c=>c&&SKINS[c.id]&&isUnlocked(c)?PRC.filter(x=>prog(c.id).lv>=x.lv&&!prcFatto(c,x)):[];
/* ---------- i colori delle quattro skin ---------- */
const prcTinta=c=>{const h={};new THREE.Color(c.fx||c.colors&&c.colors.main||0x5fa8ff).getHSL(h);return h;};
// M: metallo (pieno, chiaro, scuro) · S: lo stesso colore sulla stoffa · H: il colore dell'eroe (scuro, medio)
function prcCol(v,c){const h=prcTinta(c),T=(s,l)=>new THREE.Color().setHSL(h.h,Math.min(1,h.s*s),l).getHex();
  return v==='bronzo'?{M:[0xb87840,0xe6a862,0x7c4a26],S:0xa8642c,H:[T(.75,.22),T(.65,.36)]}:v==='argento'?{M:[0xdde7f2,0xf6faff,0x93a6bd],S:0xc4d0de,H:[T(.9,.34),T(.85,.50)]}
    :v==='oro'?{M:[0xf2c03c,0xfff0b4,0xb07a1e],S:0xe0a21e,H:[T(.85,.15),T(.85,.26)]}:{M:[0x2a2440,T(1.25,.62),0x171226],S:0x1a1428,H:[T(1.2,.48),T(1.1,.32)]};}
// il metallo va sulla parte più grande del vestito, qualunque sia: placche per chi ha l'armatura, tunica o pelliccia per gli altri
const PRC_NO=new Set(['pelle','capelli','bocca','bianco','iride','scuro','osso']);
function prcPal(v,c,D){const C=prcCol(v,c),Q={acciaio:C.M[0],acciaio2:C.M[2],oro:C.M[1],gemma:C.H[v==='ossidiana'?0:1]},n={};if(D&&D.slot)for(let i=0;i<D.n;i++){const k=EVS[D.slot[i]];n[k]=(n[k]||0)+1;}
  const L=(D&&D.slot?Object.keys(n):['stoffa','stoffa2','stoffa3','cuoio','cuoio2','pelo','lana']).filter(k=>!PRC_NO.has(k)&&!/^(acciaio|acciaio2|oro|gemma)$/.test(k)).sort((a,b)=>(n[b]||0)-(n[a]||0)),arm=(n.acciaio||0)>(n[L[0]]||0)*.8;
  const giro=arm?[C.H[0],C.H[1],C.M[2],C.M[1]]:[C.S,C.H[0],C.M[2],C.H[1]];L.forEach((k,i)=>{Q[k]=giro[i]!=null?giro[i]:C.M[2];});return Q;}
const _bsPr=buildSkin;buildSkin=function(cls){const R=_bsPr.apply(this,arguments);if(R&&R.root)R.root.userData.cid=cls.id;return R;};
const _rcPr=recolor;recolor=function(root,v){if(!VARS[v]||!VARS[v].premio)return _rcPr.apply(this,arguments);const c=clsOf(root&&root.userData&&root.userData.cid)||G.cls,R=root.userData&&root.userData.vero,Q=prcPal(v,c,R&&R.evD);
  if(R){const D=R.evD,k='v_'+v;let q=D[k];if(!q){q=Object.assign({},R.pal);for(const s in Q)if(q[s]!=null)q[s]=Q[s];D[k]=q;}R.pal=q;R.pelle.geometry=evGeo(D,q,v);R.pelle.geometry.boundingSphere=R.pelle.geometry.boundingSphere||evLim.clone();return;}
  // corpo leggero, finché quello vero non è arrivato: il grigio diventa metallo, il resto stoffa
  const done=new Map(),h={};root.traverse(o=>{if(!o.isMesh||!o.material||Array.isArray(o.material))return;const m=o.material;if(!m.color||m.userData&&m.userData.keep)return;let n=done.get(m);if(!n){m.color.getHSL(h);const pelle=h.h>.02&&h.h<.13&&h.s>.2&&h.s<.8&&h.l>.42&&h.l<.88;if(pelle||h.l<.09)n=m;else{n=m.clone();n.userData=Object.assign({},m.userData);n.color.setHex(h.s<.14?(h.l>.5?Q.acciaio:Q.acciaio2):h.h>.09&&h.h<.17?Q.oro:h.l>.4?Q.stoffa2:Q.stoffa);}done.set(m,n);}o.material=n;});};
const _wsPr=wrSkins;wrSkins=function(){const L=_wsPr.apply(this,arguments);for(const x of L)if(x.k){const V=VARS[sParse(x.k).v];if(V&&V.premio)x.sub=`${RARITY[V.r].name} · premio del livello ${V.premio}`;}return L;};
/* ---------- ritirare ---------- */
const PRC_CASSA=['','viandante','eroe','leggenda','mitica'],PRC_NOME=['','Cassa di','Cassa rara di','Cassa epica di','Cassa leggendaria di'];
const prcTitolo=(c,x)=>x.v?`Skin «${VARS[x.v].n}»`:'Cassa dell\'eroe';
function prcRitira(lv){const c=G.cls,x=PRC.find(q=>q.lv===lv);if(!x||!prcPronti(c).includes(x))return;(PRC_OK[c.id]=PRC_OK[c.id]||[]).push(lv);store.set('percorso',PRC_OK);
  if(x.v){const k=prcKey(c,x.v);if(!OWNS.includes(k))OWNS.push(k);store.set('shopskins',OWNS);SSEL[c.id]=k;store.set('shopskinsel',SSEL);setClass(G.clsIdx);const R=RARITY[x.r];sfx('legend');burst(PED_X,1.4,R.hex,60,6,4,.2,PED_Z);fxRing(PED_X,1.2,PED_Z,R.hex,3,.7,true);toast(`${skinName(k)}`,`Skin ${R.name} di ${c.name}: la indossi già. Per cambiarla vai all'armadio`);}
  else{const f=Math.max(5,STATS.best||1),o=Math.random()<.5?makeWeapon(c.weapon,x.r,f):makeGear(pick(Object.keys(GEAR)),x.r,f);invAdd(o);saveInv();crateShow({id:PRC_CASSA[x.r],n:`${PRC_NOME[x.r]} ${c.name}`},o);}
  renderSelect();renderClassChip();}
/* ---------- la scheda al piedistallo ---------- */
const PRC_ICO='<svg viewBox="0 0 16 16" width="16" height="16" shape-rendering="crispEdges" aria-hidden="true" fill="currentColor"><path d="M1 5h14v3H1zM2 9h5v6H2zM9 9h5v6H9zM4 2h3v2H4zM9 2h3v2H9zM7 3h2v2H7z"/></svg>';
const PRC_SKIN='<svg viewBox="0 0 16 16" width="22" height="22" shape-rendering="crispEdges" aria-hidden="true" fill="currentColor"><path d="M5 1h6v5H5zM3 7h10v6H3zM1 8h2v5H1zM13 8h2v5h-2zM4 13h3v2H4zM9 13h3v2H9z"/></svg>';
function prcHTML(c){const lv=prog(c.id).lv;return `<p class="pts-help">Più <b>${c.name}</b> sale di livello, più i premi sono rari. Queste skin non si vendono.${lv>=XP2_LV?' <b class="prc-x2">Esperienza ×2 attiva</b>':` <b>Dal livello ${XP2_LV} l'esperienza vale doppio.</b>`}</p>
  <div class="prc">${PRC.map(x=>{const R=RARITY[x.r],ok=lv>=x.lv,f=prcFatto(c,x);return `<div class="prc-r${f?' fatto':ok?' pronto':''}" style="--rc:${R.css}"><i>${x.lv}</i><span class="prc-i"${x.v?` data-pv="${x.v}"`:''}>${x.v?PRC_SKIN:PRC_ICO}</span><div><b>${prcTitolo(c,x)}</b><small>${R.name}</small></div>${f?'<em>Ritirato</em>':ok?`<button data-prc="${x.lv}">Ritira</button>`:`<em>Liv. ${x.lv}</em>`}</div>`;}).join('')}</div>`;}
const _rsPr=renderSelect;renderSelect=function(){const pr=G.selTab==='pr';if(pr&&!isUnlocked(G.cls))G.selTab='st';const r=_rsPr.apply(this,arguments),box=$('cstats'),tabs=box&&box.querySelector('.cs-tabs');if(!tabs||!SKINS[G.cls.id])return r;const n=prcPronti(G.cls).length;
  tabs.insertAdjacentHTML('beforeend',`<button class="prc-tab${n?' glow':''}" data-tab="pr" aria-selected="${G.selTab==='pr'}" aria-label="Premi dell'eroe${n?', '+n+' da ritirare':''}" title="Premi dell'eroe">${PRC_ICO}${n?`<b>${n}</b>`:''}</button>`);
  if(G.selTab==='pr'){let q=tabs.nextSibling;while(q){const s=q.nextSibling;q.remove();q=s;}tabs.insertAdjacentHTML('afterend',prcHTML(G.cls));}return r;};
$('cstats').addEventListener('click',e=>{const b=e.target.closest('[data-prc]');if(b)prcRitira(+b.dataset.prc);});
const _rcPrC=renderClassChip;renderClassChip=function(){const r=_rcPrC.apply(this,arguments),n=prcPronti(G.cls).length,s=$('clsChip')&&$('clsChip').querySelector('small');if(n&&s&&!prog(G.cls.id).pts)s.innerHTML=`<b class="pts-due">${n===1?'Un premio':n+' premi'} da ritirare al piedistallo</b>`;return r;};
const _luPr=levelUp;levelUp=function(c){const r=_luPr.apply(this,arguments),lv=prog(c.id).lv,x=PRC.find(q=>q.lv===lv);if(x&&SKINS[c.id])setTimeout(()=>toast(`Premio di ${c.name}!`,`${prcTitolo(c,x)} · ${RARITY[x.r].name}. Si ritira al piedistallo`),lv===LV_ABIL2||lv===LV_ABIL3?3200:300);if(lv===XP2_LV)setTimeout(()=>toast('Esperienza doppia!',`Da adesso ${c.name} guadagna il doppio dell'esperienza`),3300);return r;};
renderClassChip();
{const st=document.createElement('style');st.textContent=`.cs-tabs:has(.prc-tab) button{flex:1 1 auto;letter-spacing:0;text-transform:none;font-size:11px;min-width:0;padding-inline:2px;white-space:nowrap}.cs-tabs .prc-tab.prc-tab{flex:0 0 auto;min-width:38px;display:inline-flex;align-items:center;justify-content:center;gap:4px}.cs-tabs .prc-tab b{font-size:11px;color:#201204;background:#ffb347;min-width:16px;padding:0 3px;line-height:16px}
.prc{display:grid;gap:4px}.prc-r{display:grid;grid-template-columns:24px 26px minmax(0,1fr) auto;align-items:center;gap:7px;padding:5px 7px 5px 5px;min-height:40px;background:rgba(255,255,255,.04);border:1px solid transparent}.prc-r>i{font-style:normal;font-family:var(--f-display);font-size:16px;text-align:right;color:var(--ink-2)}
.prc-i{display:grid;place-items:center;color:var(--rc)}.prc-r b{display:block;font-size:12.5px;line-height:1.2}.prc-r small{font-size:11px;color:var(--rc)}.prc-r em{font-style:normal;font-size:11px;color:var(--ink-2)}.prc-r.pronto{border-color:var(--rc);background:color-mix(in srgb,var(--rc) 14%,transparent)}.prc-r.pronto>i{color:var(--ink)}.prc-r.fatto{opacity:.55}
.prc-r button{min-height:32px;padding:4px 10px;font-size:12px;font-weight:700;background:var(--rc);color:#14100a;border:0;cursor:pointer}.prc-x2{color:#7fe08a}`;document.head.appendChild(st);}
