/* =========================================================
   LE COMPARSE AL PIEDISTALLO
   - Ogni volta che si sceglie un eroe c'è un filmatino di 3 secondi: prima un'inquadratura dal basso, poi di fronte mentre arriva sulla pedana.
     Un tocco, un tasto o il controller lo salta. Intanto i pannelli spariscono.
   - Poi niente mosse di battaglia: tre belle pose che si danno il cambio.
   - Chi non è sbloccato resta un mistero: sagoma nera, nome ???, niente luogo, arma e mosse.
   Movimenti: modelli/animazioni/comparse.py → eroi/anim_p_<eroe>-1.bin (clip entra, posa1..3).
   Una voce di CMPD: taglio = quando si passa alla seconda inquadratura · via(t) = [x,y,z,giro] dell'eroe sulla pedana · cam(t) = [occhio x,y,z, guarda x,y,z, obiettivo] solo prima del taglio · cielo = quanto si alza il fondale in quell'inquadratura (gli anelli d'oro spariscono)
     via può dare anche capriola e grandezza: [x,y,z,giro,capriola] · passo = quanti secondi cammina o corre (clip dell'eroe), poi parte 'entra' · nascosto(t) = quando l'eroe non si vede · cose(g) = oggetti di scena: ritorna la funzione (t,dt) che li muove
     fatti = [[secondo, cosa succede]] · sempre(t,dt) = effetti continui · fuochi = fiamme vere attorno alla pedana [quante, raggio, grandezza(t)]
   ========================================================= */
const CMP={film:false,t:0,id:null,C:null,posa:0,tp:0,att:0,k:0,fiam:[]},CMPD={},CMP_T=3,cmX=PED_X,cmY=.52,cmZ=PED_Z;
const cmV=(t,K)=>{let i=0;while(i<K.length-1&&t>K[i+1][0])i++;if(i>=K.length-1)return K[K.length-1][1];if(t<=K[0][0])return K[0][1];const k=(t-K[i][0])/(K[i+1][0]-K[i][0]);return lerp(K[i][1],K[i+1][1],K[i][2]==='cade'?k*k:K[i][2]==='dritto'?k:easeInOutCubic(k));};
const cmScuote=v=>{camShake.v=Math.max(camShake.v,v);};
CMPD.assassino={taglio:1.15,fasi:[1.15,.15,.55,1.15],
  // cade davanti alla luna piena: teleobiettivo da terra, col cielo alzato perché la luna stia in alto
  via:t=>t<1.15?[0,cmV(t,[[0,5.6,'dritto'],[.45,3.9,'dritto'],[.82,2.95,'cade'],[1.12,.3]]),0,.15+t*.55]:[0,cmV(t,[[1.15,3.0,'cade'],[1.27,0]]),0,.42],
  cam:t=>[-2.23,-.12,6,0,4.48-.35*t,0,23-3.5*t],cielo:9,
  sempre(t,dt){const h=hero.root.position;if(t<1.27){if(t>.3&&Math.random()<.22)burst(h.x+rand(-.3,.3),h.y+rand(.6,2),Math.random()<.5?0x2a2438:0x8a6ad0,1,.5,1.5,-.1,h.z);if((CMP.gh=(CMP.gh||0)+dt)>.07){CMP.gh=0;spawnGhost(0x7a5ad0);}}},
  fatti:[[.02,()=>sfx('dash')],[.85,()=>sfx('swing')],[1.27,()=>{sfx('slam');cmScuote(.62);fxRing(cmX,cmY+.05,cmZ,0xb48cff,2.6,.55);burst(cmX,cmY+.1,0xb9ad98,26,6,1.4,.7,cmZ);burst(cmX,cmY+.3,0x2a2438,30,4,2.2,.1,cmZ);burst(cmX,cmY+.3,0x9a7aff,14,5,2,.2,cmZ);}],[2.35,()=>sfx('stab')],[2.93,()=>{sfx('equip');cmBrilla(0xe0d8ff,.7);}]]};
