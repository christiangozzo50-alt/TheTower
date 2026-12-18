/* =========================================================
   CREATURE VERE: melme, pipistrelli, ragni, funghi, gargoyle, scorpioni, salamandre, occhi, folletti, spettri e il drago.
   Il modello di prima resta come telaio (snodi, luci, tempi); le forme sono scolpite pezzo per pezzo, uno per snodo:
   eroi/c_<nome>-N.json. I guardiani usano gli stessi pezzi, con i loro colori e qualche aggiunta.
   ========================================================= */
const CV_F={slime:'melma',bat:'pipistrello',imp:'folletto',wraith:'spettro',spider:'ragno',fungus:'fungo',gargoyle:'gargoyle',scorpion:'scorpione',salamander:'salamandra',eye:'occhio'};
const CV_B={slimeKing:'melma',batQueen:'pipistrello',fungusKing:'fungo',gargoyleLord:'gargoyle',scorpionKing:'scorpione',salamanderKing:'salamandra',eyeLord:'occhio',dragon:'drago'};
const CV_PAL={},cvCorso=new Map();
function cvCarica(n){if(!EV.on)return Promise.resolve();let p=cvCorso.get(n);if(p)return p;p=scarica('eroi/c_'+n+'-'+EV.ver+'.json').then(j=>{CV_PAL[n]=j.c;for(const k in j.r)AV.dati.set(k,j.r[k]);
  for(const t in CV_F)if(CV_F[t]===n){OPT.tpl.delete(t);for(const q of FPOOL.m.get(t)||[])disposeObj(q.root);FPOOL.m.delete(t);}if(typeof BEST_IMG!=='undefined')for(const k in BEST_IMG)delete BEST_IMG[k];return true;}).catch(e=>{cvCorso.delete(n);console.warn('creatura non scaricata',n,e&&e.message);});cvCorso.set(n,p);return p;}
const cvTono=(c,k)=>new THREE.Color(c).multiplyScalar(k).getHex();
// s: telaio · n: nome · col: colori cambiati · f(m): monta i pezzi. m(gruppo,pezzo,{sx specchio,mat,p posizione,k scala,ry})
function cvVesti(s,n,col,key,tieni,f){const P_=Object.assign({mt:{acciaio:.35,acciaio2:.3,oro:.5}},CV_PAL[n],col||{});if(col&&col.mt)P_.mt=Object.assign({acciaio:.35,acciaio2:.3,oro:.5},col.mt);
  const via=[];s.body.traverse(o=>{if((o.isMesh||o.isPoints)&&!tieni.has(o)&&!(o.parent&&tieni.has(o.parent)))via.push(o);});for(const o of via)if(o.parent)o.parent.remove(o);
  const mat=bmMat();mat.emissive.setHex(0xaebfe0);mat.emissiveIntensity=.07;mat.userData.baseE=mat.emissive.clone();mat.userData.baseI=.07;s.mats.push(mat);s.cvMat=mat;
  const m=(g,pz,o)=>{o=o||{};const D=avPezzo(n+'.'+pz);if(!g||!D)return null;const G_=new THREE.Group();if(o.p)G_.position.set(...o.p);const k=o.k||1;G_.scale.set((o.sx<0?-1:1)*k,(o.ky||1)*k,k);if(o.ry)G_.rotation.y=o.ry;g.add(G_);
    if(o.mat){const q=new THREE.Mesh(avTuttoC(D),o.mat);q.castShadow=true;G_.add(q);if(o.orlo){const h=new THREE.Mesh(D.hg,OUT);G_.add(h);}return G_;}avMesh(D,P_,key,G_,mat);return G_;};
  f(m);s.root.userData.vero={};s.sculpt=1;return s;}
const avTuttoC=D=>D.lgT||(D.lgT=avTutto(D));
const cvLati=(m,L,pz,o)=>(L||[]).forEach((g,i)=>m(g,pz,Object.assign({sx:i%2?1:-1},o)));
const CV_M={
  slime(m,s){m(s.blobG,'dentro');m(s.blobG,'occhi');},
  bat(m,s){m(s.body,'corpo');cvLati(m,s.wings,'ala');},
  imp(m,s){m(s.g,'corpo');m(s.g,'lume',{mat:s.belly});cvLati(m,s.wings,'braccio');},
  wraith(m,s){const gh=s.ghostMats[0];gh.color.setHex(0xa4c4da);gh.emissive.setHex(0x2a5a80);gh.emissiveIntensity=.30;gh.userData.baseE=gh.emissive.clone();gh.userData.baseI=.30;gh.userData.op=.68;gh.opacity=.68;m(s.g,'manto',{mat:gh});m(s.g,'dentro');cvLati(m,s.arms,'manica',{mat:gh});cvLati(m,s.arms,'mano');m(s.arms[0],'lanterna',{sx:-1});s.cvMat.transparent=true;s.cvMat.userData.op=1;s.ghostMats.push(s.cvMat);},
  spider(m,s){m(s.g,'corpo');s.legs.forEach((g,i)=>m(g,'zampa'+(i>>1),{sx:i%2?1:-1}));},
  fungus(m,s){m(s.g,'gambo');m(s.cap,'cappello');},
  gargoyle(m,s){m(s.g,'corpo');m(s.tail||s.g,'coda');if(s.head)m(s.head,'testa');else m(s.g,'testa',{p:[0,1.34,.08]});cvLati(m,s.wings,'ala');},
  scorpion(m,s){m(s.g,'corpo');m(s.tail,'coda');m(s.tail,'aculeo');cvLati(m,s.claws,'chela');s.legs.forEach((g,i)=>m(g,'zampa'+(i>>1),{sx:i%2?1:-1}));},
  salamander(m,s){m(s.g,'corpo');m(s.tail,'coda');m(s.tail,'fiamma');cvLati(m,s.legs,'zampa');if(s.heads)s.heads.forEach((h,i)=>{m(h,'testa');const j=h.children.find(c=>c.isGroup&&!c.userData.cv&&Math.abs(c.position.y+.08)<.01);m(j,'mascella');if(s.heads.length>1)m(h.parent,i===1?'colloC':'colloL',{sx:i===0?-1:1});});else{m(s.head,'testa');m(s.jaw,'mascella');}},
  eye(m,s){m(s.g,'corpo');m(s.iris,'iride');(s.tent||[]).forEach((g,i)=>m(g,'tentacolo',{ry:-i/s.tent.length*TAU}));}};
