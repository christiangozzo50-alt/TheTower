
/* =========================================================
   LE STANZE DEL SEMINTERRATO: FUCINA (qui), OFFICINA (77), SALA DEI TROFEI (78)
   Come per armadio, piedistallo e bottega: al posto della finestra di prima si entra in una stanza vera.
   I pezzi scolpiti stanno in eroi/c_sale (programma: modelli/oggetti/ambienti.py).
   ========================================================= */
/* ---------- in comune ---------- */
const SN={};      // nome della sala -> {sez: finestra, vista(): cosa inquadrare}
const _scSN=salaCam;salaCam=function(){const N=SN[SALA.on];if(!N)return _scSN();const S=SALA.set[SALA.on].g.position,t=G.time,fov=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),asp=camera.aspect,W=innerWidth,H=schermoH(),v=N.vista(),[l,r,su,giu]=snLibero(N);
  let d=Math.max(v.d||0,v.hw/(fov*asp*Math.max(.15,(r-l)/W)),v.hh/(fov*Math.max(.15,(giu-su)/H)));const C=N.c||(N.c={});for(const [k,x] of [['d',d],['x',v.x],['ly',v.ly],['z',v.z||0],['al',v.al||.35],['ox',v.ox||0]])C[k]=C[k]==null||N.salta?x:C[k]+(x-C[k])*.09;N.salta=false;d=C.d;
  const dx=-((l+r)/W-1)*fov*asp*d,dy=((su+giu)/H-1)*fov*d,X=S.x+C.x+dx,Z=S.z+C.z;slP.set(X+C.ox+Math.sin(t*.22)*.08,C.ly+C.al+dy+Math.sin(t*.31)*.02,Z+d);slL.set(X,C.ly+dy,Z);return {p:slP,l:slL};};
// lo spazio libero tra i pannelli della stanza
function snLibero(N){const W=innerWidth,H=schermoH(),q=$(N.sez),A=q.querySelector('.bo-side,.set-l'),B=q.querySelector('.bo-main,.set-r');if(!A||!B||q.hidden)return [0,W,0,H];const a=A.getBoundingClientRect(),b=B.getBoundingClientRect();
  if(b.top>a.bottom-2){const T=q.querySelector('.wr-tag:not([hidden])'),g=T&&T.getBoundingClientRect();return [0,W,Math.max(a.bottom,g?g.bottom:0)+4,b.top-6];}return b.left>a.right?[a.right,b.left,0,H]:[0,W,0,H];}
function snApri(q,fa,x,z,col){cvCarica('sale');cvCarica('arredo');SALA.set[q]||(SALA.set[q]=fa());SN[q].c=null;SN[q].salta=true;salaApri(q,x,z,col);SALA.senzaEroe=true;hero.root.visible=false;}
function snChiudi(q){if(SALA.on===q)salaChiudi();SALA.senzaEroe=false;hero.root.visible=true;}
{const _ucSN=updCamera;updCamera=function(dt){_ucSN(dt);if(SALA.on&&SN[SALA.on]){hero.root.visible=false;if(SN[SALA.on].tick)SN[SALA.on].tick(dt,SALA.set[SALA.on]);}else if(SALA.senzaEroe){SALA.senzaEroe=false;hero.root.visible=true;}};}
// pareti e pavimento di pietra o di assi
const SNT={};const snTex=k=>SNT[k]||(SNT[k]=slTex(512,512,(g,w)=>{
  if(k==='assi'){for(let i=0;i<8;i++){g.fillStyle=shade('#5a3c26',rand(.78,1.12));g.fillRect(0,i*64,w,63);g.fillStyle='rgba(0,0,0,.45)';g.fillRect(0,i*64+61,w,3);const x=(i*197)%w;g.fillRect(x,i*64,3,64);for(let j=0;j<7;j++){g.fillStyle=`rgba(${j%2?'0,0,0':'255,220,170'},${rand(.04,.10)})`;g.fillRect(rand(0,w),i*64+rand(4,56),rand(60,220),rand(1,3));}}}
  else{const p=k==='muro'?['#1b1a22','#3c3945']:['#1d1916','#4a4038'];g.fillStyle=p[0];g.fillRect(0,0,w,w);for(let r=0;r<8;r++)for(let i=-1;i<5;i++){const x=i*128+(r%2?64:0);g.fillStyle=shade(p[1],rand(.78,1.18));rrect(g,x+3,r*64+3,122,58,9);g.fillStyle='rgba(255,255,255,.05)';g.fillRect(x+10,r*64+6,106,4);g.fillStyle='rgba(0,0,0,.20)';g.fillRect(x+8,r*64+53,110,6);}for(let i=0;i<900;i++){g.fillStyle=`rgba(${Math.random()<.5?'0,0,0':'255,240,210'},${Math.random()*.07})`;g.fillRect(Math.random()*w,Math.random()*w,rand(2,9),rand(2,6));}}}));
