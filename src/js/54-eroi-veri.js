/* =========================================================
   EROI VERI
   Gli eroi non sono più montati a pezzi: ognuno è una figura scolpita tutta intera (anatomia, vestiti, armatura, capelli, viso)
   con una pelle sola che segue le ossa, quindi gomiti, spalle e ginocchia si piegano senza giunture a palla.
   Le forme stanno in eroi/<eroe><skin>-N.json e si scaricano solo quando servono; finché non arrivano si vede il modello di prima.
   Lo scheletro è lo stesso, quindi pose, colpi e animazioni restano quelli. Si generano con modelli/eroi (vedi README).
   #eroi-prima nell'indirizzo riporta i modelli di prima.
   ========================================================= */
const EV={on:!/eroi-prima/.test(location.hash),ver:3,dati:new Map(),corso:new Map(),no:new Set(),H:.225,S:.76,A:.60};
const EVS=['pelle','capelli','stoffa','stoffa2','stoffa3','cuoio','cuoio2','acciaio','acciaio2','oro','scuro','bianco','iride','bocca','pelo','gemma','lana','osso'];
const EVM={acciaio:.55,acciaio2:.45,oro:.55,gemma:1,bianco:0};
const evNome=(id,sk)=>id+(sk||0);
function evLeggi(j){const s=atob(j.m),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);const b=u.buffer,h=new Uint32Array(b,0,4),n=h[0],ni=h[1];let o=16;const q=new Int16Array(b,o,n*3);o+=n*6;const nr=new Int8Array(b,o,n*3);o+=n*3;
  const slot=new Uint8Array(b,o,n);o+=n;const sh=new Uint8Array(b,o,n);o+=n;const bi=new Uint8Array(b,o,n*3);o+=n*3;const bw=new Uint8Array(b,o,n*3);o+=n*3;o+=(4-o%4)%4;const idx=h[3]?new Uint32Array(b,o,ni):new Uint16Array(b,o,ni);
  const pos=new Float32Array(n*3),nor=new Float32Array(n*3),si=new Uint16Array(n*4),sw=new Float32Array(n*4);for(let i=0;i<n;i++)for(let k=0;k<3;k++){pos[i*3+k]=q[i*3+k]/12000;nor[i*3+k]=nr[i*3+k]/127;si[i*4+k]=bi[i*3+k];sw[i*4+k]=bw[i*3+k]/255;}
  const A={pos:new THREE.BufferAttribute(pos,3),nor:new THREE.BufferAttribute(nor,3),si:new THREE.BufferAttribute(si,4),sw:new THREE.BufferAttribute(sw,4),idx:new THREE.BufferAttribute(idx,1)};
  // contorno: la stessa figura gonfiata di poco lungo le normali
  const hp=new Float32Array(n*3),t=j.t||.0095;for(let i=0;i<n;i++){const testa=si[i*4]===3?.72:1;for(let k=0;k<3;k++)hp[i*3+k]=pos[i*3+k]+nor[i*3+k]*t*testa;}
  const hg=new THREE.BufferGeometry();hg.setAttribute('position',new THREE.BufferAttribute(hp,3));hg.setAttribute('normal',A.nor);hg.setAttribute('skinIndex',A.si);hg.setAttribute('skinWeight',A.sw);hg.setIndex(new THREE.BufferAttribute(idx.slice(0,h[2]),1));hg.userData.keep=true;
  return {n,slot,sh,A,hg,pal:j.c||{},col:new Map(),pos,si};}
// colori: tavolozza × ombre; una copia per ogni colore del negozio, condivisa da tutti
function evGeo(D,pal,k){let g=D.col.get(k);if(g)return g;const c=new Float32Array(D.n*4),C=EVS.map(s=>new THREE.Color(pal[s]==null?0xff00ff:pal[s])),M_=EVS.map(s=>pal.mt&&pal.mt[s]!=null?pal.mt[s]:EVM[s]||0);
  for(let i=0;i<D.n;i++){const s=D.slot[i],m=M_[s],q=m===1?1:D.sh[i]/200;c[i*4]=C[s].r*q;c[i*4+1]=C[s].g*q;c[i*4+2]=C[s].b*q;c[i*4+3]=m;}
  g=new THREE.BufferGeometry();const A=D.A;g.setAttribute('position',A.pos);g.setAttribute('normal',A.nor);g.setAttribute('skinIndex',A.si);g.setAttribute('skinWeight',A.sw);g.setAttribute('color',new THREE.BufferAttribute(c,4));g.setIndex(A.idx);g.userData.keep=true;
  if(D.col.size>12)D.col.clear();D.col.set(k,g);return g;}
