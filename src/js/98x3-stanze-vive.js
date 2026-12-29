/* =========================================================
   STANZE CHE SI USANO (piani 1-100): nelle Cantine piattaforme e oggetti sono messi a mano, pensati insieme alle ondate; dall'11 in su si
   dispongono da soli, sempre uguali per lo stesso piano, e ogni zona ha il suo oggetto. Oggetti nuovi oltre a barili, lampadari e spuntoni:
   - botte: colpita rotola, cade dalle piattaforme e travolge chi trova; al muro si sfascia
   - farina: colpito il sacco, chi è nella nuvola resta accecato
   - bombarda (Armeria): spara una palla che attraversa la stanza · libreria (Biblioteca): cade in avanti
   - spore (Serra): addormentano · candelabro (Cripta): caduto, lascia una striscia di fuoco
   - crogiolo (Fucina): versa metallo fuso · cristalli (Ghiaccio): congelano · meteorite (Osservatorio): pioggia di stelle
   - colonna (Sala del trono): cade e schiaccia · parafulmine (Vetta): il fulmine prende tutti intorno
   ========================================================= */
// p: piattaforme [centro, altezza, larghezza] · h: oggetti [tipo, x, altezza]
const VIV_S=[null,
 {p:[[-10,3,7],[8,3,7]],h:[['botte',8,3],['farina',-2]]},
 {p:[[-3,3,9]],h:[['farina',-14],['barile',11],['botte',-3,3]]},
 {p:[[-15,3,6],[-8,5.6,6],[6,3,7]],h:[['botte',-8,5.6],['lampadario',15],['farina',1]]},
 {p:[[-13,3,6],[10,3,6]],h:[['spuntoni',-2],['barile',17],['farina',-20]]},null,
 {p:[[-17,3,6],[-7,3,6],[7,3,6]],h:[['lampadario',0],['botte',7,3],['barile',-23]]},
 {p:[[-13,3,5],[-6,5.6,6],[3,3,6],[14,3,5]],h:[['botte',-6,5.6],['spuntoni',8.5],['lampadario',-19]]},
 {p:[[-16,3,7],[9,3,8]],h:[['farina',-5],['spuntoni',1.5],['barile',18],['barile',-22]]},
 {p:[[-19,3,5],[-10,5.6,6],[0,3,6],[9,5.6,6],[17,3,5]],h:[['botte',9,5.6],['spuntoni',-14],['barile',5],['farina',-24]]},null];
/* dall'11 al 100: la stanza si compone da sola, con un caso tutto suo per piano (resta uguale ogni volta che ci torni) */
const VIV_T=[[[-11,3,6],[7,3,7]],[[-15,3,6],[-8,5.6,6],[8,3,7]],[[-3,3,9]],[[-17,3,6],[-6,3,6],[6,3,6]],[[-13,3,5],[-6,5.6,6],[2,3,6],[14,3,5]],[[-18,3,6],[-1,3,7],[6,5.6,6],[13,3,5]],[[-14,3,7],[10,3,7]],[[-19,3,5],[-10,5.6,6],[0,3,6],[9,5.6,6],[17,3,5]]];
const VIV_Z=['farina','bombarda','libreria','spore','candelabro','crogiolo','cristalli','meteorite','colonna','parafulmine'],VIV_K=new Set(['botte',...VIV_Z]),VIV_C={};
function vivStanza(f){if(f<=10)return VIV_S[f];if(f>OND.FINO||isBossFloor(f)||isSafeFloor(f))return null;if(VIV_C[f])return VIV_C[f];
  return VIV_C[f]=withSeed(70001+f*37,()=>{const zi=zoneIndex(f),mio=VIV_Z[zi],p=VIV_T[(f*3+zi)%VIV_T.length],h=[],libero=(x,d)=>x>-HALF+5&&x<GATE_X-5&&h.every(q=>Math.abs(q[1]-x)>d),sotto=x=>p.some(([c,,w])=>Math.abs(c-x)<w/2+1.3);
    const metti=(k,ok)=>{for(let i=0;i<60;i++){const x=Math.round(rand(-HALF+5,GATE_X-5)*2)/2;if(libero(x,4)&&(!ok||ok(x))){h.push([k,x]);return true;}}return false;};
    const alto=/^(libreria|crogiolo|colonna|parafulmine)$/.test(mio),okM=x=>(!alto||!sotto(x))&&(mio!=='crogiolo'||Math.abs(x-MX(CNT.NX))>3.4);metti(mio,okM);
    if(Math.random()<.65){const q=pick(p);if(libero(q[0],3.4))h.push(['botte',q[0],q[1]]);}
    metti('spuntoni');if(Math.random()<.55)metti('lampadario',x=>!sotto(x)&&Math.abs(x-MX(CNT.NX))>3.4);metti('barile');if(f>25&&Math.random()<.6)metti(Math.random()<.5?mio:'barile',okM);
    return {p,h};});}