function snPiano(g,k,w,h,rx,ry,x,y,z,col){const t=snTex(k).clone();t.needsUpdate=true;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);const m=mesh(new THREE.PlaneGeometry(w,h),mat(col||0xffffff,{map:t,roughness:.95}),x,y,z,g,true);m.receiveShadow=true;return m;}
const snFuoco=(S,g,x,y,z,s,c)=>{const f=new THREE.Mesh(new THREE.SphereGeometry(.05,4,3),new THREE.MeshBasicMaterial({color:c||0xff8a2a}));f.position.set(x,y,z);g.add(f);S.fiamme.push({o:f,s,up:-.30*s});return f;};
// anello di luce a terra, raggio: ogni sala li ha, il motore delle sale li anima
function snLuce(S,g,r,y,z){const M_=SL_MAT(),ru=mesh(new THREE.PlaneGeometry(r*2,r*2),M_.alone.clone(),0,y,z||0,g,true);ru.material.map=slRune();ru.rotation.x=-Math.PI/2;S.tinte.push([ru.material,.8]);S.rune=ru;S.anim.push(dt=>{ru.rotation.z+=dt*.2;});const ra=slRaggio(g,M_.alone.clone(),r*.35,r*.8,6,0,3.2,z||0);S.raggio=ra;S.tinte.push([ra.material,1]);}
const snTab=(L,sel,attr)=>L.map(([k,n,i])=>`<button class="tab bo-tab" role="tab" data-${attr}="${k}" aria-selected="${k===sel}"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">${i}</svg><span>${n}</span></button>`).join('');
const frI='<i class="fr-i" aria-hidden="true"></i>';

/* =========================================================
   FUCINA: l'oggetto che scegli sta sopra l'incudine. Quando lo migliori, lo fondi o lo smonti il nano lo forgia davvero:
   tre martellate, scintille, e ne esce quello nuovo. Un tocco salta i colpi.
   ========================================================= */
