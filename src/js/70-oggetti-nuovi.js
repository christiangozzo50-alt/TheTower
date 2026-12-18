/* =========================================================
   OGGETTI NUOVI
   - Elmi, corazze e guanti: 5 modelli per ogni rarità (quello di prima più 4 temi nuovi, con lo stesso stile su tutti e tre i pezzi)
   - Armi: il quinto modello di ogni tipo e due armi esclusive, Zannadrago (solo Mitica) ed Eclissi (solo Divina), in versione adatta a ogni eroe
   Le forme sono modellate in Blender (modelli/oggetti) e stanno in eroi/: elmo<r>_<n>, fregio<r>_<n>, corazza<r>_<n>, guanti<r>_<n>, arminuove_<tipo>.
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
const OGX={5:{n:'Zannadrago',r:5,q:.12,fx:'fuoco',pk:'drago'},6:{n:'Eclissi',r:6,q:.15,fx:'gelo',pk:'eclissi'}};
PERKS.drago={name:'Soffio del drago',from:1e6,minR:99,desc:'ogni 6 colpi il drago soffia una fiammata che investe tutti i nemici davanti a te'};
PERKS.eclissi={name:'Buio totale',from:1e6,minR:99,desc:'ogni 6 colpi si apre un\'eclissi che attira i nemici e li travolge'};
const ogEx=w=>w&&!w.slot&&OGX[w.v]&&OGX[w.v].r===w.rarity?OGX[w.v]:null;
for(const t in OGW){if(!WMODELS[t])continue;WMODELS[t][4]=Object.assign({n:OGW[t][0]},OGW[t][1]);for(const v in OGX)WMODELS[t][v]={n:OGX[v].n,dmg:1.08};}
// colori delle due esclusive: non cambiano con la rarità né con la gemma
const OGP={5:{acciaio:0x5c2c34,acciaio2:0xa8321e,oro:0xe89a3a,cuoio:0x3a1a16,stoffa:0xb02818,capelli:0x3a2226,osso:0xf2dfba,gemma:0xff8a2e,scuro:0x180a0c},
  6:{acciaio:0xe6e2fa,acciaio2:0x6a5a9a,oro:0xffcf7a,stoffa:0x4a3a8a,stoffa2:0x3a2c6a,cuoio:0x2a2050,scuro:0x231a3c,gemma:0xc9a0ff}};
const ogPal=(v,r,ec)=>OGP[v]?Object.assign(avPal(r,null),OGP[v]):avPal(r,ec);
const OG_TIP={spada:[-1.46,.02],ascia:[-1.30,-.36],lancia:[-2.28,0],pugnali:[-.63,0],martello:[-1.28,0],falce:[-1.45,-.95],katana:[-1.55,.08],pugni:[-.22,0],arco:[.6,0]};
for(const tipo in OG_TIP){const W=WEAPONS[tipo],N=WNEW[tipo];for(const v of [4,5,6]){const d=W.length,rip=W[N[0]];N[v]=d;
  W.push({name:v===4?OGW[tipo][0]:OGX[v].n,desc:'',make(g,K){const r=Math.max(0,RARITY.indexOf(K.R)),T=v===4?AV.T[r]:3,D=EV.on&&avPezzo(tipo+v+'_'+T);if(!D){avCarica(tipo);return rip.make(g,K);}
    const ec=K.gem?K.gem.color.getHex():null;avMesh(D,ogPal(v,r,ec),v+'|'+r+'|'+ec,g);g.userData.vera=1;g.userData.vero={};g.userData.lama=D.lg;g.userData.tipZ=OG_TIP[tipo][1];return OG_TIP[tipo][0];}});}}
// le forme nuove arrivano insieme a quelle del tipo d'arma
const _avcOg=avCarica,OGC=new Map();avCarica=function(tipo){const p=_avcOg(tipo);if(!EV.on||!OGW[tipo])return p;let q=OGC.get(tipo);
  if(!q){q=scarica('eroi/arminuove_'+tipo+'-'+EV.ver+'.json').then(j=>{for(const k in j.r)AV.dati.set(k,j.r[k]);avArrivate(tipo);return true;}).catch(e=>{setTimeout(()=>OGC.delete(tipo),8000);console.warn('armi nuove non scaricate',tipo,e&&e.message);});OGC.set(tipo,q);}return Promise.all([p,q]);};
for(const t of [...AV.corso.keys()])if(OGW[t])avCarica(t);
const _mwOg=makeWeapon;makeWeapon=function(type,rarity,floor,v){if(!OGW[type])return _mwOg(type,rarity,floor,v);
  if(v==null){v=Math.floor(Math.random()*5);for(const x in OGX)if(OGX[x].r===rarity&&Math.random()<OGX[x].q)v=+x;}else if(OGX[v]&&OGX[v].r!==rarity)v=Math.floor(Math.random()*5);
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
function ogFregio(o){const t=ogT(o);if(!t)return avCarica('fregi');const n='fregio'+t.r+'_'+t.i;if(AV.dati.has(n))return Promise.resolve(true);let p=OGF.get(n);if(!p){p=scarica('eroi/'+n+'-'+EV.ver+'.json').then(j=>{for(const k in j.r)AV.dati.set(k,j.r[k]);return true;}).catch(e=>{setTimeout(()=>OGF.delete(n),8000);console.warn('fregio non scaricato',n,e&&e.message);});OGF.set(n,p);}return p;}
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
// 5 pezzi dello stesso tipo e rarità si fondono anche se il modello è diverso (con 5 modelli, trovarne 5 uguali sarebbe troppo raro)
const _fgOg=fuseGroup;fuseGroup=function(sel){const o=sel.w||sel.g;if(ogEx(o))return [];if(sel.w)return _fgOg(sel);return INV.items.filter(it=>it.g&&it.g.slot===o.slot&&it.g.rarity===o.rarity&&(it.g.set||'')===(o.set||''));};
// salendo di rarità il pezzo prende il tema corrispondente della rarità nuova
const _uiOg=upgradeItem;upgradeItem=function(o){if(ogEx(o))return;const t=ogT(o);_uiOg(o);if(o.slot){delete o.mod;const L=OGT[o.rarity];if(t&&L&&L[t.i-1]){const q=OG.T[L[t.i-1][0]];o.mod=q.k;o.name=q.n[OGS.indexOf(o.slot)]+(o.set?' '+SETS[o.set].n:'');}}};
const _rfOg=renderForge;renderForge=function(){_rfOg.apply(this,arguments);const it=fgSel&&itemById(fgSel);if(it&&ogEx(it.w)){const u=$('fgUp');if(u)u.outerHTML='<span class="note">Arma esclusiva: è già alla sua forma migliore.</span>';}
  const s=document.querySelector('#fgFuse .fg-fh small');if(s)s.textContent='5 armi uguali, o 5 pezzi dello stesso tipo e rarità, diventano 1 della rarità sopra';};
const OGN_={elmo:'elmi',corazza:'corazze',guanti:'paia di guanti'};
const _rwOg=renderWardrobe;renderWardrobe=function(){_rwOg.apply(this,arguments);const it=itemById(wrSel),o=it&&(it.w||it.g);if(!o)return;const f=document.querySelector('#wrDetail .fuse');
  if(ogEx(o)){if(f)f.remove();const r=document.querySelector('#wrDetail .rr');if(r)r.insertAdjacentHTML('beforeend',' · <b class="og-ex">Esclusiva</b>');}
  else if(f&&o.slot){const s=f.querySelector('span');if(s)s.textContent=s.textContent.replace('oggetti uguali',OGN_[o.slot]+' '+(o.set?'dello stesso set':'di questa rarità'));}};
{const st=document.createElement('style');st.textContent='.og-ex{color:#ffe7a8;text-shadow:0 0 8px rgba(255,190,80,.7);letter-spacing:.04em}';document.head.appendChild(st);}
// voci nel pannello delle novità
{const u=newsBox.querySelector('ul');if(u)u.insertAdjacentHTML('afterbegin','<li><b>84 pezzi di equipaggiamento nuovi</b>: ogni rarità ha 5 elmi, 5 corazze e 5 paia di guanti diversi, dal Brigante al Serafino.</li><li><b>Armi nuove</b>: un quinto modello per ogni tipo, e due esclusive. <b>Zannadrago</b> si trova solo tra le Mitiche, <b>Eclissi</b> solo tra le Divine.</li><li><b>Fusione più facile</b>: bastano 5 elmi, corazze o guanti della stessa rarità, anche se diversi fra loro.</li>');}
OPT.tpl.clear();