/* un filo di luce ai piedi degli oggetti che si possono usare: non si confondono con l'arredo */
const VLU={};function vivLuce(h,dt){if(h.state!==0){if(h.lu){h.lu.visible=false;}return;}if(!h.lu){if(!VLU.g){VLU.g=new THREE.RingGeometry(.80,1,40);VLU.m=new THREE.MeshBasicMaterial({color:0xffd27a,transparent:true,opacity:.5,depthWrite:false,blending:THREE.AdditiveBlending});VLU.g.userData.keep=VLU.m.userData.keep=true;}
    const l=h.lu=new THREE.Mesh(VLU.g,VLU.m);l.rotation.x=-Math.PI/2;l.userData.skipOl=true;l.position.set(h.x,(h.base||0)+.05,h.k==='libreria'?-1.9:h.g.position.z);l.scale.set(h.k==='libreria'?1.7:1.15,.62,1);levelGroup.add(l);}
  VLU.m.opacity=.38+.22*Math.sin(G.time*3);}
const _blViv=buildLevel;buildLevel=function(f){const S_=vivStanza(f);if(!S_||G.tutorial||G.pvp||G.horde||SPEC.on||(FERRO&&T2.on))return _blViv.apply(this,arguments);
  const era=PRESETS.slice(),mio=S_.p.map(([x,y,w])=>[t2X(x),y,w]);for(let i=0;i<PRESETS.length;i++)PRESETS[i]=mio;try{return _blViv.apply(this,arguments);}finally{for(let i=0;i<era.length;i++)PRESETS[i]=era[i];}};
const _phViv=planHazards;planHazards=function(f){const L=_phViv.apply(this,arguments),S_=vivStanza(f);if(!S_||!vivo())return L;
  const via=[];if(AVV.q&&AVV.q.x!=null&&G.event)via.push(AVV.q.x);if(merchant)via.push(merchant.x);
  const M=S_.h.filter(([,x])=>via.every(u=>Math.abs(u-x)>3.6));for(const q of L)if(q[0]==='muro'&&M.every(([,x])=>Math.abs(x-q[1])>3))M.push(q);return M;};
/* ---------- la botte ---------- */
function botteCrea(x,y){y=+y||0;const g=new THREE.Group(),r=new THREE.Group();g.position.set(x,y+.62,-.25);levelGroup.add(g);g.add(r);const M=hzMats(),le=toon(0x9a6438),le2=toon(0x6e4426);
  const L=new THREE.LatheGeometry([[0,-.62],[.44,-.62],[.52,-.40],[.60,-.14],[.60,.14],[.52,.40],[.44,.62],[0,.62]].map(q=>new THREE.Vector2(q[0],q[1])),20),c=geoO(L,le,0,0,0,r,.5);c.rotation.x=Math.PI/2;
  for(const z of [-.42,0,.42])mesh(new THREE.TorusGeometry(z?.525:.605,.036,6,26),M.iron,0,0,z,r);
  for(const s of [-1,1]){for(let i=-1;i<2;i++)mesh(new THREE.BoxGeometry(.03,.80-Math.abs(i)*.14,.02),le2,i*.24,0,s*.632,r,true);mesh(new THREE.CylinderGeometry(.07,.07,.04,10),M.band,0,.20,s*.64,r,true).rotation.x=Math.PI/2;}
  for(const s of [-1,1]){const k=mesh(rbox(.22,.14,.9,.03),le2,s*.40,-.55,0,g);k.rotation.z=-s*.35;k.userData.cuneo=1;}
  return {k:'botte',x,g,r,y:y+.62,base:y,state:0,vx:0,vy:0,hit:new Set(),t:0};}
