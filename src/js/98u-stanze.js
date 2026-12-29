
/* =========================================================
   LA STANZA PRIVATA DI OGNI EROE: lo sfondo dell'armadio
   Un interno coi suoi oggetti; il manichino di legno e la rastrelliera mostrano i pezzi migliori che il giocatore possiede e non indossa,
   così la stanza si riempie giocando. Restano la pedana e i bracieri. Chi non ha una voce in STZ tiene l'armeria di prima.
   Forme: modelli/oggetti/stanze.py → eroi/c_s_<eroe>-4.bin. Coordinate: pavimento a 0, parete di fondo a z=-5.
     terra: disegno del pavimento · vetro: [disegno, larghezza, altezza, x, y, z, tinta che lo scurisce] · metti(a,L): arredi · legno: colori del manichino [corpo, scuro, chiaro]
     espo, mani: posto di rastrelliera e manichino [x, z, giro] · fuochi: [x,y,z,grandezza] · bracieri: [[x,z]…] · luci, sole, f come in 98s
   ========================================================= */
const STZ={},STZS={on:null,L:null,t:0};
function stzAssi(g,w,C,R,n,fuga){const h=w/n;for(let i=0;i<n;i++){let x=-R()*200;while(x<w){const l=170+R()*190;g.fillStyle=C[Math.floor(R()*C.length)];g.fillRect(x,i*h,l,h);g.fillStyle='rgba(0,0,0,.10)';for(let k=0;k<4;k++)g.fillRect(x+R()*l,i*h+R()*h,20+R()*60,2);g.fillStyle=fuga;g.fillRect(x,i*h,3,h);g.fillRect(x,i*h,l,3);x+=l;}}}
function stzTappeto(g,x,y,rx,ry,C){[[1,C[0]],[.93,C[1]],[.88,C[0]],[.62,C[1]],[.58,C[2]]].forEach(([k,c])=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,rx*k,ry*k,0,0,TAU);g.fill();});g.fillStyle=C[1];for(let i=0;i<24;i++){const a=i/24*TAU;g.beginPath();g.ellipse(x+Math.cos(a)*rx*.75,y+Math.sin(a)*ry*.75,11,11,0,0,TAU);g.fill();}}

STZ.cavaliere={f:[0x1c1826,10,30],sole:[0xb4a8c4,.46,.34,0xffd0a0],legno:[0x9a6c42,0x5e3e26,0xc49a62],
  terra(g,w){const R=luRnd(4);stzAssi(g,w,['#6e4a30','#7a5438','#634229','#82593c'],R,16,'#35221a');stzTappeto(g,w/2,w*.60,w*.36,w*.30,['#24498c','#d9a441','#2f62b8']);},
  vetro:[(g,w,h)=>{const R=luRnd(7);luGrad(g,w,h,[[0,'#2c3f7c'],[.40,'#7a6aa0'],[.64,'#e0926a'],[.78,'#ffcf86'],[1,'#c07a5c']]);luDisco(g,w*.62,h*.70,18,'#fff0c0','rgba(255,214,140,.6)');luNube(g,w*.3,h*.42,34,'rgba(255,190,160,.55)',R);luNube(g,w*.75,h*.30,30,'rgba(200,150,170,.5)',R);luMonti(g,w,h,h*.90,h*.14,'#5c4a70',R,6);luMonti(g,w,h,h*.97,h*.08,'#3c3454',R,9);g.globalCompositeOperation='destination-in';g.beginPath();g.moveTo(0,h);g.lineTo(0,h*.42);g.ellipse(w/2,h*.42,w/2,h*.42,0,Math.PI,TAU);g.lineTo(w,h);g.fill();},2.45,3.05,0,2.92,-4.70],
  metti(a){a('stanza');a('letto',{p:[-4.2,0,-3.1],r:[0,.55,0]});a('scrittoio',{p:[4.0,0,-3.5],r:[0,-.35,0]});},
  espo:[1.95,-2.7,-.32],mani:[-1.95,-2.7,.38],bracieri:[[-2.95,-3.75],[2.95,-3.75]],aria:['pulviscolo',34,[0xffe2a8,0xfff3d8],.035],
  luci:c=>[[1.8,3.2,3.8,0xffe6c4,.50,9],[-2.0,2.8,-.9,c,.40,5],[2.0,2.8,-.9,c,.40,5],[-2.9,1.7,-3.0,0xff9a3a,.55,4.5],[2.9,1.7,-3.0,0xff9a3a,.55,4.5],[0,2.8,-3.6,0xffb880,.55,5],[0,.4,1.3,c,.25,4]]};