CMPD.cavaliere={taglio:1.2,fasi:[.55,.45,.35,.95],passo:1.2,
  via:t=>t<1.2?[cmV(t,[[0,-.25,'dritto'],[1.2,0]]),-.30,-4.7+1.72*t,.0]:[0,cmV(t,[[1.2,-.18],[1.55,0]]),cmV(t,[[1.2,-.62],[1.7,0]]),cmV(t,[[1.2,.05],[2.2,.32]])],
  cam:t=>[.75-.25*t,.62,2.5-.12*t,0,1.75+.10*t,-3.4],
  fatti:[[.25,()=>sfx('land')],[.61,()=>{sfx('land');cmScuote(.18);}],[.97,()=>{sfx('land');cmScuote(.2);}],[1.45,()=>{sfx('land');burst(cmX,cmY+.05,0xb9ad98,8,2.4,.8,.5,cmZ);}],[1.72,()=>sfx('equip')],[1.98,()=>{sfx('block');cmBrilla(0xfff0c0,1.5);fxRays&&fxRays(cmX,cmY+2.6,cmZ-.4,0xffd27a,9,1.6,.7);}],
    [2.76,()=>{sfx('heavy');cmScuote(.42);fxRing(cmX,cmY+.05,cmZ+.1,0x6aa8ff,2.6,.6);burst(cmX,cmY+.1,0xffe2b0,16,5,1.6,.6,cmZ+.45);burst(cmX,cmY+.1,0xb9ad98,14,4,1,.7,cmZ+.45);}]]};
CMPD.mago={taglio:1.15,fasi:[1.15,.55,.50,.80],
  via:t=>t<1.15?[0,cmV(t,[[0,-2.3],[1.15,1.15]]),0,.25-(1-t/1.15)*2.6]:[0,cmV(t,[[1.15,.95],[1.7,.80],[2.2,0]]),0,cmV(t,[[1.15,.25],[2.2,.36]])],
  cam:t=>[-.85+.35*t,.66,2.9-.15*t,0,cmV(t,[[0,1.3],[1.15,2.75]]),0],
  fuochi:[7,1.15,t=>t<1.15?.25+.65*Math.min(1,t/.7):cmV(t,[[1.15,.9],[1.7,.75],[2.2,.5],[2.55,0]])],
  sempre(t){const h=hero.root.position;for(let i=0;i<(t<1.7&&Math.random()<.45?1:0);i++){const a=G.time*7+i*TAU/3,r=.95-.25*Math.min(1,t);burst(cmX+Math.cos(a)*r,cmY+((t*2.2+i*.9)%2.8),i%2?0xffc04a:0xff6a1a,1,.5,1.8,-.3,cmZ+Math.sin(a)*r);}},
  fatti:[[.02,()=>{sfx('roar');fxPillar(cmX,cmY,cmZ-.3,0x8a2a08,.8,5.5,1.0);fxRing(cmX,cmY+.05,cmZ,0xffa030,2.4,.6);}],[.45,()=>{cmScuote(.25);}],[1.16,()=>sfx('ability')],[1.70,()=>{sfx('boom');cmScuote(.4);fxRing(cmX,cmY+1.7,cmZ,0xffc060,2.6,.5,true,0);burst(cmX,cmY+1.4,0xff8a2a,16,7,2.5,.2,cmZ-.4);burst(cmX,cmY+1.4,0xffe0a0,6,5,2,.2,cmZ-.4);}],
    [2.20,()=>{sfx('land');fxRing(cmX,cmY+.05,cmZ,0xff8a30,2.0,.5);}],[2.55,()=>{sfx('stab');burst(cmX+.45,cmY+1.5,0xffe9b0,14,3,1.2,.1,cmZ+.45);}]]};
