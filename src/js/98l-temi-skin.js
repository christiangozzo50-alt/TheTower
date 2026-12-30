/* =====================================================================
   TEMI DELLE SKIN DELLA BOTTEGA
   Ogni colore è un tema con pezzi propri, non solo una tinta: Gelo ha la corona di ghiaccio, Abisso i tentacoli, Avorio le ali…
   - Rara (Gelo, Smeraldo): testa e spalle · Epica (Cremisi, Brace, Viola reale): anche il petto
   - Leggendaria (Avorio, Abisso, Ombra e oro): anche il dorso. Tutte hanno le loro particelle.
   Ogni eroe usa la serie di pezzi che gli sta bene addosso (TEMA_SERIE): 1 guerrieri (corone ed elmi, spalle pesanti),
   2 agili (cerchi sulla fronte, spalle leggere), 3 maghi (un disco sospeso dietro la testa e due oggetti che galleggiano).
   Forme: modelli/oggetti/temi.py → eroi/c_temi2-4.bin (cuoci_temi.py). Niente cambia misure, danni o tempi.
   ===================================================================== */
const TEMA_SERIE={cavaliere:1,paladino:1,berserker:1,lanciere:1,assassino:2,arciere:2,samurai:2,monaco:2,mago:3,criomante:3,tempesta:3,druido:3,astromante:3,negromante:3};
// creste, corna e aureole da togliere per far posto ai pezzi nuovi (solo dove sotto c'è un elmo intero)
const TEMA_PIUMA={cavaliere:[0,1,2],lanciere:[0,1,2],paladino:[0,1],berserker:[0]};
// nomi e descrizioni delle serie 2 e 3; la 1 sta nella tavola qui sotto
const TEMA_N={
  gelo:[["Lupo delle nevi","Orecchie di ghiaccio e lame sulle spalle. Dove passa, nevica."],["Oracolo del gelo","Un grande fiocco di neve gira dietro la testa, cristalli sospesi ai lati."]],
  smeraldo:[["Spirito dei boschi","Un viticcio in fiore sulla fronte e un mantello di foglie sulle spalle."],["Custode del sottobosco","Una corona di rami fioriti alle spalle e funghi luminosi che galleggiano."]],
  rubino:[["Lama di sangue","Orecchie da pipistrello, mezzelune affilate sulle spalle e un rubino sul cuore."],["Luna di sangue","La luna rossa dietro la testa, coi pipistrelli e le candele sospese."]],
  brace:[["Danza del fuoco","Una criniera di fiamme all'indietro e il petto di lava."],["Sole nero","Un sole nero orlato di fuoco e due bracieri che lo seguono."]],
  reale:[["Principe d'alloro","Tiara con l'alloro d'oro, collo d'ermellino e spalline con la fascia."],["Astro reale","Un rosone d'oro e gemme alle spalle, due globi imperiali ai lati."]],
  avorio:[["Ala bianca","Cerchietto alato, spalle di piume e grandi ali bianche."],["Sfera celeste","Tre anelli celesti dietro la testa, libri alati e grandi ali bianche."]],
  abisso:[["Predatore degli abissi","Pinne, perle, una stella marina sulla spalla e tentacoli sulla schiena."],["Canto degli abissi","Una conchiglia a ventaglio alle spalle, meduse sospese e tentacoli."]],
  ombra:[["Artiglio d'ombra","Luna d'oro sulla fronte, artigli che stringono le spalle e cinque spade sospese."],["Occhio del vuoto","Un occhio d'oro veglia alle spalle, due maschere ai lati e un cerchio di spade."]]};
