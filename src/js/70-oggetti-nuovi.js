/* =========================================================
   OGGETTI NUOVI
   - Elmi, corazze e guanti: 10 modelli per ogni rarità (quello di prima più 9 temi, con lo stesso stile su tutti e tre i pezzi)
   - Armi: dieci modelli per ogni tipo (0-4 e 7-11) e due armi esclusive (5 e 6), Zannadrago (solo Mitica) ed Eclissi (solo Divina), in versione adatta a ogni eroe
   Le forme sono modellate in Blender (modelli/oggetti) e stanno in eroi/: elmo<r>_<n>, fregio<r>_<n>, corazza<r>_<n>, guanti<r>_<n>, arminuove_<tipo>, armipiu_<tipo>.
   Il modello di un pezzo è scritto in o.mod (nome del tema); senza o.mod resta quello di prima, quindi i vecchi salvataggi vanno bene così.
   ========================================================= */
// [tema, carattere (+1 più vita o velocità, -1 più armatura o critico), nomi di elmo corazza guanti, colori suoi]
const OGT=[
 [['brigante',1,['Cappuccio del Brigante','Giaco del Brigante','Fasce del Brigante'],{stoffa2:0x6a4a3a}],
  ['miliziano',-1,['Cappello d\'arme','Gambesone del Miliziano','Manopole del Miliziano'],{acciaio:0x8f97a2,cuoio:0x6b4a30}],
  ['cacciatore',1,['Colbacco del Cacciatore','Pelliccia del Cacciatore','Polsini di pelo'],{pelo:0xa8703c,capelli:0x6b4326,cuoio:0x5c4028,osso:0xe2d6ba}],
  ['maglia',-1,['Camaglio di ferro','Usbergo di ferro','Mezziguanti di maglia'],{acciaio:0x9aa1aa,acciaio2:0x666d78,cuoio:0x704a2c}]],
 [['nordico',1,['Elmo del Nordico','Corazza del Nordico','Bracciali del Nordico'],{acciaio:0x98a5b2,cuoio:0x6a4a2e,pelo:0x8a6a48,capelli:0x5a4230}],
  ['messaggero',1,['Elmo del Messaggero','Corazza del Messaggero','Bracciali del Messaggero'],{acciaio:0xc2ccd6,bianco:0xf8f6ee}],
  ['legionario',-1,['Galea del Legionario','Lorica del Legionario','Manicae del Legionario'],{acciaio:0xb0b6bc,cuoio:0x7a4a2a}],
  ['sentinella',-1,['Bacinetto della Sentinella','Piastre della Sentinella','Manopole della Sentinella'],{acciaio:0x9cabba,acciaio2:0x4f5d6c}]],
 [['lupo',1,['Elmo del Lupo','Corazza del Lupo','Artigli del Lupo'],{acciaio:0x8ba0c4,acciaio2:0x4a5a7c}],
  ['corvo',-1,['Elmo del Corvo','Corazza del Corvo','Artigli del Corvo'],{acciaio:0x3e4f78,acciaio2:0x222c48,oro:0x8fb4e8}],
  ['cervo',1,['Palchi del Cervo','Giubba del Cervo','Guanti del Cervo'],{cuoio:0x4c5a7a,acciaio:0x7f9fd0,oro:0xd8e2f0,osso:0xe8dcc4,stoffa2:0x3f9c86}],
  ['brina',-1,['Corona di brina','Corazza di brina','Guanti di brina'],{acciaio:0xa4d2f2,acciaio2:0x5a92c8,oro:0xe8f6ff,gemma:0x9fe8ff}]],
 [['ragno',1,['Elmo della Tessitrice','Corazza della Tessitrice','Guanti della Tessitrice'],{}],
  ['sepolcro',-1,['Teschio del Sepolcro','Costato del Sepolcro','Falangi del Sepolcro'],{osso:0xdcd0e6,stoffa2:0x2e2040}],
  ['rovi',1,['Corona di rovi','Corazza di rovi','Guanti di rovi'],{acciaio:0x4e4a6a,acciaio2:0x3c5a3c,osso:0xd8e0b0,stoffa:0xa83ae8,gemma:0xe8a0ff}],
  ['mietitore',-1,['Cappuccio del Mietitore','Veste del Mietitore','Guanti del Mietitore'],{stoffa2:0x2a1c3e,acciaio:0x8a78b0,osso:0xd0c4e0}]],
 [['leone',1,['Elmo del Leone','Corazza del Leone','Zampe del Leone'],{stoffa:0xc8641e,acciaio2:0x8a3c14}],
  ['fenice',1,['Elmo della Fenice','Corazza della Fenice','Ali della Fenice'],{acciaio:0xe8a860,stoffa:0xe8481e,oro:0xffc23a,gemma:0xffa03a}],
  ['sole',-1,['Elmo del Sole','Corazza del Sole','Guanti del Sole'],{acciaio:0xfaecc4,oro:0xf8b828}],
  ['grifone',-1,['Elmo del Grifone','Corazza del Grifone','Artigli del Grifone'],{acciaio:0xd2b06a,bianco:0xfbf6e8}]],
 [['minotauro',1,['Elmo del Minotauro','Corazza del Minotauro','Pugni del Minotauro'],{acciaio:0xa83a3a,acciaio2:0x4a1c20,capelli:0x3a1a18}],
  ['drago',-1,['Elmo del Drago','Scaglie del Drago','Fauci del Drago'],{acciaio:0xb01e34,acciaio2:0x5a1020}],
  ['vulcano',1,['Elmo del Vulcano','Corazza del Vulcano','Pugni del Vulcano'],{acciaio:0x4a3438,acciaio2:0x2e1e22,oro:0xe07a3a,gemma:0xff6a2a}],
  ['abisso',-1,['Elmo dell\'Abisso marino','Corazza dell\'Abisso marino','Guanti dell\'Abisso marino'],{acciaio:0x7a2a5a,stoffa:0xd0406a,bianco:0xffe0d8,gemma:0xffb08a}]],
 [['serafino',1,['Ali del Serafino','Corazza del Serafino','Mani del Serafino'],{}],
  ['firmamento',-1,['Corona del Firmamento','Corazza del Firmamento','Guanti del Firmamento'],{acciaio2:0x2a4a8a,oro:0xe8f2ff,gemma:0xaef6ff}],
  ['luna',1,['Elmo della Luna','Corazza della Luna','Guanti della Luna'],{acciaio:0xc8d4f4,oro:0xa8c4f8,gemma:0xd0e4ff}],
  ['tempo',-1,['Corona del Tempo','Corazza del Tempo','Guanti del Tempo'],{oro:0xe8d08a,acciaio2:0x7f9fb8}]]];