const CV_K={   // aggiunte dei guardiani
  slimeKing(m,s){const k=2.42;m(s.blobG,'dentro',{k});m(s.blobG,'occhi',{k});const c=s.blobG.children.find(g=>g.isGroup&&Math.abs(g.position.y-2.55)<.2)||s.blobG;m(c,'corona',{k:2.3,p:c===s.blobG?[0,2.6,0]:[0,.05,0]});},
  batQueen(m,s){CV_M.bat(m,s);},
  fungusKing(m,s){m(s.g,'gambo',{ky:1.09});const k=1.14;m(s.cap,'cappello',{k});m(s.cap,'filamenti',{k});},
  gargoyleLord(m,s){m(s.g,'corpo');m(s.tail,'coda');m(s.head,'testa');cvLati(m,s.wings,'ala',{k:1.16});m(s.g,'cristalli');},
  scorpionKing(m,s){CV_M.scorpion(m,s);m(s.g,'corona',{p:[0,.63,.52]});},
  salamanderKing(m,s){CV_M.salamander(m,s);},
  eyeLord(m,s){const k=1.55;m(s.g,'corpo',{k});m(s.iris,'iride',{k});s.tent=[];for(let i=0;i<6;i++){const a=i/6*TAU,g=new THREE.Group();g.position.set(Math.cos(a)*.52,-.62,Math.sin(a)*.52);s.g.add(g);s.tent.push(g);m(g,'tentacolo',{ry:-a,k:1.25});}(s.rings||[]).forEach((g,i)=>m(g,'anello',{k:1.24+i*.22}));m(s.g,'corona',{p:[0,1.0,-.06],k:1.05});},
  dragon(m,s){m(s.g,'corpo');m(s.neck,'collo');m(s.head,'testa');m(s.jaw,'mascella');s.tail.forEach((g,i)=>m(g,'coda'+i));cvLati(m,s.legs,'zampa');
    // le ali del drago si aprono all'indietro, di taglio verso l'esterno: di profilo si vede tutta la membrana
    s.wings.forEach((g,i)=>{const sd=i%2?1:-1,q=m(g,'ala');if(!q)return;new THREE.Matrix4().makeBasis(new THREE.Vector3(0,0,-1),new THREE.Vector3(sd,0,0),new THREE.Vector3(0,1,0)).premultiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0,-sd*.30,-sd*.42))).decompose(q.position,q.quaternion,q.scale);});}};
const CV_COL={slimeKing:d=>({stoffa:d.color}),fungusKing:d=>({stoffa:0x432660,osso:0x6a5680,pelo:0x3a2c50,gemma:d.color,bianco:d.color,mt:{bianco:1}}),gargoyleLord:d=>({acciaio:0x2e283a,acciaio2:0x443c58,stoffa2:0x3a3250,scuro:0x18141f,gemma:d.color,osso:0xd8d0ff}),scorpionKing:d=>({stoffa:d.color,oro:0xd9b45a,cuoio:cvTono(d.color,.5)}),
  salamanderKing:d=>({stoffa:d.color,stoffa2:cvTono(d.color,.55),scuro:cvTono(d.color,.35)}),eyeLord:d=>({stoffa:cvTono(d.color,.62),stoffa2:cvTono(d.color,.40),gemma:d.color}),dragon:d=>({stoffa:d.color,stoffa3:cvTono(d.color,.66),scuro:cvTono(d.color,.38)}),batQueen:d=>({stoffa:d.color,pelo:cvTono(d.color,.35)})};
function cvGel(s,k){const D=avPezzo('melma.gel');if(!s.blob||!D)return new Set();for(const c of [...s.blob.children])s.blob.remove(c);s.blob.geometry=avTuttoC(D);s.blob.position.set(0,0,0);s.blob.scale.setScalar(k);const h=new THREE.Mesh(D.hg,OUT);s.blob.add(h);return new Set([s.blob]);}
const cvAvvolgi=(fn,n,monta,col,k)=>function(d){const s=fn.call(this,d);if(!EV.on)return s;if(!CV_PAL[n]){cvCarica(n);return s;}
  try{const c=col?col(d||{}):null,t=n==='melma'?cvGel(s,k||1):new Set();if(s.fire)s.body.traverse(o=>{if(o.isMesh&&o.material===s.fire)t.add(o);});return cvVesti(s,n,c,col?'g'+(d&&d.color):'base',t,m=>monta(m,s));}catch(e){console.warn('creatura',n,e);return s;}};
for(const t in CV_F)if(BUILD[t])BUILD[t]=cvAvvolgi(BUILD[t],CV_F[t],CV_M[t]);
for(const a in CV_B)if(BOSSB[a])BOSSB[a]=cvAvvolgi(BOSSB[a],CV_B[a],CV_K[a],CV_COL[a],2.42);
if(EV.on){OPT.tpl.clear();FPOOL.m.clear();setTimeout(async()=>{for(const n of ['melma','pipistrello','ragno','folletto','fungo','spettro','gargoyle','scorpione','salamandra','occhio','drago'])await cvCarica(n);},2200);}