function botteVia(h,dir,by){h.state=1;h.by=by;h.vx=dir*11;h.vy=2.5;h.t=0;sfx('hit');sfx('roll' in SFX?'roll':'slam');for(const c of h.g.children.slice())if(c.userData.cuneo)h.g.remove(c);burst(h.x,h.y-.5,0xb9ad98,8,3,1);}
function botteRompi(h){h.state=2;levelGroup.remove(h.g);shake(.3);sfx('slam');sfx('eqRotto');burst(h.x,h.y,0x9a6438,26,8,4,.6);burst(h.x,h.y,0x5a1a2a,18,6,4,.5);fxRing(h.x,h.y-.5,.1,0xd8a060,2.2,.4);}
function botteTick(h,dt){if(h.state!==1)return;h.t+=dt;h.vy+=GRAV*dt;const s=Math.sign(h.vx),v0=h.y;h.x+=h.vx*dt;h.y+=h.vy*dt;let g=0;for(const q of G.solids)if(h.x>q.x1&&h.x<q.x2&&q.y2<=v0-.62+.12&&q.y2>g)g=q.y2;
  if(h.y<=g+.62){if(h.vy<-9){shake(.14);sfx('land');burst(h.x,g+.1,0xb9ad98,10,4,1);}h.y=g+.62;h.vy=h.vy<-9?-h.vy*.28:0;}
  h.g.position.set(h.x,h.y,-.25);h.r.rotation.z-=h.vx*dt/.6;if(Math.random()<.4)burst(h.x-s*.5,h.y-.55,0xb9ad98,1,1.5,.8,.2);
  hzDamage(h.x,h.y,.85,e=>{if(h.hit.has(e))return;h.hit.add(e);G.hitstop=Math.max(G.hitstop,.04);if(e.scudoG)scudoVia(e);hzHit(e,e.type==='boss'?weaponDamage()*2.5:Math.max(weaponDamage()*2.2,e.maxHp*.35),s,{kb:12,ky:9,hs:.5,stun:.8});if(h.hit.size===3)popNum(h.x,h.y+2,'Birilli!','crit');},h.by);
  for(const o of G.haz)if(o!==h&&o.k==='barile'&&o.state===0&&h.y<1.4&&Math.abs(o.x-h.x)<1.1){hzTrigger(o,null,h.by,true);botteRompi(h);return;}
  if(h.x<-HALF+1.1||h.x>GATE_X-1.2||h.t>5)botteRompi(h);}
/* ---------- la farina ---------- */
// le nuvole: colore degli sbuffi, colore della nuvola, scritta, quanto fermano
const VNU={farina:{m:'cantine.farina',k:1.05,c:[0xfff6e4,0xe4d6bc],a:0xfff2d8,n:0xffffff,t:'Accecato',s:2.2},spore:{m:'z_serra.fungoni',k:.92,c:[0xb8f07a,0x7ac04a],a:0xb8f07a,n:0x9ade5a,t:'Addormentato',s:2.8},cristalli:{m:'z_ghiaccio.cristalli',k:.85,c:[0xe8f8ff,0x8fdcff],a:0xa8e4ff,n:0x9adcff,t:'Congelato',s:2.4,gelo:1}};
function farinaCrea(x,k){const V=VNU[k||'farina'];const g=new THREE.Group();g.position.set(x,0,-.55);levelGroup.add(g);arr(g,V.m,{k:V.k});return {k:k||'farina',x,g,state:0,t:0,ciechi:new Set()};}
function farinaScoppia(h,by){h.state=1;h.t=2.6;h.by=by;levelGroup.remove(h.g);sfx('boom');shake(.18);const x=h.x;if(!SCB.pronto&&CV_PAL.scoppio)scPrepara();
  for(let i=0;i<5;i++)burst(x+rand(-1,1),rand(.6,2.2),VNU[h.k].c[i%2],12,6,3,-.02);fxRing(x,.2,.1,VNU[h.k].a,4.2,.55);farinaNube(h);}
