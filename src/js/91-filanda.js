/* =========================================================
   LA FILANDA (piani 101-110): telai che tessono, filatoi pieni di rocche, cinghie che girano sotto il soffitto.
   Qui ci sono anche i pezzi comuni a tutta la Torre di Ferro: porta di lamiera, lampada che cade, orologio marcatempo,
   stufe da accendere, macchina maledetta, gabbia da montacarichi, bidoni.
   Forme: eroi/c_filanda (programma: modelli/oggetti/filanda.py).
   ========================================================= */
Object.assign(T2,{telai:[],ospiti:[]});
// gli arredi medievali degli avvenimenti hanno il loro gemello di ferro
const T2_GEMELLI={'eventi.bracierone':['filanda.stufa',1],'eventi.totem':['filanda.idolo',.86],'eventi.clessidra':['filanda.marcatempo',1],'eventi.gabbiabase':['filanda.m_base',1],'eventi.gabbiatetto':['filanda.m_tetto',1],'eventi.sbarra':['filanda.m_sbarra',1]};
const _arF=arr;arr=function(par,nome,o){const q=FERRO&&T2_GEMELLI[nome];if(!q)return _arF(par,nome,o);o=Object.assign({},o);delete o.col;o.k=(o.k||1)*q[1];return _arF(par,q[0],o);};
/* ---------- porta d'ingresso di lamiera ---------- */
const _beF=buildEntryDoor;buildEntryDoor=function(x){if(!T2.on)return _beF.apply(this,arguments);const g=new THREE.Group(),Z=-2.98;g.position.set(x,0,0);levelGroup.add(g);const nero=new THREE.MeshBasicMaterial({color:0x050406});
  mesh(new THREE.PlaneGeometry(1.95,2.85),nero,0,1.42,Z-.05,g,true);mesh(new THREE.CircleGeometry(1.0,24,0,Math.PI),nero,0,2.8,Z-.05,g,true);mesh(new THREE.PlaneGeometry(1.3,.12),new THREE.MeshBasicMaterial({color:0x8a4a1a,transparent:true,opacity:.6}),0,.06,Z-.04,g,true);
  arr(g,'filanda.porta',{p:[0,0,Z]});const hinge=new THREE.Group();hinge.position.set(-.9,0,Z+.06);g.add(hinge);arr(hinge,'filanda.anta',{p:[.01,0,0]});G.entry={g,hinge,x};for(const c of levelGroup.children.slice()){const m=c.userData.mob;if(m&&Math.abs(m[0]-x)<m[1]+1.35)levelGroup.remove(c);}};
/* ---------- la lampada che si può far cadere ---------- */
const _bcF=buildChandHz;buildChandHz=function(x){if(!T2.on)return _bcF.apply(this,arguments);const M=hzMats(),g=new THREE.Group(),y=6.4;g.position.set(x,y,-.2);levelGroup.add(g);mesh(new THREE.CylinderGeometry(.03,.03,CEIL-y,6),M.iron,0,(CEIL-y)/2+.3,0,g,true);arr(g,'filanda.lampada',{});
  for(const [a,b] of [[-.95,0],[.95,0],[0,.48],[0,-.48]]){const f=mesh(sph(.085,8,6),M.flame,a,-.40,b,g,true);f.userData.fl=1;}mesh(sph(.8,12,8),M.glow,0,-.35,0,g,true).scale.set(1.5,.6,1);return {k:'lampadario',x,g,y,state:0,vy:0,t:0};};
