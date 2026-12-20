/* =========================================================
   ARMATURA CHIARA: accanto ai punti, in tutto il gioco, quanti colpi di una guardia reggi e quanto danno blocchi
   In scalata il paragone è il piano dove sei, nel seminterrato il tuo record.
   ========================================================= */
const rgPiano=()=>G.scene==='tower'&&!G.pvp?G.floor:TORRE===2?clamp(STATS.best||101,101,TOP_FLOOR):clamp(STATS.best||1,1,TOP_FLOOR);
const rgDove=()=>{const f=rgPiano();return G.scene==='tower'?'di una guardia a questo piano':`di una guardia al piano ${PN(f)}${f>1&&f===STATS.best?', il tuo record':''}`;};
function rgHTML(a,b,cls){const f=rgPiano(),x=reggi(a.maxHp,a.armor,f),y=b?reggi(b.maxHp,b.armor,f):x,d=y-x,c=b&&Math.abs(d)>.04,z=b||a;
  return `<div class="rg ${c&&d<0?'giu':''} ${cls||''}">${svg('shield')}<span>Reggi <b>${reggiN(x)}</b>${c?` → <strong>${reggiN(y)}</strong>`:''} colpi ${rgDove()}<small>Vita ${Math.round(z.maxHp)} · blocchi il ${blocca(z.armor)} del danno</small></span></div>`;}
// statistiche complete nel seminterrato con quell'equipaggiamento
function rgCon(g){const sv=Object.assign({},S),gg=G.gear,w=G.weapon;G.gear=g;let r;try{resetStats();r={maxHp:S.maxHp,armor:S.armor};}finally{G.gear=gg;Object.assign(S,sv);}return r;}
const _rwRg=renderWardrobe;renderWardrobe=function(){const r=_rwRg.apply(this,arguments);try{if(wrSlot==='skin'||wrSlot==='weapon')return r;const it=itemById(wrSel),g=loadoutGear(G.cls),q=$('wrDetail'),st=q&&q.querySelector('.wr-st');if(!it||!it.g||!st)return r;
    const a=rgCon(g),on=eqOf(G.cls.id)[wrSlot]===it.id,b=on?null:rgCon(Object.assign({},g,{[wrSlot]:it.g}));st.insertAdjacentHTML('afterend',rgHTML(a,b));}catch(e){console.warn('resistenza',e);}return r;};
const _rsRg=renderSelect;renderSelect=function(){const r=_rsRg.apply(this,arguments);try{const q=$('cstats');if(G.selTab!=='ab'&&q){const a=rgCon(loadoutGear(G.cls)),h=rgHTML(a,null,'cs-rg'),w=q.querySelector(G.selTab==='pt'?'.pts-help':'.cs-rows');if(w)w.insertAdjacentHTML('afterend',h);}}catch(e){console.warn('resistenza',e);}return r;};
const _rpRg=renderPauseInfo;renderPauseInfo=function(){const r=_rpRg.apply(this,arguments);try{const q=$('gearRow');if(q)q.insertAdjacentHTML('afterend',rgHTML(S,null));}catch(e){}return r;};