/* Scaricamento dei modelli: pochi alla volta, e se la rete inciampa si riprova da soli (sul telefono succede spesso).
   Solo un file che non esiste proprio (404) non si riprova. */
const SCA={coda:[],n:0,max:isTouch?3:5};
function scarica(u){return new Promise((ok,no)=>{const prova=k=>{SCA.coda.push(()=>{SCA.n++;const fine=()=>{SCA.n--;scaAvanti();},ac=typeof AbortController==='function'?new AbortController():null,tm=setTimeout(()=>{if(ac)ac.abort();},45000);
    fetch(u,ac?{signal:ac.signal}:undefined).then(r=>{if(!r.ok){const e=new Error(r.status);e.no=r.status===404;throw e;}return r.json();}).then(j=>{clearTimeout(tm);fine();ok(j);},e=>{clearTimeout(tm);fine();if(e&&e.no||k>=9)return no(e);setTimeout(()=>prova(k+1),Math.min(15000,700*Math.pow(1.8,k)));});});scaAvanti();};prova(0);});}
function scaAvanti(){while(SCA.n<SCA.max&&SCA.coda.length)SCA.coda.shift()();}
function evCarica(nome){if(!EV.on||EV.dati.has(nome)||EV.no.has(nome))return Promise.resolve(EV.dati.get(nome));let p=EV.corso.get(nome);if(p)return p;
  p=scarica('eroi/'+nome+'-'+EV.ver+'.json').then(j=>{const D=evLeggi(j);D.nome=nome;EV.dati.set(nome,D);return D;}).catch(e=>{EV.no.add(nome);setTimeout(()=>EV.no.delete(nome),6000);console.warn('eroe non scaricato',nome,e&&e.message);}).finally(()=>EV.corso.delete(nome));
  EV.corso.set(nome,p);return p;}
/* ---------- scheletro ---------- */
const evG=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g;};
function evOssa(o){const R={root:new THREE.Group(),spin:new THREE.Group(),model:new THREE.Group(),mats:[],flows:[],tick:[],legs:[],arms:[],hands:[],boots:[],eyes:[],bm:[],B:1,vero:true};R.root.userData.vero=R;
  R.root.add(R.spin);R.spin.position.y=1;R.spin.add(R.model);R.model.position.y=-1;R.K=kitFor(R);R.mats.length=0;R.pelvis=evG(R.model,0,.95,0);
  for(const s of [-1,1]){const hip=evG(R.pelvis,s*.098,0,0),knee=evG(hip,0,-.48,0),foot=evG(knee,0,-.43,0);R.legs.push({hip,knee,foot});}
  R.torso=evG(R.pelvis,0,0,0);R.chest=evG(R.torso,0,.6,0);R.head=evG(R.chest,0,EV.H,0);R.head.scale.setScalar(EV.S);R.face=evG(R.head,0,0,0);
  for(const s of [-1,1]){const sh=evG(R.chest,s*.2,-.045,-.005),el=evG(sh,0,-.34,0),wr=evG(el,0,-.32,0);R.arms.push({sh,el,wr});}
  R.cape=evG(R.chest,0,.07,-.118);const segs=[];let p=R.cape;for(let i=0;i<3;i++){p=evG(p,0,i?-.32:0,0);p.rotation.x=i?.06:.02;segs.push(p);}R.flows.push({segs,base:.02,amp:.9});
  const [A,B]=R.arms,[a,b]=R.legs;R.ossa=[R.pelvis,R.torso,R.chest,R.head,A.sh,A.el,B.sh,B.el,a.hip,a.knee,a.foot,b.hip,b.knee,b.foot,...segs];
  const m=c=>{const q=toon(c==null||c==='skin'?(o.skin||0xe2b08c):c);q.userData.mt=0;return q;};R.skinM=m(o.skin);R.shirtM=o.shirt==='skin'?R.skinM:m(o.shirt);R.hairM=m(o.hair||0x3a2a1e);R.pantsM=m(o.pants);R.bootM=m(o.boot);R.gloveM=m(o.glove);R.sleeveM=R.foreM=R.shirtM;return R;}