// altri cinque temi per ogni rarità (modelli/oggetti/equip2.py), numeri da 5 a 9
;[[['pescatore',1,['Cappello del Pescatore','Cerata del Pescatore','Guanti del Pescatore'],{stoffa:0x9a8a4a,cuoio:0x5c4630,cuoio2:0x3c2e22,lana:0xe0d4b4,acciaio:0x9aa6b0}],
  ['spaventapasseri',1,['Cappello dello Spaventapasseri','Giubba dello Spaventapasseri','Mani di paglia'],{pelo:0xc79a48,lana:0xe6c878,stoffa:0xa8503a,stoffa2:0x5c6e80,cuoio:0x6a4a2c}],
  ['taverniere',-1,['Pentola del Taverniere','Botte del Taverniere','Manicotti del Taverniere'],{acciaio:0x9a9488,acciaio2:0x5a5650,pelo:0x8a5a30,cuoio:0x5a3a24,cuoio2:0x46301e,stoffa:0xb4553c,bianco:0xfaf4e2}],
  ['boscaiolo',1,['Berretto del Boscaiolo','Camicia del Boscaiolo','Guanti del Boscaiolo'],{stoffa:0xa03a30,scuro:0x3a2020,cuoio2:0x4a3220,lana:0xece2cc,pelo:0x8a6038,capelli:0x68482a,osso:0xe2d6ba,stoffa2:0x5a7a40}],
  ['minatore',-1,['Elmetto del Minatore','Grembiule del Minatore','Guanti del Minatore'],{acciaio:0x8d8f94,acciaio2:0x54575e,cuoio:0x6a4c30,cuoio2:0x43301f,lana:0xc8b48c,gemma:0xffc65a,pelo:0x7e5a36}]],
 [['oplita',-1,['Elmo dell\'Oplita','Corazza dell\'Oplita','Bracciali dell\'Oplita'],{acciaio:0xc2a05a,oro:0xe6c878,stoffa:0x2f9a5c,cuoio:0x6a4428,bianco:0xf4efe0}],
  ['giullare',1,['Berretto del Giullare','Farsetto del Giullare','Guanti del Giullare'],{stoffa:0x3aa85a,stoffa2:0x6a3a8a,oro:0xf0c24a,bianco:0xf6f0e0}],
  ['corsaro',1,['Tricorno del Corsaro','Giacca del Corsaro','Guanti del Corsaro'],{stoffa2:0x24503e,stoffa:0xb03a36,cuoio:0x5a3a24,oro:0xe0b24a,bianco:0xf2ecdc,osso:0xeee6d2}],
  ['gladiatore',-1,['Elmo del Gladiatore','Bardatura del Gladiatore','Manica del Gladiatore'],{acciaio:0xaab0b2,acciaio2:0x6a7478,oro:0xc8964a,cuoio:0x7a4c2a,cuoio2:0x4e301c,stoffa:0x3aa05a}],
  ['cinghiale',-1,['Muso del Cinghiale','Pelle del Cinghiale','Zanne del Cinghiale'],{cuoio:0x5e4630,cuoio2:0x3e2c1e,pelo:0x86663e,capelli:0x523a26,acciaio2:0x7a5e42,stoffa:0xb07a66,osso:0xf0e6cc,oro:0x8fc07a}]],
 [['squalo',1,['Pinna dello Squalo','Corazza dello Squalo','Denti dello Squalo'],{acciaio:0x6f8fb0,acciaio2:0x3e5878,bianco:0xe4eef6,oro:0xa8c4dc,osso:0xffffff,cuoio:0x26364e}],
  ['daimyo',-1,['Kabuto del Daimyo','Armatura del Daimyo','Kote del Daimyo'],{acciaio:0x2f4f9a,acciaio2:0x1e2c56,oro:0xd8c07a,stoffa:0x5ac0f0,stoffa2:0x243660}],
  ['farfalla',1,['Ali di Farfalla','Veste della Farfalla','Guanti della Farfalla'],{stoffa:0x4aa0ff,stoffa2:0x3a58b8,scuro:0x18204a,oro:0xd2e2f8,gemma:0xc8f0ff,acciaio:0x88b8f0}],
  ['istrice',-1,['Aculei dell\'Istrice','Corazza dell\'Istrice','Guanti dell\'Istrice'],{acciaio:0x7890b8,acciaio2:0x2e3c60,bianco:0xeaf0f8,cuoio:0x35456a,cuoio2:0x232e4a}],
  ['gufo',1,['Elmo del Gufo','Corazza del Gufo','Artigli del Gufo'],{acciaio:0x7c92b8,acciaio2:0x44567c,bianco:0xe8eef8,oro:0xe0b860,gemma:0xffd45a,scuro:0x101624}]],
 [['pipistrello',1,['Orecchie del Pipistrello','Corazza del Pipistrello','Ali del Pipistrello'],{acciaio2:0x4a3a68,stoffa:0x7a2ec0}],
  ['alchimista',1,['Occhialoni dell\'Alchimista','Giacca dell\'Alchimista','Guanti dell\'Alchimista'],{cuoio:0x4a3458,cuoio2:0x2e2038,stoffa2:0x5a3a78,stoffa:0x4ad08a,gemma:0xd88aff,oro:0xc8a060,bianco:0xf4e8ff}],
  ['medusa',1,['Serpi della Medusa','Corazza della Medusa','Spire della Medusa'],{acciaio:0x5a7a5e,acciaio2:0x5c3f8c,oro:0xb48cff,stoffa:0x8a3ae0,gemma:0xd8ff7a,bianco:0xd8d0e4}],
  ['idolo',-1,['Volto dell\'Idolo','Corazza dell\'Idolo','Pugni dell\'Idolo'],{acciaio:0x6c6480,acciaio2:0x3e3852,oro:0xa88cd0,stoffa:0x7a34c0,osso:0xe0d8ec}],
  ['carceriere',-1,['Gabbia del Carceriere','Corazza del Carceriere','Ceppi del Carceriere'],{acciaio:0x4a4660,acciaio2:0x2a2638,oro:0xa284d8,cuoio:0x3a2a48}]],
 [['faraone',1,['Nemes del Faraone','Collare del Faraone','Bracciali del Faraone'],{oro:0xf4b838,stoffa:0x2a62b0,stoffa2:0xc8402e,acciaio:0xe8cc88,gemma:0x5ae0d0,bianco:0xfffaf0}],
  ['pavone',1,['Ventaglio del Pavone','Corazza del Pavone','Penne del Pavone'],{stoffa:0x1f9a7a,oro:0xf4bc3e,gemma:0x4a8cff,acciaio:0xe0c078,cuoio:0x1e5a6a}],
  ['ape',-1,['Elmo dell\'Ape regina','Corazza dell\'Ape regina','Pungiglioni dell\'Ape regina'],{acciaio:0xf2b430,oro:0xffd05a,scuro:0x2e1e14,gemma:0xffa62a,lana:0xfff0c0,bianco:0xfff8e4,cuoio:0x4a2e18}],
  ['monarca',-1,['Corona del Monarca','Manto del Monarca','Guanti del Monarca'],{stoffa:0xb01e30,lana:0xfffaf0,scuro:0x2a1c18,oro:0xf6bc3a,acciaio:0xecd8a8,gemma:0xff5a6a}],
  ['scorpione',1,['Coda dello Scorpione','Corazza dello Scorpione','Chele dello Scorpione'],{acciaio:0xe0a040,acciaio2:0x96401e,oro:0xf8cc60,gemma:0xffe05a,cuoio:0x5a2818}]],
 [['oni',1,['Maschera dell\'Oni','Corazza dell\'Oni','Pugni dell\'Oni'],{acciaio:0xc42a34,acciaio2:0x3a1c26,pelo:0xf0e0d4,lana:0xf0d8c0,oro:0xf0b04a}],
  ['cerbero',-1,['Teste di Cerbero','Corazza di Cerbero','Fauci di Cerbero'],{acciaio:0x5a2a32,acciaio2:0x32161e,pelo:0x7a2430,stoffa:0xe04a4a,scuro:0x18080c,gemma:0xffb03a}],
  ['mantide',1,['Elmo della Mantide','Corazza della Mantide','Falci della Mantide'],{acciaio:0xb43044,acciaio2:0x5c1a34,stoffa:0xff6a5a,gemma:0xd8ff8a,bianco:0xffd8cc}],
  ['conte',1,['Diadema del Conte','Mantello del Conte','Guanti del Conte'],{stoffa2:0x26141e,stoffa:0xc01e34,capelli:0x1e1218,acciaio:0x7a2434,acciaio2:0x32161e,oro:0xe8b858,bianco:0xfff2ea}],
  ['behemoth',-1,['Corno del Behemoth','Corazza del Behemoth','Pugni del Behemoth'],{acciaio:0x8a3a3e,acciaio2:0x462026,oro:0xe0a050,osso:0xf4e2cc,cuoio:0x2e161a}]],
 [['aurora',1,['Veli dell\'Aurora','Corazza dell\'Aurora','Mani dell\'Aurora'],{stoffa:0x5affc0,stoffa2:0xb48aff,gemma:0x8af4ff,acciaio:0xe0ecf6,oro:0xd8f0ff,bianco:0xffffff}],
  ['prisma',-1,['Corona del Prisma','Corazza del Prisma','Guanti del Prisma'],{acciaio2:0x4a86b0,acciaio:0xbfe4f6,oro:0xe4f6ff,gemma:0x7ef4ff,bianco:0xffc8f0}],
  ['yggdrasil',1,['Fronde dell\'Albero del Mondo','Corteccia dell\'Albero del Mondo','Radici dell\'Albero del Mondo'],{pelo:0xa88a64,stoffa2:0x4ae0a0,stoffa:0x8af0c0,acciaio:0xd4ecdc,oro:0xf0e0a0,gemma:0x8affe0}],
  ['leviatano',-1,['Elmo del Leviatano','Corazza del Leviatano','Pinne del Leviatano'],{acciaio:0x3a9ab8,acciaio2:0x1f5a80,stoffa:0x5ae8e0,oro:0xe0f0f0,bianco:0xe8faff,gemma:0xa0fff0}],
  ['musa',1,['Alloro della Musa','Veste della Musa','Guanti della Musa'],{acciaio:0xe6eef6,oro:0xf0d488,bianco:0xfafcff,stoffa:0x6ac8e8,gemma:0x9af0ff}]]].forEach((L,r)=>OGT[r].push(...L));