// un lampo sulla punta dell'arma
function cmBrilla(c,k){if(!hero||!hero.tipF)return;hero.tipF.getWorldPosition(vtmp);const [x,y,z]=[vtmp.x,vtmp.y,vtmp.z];fxRing(x,y,z+.05,c,.7*(k||1),.35,true,0);burst(x,y,c,12,2.6,.8,0,z);}
/* ---------- chi è bloccato ---------- */
const cmChiuso=c=>!!c&&(!CLASSES.includes(c)||!isUnlocked(c)),CMP_NERO=new THREE.MeshBasicMaterial({color:0x05050a,fog:false}),CMP_COL=0x7e88b4;
function cmOscura(R){if(!R)return;for(const o of [R.wpnF,R.wpnB])if(o)o.visible=false;R.root.traverse(o=>{if(o.isPoints||o.isSprite||o.isLine||o.isPointLight){o.visible=false;return;}if(!o.isMesh||o.material===OUT||o.material===CMP_NERO)return;const m=o.material;if(m&&m.transparent&&m.blending===THREE.AdditiveBlending){o.visible=false;return;}o.material=CMP_NERO;});}
// dietro alla sagoma un alone freddo, davanti un grande punto interrogativo
function cmMistero(on){const S=SALA.set.altare;let g=CMP.mis;if(!on||!S){if(g)g.visible=false;return;}if(!g){g=CMP.mis=new THREE.Group();const al=slTex(128,128,(c,w,h)=>{const q=c.createRadialGradient(w/2,h/2,4,w/2,h/2,w/2);q.addColorStop(0,'rgba(150,165,225,.95)');q.addColorStop(.45,'rgba(96,108,170,.55)');q.addColorStop(1,'rgba(60,70,120,0)');c.fillStyle=q;c.fillRect(0,0,w,h);}),
      q=slTex(64,64,(c,w,h)=>{c.imageSmoothingEnabled=false;c.font='900 56px "Pixelify Sans",monospace';c.textAlign='center';c.textBaseline='middle';c.lineWidth=9;c.strokeStyle='#05050a';c.strokeText('?',w/2,h/2+3);c.fillStyle='#c4ceff';c.fillText('?',w/2,h/2+3);});
    const a=mesh(new THREE.PlaneGeometry(3.6,4.2),new THREE.MeshBasicMaterial({map:al,transparent:true,opacity:.85,depthWrite:false,fog:false}),0,1.75,-1.0,g,true),b=mesh(new THREE.PlaneGeometry(.62,.62),new THREE.MeshBasicMaterial({map:q,transparent:true,alphaTest:.3,fog:false}),0,1.62,.75,g,true);g.userData={a,b};}
  if(g.parent!==S.g)S.g.add(g);g.visible=true;}
const _scCm0=slColosso;slColosso=function(c){if(!cmChiuso(c))return _scCm0.apply(this,arguments);const S=SALA.set.altare;if(!S)return;try{luoMetti({ferro:1});}catch(e){}SALA.col=null;if(S.col){S.g.remove(S.col);disposeObj(S.col);S.col=null;}SALA.c.setHex(CMP_COL);salaTinta(CMP_COL);};
/* ---------- filmatino ---------- */
const cmNome=()=>'p_'+G.cls.id,cmReset=()=>{cmDritto();CMP.film=false;CMP.t=CMP_T;for(const q of CMP.fiam){const i=FLMS.indexOf(q);if(i>=0)FLMS.splice(i,1);if(q.o.parent)q.o.parent.remove(q.o);}CMP.fiam=[];$('classes').classList.remove('comparsa');if(hero){hero.spin.rotation.x=0;hero.model.visible=true;}if(CMP.sc){const g=CMP.sc;CMP.sc=CMP.muovi=null;if(g.parent)g.parent.remove(g);g.traverse(o=>{if(o.isMesh||o.isSprite){if(o.material.map&&!o.material.map.userData.tieni)o.material.map.dispose();o.material.dispose();if(o.isMesh)o.geometry.dispose();}});}if(CMP.fine){CMP.fine();CMP.fine=null;}};
function cmInizia(){cmReset();CMP.id=null;if(G.state!=='select'||SALA.on!=='altare'||!G.cls)return;const c=G.cls;CMP.id=c.id;CMP.posa=0;CMP.tp=0;CMP.k++;cmMistero(cmChiuso(c));if(cmChiuso(c)){CMP.att=0;return;}
  if(!CMPD[c.id]||reduced){CMP.att=0;return;}fxClear();for(const q of particles)q.life=0;CMP.att=2.5;CMP.film=true;CMP.t=0;CMP.vai=false;CMP.n=0;SALA.rot=SALA.vr=0;ankCarica(cmNome());ankCarica(cmBase(c));$('classes').classList.add('comparsa');}