// posa in cui sono stati scolpiti: in piedi, braccia aperte
const EV_INV=(()=>{const L=[],T=(x,y,z)=>new THREE.Matrix4().makeTranslation(x,y,z),br=s=>T(s*.2,1.505,-.005).multiply(new THREE.Matrix4().makeRotationZ(s*EV.A)),go=s=>br(s).multiply(T(0,-.34,0));
  L.push(T(0,.95,0),T(0,.95,0),T(0,1.55,0),T(0,1.775,0).multiply(new THREE.Matrix4().makeScale(EV.S,EV.S,EV.S)),br(-1),go(-1),br(1),go(1));for(const s of [-1,1])L.push(T(s*.098,.95,0),T(s*.098,.47,0),T(s*.098,.04,0));
  L.push(T(0,1.62,-.118),T(0,1.30,-.118),T(0,.98,-.118));return L.map(m=>m.invert());})();
const evLim=new THREE.Sphere(new THREE.Vector3(0,1,0),2.4);
const EV_ID=new THREE.Matrix4();
function evPelle(R,D,pal,k,par){if(!R.sk){R.sk=new THREE.Skeleton(R.ossa,EV_INV);}const g=evGeo(D,pal,k);if(!g.boundingSphere){g.boundingSphere=evLim.clone();D.hg.boundingSphere=evLim.clone();}
  const m=new THREE.SkinnedMesh(g,R.mats[0]),h=new THREE.SkinnedMesh(D.hg,OUT);for(const q of [m,h]){q.frustumCulled=false;q.bind(R.sk,EV_ID);}m.castShadow=m.receiveShadow=true;par.add(m);par.add(h);m.userData.hull=h;return m;}
function evCrea(cls,v,D){const d=SKINS[cls.id][v],R=evOssa(d.body||{});R.cls=cls;R.skin=d;R.evD=D;R.pal=D.pal;const m=bmMat();m.emissive.setHex(0xaebfe0);m.emissiveIntensity=.07;m.userData.baseE=m.emissive.clone();m.userData.baseI=.07;R.mats.push(m);
  R.pelle=evPelle(R,D,D.pal,'base',R.model);R.headMesh=R.torsoMesh=R.pelle;R.bm.push(R.pelle);
  if(D.pal.scudo)R.shield=evG(R.arms[1].el,.09,-.2,.05);return R;}

/* ---------- al posto del corpo di prima ---------- */
const _bsEv=buildSkin;
buildSkin=function(cls,v){if(!EV.on)return _bsEv(cls,v);const n=evNome(cls.id,v),D=EV.dati.get(n);if(D)try{return evCrea(cls,v,D);}catch(e){console.warn('eroe vero',n,e);}
  evCarica(n).then(d=>{if(d)evArrivato(cls,v);});return _bsEv(cls,v);};
// appena arrivano le forme si cambia il modello (mai a metà di un colpo)
function evArrivato(cls,v){const prova=()=>{if(!hero||!G.cls||hero.cls!==G.cls||hero.vero||hero.skin!==SKINS[cls.id][v]||G.cls.id!==cls.id)return;if(P.atk||P.dead||P.rebirth||P.spinT>0||P.flipT>0||P.dashT>0||G.state==='cine')return setTimeout(prova,120);setHero(G.cls);};prova();
  if(typeof MP!=='undefined'&&MP.players)for(const R of MP.players.values())if(R.hero&&R.cls&&R.cls.id===cls.id&&!R.hero.vero&&!R.atk)R.hkey='';
  evMini(cls);}
