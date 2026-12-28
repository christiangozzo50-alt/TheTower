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
// snodi in più dentro un pezzo scolpito (gomito dell'ala, ginocchio della zampa, anelli della coda): la pelle si piega dolcemente fra l'uno e l'altro.
// ogni voce è la linea che il pezzo segue: attacco, snodi, punta. sf: quanto è lunga la piega, in frazione dei due tratti vicini
const CV_SN={ala:{l:[[0,0,0],[.40,.22,0],[.80,.20,0],[1.18,0,0]],sf:.55},zampa:{l:[[0,0,0],[.44,.36,.1],[.85,-.55,.2]],sf:.30},zampaS:{l:[[0,0,0],[.40,.24,0],[.76,-.40,0]],sf:.30},
  coda:{l:[[0,0,0],[0,.45,-.32],[0,1.0,-.24],[0,1.36,.08],[0,1.2,.50]],sf:.6},codaL:{l:[[0,0,.2],[0,.02,-.25],[0,.02,-.55],[0,.08,-.82],[0,.16,-1.1]],sf:.7},codaG:{l:[[0,.34,-.05],[0,.20,-.38],[0,.16,-.68],[0,.40,-.92],[0,.78,-1.05]],sf:.6},
  tent:{l:[[0,.1,0],[.02,-.25,0],[.02,-.52,0],[.05,-.80,0],[.12,-1.05,0]],sf:.7},chela:{l:[[0,0,0],[.12,.02,.42],[.15,.04,1.0]],sf:.35},
  alaC:{l:[[0,0,0],[.40,.08,0],[1.04,0,0]],sf:.30},braccioB:{l:[[0,0,0],[0,-1.20,0],[0,-2.75,0]],sf:.26},gambaB:{l:[[0,0,0],[0,-.52,0],[0,-1.22,0]],sf:.26},braccioH:{l:[[0,0,0],[0,-1.02,0],[0,-2.35,0]],sf:.26},gambo:{l:[[0,0,0],[0,.42,0],[0,1.08,0]],sf:.95},fila:{l:[[0,0,0],[0,-.22,0],[0,-.65,0]],peso:(x,y)=>{const k=clamp((-.10-y)/.42,0,1);return [0,1,k*k*(3-2*k)];}},colloC:{l:[[0,-.12,-.12],[0,.20,.12],[0,.5,.32]],sf:1},colloL:{l:[[0,-.12,-.12],[.18,.12,.12],[.42,.3,.32]],sf:1}};
function cvSn(s,G_,tipo,figli){if(!G_||!s.cvPz)return G_;const D=CV_SN[tipo],P_=D.l,n=P_.length-1,pz=s.cvPz[s.cvPz.length-1],ossa=[],perni=[];let par=G_;
  for(let i=1;i<n;i++){const q=P_[i],a=new THREE.Group(),b=new THREE.Group();a.position.set(...q);b.position.set(-q[0],-q[1],-q[2]);par.add(a);a.add(b);perni.push(a);ossa.push(b);par=b;}
  if(!D.peso){const L=[0];for(let i=0;i<n;i++)L.push(L[i]+Math.hypot(P_[i+1][0]-P_[i][0],P_[i+1][1]-P_[i][1],P_[i+1][2]-P_[i][2]));
    D.peso=(x,y,z)=>{let bd=1e9,u=0;for(let i=0;i<n;i++){const A=P_[i],B=P_[i+1],dx=B[0]-A[0],dy=B[1]-A[1],dz=B[2]-A[2],l=dx*dx+dy*dy+dz*dz,k=clamp(((x-A[0])*dx+(y-A[1])*dy+(z-A[2])*dz)/l,0,1),d=(x-A[0]-dx*k)**2+(y-A[1]-dy*k)**2+(z-A[2]-dz*k)**2;if(d<bd){bd=d;u=L[i]+Math.sqrt(l)*k;}}
      for(let i=1;i<n;i++){const w=D.sf*.5*Math.min(L[i]-L[i-1],L[i+1]-L[i]);if(u<L[i]+w||i===n-1){const k=clamp((u-L[i]+w)/(2*w),0,1);return [i-1,i,k*k*(3-2*k)];}}return [0,0,0];};}
  pz.pie={ossa,peso:D.peso};const S_=s.snodi||(s.snodi={});(S_[tipo]||(S_[tipo]=[])).push(perni);G_.punta=par;return G_;}
