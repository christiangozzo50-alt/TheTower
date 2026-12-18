/* =========================================================
   MODELLI SCOLPITI
   I personaggi nuovi non sono più montati con palle e cilindri: ogni osso ha la sua forma modellata, con spigoli veri e
   ombre già dipinte nelle pieghe. Un modello contiene solo le forme: i colori arrivano dalla tavolozza, così la stessa
   armatura serve per più skin e per ogni rarità. Lo scheletro è quello di sempre: pose e animazioni non cambiano.
   ========================================================= */
const BMS=['acciaio','oro','stoffa','maglia','cuoio','scuro','stoffa2','lama','filo','gemma','occhi','acciaio2','mantello','osso','pelle','camicia','manica','avamb','calzoni','stivale','suola','guanto','sopr','bocca','bianco','occhio'];
// riflesso del metallo per ogni materiale (1 = si accende da solo)
const BMM={acciaio:.8,oro:.7,lama:.85,filo:.9,acciaio2:.65,gemma:1,occhi:1,maglia:.25};
const bmC=new Map();
function bmRaw(D,bone){const k=D.n+'|'+bone;let r=bmC.get(k);if(r)return r;const [n,ni,no,b64]=D[bone],s=atob(b64),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);
  const q=new Int16Array(u.buffer,0,n*3),idx=new Uint16Array(u.buffer,n*6,ni),o=n*6+ni*2,nr=new Int8Array(u.buffer,o,n*3),pos=new Float32Array(n*3),nor=new Float32Array(n*3);for(let i=0;i<n*3;i++){pos[i]=q[i]/16000;nor[i]=nr[i]/127;}
  r={n,no,pos,nor,idx,slot:new Uint8Array(u.buffer,o+n*3,n),sh:new Uint8Array(u.buffer,o+n*4,n)};bmC.set(k,r);return r;}
// geometria colorata (una per osso, tavolozza e lato), condivisa da tutte le copie del personaggio
function bmGeo(D,bone,pal,flip){const k=D.n+'|'+bone+'|'+pal.k+'|'+(flip?1:0);let g=bmC.get(k);if(g)return g;const r=bmRaw(D,bone),n=r.n,c=new Float32Array(n*4),C=BMS.map(s=>new THREE.Color(pal[s]==null?0xff00ff:pal[s])),pos=r.pos.slice(),nor=r.nor.slice();let idx=r.idx;
  for(let i=0;i<n;i++){const s=r.slot[i],a=r.sh[i]/200,m=pal.mt&&pal.mt[BMS[s]]!=null?pal.mt[BMS[s]]:BMM[BMS[s]]||0,q=m===1?1:1+(a-1)*(pal.ao||.8);c[i*4]=C[s].r*q;c[i*4+1]=C[s].g*q;c[i*4+2]=C[s].b*q;c[i*4+3]=m;if(flip){pos[i*3]*=-1;nor[i*3]*=-1;}}
  if(flip){idx=r.idx.slice();for(let i=0;i<idx.length;i+=3){const t=idx[i+1];idx[i+1]=idx[i+2];idx[i+2]=t;}}
  g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setAttribute('color',new THREE.BufferAttribute(c,4));g.setIndex(new THREE.BufferAttribute(idx,1));g.computeBoundingSphere();g.userData.keep=true;bmC.set(k,g);return g;}