// miniature (guardaroba, negozio, frammenti): quelle fatte con il modello di prima si rifanno
let evMT=0;
function evMini(cls){for(const T of [THUMB,GTH])for(const k in T)if(k.includes(cls.id))delete T[k];clearTimeout(evMT);evMT=setTimeout(()=>{try{if(G.state==='wardrobe')renderWardrobe();else if(G.state==='shop'&&typeof renderShop==='function')renderShop();}catch(e){}},250);}
const _omEv=optMerge;optMerge=function(r,p){return r.userData.vero?undefined:_omEv(r,p);};
const _rpEv=rigPaint;rigPaint=function(r,R){return r.userData.vero?undefined:_rpEv(r,R);};
const _stEv=shadowTrim;shadowTrim=function(r,m){return r.userData.vero?undefined:_stEv(r,m);};
const _ssEv=sculptShade;sculptShade=function(r,o){return r.userData&&r.userData.vero?undefined:_ssEv(r,o);};
const _doEv=disposeObj;disposeObj=function(o){if(o&&o.userData&&o.userData.vero&&o.userData.vero.sk)o.userData.vero.sk.dispose();return _doEv(o);};

/* ---------- colori del negozio: si ricolora la tavolozza ---------- */
const _rcEv=recolor;
recolor=function(root,v){const R=root&&root.userData&&root.userData.vero;if(!R)return _rcEv(root,v);if(!VARS[v])return;
  const f=new THREE.Group(),L={};for(const s of EVS)if(R.pal[s]!=null&&!/^(pelle|bocca|bianco|iride|scuro)$/.test(s)){const m=new THREE.MeshToonMaterial({color:R.pal[s]});const q=new THREE.Mesh(undefined,m);L[s]=q;f.add(q);}
  const D=R.evD;let P_=D['v_'+v];if(!P_){_rcEv(f,v);P_=Object.assign({},R.pal);for(const s in L)P_[s]=L[s].material.color.getHex();if(v==='venom'){P_.iride=0xc7a8ff;}D['v_'+v]=P_;}
  R.pal=P_;R.pelle.geometry=evGeo(D,P_,v);R.pelle.geometry.boundingSphere=R.pelle.geometry.boundingSphere||evLim.clone();};

/* ---------- scie: la sagoma resta ferma dov'era ---------- */
class EvFermo extends THREE.Skeleton{constructor(s){super(s.bones,s.boneInverses);s.update();this.computeBoneTexture();this.boneMatrices.set(s.boneMatrices.subarray(0,s.bones.length*16));this.boneTexture.needsUpdate=true;}update(){}}
const _sgEv=spawnGhost;
spawnGhost=function(col){if(!hero||!hero.vero)return _sgEv(col);if(GH.length>=6)return;const m=new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.4,depthWrite:false,blending:THREE.AdditiveBlending}),g=new THREE.Group();hero.root.updateMatrixWorld(true);
  const c=new THREE.SkinnedMesh(hero.pelle.geometry,m),s=new EvFermo(hero.sk);c.frustumCulled=false;c.bindMode='detached';c.bind(s,EV_ID);c.bindMatrixInverse.identity();g.add(c);scene.add(g);GH.push({g,m,t:0,s});};
const _ugEv=updGhosts;updGhosts=function(dt){const old=GH.filter(h=>h.s);_ugEv(dt);for(const h of old)if(h.dead){h.s.dispose();h.s=null;}};

/* ---------- pezzi trovati nei forzieri ---------- */
const _gfEv=gearFit;gearFit=function(R){if(!R.vero)return _gfEv(R);
  let pts=R.evD.testa;if(!pts){pts=R.evD.testa=[];const p=R.evD.pos,si=R.evD.si;for(let i=0;i<R.evD.n;i++)if(si[i*4]===3)pts.push(p[i*3]/EV.S,(p[i*3+1]-1.775)/EV.S,p[i*3+2]/EV.S);}
  const band=(y0,y1)=>{let rx=.12,zf=.12,zb=.12;for(let i=0;i<pts.length;i+=3){const y=pts[i+1];if(y<y0||y>y1)continue;rx=Math.max(rx,Math.abs(pts[i]));zf=Math.max(zf,pts[i+2]);zb=Math.max(zb,-pts[i+2]);}return {rx:Math.min(rx,.24),zf:Math.min(zf,.26),zb:Math.min(zb,.26)};};
  let top=.2,brimY=.1,brimR=0;for(let i=0;i<pts.length;i+=3){if(Math.abs(pts[i])<.12&&Math.abs(pts[i+2])<.14)top=Math.max(top,pts[i+1]);const r=Math.hypot(pts[i],pts[i+2]);if(pts[i+1]>0&&r>brimR){brimR=r;brimY=pts[i+1];}}
  let crownY=brimY+.05;for(let y=brimY+.03;y<top;y+=.01){if(band(y-.012,y+.012).rx<brimR*.62){crownY=y+.025;break;}}return {band,top,brimY,brimR,crownY};};
