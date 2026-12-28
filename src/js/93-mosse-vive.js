/* =========================================================
   MOSSE VIVE: pose dell'eroe, suoni propri e attacchi dei nemici con gli effetti nuovi
   - POSE: ogni mossa speciale ha la sua posa (braccia al cielo, colpo a terra, ruggito, mira...). Si sovrappone alla posa di
     sempre per la durata della mossa, con entrata e uscita morbide (hook in updHeroVisual, 11).
   - SUONI: audio/mosse-1.mp3 contiene un suono per mossa (programma: modelli/suoni/mosse_suoni.py, registrazioni CC0 di
     OpenGameArt e Kenney più strati sintetizzati). Si scarica alla prima mossa; finché non c'è si sentono i suoni di prima.
   - NEMICI E GUARDIANI: sfere, fiamme, ossa, frecce, onde a terra e meteore dei nemici prendono le forme nuove nel colore
     del nemico; anelli, colonne e fendenti (usati da guardiani, colpi finali, filmati) diventano quelli modellati.
   Le regole di gioco non cambiano: solo aspetto e suono.
   ========================================================= */

/* ---------- pose ---------- */
const MSP_K=['crouch','lean','twist','head','hF','kF','hB','kB','shF','elF','wrF','shB','elB'];
const MSP_POSE={
  cielo:[[0,{crouch:.18,shF:-.6,shB:-.6,elF:-.8,elB:-.8,lean:.15}],[.3,{crouch:0,shF:-2.9,shB:-2.8,elF:-.15,elB:-.15,lean:-.18,head:-.35}],[1,{crouch:0,shF:-2.8,shB:-2.7,elF:-.2,elB:-.2,lean:-.15,head:-.3}]],
  terra:[[0,{shF:-2.6,shB:-2.6,crouch:0}],[.25,{shF:-.3,shB:-.3,elF:-.2,elB:-.2,crouch:.45,lean:.45,hF:-1,kF:1.5,hB:.4,kB:1.2,head:.2}],[1,{shF:-.2,shB:-.2,elF:-.2,elB:-.2,crouch:.3,lean:.35,hF:-.9,kF:1.3,hB:.35,kB:1,head:.15}]],
  ruggito:[[0,{crouch:.2,lean:.35,shF:.2,shB:.2,elF:-1.4,elB:-1.4}],[.25,{crouch:.05,lean:-.35,shF:.9,shB:.9,elF:-1.1,elB:-1.1,head:-.5,hF:-.4,kF:.5,hB:.4,kB:.4}],[1,{crouch:.08,lean:-.25,shF:.8,shB:.8,elF:-1.2,elB:-1.2,head:-.4,hF:-.3,kF:.4,hB:.3,kB:.3}]],
  cura:[[0,{shF:-.4,shB:-.4}],[.35,{shF:-2.3,shB:-2.3,elF:-.4,elB:-.4,lean:-.12,head:-.3,crouch:.02}],[1,{shF:-2.2,shB:-2.2,elF:-.5,elB:-.5,lean:-.1,head:-.25}]],
  guardia:[[0,{}],[.2,{shB:-1.6,elB:-1.4,shF:-.8,elF:-1.3,crouch:.18,lean:.2,hF:-.7,kF:.9,hB:.6,kB:.5}],[1,{shB:-1.6,elB:-1.4,shF:-.8,elF:-1.3,crouch:.18,lean:.2,hF:-.7,kF:.9,hB:.6,kB:.5}]],
  pianta:[[0,{shF:-2.9,elF:-.2,shB:-2.8,lean:-.15}],[.33,{shF:-2.9,shB:-2.8,lean:-.2}],[.43,{shF:-.4,shB:-.4,elF:-.1,crouch:.5,lean:.5,hF:-1.1,kF:1.6,hB:.5,kB:1.3}],[1,{shF:-.4,shB:-.5,crouch:.42,lean:.42,hF:-1,kF:1.5,hB:.45,kB:1.2}]],
  avanti:[[0,{shF:-.6,shB:-.4,elF:-1.6,elB:-1.6,crouch:.15,lean:-.05}],[.25,{shF:-1.6,shB:-1.45,elF:-.05,elB:-.1,lean:.3,crouch:.08,hF:-.8,kF:.7,hB:.7,kB:.4}],[1,{shF:-1.55,shB:-1.4,elF:-.1,elB:-.15,lean:.25,crouch:.08,hF:-.7,kF:.6,hB:.6,kB:.35}]],
  raccogli:[[0,{shF:-.6,shB:-.4,elF:-1.6,elB:-1.6,crouch:.15}],[.25,{shF:-1.6,shB:-1.45,elF:-.05,elB:-.1,lean:.3,crouch:.08}],[.45,{shF:-1.6,shB:-1.45,elF:-.05,elB:-.1,lean:.3,crouch:.08}],[.7,{shF:.5,shB:.5,elF:-1.6,elB:-1.6,lean:-.25,crouch:.15,head:-.3}],[1,{shF:.4,shB:.4,elF:-1.5,elB:-1.5,lean:-.2,crouch:.12,head:-.25}]],
  supernova:[[0,{}],[.1,{crouch:.32,shF:-1,shB:-1,elF:-2.3,elB:-2.3,head:.35,lean:.25,hF:-.8,kF:1,hB:.5,kB:.8}],[.5,{crouch:.4,shF:-1.1,shB:-1.1,elF:-2.4,elB:-2.4,head:.4,lean:.3,hF:-.9,kF:1.2,hB:.5,kB:.9}],[.6,{crouch:0,shF:-2.9,shB:-2.9,elF:-.1,elB:-.1,lean:-.3,head:-.4}],[1,{shF:-2.6,shB:-2.6,elF:-.2,elB:-.2,lean:-.2,head:-.3}]],
  slam3:[[0,{shF:-2.9,shB:-2.8,lean:-.2}],[.11,{shF:-.3,shB:-.4,crouch:.45,lean:.45,hF:-1,kF:1.5,hB:.45,kB:1.2}],[.22,{shF:-2.6,shB:-2.5,crouch:.1,lean:-.1}],[.33,{shF:-2.9,shB:-2.8,lean:-.2}],[.44,{shF:-.3,shB:-.4,crouch:.48,lean:.5,hF:-1,kF:1.5,hB:.45,kB:1.2}],
    [.56,{shF:-2.6,shB:-2.5,crouch:.1,lean:-.1}],[.67,{shF:-2.9,shB:-2.8,lean:-.25}],[.78,{shF:-.2,shB:-.3,crouch:.55,lean:.55,hF:-1.1,kF:1.7,hB:.5,kB:1.3}],[1,{shF:-.3,shB:-.4,crouch:.4,lean:.4,hF:-1,kF:1.4,hB:.45,kB:1.1}]],
  mira:[[0,{shF:-1.4,elF:-.1,shB:-1.3,elB:-.4}],[.28,{shF:-1.57,elF:0,shB:-1.5,elB:-2.3,lean:-.1,twist:.3,hF:-.6,kF:.5,hB:.6,kB:.3}],[.32,{shF:-1.57,elF:0,shB:-1.5,elB:-2.3,lean:-.1,twist:.3,hF:-.6,kF:.5,hB:.6,kB:.3}],[.45,{shF:-1.57,elF:0,shB:-.5,elB:-.3,lean:.05,twist:.1,hF:-.6,kF:.5,hB:.6,kB:.3}],[1,{shF:-1.4,elF:-.1,shB:-.6,elB:-.4,hF:-.5,kF:.4,hB:.5,kB:.3}]],
  mira_cielo:[[0,{shF:-1.8,shB:-1.7}],[.3,{shF:-2.5,elF:0,shB:-2.4,elB:-2.3,lean:-.3,head:-.4,twist:.2}],[.5,{shF:-2.5,elF:0,shB:-1.2,elB:-.3,lean:-.2,head:-.35}],[1,{shF:-2.3,shB:-1.1,lean:-.15,head:-.3}]],
  ampio:[[0,{shF:-2.9,elF:-.3,twist:-.4,lean:-.15}],[.25,{shF:-.2,elF:0,twist:.5,lean:.5,crouch:.25,hF:-1,kF:1.2,hB:.7,kB:.6}],[1,{shF:-.3,elF:-.1,twist:.4,lean:.4,crouch:.2,hF:-.9,kF:1.1,hB:.6,kB:.5}]],
  spinta:[[0,{shF:-1.2,elF:-1.8,shB:-1.1,elB:-1.8,crouch:.2,lean:-.1}],[.2,{shF:-1.57,elF:0,shB:.7,elB:-.3,lean:.55,crouch:.2,hF:-1.1,kF:1.1,hB:.9,kB:.4}],[1,{shF:-1.5,elF:-.1,shB:.6,elB:-.3,lean:.45,crouch:.18,hF:-1,kF:1,hB:.8,kB:.4}]],
};
const MSP_MOSSA={scudo:['guardia',0.65],bastione:['pianta',0.78],furia:['ruggito',0.85],terremoto:['slam3',1.05],pioggialance:['cielo',0.78],meteora:['cielo',1.04],palla:['spinta',0.52],
  lanciaghiaccio:['spinta',0.45],nova:['terra',0.72],bufera:['cielo',0.91],catena:['avanti',0.59],tempestafulmini:['cielo',1.3],spine:['terra',0.65],rigenera:['cura',1.04],orso:['ruggito',0.91],
  stelle:['avanti',0.59],gravita:['avanti',0.78],supernova:['supernova',1.23],ossa:['avanti',0.45],raccolto:['raccogli',0.91],nube:['avanti',0.65],lucesacra:['cura',0.91],giudizio:['spinta',0.52],
  scudodivino:['cura',1.17],pioggiafrecce:['mira_cielo',0.65],colpopreciso:['mira',0.65],vuoto:['ampio',0.59],palmo:['spinta',0.59],fumogeno:['terra',0.52]};
