/* =========================================================
   CREATURE VERE: melme, pipistrelli, ragni, funghi, gargoyle, scorpioni, salamandre, occhi, folletti, spettri e il drago.
   Il modello di prima resta come telaio (snodi, luci, tempi); le forme sono scolpite pezzo per pezzo, uno per snodo:
   eroi/c_<nome>-N.bin. I guardiani usano gli stessi pezzi, con i loro colori e qualche aggiunta.
   ========================================================= */
const CV_F={slime:'melma',bat:'pipistrello',imp:'folletto',wraith:'spettro',spider:'ragno',fungus:'fungo',gargoyle:'gargoyle',scorpion:'scorpione',salamander:'salamandra',eye:'occhio'};
const CV_B={slimeKing:'melma',batQueen:'pipistrello',fungusKing:'fungo',gargoyleLord:'gargoyle',scorpionKing:'scorpione',salamanderKing:'salamandra',eyeLord:'occhio',dragon:'drago'};
const CV_PAL={},cvCorso=new Map();
function cvCarica(n){if(!EV.on)return Promise.resolve();let p=cvCorso.get(n);if(p)return p;p=scarica('eroi/c_'+n+'-'+EV.ver+'.bin').then(j=>{CV_PAL[n]=j.c;for(const k in j.r)AV.dati.set(k,j.r[k]);
  for(const t in CV_F)if(CV_F[t]===n){OPT.tpl.delete(t);for(const q of FPOOL.m.get(t)||[])disposeObj(q.root);FPOOL.m.delete(t);}if(typeof BEST_IMG!=='undefined')for(const k in BEST_IMG)delete BEST_IMG[k];return true;}).catch(e=>{cvCorso.delete(n);console.warn('creatura non scaricata',n,e&&e.message);});cvCorso.set(n,p);return p;}
const cvTono=(c,k)=>new THREE.Color(c).multiplyScalar(k).getHex();
// s: telaio · n: nome · col: colori cambiati · f(m): monta i pezzi. m(gruppo,pezzo,{sx specchio,mat,p posizione,k scala,ry})
function cvVesti(s,n,col,key,tieni,f){const P_=Object.assign({mt:{acciaio:.35,acciaio2:.3,oro:.5}},CV_PAL[n],col||{});if(col&&col.mt)P_.mt=Object.assign({acciaio:.35,acciaio2:.3,oro:.5},col.mt);
  const via=[];s.body.traverse(o=>{if((o.isMesh||o.isPoints)&&!tieni.has(o)&&!(o.parent&&tieni.has(o.parent)))via.push(o);});for(const o of via)if(o.parent)o.parent.remove(o);
  const mat=bmMat();mat.emissive.setHex(0xaebfe0);mat.emissiveIntensity=.07;mat.userData.baseE=mat.emissive.clone();mat.userData.baseI=.07;s.mats.push(mat);s.cvMat=mat;
  const m=(g,pz,o)=>{o=o||{};const D=avPezzo(n+'.'+pz);if(!g||!D)return null;const G_=new THREE.Group();if(o.p)G_.position.set(...o.p);const k=o.k||1;G_.scale.set((o.sx<0?-1:1)*k,(o.ky||1)*k,k);if(o.ry)G_.rotation.y=o.ry;g.add(G_);
    if(o.mat){const q=new THREE.Mesh(avTuttoC(D),o.mat);q.castShadow=true;G_.add(q);if(o.orlo){const h=new THREE.Mesh(D.hg,OUT);G_.add(h);}return G_;}s.cvPz.push({g:G_,n:n+'.'+pz});return G_;};
  s.cvPz=[];s.cvPal=CVP.length;CVP.push([P_,n+'|'+key]);f(m);s.root.userData.vero={};s.sculpt=1;return s;}
/* ---------- un corpo solo ----------
   Un ragno è fatto di nove pezzi che si muovono, uno scorpione di tredici: disegnarli (e contornarli) uno a uno costa caro sul telefono.
   Qui i pezzi diventano una pelle sola e gli snodi le sue ossa: stessa forma e stessi movimenti con due disegni invece di 18 o 26. */
