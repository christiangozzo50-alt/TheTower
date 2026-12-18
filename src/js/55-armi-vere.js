/* =========================================================
   ARMI VERE
   Ogni tipo d'arma ha 4 modelli e ogni modello 4 fatture scolpite: consumata (Comune), rifinita (Non comune),
   runica (Rara ed Epica), leggendaria (da Leggendaria in su). I colori vengono dalla rarità, le gemme dall'effetto.
   Le forme stanno in eroi/armi_<tipo>-N.json (un file per tipo, si scarica quello dell'eroe scelto, poi gli altri).
   ========================================================= */
const AV={dati:new Map(),corso:new Map(),T:[0,1,2,2,3,3,3]};
// [metallo, ferro, guarnizioni, cuoio, filo, legno, legno scuro, stoffa, stoffa 2, osso, scuro, gemma, chiaro]
const AVK=['acciaio','acciaio2','oro','cuoio','cuoio2','pelo','capelli','stoffa','stoffa2','osso','scuro','gemma','bianco'];
const AVP=[
 [0x868d97,0x565b64,0x9a7440,0x5a3f2a,0x3a2a20,0x7a5838,0x51361f,0x8a3a30,0x5a6a7a,0xd8cdb2,0x241f24,0xc8a860,0xe8e0cc],
 [0xa7b2bf,0x636e7b,0xc99a44,0x3f6a44,0x2a3a28,0x7a5434,0x4f3a22,0x3fae5c,0x2f7a4a,0xe6dcc6,0x1e2a22,0x7fe08a,0xf4f0e4],
 [0x7f9fd0,0x374e7e,0xb9c6dc,0x243a70,0x16264a,0x3c4c74,0x27345a,0x3a7ae0,0x2f5ab0,0xd8e8f8,0x141d33,0x5aa9ff,0xf0f6ff],
 [0x4d3b6e,0x2e2444,0xb48cff,0x43206a,0x241238,0x2c2040,0x1c1430,0x9a3ff0,0x6a2ab0,0xb8a8d0,0x120c1c,0xd79bff,0xe8dcff],
 [0xecd29a,0xb98838,0xf2ae34,0x9a2222,0x651414,0xf0e2c0,0xd0b078,0xe04a3a,0xc83a2a,0xfff4d8,0x3a2508,0xffe27a,0xffffff],
 [0xc22a40,0x3a1a24,0xf2b45a,0x2a1218,0x160a0e,0x3c2028,0x2a141a,0xff5470,0xa81e34,0xf0d8d0,0x18080c,0xff8a9a,0xffe4e4],
 [0xcfe2ee,0x6f9db8,0x8fdcec,0x2c5a8a,0x1a3a60,0xe8f2f8,0xb8ccd8,0x7ef9ff,0x58c8e0,0xffffff,0x1c3448,0x7ef9ff,0xffffff]];
WPAL.push({m:0xc22a40,mI:.4,s:0x3a1a24,g:0xf2b45a,gI:.8,w:0x3c2028,wd:0x2a141a,l:0x2a1218,wr:0x160a0e,c:0xff5470,b:0xf0d8d0,k:0x18080c},
 {m:0xf6fcff,mI:.4,s:0x8ab8d0,g:0xbff4ff,gI:.9,w:0xe8f2f8,wd:0xb8ccd8,l:0x2c5a8a,wr:0x1a3a60,c:0x7ef9ff,b:0xffffff,k:0x1c3448});   // Mitica e Divina non avevano colori: il modello falliva e restava un bastone
const avPal=(r,ec)=>{const P_={mt:{acciaio:.62,acciaio2:.5,oro:.6}};AVK.forEach((k,i)=>P_[k]=AVP[r][i]);if(ec!=null)P_.gemma=ec;return P_;};
// pezzo rigido: posizioni, normali, materiale e ombra; geometrie condivise
function avLeggi(j){const s=atob(j.m),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);const b=u.buffer,h=new Uint32Array(b,0,4),n=h[0],ni=h[1];let o=16;const q=new Int16Array(b,o,n*3);o+=n*6;const nr=new Int8Array(b,o,n*3);o+=n*3;
  const slot=new Uint8Array(b,o,n);o+=n;const sh=new Uint8Array(b,o,n);o+=n;o+=(4-o%4)%4;const idx=h[3]?new Uint32Array(b,o,ni):new Uint16Array(b,o,ni),pos=new Float32Array(n*3),nor=new Float32Array(n*3),hp=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){pos[i]=q[i]/12000*(j.s||1);nor[i]=nr[i]/127;hp[i]=pos[i]+nor[i]*.0085;}
  const A={pos:new THREE.BufferAttribute(pos,3),nor:new THREE.BufferAttribute(nor,3),idx:new THREE.BufferAttribute(idx,1)},hg=new THREE.BufferGeometry();hg.setAttribute('position',new THREE.BufferAttribute(hp,3));hg.setAttribute('normal',A.nor);hg.setIndex(new THREE.BufferAttribute(idx.slice(0,h[2]),1));hg.userData.keep=true;
  const L=[];for(let i=0;i<ni;i+=3)if(slot[idx[i]]===7)L.push(idx[i],idx[i+1],idx[i+2]);   // solo la lama: è lei che brilla
  const lg=new THREE.BufferGeometry();lg.setAttribute('position',A.pos);lg.setAttribute('normal',A.nor);lg.setIndex(L.length?L:Array.from(idx));lg.userData.keep=true;
  return {n,slot,sh,A,hg,lg,pal:j.c||{},col:new Map()};}