/* corpo: tavolozza del tema · via: parti dell'eroe da togliere (piuma: pennacchio, corna, cresta · mantello) · pol: particelle */
const TEMI={
  gelo:{n:"Re dell'inverno",d:'Corona e spalle di ghiaccio vivo. Dove passa, nevica.',via:['piuma'],pol:'neve',c:{acciaio:0xa9d3e6,acciaio2:0x6d9fbe,oro:0xe4f6ff,stoffa:0x2a6fa8,stoffa2:0x7cc4e4,stoffa3:0x1f5583,cuoio:0x24425c,cuoio2:0x3c6480,bianco:0xf2fbff,gemma:0x8fe6ff,capelli:0x2a6fa8,pelo:0x2a6fa8}},
  smeraldo:{n:'Signore del bosco',d:'Corna di cervo, foglie e bacche: il bosco lo segue ovunque.',via:['piuma'],pol:'foglie',c:{acciaio:0x5f7c4e,acciaio2:0x3f5838,oro:0xc79c50,stoffa:0x2c8a45,stoffa2:0x79bd52,stoffa3:0x1d5c34,cuoio:0x5c3d24,cuoio2:0x7a5534,gemma:0x9dff8a,capelli:0x2c8a45,pelo:0x3f5838}},
  rubino:{n:'Conte vermiglio',d:'Ali di pipistrello, colletto alto e un rubino sul cuore.',via:['piuma'],pol:'pipistrelli',c:{acciaio:0x43303c,acciaio2:0x64414e,oro:0xd8a050,stoffa:0xb01230,stoffa2:0x7a0c22,stoffa3:0x8e1028,cuoio:0x2a1a20,cuoio2:0x4a2a32,scuro:0x1c0f16,osso:0xe8dccb,gemma:0xff2a48,capelli:0xb01230,pelo:0x43303c}},
  brace:{n:'Signore del vulcano',d:'Corna di roccia e cresta di fuoco. Il petto è lava.',via:['piuma'],pol:'faville',c:{acciaio:0x51413d,acciaio2:0x33292a,oro:0xffa030,stoffa:0xd0441a,stoffa2:0x8e2a12,stoffa3:0x6e2010,cuoio:0x2c2020,cuoio2:0x5a3020,scuro:0x2b2120,gemma:0xff6a1a,capelli:0xd0441a,pelo:0x51413d}},
  reale:{n:'Sovrano',d:"Corona, ermellino e spalline d'oro: qui comanda lui.",via:['piuma'],pol:'stelline',c:{acciaio:0xcfc6e2,acciaio2:0xf0c860,oro:0xf0bc48,stoffa:0x6a32b8,stoffa2:0x4a2088,stoffa3:0xe0405a,cuoio:0x3a2450,cuoio2:0x5c3c74,bianco:0xf6f2ff,scuro:0x221a2c,gemma:0xc77dff,capelli:0x6a32b8,pelo:0x6a32b8}},
  avorio:{n:"Angelo d'avorio",d:'Grandi ali bianche, aureola a raggiera ed elmo alato.',via:['piuma','mantello'],pol:'piume',c:{acciaio:0xefe6d4,acciaio2:0xd2c4a8,oro:0xf0c45a,stoffa:0xf6f1e6,stoffa2:0xe2cfa2,stoffa3:0xd8b866,cuoio:0xb08a4e,cuoio2:0xc9a66a,lana:0xe6dccb,bianco:0xffffff,gemma:0xffe89a,capelli:0xf6f1e6,pelo:0xf6f1e6}},
  abisso:{n:'Re degli abissi',d:'Tentacoli sulla schiena, conchiglie e una lanterna da pesce abissale.',via:['piuma','mantello'],pol:'bolle',c:{acciaio:0x2f6270,acciaio2:0x1f4452,oro:0xc8b070,stoffa:0x147480,stoffa2:0x58c8bc,stoffa3:0xff7a68,cuoio:0x173844,cuoio2:0x28505c,osso:0xe6d3bd,gemma:0x6affea,capelli:0x147480,pelo:0x1f4452}},
  ombra:{n:'Re delle ombre',d:"Corona di spine d'oro, teschi cornuti e cinque spade sospese.",via:['piuma'],pol:'fumo',c:{acciaio:0x2f2b3a,acciaio2:0x1e1b28,oro:0xf2bc3e,stoffa:0x221d30,stoffa2:0x3a3350,stoffa3:0xb8862a,cuoio:0x17141e,cuoio2:0x2c2636,scuro:0x121018,osso:0xe8dcc0,gemma:0xffd84a,capelli:0x221d30,pelo:0x2f2b3a}}};