const OGS=['elmo','corazza','guanti'],OG={T:{},th:null,mini:{},n:0,busy:false};
OGT.forEach((L,r)=>L.forEach((a,i)=>{OG.T[a[0]]={k:a[0],r,i:i+1,b:a[1],n:a[2],c:a[3]};}));
const ogT=o=>o&&o.mod&&OG.T[o.mod]&&OG.T[o.mod].r===(o.rarity|0)?OG.T[o.mod]:null;
const ogFile=o=>{const t=ogT(o);return o.slot+Math.min(6,o.rarity|0)+(t?'_'+t.i:'');};
/* ---------- creazione ---------- */
// dà a un pezzo il modello del tema: nome e carattere (piccolo scambio fra le due statistiche, la somma resta quella)
function ogVesti(g,t){const s=g.slot,i=OGS.indexOf(s),base=GEAR[s].names[g.rarity];g.mod=t.k;g.name=g.name.startsWith(base)?t.n[i]+g.name.slice(base.length):t.n[i]+(g.set?' '+SETS[g.set].n:'');
  const a=s==='guanti'?['atkSpd','crit']:['hp','armor'],k=1+.07*t.b,q=1-.07*t.b;if(typeof g[a[0]]==='number')g[a[0]]=a[0]==='hp'?Math.round(g.hp*k-.001):+(g[a[0]]*k).toFixed(3);if(typeof g[a[1]]==='number')g[a[1]]=+(g[a[1]]*q).toFixed(3);return g;}