let msInPosa=()=>P.mossaId!=null&&G.time-P.mossaT0<P.mossaDur;
function msPosa(t){if(!msInPosa())return;const K=MSP_POSE[P.mossaId];if(!K)return;const u=clamp((G.time-P.mossaT0)/P.mossaDur,0,1);
  let i=0;while(i<K.length-2&&u>K[i+1][0])i++;const a=K[i],b=K[i+1]||a,s=b[0]>a[0]?clamp((u-a[0])/(b[0]-a[0]),0,1):1,e=s*s*(3-2*s);
  const w=Math.min(1,u/.08)*Math.min(1,(1-u)/.15);
  for(const k of MSP_K){const va=a[1][k],vb=b[1][k];if(va==null&&vb==null)continue;const v=lerp(va==null?t[k]:va,vb==null?t[k]:vb,e);t[k]=lerp(t[k],v,w);}}

/* ---------- suoni ---------- */
// dove comincia e quanto dura il suono di ogni mossa in audio/mosse-1.mp3 (lo scrive modelli/suoni/mosse_suoni.py)
const SBM={"scudo":[0.11,2.0],"carica":[2.17,1.9],"bastione":[4.13,2.85],"furia":[7.0399,2.1517],"turbine":[9.2517,2.4874],"terremoto":[11.799,2.9813],"drago":[14.8404,2.0184],"giavellotto":[16.9188,1.4458],"pioggialance":[18.4246,1.8],"ombra":[20.2846,1.9207],"ventaglio":[22.2653,1.524],"mille":[23.8492,2.2925],"palla":[26.2017,1.8],"meteora":[28.0617,3.01],"fenice":[31.1317,3.29],"lanciaghiaccio":[34.4816,1.5],"nova":[36.0416,2.3],"bufera":[38.4016,4.0],"catena":[42.4616,1.6],"lampo":[44.1215,1.5],"tempestafulmini":[45.6815,3.5],"spine":[49.2415,1.7585],"rigenera":[51.06,2.9],"orso":[54.02,2.879],"stelle":[56.959,1.8],"gravita":[58.819,3.9],"supernova":[62.779,3.9],"ossa":[66.7389,1.3],"raccolto":[68.0989,3.1112],"nube":[71.2701,3.0],"lucesacra":[74.3301,3.3408],"giudizio":[77.7309,1.62],"scudodivino":[79.4109,3.8],"raffica":[83.2709,1.6263],"pioggiafrecce":[84.9572,2.33],"colpopreciso":[87.3471,1.65],"iaido":[89.0571,1.9661],"tempestalame":[91.0832,2.5983],"vuoto":[93.7416,2.1399],"palmo":[95.9415,1.5],"centopugni":[97.5015,2.3649],"ascesa":[99.9264,1.7832],"shuriken":[101.7696,1.4384],"fumogeno":[103.268,2.2],"sostituzione":[105.528,1.874]};
const MSS={b:null,o:0,load:false};
function msSuoniCarica(){if(MSS.load||!AU.ctx)return;MSS.load=true;audF('mosse').then(a=>audD(a,isTouch?32000:44100)).then(b=>{const d=b.getChannelData(0),n=Math.min(d.length,b.sampleRate*.5|0);
  let i=0;while(i<n&&Math.abs(d[i])<.4)i++;MSS.o=i<n?i/b.sampleRate:0;MSS.b=b;}).catch(e=>{MSS.load=false;setTimeout(()=>{},0);console.warn('suoni mosse non caricati',e);});}