const temaDi=(cls,v)=>EV.on&&cls&&TEMA_SERIE[cls.id]&&TEMI[v]||null;
if(store.get('mpname','')&&CLASSES.some(c=>temaDi(c,varOf(c.id))))cvCarica('temi2');

/* ---------- parti dell'eroe che lasciano il posto ai pezzi nuovi: si ritirano dentro il corpo (una volta per modello) ---------- */
function temaForma(D,via){const k=via.join();const M=D.temi||(D.temi={});if(M[k])return M[k];const eco=!!EV_ELMI[D.nome],p=D.pos.slice(),q=D.hg.attributes.position.array.slice(),C=[0,1.83,-.01],r=[.122,.130,.142];
  for(let i=0;i<D.n;i++){let o=0,m=0;for(let j=0;j<4;j++){const b=D.si[i*4+j],w=D.A.sw.array[i*4+j];if(w>m){m=w;o=b;}}
    if(o===3&&via.includes('piuma')&&(!eco||D.slot[i]===2||D.slot[i]===3||D.slot[i]===9&&p[i*3+1]>1.90||D.slot[i]===11||D.slot[i]===16)&&(p[i*3+1]>(eco&&(D.slot[i]===11||D.slot[i]===16)?1.70:1.80)||p[i*3+2]<-.165))for(const w of [p,q]){const x=(w[i*3]-C[0])/r[0],y=(w[i*3+1]-C[1])/r[1],z=(w[i*3+2]-C[2])/r[2],l=Math.hypot(x,y,z);if(l>1.09){w[i*3]=C[0]+x/l*r[0]*.6;w[i*3+1]=C[1]+y/l*r[1]*.6;w[i*3+2]=C[2]+z/l*r[2]*.6;}}
    if(o>=14&&via.includes('mantello'))for(const w of [p,q]){w[i*3]=0;w[i*3+1]=1.40;w[i*3+2]=0;}}
  return M[k]={k,p:new THREE.BufferAttribute(p,3),h:new THREE.BufferAttribute(q,3)};}
function temaCopia(g,a){const n=new THREE.BufferGeometry();for(const k in g.attributes)n.setAttribute(k,g.attributes[k]);n.setAttribute('position',a);n.setIndex(g.index);n.drawRange=g.drawRange;n.boundingSphere=evLim.clone();Object.assign(n.userData,g.userData,{keep:true});return n;}

/* ---------- particelle: una sola maglia per eroe, legate al suo corpo ---------- */
const TEMA_POL={   // n quante · v salita · r raggio · g forma · s grandezza · a addizione · giro
  neve:{n:12,v:-.45,r:.55,f:'o',s:.022,c:0xe8fbff},foglie:{n:10,v:-.34,r:.55,f:'p',s:.040,c:0x8fdc5a,giro:.7},pipistrelli:{n:5,v:.30,r:.58,f:'b',s:.075,c:0x5a0c1c,giro:1.6},faville:{n:16,v:.95,r:.36,f:'o',s:.018,c:0xff9a2a},
  stelline:{n:9,v:.14,r:.55,f:'s',s:.040,c:0xffe08a,giro:.35},piume:{n:8,v:-.26,r:.60,f:'p',s:.050,c:0xffffff,giro:.4},bolle:{n:12,v:.42,r:.48,f:'c',s:.026,c:0xa8fff4},fumo:{n:12,v:.40,r:.34,f:'c',s:.070,c:0x1a1526}};
