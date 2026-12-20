
/* =========================================================
   OFFICINA: le impostazioni stanno sul banco da lavoro. Ogni scheda ha il suo attrezzo e la telecamera ci si avvicina:
   grammofono = audio, cannocchiale = grafica, leve = comandi, librone = statistiche.
   Dalla pausa in torre resta la finestra semplice.
   ========================================================= */
const OF={tab:'audio',t:0,nota:0};   // nella cantina del castello gli attrezzi sono liuto, lente e scacchiera (file 89)
const OF_P={audio:[-1.62,1.72,0],gfx:[-.45,1.62,0],keys:[.66,1.50,0],stats:[1.72,1.40,0]};
const OF_I={audio:'<path d="M4 9v6h4l5 4V5L8 9zM16.5 8.500a5 5 0 0 1 0 7M19 6a8.500 8.500 0 0 1 0 12"/>',gfx:'<circle cx="11" cy="11" r="6.500"/><path d="M16 16l5 5"/>',keys:'<path d="M7 20V9M17 20v-7M4 20h16"/><circle cx="7" cy="6" r="2.500"/><circle cx="17" cy="10" r="2.500"/>',stats:'<path d="M12 6C10 4.500 7 4 3 4v14c4 0 7 .5 9 2 2-1.500 5-2 9-2V4c-4 0-7 .5-9 2zM12 6v14"/>'};
function slOfficina(){const g=new THREE.Group(),S={g,fiamme:[],tinte:[],anim:[]};
  const p=snPiano(g,'assi',18,12,3,2,0,0,-.5,0xc8b4a0);p.rotation.x=-Math.PI/2;snPiano(g,'muro',20,9,4.5,2,0,4.5,-3.2,0xa8988e);for(const s of [-1,1]){const w=snPiano(g,'muro',8,9,2,2,s*6.0,4.5,-.6,0x8a7a72);w.rotation.y=-s*1.1;}
  const le=mat(0x3c281a,{roughness:.9});for(const x of [-3.9,3.9])mesh(rbox(.36,9,.42,.05),le,x,4.5,-2.95,g);mesh(rbox(9.5,.34,.42,.05),le,0,4.55,-2.8,g);
  arr(g,'sale.bancone',{p:[0,0,0]});const Y=1.08;
  const pietra=typeof CANT!=='undefined'&&CANT.stile==='pietra',den=(p,k,ry,n,k2)=>{const q=new THREE.Group();q.position.set(...p);q.scale.setScalar(k);q.rotation.y=ry;g.add(q);arr(q,n,{k:k2});return q;};
  if(pietra){S.gram=den([-1.62,Y,-.06],.74,.15,'cantina.liuto',1.42);S.lente=den([-.45,Y,-.06],.82,-.5,'cantina.lentona',.98);S.leve=den([.66,Y,.02],.80,0,'cantina.scacchi',1.08);}
  else{arr(g,'sale.grammofono',{p:[-1.62,Y,-.02],k:.74,r:[0,.15,0],poi:o=>S.gram=o});arr(g,'sale.lente',{p:[-.45,Y,.02],k:.82,r:[0,-.5,0],poi:o=>S.lente=o});arr(g,'sale.leve',{p:[.66,Y,.02],k:.80,poi:o=>S.leve=o});}
arr(g,'sale.librone',{p:[1.72,Y+.02,.05],k:.80,r:[.30,-.10,0]});
  if(pietra){arr(g,'cantina.candeliere',{p:[2.16,Y,-.50],k:1.25});CFX.flame(g,2.16,Y+.66,-.50,0xffa040,.7);arr(g,'cantina.clessidra',{p:[1.20,Y,-.50],k:.95});arr(g,'cantina.calamaio',{p:[-1.02,Y,.20],k:.70});}else arr(g,'sale.lampada',{p:[2.12,Y,-.52],k:.80,r:[0,.5,0]});arr(g,'sale.attrezzi',{p:[-1.55,2.95,-3.02],k:1.0});arr(g,'sale.progetti',{p:[2.95,0,-.5],k:1.1});arr(g,'sale.progetti',{p:[-3.05,0,-.9],k:.95,r:[0,1,0]});arr(g,'arredo.cassa',{p:[3.1,0,-2.2],r:[0,-.3,0]});arr(g,'arredo.botte',{p:[-3.1,0,-2.2]});
  if(pietra){arr(g,'cantina.stemma',{p:[1.15,3.98,-3.02],k:1.05});arr(g,'cantina.scaffale',{p:[-.05,3.30,-3.0],k:.70});}
  else for(const [x,y,k,v] of [[1.15,3.05,.62,1],[1.93,2.60,.42,-1.46],[.62,2.36,.36,-1.70]])arr(g,'sale.ingranaggio',{p:[x,y,-3.02],k,poi:o=>S.anim.push((dt,t)=>{o.rotation.z+=dt*.35*v;})});
  // l'orologio segna l'ora vera
  arr(g,'sale.orologio',{p:[2.95,2.75,-3.0],k:.95,poi:o=>{const h=new THREE.MeshBasicMaterial({color:0x1a1014}),L=[.20,.28].map((l,i)=>{const q=new THREE.Group();q.position.set(0,.30,.17+i*.01);o.add(q);mesh(rbox(i?.028:.042,l,.012,.004),h,0,l/2-.02,0,q,true);return q;});S.anim.push(()=>{const d=new Date(),m=d.getMinutes()+d.getSeconds()/60;L[1].rotation.z=-m/60*TAU;L[0].rotation.z=-((d.getHours()%12)+m/60)/12*TAU;});}});
  const pl=new THREE.Group();pl.position.set(0,4.4,-1.2);g.add(pl);mesh(new THREE.CylinderGeometry(.012,.012,1.2,5),le,0,-.6,0,pl,true);arr(pl,'arredo.lanterna',{p:[0,-1.35,0],k:1.5,col:{gemma:0xffc46a}});S.anim.push((dt,t)=>{pl.rotation.z=Math.sin(t*.8)*.03;});
  // la luce si posa sull'attrezzo scelto
  snLuce(S,g,.62,Y+.02,0);S.faro=new THREE.Group();S.rune.position.x=S.raggio.position.x=-1.62;slBraci(S,g,26,3,2);
  S.luci=c=>{const x=OF_P[OF.tab][0];return [[x*.6+1.0,3.0,3.2,0xffe6c8,.38,12],[0,3.0,-1.0,0xffb060,.62,7],[x,2.5,.9,0xffc070,.36,3.4],[2.1,1.9,-.3,0xffb050,.45,3],[-2.6,2.4,-1.6,0xff9a50,.40,6],[2.6,2.8,-1.8,0xff9a50,.35,6],[0,.4,1.6,0xffa860,.2,4]];};return S;}
