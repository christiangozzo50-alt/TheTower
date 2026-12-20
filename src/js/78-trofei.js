
/* =========================================================
   SALA DEI TROFEI (la bacheca): missioni davanti al tabellone, bestiario col mostro vero che gira sulla pedana,
   classifica col podio e gli eroi dei primi tre. Alle pareti i ritratti dei guardiani che hai già incontrato.
   ========================================================= */
const TR={m:null,k:null,best:null,t:0,pod:[],ver:0};
const TR_X=9.4;      // il podio sta più in là, nella stessa sala
const TR_I={tro:'<path d="M9 4h6M6 5h12v15H6zM9 10h6M9 14h4"/>',best:'<path d="M12 4c-5 0-8 3.500-8 7.500 0 2.500 1 4 3 5V20h10v-3.500c2-1 3-2.500 3-5C20 7.500 17 4 12 4zM9 11v2M15 11v2M12 17v3"/>',lb:'<path d="M9 20V8h6v12M3 20v-7h6M15 20v-9h6v9M2 20h20"/>'};
const TR_Q=['Ogni impresa lascia un segno su queste pareti.','Chi sale in alto, qui trova il suo nome.','I guardiani ti osservano dalle cornici.'];
function slTrofei(){const g=new THREE.Group(),S={g,fiamme:[],tinte:[],anim:[],quadri:[]},M_=SL_MAT();
  const p=snPiano(g,'sasso',34,13,8,3,4,0,-.5,0xb0a8b8);p.rotation.x=-Math.PI/2;snPiano(g,'muro',36,10,9,2.5,4,5,-4.2,0x9088a0);
  // tappeto rosso con i bordi d'oro
  for(const x of [0,TR_X]){const t=mesh(new THREE.PlaneGeometry(3.4,7),mat(0x6d1420,{roughness:1}),x,.012,-.4,g,true);t.rotation.x=-Math.PI/2;t.receiveShadow=true;for(const s of [-1,1]){const o=mesh(new THREE.PlaneGeometry(.12,7),M_.oro,x+s*1.6,.016,-.4,g,true);o.rotation.x=-Math.PI/2;}}
  for(const x of [-6.3,-2.75,2.75,6.3,12.6])slColonna(g,x,-3.6,7.6,.28);
  arr(g,'sale.tabellone',{p:[0,2.55,-3.95],k:1.0});const tx=slStendardo(),bm=mat(0xffffff,{map:tx,side:THREE.DoubleSide,roughness:.95});
  for(const [x,y] of [[TR_X-2.4,3.7],[TR_X+2.4,3.7]]){const q=new THREE.PlaneGeometry(1.4,3.1,6,12),m=mesh(q,bm,x,y,-4.0,g,true),b=q.attributes.position,b0=b.array.slice();S.anim.push((dt,t)=>{for(let i=0;i<b.count;i++){const d=(1.55-b0[i*3+1])/3.1;b.setZ(i,Math.sin(t*1.5+d*4+x)*.10*d);}b.needsUpdate=true;});}
  arr(g,'sale.scudo',{p:[TR_X,4.0,-4.05],k:1.15});
  // ritratti dei guardiani
  for(const [x,y] of [[-4.0,3.75],[-5.2,2.35],[-3.75,1.75],[4.0,3.75],[5.2,2.35],[3.75,1.75]]){const c=arr(g,'sale.cornice',{p:[x,y,-4.08],k:.92});const m=mesh(new THREE.PlaneGeometry(1.0,1.2),new THREE.MeshBasicMaterial({color:0x1a1420}),0,0,.01,c,true);S.quadri.push(m);}
  // coppe sui plinti e pedana al centro
  for(const [x,z,k,c] of [[-2.35,-1.9,.82,0xd9a441],[2.35,-1.9,.82,0xc0c8d4]]){mesh(rbox(.9,1.0,.9,.04),M_.pietra,x,.5,z,g);mesh(rbox(1.0,.10,1.0,.03),M_.oro,x,1.02,z,g);arr(g,'sale.coppa',{p:[x,1.07,z],k,col:{oro:c}});}
  slCil(1.42,1.52,.18,M_.pietra,0,.09,0,g);slCil(1.14,1.20,.14,M_.chiara,0,.25,0,g);slAnello(1.44,.035,M_.oro,0,.18,0,g,true);slAnello(1.16,.04,M_.luce,0,.325,0,g,true);snLuce(S,g,1.05,.335,0);S.posto=new THREE.Group();S.posto.position.set(0,.33,0);g.add(S.posto);
  // il podio
  arr(g,'sale.podio',{p:[TR_X,0,-.6],k:1.12});S.pod=[0,-1.512,1.512].map((x,i)=>{const q=new THREE.Group();q.position.set(TR_X+x,[.90,.586,.407][i],-.6);g.add(q);return q;});
  for(const x of [-2.5,2.5])slBraciere(S,g,x,.35,1.0);for(const x of [TR_X-2.9,TR_X+2.9])slBraciere(S,g,x,-.8,1.1);slBraci(S,g,50,8,4);
  S.luci=c=>{const L=bdTab==='lb',x=L?TR_X:0;return [[x+1.5,3.4,3.8,0xffe8cc,.46,13],[x-1.9,2.6,-1.6,L?0xffc46a:c,.75,7],[x+1.9,2.6,-1.6,L?0xffc46a:c,.75,7],[x-2.6,1.9,-.2,0xff9a3a,.65,6],[x+2.6,1.9,-.2,0xff9a3a,.65,6],[x,4.6,-2.2,0xffc070,bdTab==='tro'?.85:.5,8],[x,.5,1.4,c,.22,4]];};return S;}