const TEMA_G={};function temaGeo(f){if(TEMA_G[f])return TEMA_G[f];let g;if(f==='o')g=new THREE.OctahedronGeometry(1,0);else if(f==='c')g=new THREE.IcosahedronGeometry(1,1);
  else{const s=new THREE.Shape(),P_=f==='p'?[[0,-1],[.34,-.2],[.20,.6],[0,1],[-.20,.6],[-.34,-.2]]:f==='s'?[[0,1],[.2,.2],[1,0],[.2,-.2],[0,-1],[-.2,-.2],[-1,0],[-.2,.2]]:[[0,-.35],[.30,-.05],[.55,-.35],[.75,-.05],[1.1,-.1],[.75,.45],[.18,.15],[.10,.38],[0,.24],[-.10,.38],[-.18,.15],[-.75,.45],[-1.1,-.1],[-.75,-.05],[-.55,-.35],[-.30,-.05]];P_.forEach((p,i)=>i?s.lineTo(p[0],p[1]):s.moveTo(p[0],p[1]));g=new THREE.ShapeGeometry(s);}
  g.userData.keep=true;return TEMA_G[f]=g;}
const temaM4=new THREE.Matrix4(),temaQ=new THREE.Quaternion(),temaE=new THREE.Euler(),temaV=new THREE.Vector3(),temaS=new THREE.Vector3();
function temaPolvere(R,tipo){const O=TEMA_POL[tipo],m=new THREE.MeshBasicMaterial({color:O.c,side:THREE.DoubleSide,transparent:true,opacity:tipo==='fumo'?.55:tipo==='bolle'?.6:.95,depthWrite:false}),q=new THREE.InstancedMesh(temaGeo(O.f),m,O.n);
  q.userData.skipOl=true;q.frustumCulled=false;q.castShadow=false;R.model.add(q);const H=1.95;
  const passo=(R_,t)=>{for(let i=0;i<O.n;i++){const f=((t*Math.abs(O.v)/H+i/O.n+i*.37)%1+1)%1,y=O.v<0?H*(1-f):H*f,a=i*2.4+t*(O.giro||.25)*(i%2?1:-.8),r=O.r*(.62+.38*Math.sin(i*5.1+t*.7)),k=Math.min(1,f*6,(1-f)*5)*O.s;
      let sx=k,sy=k;if(O.f==='b')sx=k*(.45+.55*Math.abs(Math.sin(t*13+i*2)));else if(O.f==='s'){const p=.45+.55*Math.abs(Math.sin(t*2.6+i*1.7));sx=sy=k*p;}else if(tipo==='fumo')sx=sy=k*(.5+f*.9);
      temaE.set(O.f==='p'?Math.sin(t*1.8+i)*.9:0,O.f==='p'?t*.9+i:0,O.f==='p'?Math.sin(t*2.2+i*2)*.8:O.f==='b'?Math.sin(t*3+i)*.25:0);temaM4.compose(temaV.set(Math.sin(a)*r,y,Math.cos(a)*r*.8+(tipo==='fumo'?-.12:0)),temaQ.setFromEuler(temaE),temaS.set(sx,sy,k));q.setMatrixAt(i,temaM4);}q.instanceMatrix.needsUpdate=true;};
  passo(R,1.7);R.tick.push(passo);return q;}

/* ---------- montaggio ---------- */
function temaMetti(R,v){const T=temaDi(R.cls,v);if(!T||R.tema===v)return;const D=R.evD,k='tema_'+v;let P_=D[k];if(!P_){P_=Object.assign({},D.pal);for(const s in T.c)if(P_[s]!=null)P_[s]=T.c[s];D[k]=P_;}
  R.pal=P_;const sk=SKINS[R.cls.id].indexOf(R.skin),via=T.via.filter(x=>x!=='piuma'||(TEMA_PIUMA[R.cls.id]||[]).includes(sk)),F=R.temaF=temaForma(D,via);const c0=evGeo(D,P_,k);let Q=D['g'+k];if(!Q||Q.c0!==c0)Q=D['g'+k]={c0,g:temaCopia(c0,F.p),h:temaCopia(D.hg,F.h)};R.pelle.geometry=Q.g;R.temaHg=Q.h;R.pelle.userData.hull.geometry=R.temaHg;
  if(!CV_PAL.temi2){cvCarica('temi2').then(()=>{if(CV_PAL.temi2&&R.tema!==v)try{temaPezzi(R,v,T);}catch(e){console.warn('tema',e);}if(CV_PAL.temi2)temaMini(R.cls);});return;}
  temaPezzi(R,v,T);}