SN.officina={sez:'settings',vista:()=>{const q=OF_P[OF.tab];return {x:q[0]*.92,ly:q[1]+.05,hw:1.12,hh:.98,d:3.0,al:.40,ox:.25};},tick(dt,S){OF.t+=dt;const x=OF_P[OF.tab][0],k=Math.min(1,dt*7);S.rune.position.x+=(x-S.rune.position.x)*k;S.raggio.position.x=S.rune.position.x;const t=G.time,v=SETTINGS.master*Math.max(SETTINGS.music,.0);
  // il grammofono balla a tempo e sputa note, tante quanto è alto il volume
  if(S.gram){const b=OF.tab==='audio'?v:0;S.gram.rotation.z=Math.sin(t*5.2)*.035*b;S.gram.scale.y=.74*(1+Math.abs(Math.sin(t*5.2))*.035*b);OF.nota-=dt*v;if(OF.tab==='audio'&&OF.nota<0&&v>.02){OF.nota=.16;burst(S.g.position.x-1.25+rand(-.1,.2),2.25,pick([0xffd27a,0xff8a9c,0x7ff0e4,0xc7a8ff]),1,1.0,1.9,-.05,S.g.position.z+.4);}}
  if(S.lente)S.lente.rotation.y=-.5+(OF.tab==='gfx'?Math.sin(t*.8)*.22:0);if(S.leve&&OF.scatto>0){OF.scatto-=dt;S.leve.position.x=.66+Math.sin(OF.scatto*60)*.012;}}};
const ofAttivo=()=>G.settingsFrom==='cellar'&&SALA.on==='officina';
const _osOf=openSettings;openSettings=function(from){const r=_osOf.apply(this,arguments),q=$('settings'),b=from==='cellar';q.classList.toggle('stanza',b);q.querySelector('.tabs').classList.toggle('bo-tabs',b);for(const t of q.querySelectorAll('.tab'))t.classList.toggle('bo-tab',b);
  if(b){const s=q.querySelector('.tab[aria-selected="true"]');OF.tab=s?s.dataset.tab:'audio';snApri('officina',slOfficina,INTER.find(i=>i.id==='bench').x,-1.0,0xffb860);}return r;};
const _csOf=closeSettings;closeSettings=function(){const a=SALA.on==='officina',r=_csOf.apply(this,arguments);if(a)snChiudi('officina');return r;};
for(const t of document.querySelectorAll('#settings .tab')){t.innerHTML=`<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">${OF_I[t.dataset.tab]}</svg><span>${t.textContent}</span>`;t.addEventListener('click',()=>{if(!ofAttivo())return;OF.tab=t.dataset.tab;OF.scatto=.25;SALA.lampo=.35;const S=SALA.set.officina,p=OF_P[OF.tab];fxRing(S.g.position.x+p[0],1.12,S.g.position.z,0xffc070,.9,.4);});}
for(const id of ['pane-keys'])$(id).addEventListener('click',()=>{OF.scatto=.25;});

/* ---------- il banco nel seminterrato: lo stesso, scolpito ---------- */
if(EV.on)cvCarica('arredo').then(()=>cvCarica('sale')).then(ok=>{if(!ok||!ARRV.banco)return;for(const o of ARRV.banco)o.traverse(q=>{if(q.isMesh||q.isPoints||q.isSprite)q.visible=false;});const x=INTER.find(i=>i.id==='bench').x,C=cellarG,n=new THREE.Group();n.position.set(x,0,-2.05);C.add(n);const f=new THREE.Group();f.position.copy(n.position);cellarFe.add(f);
  arr(n,'sale.bancone',{k:[.60,.92,.80]});const y=1.0;arr(f,'sale.grammofono',{p:[-.92,y,0],k:.58,r:[0,.3,0]});arr(f,'sale.leve',{p:[.02,y,.05],k:.50});arr(n,'sale.librone',{p:[.82,y+.02,.10],k:.50,r:[.2,-.15,0]});arr(f,'sale.lampada',{p:[1.18,y,-.35],k:.62,r:[0,.6,0]});arr(n,'sale.progetti',{p:[-1.72,0,-.25],k:.85});
  arr(n,'sale.attrezzi',{p:[0,2.55,-.95],k:.80});if(SALA.on)n.traverse(q=>{if(q.isMesh&&q.visible){q.visible=false;SALA.via.push(q);}});});
