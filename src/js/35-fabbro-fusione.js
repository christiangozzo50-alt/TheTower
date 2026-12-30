
/* =========================================================
   FABBRO: mostra da solo gli oggetti che puoi fondere
   (5 oggetti dello stesso tipo per Non comune, 6 per Rara, 8 per Epica, 12 per Leggendaria, 15 oltre, stessa rarità, più i frammenti di fuseC → 1 oggetto della rarità sopra, come nell'armadio)
   ========================================================= */
function fuseReady(){const seen=new Set(),out=[];
  for(const it of INV.items){if(seen.has(it.id))continue;const o=it.w||it.g;const grp=fuseGroup(it);for(const g of grp)seen.add(g.id);
    if(fuseOk(o)&&grp.length>=fuseN(o.rarity))out.push({it,o,n:grp.length});}
  return out.sort((a,b)=>b.o.rarity-a.o.rarity);}