let temaMT=0;function temaMini(cls){for(const T of [THUMB,GTH])for(const k in T)if(k.includes(cls.id))delete T[k];clearTimeout(temaMT);temaMT=setTimeout(()=>{try{if(G.state==='wardrobe')renderWardrobe();else if(G.state==='shop')renderShop();}catch(e){}},200);}
function temaPezzi(R,v,T){R.tema=v;R.temaP={};const pal=Object.assign({mt:{acciaio:.4,acciaio2:.35,oro:.55}},CV_PAL.temi2,T.c),kk='t_'+v;
  const m=(par,n,o)=>{const q=avPezzo('temi.'+v+'_'+n);if(!q)return null;o=o||{};const g=new THREE.Group();g.userData.tema=1;if(o.p)g.position.set(...o.p);if(o.r)g.rotation.set(...o.r);const k=o.k||1;if(o.k3)g.scale.set(...o.k3);else g.scale.set(k*(o.sx||1),k,k);par.add(g);avMesh(q,pal,kk,g,R.mats[0]);(R.temaP[n]||(R.temaP[n]=[])).push(g);return g;};
  const se=TEMA_SERIE[R.cls.id],sk=SKINS[R.cls.id].indexOf(R.skin);
  if(se===3){   // maghi: il disco dietro la testa e due oggetti sospesi
    const d=m(R.head,'t3',{p:[0,.17,-.31],k:1.02});if(d)R.temaP.t3=[d];const L=[1,-1].map(s=>{const g=evG(R.chest,s*.47,.13,-.02);m(g,'s3',{sx:s,k:1.12});return {g,s};});
    const gira=/gelo|smeraldo|brace|reale|avorio/.test(v);
    R.tick.push((R_,t)=>{if(d){d.rotation.z=gira?t*(v==='brace'?.45:.22):Math.sin(t*.9)*.05;d.position.y=.17+Math.sin(t*1.4)*.012;}for(const {g,s} of L){g.position.y=.13+Math.sin(t*1.9+s*1.3)*.045;g.rotation.set(Math.sin(t*1.3+s)*.06,v==='gelo'||v==='reale'?t*.8*s:Math.sin(t*.8+s)*.18,0);}});}
  else{let o=null;if(R.cls.id!=='cavaliere'){const b=evFronte(R),rm=se===2?.180:.178,ry=se===2?0:.10,kx=(b.rx+.010)/rm,kz=((b.zf+b.zb)/2+.010)/(rm*(se===2?1:1.06));o={p:[0,b.y-ry*Math.min(1.1,kx),(b.zf-b.zb)/2],k3:[kx,Math.max(.95,Math.min(1.25,(kx+kz)/2)),kz]};}
    m(R.head,se===2?'t2':'t',o);const S_=se===2?'s2':'s',ks=se===2?1.06:1;m(R.arms[1].sh,S_,{k:ks});m(R.arms[0].sh,S_,{sx:-1,k:ks});}
  m(R.chest,'c');
  if(v==='avorio'){const au=se===3?null:m(R.head,'a',{p:[0,.16,-.27]});const A=R.cls.id==='paladino'&&sk===2?[]:[1,-1].map(s=>{const g=evG(R.chest,s*.055,-.06,-.135);m(g,'d',{sx:s,k:.92});return {g,s};});
    R.tick.push((R_,t)=>{if(au)au.rotation.z=t*.25;const aria=R_===hero&&!P.onGround&&G.scene==='tower',b=Math.sin(t*(aria?9:1.7))*(aria?.32:.07);for(const {g,s} of A)g.rotation.set(0,s*(.42-b*.5),s*(b-.10));});}
  if(v==='abisso'){const A=[];for(const s of [1,-1])[[.30,.16,.86],[-.32,.02,.92],[-.95,-.14,.80]].forEach(([z,y,k],i)=>{const g=evG(R.chest,s*.05,-.10+y*.5,-.12);m(g,'d',{sx:s,k});A.push({g,s,z,i});});
    R.tick.push((R_,t)=>{for(const {g,s,z,i} of A)g.rotation.set(Math.sin(t*1.5+i*1.9)*.10,s*(.18+Math.sin(t*1.9+i*2.1+s)*.20),s*(z+Math.sin(t*1.3+i*1.4)*.13));});}
  if(v==='ombra'&&se===3){const g=evG(R.model,0,1.02,0),L=[];for(let i=0;i<5;i++){const q=evG(g,0,0,0);q.rotation.y=i/5*TAU;m(q,'d',{p:[0,-.30,.66],k:.72});L.push(q);}
    R.tick.push((R_,t)=>{g.rotation.y=t*.7;L.forEach((q,i)=>{q.position.y=Math.sin(t*1.6+i*1.3)*.05;});});}
  else if(v==='ombra'){const g=evG(R.chest,0,.10,-.27),L=[];for(let i=0;i<5;i++){const q=evG(g,0,0,-.01*Math.abs(i-2));m(q,'d',{p:[0,.20,0],k:.80,r:[0,Math.PI/2,0]});L.push(q);}
    R.tick.push((R_,t)=>{g.position.y=.06+Math.sin(t*1.8)*.025;L.forEach((q,i)=>{q.rotation.z=(i-2)*-.50+Math.sin(t*1.3+i)*.035;});});}
  for(const f of R.tick)try{f(R,0,0);}catch(e){}
  temaPolvere(R,T.pol);}