// i piedi del folletto sono un pezzo solo col corpo: due ossa, una per piede
const CV_PIE=(x,y)=>{const k=clamp((.24-y)/.14,0,1);return Math.abs(x)<.03?[0,0,0]:[0,x<0?1:2,k*k*(3-2*k)];};
function cvPiedi(s,G_){if(!G_||!s.cvPz)return;const pz=s.cvPz[s.cvPz.length-1],ossa=[],perni=[];for(const x of [-.17,.17]){const a=new THREE.Group(),b=new THREE.Group();a.position.set(x,.22,0);b.position.set(-x,-.22,0);G_.add(a);a.add(b);perni.push(a);ossa.push(b);}pz.pie={ossa,peso:CV_PIE};(s.snodi||(s.snodi={})).piedi=perni;}
const cvAli=(m,s,k)=>(s.wings||[]).forEach((g,i)=>cvSn(s,m(g,'ala',{sx:i%2?1:-1,k}),'ala'));
const cvGambe=(m,s,t)=>s.legs.forEach((g,i)=>cvSn(s,m(g,'zampa'+(i>>1),{sx:i%2?1:-1}),t));
// l'orlo del manto dello spettro ondeggia da solo (nella scheda grafica, a costo zero)
const CV_T={value:0};
function cvOnda(mat){if(mat.userData.onda)return;mat.userData.onda=1;mat.onBeforeCompile=sh=>{sh.uniforms.uOnda=CV_T;sh.vertexShader='uniform float uOnda;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nfloat oK=clamp((1.45-position.y)/1.3,0.0,1.0);oK*=oK;transformed.x+=sin(uOnda*3.1+position.y*4.2+position.z*2.0)*.10*oK;transformed.z+=(sin(uOnda*2.3+position.y*3.4+position.x*3.0)*.12)*oK;');};mat.customProgramCacheKey=()=>'cvOnda';}
const CV_M={
  slime(m,s){m(s.blobG,'dentro');m(s.blobG,'occhi');},
  bat(m,s){m(s.body,'corpo');cvAli(m,s);},
  imp(m,s){cvPiedi(s,m(s.g,'corpo'));m(s.g,'lume',{mat:s.belly});cvLati(m,s.wings,'braccio');},
  wraith(m,s){const gh=s.ghostMats[0];gh.color.setHex(0xa4c4da);gh.emissive.setHex(0x2a5a80);gh.emissiveIntensity=.30;gh.userData.baseE=gh.emissive.clone();gh.userData.baseI=.30;gh.userData.op=.68;gh.opacity=.68;if(!s.boss)cvOnda(gh);m(s.g,'manto',{mat:gh});m(s.g,'dentro');cvLati(m,s.arms,'manica',{mat:gh});cvLati(m,s.arms,'mano');m(s.arms[0],'lanterna',{sx:-1});s.cvMat.transparent=true;s.cvMat.userData.op=1;s.ghostMats.push(s.cvMat);},
  spider(m,s){m(s.g,'corpo');cvGambe(m,s,'zampa');},
  fungus(m,s){m(s.g,'gambo');m(s.cap,'cappello');},
  gargoyle(m,s){m(s.g,'corpo');cvSn(s,m(s.tail||s.g,'coda'),'codaG');if(s.head)m(s.head,'testa');else s.testa=m(s.g,'testa',{p:[0,1.34,.08]});cvAli(m,s);},
  scorpion(m,s){m(s.g,'corpo');const c=cvSn(s,m(s.tail,'coda'),'coda'),a=m(s.tail,'aculeo');if(c&&a&&c.punta)c.punta.add(a);s.claws.forEach((g,i)=>cvSn(s,m(g,'chela',{sx:i%2?1:-1}),'chela'));cvGambe(m,s,'zampaS');},
  salamander(m,s){m(s.g,'corpo');{const c=cvSn(s,m(s.tail,'coda'),'codaL'),a=m(s.tail,'fiamma');if(c&&a&&c.punta)c.punta.add(a);}cvLati(m,s.legs,'zampa');if(s.heads)s.heads.forEach((h,i)=>{m(h,'testa');const j=h.children.find(c=>c.isGroup&&!c.userData.cv&&Math.abs(c.position.y+.08)<.01);m(j,'mascella');if(s.heads.length>1){const q=m(h.parent,i===1?'colloC':'colloL',{sx:i===0?-1:1});cvSn(s,q,i===1?'colloC':'colloL');if(q&&q.punta)(s.colli||(s.colli=[]))[i]={j:q.punta.parent,s:i===0?-1:1,h,h0:h.position.clone(),q:q.punta.parent.position.clone()};}});else{m(s.head,'testa');m(s.jaw,'mascella');}},
  eye(m,s){m(s.g,'corpo');m(s.iris,'iride');(s.tent||[]).forEach((g,i)=>cvSn(s,m(g,'tentacolo',{ry:-i/s.tent.length*TAU}),'tent'));}};