// corazza e guanti: placche scolpite sul corpo vero, più ricche a ogni fascia di rarità, nei colori dell'eroe
// ogni rarità ha il suo pezzo scolpito; la stoffa prende il colore dell'eroe, il metallo quello della rarità
const _gbEv=gearBuild;
const evPalG=(r,cls)=>{const gp=GEAR_PAL[cls&&cls.id]||GEAR_PAL[cls&&cls.base]||GEAR_PAL.cavaliere,P_=avPal(r,null);P_.stoffa=cls?gp.b:P_.stoffa;P_.k='g'+r+'|'+P_.stoffa;P_.mt=Object.assign({},P_.mt,{acciaio:.5});return P_;};
// testa coperta da cappuccio, cappello o elmo? allora si porta il fregio intorno, non l'elmo intero
function evCoperta(D){if(D.coperta!=null)return D.coperta;let a=0,b=0;const no=new Set([0,1,11,12,13]);for(let i=0;i<D.n;i++)if(D.si[i*4]===3&&D.pos[i*3+1]>1.86){b++;if(!no.has(D.slot[i]))a++;}return D.coperta=a/Math.max(1,b)>.30;}
// sotto l'elmo i capelli si schiacciano dentro la calotta, sotto la corazza le stoffe rientrano: così niente buca il metallo (m: 1 elmo, 2 corazza)
function evRasa(R,m){const D=R.evD;if(!R.pelle)return;if(!m){if(R.rasa){R.pelle.geometry=R.rasa.g0;R.pelle.userData.hull.geometry=D.hg;R.rasa=null;}return;}
  const M=D.rasa||(D.rasa={});if(!M[m]){const p=D.pos.slice(),q=D.hg.attributes.position.array.slice(),C=[0,1.8207,-.0205],r=[.118,.130,.137],v=[p,q];
    for(let i=0;i<D.n;i++){const s=D.slot[i],o=D.si[i*4];
      if(o===3&&m&1){if(s!==1&&s!==14&&s!==0)continue;for(const w of v){const x=(w[i*3]-C[0])/r[0],y=(w[i*3+1]-C[1])/r[1],z=(w[i*3+2]-C[2])/r[2],l=Math.hypot(x,y,z),orlo=1.80-.19*Math.max(0,.045-w[i*3+2])*.55;if(l<1)continue;const k=Math.min(1,Math.max(0,(w[i*3+1]-orlo+.02)/.03)),f=1+(1/l-1)*k;w[i*3]=C[0]+x*f*r[0];w[i*3+1]=C[1]+y*f*r[1];w[i*3+2]=C[2]+z*f*r[2];}}
      else if((o===1||o===2)&&m&2){if(s===14||s===1||s===0)continue;const y=D.pos[i*3+1],x=Math.abs(D.pos[i*3]),k=Math.min(1,Math.max(0,(y-1.10)/.05))*Math.min(1,Math.max(0,(1.54-y)/.04))*(x<.19?1:Math.max(0,1-(x-.19)/.04))*.19;if(k>0)for(const w of v){w[i*3]*=1-k*.8;w[i*3+2]*=1-k;}}}
    M[m]={p:new THREE.BufferAttribute(p,3),h:new THREE.BufferAttribute(q,3)};}
  const g0=R.rasa?R.rasa.g0:R.pelle.geometry,cp=(g,a)=>{const n=new THREE.BufferGeometry();for(const k in g.attributes)n.setAttribute(k,g.attributes[k]);n.setAttribute('position',a);n.setIndex(g.index);n.boundingSphere=evLim.clone();n.userData.keep=true;return n;};
  R.rasa={g0};R.pelle.geometry=cp(g0,M[m].p);R.pelle.userData.hull.geometry=cp(D.hg,M[m].h);}