const FU={tab:'su',k:null,m:null,t:0,lav:null,col:0,scelta:{}};
const FU_T=[['su','Migliora','<path d="M12 21V5M5 11l7-7 7 7"/>'],['fondi','Fondi','<path d="M4 8h16l-2 9a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3zM9 2c0 2-1 2-1 4M15 2c0 2-1 2-1 4"/>'],['giu','Smonta','<path d="M6 4l5 5-3 3-5-5zM10 10l10 10M14 4l6 6-4 1-3-3z"/>']];
const FU_Q=['«Un buon ferro non mente mai.»','«Batti finché è caldo, ragazzo.»','«Ogni graffio racconta un piano della torre.»','«Portami frammenti e ti porto un\'arma.»'];
const FU_INC=1.22;     // altezza del piano dell'incudine
function slFucina(){const g=new THREE.Group(),S={g,fiamme:[],tinte:[],anim:[]},M_=SL_MAT();
  const p=snPiano(g,'sasso',18,13,4,3,0,0,-.5,0xd8c8ba);p.rotation.x=-Math.PI/2;snPiano(g,'muro',20,9,4.5,2,0,4.5,-4.95,0xb8a49a);
  for(const s of [-1,1]){const w=snPiano(g,'muro',9,9,2,2,s*6.6,4.5,-1.2,0x9a8880);w.rotation.y=-s*1.15;}
  for(const x of [-4.4,4.4])mesh(rbox(.42,9,.5,.05),mat(0x3c281a,{roughness:.9}),x,4.5,-4.5,g);mesh(rbox(11,.40,.5,.05),mat(0x3c281a,{roughness:.9}),0,5.35,-4.3,g);
  arr(g,'sale.fornace',{p:[.35,0,-4.0]});for(const [x,s] of [[-.62,.85],[-.28,1.15],[.05,1.3],[.38,1.1],[.68,.8]])snFuoco(S,g,.35+x,.66+s*.16,-3.35,s,0xff7a20);
  for(const s of [-1,1])snFuoco(S,g,.35+s*.42,2.98,-3.18,.20,0xffb040);
  arr(g,'sale.attrezzi',{p:[-3.05,2.15,-4.72]});arr(g,'sale.crogiolo',{p:[2.65,0,-2.05],r:[0,-.35,0]});arr(g,'sale.vasca',{p:[-2.75,0,-2.5],r:[0,.4,0]});arr(g,'sale.lingotti',{p:[1.75,0,-.95],r:[0,.5,0],k:1.1});arr(g,'sale.lingotti',{p:[3.4,0,-.9],r:[0,-.7,0],k:.9,col:{oro:0xb8c0cc}});
  arr(g,'arredo.mantice',{p:[2.75,.52,-3.35],r:[0,-.5,0],k:1.2,poi:o=>S.anim.push((dt,t)=>{o.scale.y=1.2*(.86+.20*Math.sin(t*1.5));})});arr(g,'arredo.botte',{p:[-3.9,0,-3.5]});arr(g,'arredo.cassa',{p:[3.9,0,-3.0],r:[0,.3,0]});
  for(const [x,z,y] of [[-1.9,-3.0,3.2],[2.2,-2.8,3.4],[3.3,-3.4,3.0]])arr(g,'sale.catena',{p:[x,y,z],poi:o=>S.anim.push((dt,t)=>{o.rotation.z=Math.sin(t*.7+x)*.04;})});
  snLuce(S,g,1.45,.02,0);arr(g,'arredo.incudine',{p:[0,0,0],k:1.34,r:[0,-.06,0]});S.posto=new THREE.Group();S.posto.position.set(.22,1.98,.05);g.add(S.posto);
  S.nano=persona('n_fabbro',g,gesti_forgia,{poi:(R,io)=>{R.root.position.set(-1.10,0,-.72);R.root.rotation.y=.95;R.root.scale.set(1.30,.98,1.30);R.pelvis.position.y=.95*.72;for(const l of R.legs)l.hip.scale.y=.72;R.head.scale.multiplyScalar(1.10);io.ry=.95;
    arr(R.arms[0].wr,'arredo.martello',{p:[0,-.03,0],k:1.45});arr(R.arms[1].wr,'arredo.tenaglie',{p:[0,-.02,0],k:1.1});}});
  slBraci(S,g,60,3.6,3.6);S.luci=c=>{const f=FU.lav?1:0;return [[1.5,3.0,3.4,0xffe0bc,.40,12],[.35,1.3,-2.5,0xff8a30,1.15,8],[-2.2,2.6,-1.6,0xffa050,.55,6],[2.4,2.0,-1.6,0xff8a3a,.60,6],[0,1.9,1.0,c,.55+f*.3,5],[.35,3.4,-2.6,0xff6a20,.45,7],[0,.4,1.4,c,.22,4]];};return S;}
// il nano: aspetta col martello sulla spalla; quando lavora batte con tutto il corpo
function gesti_forgia(R,dt,g){const t=g.t,b=Math.sin(t*1.9),L=FU.lav;let u=0,h=0;      // u: quanto alza il martello, h: quanto è giù sul pezzo
  if(L&&L.t<L.fine){const q=L.t-L.pr;let i=Math.floor(q/L.pa);if(q>=0&&i<L.n){const f=(q-i*L.pa)/L.pa;u=f<.62?easeInOutCubic(f/.62):f<.78?1-Math.pow((f-.62)/.16,2):0;h=f<.62?(i?1-Math.min(1,f/.30):0):f<.78?Math.pow((f-.62)/.16,2):1;}}
  const U=u,D=h,a=clamp(vvS(g.S,'a',L?1:0,dt||.016,1.4,1),0,1),y=L?0:geSguardo(R,g,dt,.35);
  ge(R.pelvis,0,-.10,0);ge(R.torso,.16+b*.015*(1-a)-U*.22+D*.30,y*.15+.05+U*.18-D*.12,0);ge(R.chest,b*.02*(1-a)-U*.14+D*.16,y*.15);ge(R.head,.10+a*.12+U*.10-D*.10,y*.6,Math.sin(t*.5)*.04*(1-a));
  ge(R.arms[0].sh,lerp(-1.05+b*.015,lerp(-1.15,-2.35,U)+D*.40,a),lerp(-.10,.30,a),lerp(-.42,-.16,a));ge(R.arms[0].el,lerp(-1.95,-1.45,a));ge(R.arms[0].wr,lerp(-.25,-.75-D*.15+U*.25,a));
  ge(R.arms[1].sh,-.82+b*.01-D*.05,-.30,.16);ge(R.arms[1].el,-.55);ge(R.arms[1].wr,.2);ge(R.legs[0].hip,-.10,-.15,-.15);ge(R.legs[1].hip,.10,.15,.15);ge(R.legs[0].knee,.12+D*.12);ge(R.legs[1].knee,.05+D*.12);}