const CV_K={   // aggiunte dei guardiani
  slimeKing(m,s){const k=2.42;m(s.blobG,'dentro',{k});m(s.blobG,'occhi',{k});const c=s.blobG.children.find(g=>g.isGroup&&Math.abs(g.position.y-2.55)<.2)||s.blobG;s.corona=m(c,'corona',{k:2.3,p:c===s.blobG?[0,2.6,0]:[0,.05,0]});},
  batQueen(m,s){CV_M.bat(m,s);},
  fungusKing(m,s){cvSn(s,m(s.g,'gambo',{ky:1.09}),'gambo');const k=1.14;m(s.cap,'cappello',{k});cvSn(s,m(s.cap,'filamenti',{k}),'fila');},
  gargoyleLord(m,s){m(s.g,'corpo');cvSn(s,m(s.tail,'coda'),'codaG');m(s.head,'testa');cvAli(m,s,1.16);m(s.g,'cristalli');},
  scorpionKing(m,s){CV_M.scorpion(m,s);m(s.g,'corona',{p:[0,.63,.52]});},
  salamanderKing(m,s){CV_M.salamander(m,s);},
  eyeLord(m,s){const k=1.55;m(s.g,'corpo',{k});m(s.iris,'iride',{k});s.tent=[];for(let i=0;i<6;i++){const a=i/6*TAU,g=new THREE.Group();g.position.set(Math.cos(a)*.52,-.62,Math.sin(a)*.52);s.g.add(g);s.tent.push(g);cvSn(s,m(g,'tentacolo',{ry:-a,k:1.25}),'tent');}(s.rings||[]).forEach((g,i)=>m(g,'anello',{k:1.24+i*.22}));m(s.g,'corona',{p:[0,1.0,-.06],k:1.05});},
  dragon(m,s){m(s.g,'corpo');dragoSnodi(s,m(s.neck,'collo'),'collo');m(s.head,'testa');m(s.jaw,'mascella');s.tail.forEach((g,i)=>m(g,'coda'+i));s.legs.forEach((g,i)=>dragoSnodi(s,m(g,'zampa',{sx:i%2?1:-1}),'zampa'));
    // le ali del drago si aprono all'indietro, di taglio verso l'esterno: di profilo si vede tutta la membrana
    s.wings.forEach((g,i)=>{const sd=i%2?1:-1,q=m(g,'ala');if(!q)return;new THREE.Matrix4().makeBasis(new THREE.Vector3(0,0,-1),new THREE.Vector3(sd,0,0),new THREE.Vector3(0,1,0)).premultiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0,-sd*.30,-sd*.42))).decompose(q.position,q.quaternion,q.scale);dragoSnodi(s,q,'ala');});}};
const CV_COL={slimeKing:d=>({stoffa:d.color}),fungusKing:d=>({stoffa:0x432660,osso:0x6a5680,pelo:0x3a2c50,gemma:d.color,bianco:d.color,mt:{bianco:1}}),gargoyleLord:d=>({acciaio:0x2e283a,acciaio2:0x443c58,stoffa2:0x3a3250,scuro:0x18141f,gemma:d.color,osso:0xd8d0ff}),scorpionKing:d=>({stoffa:d.color,oro:0xd9b45a,cuoio:cvTono(d.color,.5)}),
  salamanderKing:d=>({stoffa:d.color,stoffa2:cvTono(d.color,.55),scuro:cvTono(d.color,.35)}),eyeLord:d=>({stoffa:cvTono(d.color,.62),stoffa2:cvTono(d.color,.40),gemma:d.color}),dragon:d=>({stoffa:d.color,stoffa3:cvTono(d.color,.66),scuro:cvTono(d.color,.38)}),batQueen:d=>({stoffa:d.color,pelo:cvTono(d.color,.35)})};
function cvGel(s,k){const D=avPezzo('melma.gel');if(!s.blob||!D)return new Set();for(const c of [...s.blob.children])s.blob.remove(c);s.blob.geometry=avTuttoC(D);s.blob.position.set(0,0,0);s.blob.scale.setScalar(k);const h=new THREE.Mesh(D.hg,OUT);s.blob.add(h);return new Set([s.blob]);}
const cvAvvolgi=(fn,n,monta,col,k)=>function(d){const s=fn.call(this,d);if(!EV.on)return s;if(!CV_PAL[n]){cvCarica(n);return s;}
  try{const c=col?col(d||{}):null,t=n==='melma'?cvGel(s,k||1):new Set();if(s.fire)s.body.traverse(o=>{if(o.isMesh&&o.material===s.fire)t.add(o);});return cvVesti(s,n,c,col?'g'+(d&&d.color):'base',t,m=>monta(m,s));}catch(e){console.warn('creatura',n,e);return s;}};
// i pipistrelli sono un po' più piccoli (anche la sagoma che si colpisce)
const CV_PIP=.87;{const b=BUILD.bat;BUILD.bat=function(){const s=b.apply(this,arguments);s.body.scale.setScalar(CV_PIP);return s;};TYPES.bat.w*=CV_PIP;TYPES.bat.h*=CV_PIP;}
for(const t in CV_F)if(BUILD[t])BUILD[t]=cvAvvolgi(BUILD[t],CV_F[t],CV_M[t]);
for(const a in CV_B)if(BOSSB[a])BOSSB[a]=cvAvvolgi(BOSSB[a],CV_B[a],CV_K[a],CV_COL[a],2.42);
if(EV.on){OPT.tpl.clear();FPOOL.m.clear();setTimeout(async()=>{for(const n of ['melma','pipistrello','ragno','folletto','fungo','spettro','gargoyle','scorpione','salamandra','occhio','drago'])await cvCarica(n);},2200);}
{const a=enemyParts,b=bossParts,c=bestModel;let mini=false;const f=s=>mini?s:cvAttacca(s);enemyParts=function(t){return f(a(t));};bossParts=function(d){return f(b(d));};bestModel=function(k){mini=true;try{return cvSepara(c(k));}finally{mini=false;}};}