const _mgOg=makeGear;makeGear=function(slot,r,f,mod){const g=_mgOg(slot,r,f),L=OGT[r];if(!g||!L)return g;const n=mod!=null?mod:Math.floor(Math.random()*(L.length+1));if(n)ogVesti(g,OG.T[L[n-1][0]]);
  if(EV.on&&G.scene==='tower'&&G.state!=='menu')ogCarica(g);return g;};
/* ---------- armi: quinto modello ed esclusive ---------- */
const OGW={spada:['Falcione',{dmg:1.06,cd:1.03,wid:1.1}],ascia:['Mezzaluna',{dmg:.96,cd:.95,crit:.03}],lancia:['Roncone',{dmg:1.05,cd:1.05,crit:.02}],pugnali:['Kriss',{dmg:.97,crit:.05}],martello:['Becco di corvo',{dmg:.95,cd:.93,crit:.03}],
  falce:['Falce doppia',{dmg:1.07,cd:1.05}],katana:['Nokogiri',{dmg:1.05,cd:1.03,crit:.02}],pugni:['Lune gemelle',{dmg:1.02,crit:.03}],arco:['Arco a lame',{dmg:1.06,cd:1.05,crit:.01}],bastone:['Lanterna',{dmg:1.04,cd:1.02,crit:.02}]};