const FAR={g:null,m:null};
function farinaNube(h){if(!FAR.m){const [c,q]=cv(64,64),a=q.createRadialGradient(32,32,3,32,32,31);a.addColorStop(0,'rgba(255,248,232,.95)');a.addColorStop(.6,'rgba(244,232,208,.6)');a.addColorStop(1,'rgba(240,226,200,0)');q.fillStyle=a;q.fillRect(0,0,64,64);FAR.m=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,opacity:.8,depthWrite:false});FAR.m.userData.keep=true;FAR.m.map.userData={keep:true};FAR.g=new THREE.PlaneGeometry(3.2,3.2);FAR.g.userData.keep=true;}
  const n=h.nu=new THREE.Group();n.position.set(h.x,0,0);levelGroup.add(n);n.userData.m=FAR.m.clone();n.userData.m.color.setHex(VNU[h.k].n);n.userData.m.userData={keep:false};for(let i=0;i<7;i++){const q=new THREE.Mesh(FAR.g,n.userData.m);q.position.set(rand(-2.5,2.5),rand(.7,2.5),rand(.3,.9));q.scale.setScalar(rand(.7,1.15));q.userData.skipOl=true;q.renderOrder=6;n.add(q);}}
function farinaTick(h,dt){if(h.state!==1)return;h.t-=dt;const u=h.t/2.6;if(h.nu){h.nu.userData.m.opacity=.72*Math.min(1,u*1.6);h.nu.scale.set(1+(1-u)*.35,1+(1-u)*.2,1);h.nu.children.forEach((q,i)=>{q.rotation.z+=dt*(i%2?.3:-.25);});}
  if(h.t>1)hzDamage(h.x,1.2,3.3,e=>{if(h.ciechi.has(e))return;h.ciechi.add(e);if(e.type==='boss')return;e.cura=e.salto=null;const V=VNU[h.k];cbStordisci(e,V.s);if(V.gelo){e.slowT=Math.max(e.slowT,5);hzHit(e,Math.max(weaponDamage(),e.maxHp*.12),Math.sign(e.x-h.x)||1,{kb:0,ky:0,hs:.05});}popNum(e.x,e.y+e.h+.5,V.t,'info');},h.by);
  if(h.t<=0){h.state=2;if(h.nu){levelGroup.remove(h.nu);h.nu=null;}}}
/* ---------- Armeria: la bombarda ---------- */
function bombCrea(x){const g=new THREE.Group(),d=x<-2?1:-1;g.position.set(x,0,-.55);g.rotation.y=d>0?0:Math.PI;levelGroup.add(g);arr(g,'z_armeria.bombarda',{k:.95});return {k:'bombarda',x,g,d,state:0,t:0,hit:new Set()};}
function bombSpara(h,by){h.state=1;h.t=.45;h.by=by;sfx('fuse');}
function bombTick(h,dt){if(h.state===1){h.t-=dt;if(Math.random()<.8)burst(h.x-h.d*.5,1.25,0xffc35a,1,2,2,.2);if(h.t>0)return;h.state=2;h.t=0;h.bx=h.x+h.d*1.1;sfx('boom');shake(.35);burst(h.bx,1.15,0xffc35a,22,9,2,.2);burst(h.bx,1.15,0x8a8279,20,5,3,-.05);
    const m=h.pal=new THREE.Mesh(boltGeo,new THREE.MeshBasicMaterial({color:0x26242c}));m.scale.setScalar(2.1);levelGroup.add(m);}
  if(h.state!==2)return;h.t+=dt;h.g.position.x=h.x-h.d*.35*Math.exp(-h.t*5);h.bx+=h.d*27*dt;h.pal.position.set(h.bx,1.0,0);if(Math.random()<.9)burst(h.bx-h.d*.4,1.0,0xb9ad98,2,1.5,.6,0);
  hzDamage(h.bx,1.0,1.0,e=>{if(h.hit.has(e))return;h.hit.add(e);G.hitstop=Math.max(G.hitstop,.04);if(e.scudoG)scudoVia(e);hzHit(e,e.type==='boss'?weaponDamage()*3:Math.max(weaponDamage()*2.6,e.maxHp*.40),h.d,{kb:13,ky:8,hs:.5,stun:.8});if(h.hit.size===3)popNum(h.bx,3,'Birilli!','crit');},h.by);
  if(h.bx<-HALF+1||h.bx>GATE_X-1){h.state=3;levelGroup.remove(h.pal);h.pal.material.dispose();shake(.25);sfx('slam');burst(h.bx,1,0x8a8279,22,7,3,.4);}}