function avGeo(D,pal,k){let g=D.col.get(k);if(g)return g;const c=new Float32Array(D.n*4),C=EVS.map(s=>new THREE.Color(pal[s]==null?0xff00ff:pal[s])),M_=EVS.map(s=>pal.mt&&pal.mt[s]!=null?pal.mt[s]:EVM[s]||0);
  for(let i=0;i<D.n;i++){const s=D.slot[i],m=M_[s],q=m===1?1:D.sh[i]/200;c[i*4]=C[s].r*q;c[i*4+1]=C[s].g*q;c[i*4+2]=C[s].b*q;c[i*4+3]=m;}
  g=new THREE.BufferGeometry();g.setAttribute('position',D.A.pos);g.setAttribute('normal',D.A.nor);g.setAttribute('color',new THREE.BufferAttribute(c,4));g.setIndex(D.A.idx);g.userData.keep=true;if(D.col.size>30)D.col.clear();D.col.set(k,g);return g;}
function avCarica(tipo){if(!EV.on)return Promise.resolve();let p=AV.corso.get(tipo);if(p)return p;
  p=scarica('eroi/armi_'+tipo+'-'+EV.ver+'.json').then(j=>{for(const k in j.r)AV.dati.set(k,j.r[k]);avArrivate(tipo);return true;}).catch(e=>{AV.corso.delete(tipo);console.warn('armi non scaricate',tipo,e&&e.message);});AV.corso.set(tipo,p);return p;}
const avPezzo=n=>{const D=AV.dati.get(n);if(!D)return null;if(D.m){const d=avLeggi(D);AV.dati.set(n,d);return d;}return D;};
const avMat=(()=>{let m;return()=>{if(!m){m=bmMat();m.emissive.setHex(0xaebfe0);m.emissiveIntensity=.07;m.userData.keep=true;m.userData.baseE=m.emissive.clone();m.userData.baseI=.07;}return m;};})();
function avMesh(D,pal,k,par,mat){const m=new THREE.Mesh(avGeo(D,pal,k),mat||avMat()),h=new THREE.Mesh(D.hg,OUT);m.castShadow=true;m.receiveShadow=true;h.userData.skipOl=m.userData.skipOl=true;par.add(m);par.add(h);m.userData.hull=h;m.userData.vera=1;return m;}
// quando arrivano le forme, l'arma in mano si cambia da sola
function avArrivate(tipo){const prova=()=>{if(!hero||!G.weapon||G.weapon.type!==tipo||!hero.wpnF||hero.wpnF.userData.vera)return;if(P.atk||P.dead||P.spinT>0||G.state==='cine')return setTimeout(prova,150);attachWeapon();};prova();
  if(tipo==='nemici'){OPT.tpl.clear();for(const l of FPOOL.m.values())for(const p of l)disposeObj(p.root);FPOOL.m.clear();}
  for(const k in THUMB)delete THUMB[k];}
/* ---------- le armi del gioco ---------- */
const AV_TIP={spada:[-1.44,0],ascia:[-1.25,-.45],lancia:[-2.26,0],pugnali:[-.62,0],martello:[-1.25,0],falce:[-1.45,-1],katana:[-1.54,.06],pugni:[-.2,0],arco:[.6,0]};
for(const tipo in WNEW)WEAPONS[tipo].forEach((W,d)=>{const v=Math.max(0,WNEW[tipo].indexOf(d)),old=W.make;W.make=(g,K)=>{
  const r=Math.max(0,RARITY.indexOf(K.R)),D=EV.on&&avPezzo(tipo+v+'_'+AV.T[r]);if(!D){avCarica(tipo);return old(g,K);}
  const ec=K.gem?K.gem.color.getHex():null;avMesh(D,avPal(r,ec),r+'|'+ec,g);g.userData.vera=1;g.userData.vero={};g.userData.lama=D.lg;
  const t=AV_TIP[tipo];g.userData.tipZ=tipo==='spada'&&v===2?.25:tipo==='katana'&&v===3?.14:t[1];return t[0];};});