STZ.assassino={f:[0x120f1e,10,30],sole:[0xa89cd4,.60,.38,0xd8ccff],legno:[0x6a5468,0x3c2e44,0x9a849a],
  terra(g,w){const R=luRnd(6);stzAssi(g,w,['#3e3040','#48384a','#362a38','#524054'],R,14,'#1a1420');stzTappeto(g,w/2,w*.60,w*.33,w*.27,['#3a2a68','#8a6ad0','#4c3688']);},
  vetro:[(g,w,h)=>{const R=luRnd(53);luGrad(g,w,h,[[0,'#141238'],[.55,'#3a2e70'],[1,'#7a5490']]);luStelle(g,w,h,60,R);luDisco(g,w*.60,h*.34,w*.13,'#ece6ff','rgba(180,160,255,.45)');luCrateri(g,w*.60,h*.34,w*.13,'rgba(176,164,216,.7)');for(let i=0;i<7;i++){const x=i*w/7+R()*10-8,b=w/7+8,a=h*(.12+R()*.16);g.fillStyle='#1c1840';g.fillRect(x,h*.92-a,b,h);g.beginPath();g.moveTo(x-3,h*.92-a);g.lineTo(x+b/2,h*.92-a-b*.6);g.lineTo(x+b+3,h*.92-a);g.fill();g.fillStyle='#ffce6e';if(R()<.7)g.fillRect(x+b*.35,h*.92-a+12,7,10);}g.globalCompositeOperation='destination-in';g.beginPath();g.arc(w/2,h/2,w/2,0,TAU);g.fill();},2.06,2.06,0,2.62,-4.86],
  metti(a){a('stanza');a('mappa',{p:[-3.0,2.30,-4.74],r:[0,.08,0],k:.95});a('maschere',{p:[2.95,3.0,-4.72],k:.95});a('branda',{p:[3.9,0,-3.5],r:[0,-.35,0]});},
  espo:[1.95,-2.7,-.32],mani:[-1.95,-2.7,.38],bracieri:[[-3.05,-3.7],[2.75,-4.1]],aria:['pulviscolo',30,[0xb8a8ff,0xe0d8ff],.035],
  luci:c=>[[1.8,3.2,3.8,0xf0e8ff,.62,9],[-2.0,2.8,-.9,c,.45,5],[2.0,2.8,-.9,c,.45,5],[-2.9,1.7,-3.0,0xff9a3a,.65,4.5],[2.7,1.7,-3.0,0xff9a3a,.85,5.5],[0,3.0,-3.8,0x9a8aff,.80,5],[0,.4,1.3,c,.25,4]]};

STZ.mago={f:[0x1c0e10,10,30],sole:[0xc49a8c,.42,.30,0xffb070],legno:[0x7c4630,0x44241c,0xb47848],
  terra(g,w){const R=luRnd(8);luLastre(g,w,['#241618','#5a4244','#503a3e','#644a4a','#48343a'],R,12);const q=w/2;g.strokeStyle='#ff8a30';g.lineWidth=6;for(const r of [.52,.60]){g.beginPath();g.arc(q,q,q*r,0,TAU);g.stroke();}g.lineWidth=5;for(let i=0;i<20;i++){const a=i/20*TAU;g.save();g.translate(q+Math.cos(a)*q*.56,q+Math.sin(a)*q*.56);g.rotate(a);g.beginPath();g.moveTo(-9,-9);g.lineTo(9,i%2?9:-3);g.lineTo(i%3?-6:4,8);g.stroke();g.restore();}},
  metti(a,L){a('stanza');a('banco',{p:[4.1,0,-3.1],r:[0,-.45,0]});a('trespolo',{p:[-3.35,0,-3.2],r:[0,.4,0],k:1.05});const B=[[-2.05,3.0,-3.7,.5],[2.15,3.35,-3.9,-.5],[-.95,3.95,-3.2,.2]].map(([x,y,z,r])=>a('libro',{p:[x,y,z],r:[.35,r,0]}));L.anim.push((dt,t)=>B.forEach((o,i)=>{o.position.y=[3.0,3.35,3.95][i]+Math.sin(t*.8+i*2)*.10;o.rotation.z=Math.sin(t*.6+i)*.10;}));},
  espo:[1.95,-2.7,-.32],mani:[-1.95,-2.7,.38],fuochi:[[-.45,.42,-4.30,1.0],[.45,.42,-4.30,1.0],[0,.52,-4.22,1.5]],bracieri:[[-2.55,-3.9],[2.7,-3.9]],aria:['braci',40,[0xffb040,0xff6a20],.04],
  luci:c=>[[1.8,3.2,3.8,0xffe0c4,.50,9],[-2.0,2.8,-.9,c,.40,5],[2.0,2.8,-.9,c,.40,5],[-2.5,1.7,-3.2,0xff9a3a,.45,4.5],[2.7,1.7,-3.2,0xff9a3a,.45,4.5],[0,1.0,-3.6,0xff7a2a,1.2,6],[0,.4,1.3,c,.25,4]]};

