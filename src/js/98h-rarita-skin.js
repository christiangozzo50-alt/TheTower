/* =====================================================================
   RARITÀ DELLE SKIN
   - Ogni skin ha una rarità (stessi nomi e colori di armi e armature):
     aspetto base Comune, skin dei trofei Rara, colori del negozio da Rara a
     Leggendaria secondo il prezzo, premi del percorso dell'eroe con la loro,
     esclusive (Falena, Diva della brace, Venom) Divina.
   - Nell'armadio e nella bottega le skin sono in ordine, dalla più rara.
   ===================================================================== */
function skVarRar(v){const V=VARS[v];if(!V)return 0;if(v==='venom')return 6;if(V.premio)return V.r;return V.p>=3200?4:V.p>=2600?3:2;}
function skRar(cid,sk,v){const s=SKINS[cid]&&SKINS[cid][sk];if(s&&s.riservata)return 6;if(v)return skVarRar(v);return sk===(SKINPICK[cid]||0)?0:2;}
const skRarK=k=>{const o=sParse(k);return skRar(o.cid,o.sk,o.v);};

// armadio: rarità scritta sotto il nome, bordo del suo colore, prima le più rare
const _wsRar=wrSkins;wrSkins=function(){const L=_wsRar.apply(this,arguments);
  L.forEach((x,i)=>{x.r=x.k?skRarK(x.k):skRar(G.cls.id,x.sk);x.i=i;const R=RARITY[x.r];x.col=R.css;if(!x.sub.startsWith(R.name))x.sub=`${R.name} · ${x.sub}`;});
  return L.sort((a,b)=>b.r-a.r||a.i-b.i);};

// bottega: le skin di oggi, dalla più rara, con la rarità al posto del colore
const _btRar=boTutto;boTutto=function(){const L=_btRar.apply(this,arguments);if(shTab!=='skin'||!Array.isArray(L))return L;
  L.forEach((o,i)=>{o.oi=i;if(typeof o.id!=='string'||!o.id.startsWith('s:'))return;const r=skRarK(o.id.slice(2)),R=RARITY[r];o.sr=r;o.css=R.css;o.hex=R.hex;if(o.r&&!o.r.startsWith(R.name))o.r=`${R.name} · ${o.r}`;});
  return L.sort((a,b)=>(b.sr!=null?b.sr:-1)-(a.sr!=null?a.sr:-1)||a.oi-b.oi);};

if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{skRar,skRarK,wrSkins:()=>wrSkins(),boTutto:()=>boTutto(),rubDisp,rubSpesa,COINS,setShTab:t=>{shTab=t;}});