/* ---------- barili: qui sono bidoni di ferro ---------- */
const _abF=addBarrel;addBarrel=function(x,z,wood,metal){if(!T2.on||!AV.dati.has('filanda.bidone'))return _abF.apply(this,arguments);const g=new THREE.Group();g.position.set(x,0,z);levelGroup.add(g);arr(g,'filanda.bidone',{r:[0,rand(-.6,.6),0]});G.barrels.push({g,hp:2});return g;};
/* ---------- corsa contro il tempo: l'orologio della fabbrica al posto della clessidra ---------- */
const _atF=AVI.tempo;AVI.tempo=function(){if(!T2.on)return _atF.apply(this,arguments);const x=avvPosto(clamp((G.entry?G.entry.x:-HALF+3)+9,-HALF+6,GATE_X-8),4),g=new THREE.Group(),Y=3.05;g.position.set(x,0,-1.95);g.scale.setScalar(.95);levelGroup.add(g);arr(g,'filanda.marcatempo',{});
  const lan=new THREE.Group();lan.position.set(0,Y,.26);g.add(lan);arr(lan,'filanda.lancetta',{});
  // spicchio rosso del tempo che resta
  const n=48,ge=new THREE.CircleGeometry(.80,n,0,TAU),sp=mesh(ge,new THREE.MeshBasicMaterial({color:0xe0402a,transparent:true,opacity:.55,depthWrite:false}),0,Y,.195,g,true);sp.rotation.z=Math.PI/2;sp.scale.x=-1;sp.material.side=THREE.DoubleSide;
  const al=avvAlone(g,1.7,0xffc860,0,Y,.24,.08),v=()=>new THREE.Group();const s1=v(),s2=v(),fi=v(),su=v(),giu=v();g.add(s1,s2,fi,su,giu);AVV.clock={g,x,s1,s2,fi,al,su,giu,ferro:{lan,sp,n}};AVV.q={x,h:4.4,d:.5};};
const _ttF=AVT.tempo;AVT.tempo=function(dt){const r=_ttF.apply(this,arguments),C=AVV.clock,F=C&&C.ferro;if(!F)return r;const u=G.evT==null?1:clamp(G.evT/(AVV.evM||1),0,1);F.sp.visible=!AVV.perso;F.sp.geometry.setDrawRange(0,Math.max(0,Math.round(F.n*u))*3);
  const a=(1-u)*TAU,sc=AVV.fatto?0:Math.max(0,1-(G.time%1)*9)*.05;F.lan.rotation.z=AVV.perso?-TAU+Math.sin(G.time*38)*.03:-(a+sc);if(u<.3&&!AVV.fatto&&G.evT!=null)C.g.position.x=C.x+Math.sin(G.time*46)*.012;else C.g.position.x=C.x;return r;};