/* ---------- Biblioteca: la libreria che cade in avanti ---------- */
function libCrea(x){const g=new THREE.Group();g.position.set(x,0,-2.55);levelGroup.add(g);arr(g,'z_biblioteca.scaffalone',{k:.92});g.rotation.z=.035;return {k:'libreria',x,g,state:0,t:0};}
function libCade(h,by){h.state=1;h.t=0;h.by=by;h.g.rotation.z=0;sfx('hit');}
function libTick(h,dt){if(h.state!==1&&h.state!==2)return;h.t+=dt;if(h.state===1){if(h.t<.34){h.g.rotation.x=Math.sin(h.t*40)*.02;if(Math.random()<.5)burst(h.x+rand(-1.2,1.2),rand(1,3.6),0xf3ead7,1,1.5,1,.3);return;}
    const u=Math.min(1,(h.t-.34)/.42);h.g.rotation.x=u*u*1.50;if(u<1)return;h.state=2;h.t=0;shake(.5);sfx('slam');sfx('boom');burst(h.x,.4,0xf3ead7,26,8,4,.4);burst(h.x,.3,0x8a5a34,18,7,3,.5);fxRing(h.x,.1,0,0xe8d4a8,3.2,.45);
    hzDamage(h.x,.9,1.75,e=>{if(e.scudoG)scudoVia(e);hzHit(e,e.type==='boss'?weaponDamage()*4:Math.max(weaponDamage()*4,e.maxHp*.5),e.x>=h.x?1:-1,{kb:4,ky:3,stun:1.7});},h.by);
    if(!P.dead&&Math.abs(P.x-h.x)<1.5&&P.y<2.4){G.hurtDa='lampadario';hurtPlayer(Math.round(S.maxHp*.12),h.x);G.hurtDa=null;}return;}
  if(h.t>2.2){h.g.position.y-=dt*.8;if(h.t>3.2){h.state=3;levelGroup.remove(h.g);}}}
/* ---------- Cripta: il candelabro ---------- */
function canCrea(x){const g=new THREE.Group();g.position.set(x,0,-.45);levelGroup.add(g);arr(g,'z_cripta.candelabro',{k:1.12});return {k:'candelabro',x,g,state:0,t:0,d:1,hit:new Map()};}
function canCade(h,d,by){h.state=1;h.t=0;h.d=d;h.by=by;sfx('hit');}
function canTick(h,dt){if(h.state===0){if(Math.random()<dt*5)burst(h.x+rand(-.6,.6),2.1,0xffc35a,1,.4,.6,-.2);return;}if(h.state===1){h.t+=dt;const u=Math.min(1,h.t/.32);h.g.rotation.z=-h.d*u*u*1.5;if(u<1)return;h.state=2;h.t=4;h.fx=h.x+h.d*2.4;shake(.2);sfx('slam');sfx('fuse');burst(h.x+h.d*2,.3,0xffa03a,26,7,4,.2);return;}
  if(h.state!==2)return;h.t-=dt;if(h.t<=0){h.state=3;levelGroup.remove(h.g);return;}for(let i=0;i<2;i++)if(Math.random()<.75)burst(h.fx+rand(-2.4,2.4),.15,Math.random()<.5?0xff7a2e:0xffc35a,1,.8,3.2,-.35);
  hzDamage(h.fx,.5,2.4,e=>{if(e.y>.9||(h.hit.get(e)||0)>G.time)return;h.hit.set(e,G.time+.6);hzHit(e,e.type==='boss'?weaponDamage()*.7:Math.max(weaponDamage()*.7,e.maxHp*.07),Math.sign(e.x-P.x)||1,{kb:1,ky:0,hs:.05,effect:'fuoco'});},h.by);}