// dove si posa il fregio: sopra la tesa se c'è, altrimenti all'altezza della fronte, sul giro vero della testa
function evFronte(R){const D=R.evD;if(D.fronte)return D.fronte;const P_=gearFit(R),tesa=P_.brimR>.19&&P_.band(P_.brimY+.06,P_.brimY+.10).rx<P_.brimR*.8,y=tesa&&D.slot.length?P_.crownY:.105,b=P_.band(y-.02,y+.02);
  if(!tesa||y>P_.top-.03){const z=(b.zf+b.zb)/2;return D.fronte={y:Math.min(y,.105),rx:Math.min(b.rx,z*.98),zf:b.zf,zb:b.zb};}return D.fronte={y,rx:b.rx,zf:b.zf,zb:b.zb};}
gearBuild=function(R,cls,gear){if(!R||!R.vero)return _gbEv(R,cls,gear);
  for(const o of R.gearObjs||[])if(o.parent)o.parent.remove(o);R.gearObjs=[];evRasa(R,0);if(!gear)return;let rasa=0;
  for(const k of ['corazza','guanti','elmo']){const g=gear[k];if(!g)continue;const r=Math.min(6,g.rarity|0),pal=evPalG(r,cls),rifai=d=>{if(d&&R.root.parent&&(R!==hero||G.gear&&G.gear[k]===g))gearBuild(R,cls,gear);};
    if(k==='elmo'&&evCoperta(R.evD)){const D=avPezzo('fregio'+r+'_0');if(!D){avCarica('fregi').then(rifai);continue;}
      const b=evFronte(R),y=b.y,H=new THREE.Group();H.userData.gear=1;H.position.set(0,y,(b.zf-b.zb)/2);H.scale.set((b.rx+.006)/.12,1.12,((b.zf+b.zb)/2+.006)/.12);R.head.add(H);avMesh(D,pal,pal.k,H,R.mats[0]);R.gearObjs.push(H);continue;}
    const n=k+r,D=EV.dati.get(n);if(!D){evCarica(n).then(rifai);continue;}
    const grp=new THREE.Group();grp.userData.gear=1;evPelle(R,D,pal,pal.k,grp);R.model.add(grp);R.gearObjs.push(grp);if(k==='elmo'&&r!==4&&r!==6)rasa|=1;if(k==='corazza')rasa|=2;}if(rasa)evRasa(R,rasa);};
// l'oggetto da solo (forzieri, inventario, miniature): lo stesso pezzo che si indossa
const _gmEv=gearModel;gearModel=function(g){const r=Math.min(6,g.rarity|0),n=g.slot+r,D=EV.on&&EV.dati.get(n);if(!D){if(EV.on)evCarica(n).then(d=>{if(d)for(const k in TH.cache)if(k.startsWith('g'+g.slot+g.rarity))delete TH.cache[k];});return _gmEv(g);}
  const pal=evPalG(r),grp=new THREE.Group(),I=new THREE.Group(),c=evGeo(D,pal,pal.k),cp=(s)=>{const q=new THREE.BufferGeometry();q.setAttribute('position',s.attributes.position);q.setAttribute('normal',s.attributes.normal);if(s.attributes.color)q.setAttribute('color',s.attributes.color);let ix=s.index;if(g.slot==='guanti'){const a=[],P_=D.pos;for(let i=0;i<ix.count;i+=3)if(P_[ix.array[i]*3]>0)a.push(ix.array[i],ix.array[i+1],ix.array[i+2]);q.setIndex(a);}else q.setIndex(ix);return q;};
  const m=new THREE.Mesh(cp(c),avMat()),h=new THREE.Mesh(cp(D.hg),OUT);for(const q of [m,h]){q.userData.skipOl=true;I.add(q);}const b=new THREE.Box3(),v=new THREE.Vector3(),ix=m.geometry.index,P_=m.geometry.attributes.position;for(let i=0;i<ix.count;i++)b.expandByPoint(v.fromBufferAttribute(P_,ix.getX(i)));m.geometry.boundingBox=b.clone();h.geometry.boundingBox=b.clone();
  const ce=b.getCenter(new THREE.Vector3()),s=b.getSize(new THREE.Vector3()),k=1.05/Math.max(s.x,s.y);I.position.copy(ce).multiplyScalar(-k);I.scale.setScalar(k);const J=new THREE.Group();J.add(I);if(g.slot==='guanti')J.rotation.z=-2.5;grp.add(J);grp.rotation.set(.12,g.slot==='guanti'?.7:-.5,0);return grp;};