SN.fucina={sez:'forge',vista:()=>({x:-.12,ly:1.42,hw:1.80,hh:1.50,d:4.8,al:.42}),tick:fuTick};
/* ---------- l'oggetto sull'incudine ---------- */
function fuModello(o){const g=new THREE.Group(),q=new THREE.Group(),w=!o.slot;g.add(q);const m=w?applyVariant(buildWeaponMesh(o.type,o.rarity,o.effect),o).g:gearModel(o);q.add(m);if(w)m.rotation.y=Math.PI/2;m.traverse(c=>{if(c.isPoints)c.visible=false;});
  q.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(q),c=b.getCenter(new THREE.Vector3()),s=b.getSize(new THREE.Vector3()),k=(w?1.85:.98)/Math.max(s.x,s.y,.01);q.position.set(-c.x*k,-c.y*k,-c.z*k);q.scale.setScalar(k);g.userData.arma=w;return g;}
function fuMostra(k,fn,hex){if(FU.k===k&&FU.m)return;FU.k=k;const S=SALA.set.fucina;if(!S||SALA.on!=='fucina')return;if(FU.m){S.posto.remove(FU.m);FU.m=null;}if(hex!=null)salaTinta(hex);if(!fn)return;try{FU.m=fn();S.posto.add(FU.m);FU.t=0;SALA.lampo=Math.max(SALA.lampo,.35);SALA.rot=0;}catch(e){console.warn('fucina',e);}}
// quando arrivano le forme scolpite l'oggetto si ridisegna
function fuRifai(){if(SALA.on!=='fucina'||FU.lav)return;FU.k=null;fuCentro();}
function fuCentro(){if(FU.tab==='giu'&&FU.r!=null){const R=RARITY[FU.r];fuMostra('r'+FU.r,()=>{const g=boModello('merce.frammento',{gemma:R.hex}),q=new THREE.Group();g.position.y=-.5;q.add(g);return q;},R.hex);return;}
  const it=fgSel&&itemById(fgSel);if(!it){fuMostra('',null);return;}const o=it.w||it.g;fuMostra(it.id+'|'+o.rarity,()=>fuModello(o),RARITY[o.rarity].hex);if(it.w)avCarica(o.type).then(()=>{if(FU.vist!==o.type){FU.vist=o.type;fuRifai();}});}
function fuTick(dt,S){const L=FU.lav,g=FU.m,p=S.posto;FU.t+=dt;let giu=0;
  if(L){L.t+=dt;giu=L.t<L.pr?easeInOutCubic(clamp(L.t/L.pr,0,1)):L.t<L.fine?1:1-easeInOutCubic(clamp((L.t-L.fine)/.55,0,1));
    const q=L.t-L.pr,i=Math.floor((q-L.pa*.78)/L.pa);if(q>0&&i>=L.b&&L.b<L.n){L.b++;fuColpo(S,L.b===L.n);if(L.b===L.n)fuEsce();}
    if(L.t>L.fine+.55){FU.lav=null;$('forge').classList.remove('lavora');renderForge();}}
  if(!g)return;const e=easeOutBack(Math.min(1,FU.t/.35)),w=g.userData.arma,t=G.time,y0=FU_INC+(w?.13:.36)-1.98;
  p.position.y=1.98+lerp(Math.sin(t*1.5)*.045+(w?.10:0),y0,giu);g.scale.setScalar(Math.max(.01,e));
  // a riposo galleggia e si fa guardare (le armi oscillano di profilo, le armature girano); in lavorazione si corica sul ferro
  if(w){g.rotation.set(lerp(Math.sin(t*.9)*.10,-1.25,giu),lerp(Math.sin(t*.6)*.35+SALA.rot,.12,giu),lerp(1.95,1.62,giu),'YXZ');}else g.rotation.set(lerp(0,-.25,giu),lerp(FU.t*.55-.4+SALA.rot,.5,giu),0);
  if(!L&&Math.random()<dt*7)burst(S.g.position.x+rand(-.7,.7),rand(1.5,2.4),SALA.cT.getHex(),1,.3,.6,-.1,S.g.position.z+rand(-.3,.4));}