/* ---------- Fucina: il crogiolo appeso ---------- */
const vivPozza=(h,x,r,k,dt)=>{for(let i=0;i<2;i++)if(Math.random()<.75)burst(x+rand(-r,r),.15,Math.random()<.5?0xff7a2e:0xffc35a,1,.8,3.2,-.35);hzDamage(x,.5,r,e=>{if(e.y>.9||(h.hit.get(e)||0)>G.time)return;h.hit.set(e,G.time+.6);hzHit(e,e.type==='boss'?weaponDamage()*.7:Math.max(weaponDamage()*.7,e.maxHp*k),Math.sign(e.x-P.x)||1,{kb:1,ky:0,hs:.05,effect:'fuoco'});},h.by);};
function croCrea(x){const g=new THREE.Group(),y=5.9,r=new THREE.Group();g.position.set(x,y,-.3);levelGroup.add(g);g.add(r);mesh(new THREE.CylinderGeometry(.04,.04,CEIL-y,6),hzMats().iron,0,(CEIL-y)/2+.5,0,g,true);r.position.y=-1.15;arr(r,'z_fucina.crogiolo',{k:.95,p:[0,1.15,0]});return {k:'crogiolo',x,y:y-.6,g,r,state:0,t:0,hit:new Map()};}
function croVersa(h,d,by){h.state=1;h.t=0;h.d=d;h.by=by;sfx('hit');sfx('fuse');}
function croTick(h,dt){if(h.state===0){h.g.rotation.z=Math.sin(G.time*1.2+h.x)*.03;return;}if(h.state!==1)return;h.t+=dt;h.r.rotation.z=-h.d*Math.min(1,h.t/.35)*1.15*(h.t>1.3?Math.max(0,1-(h.t-1.3)*1.6):1);
  if(h.t<.3)return;if(h.t<1.2){for(let i=0;i<3;i++)burst(h.x+h.d*.5+rand(-.25,.25),rand(.4,h.y),i%2?0xff7a2e:0xffd27a,1,.6,-3,.6);if(!h.gi&&h.t>.55){h.gi=1;shake(.3);sfx('slam');hzDamage(h.x+h.d*.5,1.2,1.9,e=>hzHit(e,e.type==='boss'?weaponDamage()*3:Math.max(weaponDamage()*3,e.maxHp*.32),e.x>=h.x?1:-1,{kb:5,ky:5,stun:.7,effect:'fuoco'}),h.by);if(!P.dead&&Math.abs(P.x-h.x-h.d*.5)<1.5&&P.y<2.6){G.hurtDa='colata';hurtPlayer(Math.round(S.maxHp*.12),h.x);G.hurtDa=null;}}}
  if(h.t>.55&&h.t<4.6)vivPozza(h,h.x+h.d*.5,2.3,.06,dt);else if(h.t>=4.6)h.state=2;}
/* ---------- Osservatorio: il meteorite chiama le stelle ---------- */
function metCrea(x){const g=new THREE.Group();g.position.set(x,0,-.55);levelGroup.add(g);arr(g,'z_osserva.meteorite',{k:.95});return {k:'meteorite',x,g,state:0,t:0,L:[],n:0};}
function metChiama(h,d,by){h.state=1;h.t=.35;h.by=by;h.n=7;sfx('orb');shake(.2);burst(h.x,1,0xc8b0ff,26,7,4,.1);fxRing(h.x,.8,0,0xc8b0ff,3,.5,true);}
function metTick(h,dt){if(h.state!==1)return;h.t-=dt;
  if(h.n>0&&h.t<=0){h.t=.17;h.n--;const F=foes().filter(e=>Math.abs(e.x-h.x)<14),e=F.length?F[(h.n*3)%F.length]:null,x=e?e.x+(e.vx||0)*.3:h.x+(h.n-3)*2.2,m=new THREE.Mesh(boltGeo,new THREE.MeshBasicMaterial({color:h.n%2?0xfff0c0:0xc8b0ff}));m.scale.setScalar(1.7);levelGroup.add(m);h.L.push({m,x:x-3,y:CEIL,tx:x});sfx('swing');}
  for(const s of h.L){const y0=s.y;s.y-=30*dt;s.x+=(s.tx-s.x)*Math.min(1,dt*8);s.m.position.set(s.x,s.y,0);burst(s.x,s.y+.4,0xfff0c0,2,.8,1.5,0);let su=0;for(const q of G.solids)if(s.x>q.x1&&s.x<q.x2&&q.y2<=y0&&q.y2>su&&!foes().some(e=>e.y<q.y2-1&&Math.abs(e.x-s.tx)<1))su=q.y2;
    if(s.y<=su+.3){s.via=true;levelGroup.remove(s.m);s.m.material.dispose();shake(.12);sfx('boom');burst(s.x,su+.4,0xfff0c0,16,7,3,.3);fxRing(s.x,su+.1,0,0xc8b0ff,1.8,.35);hzDamage(s.x,su+.8,1.3,e=>hzHit(e,e.type==='boss'?weaponDamage()*1.4:Math.max(weaponDamage()*1.4,e.maxHp*.16),e.x>=s.x?1:-1,{kb:4,ky:6,stun:.35}),h.by);}}
  h.L=h.L.filter(s=>!s.via);if(h.n<=0&&!h.L.length){h.state=2;h.g.scale.setScalar(.85);}}
