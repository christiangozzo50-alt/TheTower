/* =========================================================
   OGGETTI DELLA TORRE DI FERRO: elmi, corazze e guanti dell'epoca delle macchine
   Stesso montaggio dei pezzi della prima torre (file 70): qui ci sono solo i temi, i nomi e il regalo di chi viene liberato.
   Forme: eroi/elmo|fregio|corazza|guanti<rarità>_<n>, con n da 11 in su (programma: modelli/oggetti/equip_ferro.py)
   ========================================================= */
// per rarità: [tema, n, carattere (+1 più vita o velocità, -1 più armatura o critico), nomi di elmo corazza guanti, colori]
const FOT=[
 [['operaio',11,1,['Coppola da operaio','Grembiule da operaio','Guanti da lavoro'],{stoffa2:0x5a6a72,cuoio:0x7a5232,cuoio2:0x4a3222,oro:0xb08a4a,gemma:0xffb85a,acciaio:0xa2aab4,lana:0xd8ccb0,stoffa:0xa83a2c}],
  ['carbonaio',12,-1,['Cappuccio del Carbonaio','Saio del Carbonaio','Fasce del Carbonaio'],{stoffa:0x5c564c,cuoio:0x6a4a30,cuoio2:0x3a2c22,lana:0xc0aa80,scuro:0x1a1a20}],
  ['fattorino',13,1,['Tamburello del Fattorino','Giubba del Fattorino','Guanti bianchi'],{stoffa:0xa8322e,oro:0xd8aa4a,cuoio:0x7a5030,cuoio2:0x2e2220,bianco:0xf0ece2,lana:0xe4dac8}],
  ['mozzo',14,1,['Berretta del Mozzo','Maglione del Mozzo','Mezziguanti di corda'],{stoffa2:0x2c4468,lana:0xe2d8c2,oro:0xc8a050,cuoio:0x7a5636,cuoio2:0xa08458}],
  ['saldatore',15,-1,['Maschera da saldatore','Corpetto da saldatore','Guantoni da saldatore'],{cuoio:0x8a5a34,cuoio2:0x54361f,acciaio:0x9aa2ac,acciaio2:0x555c68,oro:0xc08a40,gemma:0x7affb0,stoffa:0x3a6a8a}]],
 [['caldaia',11,-1,['Elmo a vapore','Corazza a vapore','Guanti a pistone'],{acciaio:0xa2644a,acciaio2:0x4a4e58,oro:0xd0a04a,gemma:0xff9a3a,cuoio:0x4a3226,cuoio2:0x33241c,lana:0xf0e6cc,stoffa:0xc03a2a}],
  ['ferroviere',12,1,['Chepì del Ferroviere','Giacca del Ferroviere','Guanti del Ferroviere'],{stoffa2:0x2c3c56,stoffa:0xb03a34,oro:0xe0b050,cuoio:0x5a3c28,cuoio2:0x33241c,lana:0xf0e6cc}],
  ['lampista',13,-1,['Casco del Lampista','Imbracatura del Lampista','Guanti del Lampista'],{acciaio:0xc89a3c,acciaio2:0x565c66,cuoio:0x6e5238,cuoio2:0x3c2c20,stoffa:0xc8562e,oro:0xb88a44,gemma:0xffe08a,lana:0xd0bc90}],
  ['pompiere',14,-1,['Elmo del Pompiere','Giaccone del Pompiere','Guanti del Pompiere'],{oro:0xe2ae48,stoffa:0xc22e26,stoffa2:0x2a303e,cuoio:0x5a3826,cuoio2:0x2e2420,acciaio:0xc2c8d0,gemma:0xffb04a}],
  ['ingranaggio',15,1,['Elmo a ingranaggi','Corazza a ingranaggi','Guanti a ingranaggi'],{acciaio:0x8c929c,acciaio2:0x4c525e,oro:0xc8923e,cuoio:0x5a4030,stoffa:0x3a7a72,gemma:0x7af0d0}]],
 [['filanda',11,1,['Pettine della Filanda','Corsetto della Filanda','Aghi della Filanda'],{acciaio:0x6f7a8c,acciaio2:0x3e4452,oro:0xc09a54,gemma:0xff4a52,stoffa:0xc02838,cuoio:0x3a2a30,cuoio2:0x2a1e24}],
  ['fonditore',12,-1,['Crogiolo del Fonditore','Corazza di colata','Guanti di colata'],{acciaio:0x7a6258,acciaio2:0x3a3438,gemma:0xff7a22,oro:0xb07a40,cuoio:0x4a3226,cuoio2:0x2c2220}],
  ['locomotiva',13,-1,['Elmo della Locomotiva','Corazza della Locomotiva','Guanti a biella'],{acciaio:0x8a92a0,acciaio2:0x2e3a44,oro:0xd8a848,stoffa:0xb82e28,cuoio:0x3c2c24,gemma:0xffe69a}],
  ['telegrafo',14,1,['Cuffie del Telegrafista','Giubba del Telegrafista','Guanti a bobina'],{stoffa2:0x3c5a66,cuoio:0x6a4430,acciaio2:0x444c5a,acciaio:0xaab2bc,oro:0xd09a4a,bianco:0xeef0ea,gemma:0x6ae0ff,stoffa:0x2e2a34}],
  ['aviatore',15,1,['Casco dell\'Aviatore','Giubbotto dell\'Aviatore','Guanti dell\'Aviatore'],{cuoio:0x7c4e2e,cuoio2:0x4a2e1e,lana:0xeadfc6,oro:0xd8a64a,acciaio:0xb8c0ca,stoffa:0xc8402e,gemma:0x8ad8ff}]],
 [['trivella',11,-1,['Elmo a trivella','Corazza a trivella','Pugni a trivella'],{acciaio:0x7c7098,acciaio2:0x3a3250,oro:0xd09a3a,gemma:0xc07aff,cuoio:0x4a3830,stoffa:0x7a4aa8}],
  ['palombaro',12,-1,['Scafandro da testa','Scafandro del Palombaro','Manopole del Palombaro'],{oro:0xc8824a,acciaio:0xb0764a,acciaio2:0x5a5a52,stoffa:0xb8a47a,cuoio:0x5a4432,gemma:0x7ae0e8,lana:0xd8c8a0}],
  ['artigliere',13,1,['Chiodo dell\'Artigliere','Corazza dell\'Artigliere','Guanti dell\'Artigliere'],{acciaio:0x5a6a5a,acciaio2:0x363e3c,oro:0xd0a04a,stoffa:0x8a2e34,stoffa2:0x3e4c44,cuoio:0x5a3e28,gemma:0xffa04a}],
  ['serra',14,1,['Corona della Serra','Corazza della Serra','Guanti di rampicante'],{acciaio:0x5c8a74,acciaio2:0x2e4e42,oro:0xc8b060,gemma:0x9aff9a,stoffa:0xe05a9a,stoffa2:0x4a9a4a,osso:0xe8e4b0,bianco:0xd8f4ea}],
  ['veleno',15,-1,['Maschera dello Speziale','Veste dello Speziale','Guanti dello Speziale'],{stoffa2:0x2e2a38,cuoio:0x4a3a34,cuoio2:0x2c2226,acciaio:0x7a8088,acciaio2:0x444a52,oro:0xb89850,gemma:0xa8f03a,osso:0xe0d8c0}]],
 [['dinamo',11,-1,['Elmo della Dinamo','Corazza della Dinamo','Guanti della Dinamo'],{acciaio:0x4a5670,acciaio2:0x2c3446,oro:0xe08a3c,gemma:0x7ad8ff,cuoio:0x2e2a34,bianco:0xf0f0ea}],
  ['orologio',12,1,['Quadrante dell\'Orologiaio','Corazza dell\'Orologiaio','Guanti dell\'Orologiaio'],{acciaio:0x9a6e3a,acciaio2:0x4e3420,oro:0xf0bc4a,bianco:0xfaf4e0,gemma:0xff7a4a,cuoio:0x4a2e22,stoffa:0x8a3040}],
  ['corvomec',13,1,['Becco del Corvo meccanico','Penne del Corvo meccanico','Artigli del Corvo meccanico'],{acciaio:0x3e4456,acciaio2:0x22263a,oro:0xd89a3e,gemma:0xff5a3a,stoffa:0x2a2434,cuoio:0x2e262c}],
  ['ammiraglio',14,-1,['Bicorno dell\'Ammiraglio','Uniforme dell\'Ammiraglio','Guanti dell\'Ammiraglio'],{stoffa:0x243c6e,stoffa2:0x1a2a4c,oro:0xf0bc48,bianco:0xf6f2e8,lana:0xf0ead8,gemma:0xff5a5a,cuoio:0x3a2a24,acciaio:0xc8d0dc}],
  ['tempesta',15,1,['Corona di scintille','Corazza di scintille','Guanti di scintille'],{acciaio:0x666c9c,acciaio2:0x363a5c,oro:0xe8a848,gemma:0xc89aff,bianco:0xf6f4ff,cuoio:0x3a3450}]],
 [['cristallo',11,1,['Cupola di cristallo','Corazza di cristallo','Guanti di cristallo'],{acciaio:0xb85a78,acciaio2:0x742a46,oro:0xf4c25a,gemma:0xffa8c0,bianco:0xfff4f6,stoffa:0xb82a4a,cuoio:0x5a2232}],
  ['burattinaio',12,-1,['Volto del Burattinaio','Giubba del Burattinaio','Mani del Burattinaio'],{stoffa:0xa81e36,stoffa2:0x2a1a2c,bianco:0xfaf2e6,oro:0xe8b04a,gemma:0xff6a80,lana:0xf0e0d0,cuoio:0x5a3024,acciaio:0xc8b0a0,acciaio2:0x5a3040}],
  ['altoforno',13,-1,['Elmo dell\'Altoforno','Corazza dell\'Altoforno','Pugni dell\'Altoforno'],{acciaio:0x5e3a38,acciaio2:0x2c1e22,oro:0xc8703a,gemma:0xff5a1e,cuoio:0x2a1c1c,stoffa:0xa02a1e}],
  ['corazzata',14,-1,['Torretta della Corazzata','Scafo della Corazzata','Cannoni della Corazzata'],{acciaio:0x8a4048,acciaio2:0x4a2a34,oro:0xe0a850,gemma:0xff9a4a,stoffa:0xd8d0c8,cuoio:0x3a2428}],
  ['idra',15,1,['Teste dell\'Idra','Spire dell\'Idra','Fauci dell\'Idra'],{acciaio:0x3e9a7a,acciaio2:0x7a2440,oro:0xe8b85a,gemma:0xff5a7a,osso:0xf4ecd0,stoffa:0x8a2a4a,cuoio:0x3a2028,bianco:0xd8f8ea}]],
 [['motore',11,-1,['Corona del Motore eterno','Corazza del Motore eterno','Mani del Motore eterno'],{acciaio:0x4596ae,acciaio2:0x265670,oro:0xf0cc6a,gemma:0x6af4ff,cuoio:0x3a4a5a,stoffa:0x2a8a9a}],
  ['vapore',12,1,['Nube del Primo Vapore','Corazza del Primo Vapore','Mani del Primo Vapore'],{acciaio:0x7fa8c4,acciaio2:0x4a7090,oro:0xe8b87a,gemma:0x6ae0f4,lana:0xffffff,bianco:0xffffff,cuoio:0x6a7a8a,stoffa:0xd08a5a}],
  ['fulmine',13,1,['Diadema del Fulmine','Corazza del Fulmine','Mani del Fulmine'],{acciaio:0x5068c4,acciaio2:0x27307a,oro:0xf8d860,gemma:0x8af0ff,bianco:0xffffff,cuoio:0x2a3460}],
  ['orazero',14,-1,['Aureola dell\'Ora Zero','Corazza dell\'Ora Zero','Mani dell\'Ora Zero'],{acciaio:0x47968f,acciaio2:0x245a5c,oro:0xf4cc62,bianco:0xfffaf0,gemma:0x9afff0,cuoio:0x4a5a6a}],
  ['magnate',15,-1,['Cilindro del Magnate','Marsina del Magnate','Guanti del Magnate'],{stoffa2:0x1e2634,stoffa:0x1f8a8a,oro:0xffd25a,gemma:0xaefcff,bianco:0xfaf8f0,lana:0xf4f0e8,cuoio:0x2a2e3a,acciaio:0xd8e4ee,acciaio2:0x4a5a70}]]];
