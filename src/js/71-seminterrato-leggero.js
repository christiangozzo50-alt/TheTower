
/* =========================================================
   SEMINTERRATO LEGGERO
   La fucina è fatta di più di 700 pezzi, quasi tutti fermi: disegnarli uno a uno (più le ombre) era la scena più pesante del gioco.
   Qui i pezzi fermi dello stesso tipo si disegnano insieme, in pochi blocchi. Gli originali restano al loro posto, solo non disegnati:
   se un pezzo si muove, sparisce o ne arrivano di nuovi ce ne si accorge, i blocchi si rifanno e quel pezzo torna a disegnarsi da solo.
   Nell'armadio, al piedistallo e in bottega non cambia niente (lì si vede altro).
   #seminterrato-prima nell'indirizzo torna ai pezzi separati.
   ========================================================= */
const SEM={on:!/seminterrato-prima/.test(location.hash),g:new THREE.Group(),L:[],mob:new WeakSet(),firma:'',t:0,att:0,lv:0};
// un solo materiale per tutti i pezzi opachi: il colore e quanto è metallico stanno nei vertici. Stessa resa dei materiali singoli
const semM=toon(0xffffff,{vertexColors:true});semM.userData.keep=true;{const p=THREE.MeshToonMaterial.prototype.onBeforeCompile;semM.onBeforeCompile=function(s){p.call(this,s);s.fragmentShader=s.fragmentShader.replace('outgoingLight+=diffuseColor.rgb*uFill;','');};semM.customProgramCacheKey=()=>'sem';}
scene.add(SEM.g);SEM.g.matrixAutoUpdate=false;
// gli ingranaggi girano, ma tutti interi: denti, mozzo e fori sono un pezzo solo
if(SEM.on){RBL.on=true;try{for(const g of CFX.ingr)paintBatch(g,new Set(),semM);}finally{RBL.on=false;}}
// ciò che si muove da solo (SEM.mob) non fa parte dei blocchi: se compare o sparisce non c'è niente da rifare
function semFirma(){let n=0,v=0;(function w(o){if(SEM.mob.has(o))return;n++;if(!o.visible)return;v++;for(const c of o.children)w(c);})(cellarG);return n+'|'+v;}
function semVia(){if(!SEM.L.length)return;for(const o of SEM.L)o.o.layers.mask=o.k;SEM.L=[];for(const m of SEM.g.children)m.geometry.dispose();SEM.g.clear();}
const semM4=new THREE.Matrix4(),semC=new THREE.Color();
// unisce una lista di pezzi {o} in una forma sola; col: con i colori nei vertici
// (a tappe: tra una yield e l'altra il gioco può disegnare)
function* semUnisci(L,col){const P_=[];let n=0,ni=0;for(const o of L){const g=rbLite(o.geometry),I=g.index,tot=I?I.count:g.attributes.position.count,a=Math.min(tot,g.drawRange.start),c=Math.min(tot-a,g.drawRange.count);const M=new Map(),ix=new Uint32Array(c);for(let i=0;i<c;i++){const v=I?I.getX(a+i):a+i;let k=M.get(v);if(k==null)M.set(v,k=M.size);ix[i]=k;}
    P_.push({o,g,M,ix});n+=M.size;ni+=c;yield;}
  const pos=new Float32Array(n*3),nor=new Int8Array(n*4),cl=col?new Uint16Array(n*4):null,idx=n>65535?new Uint32Array(ni):new Uint16Array(ni),v=new THREE.Vector3(),nm=new THREE.Matrix3(),H=THREE.DataUtils.toHalfFloat;let b=0,q=0;
  for(const {o,g,M,ix} of P_){const p=g.attributes.position,N=g.attributes.normal,C=g.attributes.color,m=o.material,mw=o.matrixWorld,f=mw.determinant()<0;nm.getNormalMatrix(mw);let h0,h1,h2,h3;if(col&&!C){h0=H(m.color.r);h1=H(m.color.g);h2=H(m.color.b);h3=H(m.userData.mt||0);}
    for(const [w,k] of M){const i=b+k;v.fromBufferAttribute(p,w).applyMatrix4(mw);pos[i*3]=v.x;pos[i*3+1]=v.y;pos[i*3+2]=v.z;if(N){v.fromBufferAttribute(N,w).applyMatrix3(nm).normalize();nor[i*4]=Math.round(v.x*127);nor[i*4+1]=Math.round(v.y*127);nor[i*4+2]=Math.round(v.z*127);}
      if(col){if(C){const A=C.array;cl[i*4]=A[w*4];cl[i*4+1]=A[w*4+1];cl[i*4+2]=A[w*4+2];cl[i*4+3]=A[w*4+3];}else{cl[i*4]=h0;cl[i*4+1]=h1;cl[i*4+2]=h2;cl[i*4+3]=h3;}}}
    for(let i=0;i<ix.length;i+=3){idx[q++]=b+ix[i];idx[q++]=b+ix[i+(f?2:1)];idx[q++]=b+ix[i+(f?1:2)];}b+=M.size;yield;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,4,true));if(col)g.setAttribute('color',new THREE.Float16BufferAttribute(cl,4));g.setIndex(new THREE.BufferAttribute(idx,1));g.computeBoundingSphere();return g;}