// altri cinque modelli per tipo (modelli/oggetti/armi2.py), numeri da 7 a 11: nome, carattere, punta della lama (y, z)
const OGP2={
 spada:[['Gladio',{dmg:.94,cd:.90},[-1.30,0]],['Flamberga',{dmg:1.08,cd:1.06},[-1.51,.02]],['Scimitarra',{dmg:.96,cd:.96,crit:.03},[-1.38,-.19]],['Claymore',{dmg:1.11,cd:1.10,wid:1.1},[-1.54,0]],['Khopesh',{dmg:1.02,crit:.02},[-1.27,-.13]]],
 ascia:[['Tomahawk',{dmg:.92,cd:.90},[-1.30,-.38]],['Ascia da boia',{dmg:1.12,cd:1.10,wid:1.1},[-1.37,-.51]],['Ascia da breccia',{dmg:.96,crit:.05},[-1.31,-.33]],['Bardica',{dmg:1.05,cd:1.05,wid:1.1},[-1.41,-.28]],['Ascia cornuta',{dmg:1.03,crit:.01},[-1.30,-.39]]],
 lancia:[['Partigiana',{dmg:1.04,cd:1.03},[-2.27,0]],['Naginata',{dmg:.97,crit:.04},[-2.27,.16]],['Corsesca',{dmg:.99,wid:1.15},[-2.28,0]],['Giavellotto',{dmg:.92,cd:.90},[-2.32,0]],['Lancia da giostra',{dmg:1.12,cd:1.10},[-2.32,0]]],
 pugnali:[['Sai',{dmg:.98,crit:.03},[-.63,0]],['Karambit',{dmg:.94,cd:.91},[-.57,-.18]],['Katar',{dmg:1.07,cd:1.05},[-.63,0]],['Kukri',{dmg:1.04,cd:1.02},[-.63,-.10]],['Zanne',{dmg:.96,crit:.05},[-.60,-.08]]],
 martello:[['Mazza flangiata',{dmg:.97,cd:.95},[-1.40,0]],['Martello di pietra',{dmg:1.12,cd:1.10},[-1.31,-.27]],['Martello a campana',{dmg:1.02,crit:.02},[-1.28,-.37]],['Incudine',{dmg:1.13,cd:1.12,wid:1.15},[-1.31,-.25]],['Stella del mattino',{dmg:.95,crit:.05},[-1.35,0]]],
 falce:[['Falce dentata',{dmg:1.02,crit:.02},[-1.50,-.89]],['Falce d\'ossa',{dmg:.95,crit:.05},[-1.46,-.88]],['Falce lunare',{dmg:1.05,cd:1.04},[-1.96,-.75]],['Falce a ganci',{dmg:1.09,cd:1.07},[-1.60,-.80]],['Falce alata',{dmg:.94,cd:.92},[-1.53,-.88]]],
 katana:[['Zanbato',{dmg:1.12,cd:1.10,wid:1.1},[-1.60,.07]],['Shikomizue',{dmg:.92,cd:.89},[-1.52,.02]],['Kogarasu',{dmg:.97,crit:.04},[-1.55,.05]],['Katana a onda',{dmg:1.02,crit:.02},[-1.57,.08]],['Lama dei nove anelli',{dmg:1.06,cd:1.04},[-1.50,.09]]],
 pugni:[['Teste d\'ariete',{dmg:1.09,cd:1.07},[-.22,0]],['Pugni di pietra',{dmg:1.12,cd:1.10},[-.19,0]],['Lame da polso',{dmg:.96,crit:.05},[-.37,0]],['Puntali',{dmg:1.02,crit:.02},[-.39,0]],['Bende ferrate',{dmg:.91,cd:.88},[-.20,0]]],
 arco:[['Arco di corna',{dmg:1.08,cd:1.06},[.6,0]],['Arco alato',{dmg:.94,cd:.92},[.6,0]],['Arco a doppia corda',{dmg:1.10,cd:1.09},[.6,0]],['Arco serpente',{dmg:.96,crit:.05},[.6,0]],['Arco di rami',{dmg:1.02,crit:.02},[.6,0]]],
 bastone:[['Teschio',{dmg:.96,crit:.05}],['Stella',{dmg:1.05,cd:1.03}],['Fiamma viva',{dmg:.93,cd:.90}],['Occhio',{dmg:1.01,crit:.03}],['Astrolabio',{dmg:1.09,cd:1.07}]]};
const OG_MOD=[0,1,2,3,4,7,8,9,10,11],ogMod=()=>pick(OG_MOD);      // i modelli che si trovano, senza le esclusive
const OGX={5:{n:'Zannadrago',r:5,q:.12,fx:'fuoco',pk:'drago'},6:{n:'Eclissi',r:6,q:.15,fx:'gelo',pk:'eclissi'}};
PERKS.drago={name:'Soffio del drago',from:1e6,minR:99,desc:'ogni 6 colpi il drago soffia una fiammata che investe tutti i nemici davanti a te'};
PERKS.eclissi={name:'Buio totale',from:1e6,minR:99,desc:'ogni 6 colpi si apre un\'eclissi che attira i nemici e li travolge'};
const ogEx=w=>w&&!w.slot&&OGX[w.v]&&OGX[w.v].r===w.rarity?OGX[w.v]:null;
for(const t in OGW){if(!WMODELS[t])continue;WMODELS[t][4]=Object.assign({n:OGW[t][0]},OGW[t][1]);for(const v in OGX)WMODELS[t][v]={n:OGX[v].n,dmg:1.08};OGP2[t].forEach((a,i)=>{WMODELS[t][7+i]=Object.assign({n:a[0]},a[1]);});}
// colori delle due esclusive: non cambiano con la rarità né con la gemma
const OGP={5:{acciaio:0x5c2c34,acciaio2:0xa8321e,oro:0xe89a3a,cuoio:0x3a1a16,stoffa:0xb02818,capelli:0x3a2226,osso:0xf2dfba,gemma:0xff8a2e,scuro:0x180a0c},
  6:{acciaio:0xe6e2fa,acciaio2:0x6a5a9a,oro:0xffcf7a,stoffa:0x4a3a8a,stoffa2:0x3a2c6a,cuoio:0x2a2050,scuro:0x231a3c,gemma:0xc9a0ff}};
const ogPal=(v,r,ec)=>OGP[v]?Object.assign(avPal(r,null),OGP[v]):avPal(r,ec);
const OG_TIP={spada:[-1.46,.02],ascia:[-1.30,-.36],lancia:[-2.28,0],pugnali:[-.63,0],martello:[-1.28,0],falce:[-1.45,-.95],katana:[-1.55,.08],pugni:[-.22,0],arco:[.6,0]};
for(const tipo in OG_TIP){const W=WEAPONS[tipo],N=WNEW[tipo];for(const v of [4,5,6,7,8,9,10,11]){const d=W.length,rip=W[N[0]],X=OGX[v],tip=v>6?OGP2[tipo][v-7][2]:OG_TIP[tipo];N[v]=d;
  W.push({name:X?X.n:WMODELS[tipo][v].n,desc:'',make(g,K){const r=Math.max(0,RARITY.indexOf(K.R)),T=X?3:AV.T[r],D=EV.on&&avPezzo(tipo+v+'_'+T);if(!D){avCarica(tipo);return rip.make(g,K);}
    const ec=K.gem?K.gem.color.getHex():null;avMesh(D,ogPal(v,r,ec),v+'|'+r+'|'+ec,g);g.userData.vera=1;g.userData.vero={};g.userData.lama=D.lg;g.userData.tipZ=tip[1];return tip[0];}});}}