/* ---------- i pezzi del giocatore in mostra ---------- */
function stzMigliori(c){const eq=new Set(Object.values(eqOf(c.id)||{}).filter(x=>x!=null)),L=INV.items.filter(i=>!eq.has(i.id)),v=(a,b)=>b.rarity-a.rarity||(b.dmg||0)-(a.dmg||0),armi=[],visti=new Set(),g={};
  for(const w of L.filter(i=>i.w&&i.w.type===c.weapon).map(i=>i.w).sort(v)){const k=w.rarity+'|'+(w.v||0)+'|'+(w.effect||'');if(visti.has(k))continue;visti.add(k);armi.push(w);if(armi.length>2)break;}
  for(const k of OGS){const q=L.filter(i=>i.g&&i.g.slot===k).map(i=>i.g).sort(v)[0];if(q)g[k]=q;}
  return {armi,g,k:[c.id,...armi.map(w=>[w.rarity,w.v,w.effect]),...OGS.map(k=>g[k]?[g[k].rarity,g[k].mod]:0)].join('|')};}
function stzVuota(L){for(const o of [...L.mos.children]){L.mos.remove(o);disposeObj(o);}}
async function stzMostra(L){const c=G.cls,m=stzMigliori(c);if(m.k===L.mk)return;L.mk=m.k;const cm=c.id==='ninja'?CLASSES.find(q=>q.id===c.base):c,n=evNome(cm.id,0);   // il ninja non ha un modello suo: il manichino è quello dell'assassino
  const D=await evCarica(n);await Promise.all([avCarica(c.weapon),avCarica('fregi'),...Object.values(m.g).map(g=>ogCarica(g))].map(p=>Promise.resolve(p).catch(()=>0)));if(L.mk!==m.k||STZS.L!==L)return;stzVuota(L);
  // rastrelliera: la migliore al centro. Le lame stanno a punta in giù sui ganci, le armi lunghe in piedi
  const [ex,ez,er,ek]=L.espo,E_=new THREE.Group();E_.position.set(ex,0,ez);E_.scale.setScalar(ek);E_.rotation.y=er;L.mos.add(E_);
  m.armi.forEach((w,i)=>{try{const b=safeWeaponBuild(w).g,q=new THREE.Group();q.add(b);q.position.set([0,-.46,.46][i],0,.06);E_.add(q);const giu=/spada|katana|pugnali/.test(c.weapon),corta=/pugni/.test(c.weapon),sfera=c.weapon==='bastone';b.rotation.set(giu||corta||sfera?0:Math.PI,Math.PI/2,0,'YXZ');if(corta)b.scale.multiplyScalar(1.5);if(sfera)b.scale.multiplyScalar(1.9);q.updateMatrixWorld(true);
    const x=new THREE.Box3();b.traverse(o=>{if(o.isMesh&&o.geometry&&o.geometry.attributes.position){o.geometry.computeBoundingBox();x.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld));}});const y0=q.getWorldPosition(new THREE.Vector3()).y,y=x.min.y-y0;b.position.y+=giu?1.50:corta?1.42:sfera?.96+(i?0:.10)-((x.min.y+x.max.y)/2-y0):.17-y;}catch(e){console.warn('rastrelliera',e);}});
  // manichino di legno con la figura dell'eroe
  try{if(D){const R=buildSkin(cm,0),[a,b,d]=L.D.legno,Q={};EVS.forEach((s,i)=>Q[s]=/scuro|iride|bocca|cuoio2|capelli/.test(s)?b:/oro|gemma|bianco|acciaio2/.test(s)?d:a);Q.mt={acciaio:0,acciaio2:0,oro:0,gemma:0};
    R.root.traverse(o=>{if(o.isSkinnedMesh&&o.material!==OUT)o.geometry=evGeo(D,Q,'legno'+a);else if(o.isMesh&&!o.isSkinnedMesh&&o.material!==OUT)o.visible=false;else if(o.isPoints||o.isSprite)o.visible=false;});
    R.arms.forEach((q,i)=>{for(const o of [...q.wr.children])q.wr.remove(o);q.sh.rotation.set(0,0,(i?1:-1)*.22);q.el.rotation.set(-.25,0,0);});const [x,z,r]=L.D.mani,H=new THREE.Group();H.position.set(x,.36,z);H.rotation.y=r;H.scale.setScalar(.92);L.mos.add(H);H.add(R.root);R.root.position.set(0,0,0);R.root.rotation.set(0,0,0);gearBuild(R,cm,m.g);}}catch(e){console.warn('manichino',e);}}