function cmSalta(){if(!CMP.film)return;cmReset();const A=salaCam();camPos.copy(A.p);camLook.copy(A.l);camShake.v=0;}
// pronto quando ci sono la figura vera e i suoi movimenti; se la rete non li dà in tempo si va subito alla posa
const cmBase=c=>c.id==='ninja'?c.base:c.id;   // il ninja ha il corpo di prima e prende i movimenti comuni dall'assassino
const cmPronto=()=>hero&&(hero.vero||G.cls.id==='ninja')&&ANK.set.get(cmNome())&&ANK.set.get(cmBase(G.cls))&&(!CMPD[G.cls.id].serve||CMPD[G.cls.id].serve());
function cmAvanza(dt){if(!CMP.film)return;const D=CMPD[CMP.id];if(!CMP.vai){if(!cmPronto()){if((CMP.att-=dt)<=0)cmSalta();return;}CMP.vai=true;if(D.cose){const g=CMP.sc=new THREE.Group();g.position.set(0,.52,0);SALA.set.altare.g.add(g);CMP.muovi=D.cose(g);}if(D.fuochi){const S=SALA.set.altare,[n,r]=D.fuochi;for(let i=0;i<n;i++){const a=i/n*TAU+.35,o=new THREE.Mesh(new THREE.SphereGeometry(.05,4,3),new THREE.MeshBasicMaterial({color:0xff9a3a}));o.position.set(Math.cos(a)*r,.75,Math.sin(a)*r);S.g.add(o);o.layers.disable(0);const q={o,s:.01,up:-.42};CMP.fiam.push(q);FLMS.push(q);}}}
  const t0=CMP.t;CMP.t+=dt;if(CMP.muovi)CMP.muovi(CMP.t,dt);for(const [k,f] of D.fatti)if(t0<=k&&CMP.t>k)try{f();}catch(e){console.warn('comparsa',e);}if(D.fuochi)CMP.fiam.forEach((q,i)=>{q.s=Math.max(.001,D.fuochi[2](CMP.t)*(.8+.3*Math.sin(i*2.3)));q.o.position.y=.52+.42*q.s;});
  $('classes').classList.toggle('comparsa',CMP.t<2.35);if(CMP.t>=CMP_T)cmReset();}
const _shCm=selShow;selShow=function(dt,t){if(FEP.e)return _shCm.apply(this,arguments);G.selT+=dt;P.shieldT=0;P.rageT=0;P.atk=null;cmAvanza(dt);return {ox:0,oy:0,rot:.32+Math.sin(G.time*.45)*.16,spin:0,sc:1,hide:CMP.film&&!CMP.vai,bear:CMP.film&&CMP.vai&&CMPD[CMP.id].orso>CMP.t};};
// la posa: fase della clip d'entrata nel tempo del filmatino, poi le tre pose a turno (sei secondi l'una)
const cmFase=(F,t)=>{let i=0;while(i<F.length&&t>=F[i])t-=F[i++];return i>=F.length?F.length:i+t/F[i];};
function cmPosa(dt){const R=hero;if(G.state!=='select'||FEP.e||!R||!(R.vero||G.cls&&G.cls.id==='ninja')||!R.legs||!G.cls)return false;const chi=cmChiuso(G.cls),E=ANK.set.get(cmNome()),N=ANK.set.get(cmBase(G.cls));if(!chi&&CMPD[G.cls.id]&&!E)ankCarica(cmNome());if(!N&&ANK_E[cmBase(G.cls)])ankCarica(cmBase(G.cls));
  if(CMP.film&&!CMP.vai)return false;const C=!chi&&E?E:null;if(!C&&!(N&&N.riposo))return false;const M=ankStato(R),o=M.ora;M.S.length=0;M.mos=M.coda=null;if(!M.v){ankCattura(R,M.ult);M.k='prima';M.v=1;}let k,T=.7,V=null;
  if(CMP.film){const D=CMPD[CMP.id];V=D.via(CMP.t);if(D.passo&&CMP.t<D.passo){{const c=N[D.clip||'camminata'];ankLeggi(c,CMP.t/(D.ritmo||.72),o);}k='cp';T=.01;}else{ankLeggi(C.entra,cmFase(D.fasi,CMP.t-(D.passo||0)),o);T=M.k==='cp'&&!D.nascosto&&!D.orso?.25:.01;k='ce';}}
  else if(C){if((CMP.tp+=dt)>6.2){CMP.tp=0;CMP.posa=(CMP.posa+1)%3;}const c=C['posa'+(CMP.posa+1)];CMP.i=(CMP.i||0)+dt;if(!CMP.posa&&M.k==='ce')CMP.i=0;ankLeggi(c,CMP.i/c.t[0],o);k='q'+CMP.posa;if(M.k==='ce')T=.35;}
  else{CMP.i=(CMP.i||0)+dt;ankLeggi(N.riposo,CMP.i/N.riposo.t[0],o);k='qr';}
  M.wp=R.wpnF?R.wpnF.position.y:null;ankMostra(R,M,k,T,dt);if(R.wpnF)R.wpnF.position.y=0;ankLibera(M);ankCattura(R,M.ult);
  if(V){R.root.position.set(cmX+V[0],cmY+V[1],cmZ+V[2]);R.model.rotation.y=V[3];G.selRot=V[3];if(CMPD[CMP.id].nascosto)R.model.visible=!CMPD[CMP.id].nascosto(CMP.t);}R.spin.rotation.x=V?V[4]||0:0;return true;}