// le forme nuove arrivano insieme a quelle del tipo d'arma
const _avcOg=avCarica,OGC=new Map();avCarica=function(tipo){const p=_avcOg(tipo);if(!EV.on||!OGW[tipo])return p;let q=OGC.get(tipo);
  if(!q){q=Promise.all(['arminuove_','armipiu_'].map(n=>scarica('eroi/'+n+tipo+'-'+EV.ver+'.bin').then(j=>{for(const k in j.r)AV.dati.set(k,j.r[k]);avArrivate(tipo);}))).then(()=>true).catch(e=>{setTimeout(()=>OGC.delete(tipo),8000);console.warn('armi nuove non scaricate',tipo,e&&e.message);});OGC.set(tipo,q);}return Promise.all([p,q]);};
for(const t of [...AV.corso.keys()])if(OGW[t])avCarica(t);
const _mwOg=makeWeapon;makeWeapon=function(type,rarity,floor,v){if(!OGW[type])return _mwOg(type,rarity,floor,v);
  if(v==null){v=ogMod();for(const x in OGX)if(OGX[x].r===rarity&&Math.random()<OGX[x].q)v=+x;}else if(OGX[v]&&OGX[v].r!==rarity)v=ogMod();
  const w=_mwOg(type,rarity,floor,v),x=ogEx(w);if(x){w.name=x.n;w.effect=x.fx;w.perk=x.pk;}return w;};
// catalizzatori: stesso montaggio di prima, coi colori delle esclusive
const _wcOg=wfxCatalyst;wfxCatalyst=function(a,w){const v=w.v||0;if(!OGX[v])return _wcOg(a,w);const r=w.rarity||0,B=EV.on&&avPezzo('bastone'+v+'_3'),N=EV.on&&avPezzo('nucleo'+v+'_3');if(!B||!N){avCarica('bastone');return _wcOg(a,Object.assign({},w,{v:0}));}
  const g=a.g,rings=g.userData.rings||(g.userData.rings=[]),via=[];g.traverse(o=>{if(o.isMesh&&!rings.includes(o))via.push(o);});for(const m of via)if(m.parent)m.parent.remove(m);const pal=ogPal(v,r,null),k='x'+v;avMesh(B,pal,k,g);g.userData.vera=1;g.userData.vero={};
  const H=new THREE.Group(),I=new THREE.Group();H.position.set(0,-.27,0);H.rotation.x=Math.PI/2;I.rotation.x=-Math.PI/2;H.add(I);g.add(H);const m=avMesh(N,pal,k,I);rings.push(H);avFx(g,N.lgT||(N.lgT=avTutto(N)),I,w,0,0,true);return m;};
/* ---------- poteri delle esclusive ---------- */
const _heOg=hitEnemy;hitEnemy=function(e,base,dir,o){const h0=e&&!e.dead?e.hp:null,r=_heOg.apply(this,arguments),pk=G.weapon&&G.weapon.perk;
  if(h0!=null&&(r||e.hp<h0)&&!OG.busy&&(pk==='drago'||pk==='eclissi')&&ogEx(G.weapon)&&!G.pvp&&!MP.ghost&&e&&!(o&&(o.noCombo||o.env||o.card))&&G.scene==='tower'&&G.time!==OG.t){OG.t=G.time;if(++OG.n>=6){OG.n=0;try{pk==='drago'?ogDrago():ogEclissi(e);}catch(x){console.warn('potere',x);}}}return r;};
const ogColpo=(e,m,o)=>{OG.busy=true;try{hitEnemy(e,Math.max(1,weaponDamage()*m),e.x>=P.x?1:-1,Object.assign({noCombo:true,card:true,unblockable:true},o));}finally{OG.busy=false;}};
function ogDrago(){const f=P.face,x0=P.x,y=P.y+1.1,fatti=new Set();sfx('boom');shake(.16);
  for(let i=0;i<7;i++)later(.035*i,()=>{const x=x0+f*(.9+i*.75),w=.35+i*.13;for(let k=0;k<3;k++)burst(x,y+rand(-w,w)*.7,[0xff5a1a,0xff9a2e,0xffe08a][k],9,3+i*.4,f*5,.2);fxRing(x,y,0,0xff7a2e,w*1.5,.28,true);
    for(const e of foes())if(!fatti.has(e)&&Math.abs(e.x-x)<.75+e.w/2&&e.y<y+w+.6&&e.y+e.h>y-w-.8){fatti.add(e);ogColpo(e,.9,{kb:7,ky:4,hs:.35,effect:'fuoco'});}});}