SN.trofei={sez:'board',vista:()=>bdTab==='lb'?{x:TR_X,ly:1.62,z:-.6,hw:2.35,hh:1.85,d:5.2,al:.35}:bdTab==='best'?{x:0,ly:1.36,hw:1.55,hh:1.42,d:4.6,al:.42}:{x:0,ly:2.05,z:-2.0,hw:2.55,hh:1.95,d:4.6,al:.25},
  tick(dt,S){TR.t+=dt;const m=TR.m;if(m){const e=easeOutBack(Math.min(1,TR.t/.35));S.posto.scale.setScalar(Math.max(.01,e));S.posto.rotation.y=(m.gira===0?Math.sin(G.time*.5)*.35:TR.t*.45)+SALA.rot+(m.ry||0);if(m.p&&m.p.tick&&!m.buio)for(const f of m.p.tick){try{f(m.p,G.time,dt);}catch(e){m.p.tick=null;break;}}}
    const box=$('bdPodio');if(bdTab!=='lb'||!TR.pod.length){if(box.childElementCount)box.textContent='';return;}TR.pod.forEach((q,i)=>{const s=box.children[i];if(!s)return;boV.set(S.g.position.x+S.pod[i].position.x,-.06,S.g.position.z+.1).project(camera);s.style.left=((boV.x+1)/2*innerWidth)+'px';s.style.top=((1-boV.y)/2*innerHeight)+'px';});}};