function msSuona(id){if(!MSS.b||!audioOk())return false;const L=SBM[id];if(!L)return false;try{const c=AU.ctx,s=c.createBufferSource(),g=c.createGain();s.buffer=MSS.b;g.gain.value=.95;
  s.connect(g);g.connect(AU.sfx);s.start(c.currentTime,L[0]+MSS.o,L[1]);return true;}catch(e){return false;}}
// il suono della mossa sostituisce quello generico del lancio e i rumori che la mossa faceva partire subito
const _absMv=absnd;absnd=function(n){try{if(audioOk())msSuoniCarica();}catch(e){}const ab=G.cls&&G.cls[['','ability','ability2','ability3'][n]];
  if(ab&&!(typeof SPEC!=='undefined'&&SPEC.on)&&msSuona(ab.id)){MSS.ora=ab.id;try{if(fxRec())fxPush(['S',ab.id]);}catch(e){}return;}MSS.ora=null;return _absMv.apply(this,arguments);};
const _daMv=doAbility;doAbility=function(id){const zitto=MSS.ora===id;MSS.ora=null;
  P.msN=id;P.msS=G.time;P.msC=((P.msC||0)+1)%1000;   // quale mossa e da quando: la leggono le clip (74b-animazioni.js)
  const mp=MSP_MOSSA[id];if(mp){P.mossaId=mp[0];P.mossaT0=G.time;P.mossaDur=mp[1];}
  if(!zitto)return _daMv.apply(this,arguments);const s0=sfx;sfx=function(){};try{return _daMv.apply(this,arguments);}finally{sfx=s0;}};