function ogEclissi(b){const x=b.x,y=Math.max(1.2,Math.min(b.y+b.h*.6,4)),g=new THREE.Group(),n=new THREE.Mesh(new THREE.SphereGeometry(.62,28,18),new THREE.MeshBasicMaterial({color:0x07040f})),c=new THREE.Mesh(new THREE.SphereGeometry(.74,28,18),new THREE.MeshBasicMaterial({color:0xffdca0,side:THREE.BackSide,transparent:true,opacity:.95}));g.add(n);g.add(c);g.position.set(x,y,0);sfx('zap');
  fxAdd(g,.75,(m,k)=>{const s=k<.2?k/.2:k>.72?Math.max(.01,1-(k-.72)/.28):1+.06*Math.sin(G.time*26);m.scale.setScalar(s);if(Math.random()<.6)burst(x+rand(-1.6,1.6),y+rand(-1,1),Math.random()<.5?0xc9a0ff:0xffdca0,2,1,0);},true);
  fxRing(x,y,0,0xc9a0ff,2.6,.6,true);for(let i=0;i<8;i++)later(.05*i,()=>{for(const e of foes()){const d=x-e.x;if(e.type!=='boss'&&Math.abs(d)<4.2&&Math.abs(d)>.35){e.vx=Math.sign(d)*Math.min(9,Math.abs(d)*5);e.kbT=Math.max(e.kbT||0,.06);}}});
  later(.5,()=>{shake(.22);sfx('boom');fxRing(x,y,0,0xffdca0,3,.4,true);burst(x,y,0xc9a0ff,34,9,3);burst(x,y,0xfff0d0,16,7,2);for(const e of foes())if(Math.abs(e.x-x)<2.4+e.w/2)ogColpo(e,1.05,{kb:4,ky:8,hs:.5,effect:'gelo'});});}
/* ---------- modelli dei pezzi indossati ---------- */
const OGF=new Map();
function ogFregio(o){const t=ogT(o);if(!t)return avCarica('fregi');const n='fregio'+t.r+'_'+t.i;if(AV.dati.has(n))return Promise.resolve(true);let p=OGF.get(n);if(!p){p=scarica('eroi/'+n+'-'+EV.ver+'.bin').then(j=>{for(const k in j.r)AV.dati.set(k,j.r[k]);return true;}).catch(e=>{setTimeout(()=>OGF.delete(n),8000);console.warn('fregio non scaricato',n,e&&e.message);});OGF.set(n,p);}return p;}
function ogCarica(o){if(!EV.on||!o||!o.slot)return Promise.resolve();const a=[evCarica(ogFile(o))];if(o.slot==='elmo')a.push(ogFregio(o));return Promise.all(a);}
const ogPalG=(o,cls)=>{const P_=evPalG(Math.min(6,o.rarity|0),cls),t=ogT(o);if(t){Object.assign(P_,t.c);P_.k+='|'+t.k;}return P_;};
const OG_CORTI=new Set(['sole']);      // elmi bassi: i capelli si schiacciano lo stesso sotto la calotta
const _gbOg=gearBuild;gearBuild=function(R,cls,gear){
  if(R&&gear&&OG.th){const t=OG.T[OG.th];for(const k in gear)if(gear[k]&&!gear[k].mod&&(gear[k].rarity|0)===t.r)gear=Object.assign({},gear,{[k]:Object.assign({},gear[k],{mod:OG.th})});}
  if(!R||!R.vero||!gear||!OGS.some(k=>ogT(gear[k])))return _gbOg(R,cls,gear);
  for(const o of R.gearObjs||[])if(o.parent)o.parent.remove(o);R.gearObjs=[];evRasa(R,0);let rasa=0;
  for(const k of ['corazza','guanti','elmo']){const g=gear[k];if(!g)continue;const t=ogT(g),r=Math.min(6,g.rarity|0),pal=ogPalG(g,cls),rifai=d=>{if(d&&R.root.parent&&(R!==hero||G.gear&&G.gear[k]===g))gearBuild(R,cls,gear);};
    if(k==='elmo'&&evCoperta(R.evD)){const D=avPezzo(t?'fregio'+r+'_'+t.i:'fregio'+r+'_0');if(!D){ogFregio(g).then(rifai);continue;}
      const b=evFronte(R),H=new THREE.Group();H.userData.gear=1;H.position.set(0,b.y,(b.zf-b.zb)/2);H.scale.set((b.rx+.006)/.12,1.12,((b.zf+b.zb)/2+.006)/.12);R.head.add(H);avMesh(D,pal,pal.k,H,R.mats[0]);R.gearObjs.push(H);continue;}
    const n=ogFile(g),D=EV.dati.get(n);if(!D){evCarica(n).then(rifai);continue;}
    const grp=new THREE.Group();grp.userData.gear=1;evPelle(R,D,pal,pal.k,grp);R.model.add(grp);R.gearObjs.push(grp);if(k==='elmo'&&(t||r!==4&&r!==6))rasa|=1;if(k==='corazza')rasa|=2;}
  if(rasa)evRasa(R,rasa);};
// il pezzo da solo (casse, inventario): si usa il montaggio di prima, con le forme e i colori del tema al posto di quelli comuni
const _gmOg=gearModel;gearModel=function(g){const t=ogT(g);if(!t||!EV.on)return _gmOg(g);const D=EV.dati.get(ogFile(g));if(!D){ogCarica(g).then(ogRidisegna);return _gmOg(g);}
  const n=g.slot+t.r,prima=EV.dati.get(n),avp=AVP[t.r],salva=avp.slice();try{EV.dati.set(n,D);AVK.forEach((s,i)=>{if(t.c[s]!=null)avp[i]=t.c[s];});const k=D.col;D.col=D.colM||(D.colM=new Map());try{return _gmOg(Object.assign({},g));}finally{D.col=k;}}finally{AVP[t.r].splice(0,avp.length,...salva);if(prima)EV.dati.set(n,prima);else EV.dati.delete(n);}};