const _aeCm=ankEroe;ankEroe=function(dt){const zitto=burst;if(CMP.b&&G.state==='select')burst=CMP.b;try{if(cmPosa(dt)){if(cmChiuso(G.cls))cmOscura(hero);else if(CMP.film){const D=CMPD[CMP.id];if(D.sempre)D.sempre(CMP.t,dt);}if(G.weapon&&G.weapon.type==='bastone'&&hero.tipF&&!cmChiuso(G.cls)&&dt>0&&Math.random()<.12){hero.tipF.getWorldPosition(vtmp);burst(vtmp.x,vtmp.y,G.cls.fx||0xb48cff,1,.4,.6,-.2,vtmp.z);}return;}}catch(e){console.warn('comparsa',e);cmReset();}finally{burst=zitto;}
  const r=_aeCm.apply(this,arguments);if(G.state==='select'&&cmChiuso(G.cls)&&!FEP.e)cmOscura(hero);return r;};
// gli eroi della Torre di Ferro ancora da fare: sagoma anche loro
const _fpCm=fepPosa;fepPosa=function(R){const r=_fpCm.apply(this,arguments);cmOscura(R);return r;};
const _fgCm=fepGuarda;fepGuarda=function(e){cmReset();const r=_fgCm.apply(this,arguments);if(e)cmMistero(true);return r;};
// il catalizzatore dei maghi sprizza dalla mano vera, non da dove sarebbe nella posa di prima
const _uhCm=updHeroVisual;updHeroVisual=function(dt){if(G.state!=='select')return _uhCm.apply(this,arguments);const b=burst;burst=function(){};CMP.b=b;try{return _uhCm.apply(this,arguments);}finally{burst=b;}};
/* ---------- inquadrature ---------- */
const cmP=new THREE.Vector3(),cmL=new THREE.Vector3();
const _ucCm=updCamera;updCamera=function(dt){if(CMP.film)SALA.lampo=0;const r=_ucCm.apply(this,arguments);{const S=SALA.set.altare;if(S&&S.raggio)S.raggio.visible=!CMP.film;}if(SALA.on!=='altare'){if(CMP.film)cmReset();return r;}
  if(CMP.mis&&CMP.mis.visible){const {b}=CMP.mis.userData;b.position.y=1.62+Math.sin(G.time*1.6)*.05;b.position.x=slDX*0;b.lookAt(camera.position);}
  if(!CMP.film){if(CMP.cielo)CMP.cielo.visible=false;return r;}const D=CMPD[CMP.id],t=CMP.t,A=salaCam();
  if(!CMP.vai||t>=D.taglio){const k=CMP.vai?easeInOutCubic(clamp((t-2.25)/.75,0,1)):0,q=CMP.vai?clamp((t-D.taglio)/1.4,0,1):0;cmP.set(A.p.x-slDX*(1-k),A.p.y-(1-k)*.42,A.p.z-(1-k)*(1.1-.6*q));cmL.set(A.l.x-slDX*(1-k),A.l.y-(1-k)*.20,A.l.z);}
  else{const c=D.cam(t);cmP.set(cmX+c[0],cmY+c[1],cmZ+c[2]);cmL.set(cmX+c[3],cmY+c[4],cmZ+c[5]);cmCielo(D.cielo||0);if(c[6])cmObiettivo(c[6]);}
  if(!(CMP.vai&&t<D.taglio))cmDritto();
  if(CMP.cielo)CMP.cielo.visible=CMP.vai&&t<D.taglio;
  const s=!SETTINGS.shake?0:camShake.v*camShake.v*.5*(SETTINGS.calm?.4:1),z=G.time*34;camPos.copy(cmP);camLook.copy(cmL);camera.position.set(cmP.x+s*Math.sin(z*1.7),cmP.y+s*Math.sin(z*2.3+2),cmP.z);camera.lookAt(cmL);return r;};
