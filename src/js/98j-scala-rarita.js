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
/* ---------- piani medi più accessibili ----------
   Con le Epiche più rare, chi è bravo deve arrivare circa al piano 50 anche tutto in Raro. I nemici perdono fino al 20% di vita e al 10% di danno:
   si parte dal 20, pieno tra il 30 e il 50, poi cala fino a un quarto al 75 e resta così. I guardiani hanno la metà dello sconto. Orda e PvP non cambiano. */
const SCONTO=f=>{const p=PD(f);return p<=20?0:p<30?(p-20)/10:p<=50?1:p<75?1-.75*(p-50)/25:.25;};
/* ---------- primi piani più morbidi ----------
   Chi comincia moriva quasi sempre tra il 5 e il 10, consumato poco a poco: dal 3 al 10 i nemici fanno meno male e reggono un po' meno, poi lo sconto sfuma e dal 13 in su non c'è più.
   Anche le bende sono di più (bendeMul in 03-dati-gioco.js). Vale solo per la prima torre e per l'inizio della seconda. */
const INIZIO=f=>{const p=PD(f);return p<3?0:p<=10?1:p===11?.66:p===12?.33:0;},INI_V=.15,INI_D=.25;
const _seSconto=spawnEnemy;spawnEnemy=function(){const e=_seSconto.apply(this,arguments);if(!e||e.scn||G.scene!=='tower'||G.horde||G.pvp||G.tutorial||MP.live()&&!MP.host)return e;
  e.scn=1;const k=SCONTO(G.floor)*(e.type==='boss'?.5:1),i=INIZIO(G.floor);if(k>0||i>0){const v=(1-.20*k)*(1-INI_V*i);e.hp*=v;e.maxHp*=v;e.dmg*=(1-.10*k)*(1-INI_D*i);}return e;};
if(/debug/.test(location.search+location.hash))window.__SC={scConverti,scTutti,rarProb,rollRarity,rarPiu,crateOdds,CRATES,priceOf,fuseN,fuseOk,fuseItems,upgradeItem,upMetti,makeGear:(...a)=>makeGear(...a),makeWeapon:(...a)=>makeWeapon(...a),INV,RARITY,UNL,STATS,openForge:()=>openForge(),openShop:()=>openShop(),S,applyLoadout,G,hordePrize,SCONTO,spawnEnemy:(...a)=>spawnEnemy(...a),weaponDamage};