/* ---------- miniature: una per tema ---------- */
const _thOg=thumb;thumb=function(o){const t=o&&o.slot&&ogT(o);if(!t||!EV.on)return _thOg(o);const gk=gearKey(o),key=gk+'|'+t.k;if(OG.mini[key])return OG.mini[key];
  if(G.scene==='tower'&&(G.state==='play'||G.state==='enter')&&!G.safe){ogCarica(o);return '';}
  if(!EV.dati.has(ogFile(o))||o.slot==='elmo'&&!AV.dati.has('fregio'+t.r+'_'+t.i)){ogCarica(o).then(ogRidisegna);return '';}
  const tk='g'+o.slot+o.rarity,a=GTH[gk],b=TH.cache[tk];delete GTH[gk];delete TH.cache[tk];OG.th=t.k;let u='';try{u=_thOg(o);}finally{OG.th=null;if(a!=null)GTH[gk]=a;else delete GTH[gk];if(b!=null)TH.cache[tk]=b;else delete TH.cache[tk];}
  if(u)OG.mini[key]=u;return u;};
const _ppOg=picPigra;picPigra=function(o,ic,id){const t=o.slot&&ogT(o);if(!t)return _ppOg(o,ic,id);if(OG.mini[gearKey(o)+'|'+t.k])return itemPic(o,ic);if(!pigreQ.some(q=>q.id===id))pigreQ.push({id,o,ic});if(!pigreT)pigreT=setTimeout(pigreGo,40);return svg(ic);};
let ogRT=0;function ogRidisegna(){clearTimeout(ogRT);ogRT=setTimeout(()=>{try{if(G.state==='wardrobe')renderWardrobe();}catch(e){}},180);}
const _emOg=evMini;evMini=function(cls){for(const k in OG.mini)if(k.startsWith(cls.id+'|'))delete OG.mini[k];return _emOg(cls);};
// casse: si aspetta la forma giusta prima di mostrare il premio
const _csOg=crateShow;crateShow=function(cr,o){const a=arguments,m=this;if(o&&o.slot&&ogT(o)&&EV.on&&!EV.dati.has(ogFile(o))){Promise.race([ogCarica(o),new Promise(r=>setTimeout(r,3500))]).catch(()=>0).then(()=>_csOg.apply(m,a));return;}return _csOg.apply(m,a);};
/* ---------- fabbro e fusione ---------- */
// pezzi e armi dello stesso tipo e rarità si fondono anche se il modello è diverso (con 10 modelli, trovarne 5 uguali sarebbe troppo raro); le esclusive no
fuseGroup=function(sel){const o=sel.w||sel.g;if(ogEx(o))return [];if(sel.w)return INV.items.filter(it=>it.w&&it.w.type===o.type&&it.w.rarity===o.rarity&&!ogEx(it.w));return INV.items.filter(it=>it.g&&it.g.slot===o.slot&&it.g.rarity===o.rarity&&(it.g.set||'')===(o.set||''));};
// salendo di rarità il pezzo prende il tema corrispondente della rarità nuova
const _uiOg=upgradeItem;upgradeItem=function(o){if(ogEx(o))return;const t=ogT(o);_uiOg(o);if(o.slot){delete o.mod;const L=OGT[o.rarity];if(t&&L&&L[t.i-1]){const q=OG.T[L[t.i-1][0]];o.mod=q.k;o.name=q.n[OGS.indexOf(o.slot)]+(o.set?' '+SETS[o.set].n:'');}}};
const OGN_={elmo:'elmi',corazza:'corazze',guanti:'paia di guanti'};
const _rwOg=renderWardrobe;renderWardrobe=function(){_rwOg.apply(this,arguments);const it=itemById(wrSel),o=it&&(it.w||it.g);if(!o)return;const f=document.querySelector('#wrDetail .fuse');
  if(ogEx(o)){if(f)f.remove();const r=document.querySelector('#wrDetail .rr');if(r)r.insertAdjacentHTML('beforeend',' · <b class="og-ex">Esclusiva</b>');}
  else if(f&&!o.slot){const s=f.querySelector('span');if(s)s.textContent=s.textContent.replace('oggetti uguali','armi di questa rarità');}
  else if(f&&o.slot){const s=f.querySelector('span');if(s)s.textContent=s.textContent.replace('oggetti uguali',OGN_[o.slot]+' '+(o.set?'dello stesso set':'di questa rarità'));}};
{const st=document.createElement('style');st.textContent='.fz-no{display:block;font-size:.8em;color:#ff9a8a;margin-top:4px}.fz:disabled{opacity:.5;cursor:default}.og-ex{color:#ffe7a8;text-shadow:0 0 8px rgba(255,190,80,.7);letter-spacing:.04em}';document.head.appendChild(st);}
// voci nel pannello delle novità
{const u=newsBox.querySelector('ul');if(u)u.insertAdjacentHTML('afterbegin','<li><b>Il doppio dell\'equipaggiamento</b>: 105 pezzi nuovi, ora ogni rarità ha 10 elmi, 10 corazze e 10 paia di guanti. Ci sono il Taverniere, il Giullare, il Daimyo, la Medusa, il Faraone, Cerbero, l\'Albero del Mondo e tanti altri.</li><li><b>50 armi nuove</b>: 10 modelli per ogni tipo, dalla Flamberga alla Falce lunare.</li><li><b>La fusione ora costa frammenti</b>, sempre di più salendo di rarità. In cambio le armi si fondono anche se il modello è diverso: basta che siano dello stesso tipo e della stessa rarità.</li><li><b>Armi esclusive</b>: <b>Zannadrago</b> si trova solo tra le Mitiche, <b>Eclissi</b> solo tra le Divine.</li>');}
OPT.tpl.clear();