const CVP=[],CVG=new Map(),CV_I=new THREE.Matrix4(),cvB=new THREE.Box3(),cvQ=new THREE.Box3();
function cvUnisci(pz,gira,P_,k){let G_=CVG.get(k);if(G_)return G_;const L=pz.map(p=>avPezzo(p.n)),n=L.reduce((a,D)=>a+D.n,0),pos=new Float32Array(n*3),hp=new Float32Array(n*3),nor=new Int8Array(n*4),col=new Uint16Array(n*4),si=new Uint8Array(n*4),sw=new Uint8Array(n*4),R=[[],[],[],[],[]];let o=0;
  L.forEach((D,i)=>{pos.set(D.pos,o*3);hp.set(D.hg.attributes.position.array,o*3);nor.set(D.A.nor.array,o*4);col.set(mdColori(D,P_).array,o*4);const pie=pz[i].pie;for(let v=0;v<D.n;v++){if(pie){const [a,b,k]=pie.peso(D.pos[v*3],D.pos[v*3+1],D.pos[v*3+2]),q=Math.round(k*255);si[(o+v)*4]=a?pie.i+a-1:i;sw[(o+v)*4]=255-q;si[(o+v)*4+1]=b?pie.i+b-1:i;sw[(o+v)*4+1]=q;}else{si[(o+v)*4]=i;sw[(o+v)*4]=255;}}
    const M=D.drM.r,H=D.hg.drawRange.r,I=D.A.idx.array,f=gira[i],giu=(T,a,b)=>{for(let t=a;t<b;t+=3)T.push(I[t]+o,I[t+(f?2:1)]+o,I[t+(f?1:2)]+o);};   // pezzi specchiati: il verso dei triangoli si inverte
    giu(R[0],0,H[0][1]);giu(R[1],H[0][1],M[0][1]);const a=M[1][0],c=a+H[1][1],e=a+M[1][1];giu(R[2],a,c);giu(R[3],c,e);giu(R[4],M[2][0],M[2][0]+M[2][1]);o+=D.n;});
  const T=R.map(x=>x.length),tot=T.reduce((a,b)=>a+b,0),ix=n>65535?new Uint32Array(tot):new Uint16Array(tot);let q=0;for(const x of R){ix.set(x,q);q+=x.length;}
  const ni=T[0]+T[1],l1=T[2]+T[3],idx=new THREE.BufferAttribute(ix,1),g=new THREE.BufferGeometry(),h=new THREE.BufferGeometry(),A={skinIndex:new THREE.BufferAttribute(si,4),skinWeight:new THREE.BufferAttribute(sw,4,true)};
  g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,4,true));g.setAttribute('color',new THREE.Float16BufferAttribute(col,4));h.setAttribute('position',new THREE.BufferAttribute(hp,3));
  for(const u of [g,h]){for(const a in A)u.setAttribute(a,A[a]);u.setIndex(idx);u.userData.keep=true;}
  g.drawRange=lodLega([[0,ni],[ni,l1],[ni+l1,T[4]],[ni,l1]]);h.drawRange=lodLega([[0,T[0]],[ni,T[2]],[ni,0],[0,0]]);G_={g,h};CVG.set(k,G_);
  if(CVG.size>40){const [k0,v]=CVG.entries().next().value;CVG.delete(k0);lodSciogli(v.g.drawRange);lodSciogli(v.h.drawRange);}return G_;}
function cvAttacca(s){if(!s||!s.cvPz||s.cvOk||!s.cvPz.length)return s;s.cvOk=true;const R=s.root,pz=s.cvPz,[P_,k]=CVP[s.cvPal];const ossa=pz.map(p=>p.g);for(const p of pz)if(p.pie){p.pie.i=ossa.length;ossa.push(...p.pie.ossa);}R.updateMatrixWorld(true);const inv=R.matrixWorld.clone().invert(),M=new THREE.Matrix4(),gira=pz.map(p=>M.multiplyMatrices(inv,p.g.matrixWorld).determinant()<0),G_=cvUnisci(pz,gira,P_,k+'|'+pz.map((p,i)=>p.n+(gira[i]?'-':'')+(p.pie?'+':'')).join());
  cvB.makeEmpty();for(const p of pz){const D=avPezzo(p.n);if(!D.bb)D.bb=new THREE.Box3().setFromBufferAttribute(D.hg.attributes.position);cvB.union(cvQ.copy(D.bb).applyMatrix4(M.multiplyMatrices(inv,p.g.matrixWorld)));}const bb=cvB.clone(),sf=bb.getBoundingSphere(new THREE.Sphere());sf.radius*=1.5;
  const sk=new THREE.Skeleton(ossa,ossa.map(()=>CV_I));
  for(const [geo,mat] of [[G_.g,s.cvMat],[G_.h,OUT]]){const u=new THREE.BufferGeometry();for(const a in geo.attributes)u.setAttribute(a,geo.attributes[a]);u.setIndex(geo.index);u.drawRange=geo.drawRange;u.boundingSphere=sf;u.boundingBox=bb;u.userData.keep=u.userData.guscio=true;const q=new THREE.SkinnedMesh(u,mat);q.userData.skipOl=true;q.bind(sk,CV_I);if(mat!==OUT){q.castShadow=q.receiveShadow=true;q.userData.vera=1;}(s.cvPadre||R).add(q);}
  R.userData.evSk=sk;return s;}