/* ---------- nemici e guardiani con corpo umano ----------
   Il modello di prima dà armi, sfere, spiriti e misure; il corpo si toglie e al suo posto va la figura scolpita.
   Nei modelli condivisi (OPT.tpl) restano solo scheletro e armi: la pelle si attacca a ogni copia. */
const EVN={guard:'n_guard',archer:'n_archer',mage:'n_mage',knight:'n_knight',brute:'n_brute',shaman:'n_shaman',shade:'n_shade',minotaur:'n_minotaur'};
const EVBO={skelKing:'b_skelKing',bknight:'b_bknight',archmage:'b_archmage',shadeLord:'b_shadeLord',ogreKing:'b_ogreKing',minoKing:'b_minoKing'};
// tinta del guardiano: solo questi pezzi seguono il suo colore (gli altri restano quelli scolpiti)
const EVBC={skelKing:{stoffa:1,acciaio:1,acciaio2:.55,stoffa2:.5,stoffa3:.65},bknight:{acciaio:.62,acciaio2:.42},archmage:{stoffa:.55,stoffa3:.4,gemma:0},ogreKing:{pelle:1},minoKing:{pelle:1}};
function evSpoglia(s,nome,pal){const R=s.rig;if(!R||!R.arms)return s;const tieni=new Set();for(const a of R.arms)a.wr.traverse(o=>tieni.add(o));
  const via=[];R.root.traverse(o=>{if(o.isMesh&&!tieni.has(o)&&!(o.parent&&o.parent.isMesh&&via.includes(o.parent)))via.push(o);});for(const m of via)if(m.parent)m.parent.remove(m);
  // misure dello scheletro nuovo
  R.model.position.y=-1;R.spin.position.y=1;R.pelvis.position.set(0,.95,0);R.torso.position.set(0,0,0);R.chest.position.set(0,.6,0);R.head.position.set(0,EV.H,0);R.head.scale.setScalar(EV.S);
  R.legs.forEach((l,i)=>{l.hip.position.set((i?1:-1)*.098,0,0);l.knee.position.set(0,-.48,0);if(!l.foot)l.foot=evG(l.knee,0,-.43,0);else l.foot.position.set(0,-.43,0);});
  R.arms.forEach((a,i)=>{a.sh.position.set((i?1:-1)*.2,-.045,-.005);a.el.position.set(0,-.34,0);a.wr.position.set(0,-.32,0);});
  const cape=evG(R.chest,0,.07,-.118),segs=[];let p=cape;for(let i=0;i<3;i++){p=evG(p,0,i?-.32:0,0);p.rotation.x=i?.07:.02;segs.push(p);}s.cape=cape;R.B=1;R.flows=[];R.hands=[];R.boots=[];R.eyes=[];s.sculpt=null;
  const [A,B]=R.arms,[a,b]=R.legs;R.ossa=[R.pelvis,R.torso,R.chest,R.head,A.sh,A.el,B.sh,B.el,a.hip,a.knee,a.foot,b.hip,b.knee,b.foot,...segs];s.ev={nome,pal:pal||null,k:pal?pal.k:'base'};s.segs=segs;return s;}
function evAttacca(s){if(!s||!s.ev||s.evOk)return s;const D=EV.dati.get(s.ev.nome);if(!D)return s;const R=s.rig;if(!R.pelleM){const m=bmMat();m.emissive.setHex(0xaebfe0);m.emissiveIntensity=.07;m.userData.baseE=m.emissive.clone();m.userData.baseI=.07;s.mats.push(m);R.pelleM=m;}
  const g=evGeo(D,s.ev.pal||D.pal,s.ev.k);if(!g.boundingSphere)g.boundingSphere=evLim.clone();if(!D.hg.boundingSphere)D.hg.boundingSphere=evLim.clone();
  const sk=new THREE.Skeleton(R.ossa,EV_INV),m=new THREE.SkinnedMesh(g,R.pelleM),h=new THREE.SkinnedMesh(D.hg,OUT);for(const q of [m,h]){q.frustumCulled=false;q.bind(sk,EV_ID);R.model.add(q);}m.castShadow=m.receiveShadow=true;
  // il mantello segue il passo
  const segs=s.segs;if(segs){let ph=Math.random()*6,x0=null;s.tick=(s.tick||[]).concat((st,t,dt)=>{const w=s.root,x=w.position.x,v=x0==null?0:Math.min(8,Math.abs(x-x0)/Math.max(.001,dt||.016));x0=x;const k=Math.min(1,v/6);for(let i=0;i<3;i++){const tg=(i?.07:.02)+k*(i?.20:.42)+Math.sin(t*(2.2+k*4)-i*.9+ph)*(.03+.05*k);segs[i].rotation.x+=(tg-segs[i].rotation.x)*Math.min(1,(dt||.016)*7);}});}
  s.evOk=true;s.root.userData.evSk=sk;return s;}