function fuColpo(S,ultimo){const x=S.g.position.x+.02,z=S.g.position.z+.1,y=FU_INC+.12;sfx('hit');if(sbOk()){S_('clash',ultimo?1:.75,{rate:rand(.82,.95)});S_('ring',ultimo?.6:.35,{rate:ultimo?.8:1});}
  burst(x,y,0xffd27a,ultimo?34:20,ultimo?7:5.5,3.5,.45,z);burst(x,y,0xffffff,8,4,2.5,.4,z);fxRing(x,y,z,0xffb050,ultimo?1.6:1.0,.35);shake(ultimo?.10:.045);SALA.lampo=Math.max(SALA.lampo,ultimo?.55:.30);}
// all'ultimo colpo esce l'oggetto nuovo
function fuEsce(){const L=FU.lav;FU.k=null;if(L.m)fuMostra(L.k,L.m,L.hex);else fuMostra('',null);salaTinta(L.hex);salaBagliore(L.hex);sfx(L.suono||'lvl');}
const salaBagliore=c=>{const p=SALA.set[SALA.on].g.position;burst(p.x,1.1,c,40,6,3.5,.3,p.z+.2);fxRing(p.x,1.35,p.z+.2,c,1.8,.5,true,0);SALA.lampo=.6;};
// n colpi; m: cosa compare alla fine
function fuForgia(n,o){FU.lav=Object.assign({t:0,b:0,n,pr:.30,pa:n>1?.46:.50},o);FU.lav.fine=FU.lav.pr+n*FU.lav.pa+.10;$('forge').classList.add('lavora');}
$('forge').addEventListener('click',()=>{const L=FU.lav;if(L&&L.t>.12&&L.b<L.n){L.t=L.pr+L.n*L.pa;L.b=L.n-1;}},true);
/* ---------- pannelli ---------- */
const fuOrd=L=>L.slice().sort((a,b)=>(b.w||b.g).rarity-(a.w||a.g).rarity||((b.w||b.g).up||0)-((a.w||a.g).up||0));
const fuIc=it=>it.w?WTYPES[it.w.type].icon:GEAR[it.g.slot].icon;
function fuCarta(it,sotto,rib){const o=it.w||it.g,R=RARITY[o.rarity];return `<button class="bo-c" data-id="${it.id}" aria-pressed="${it.id===fgSel}" style="--rc:${R.css}"><span class="bo-im">${picPigra(o,fuIc(it),it.id)}${rib?`<em>${rib}</em>`:''}${o.up?`<i class="up">+${o.up}</i>`:''}</span><b>${esc(o.name)}</b>${sotto}</button>`;}
// quello che diventerebbe dopo il miglioramento (solo i numeri)
function fuDopo(o){const c=Object.assign({},o);try{upgradeItem(c);}catch(e){}return c;}
renderForge=function(){if(!$('fgTabs'))return;$('fgFrag').textContent=fmtC(FRAG.n);$('fgTabs').innerHTML=snTab(FU_T,FU.tab,'ft');const box=$('fgList'),y=box.scrollTop,x=box.scrollLeft,T=FU.tab,det=$('fgDetail'),act=$('fgAct'),tag=$('fgTag');let L,html='';
  if(T==='su'){L=fuOrd(INV.items);if(!L.some(i=>i.id===fgSel))fgSel=(L.find(i=>isEquipped(i.id))||L[0]||{}).id||null;
    html=L.map(it=>{const o=it.w||it.g,mx=o.rarity>=MAX_R||ogEx(o),c=UPC[o.rarity];return fuCarta(it,mx?'<span class="bo-p su">Al massimo</span>':`<span class="bo-p${FRAG.n<c?' no':''}">${frI}${fmtC(c)}</span>`,isEquipped(it.id)?'Indossato':'');}).join('');}
  else if(T==='fondi'){const R=fuseReady();L=R.map(r=>r.it);if(FU.nuovo&&itemById(FU.nuovo))fgSel=FU.nuovo;else if(!L.some(i=>i.id===fgSel))fgSel=(L[0]||{}).id||null;html=R.map(({it,n})=>fuCarta(it,`<span class="bo-p${FRAG.n<fuseC((it.w||it.g).rarity)?' no':''}">${frI}${fmtC(fuseC((it.w||it.g).rarity))}</span>`,`Ne hai ${n}`)).join('');}
  else{L=fuOrd(INV.items.filter(i=>!isEquipped(i.id)));if(FU.r!=null&&!bulkOf(FU.r).length&&!bulkEq(FU.r).length)FU.r=null;if(FU.r==null&&!L.some(i=>i.id===fgSel)){const r=RARITY.findIndex((_,r)=>bulkOf(r).length||bulkEq(r).length);if(r>=0)FU.r=r;else fgSel=(L[0]||{}).id||null;}
    let a='';for(let r=0;r<RARITY.length;r++){const n=bulkOf(r).length,ne=bulkEq(r).length;if(!n&&!ne)continue;const R=RARITY[r];a+=`<button class="bo-c" data-r="${r}" aria-pressed="${FU.r===r}" style="--rc:${R.css}"><span class="bo-im">${boPic('fr'+r,'merce.frammento',{gemma:R.hex})?`<img src="${BO_PIC['fr'+r]}" alt="">`:svg('')}<u>${n+ne}</u></span><b>${R.name}</b><span class="bo-p">${frI}+${fmtC(n*DISM[r])}</span></button>`;}
    html=(a?`<div class="bo-h"><b>Tutti di una rarità</b></div>${a}`:'')+(L.length?`<div class="bo-h"><b>Uno alla volta</b></div>${L.map(it=>fuCarta(it,`<span class="bo-p">${frI}+${DISM[(it.w||it.g).rarity]}</span>`)).join('')}`:'');}
  box.innerHTML=html||`<p class="note" style="width:min(320px,88vw);margin:0;padding-left:18px">${T==='fondi'?'Niente da fondere, per ora. Servono oggetti dello stesso tipo e rarità: 5 per una Non comune, 6 per una Rara, 8 per un\'Epica, 12 per una Leggendaria, 15 oltre. E qualche frammento per la forgia.':T==='su'?'L\'armadio è vuoto: armi e armature si trovano nei forzieri della torre.':'Non c\'è niente da smontare.'}</p>`;box.scrollTop=y;box.scrollLeft=x;
  if(T==='giu'&&FU.r!=null){const r=FU.r,R=RARITY[r],n=bulkOf(r).length,ne=bulkEq(r).length,gn=n*DISM[r];tag.hidden=false;tag.style.setProperty('--rc',R.css);tag.innerHTML=`<small>Da smontare</small><b>${n+ne} ${n+ne===1?'oggetto':'oggetti'}</b>`;
    det.innerHTML=`<b class="n" style="--rc:${R.css}">${R.name}</b><span class="fg-nota">Ogni oggetto vale <b>${DISM[r]}</b> ${DISM[r]===1?'frammento':'frammenti'}. ${ne?`Ne indossi ${ne}: prima di toccarl${ne===1?'o':'i'} il fabbro ti chiede cosa fare. `:''}I pezzi dei set restano al sicuro.</span>`;
    act.innerHTML=`<button class="wr-go" data-fg="tutti"><b>${fgArm===r?'Confermi?':'Smonta tutti'}</b><span class="bo-pr">${frI}+${fmtC(gn)}</span></button>`;fuCentro();return;}
  const it=fgSel&&itemById(fgSel);tag.hidden=!it;if(!it){det.innerHTML=`<span class="fg-nota">I <b>frammenti</b> si ottengono smontando gli oggetti che non usi. Con quelli il fabbro alza di una rarità quelli a cui tieni.</span>`;act.innerHTML='';fuCentro();return;}
  const o=it.w||it.g,R=RARITY[o.rarity],R2=RARITY[o.rarity+1],eq=isEquipped(it.id),ex=ogEx(o);tag.style.setProperty('--rc',R.css);tag.innerHTML=`<small>${R.name}</small><b>${esc(o.name)}${o.up?' +'+o.up:''}</b>`;const passa=R2?`<span class="fg-pas"><span style="color:${R.css}">${R.name}</span><i>→</i><span style="color:${R2.css}">${R2.name}</span></span>`:'';
  if(T==='su'){const c=UPC[o.rarity],nf=RARITY_FROM[o.rarity+1],mx=o.rarity>=MAX_R||ex,bl=!mx&&forgeBest()<nf,pr=!mx&&fuseOk(o)&&fuseGroup(it).length>=fuseN(o.rarity);
    det.innerHTML=`<b class="n" style="--rc:${R.css}">${esc(o.name)}</b>${mx?`<div class="wr-st">${wrStats(o,o)}</div><span class="fg-nota">${ex?'Arma esclusiva: è già alla sua forma migliore.':'È già alla rarità più alta.'}</span>`:`${passa}<div class="wr-st">${wrStats(fuDopo(o),o)}</div>${bl?`<span class="bo-no">Il fabbro impara a fare oggetti ${R2.name} quando arrivi al piano ${nf}.</span>`:FRAG.n<c?`<span class="bo-no">Ti mancano ${fmtC(c-FRAG.n)} frammenti: smonta quello che non usi.</span>`:''}${pr?`<button class="fg-vai" data-fg="vaifondi">Ne hai ${fuseN(o.rarity)} dello stesso tipo: fonderli costa ${fmtC(fuseC(o.rarity))} frammenti</button>`:''}`}`;
    act.innerHTML=(mx?'<button class="wr-go" disabled><b>Al massimo</b></button>':`<button class="wr-go" data-fg="su" ${bl||FRAG.n<c?'disabled':''}><b>Migliora</b><span class="bo-pr">${frI}${fmtC(c)}</span></button>`)+(eq?'':`<button class="mini del${FU.arm===it.id?' arm':''}" data-fg="giu">${FU.arm===it.id?'Sicuro?':`Smonta<br>+${DISM[o.rarity]}`}</button>`);}
  else if(T==='fondi'&&FU.nuovo===it.id){det.innerHTML=`<b class="n" style="--rc:${R.css}">${esc(o.name)}</b><span class="fg-pas" style="color:${R.css}">${R.name}</span><div class="wr-st">${wrStats(o,o)}</div><span class="fg-nota">Appena uscito dalla forgia: lo trovi nell'armadio.</span>`;act.innerHTML='<button class="wr-go" data-fg="avanti"><b>Avanti</b></button>';}
  else if(T==='fondi'){const n=fuseGroup(it).length,N=fuseN(o.rarity),C=fuseC(o.rarity),pov=FRAG.n<C;det.innerHTML=`<b class="n" style="--rc:${R.css}">${esc(o.name)}</b>${passa}<span class="fg-nota">Il fabbro ne prende <b>${N}</b> e ne fa <b>1</b> ${R2.name}. ${n>=2*N?`Puoi farlo ${Math.floor(n/N)} volte. `:''}Usa prima i peggiori${o.slot?'':' e tiene il modello di questo'}${eq?'; il nuovo resta addosso a chi lo portava':''}.</span>${pov?`<span class="bo-no">Ti mancano ${fmtC(C-FRAG.n)} frammenti: smonta quello che non usi.</span>`:''}`;act.innerHTML=`<button class="wr-go" data-fg="fondi" ${pov?'disabled':''}><b>Fondi ${N} in 1</b><span class="bo-pr">${frI}${fmtC(C)}</span></button>`;}
  else{det.innerHTML=`<b class="n" style="--rc:${R.css}">${esc(o.name)}</b><div class="wr-st">${wrStats(o,o)}</div><span class="fg-nota">Smontandolo lo perdi e ottieni <b>${DISM[o.rarity]}</b> ${DISM[o.rarity]===1?'frammento':'frammenti'}.${o.set?' Fa parte di un set.':''}</span>`;act.innerHTML=`<button class="wr-go" data-fg="giu"><b>${FU.arm===it.id?'Confermi?':'Smonta'}</b><span class="bo-pr">${frI}+${DISM[o.rarity]}</span></button>`;}
  fuCentro();};