/* ---------- la stanza ---------- */
const T2_TRAVI=new THREE.Group();towerG.add(T2_TRAVI);T2_TRAVI.visible=false;
const T1_PIETRA=stoneMat.color.getHex(),T2_EV={};for(const [k,d] of [['buio','Trova le tre stufe e colpiscile per riaccendere la luce'],['tempo','Ripulisci il piano prima che suoni la sirena'],['maledetto','Nemici più forti finché la macchina è in piedi: falla a pezzi']])T2_EV[k]=[{d:EVENTS[k].d},{d}];
const _tmF=t2Metti;t2Metti=function(on){const r=_tmF.apply(this,arguments);T2.telai=[];fiaccoleG.visible=traviG.visible=!on;for(const k in AVV_PIC)delete AVV_PIC[k];for(const k in T2_EV)Object.assign(EVENTS[k],T2_EV[k][on?1:0]);stoneMat.color.setHex(on?0x484d56:T1_PIETRA);if(on&&!T2_TRAVI.children.length){arr(T2_TRAVI,'filanda.portale',{p:[GATE_X,0,0]});for(let i=0;i<5;i++)arr(T2_TRAVI,'filanda.trave',{p:[-26+i*13,CEIL-.42,-1.5]});}T2_TRAVI.visible=on;platMat.color.setHex(on?0x5c626c:0x6b6157);platEdge.color.setHex(on?0x24272d:0x3b2a1e);return r;};
function filandaStanza(f){const L=levelGroup,A=(n,o)=>{const m=n.includes('.')?n:'filanda.'+n;const X=o.p[0];o.p=[t2X(X),o.p[1],o.p[2]];const g=arr(L,m,o);if(o.w)g.userData.mob=[o.c==null?X:o.c,o.w];return g;},boss=isBossFloor(f),R=x=>x+rand(-.3,.3),q=f%3,gira=(g,v,ax)=>{G.props.push({o:g,spin:v,ax:ax||'z'});return g;};
  for(const x of WIN_X)A('ferro.ghisa',{p:[x,7.03,-3.10]});
  for(const x of [-22.4,-5.2,18.9])A('ferro.pilastro',{p:[x,0,-2.86]});
  A('ferro.tuboV',{p:[-29.6,0,-2.95],k:[1,2.1,1]});A('ferro.tuboV',{p:[24.4,0,-2.95],k:[1,2.1,1]});
  // la trasmissione: un albero lungo quanto la sala, e una puleggia sopra ogni macchina
  const YA=10.35,ZA=-2.25;for(let i=-5;i<5;i++)A('albero',{p:[i*6+1,YA,ZA]});
  const cala=(x,giu,c)=>{const h=YA-giu;gira(A('puleggia',{p:[x,YA,ZA],k:1.15}),3.2,'x');A('cinghia',{p:[x,giu,ZA],k:[1,h,1.12],c,w:1.9});};
  const telaio=x=>{A('telaio',{p:[x,0,-2.12],w:1.9});const l=A('licci',{p:[x,1.86,-2.12],w:1.9}),n=A('navetta',{p:[x,1.48,-1.72],w:1.9});T2.telai.push({l,n,x:n.position.x,f:rand(0,1),px:x});G.props.push({o:l},{o:n});cala(x+1.76,1.15,x);};
  const filatoio=x=>{A('filatoio',{p:[x,0,-2.35],w:1.6});},mucchio=(x,i)=>{if(i%3===0){A('cesta',{c:x+.3,w:1.1,p:[R(x),0,-2.1]});A('cesta',{c:x+.3,w:1.1,p:[x+.95,0,-2.45],k:.85});}else if(i%3===1)A('rotoli',{c:x+.3,w:1.1,p:[R(x),.02,-2.25],r:[0,rand(-.15,.15),0]});else{A('ferro.balla',{c:x+.3,w:1.1,p:[x-.3,0,-2.25]});A('ferro.balla',{c:x+.3,w:1.1,p:[x+1.0,0,-2.35],r:[0,.3,0]});A('ferro.balla',{c:x+.3,w:1.1,p:[x+.35,.68,-2.35],r:[0,-.15,0]});}};
  // tre disposizioni, più quella del guardiano
  const S=boss?{t:[-18.4,14.6],fi:[-25.4,21.8],m:[-12.6,8.9],q:[-8.3,6.4]}:[{t:[-18.6,-1.6,14.4],fi:[-25.6,-9.6,21.9],m:[-13.6,3.2,8.6],q:[2.4,5.6]},{t:[-26,-9.4,9.2],fi:[-18.2,-1.2,14.6],m:[-13.6,3.6,21.6],q:[21.9,5.3]},{t:[-17.8,-9.4,15.0],fi:[-26,-1.4,9.2],m:[-22.9,3.4,21.8],q:[3.4,5.4]}][q];
  S.t.forEach(telaio);S.fi.forEach(filatoio);S.m.forEach((x,i)=>mucchio(x,i+f));A('ferro.quadro',{p:[S.q[0],S.q[1],-3.06]});
  if(boss){gira(A('ferro.ruota',{p:[-1.6,8.0,-3.0],k:1.25}),.5);gira(A('ferro.ruotina',{p:[1.1,8.78,-2.94],r:[0,0,.12],k:1.25}),-.5*22/14);A('ferro.caldaia',{p:[-1.8,0,-2.4],k:1.12});T2.vap.push([-.3,.35,-2.1,2.6]);}
  else{const g=A('ferro.gabbiaventola',{p:[[-1.0,3.4,-1.0][q],[9.4,8.9,9.4][q],-3.0]});gira(arr(g,'ferro.ventola',{}),3.4);}
  for(const x of [-14.9,11.8])G.props.push({o:A('ferro.gancio',{p:[x,CEIL-.2,-1.9]}),swing:.05});
  const wood=toon(0x5a4030),metal=toon(0x3c4048);for(const x of [-21.2,2.0,12.0])if(Math.random()<.7)addBarrel(t2X(x+rand(-.4,.4)),-1.75,wood,metal);
  const z=ZONES[zoneIndex(f)];roomLight.color.setHex(boss?bossFor(f).color:z.light);roomLight.intensity=boss?1:.46;}