const evNemico=(nome,fn,pal)=>function(a){const s=fn.call(this,a);if(!EV.on||!s.rig)return s;const D=EV.dati.get(nome);if(!D){evCarica(nome).then(d=>{if(d)for(const t in EVN)if(EVN[t]===nome){OPT.tpl.delete(t);if(typeof FPOOL!=='undefined'){for(const p of FPOOL.m.get(t)||[])disposeObj(p.root);FPOOL.m.delete(t);}}if(d&&typeof BEST_IMG!=='undefined')for(const k in BEST_IMG)delete BEST_IMG[k];});return s;}
  try{return evSpoglia(s,nome,pal?pal(D,a):null);}catch(e){console.warn('nemico',nome,e);return s;}};
for(const t in EVN)if(BUILD[t])BUILD[t]=evNemico(EVN[t],BUILD[t]);
for(const a in EVBO)if(BOSSB[a])BOSSB[a]=evNemico(EVBO[a],BOSSB[a],(D,d)=>{const P_=Object.assign({},D.pal),m=EVBC[a];if(m&&d&&d.color!=null){for(const k in m)P_[k]=m[k]?new THREE.Color(d.color).multiplyScalar(m[k]).getHex():d.color;}P_.k='g'+(d?d.color:0);return P_;});
const _epEv=enemyParts;enemyParts=function(t){return evAttacca(_epEv(t));};
const _bpEv=bossParts;bossParts=function(d){return evAttacca(_bpEv(d));};
const _bmEv=bestModel;bestModel=function(k){return evAttacca(_bmEv(k));};
// fiamme, sfere e mantelli dei nemici ora si muovono davvero (prima nessuno li faceva girare)
const _syEv2=syncEnemy;syncEnemy=function(e,dt){const r=_syEv2.apply(this,arguments),p=e.parts;if(p&&p.tick&&!e.dead&&dt>0)for(const f of p.tick){try{f(p,G.time+(e.seed||0),dt);}catch(x){p.tick=null;break;}}return r;};
{const _d2=disposeObj;disposeObj=function(o){if(o&&o.userData&&o.userData.evSk)o.userData.evSk.dispose();return _d2(o);};}

/* ---------- si scaricano prima l'eroe scelto, poi gli altri con calma ---------- */
if(EV.on){if(hero&&G.cls)setHero(G.cls);
  for(const id of STARTERS)evCarica(evNome(id,skinOf(id)||0));  for(const n of ['n_guard','n_archer','n_knight','n_mage'])evCarica(n);   // il filmato d'apertura li mostra subito
  setTimeout(async()=>{avCarica('fregi');for(let r=0;r<4;r++)for(const n of ['corazza','guanti','elmo'])await evCarica(n+r);for(const n of Object.values(EVN).concat(Object.values(EVBO)))await evCarica(n);for(const c of CLASSES){if(!SKINS[c.id])continue;let v=0;try{v=skinOf(c.id)||0;}catch(e){}if(isUnlocked(c)||STARTERS.includes(c.id))await evCarica(evNome(c.id,v));}},4000);}

/* ---------- nemici e guardiani con uno scheletro: testa di misura vera, non più da bambola ---------- */
if(EV.on){const _bbEv=buildBody;buildBody=function(o){const R=_bbEv(o);R.head.scale.setScalar(.80);R.head.position.y=.272;return R;};OPT.tpl.clear();if(typeof FPOOL!=='undefined')FPOOL.m.clear();}