// luce delle rarità sulla lama scolpita: riflesso che corre e bordo acceso, senza coprire il metallo; dalla Leggendaria una fiamma sottile
const AVSH={};
function avShell(lv,c,c2,aura){const k=[lv,c,c2,aura].join('_');if(AVSH[k])return AVSH[k];const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{uT:WFX.t,uB:WFX.b,uLv:{value:lv},uA:{value:aura},uC:{value:new THREE.Color(c)},uC2:{value:new THREE.Color(c2)}},
  vertexShader:`uniform float uT,uA;varying vec3 vP,vN,vV;void main(){vP=position;vec3 p=position+normal*uA*(.35+.65*(.5+.5*sin(position.y*14.-uT*9.+position.z*11.)));vec4 mv=modelViewMatrix*vec4(p,1.);vN=normalMatrix*normal;vV=-mv.xyz;gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float uT,uB,uLv,uA;uniform vec3 uC,uC2;varying vec3 vP,vN,vV;
float h(float n){return fract(sin(n)*43758.5453);}float ns(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);float a=h(i.x+i.y*57.),b=h(i.x+1.+i.y*57.),c=h(i.x+(i.y+1.)*57.),d=h(i.x+1.+(i.y+1.)*57.);return mix(mix(a,b,f.x),mix(c,d,f.x),f.y);}
void main(){float fr=pow(1.-clamp(abs(dot(normalize(vN),normalize(vV))),0.,1.),2.5);float a;vec3 col;
 if(uA>.001){float n=ns(vec2((vP.z+vP.x)*9.,vP.y*6.+uT*3.));a=smoothstep(.35,.95,n)*(.10+.55*fr);col=mix(uC,uC2,n);}
 else{float sw=pow(max(0.,sin(vP.y*1.6+vP.z*1.2+uT*1.5)),60.);a=sw*(.35+.06*uLv)+fr*(.05+.07*uLv);col=mix(uC,vec3(1.),sw*.6);
  if(uLv>2.5){float n=ns(vec2((vP.z+vP.x)*10.,vP.y*7.+uT*.6))+.5*ns(vec2(vP.z*22.-uT*.3,vP.y*16.));a+=(1.-smoothstep(0.,.07,abs(n-.75)))*(.22+.08*sin(uT*3.));}}
 a*=1.+uB*1.2;gl_FragColor=vec4(col,clamp(a,0.,1.));}`});m.userData.keep=true;return AVSH[k]=m;}
const avCentro=lg=>{if(lg.userData.ce)return lg.userData.ce;const b=new THREE.Box3(),v=new THREE.Vector3(),I=lg.index,P=lg.attributes.position;for(let i=0;i<I.count;i++)b.expandByPoint(v.fromBufferAttribute(P,I.getX(i)));const s=b.getSize(new THREE.Vector3());return lg.userData.ce={c:b.getCenter(new THREE.Vector3()),d:Math.max(s.y,s.z)};};
function avFx(g,lg,par,w,y0,y1,raggio){const lv=w.rarity||0;let q=2;try{q=QL.lv;}catch(e){}const R=RARITY[lv],ec=w.effect?EFFECTS[w.effect].color:R.hex,add=(geo,mat,o)=>{const m=new THREE.Mesh(geo,mat);m.frustumCulled=false;m.renderOrder=o;m.userData.skipOl=true;par.add(m);return m;};
  if(lv>=1){if(!lg.userData.hull){lg.userData.hull=hullGeo(lg,.0035);lg.userData.hull.userData.keep=true;}add(lg.userData.hull,avShell(lv,ec,R.hex,0),4);if(lv>=4&&q>0)add(lg.userData.hull,avShell(lv,R.hex,ec,.034),5);}
  const n=q>0?[0,0,6,9,13,15,18][lv]:[0,0,3,4,6,7,8][lv],gl=lv>=3||raggio?1:0,tot=n+gl;if(!tot)return;const pic=raggio?.6:Math.min(1,.3+avCentro(lg).d*.8),P=lg.attributes.position,I=lg.index,pos=new Float32Array(tot*3),aS=new Float32Array(tot*3),aK=new Float32Array(tot);
  for(let i=0;i<n;i++){const k=I.getX(Math.floor(Math.random()*I.count));pos.set([P.getX(k),P.getY(k),P.getZ(k)],i*3);aS.set([.25+Math.random()*.5,Math.random(),(.06+Math.random()*.05+lv*.006)*pic],i*3);}
  if(gl){const c=avCentro(lg).c;pos.set([c.x,c.y,c.z],n*3);aS.set([0,0,pic*(raggio?.34+.05*lv:[0,0,0,.55,.8,.95,1.1][lv])],n*3);aK[n]=2;}
  const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pos,3));pg.setAttribute('aS',new THREE.BufferAttribute(aS,3));pg.setAttribute('aK',new THREE.BufferAttribute(aK,1));const pt=new THREE.Points(pg,wfxPtsMat(ec,raggio?ec:R.hex));pt.frustumCulled=false;pt.renderOrder=6;par.add(pt);}