function bmHull(D,bone,flip,t){const k=D.n+'|'+bone+'|c|'+(flip?1:0);let g=bmC.get(k);if(g)return g;const s=bmGeo(D,bone,{k:'_'},flip),h=new THREE.BufferGeometry();h.setAttribute('position',s.attributes.position);h.setAttribute('normal',s.attributes.normal);h.setIndex(new THREE.BufferAttribute(s.index.array.slice(0,bmRaw(D,bone).no),1));g=hullGeo(h,t);g.deleteAttribute('normal');g.userData.keep=true;bmC.set(k,g);return g;}
function bmMesh(D,bone,pal,mat,par,flip,ol){const m=new THREE.Mesh(bmGeo(D,bone,pal,flip),mat);m.castShadow=m.receiveShadow=true;if(ol!==0)m.add(new THREE.Mesh(bmHull(D,bone,flip,ol||.013),OUT));par.add(m);return m;}
const bmMat=()=>toon(0xffffff,{vertexColors:true});
// veste un corpo del gioco con un modello scolpito
function bmBody(R,D,pal){const old=[];R.model.traverse(o=>{if(o.isMesh&&o.material!==OUT)old.push(o);});for(const o of old){if(o.parent)o.parent.remove(o);disposeObj(o);}
  R.hands=[];R.boots=[];R.eyes=[];const m=bmMat();R.mats.length=0;R.mats.push(m);const L=R.bm=[],add=(b,p,f,o)=>{if(D[b])L.push(bmMesh(D,b,pal,m,p,f,o));};
  add('pelvis',R.pelvis);add('torso',R.torso);add('chest',R.chest);add('head',R.head);R.headMesh=L[L.length-1];R.torsoMesh=L[1];
  R.legs.forEach((l,i)=>{const f=i===0;add('hip',l.hip,f);add('knee',l.knee,f);add('foot',l.foot,f);});R.arms.forEach((a,i)=>{const f=i===0;add('sh',a.sh,f);add('el',a.el,f);});
  const chain=(par,keys,len,base,amp,k)=>{const segs=[];let p=par;keys.forEach((b,i)=>{const g=new THREE.Group();if(i)g.position.y=-len;p.add(g);add(b,g,false,.011);g.rotation.x=i?0.08:base;segs.push(g);p=g;});R.flows.push({segs,base,amp});return segs;};
  if(D.cape0)chain(R.cape,['cape0','cape1','cape2'],.32,.1,1);
  if(D.flap0){const h=new THREE.Group();h.position.set(0,-.08,.172);R.pelvis.add(h);chain(h,['flap0','flap1'],.2,.05,.6);const b=new THREE.Group();b.position.set(0,-.08,-.172);b.rotation.y=Math.PI;R.pelvis.add(b);chain(b,['flap0','flap1'],.2,-.1,-.8);}
  if(D.shield){const s=new THREE.Group();s.position.set(.09,-.2,.05);R.arms[1].el.add(s);add('shield',s);R.shield=s;}
  return R;}

/* ---------- Cavaliere: una forma, tre armature ---------- */
BMD_CAV.n='cav';
const PAL_CAV=[
  {k:'reale',acciaio:0xa8b4c8,acciaio2:0x76839a,oro:0xe0a838,stoffa:0x2f64b8,stoffa2:0x1c3f7c,mantello:0x27509a,maglia:0x525a68,cuoio:0x6a4328,scuro:0x0c0b12,lama:0xc9d2e0,filo:0xf4f8ff,gemma:0x58b4ff,occhi:0xbfe0ff,osso:0xe6dcc6},
  {k:'templare',acciaio:0xa9afba,acciaio2:0x7c828e,oro:0xb83030,stoffa:0xe9e2d2,stoffa2:0xd2c8b4,mantello:0xe6dfcf,maglia:0x6c7078,cuoio:0x6a4a30,scuro:0x0c0b12,lama:0xc9d2e0,filo:0xf4f8ff,gemma:0xe04a3a,occhi:0xffe6c8,osso:0xe6dcc6},
  {k:'ossidiana',acciaio:0x3a3844,acciaio2:0x26242e,oro:0xd9a03a,stoffa:0x9a2026,stoffa2:0x5c1218,mantello:0x7c181e,maglia:0x221f28,cuoio:0x2c2026,scuro:0x0a0508,lama:0xc9d2e0,filo:0xf4f8ff,gemma:0xff5a2e,occhi:0xff6a2e,osso:0xe6dcc6}];
// i segni distintivi delle due skin restano
const CAV_PIU=[null,R=>{R.bm.push(bmMesh(BMD_CAV,'sur',PAL_CAV[1],R.bm[0].material,R.torso,false,.011));},
  (R,K)=>{SP.horns(R,K.m(0x4a3c42),{pts:[[0.2,0.1,0.0],[0.3,0.13,0.05],[0.355,0.24,0.12],[0.33,0.37,0.2]],r:0.05});}];
