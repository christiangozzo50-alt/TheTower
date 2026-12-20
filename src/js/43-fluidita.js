/* =========================================================
   FLUIDITÀ: meno pezzi da disegnare, stesso aspetto
   Su telefono il limite è il numero di "disegni" per fotogramma. Qui:
   - l'eroe viene fuso come già succedeva per i nemici (prima era un pezzo per ogni bottone della corazza)
   - le scie della schivata non copiano più contorni e dettagli minuscoli
   - gli arredi fermi della stanza diventano pochi blocchi unici
   - i pezzetti troppo piccoli non proiettano ombra (a questa risoluzione non si vedrebbe)
   ========================================================= */
const FLU={on:!/senza-fusione/.test(location.hash)};

/* ---------- ombre solo per i pezzi che si vedono ---------- */
const _flV=new THREE.Vector3();
function shadowTrim(root,min){root.updateMatrixWorld(true);root.traverse(o=>{if(!o.isMesh||!o.castShadow||!o.geometry||!o.geometry.attributes.position)return;
  if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere();o.matrixWorld.decompose(_flV,new THREE.Quaternion(),partO.scale);
  if(o.geometry.boundingSphere.radius*Math.max(partO.scale.x,partO.scale.y,partO.scale.z)<min)o.castShadow=false;});}

/* ---------- eroe (tuo e degli altri giocatori) ---------- */
const _bhFlu=buildHero;
buildHero=function(cls){if(!FLU.on)return _bhFlu(cls);const q=G3Q;let R;G3Q=Math.min(q,0.62);try{R=_bhFlu(cls);}finally{G3Q=q;}
  try{optMerge(R.root,R);rigPaint(R.root,R);shadowTrim(R.root,0.11);}catch(e){console.warn('eroe non fuso',cls&&cls.id,e);}return R;};
const _gbFlu=gearBuild;
gearBuild=function(R,cls,gear){const q=G3Q;if(FLU.on)G3Q=Math.min(q,0.62);let r;try{r=_gbFlu(R,cls,gear);}finally{G3Q=q;}
  if(FLU.on)for(const g of R.gearObjs||[])try{optMerge(g,{});shadowTrim(g,0.11);}catch(e){console.warn('armatura non fusa',e);}return r;};

/* ---------- nemici: ombre dei soli pezzi grandi ---------- */
const _otFlu=optTemplate;optTemplate=function(t){const had=OPT.tpl.has(t),T=_otFlu(t);if(!had&&T&&FLU.on)try{rigPaint(T.root,T);shadowTrim(T.root,0.11);T.root.traverse(o=>{if(o.geometry)o.geometry.userData.keep=true;});}catch(e){}return T;};

/* ---------- scie: sagoma pulita dell'eroe, al massimo 6 alla volta ---------- */
spawnGhost=function(col){if(!hero||GH.length>=6)return;
  const m=new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:0.4,depthWrite:false,blending:THREE.AdditiveBlending}),g=new THREE.Group(),vis=o=>{for(let p=o;p&&p!==hero.root;p=p.parent)if(!p.visible)return false;return true;};
  hero.root.updateWorldMatrix(true,false);hero.model.updateMatrixWorld(true);
  hero.model.traverse(o=>{if(!o.isMesh||o.material===OUT||o.isPoints||!vis(o)||!o.geometry.attributes.position)return;
    if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere();if(o.geometry.boundingSphere.radius*o.matrixWorld.getMaxScaleOnAxis()<0.1)return;
    const c=new THREE.Mesh(o.geometry,m);c.matrixAutoUpdate=false;c.matrix.copy(o.matrixWorld);g.add(c);});
  scene.add(g);GH.push({g,m,t:0});};