/* ---------- costruire e scambiare ---------- */
function stzCrea(id){const D=STZ[id],g=new THREE.Group(),L={g,D,id,anim:[],fiamme:[],mos:new THREE.Group(),espo:innerHeight<460?[1.36,D.espo[1]-.1,D.espo[2]*.6,.82]:[...D.espo,1]};g.position.y=-.42;   // sul telefono il pannello copre la destra: la rastrelliera si avvicina
  g.add(L.mos);
  const p=mesh(new THREE.PlaneGeometry(13,13),mat(0xffffff,{map:slTex(1024,1024,D.terra),roughness:.9}),0,0,0,g,true);p.rotation.x=-Math.PI/2;p.receiveShadow=true;
  if(D.vetro){const [f,w,h,x,y,z,tinta]=D.vetro;mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:tinta||0xffffff,map:slTex(256,Math.round(256*h/w),f),alphaTest:.5,fog:false}),x,y,z,g,true);}
  const a=(n,o)=>arr(g,'s_'+id+'.'+n,o);D.metti(a,L);a('espositore',{p:[L.espo[0],0,L.espo[1]],r:[0,L.espo[2],0],k:L.espo[3]});a('base',{p:[D.mani[0],0,D.mani[1]]});luAria(L,D.aria);
  for(const [x,z] of D.bracieri||[])slBraciere(L,g,x,z,1.0);for(const q of L.fiamme)q.s=.85;
  for(const [x,y,z,s] of D.fuochi||[]){const o=new THREE.Mesh(new THREE.SphereGeometry(.05,4,3),new THREE.MeshBasicMaterial({color:0xff9a3a}));o.position.set(x,y+.45*s,z);g.add(o);L.fiamme.push({o,s,up:-.42});}
  for(const q of L.fiamme)q.o.layers.disable(0);return L;}
function stzVia(){const L=STZS.L,S=SALA.set.armeria;if(!L)return;STZS.L=null;if(S)S.g.remove(L.g);for(let i=FLMS.length-1;i>=0;i--)if(L.fiamme.includes(FLMS[i]))FLMS.splice(i,1);stzVuota(L);
  L.g.traverse(o=>{const m=o.material;if(!m||o.userData.vera||o.userData.hull||m===OUT)return;if(m.map||o.isPoints){if(m.map)m.map.dispose();m.dispose();o.geometry.dispose();}});}
function stzMetti(cls){const S=SALA.set.armeria;if(!S||SALA.on!=='armeria')return;const id=!cls.ferro&&TORRE!==2&&STZ[cls.id]?cls.id:null;stzVia();S.sala.visible=!id;if(!S.luciSala)S.luciSala=S.luci;S.luci=id?STZ[id].luci:S.luciSala;if(!id)return;
  const L=STZS.L=stzCrea(id),D=L.D;S.g.add(L.g);for(let i=FLMS.length-1;i>=0;i--)if(S.fiamme.includes(FLMS[i]))FLMS.splice(i,1);for(const q of L.fiamme)FLMS.push(q);STZS.t=0;
  hemi.color.setHex(D.sole[0]);hemi.intensity=D.sole[1];sun.intensity=D.sole[2];sun.color.setHex(D.sole[3]);scene.background.setHex(D.f[0]);scene.fog.color.setHex(D.f[0]);scene.fog.near=D.f[1];scene.fog.far=D.f[2];stzMostra(L);}
const _saSt=salaApri;salaApri=function(q){const r=_saSt.apply(this,arguments);if(q==='armeria')stzMetti(G.cls);return r;};
const _scSt=salaChiudi;salaChiudi=function(){if(SALA.on==='armeria')stzVia();return _scSt.apply(this,arguments);};
const _ucSt=updCamera;updCamera=function(dt){const r=_ucSt.apply(this,arguments),L=STZS.L;if(L&&SALA.on==='armeria'){for(const f of L.anim)f(dt,G.time);if((STZS.t+=dt)>.5){STZS.t=0;stzMostra(L);}}return r;};