const _taF=t2Arredi;t2Arredi=function(f){T2.telai=[];if(!isSafeFloor(f)&&AV.dati.has('filanda.telaio')&&(f<=110||f>T2.piani))return filandaStanza(f);return _taF.apply(this,arguments);};
const _tkF=t2Tick;t2Tick=function(dt){_tkF.apply(this,arguments);vapTick(dt);if(!T2.on||G.scene!=='tower')return;const t=G.time;for(const m of T2.telai){const u=(t*.9+m.f)%2,s=u<1?1:-1,v=easeInOutCubic(clamp((u%1)/.55,0,1));m.l.position.y=1.86+Math.sin((t*.9+m.f)*Math.PI)*.13;m.n.position.x=m.x+s*(v*2-1)*1.0;const c=u%1>.55;if(c&&!m.c&&G.state==='play'&&Math.abs(P.x-m.px)<7&&audioOk()&&Math.random()<.5)note(150+Math.random()*30,{dur:.03,vol:.018});m.c=c;}};
// le lampade a gas non fanno la fiamma delle fiaccole: si vede la reticella accesa dentro il vetro
const _fcF=flmCollect;flmCollect=function(){const r=_fcF.apply(this,arguments);if(T2.on&&G.scene==='tower')for(let i=FLMS.length-1;i>=0;i--)if(towerTorches.some(t=>t.flame===FLMS[i].o)){FLMS[i].o.layers.enable(0);FLMS.splice(i,1);}return r;};
/* ---------- sbuffi di vapore: palle di fumo chiaro che crescono, salgono e si sciolgono (una forma sola ripetuta, quindi un disegno solo) ---------- */
const VAP={m:null,l:[],o:new THREE.Object3D(),c:new THREE.Color()};
function t2Nuvola(x,y,z,o){o=o||{};if(!VAP.m){const mt=toon(0xffffff,{emissive:0x8a98a6,emissiveIntensity:.55});mt.userData.keep=true;const ge=new THREE.IcosahedronGeometry(1,1);ge.userData.keep=true;VAP.m=new THREE.InstancedMesh(ge,mt,48);VAP.m.frustumCulled=false;VAP.m.count=0;VAP.m.setColorAt(0,VAP.c.setHex(0xffffff));scene.add(VAP.m);}
  for(let i=0;i<(o.n||5);i++){if(VAP.l.length>=48)VAP.l.shift();VAP.l.push({x:x+rand(-.5,.5)*(o.w||1),y:y+rand(0,.5),z:z+rand(-.4,.4),vx:(o.vx||0)+rand(-.7,.7),vy:(o.vy==null?1.8:o.vy)*rand(.6,1.2),r:(o.r||.55)*rand(.6,1.15),t:0,d:(o.d||.9)*rand(.8,1.3),c:rand(.80,1),g:rand(0,6)});}}
function vapTick(dt){const M=VAP.m;if(!M)return;let n=0;VAP.l=VAP.l.filter(p=>(p.t+=dt)<p.d);for(const p of VAP.l){const u=p.t/p.d;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vx*=1-dt*1.5;p.vy*=1-dt*.9;const k=p.r*(u<.3?easeOutCubic(u/.3):1-eI((u-.3)/.7))*(1+u*.6);VAP.o.position.set(p.x,p.y,p.z);VAP.o.rotation.set(p.g,p.g+u*2,0);VAP.o.scale.setScalar(Math.max(.001,k));VAP.o.updateMatrix();M.setMatrixAt(n,VAP.o.matrix);M.setColorAt(n,VAP.c.setRGB(p.c*.86,p.c*.92,p.c*.96));n++;}
  M.count=n;M.visible=n>0;if(n){M.instanceMatrix.needsUpdate=true;M.instanceColor.needsUpdate=true;}}