/* ---------- il mostro sulla pedana ---------- */
function trVia(){const S=SALA.set.trofei;if(S&&TR.m){S.posto.remove(TR.m.g);if(TR.m.butta)disposeObj(TR.m.butta);}TR.m=null;}
const trForma=k=>{const b=k.startsWith('boss:')?k.slice(5):null,e=b?EVBO[b]:EVN[k],c=b?CV_B[b]:CV_F[k];return e?(EV.dati.get(e)?null:evCarica(e)):c?(CV_PAL[c]?null:cvCarica(c)):null;};
const TR_NERO=new THREE.MeshBasicMaterial({color:0x0b0810});TR_NERO.userData.keep=true;
function trMostro(k){if(TR.k===k)return;TR.k=k;trVia();if(!k||SALA.on!=='trofei')return;const att=EV.on&&trForma(k);if(att){const v=TR.ver;att.then(()=>{if(TR.k===k&&v===TR.ver){TR.k=null;trMostro(k);}});return;}
  try{const S=SALA.set.trofei,p=bestModel(k);if(!p||!p.root)return;const r=p.root,b=BEST[k],visto=!!(b&&b.s),boss=k.startsWith('boss:');if(p.bar)p.bar.visible=false;r.position.set(0,0,0);r.rotation.y=0;r.updateMatrixWorld(true);const f=psFrame(r,1.0,0),q=new THREE.Group(),s=p.rig&&p.rig.model?clamp((boss?2.35:2.0)/(2.1*p.rig.model.getWorldScale(new THREE.Vector3()).y),.3,2.6):clamp((boss?2.45:2.05)/Math.max(.4,f.h),.3,2.6);q.scale.setScalar(s);q.add(r);
    if(!visto)r.traverse(o=>{if(o.isMesh)o.material=o.material===OUT?OUT:TR_NERO;else if(o.isPoints||o.isSprite)o.visible=false;});
    S.posto.add(q);TR.m={g:q,p,butta:r,buio:!visto,gira:0,ry:.25};TR.t=0;salaTinta(visto?boss?bestColore(k):0xff8a5a:0x6a6480);SALA.lampo=.45;SALA.rot=0;}catch(e){console.warn('trofei',k,e);}}
const bestColore=k=>{const a=k.slice(5),b=BOSS_LIST.find(x=>x[1]===a);return b&&b[3]||0xffb347;};
function trCoppa(){if(TR.k==='coppa')return;TR.k='coppa';trVia();const S=SALA.set.trofei,q=new THREE.Group();arr(q,'sale.coppa',{k:1.15});S.posto.add(q);TR.m={g:q};TR.t=0;salaTinta(0xffc46a);}
/* ---------- ritratti alle pareti: gli ultimi guardiani incontrati, uno alla volta ---------- */
function trRitratti(S){const L=bestKeys().filter(k=>k.startsWith('boss:')&&BEST[k]&&BEST[k].s).sort((a,b)=>(bestFrom(b)||0)-(bestFrom(a)||0)).slice(0,S.quadri.length);let i=0;const v=TR.ver;
  const fai=()=>{if(v!==TR.ver||SALA.on!=='trofei'||i>=L.length)return;const m=S.quadri[i],k=L[i++];if(m.userData.k===k){fai();return;}const p=EV.on&&trForma(k);(p||Promise.resolve()).then(()=>{if(v!==TR.ver)return;const u=bestPic(k);if(u){const im=new Image();im.onload=()=>{const t=new THREE.Texture(im);t.magFilter=THREE.NearestFilter;t.repeat.set(.84,1);t.offset.set(.08,0);t.needsUpdate=true;m.material=new THREE.MeshBasicMaterial({map:t,color:0xc4bcc0});m.userData.k=k;
    if(!m.userData.f){const c=new THREE.Color(bestColore(k)).multiplyScalar(.20);m.userData.f=mesh(new THREE.PlaneGeometry(1.0,1.2),new THREE.MeshBasicMaterial({color:c}),0,0,-.012,m,true);m.material.transparent=true;}m.material.transparent=true;};im.src=u;}setTimeout(fai,260);});};setTimeout(fai,700);}
/* ---------- il podio: gli eroi dei primi tre ---------- */
function trPodio(L){const S=SALA.set.trofei,v=++TR.ver2;if(!S)return;for(const q of S.pod)while(q.children.length){const o=q.children[0];q.remove(o);disposeObj(o);}TR.pod=L;$('bdPodio').innerHTML=L.map(r=>`<span><b>${esc(r.n)}</b><small>${esc(r.v)}</small></span>`).join('');
  L.forEach((r,i)=>{const c=CLASSES.find(c=>c.name===r.c);if(!c){const o=arr(S.pod[i],'sale.coppa',{k:[1,.86,.74][i],col:{oro:[0xe0ac48,0xc0c8d4,0xb87a48][i]}});return;}
    const sk=SKINPICK[c.id]||0,n=evNome(c.id,sk),fai=()=>{if(v!==TR.ver2||SALA.on!=='trofei')return;try{const R=buildSkin(c,sk);poseShop(R,c);const o=R.root,w=applyVariant(buildWeaponMesh(c.weapon,[4,3,2][i],null),{type:c.weapon,rarity:[4,3,2][i],v:0}).g;if(!R.arms[0].wr.children.some(q=>q===w))R.arms[0].wr.add(w);o.scale.setScalar(.98);o.rotation.y=[0,.18,-.18][i];S.pod[i].add(o);burst(S.g.position.x+S.pod[i].position.x,S.pod[i].position.y+1,[0xffd27a,0xdfe6f0,0xd89a60][i],16,4,3,.3,S.g.position.z-.4);}catch(e){console.warn('podio',e);}};
    (EV.on&&!EV.dati.get(n)?evCarica(n):Promise.resolve()).then(()=>avCarica(c.weapon)).then(()=>setTimeout(fai,i*180));});}
