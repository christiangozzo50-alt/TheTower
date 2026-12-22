/* =========================================================
   SCALA DELLE RARITÀ
   Dal 22 dicembre 2026 lo stacco tra le rarità è più ampio (mul in 03-dati-gioco.js). Gli oggetti già trovati restano e prendono i valori nuovi:
   ognuno si converte una volta sola (segno sc) e il potenziamento coi rubini si ricalcola sulla base nuova.
   ========================================================= */
const SC_PRIMA=[1,1.25,1.55,1.9,2.35,3.1,4],SC_V='2';     // sc è un testo: il fabbro moltiplica tutti i numeri di un'armatura
const scSegna=o=>{if(o)o.sc=SC_V;return o;};
{const w=makeWeapon,g=makeGear;makeWeapon=function(){return scSegna(w.apply(this,arguments));};makeGear=function(){return scSegna(g.apply(this,arguments));};}
function scConverti(o){if(!o||o.sc===SC_V||!RARITY[o.rarity])return false;const k=RARITY[o.rarity].mul/SC_PRIMA[o.rarity],n=o.up||0;if(n)upMetti(o,0);
  for(const c of UP_CAMPI)if(typeof o[c]==='number')o[c]=c==='dmg'||c==='hp'?Math.round(o[c]*k):+(o[c]*k).toFixed(4);
  if(n)upMetti(o,n);scSegna(o);return true;}
function scTutti(){if(INV.items.map(i=>scConverti(i.w||i.g)).some(Boolean)){saveInv();return true;}return false;}
if(scTutti())try{if(G.scene==='cellar')applyLoadout();}catch(e){}
if(/debug/.test(location.search+location.hash))window.__SC={scConverti,scTutti,rarProb,rollRarity,rarPiu,crateOdds,CRATES,priceOf,fuseN,fuseOk,fuseItems,upgradeItem,upMetti,makeGear:(...a)=>makeGear(...a),makeWeapon:(...a)=>makeWeapon(...a),INV,RARITY,UNL,STATS,openForge:()=>openForge(),openShop:()=>openShop(),S,applyLoadout,G,hordePrize};