const semLiv=()=>!LOD.vicino&&renderer.domElement.height/(2*Math.tan(camera.fov*Math.PI/360)*Math.max(1,camera.position.z-1))<=LOD.px?1:0;
// tutti i pezzi visibili che si possono unire
function semPezzi(f){const via=new Set();for(const w of wdDoors)via.add(w.g);for(const i of INTER)if(i.ring)via.add(i.ring);for(const g of GENTE)via.add(g.R.root);
  (function w(o){if(!o.visible||via.has(o)||SEM.mob.has(o))return;if(o.isMesh&&!o.isSkinnedMesh&&!o.isInstancedMesh&&o.layers.mask===1&&!Array.isArray(o.material)&&!o.renderOrder&&o.geometry.attributes.position)f(o);for(const c of o.children)w(c);})(cellarG);}
function semFai(){semVia();SEM.job=null;cellarG.updateMatrixWorld();const by=new Map();SEM.lv=semLiv();lodMetti(SEM.lv);
  semPezzi(o=>{const p=SEM.prima&&SEM.prima.get(o),e=o.matrixWorld.elements;if(p)for(let i=0;i<16;i++)if(Math.abs(p[i]-e[i])>1e-5){SEM.mob.add(o);return;}
    const m=o.material,vera=m===avMat()&&!!o.geometry.userData.n;if(m!==OUT&&!vera&&!plainM(m))return;const k=(m===OUT?'c':vera?'v':'s')+(m===OUT?'':(o.castShadow?1:0)+(o.receiveShadow?1:0))+'|'+Math.floor((e[12]+60)/14);let l=by.get(k);if(!l)by.set(k,l={m,vera,L:[]});l.L.push(o);});
  SEM.prima=null;SEM.job={g:semLavoro([...by.values()]),f:semFirma(),lv:SEM.lv};}
// il lavoro vero, poco per fotogramma: prima si faceva tutto in una volta e sul telefono il gioco si fermava per un attimo.
// Finché non è finito si vedono i pezzi originali, poi si scambia tutto insieme
function* semLavoro(gruppi){const F=[];
  for(const {m,vera,L} of gruppi){if(L.length<3)continue;const S_=L.map(o=>({o,k:o.layers.mask,e:o.matrixWorld.elements.slice(),m:o.material,g:o.geometry})),q=new THREE.Mesh(yield* semUnisci(L,m!==OUT),m===OUT?OUT:vera?avMat():semM);if(m!==OUT){q.castShadow=L[0].castShadow;q.receiveShadow=L[0].receiveShadow;}F.push([q,S_]);yield;}
  return F;}
const semFermo=x=>{const a=x.o.matrixWorld.elements,b=x.e;for(let i=0;i<16;i++)if(Math.abs(a[i]-b[i])>1e-4)return false;return true;};
function semPasso(){const J=SEM.job,t=performance.now();let r;RBL.on=J.lv===1;try{do r=J.g.next();while(!r.done&&performance.now()-t<2);}finally{RBL.on=false;}if(!r.done)return;
  SEM.job=null;let ok=semFirma()===J.f&&semLiv()===J.lv;for(const [,S_] of r.value)for(const x of S_){if(!semFermo(x)){SEM.mob.add(x.o);ok=false;}else if(x.o.material!==x.m||x.o.geometry!==x.g||x.o.layers.mask!==x.k)ok=false;}
  if(!ok){for(const [q] of r.value)q.geometry.dispose();SEM.att=0;return;}
  for(const [q,S_] of r.value){SEM.g.add(q);for(const x of S_){SEM.L.push(x);x.o.layers.mask=0;}}SEM.firma=semFirma();}
// a ogni fotogramma: i blocchi si vedono solo nel seminterrato; ogni tanto si controlla che sia ancora tutto fermo
function semTick(){const vis=SEM.on&&cellarG.visible;SEM.g.visible=vis;if(!vis||SALA.on)return;
  if(SEM.job)return semPasso();
  if(!SEM.L.length){const f=semFirma();if(f!==SEM.firma){SEM.firma=f;SEM.att=0;}if(++SEM.att===2){cellarG.updateMatrixWorld();SEM.prima=new Map();semPezzi(o=>SEM.prima.set(o,o.matrixWorld.elements.slice()));}else if(SEM.att>SEM.ritardo){semFai();SEM.ritardo=Math.min(240,SEM.ritardo*2);SEM.quiete=0;}return;}
  if(++SEM.quiete>1200){SEM.ritardo=20;SEM.quiete=0;}if(++SEM.t%6)return;let rifai=semFirma()!==SEM.firma||semLiv()!==SEM.lv;
  for(const x of SEM.L){const a=x.o.matrixWorld.elements,b=x.e;let d=false;for(let i=0;i<16&&!d;i++)d=Math.abs(a[i]-b[i])>1e-4;if(d)SEM.mob.add(x.o);if(d||x.o.material!==x.m||x.o.geometry!==x.g)rifai=true;}
  if(rifai){semVia();SEM.att=0;}}
SEM.ritardo=20;SEM.quiete=0;
const _ucSem=updCamera;updCamera=function(dt){_ucSem(dt);try{semTick();}catch(e){SEM.on=false;semVia();console.warn('seminterrato',e);}};