/* ---------- arredi fermi del piano ---------- */
// stessi colori = stesso materiale; poi i materiali opachi semplici diventano uno solo, con il colore scritto nei vertici
const decorM=toon(0xffffff,{vertexColors:true});decorM.userData.keep=true;
function matSig(m){return [m.type,m.color?m.color.getHex():'',m.emissive?m.emissive.getHex():'',m.emissiveIntensity,m.side,m.transparent,m.opacity,m.blending,m.depthWrite,m.wireframe,m.fog,m.roughness,m.metalness].join('|');}
const plainM=m=>m.isMeshToonMaterial&&!m.transparent&&m.side===THREE.FrontSide&&!m.map&&!m.vertexColors&&(!m.emissive||m.emissive.getHex()===0||m.emissiveIntensity===0);
function paintBatch(root,keep,M,only){   // unisce i pezzi opachi figli diretti di root in una mesh sola per tipo di ombra
  const by={};for(const o of root.children)if(o.isMesh&&!keep.has(o)&&o.children.every(c=>c.isMesh&&c.material===OUT)&&!Array.isArray(o.material)&&plainM(o.material)&&(!only||only.has(o.material))&&!o.renderOrder&&o.visible)(by[(o.castShadow?1:0)+'|'+(o.receiveShadow?1:0)]||(by[(o.castShadow?1:0)+'|'+(o.receiveShadow?1:0)]=[])).push(o);
  const outs=[],gone=[];
  for(const k in by){const L=by[k];if(L.length<2)continue;for(const o of L)o.updateMatrix();
    const g=optBake(L.map(o=>({g:o.geometry,m:o.matrix})),null),n=g.attributes.position.count,c=new Float32Array(n*4);let i=0;
    for(const o of L){const C=o.material.color,mt=o.material.userData.mt||0;for(let v=rbLite(o.geometry).attributes.position.count;v>0;v--){c[i++]=C.r;c[i++]=C.g;c[i++]=C.b;c[i++]=mt;}
      for(const u of o.children){u.updateMatrix();outs.push({g:u.geometry,m:new THREE.Matrix4().multiplyMatrices(o.matrix,u.matrix)});}gone.push(o);}
    g.setAttribute('color',new THREE.BufferAttribute(c,4));const m=new THREE.Mesh(g,M||decorM);m.castShadow=L[0].castShadow;m.receiveShadow=L[0].receiveShadow;root.add(m);}
  if(outs.length)root.add(new THREE.Mesh(optBake(outs,OUT),OUT));
  for(const o of gone){root.remove(o);o.geometry.dispose();if(!M&&!o.material.userData.keep)o.material.dispose();}}
// personaggi: un materiale "dipinto" per ciascuno, dentro R.mats, così lampeggia ancora quando viene colpito
function rigPaint(root,R){const keep=optRefs(root,R),only=new Set(R.mats||[]),nodes=[];if(!only.size)return;const M=toon(0xffffff,{vertexColors:true});root.traverse(o=>{if(!o.isMesh&&o.children.length>1)nodes.push(o);});for(const n of nodes)paintBatch(n,keep,M,only);
  let used=false;root.traverse(o=>{if(o.material===M)used=true;});if(used)R.mats.push(M);}
function floorBatch(){if(!FLU.on||!levelGroup.children.length)return;
  const whole=new Set(),all=r=>{if(r)r.traverse(o=>whole.add(o));};
  for(const h of G.haz||[])all(h.g);if(merchant)all(merchant.g);if(G.cage)all(G.cage.g);if(G.entry)all(G.entry.hinge);for(const c of G.chests||[])all(c.g||c.m);
  const anim=new Set();for(const p of G.props||[]){if(p.pulseM)anim.add(p.pulseM);if(p.o&&p.o.isMesh)anim.add(p.o.material);}
  const first=new Map();levelGroup.traverse(o=>{if(!o.isMesh||whole.has(o)||Array.isArray(o.material)||o.material.userData.keep||o.material.map||anim.has(o.material)||!(o.material.isMeshToonMaterial||o.material.isMeshStandardMaterial||o.material.isMeshBasicMaterial))return;
    const k=matSig(o.material),f=first.get(k);if(f)o.material=f;else first.set(k,o.material);});
  const parts={a:[...whole],p:(G.props||[]).map(p=>p.o),b:(G.barrels||[]).map(b=>b.g)};
  optMerge(levelGroup,parts);paintBatch(levelGroup,new Set([...whole,...parts.p]));
  for(const b of G.barrels||[])paintBatch(b.g,new Set());}