// guardando in su si vede sopra il fondale: lo si prolunga col colore del suo bordo alto
function cmObiettivo(f){if(CMP.fov==null)CMP.fov=camera.fov;camera.fov=f;camera.updateProjectionMatrix();}
function cmDritto(){if(CMP.fov!=null){camera.fov=CMP.fov;CMP.fov=null;camera.updateProjectionMatrix();}const L=LUOS.m[LUOS.on],S=SALA.set.altare;if(L&&L.cielo)L.cielo.position.y=6;if(S&&S.sfera)S.sfera.visible=true;}
function cmCielo(su){{const S=SALA.set.altare;if(S.sfera)S.sfera.visible=!su;}const L=LUOS.m[LUOS.on];if(!L||!L.cielo)return;let c=CMP.cielo;if(!c){const g=new THREE.PlaneGeometry(70,34),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setY(i,.996);c=CMP.cielo=mesh(g,new THREE.MeshBasicMaterial({fog:false}),0,34.4,-15.5,null,true);c.renderOrder=-6;}
  if(c.material.map!==L.cielo.material.map){c.material.map=L.cielo.material.map;c.material.needsUpdate=true;}if(c.parent!==L.g)L.g.add(c);L.cielo.position.y=6+su;c.position.y=34.4+su;}
/* ---------- arredi del seminterrato arrivati dopo ----------
   Chi apre una sala appena entrato: gli arredi che finiscono di scaricarsi in quel momento comparirebbero in mezzo alla scena. Si nascondono come gli altri. */
{let q=0;const _ucTa=updCamera;updCamera=function(dt){const r=_ucTa.apply(this,arguments);if(!SALA.on||(q-=dt)>0)return r;q=.25;const gia=new Set(SALA.via);cellarG.traverse(o=>{if((o.isMesh||o.isPoints||o.isSprite||o.isLine)&&o.visible){o.visible=false;if(!gia.has(o))SALA.via.push(o);}});return r;};}
/* ---------- quando ---------- */
const _osCm=openSelect;openSelect=function(){const r=_osCm.apply(this,arguments);cmInizia();return r;};
const _scCm=setClass;setClass=function(){const r=_scCm.apply(this,arguments);if(G.state==='select'){cmInizia();if(cmChiuso(G.cls)){cmOscura(hero);SALA.c.setHex(CMP_COL);salaTinta(CMP_COL);}}return r;};
const _csCm=closeSelect;closeSelect=function(){cmReset();const r=_csCm.apply(this,arguments);cmReset();if(G.state!=='select')cmMistero(false);return r;};
{const el=$('classes'),ferma=e=>{if(!CMP.film||!el.classList.contains('comparsa'))return;e.preventDefault();e.stopImmediatePropagation();cmSalta();};let giu=0;
  el.addEventListener('pointerdown',e=>{if(CMP.film&&el.classList.contains('comparsa')){giu=performance.now();ferma(e);}},true);
  el.addEventListener('click',e=>{if(performance.now()-giu<450){giu=0;e.preventDefault();e.stopImmediatePropagation();return;}ferma(e);},true);   // il tocco che salta non preme anche il tasto che sta sotto
  addEventListener('keydown',e=>{if(G.state==='select'&&e.key!=='Escape'&&!e.repeat)ferma(e);},true);}
{const st=document.createElement('style');st.textContent='#classes>*{transition:opacity .28s}#classes.comparsa{cursor:pointer}#classes.comparsa>*{opacity:0!important;pointer-events:none!important}#clist .cl.lock b,.cs-name.mist{letter-spacing:.14em}';document.head.appendChild(st);}
/* ---------- pannelli senza indizi ---------- */
const _rsCm=renderSelect;renderSelect=function(){const r=_rsCm.apply(this,arguments),q=$('clist'),cs=$('cstats'),n=$('selNome');
  for(const b of q.querySelectorAll('.cl.lock')){b.querySelector('b').textContent='???';if(b.dataset.att)b.querySelector('.ico').innerHTML=LOCK_SVG;}
  const c=FEP.e||G.cls;if(!cmChiuso(c))return r;const t=cs.querySelector('.cs-name'),s=cs.querySelector('.cs-sub'),R=FEP.e?clsRar({tier:3}):clsRar(c);if(t){t.textContent='???';t.classList.add('mist');}
  if(s)s.innerHTML=`<b style="color:${R.css}">${R.name}</b> · ${FEP.e?'In arrivo':'Bloccata'}`;for(const x of cs.querySelectorAll('.cs-abil,.att-st,.role-desc,.cs-grow,.cs-rg'))x.remove();
  if(n){n.style.setProperty('--rc','#c4ceff');n.innerHTML=`<b>???</b><span style="color:${R.css}">${R.name}</span>`;}return r;};