SKINS.cavaliere.forEach((s,i)=>{s.make=(R,K)=>{bmBody(R,BMD_CAV,PAL_CAV[i]);const m=R.mats[0];m.emissive.setHex(0xaebfe0);m.emissiveIntensity=.08;m.userData.baseE=m.emissive.clone();m.userData.baseI=.08;if(CAV_PIU[i])CAV_PIU[i](R,K);};});
/* armature del Cavaliere: i pezzi trovati nei forzieri sono scolpiti come lui; salendo di rarità se ne aggiungono altri */
const _gbBm=gearBuild;gearBuild=function(R,cls,gear){if(!R.bm||cls.id!=='cavaliere'||!gear)return _gbBm(R,cls,gear);
  const oth={};for(const k in gear)if(k!=='elmo'&&k!=='corazza'&&k!=='guanti')oth[k]=gear[k];_gbBm(R,cls,oth);
  const P0=PAL_CAV[R.skin?Math.max(0,SKINS.cavaliere.indexOf(R.skin)):0],put=(par,b,pal,m,f)=>{if(!BMD_CAV[b])return;const g=new THREE.Group();g.userData.gear=1;par.add(g);bmMesh(BMD_CAV,b,pal,m,g,f,b[b.length-1]==='2'?0:.011);R.gearObjs.push(g);};
  for(const k of ['elmo','corazza','guanti']){const g=gear[k];if(!g)continue;const rar=g.rarity|0,T=rar<=1?0:rar<=3?1:2,rc=RARITY[rar].hex,m=bmMat(),pal=Object.assign({},P0,{k:P0.k+'|r'+rar,gemma:rc});if(rar>=2)pal.oro=new THREE.Color(P0.oro).lerp(new THREE.Color(rc),.22).getHex();
    for(let i=0;i<=T;i++){if(k==='elmo')put(R.head,'gElmo'+i,pal,m,false);else if(k==='corazza'){put(R.torso,'gPet'+i,pal,m,false);if(R.skin===SKINS.cavaliere[1]&&R.gearObjs.length)R.gearObjs[R.gearObjs.length-1].scale.set(1.07,1,1.12);R.arms.forEach((a,s)=>put(a.sh,'gSpa'+i,pal,m,s===0));}else R.arms.forEach((a,s)=>put(a.el,'gGua'+i,pal,m,s===0));}}};
{const old=WEAPONS.spada[0].make,hex=m=>m?m.color.getHex():null;
WEAPONS.spada[0].make=(g,K)=>{try{const gem=K.gem?hex(K.gem):0x4a86d8,o=hex(K.gold),me=hex(K.metal),pal={k:['sp',o,me,gem,hex(K.lea)].join(),oro:o,lama:me,filo:new THREE.Color(me).lerp(new THREE.Color(0xffffff),.55).getHex(),acciaio2:new THREE.Color(me).multiplyScalar(.58).getHex(),acciaio:me,gemma:gem,stoffa:0x2f64b8,cuoio:hex(K.lea)};
  const m=bmMat();m.emissive.copy(K.metal.emissive);m.emissiveIntensity=K.metal.emissiveIntensity*.5;bmMesh(BMD_CAV,'sword',pal,m,g,false,.012);return -1.45;}catch(e){console.warn('spada',e);return old(g,K);}};}
if(G.cls&&G.cls.id==='cavaliere')setHero(G.cls);

/* ---------- il Capitano Scheletro ---------- */
BMD_SKE.n='ske';
{const old=BOSSB.skelKing;
BOSSB.skelKing=d=>{try{const {s,R}=bossHum({build:0.85},4.4,1.8),c=d.color,dk=k=>new THREE.Color(c).multiplyScalar(k).getHex(),pal={k:'ske'+c,ao:.6,osso:0xfff6dc,oro:0xf0b83a,stoffa:c,stoffa2:dk(.5),mantello:dk(.42),cuoio:0x4a2e20,scuro:0x0c070a,acciaio:c,acciaio2:0x4c4a56,lama:0x8e94a4,filo:0xe4eaf4,gemma:0xff6a3a,occhi:0xffa04a,maglia:0x3a3640};
  bmBody(R,BMD_SKE,pal);const m=R.mats[0];m.emissive.setHex(0xffe8c8);m.emissiveIntensity=.10;m.userData.baseE=m.emissive.clone();m.userData.baseI=.10;s.mats.length=0;s.mats.push(m);
  s.cape=R.cape.children[0];const sw=new THREE.Group();R.arms[0].wr.add(sw);R.bm.push(bmMesh(BMD_SKE,'sword',pal,m,sw,false,.014));s.sculpt=R.bm;s.tick=s.tick||[];return s;}
  catch(e){console.warn('capitano',e);return old(d);}};}