const _waAv=wfxAdd;wfxAdd=function(g,w,list){if(g.userData.vera){const v=g.userData.lama;if(!v||list)return;const m=g.children.find(c=>c.userData.vera),par=new THREE.Group();par.position.copy(m.position);g.add(par);return avFx(g,v,par,w);}
  if((w.rarity||0)>4){const R4=RARITY[4];RARITY[4]=RARITY[w.rarity];try{return _waAv(g,Object.assign({},w,{rarity:4}),list);}finally{RARITY[4]=R4;}}return _waAv(g,w,list);};   // Mitica e Divina: gli effetti erano scritti solo fino alla Leggendaria
// catalizzatori: bracciale al polso e nucleo che gira nel palmo
const avTutto=D=>{const g=new THREE.BufferGeometry();g.setAttribute('position',D.A.pos);g.setAttribute('normal',D.A.nor);g.setIndex(D.A.idx);g.userData.keep=true;return g;};
const _wcAv=wfxCatalyst;wfxCatalyst=function(a,w){const v=w.v||0,r=w.rarity||0,T=AV.T[r],B=EV.on&&avPezzo('bastone'+v+'_'+T),N=EV.on&&avPezzo('nucleo'+v+'_'+T);if(!B||!N){avCarica('bastone');return _wcAv(a,w);}
  const g=a.g,rings=g.userData.rings||(g.userData.rings=[]),via=[];g.traverse(o=>{if(o.isMesh&&!rings.includes(o))via.push(o);});for(const m of via)if(m.parent)m.parent.remove(m);
  const oc=w.effect?EFFECTS[w.effect].color:((G.cls&&G.cls.fx)||0xb48cff),pal=avPal(r,oc),k=r+'|'+oc;avMesh(B,pal,k,g);g.userData.vera=1;g.userData.vero={};
  const H=new THREE.Group(),I=new THREE.Group();H.position.set(0,-.27,0);H.rotation.x=Math.PI/2;I.rotation.x=-Math.PI/2;H.add(I);g.add(H);const m=avMesh(N,pal,k,I);rings.push(H);
  avFx(g,N.lgT||(N.lgT=avTutto(N)),I,w,0,0,true);return m;};
/* ---------- le armi dei nemici ---------- */
const AVN={n_guard:'guard',n_archer:'archer',n_mage:'mage',n_knight:'knight',n_brute:'brute',n_shaman:'shaman',n_shade:'shade',n_minotaur:'minotaur',b_skelKing:'skelKing',b_bknight:'bknight',b_archmage:'archmage',b_shadeLord:'shadeLord',b_ogreKing:'ogreKing',b_minoKing:'minoKing'},
 AVNS={b_shadeLord:1.18,b_skelKing:1.05,b_minoKing:1.12,n_shade:1.1};
const _espAv=evSpoglia;evSpoglia=function(s,nome,pal){_espAv(s,nome,pal);const D=avPezzo('m_'+AVN[nome]+'_0');if(!D||!s.rig)return s;const tieni=new Set([s.orb,s.orbRing].filter(Boolean)),mat=bmMat();mat.emissive.setHex(0xaebfe0);mat.emissiveIntensity=.07;mat.userData.baseE=mat.emissive.clone();mat.userData.baseI=.07;s.mats.push(mat);
  s.rig.arms.forEach(a=>{const via=[];a.wr.traverse(o=>{if(o.isMesh&&!tieni.has(o))via.push(o);});if(!via.length)return;for(const m of via)if(m.parent)m.parent.remove(m);const g=new THREE.Group();g.scale.setScalar(AVNS[nome]||1);a.wr.add(g);avMesh(D,Object.assign({mt:{acciaio:.6,acciaio2:.5}},D.pal),'n',g,mat);});
  const C=s.orbit&&nome==='b_archmage'&&avPezzo('m_cranio_0');if(C){while(s.orbit.children.length)s.orbit.remove(s.orbit.children[0]);for(let i=0;i<3;i++){const a=i/3*TAU,g=new THREE.Group();g.position.set(Math.cos(a)*.9,0,Math.sin(a)*.9);g.rotation.y=Math.PI/2-a;s.orbit.add(g);avMesh(C,Object.assign({},C.pal),'n',g,mat);}}
  return s;};
if(EV.on){avCarica('nemici');setTimeout(async()=>{if(G.cls)await avCarica(G.cls.weapon);for(const id of STARTERS)await avCarica(CLASSES.find(c=>c.id===id).weapon);for(const c of CLASSES)if(isUnlocked(c))await avCarica(c.weapon);},1500);
  OPT.tpl.clear();FPOOL.m.clear();}