/* ---------- Sala del trono: la colonna che crolla ---------- */
function colCrea(x){const g=new THREE.Group();g.position.set(x,0,-1.0);levelGroup.add(g);arr(g,'z_trono.colonnona',{k:.9});g.rotation.z=.03;return {k:'colonna',x,g,state:0,t:0};}
function colCade(h,d,by){h.state=1;h.t=0;h.d=d;h.by=by;h.g.rotation.z=0;sfx('hit');burst(h.x,.5,0xd8c4b0,14,4,2,.3);}
function colTick(h,dt){if(h.state!==1&&h.state!==2)return;h.t+=dt;if(h.state===1){if(h.t<.30){h.g.rotation.z=Math.sin(h.t*44)*.02;return;}const u=Math.min(1,(h.t-.30)/.5);h.g.rotation.z=-h.d*u*u*1.52;if(u<1)return;
    h.state=2;h.t=0;shake(.6);sfx('slam');sfx('boom');for(let i=0;i<5;i++)burst(h.x+h.d*(1+i*1.05),.4,i%2?0xd8c4b0:0xa07c4a,9,6,3,.5);const cx=h.x+h.d*3;
    hzDamage(cx,.9,2.7,e=>{if(e.scudoG)scudoVia(e);hzHit(e,e.type==='boss'?weaponDamage()*4:Math.max(weaponDamage()*4,e.maxHp*.5),h.d,{kb:5,ky:4,stun:1.6});},h.by);
    if(!P.dead&&Math.abs(P.x-cx)<2.5&&P.y<1.6){G.hurtDa='lampadario';hurtPlayer(Math.round(S.maxHp*.12),h.x);G.hurtDa=null;}return;}
  if(h.t>2){h.g.position.y-=dt*.8;if(h.t>3.2){h.state=3;levelGroup.remove(h.g);}}}
/* ---------- Vetta: il parafulmine ---------- */
function parCrea(x){const g=new THREE.Group();g.position.set(x,0,-.6);levelGroup.add(g);arr(g,'z_vetta.parafulmine',{k:.95});return {k:'parafulmine',x,g,state:0,t:0,car:0};}
function parScocca(h,d,by){h.state=1;h.t=.4;h.by=by;sfx('orb');}
function parTick(h,dt){if(h.state===0){if(Math.random()<dt*3)burst(h.x+rand(-.3,.3),3+rand(-.4,.4),0x9adcff,1,1.5,.5,0);return;}if(h.state!==1)return;h.t-=dt;burst(h.x+rand(-.5,.5),3,0xc8f0ff,2,3,1,0);if(h.t>0)return;h.state=2;shake(.4);sfx('zap');sfx('boom');lightning(h.x,CEIL,h.x,3);
  let n=0;hzDamage(h.x,1.5,8,e=>{if(n++>8)return;lightning(h.x,3,e.x,e.y+e.h*.6);burst(e.x,e.y+e.h*.6,0xc8f0ff,10,5,2);hzHit(e,e.type==='boss'?weaponDamage()*2.5:Math.max(weaponDamage()*2.5,e.maxHp*.30),e.x>=h.x?1:-1,{kb:4,ky:4,stun:1.1});},h.by);}