const _sfFlu=startFloor;startFloor=function(f){const r=_sfFlu.apply(this,arguments);try{RBL.on=true;if(G.scene==='tower'&&!G.pvp&&!G.tutorial)floorBatch();}catch(e){console.warn('arredi non fusi',e);}finally{RBL.on=false;}try{formePulisci();}catch(e){console.warn('pulizia forme',e);}return r;};
// nell'orda il piano non cambia mai: si pulisce a ogni ondata
const _hwFlu=hordeNextWave;hordeNextWave=function(){const r=_hwFlu.apply(this,arguments);try{formePulisci();}catch(e){}return r;};

/* ---------- la torre vera e propria (muri, scale, cancello): si fonde una volta sola ---------- */
// finestre, fiaccole, travi e soffitto stanno in un gruppo a parte: nel santuario si tolgono tutti insieme
const stanzaG=new THREE.Group(),fiaccoleG=new THREE.Group(),traviG=new THREE.Group();towerG.add(stanzaG);stanzaG.add(fiaccoleG,traviG);for(const o of [...towerG.children]){if(!o.isMesh)continue;const p=o.position,m=o.material;if(winMats.includes(m)||m&&m.map===numTex||m===beamMat||m===stoneMat&&Math.abs(p.y-4.9)<.01&&p.z<-2.9||p.y>=CEIL&&p.x===0||towerTorches.some(t=>t.flame!==o&&Math.abs(p.x-t.flame.position.x)<.05&&Math.abs(p.y-t.flame.position.y)<.62&&p.z<-2.8))(m===beamMat?traviG:towerTorches.some(t=>Math.abs(p.x-t.flame.position.x)<.05&&p.y<6&&p.z<-2.8)&&m!==stoneMat?fiaccoleG:stanzaG).add(o);}
if(FLU.on)try{optMerge(towerG,{a:[bars,lock,stanzaG,fiaccoleG,traviG],t:towerTorches.map(t=>t.flame),w:torches.map(t=>t.flame)});}catch(e){console.warn('torre non fusa',e);}
// l'eroe creato all'avvio nasce prima di questo file: si rifà con il modello leggero
if(hero&&FLU.on)setHero(G.cls);

/* ---------- nemici con parti animate proprie (cavalieri, sciamani…): niente scatto quando compaiono ----------
   Il loro modello non si può copiare, quindi va costruito ogni volta. Si preparano in anticipo, uno ogni pochi
   fotogrammi, mentre entri nel piano: quando serve è già pronto. */
const FPOOL={m:new Map(),want:[],f:0};
const _epFlu=enemyParts;
function partsFresh(type){const p=_epFlu(type);if(FLU.on&&!OPT.tpl.get(type))try{rigPaint(p.root,p);shadowTrim(p.root,0.11);}catch(e){}return p;}
enemyParts=function(type){const l=FPOOL.m.get(type);if(l&&l.length)return l.pop();return partsFresh(type);};
function poolClear(){for(const l of FPOOL.m.values())for(const p of l)disposeObj(p.root);FPOOL.m.clear();FPOOL.want=[];}
const _sfPool=startFloor;startFloor=function(f){poolClear();const r=_sfPool.apply(this,arguments);
  try{if(FLU.on&&G.scene==='tower'&&!G.pvp)FPOOL.want=(G.queue||[]).filter(t=>t!=='boss'&&BUILD[t]&&OPT.tpl.get(t)===null).slice(0,14);}catch(e){}return r;};
const _ecPool=enterCellar;enterCellar=function(){poolClear();return _ecPool.apply(this,arguments);};
const _ppPool=pollPad;pollPad=function(){_ppPool();if(!FPOOL.want.length||++FPOOL.f%(G.state==='enter'?2:9))return;
  const t=FPOOL.want.shift();try{const l=FPOOL.m.get(t)||[];l.push(partsFresh(t));FPOOL.m.set(t,l);}catch(e){}};
decInit();