TR.ver2=0;
const _lbTr=loadBoard;loadBoard=async function(m){const v=++TR.ver3;trPodio([]);await _lbTr(m);if(v!==TR.ver3||bdTab!=='lb'||SALA.on!=='trofei')return;trPodio([...document.querySelectorAll('#lbList .lb-r')].slice(0,3).map(r=>({n:r.querySelector('b').textContent,c:r.querySelector('small').textContent,v:r.querySelector('em').textContent})));};TR.ver3=0;
/* ---------- pannelli ---------- */
const trNome=k=>k.startsWith('boss:')?BOSSARCH[k.slice(5)]:(TYPE_NAMES[k]||cap(k));
function trBestie(){const box=$('bdBody'),ks=bestKeys(),ord=(a,c)=>(bestFrom(a)||0)-(bestFrom(c)||0),mo=ks.filter(k=>!k.startsWith('boss:')).sort(ord),bo=ks.filter(k=>k.startsWith('boss:')).sort(ord),vis=k=>!!(BEST[k]&&BEST[k].s);
  if(!TR.best)TR.best=mo.find(vis)||mo[0];const old=box.querySelector('.bo-list'),y=old?old.scrollTop:0,x=old?old.scrollLeft:0,s=TR.best,b=BEST[s]||{},seen=vis(s),boss=s.startsWith('boss:'),fl=bestFrom(s),col=boss?bestColore(s):0xff8a5a,css=k=>k.startsWith('boss:')?boCol(bestColore(k)):'#7fb0a0';
  const card=k=>{const v=vis(k),u=BEST_IMG[k];if(u==null&&!bestImgQ.includes(k))bestImgQ.push(k);return `<button class="bo-c${v?'':' unk'}" data-bk="${esc(k)}" aria-pressed="${k===s}" style="--rc:${v?css(k):'#4a4658'}"><span class="bo-im"><i class="bs-pic${u?' ok':''}" data-k="${esc(k)}"${u?` style="background-image:url(${u})"`:''}></i>${v&&BEST[k].k?`<u>${BEST[k].k}</u>`:''}</span><b>${v?esc(trNome(k)):'???'}</b></button>`;};
  const nv=L=>L.filter(vis).length;
  box.innerHTML=`<div class="bo-list"><div class="bo-h"><b>Mostri</b><span>${nv(mo)} di ${mo.length}</span></div>${mo.map(card).join('')}<div class="bo-h"><b>Guardiani</b><span>${nv(bo)} di ${bo.length}</span></div>${bo.map(card).join('')}</div>
    <div class="wr-detail"><b class="n" style="--rc:${seen?css(s):'#9a96a4'}">${seen?esc(trNome(s)):'???'}</b>${seen?`<span class="bs-fatto"><span>${boss?`Guardiano del piano ${PN(fl)}`:`Dal piano ${PN(fl)}`}</span><span>Sconfitti <b>${b.k||0}</b></span></span><span class="bo-d">${esc(BEST_LORE[s]||'')}</span>${BEST_TIPS[s]?`<span class="fg-nota"><b>Come batterlo.</b> ${esc(BEST_TIPS[s])}</span>`:''}`:`<span class="fg-nota">${boss?'Un guardiano':'Un mostro'} che non hai ancora incontrato. Continua a salire per scoprire chi è.</span>`}</div>`;
  const q=box.querySelector('.bo-list');q.scrollTop=y;q.scrollLeft=x;const t=$('bdTag');t.hidden=false;t.style.setProperty('--rc',seen?boCol(col):'#9a96a4');t.innerHTML=`<small>${boss?'Guardiano':'Mostro'}</small><b>${seen?esc(trNome(s)):'???'}</b>`;bestPump();trMostro(s);}