/* ---------- nel giro degli oggetti ---------- */
const hzCrea=(k,x,rw)=>k==='barile'?buildBarrelHz(x):k==='lampadario'?buildChandHz(x):k==='spuntoni'?buildSpikeHz(x):k==='botte'?botteCrea(x,rw):VNU[k]?farinaCrea(x,k):k==='crogiolo'?croCrea(x):k==='meteorite'?metCrea(x):k==='colonna'?colCrea(x):k==='parafulmine'?parCrea(x):k==='bombarda'?bombCrea(x):k==='libreria'?libCrea(x):k==='candelabro'?canCrea(x):buildWallHz(x,rw);
const _hhViv=hzHitCheck;hzHitCheck=function(){const H=G.haz,mie=H.filter(h=>VIV_K.has(h.k));if(!mie.length)return _hhViv.apply(this,arguments);
  G.haz=H.filter(h=>!mie.includes(h));try{_hhViv.apply(this,arguments);}finally{G.haz=H;}
  const A=P.atk,act=A&&!A.noHit&&A.t>=A.wind&&A.t<=A.wind+A.act+.05;for(const h of mie){if(h.state!==0)continue;const hy=h.k==='botte'||h.k==='crogiolo'?h.y:h.k==='parafulmine'?1.2:.8;
    if(act){const dx=(h.x-P.x)*P.face;if(dx>-.7&&dx<2.8&&Math.abs(hy-(P.y+1.1))<1.7){hzTrigger(h,P.face,MP.myPid,false);continue;}}
    for(const p of G.projs)if(!p.dead&&p.owner==='p'&&Math.abs(p.x-h.x)<.8+(p.w||.5)/2&&Math.abs(p.y-hy)<1){hzTrigger(h,Math.sign(p.vx)||1,MP.myPid,false);if(!p.pierce)p.dead=true;break;}}};
const _htrViv=hzTrigger;hzTrigger=function(h,a,by,remote){if(!VIV_K.has(h.k))return _htrViv.apply(this,arguments);if(h.state!==0)return;
  if(a!==1&&a!==-1){const L=G.enemies.find(e=>e.lancio&&Math.abs(e.x-h.x)<1.6);a=L?L.lancio.dir:P.face;}if(!remote)hzSend(h.i,a);   // in co-op lo sanno tutti
  if(h.k==='botte'){botteVia(h,a,by);return;}if(h.k==='crogiolo'||h.k==='meteorite'||h.k==='colonna'||h.k==='parafulmine'){({crogiolo:croVersa,meteorite:metChiama,colonna:colCade,parafulmine:parScocca})[h.k](h,a,by);return;}if(VNU[h.k]){if(h.state===0)farinaScoppia(h,by);return;}if(h.k==='bombarda'){if(h.state===0)bombSpara(h,by);return;}if(h.k==='libreria'){if(h.state===0)libCade(h,by);return;}if(h.k==='candelabro'){if(h.state===0)canCade(h,a===1||a===-1?a:P.face,by);return;}return _htrViv.apply(this,arguments);};
const _htViv=hzTick;hzTick=function(dt){const r=_htViv.apply(this,arguments);if(G.haz&&G.scene==='tower'){const H=G.haz;for(const h of H)if(h.k==='botte')botteTick(h,dt);else if(VNU[h.k])farinaTick(h,dt);else if(h.k==='crogiolo')croTick(h,dt);else if(h.k==='meteorite')metTick(h,dt);else if(h.k==='colonna')colTick(h,dt);else if(h.k==='parafulmine')parTick(h,dt);else if(h.k==='bombarda')bombTick(h,dt);else if(h.k==='libreria')libTick(h,dt);else if(h.k==='candelabro')canTick(h,dt);
    for(const h of H)if(VIV_K.has(h.k))vivLuce(h,dt);}return r;};
const _sfViv=startFloor;startFloor=function(){const r=_sfViv.apply(this,arguments);if(vivo())for(const h of G.haz||[])if(VIV_K.has(h.k))ntip(h.k);return r;};