FOT.forEach((L,r)=>L.forEach(a=>{OG.T[a[0]]={k:a[0],r,i:a[1],b:a[2],n:a[3],c:a[4],fe:1};}));
feVesti=(g,mod)=>{const L=FOT[g.rarity|0]||[];const t=typeof mod==='string'?OG.T[mod]:L.length?OG.T[pick(L)[0]]:null;if(!t||t.r!==(g.rarity|0))return g;const n=t.n[OGS.indexOf(g.slot)];ogVesti(g,t);g.name=n;if(EV.on&&G.scene==='tower'&&G.state!=='menu')ogCarica(g);return g;};
const _uiFo=upgradeItem;upgradeItem=function(o){const r=_uiFo.apply(this,arguments);if(o&&o.fe&&o.slot){delete o.mod;const L=FOT[o.rarity|0]||[];if(L.length){const t=OG.T[L[0][0]];o.mod=t.k;o.name=t.n[OGS.indexOf(o.slot)];}else o.name=FE_GN[o.slot][o.rarity];}return r;};
// nomi delle armi trovate qui
const FE_SUF=[['di ghisa',"d'officina",'di recupero'],["d'acciaio",'del caposquadra','di bronzo'],['a vapore','del macchinista','di precisione'],['a scintille','del Barone nero','di mezzanotte'],['della Grande Esposizione',"dell'Inventore",'del Mastro'],['della Macchina','del Magnate',"dell'Altoforno"],['della Ciminiera','del Motore eterno','del Primo Vapore']];
const _mwFo=makeWeapon;makeWeapon=function(){const w=_mwFo.apply(this,arguments);if(w&&w.fe&&!ogEx(w)){const m=wModel(w);if(m.n)w.name=m.n+' '+pick(FE_SUF[w.rarity|0]);}return w;};
/* ---------- chi viene liberato porta il suo completo ---------- */
const FE_DONO={filatrice:{r:2,mod:'filanda',arma:'Frusta della Filanda',v:0},fuochista:{r:2,mod:'fonditore',arma:'Pala della Fonderia',v:1}};
function feDono(id){const D=FE_DONO[id],c=CLASSES.find(c=>c.id===id);if(!D||!c||store.get('fe-dono-'+id,false)||TORRE!==2)return;store.set('fe-dono-'+id,true);const e=INV.eq[id]||(INV.eq[id]={});for(const k of OGS){const i=invAdd(makeGear(k,D.r,UNLOCK[id].n,D.mod));e[k]=i.id;}const w=makeWeapon(c.weapon,D.r,UNLOCK[id].n,D.v);w.name=D.arma;e.weapon=invAdd(w).id;store.set('inv',INV);}
const _ucFo=unlockClass;unlockClass=function(id){const prima=UNL.u[id],r=_ucFo.apply(this,arguments);if(!prima&&FE_DONO[id]){feDono(id);setTimeout(()=>toast('Nel tuo armadio','Il completo di '+(CLASSES.find(c=>c.id===id)||{}).name+' è già pronto da indossare'),3400);}return r;};