const _fuDopo=it=>{if(isEquipped(it.id))applyLoadout();};
$('forge').addEventListener('click',e=>{if(FU.lav)return;const tb=e.target.closest('[data-ft]');if(tb){FU.tab=tb.dataset.ft;FU.nuovo=null;if(FU.tab==='giu')fgSel=null;FU.r=null;FU.arm=fgArm=null;sfx('ui');$('fgList').scrollTop=$('fgList').scrollLeft=0;renderForge();return;}
  const rr=e.target.closest('.bo-c[data-r]');if(rr){FU.r=+rr.dataset.r;FU.arm=fgArm=null;sfx('ui');renderForge();return;}
  const c=e.target.closest('.bo-c[data-id]');if(c){fgSel=c.dataset.id;FU.nuovo=null;FU.r=null;FU.arm=fgArm=null;sfx('ui');renderForge();return;}
  const b=e.target.closest('[data-fg]');if(!b||b.disabled)return;const it=fgSel&&itemById(fgSel),o=it&&(it.w||it.g),a=b.dataset.fg;
  if(a==='avanti'){FU.nuovo=null;fgSel=null;sfx('ui');renderForge();return;}
  if(a==='vaifondi'){FU.tab='fondi';sfx('ui');renderForge();return;}
  if(a==='su'){const up=UPC[o.rarity];if(FRAG.n<up||o.rarity>=MAX_R||ogEx(o)||forgeBest()<RARITY_FROM[o.rarity+1])return;FRAG.n-=up;saveFrag();upgradeItem(o);saveInv();_fuDopo(it);$('fgFrag').textContent=fmtC(FRAG.n);fuForgia(3,{k:it.id+'|'+o.rarity,m:()=>fuModello(o),hex:RARITY[o.rarity].hex,suono:o.rarity>=4?'legend':'lvl'});return;}
  if(a==='fondi'){const o0=it.w||it.g;if(!fuseOk(o0)||fuseGroup(it).length<fuseN(o0.rarity)||FRAG.n<fuseC(o0.rarity))return;const eq=fuseGroup(it).some(i=>isEquipped(i.id));fuseItems(it.id);const nu=itemById(wrSel);if(!nu)return;if(eq)_fuDopo(nu);fgSel=FU.nuovo=nu.id;$('fgFrag').textContent=fmtC(FRAG.n);const q=nu.w||nu.g;fuForgia(3,{k:nu.id+'|'+q.rarity,m:()=>fuModello(q),hex:RARITY[q.rarity].hex,suono:'lvl'});return;}
  if(a==='giu'){if(!it||isEquipped(it.id))return;if(FU.arm!==it.id){FU.arm=it.id;sfx('ui');renderForge();return;}FU.arm=null;FRAG.n+=DISM[o.rarity];saveFrag();INV.items=INV.items.filter(i=>i.id!==it.id);saveInv();$('fgFrag').textContent=fmtC(FRAG.n);fuForgia(1,{k:'',m:null,hex:RARITY[o.rarity].hex,suono:'slam'});return;}
  if(a==='tutti'){const r=FU.r;if(fgArm!==r){fgArm=r;sfx('ui');renderForge();return;}const eq=bulkEq(r),R=RARITY[r];const via=con=>{const n=bulkOf(r).length+(con?eq.length:0);G.state='forge';if(!n){fgArm=null;renderForge();return;}bulkDo(r,con);fuForgia(1,{k:'',m:null,hex:R.hex,suono:'slam'});};
    if(!eq.length){via(false);return;}const u=eq.length===1,gn=eq.length*DISM[r];G.state='ask';askOpen({ey:'Smontaggio',t:u?'Hai un oggetto indossato':`Hai ${eq.length} oggetti indossati`,d:`${u?'È':'Sono'} di rarità ${R.name}. Vuoi smontare anche ${u?'quello':'quelli'} (+${gn} frammenti) o ${u?'conservarlo':'conservarli'}?`,yes:u?'Smonta anche quello':'Smonta anche quelli',no:u?'Conservalo':'Conservali',onYes:()=>via(true),onNo:()=>via(false)});}});
$('fgList').addEventListener('wheel',e=>{const b=$('fgList');if(b.scrollWidth>b.clientWidth+4&&b.scrollHeight<=b.clientHeight+4&&Math.abs(e.deltaY)>Math.abs(e.deltaX)){b.scrollLeft+=e.deltaY;e.preventDefault();}},{passive:false});
const _ofFu=openForge;openForge=function(){if(G.state!=='cellar')return;FU.tab='su';FU.nuovo=null;FU.r=null;FU.arm=null;FU.k=null;FU.lav=null;cvCarica('merce');const eq=eqOf(G.cls.id);_ofFu();fgSel=eq.weapon||null;$('fgQuote').textContent=FU_Q[dayNo()%FU_Q.length];snApri('fucina',slFucina,FORGE_X,-1.0,0xffa040);FU.k=null;renderForge();setTimeout(()=>$('fgClose').focus(),60);};
const _cfFu=closeForge;closeForge=function(){FU.lav=null;$('forge').classList.remove('lavora');const S=SALA.set.fucina;if(S&&FU.m){S.posto.remove(FU.m);FU.m=null;}FU.k=null;_cfFu();snChiudi('fucina');};