const _rcTema=recolor;recolor=function(root,v){const r=_rcTema(root,v),R=root&&root.userData&&root.userData.vero;if(R&&R.cls&&R.pelle&&R.arms)try{temaMetti(R,v);}catch(e){console.warn('tema',v,e);}return r;};
// la corazza trovata in scalata prende il posto del pezzo sul petto. Con l'elmo resta il pezzo del tema: il fregio non ci starebbe insieme, un elmo intero invece lo sostituisce
const _gbTema=gearBuild;gearBuild=function(R,cls,gear){const r=_gbTema.apply(this,arguments);if(!R||!R.temaP)return r;const cop=evCoperta(R.evD),el=!!(gear&&gear.elmo);
  for(const g of (R.temaP.t||[]).concat(R.temaP.t2||[]))g.visible=cop||!el;for(const g of R.temaP.c||[])g.visible=!(gear&&gear.corazza);if(cop&&el&&!R.temaP.t3)for(const o of R.gearObjs||[])if(o.parent===R.head)o.visible=false;return r;};
// ogni tema ha il suo nome, in bottega e nei regali; se il modello non è quello di partenza lo si scrive accanto
const temaK=k=>{const o=sParse(k);return TEMA_SERIE[o.cid]&&TEMI[o.v]||null;};
const temaTesto=k=>{const o=sParse(k),se=TEMA_SERIE[o.cid],T=TEMI[o.v];return se===1?[T.n,T.d]:TEMA_N[o.v][se-2];};
const temaNome=k=>{const o=sParse(k);return temaTesto(k)[0]+(o.sk?` (${SKINS[o.cid][o.sk].name})`:'');};
const _snTema=skinName;skinName=function(k){return temaK(k)?temaNome(k):_snTema(k);};
const _btTema=boTutto;boTutto=function(){const L=_btTema.apply(this,arguments);if(shTab==='skin'&&Array.isArray(L))for(const o of L){const k=typeof o.id==='string'&&o.id.startsWith('s:')&&o.id.slice(2),T=k&&temaK(k);if(!T)continue;const q=sParse(k),d=SKINS[q.cid][q.sk];o.n=temaTesto(k)[0];o.d=`${temaTesto(k)[1]} Sul modello <b>${d.name}</b>.`+(o.d||'').replace(d.desc,'');}return L;};