const _rbTr=renderBoard;renderBoard=function(){const box=$('bdBody'),best=bdTab==='best';for(const b of document.querySelectorAll('#bdTabs .tab'))b.setAttribute('aria-selected',b.dataset.tab===bdTab);box.classList.toggle('bestie',best);const sala=SALA.on==='trofei';if(bdTab!==TR.tab){TR.tab=bdTab;box.scrollTop=0;if(sala)SALA.lampo=.4;}
  if(best){trBestie();return;}TR.k=TR.k==='coppa'?TR.k:null;_rbTr.apply(this,arguments);const t=$('bdTag');if(bdTab==='tro'){if(sala)trCoppa();const n=troToClaim().length,tl=trophyList(),f=tl.filter(t=>t.ok).length;t.hidden=false;t.style.setProperty('--rc','#ffd27a');t.innerHTML=`<small>${n?(n===1?'Un premio da ritirare':n+' premi da ritirare'):'Missioni'}</small><b>${f} su ${tl.length}</b>`;}
  else{trVia();t.hidden=false;t.style.setProperty('--rc','#ffd27a');t.innerHTML=`<small>Classifica</small><b>${{solo:'Da solo',coop:'Co-op',orda:'Orda',pvp:'PvP'}[lbMode]}</b>`;}};
$('board').addEventListener('click',e=>{const b=e.target.closest('[data-bk]');if(!b)return;TR.best=b.dataset.bk;sfx('ui');renderBoard();});
$('board').addEventListener('wheel',e=>{const b=e.target.closest('.bo-list');if(b&&b.scrollWidth>b.clientWidth+4&&b.scrollHeight<=b.clientHeight+4&&Math.abs(e.deltaY)>Math.abs(e.deltaX)){b.scrollLeft+=e.deltaY;e.preventDefault();}},{passive:false});
for(const t of document.querySelectorAll('#bdTabs .tab'))t.innerHTML=`<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">${TR_I[t.dataset.tab]}</svg><span>${t.textContent}</span>`;
// quando riscuoti un premio la coppa fa festa
const trFesta=()=>{if(SALA.on!=='trofei')return;const p=SALA.set.trofei.g.position;for(const c of [0xffd27a,0xff5470,0xffffff])burst(p.x,1.5,c,22,6,5,.35,p.z+.2);fxRing(p.x,.6,p.z,0xffd27a,2.4,.6);SALA.lampo=.8;TR.t=.05;};
const _tcTr=troClaim;troClaim=function(){_tcTr.apply(this,arguments);trFesta();};const _taTr=troClaimAll;troClaimAll=function(){_taTr.apply(this,arguments);trFesta();};
const _obTr=openBoard;openBoard=function(tab){if(G.state!=='cellar')return;TR.k=null;TR.tab=null;TR.ver++;SALA.set.trofei||(SALA.set.trofei=slTrofei());bdTab=tab||'tro';snApri('trofei',slTrofei,BOARD_X,-1.0,0xffc46a);_obTr.apply(this,arguments);$('bdQuote').textContent=TR_Q[dayNo()%TR_Q.length];trRitratti(SALA.set.trofei);setTimeout(()=>$('bdClose').focus(),60);};
const _cbTr=closeBoard;closeBoard=function(){TR.ver++;trPodio([]);trVia();TR.k=null;const r=_cbTr.apply(this,arguments);snChiudi('trofei');return r;};
// i tasti a schermo si sistemano sopra la scena normale, non dentro l'officina
{const a=openTouchEditor,b=closeTouchEditor;openTouchEditor=function(){document.body.classList.remove('in-sala');return a.apply(this,arguments);};closeTouchEditor=function(){const r=b.apply(this,arguments);if(SALA.on)document.body.classList.add('in-sala');return r;};}