/* ---------- nemici e guardiani ---------- */
const MS_PALC=new Map();
function msPalCol(h){h=h==null?0xb48cff:h;let p=MS_PALC.get(h);if(p)return p;const c=new THREE.Color(h),d=c.clone().multiplyScalar(.22),w=c.clone().lerp(new THREE.Color(0xffffff),.75);
  p=[d.getHex(),c.getHex(),w.getHex()];MS_PALC.set(h,p);return p;}
const MS_NEMICO_FRECCIA=[0x200000,0xff4030,0xffe0c0];
function msLookNemico(o){const k=o.kind,sz=o.sz||1,c=o.col!=null?o.col:o.tint;
  if(k==='bolt'||k==='orb'){const pal=msPalCol(c!=null?c:(k==='orb'?0xb46cff:0xb48cff)),n=mkF('cometa_nucleo',pal,{rip:[2,2],vel:[-1,.6],cal:1.25,int:1.15}),cu=mkF('cometa_cuore',pal,{rip:[2.4,1],vel:[-3.2,.3],cal:.9});
    if(n)n.scale.setScalar(.75);if(cu)cu.scale.setScalar(.55);const g=msProjGruppo([cu,n],(k==='orb'?.85:.75)*sz,0);if(g&&k==='orb')o.halo=new THREE.Mesh();return g;}
  if(k==='fire')return msCometa(MS_PAL.fuoco,.42*sz);
  if(k==='meteor')return msMeteoraProj(MS_PAL.fuoco,1.2);
  if(k==='bone')return msProjGruppo([mkS('lama','osso',{glow:.5})],1.1,-16);
  if(k==='arrow')return msProjGruppo([mkF('freccia',MS_NEMICO_FRECCIA,{rip:[3,1],vel:[-3,0],cal:1.1})],.95,0);
  if(k==='knife')return msProjGruppo([mkF('pugnale',MS_NEMICO_FRECCIA,{rip:[2,1],vel:[-3,0],cal:1.2})],1,0);
  if(k==='wave')return msProjGruppo([mkF('fendente',msPalCol(c!=null?c:0xff4a4a),{rip:[2.5,1],vel:[-3.5,0],cal:1.3})],(sz||2)*.9,0);
  if(k==='sonic'){const w=mkF('onda',msPalCol(c!=null?c:0xc08aff),{rip:[1,4],vel:[-1.5,.1],int:1.2});if(w){w.rotation.z=Math.PI/2;w.scale.setScalar(.9);}return msProjGruppo([w],1.1,0);}
  return null;}