const _biV=updBossIntro;updBossIntro=function(dt){const r=_biV.apply(this,arguments);if(T2.on)vapTick(dt);return r;};
const _sfV=startFloor;startFloor=function(){VAP.l.length=0;vapTick(0);return _sfV.apply(this,arguments);};
/* ---------- l'entrata del Capofficina: suona la sirena, esce dal vapore a passi pesanti, picchia il maglio e fa fischiare le ciminiere ---------- */
const T2_ENT={passi:1,f:[[0,{ox:4.6,a:.1,b:.1,inc:.14,gi:.25}],[.74,{ox:0,a:.1,b:.1,inc:.12,gi:.55},x=>x],[.92,{a:-.95,b:-.2,inc:-.26,n:-.2,gi:.6},eO],[1.06,{a:.30,b:-.3,inc:.42,n:-.1,sq:.10,gi:.6},eI],[1.16,{a:.22,b:-.5,inc:.30,n:-.35,sq:.05,gi:.65},eS],[1.42,{a:-1,b:-.36,inc:-.26,n:-.38,sq:-.04,gi:.70},eB],[2.2,{a:-.96,b:-.32,inc:-.22,n:-.30,gi:.70,tr:1},eS],[2.85,{a:-.16,b:-.42,inc:.10,n:.02,gi:.5},eS]],
  ev:[[.02,'sirena'],[.04,'vapori'],[1.06,'martellata'],[1.44,'fischio']]};
Object.assign(ENFX,{sirena(){if(!audioOk())return;const c=AU.ctx,t=c.currentTime;for(let i=0;i<14;i++)for(const k of [1,1.005])note((300+260*Math.sin(Math.min(1,i/7)*Math.PI/2)-(i>9?(i-9)*34:0))*k,{at:t+i*.11,dur:.16,vol:.05,type:'sawtooth'});},
  vapori(e){for(let i=0;i<9;i++)later(i*.07,()=>t2Nuvola(e.x+4.4-i*.55,.2,rand(-1,1.3),{n:4,r:1.0,w:2.4,vy:2.6,d:1.1}));},
  martellata(e,c){ENFX.onda(e,c);burst(e.x-1.6,.4,0xffb45a,46,11,5,.4);burst(e.x-1.6,.4,0xfff0c0,16,7,6,.4);for(const l of T2.lampade||[])l.userData.tr=1;},
  fischio(e){sfx('legend');if(audioOk())for(const f of [880,1108,1320])note(f,{dur:.7,vol:.04,type:'square'});for(let i=0;i<7;i++)later(i*.09,()=>{t2Nuvola(e.x+.45,e.y+4.5,-.5,{n:2,r:.42,w:.7,vy:5.5,d:.8});t2Nuvola(e.x+.9,e.y+4.4,-.5,{n:2,r:.42,w:.5,vy:5.5,d:.8});});}});
const T1_ENT={golem:ENT2.golem,eni:ENI.golem};const _tmE=t2Metti;t2Metti=function(on){const r=_tmE.apply(this,arguments);ENT2.golem=on?T2_ENT:T1_ENT.golem;ENI.golem=on?[[0,4.6],[0,5.6],[0,4.8]]:T1_ENT.eni;return r;};
const T2_KB={ox:0,oy:0,gi:0,sq:0,inc:0,a:0,b:0,n:0,tr:0,k:1};
const _ebE=enBestia;enBestia=function(e,o,w,u){if(!T2.on||e.arch!=='golem')return _ebE.apply(this,arguments);const s=e.parts,L=e.enL,r=(n,ax,v)=>{if(n)enPiu(L,n.rotation,ax,v*w);},tr=o.tr*Math.sin(G.time*44);r(s.body,'y',o.gi);const g=s.g||s.blobG||s.body;if(o.sq)for(const ax of 'xyz')enPiu(L,g.scale,ax,g.scale[ax]*(ax==='y'?-o.sq:o.sq*.5)*w);
  const f=u<.74?Math.sin(u*8.4):0;s.legs.forEach((l,i)=>r(l,'x',(i?1:-1)*f*.62));r(s.torso,'z',f*.07);if(u<.74)enPiu(L,s.body.position,'y',Math.abs(f)*.10*w);
  r(s.arms[0],'x',(o.a<0?o.a*2.6:o.a*1.6)+tr*.04-f*.3);r(s.arms[0],'z',-Math.max(0,-o.a)*.12);r(s.arms[1],'x',(o.b<0?o.b*1.9:o.b*.6)+tr*.04+f*.3);r(s.arms[1],'z',Math.max(0,-o.b)*1.6);r(s.torso,'x',o.inc);r(s.head,'x',o.n+tr*.03);};
