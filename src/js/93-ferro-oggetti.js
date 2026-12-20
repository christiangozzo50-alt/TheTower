/* =========================================================
   OGGETTI DELLA TORRE DI FERRO: elmi, corazze e guanti dell'epoca delle macchine
   Stesso montaggio dei pezzi della prima torre (file 70): qui ci sono solo i temi, i nomi e il regalo di chi viene liberato.
   Forme: eroi/elmo|fregio|corazza|guanti<rarità>_<n>, con n da 11 in su (programma: modelli/oggetti/equip_ferro.py)
   ========================================================= */
// per rarità: [tema, n, carattere, nomi di elmo corazza guanti, colori]. Le altre rarità arrivano con le prossime zone
const FOT=[
 [['operaio',11,1,['Coppola da operaio','Grembiule da operaio','Guanti da lavoro'],{stoffa2:0x5a6a72,cuoio:0x7a5232,cuoio2:0x4a3222,oro:0xb08a4a,gemma:0xffb85a,acciaio:0xa2aab4,lana:0xd8ccb0,stoffa:0xa83a2c}]],
 [['caldaia',11,-1,['Elmo a vapore','Corazza a vapore','Guanti a pistone'],{acciaio:0xa2644a,acciaio2:0x4a4e58,oro:0xd0a04a,gemma:0xff9a3a,cuoio:0x4a3226,cuoio2:0x33241c,lana:0xf0e6cc,stoffa:0xc03a2a}]],
 [['filanda',11,1,['Pettine della Filanda','Corsetto della Filanda','Aghi della Filanda'],{acciaio:0x6f7a8c,acciaio2:0x3e4452,oro:0xc09a54,gemma:0xff4a52,stoffa:0xc02838,cuoio:0x3a2a30,cuoio2:0x2a1e24}]],[],[],[],[]];
FOT.forEach((L,r)=>L.forEach(a=>{OG.T[a[0]]={k:a[0],r,i:a[1],b:a[2],n:a[3],c:a[4],fe:1};}));
feVesti=(g,mod)=>{const L=FOT[g.rarity|0]||[];const t=typeof mod==='string'?OG.T[mod]:L.length?OG.T[pick(L)[0]]:null;if(!t||t.r!==(g.rarity|0))return g;const n=t.n[OGS.indexOf(g.slot)];ogVesti(g,t);g.name=n;if(EV.on&&G.scene==='tower'&&G.state!=='menu')ogCarica(g);return g;};
const _uiFo=upgradeItem;upgradeItem=function(o){const r=_uiFo.apply(this,arguments);if(o&&o.fe&&o.slot){delete o.mod;const L=FOT[o.rarity|0]||[];if(L.length){const t=OG.T[L[0][0]];o.mod=t.k;o.name=t.n[OGS.indexOf(o.slot)];}else o.name=FE_GN[o.slot][o.rarity];}return r;};
// nomi delle armi trovate qui
const FE_SUF=[['di ghisa',"d'officina",'di recupero'],["d'acciaio",'del caposquadra','di bronzo'],['a vapore','del macchinista','di precisione'],['a scintille','del Barone nero','di mezzanotte'],['della Grande Esposizione',"dell'Inventore",'del Mastro'],['della Macchina','del Magnate',"dell'Altoforno"],['della Ciminiera','del Motore eterno','del Primo Vapore']];
const _mwFo=makeWeapon;makeWeapon=function(){const w=_mwFo.apply(this,arguments);if(w&&w.fe&&!ogEx(w)){const m=wModel(w);if(m.n)w.name=m.n+' '+pick(FE_SUF[w.rarity|0]);}return w;};
/* ---------- chi viene liberato porta il suo completo ---------- */
const FE_DONO={filatrice:{r:2,mod:'filanda',arma:'Frusta della Filanda',v:0}};
function feDono(id){const D=FE_DONO[id],c=CLASSES.find(c=>c.id===id);if(!D||!c||store.get('fe-dono-'+id,false)||TORRE!==2)return;store.set('fe-dono-'+id,true);const e=INV.eq[id]||(INV.eq[id]={});for(const k of OGS){const i=invAdd(makeGear(k,D.r,110,D.mod));e[k]=i.id;}const w=makeWeapon(c.weapon,D.r,110,D.v);w.name=D.arma;e.weapon=invAdd(w).id;store.set('inv',INV);}
const _ucFo=unlockClass;unlockClass=function(id){const prima=UNL.u[id],r=_ucFo.apply(this,arguments);if(!prima&&FE_DONO[id]){feDono(id);setTimeout(()=>toast('Nel tuo armadio','Il completo di '+(CLASSES.find(c=>c.id===id)||{}).name+' è già pronto da indossare'),3400);}return r;};