function msLookOnda(o){const pal=o.owner==='p'?msPalDi(G.cls):msPalCol(o.tint!=null?o.tint:0xffa64a),c=mkF('corona',pal,{rip:[1.3,2.5],vel:[-3,.2],cal:1.05}),f=mkF('fiammella',pal,{rip:[1.4,1.2],vel:[-2.4,.2]});
  if(!c)return null;const s=o.scl||1;c.scale.set(.42*s,.75*s,.35*s);c.position.y=-.5;if(f){f.scale.set(.6*s,.9*s,.6*s);f.position.y=-.5;}const g=new THREE.Group();g.add(c);if(f)g.add(f);
  const mats=[c.material];if(f)mats.push(f.material);g.userData.anima=dt=>{for(const m of mats)m.uniforms.uT.value+=dt;c.rotation.y+=dt*3;const k=1+Math.sin(G.time*25)*.06;g.scale.set(k,1/k,k);};
  g.userData.via=()=>{for(const m of mats)m.dispose();};return g;}
const _msProjMv=msProiettile;msProiettile=function(o){if(!msTutto())return null;
  if(o.kind==='shock'){const g=msLookOnda(o);if(!g)return null;o.fxa=msProjAnima;o.onVia=g.userData.via;return g;}
  if(o.owner==='e'){if(o.kind==='glob')return null;const g=msLookNemico(o);if(!g)return null;o.fxa=msProjAnima;o.onVia=g.userData.via;return g;}
  return _msProjMv(o);};

/* ---------- anelli, colonne e fendenti di tutto il gioco ---------- */
function msAnello(x,y,z,col,r,dur,vert,ry){const w=mkF('onda',msPalCol(col),{rip:[1,4],vel:[-1.4,.1],int:1.25,cal:1.1});if(!w)return null;w.position.set(x,y,z);
  if(vert){w.rotation.order='YXZ';w.rotation.y=ry==null?Math.PI/2:ry;w.rotation.x=Math.PI/2;}
  return msVivi(w,dur||.5,(w,k)=>{const s=.15+r*(1-Math.pow(1-k,3));w.scale.set(s,1,s);msU(w,'uA',(1-k)*(1-k)*1.1);});}
function msColonna(x,y,z,col,r,h,dur){const pal=msPalCol(col),c=mkF('cometa_fiamma',pal,{rip:[2,1],vel:[-3,.25],cal:1.1});if(!c)return null;c.rotation.z=-Math.PI/2;c.position.set(x,y-.2,z);
  return msVivi(c,dur||.6,(c,k)=>{const w=r*(k<.15?k/.15:1-.6*(k-.15)/.85)*1.4;c.scale.set(Math.max(.1,h/3.1)*easeOutQuart(Math.min(1,k*3)),w,w);msU(c,'uDis',Math.max(0,(k-.4)/.6)*1.2);});}
function msTaglio(x,y,z,col,r,ry,rz,dur){const m=mkF('fendente',msPalCol(col),{rip:[2,1],vel:[-3,0],cal:1.3,int:1.1});if(!m)return null;m.position.set(x,y,z);m.rotation.order='YXZ';m.rotation.y=ry||0;m.rotation.z=rz||0;
  return msVivi(m,dur||.3,(m,k)=>{m.scale.setScalar(r*(.7+.4*easeOutQuart(k)));msU(m,'uDis',k*1.15);});}
for(const [nome,nuova,codice] of [['fxRing',msAnello,'r'],['fxPillar',msColonna,'p'],['fxSlash',msTaglio,'h']]){
  const avvolgi=f=>function(){if(msTutto()){const r=nuova.apply(this,arguments);if(r)return r;}return f.apply(this,arguments);};
  if(nome==='fxRing')fxRing=avvolgi(fxRing);else if(nome==='fxPillar')fxPillar=avvolgi(fxPillar);else fxSlash=avvolgi(fxSlash);
  if(typeof FXF!=='undefined'&&FXF[codice])FXF[codice]=avvolgi(FXF[codice]);}
const _ufMv=updFloor;updFloor=function(dt){_ufMv(dt);try{if(audioOk())msSuoniCarica();}catch(e){}};