// miniature del bestiario: i pezzi restano separati, così l'inquadratura è quella di sempre
function cvSepara(s){if(!s||!s.cvPz||s.cvOk)return s;s.cvOk=true;const [P_,k]=CVP[s.cvPal];for(const p of s.cvPz)avMesh(avPezzo(p.n),P_,k,p.g,s.cvMat);return s;}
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
  dragon(m,s){m(s.g,'corpo');dragoSnodi(s,m(s.neck,'collo'),'collo');m(s.head,'testa');m(s.jaw,'mascella');s.tail.forEach((g,i)=>m(g,'coda'+i));s.legs.forEach((g,i)=>dragoSnodi(s,m(g,'zampa',{sx:i%2?1:-1}),'zampa'));
    // le ali del drago si aprono all'indietro, di taglio verso l'esterno: di profilo si vede tutta la membrana
    s.wings.forEach((g,i)=>{const sd=i%2?1:-1,q=m(g,'ala');if(!q)return;new THREE.Matrix4().makeBasis(new THREE.Vector3(0,0,-1),new THREE.Vector3(sd,0,0),new THREE.Vector3(0,1,0)).premultiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0,-sd*.30,-sd*.42))).decompose(q.position,q.quaternion,q.scale);dragoSnodi(s,q,'ala');});}};
const CV_COL={slimeKing:d=>({stoffa:d.color}),fungusKing:d=>({stoffa:0x432660,osso:0x6a5680,pelo:0x3a2c50,gemma:d.color,bianco:d.color,mt:{bianco:1}}),gargoyleLord:d=>({acciaio:0x2e283a,acciaio2:0x443c58,stoffa2:0x3a3250,scuro:0x18141f,gemma:d.color,osso:0xd8d0ff}),scorpionKing:d=>({stoffa:d.color,oro:0xd9b45a,cuoio:cvTono(d.color,.5)}),
  salamanderKing:d=>({stoffa:d.color,stoffa2:cvTono(d.color,.55),scuro:cvTono(d.color,.35)}),eyeLord:d=>({stoffa:cvTono(d.color,.62),stoffa2:cvTono(d.color,.40),gemma:d.color}),dragon:d=>({stoffa:d.color,stoffa3:cvTono(d.color,.66),scuro:cvTono(d.color,.38)}),batQueen:d=>({stoffa:d.color,pelo:cvTono(d.color,.35)})};
function cvGel(s,k){const D=avPezzo('melma.gel');if(!s.blob||!D)return new Set();for(const c of [...s.blob.children])s.blob.remove(c);s.blob.geometry=avTuttoC(D);s.blob.position.set(0,0,0);s.blob.scale.setScalar(k);const h=new THREE.Mesh(D.hg,OUT);s.blob.add(h);return new Set([s.blob]);}
const cvAvvolgi=(fn,n,monta,col,k)=>function(d){const s=fn.call(this,d);if(!EV.on)return s;if(!CV_PAL[n]){cvCarica(n);return s;}
  try{const c=col?col(d||{}):null,t=n==='melma'?cvGel(s,k||1):new Set();if(s.fire)s.body.traverse(o=>{if(o.isMesh&&o.material===s.fire)t.add(o);});return cvVesti(s,n,c,col?'g'+(d&&d.color):'base',t,m=>monta(m,s));}catch(e){console.warn('creatura',n,e);return s;}};
for(const t in CV_F)if(BUILD[t])BUILD[t]=cvAvvolgi(BUILD[t],CV_F[t],CV_M[t]);
for(const a in CV_B)if(BOSSB[a])BOSSB[a]=cvAvvolgi(BOSSB[a],CV_B[a],CV_K[a],CV_COL[a],2.42);
if(EV.on){OPT.tpl.clear();FPOOL.m.clear();setTimeout(async()=>{for(const n of ['melma','pipistrello','ragno','folletto','fungo','spettro','gargoyle','scorpione','salamandra','occhio','drago'])await cvCarica(n);},2200);}
{const a=enemyParts,b=bossParts,c=bestModel;let mini=false;const f=s=>mini?s:cvAttacca(s);enemyParts=function(t){return f(a(t));};bossParts=function(d){return f(b(d));};bestModel=function(k){mini=true;try{return cvSepara(c(k));}finally{mini=false;}};}
