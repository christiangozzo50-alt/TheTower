
/* =========================================================
   FABBRO: mostra da solo gli oggetti che puoi fondere
   (5 oggetti uguali, stessa rarità → 1 oggetto della rarità sopra, come nell'armadio)
   ========================================================= */
function fuseReady(){const seen=new Set(),out=[];
  for(const it of INV.items){if(seen.has(it.id))continue;const o=it.w||it.g;const grp=fuseGroup(it);for(const g of grp)seen.add(g.id);
    if(o.rarity<MAX_R&&grp.length>=5)out.push({it,o,n:grp.length});}
  return out.sort((a,b)=>b.o.rarity-a.o.rarity);}
