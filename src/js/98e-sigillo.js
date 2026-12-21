
/* =========================================================
   SIGILLO DEL SANTUARIO
   - Quando un guardiano lo lascia (6%, file 20) esce in un raggio azzurro, cade a terra e aspetta: raccoglierlo apre una scheda a gioco fermo.
     È già salvato appena il guardiano muore: se te ne vai senza prenderlo ti segue da solo.
   - Usandolo si parte dal piano 13: tre scelte di potenziamenti (file 20) e un mercante che ne vende altri tre, diversi.
   ========================================================= */
const SIG={g:null,x:0,y:0,vy:0,att:0,t:0,giu:false},SIG_COL=0x7fd0ff;
function sigVia(){if(SIG.g){if(SIG.g.parent)SIG.g.parent.remove(SIG.g);disposeObj(SIG.g);SIG.g=null;}}
function sigCade(e){sigVia();const c=G.bossChestX,m=(-HALF+GATE_X)/2,cx=c!=null?c:m;let x=clamp(e.x,-HALF+4,GATE_X-4);if(Math.abs(x-cx)<3.2)x=cx+(x>=cx?3.6:-3.6);
  if(!CV_PAL.merce&&EV.on)cvCarica('merce');Object.assign(SIG,{x,y:Math.max(2.5,e.y+e.h*.6),vy:9,att:1.5,t:0,giu:false,f:G.floor,avv:true});SIG.da=e.x;}
function sigCrea(){const g=SIG.g=new THREE.Group(),add=(o,c)=>new THREE.MeshBasicMaterial({color:c||SIG_COL,transparent:true,opacity:o,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}),spin=new THREE.Group();g.add(spin);
  if(CV_PAL.merce){const m=boModello(...BO_M.seal);m.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(m),s=b.getSize(new THREE.Vector3()),c=b.getCenter(new THREE.Vector3()),k=1.05/Math.max(s.x,s.y,.01);m.scale.multiplyScalar(k);m.position.sub(c.multiplyScalar(k));spin.add(m);}
  else{const d=mesh(new THREE.CylinderGeometry(.45,.45,.12,20),toon(0x4a8ad0,{emissive:0x1a4a8a,emissiveIntensity:.6}),0,0,0,spin);d.rotation.x=Math.PI/2;}
  const alone=new THREE.Mesh(new THREE.SphereGeometry(.85,14,10),add(.16)),raggio=new THREE.Mesh(new THREE.CylinderGeometry(.42,.72,9,20,1,true),add(.20)),int=new THREE.Mesh(new THREE.CylinderGeometry(.14,.30,9,14,1,true),add(.30,0xe8fbff)),an=new THREE.Mesh(new THREE.RingGeometry(.80,.95,32),add(.55));an.rotation.x=-Math.PI/2;
  raggio.position.y=int.position.y=4.2;an.position.y=-.86;g.add(alone,raggio,int,an);Object.assign(g.userData,{spin,alone,raggio,int,an});scene.add(g);}
function sigTick(dt){if(!SIG.avv&&!SIG.g)return;if(G.scene!=='tower'||P.dead&&!SIG.g){sigVia();SIG.avv=false;return;}
  if(SIG.avv){SIG.att-=dt;if(SIG.att>0||G.finT>0||G.killcam)return;SIG.avv=false;sigCrea();sfx('legend');shake(.15);burst(SIG.da,SIG.y,SIG_COL,46,7,5,.3);burst(SIG.da,SIG.y,0xffffff,18,5,4,.2);fxRing(SIG.da,SIG.y,0,SIG_COL,2.6,.7,true,0);SIG.x0=SIG.da;SIG.t=0;}
  const g=SIG.g,u=g.userData;SIG.t+=dt;if(!SIG.giu){SIG.vy-=20*dt;SIG.y+=SIG.vy*dt;if(SIG.y<=.9&&SIG.vy<0){SIG.y=.9;SIG.giu=true;SIG.t=0;sfx('slam');shake(.12);fxRing(SIG.x,.06,0,SIG_COL,3.0,.8);burst(SIG.x,.3,SIG_COL,30,6,4,.3);}}
  const k=SIG.giu?1:Math.min(1,SIG.t/.9),x=lerp(SIG.x0,SIG.x,k);g.position.set(x,SIG.y+(SIG.giu?Math.sin(SIG.t*2.2)*.09+.05:0),.35);u.spin.rotation.y+=dt*(SIG.giu?1.5:9);
  const vis=SIG.giu?Math.min(1,SIG.t/.4):0,p=.85+.15*Math.sin(SIG.t*4);u.raggio.material.opacity=.20*vis*p;u.int.material.opacity=.30*vis*p;u.an.material.opacity=.55*vis;u.an.scale.setScalar(1+.12*Math.sin(SIG.t*3));u.raggio.rotation.y+=dt*.5;
  if(Math.random()<dt*(SIG.giu?16:40))burst(x+rand(-.5,.5),SIG.y+rand(-.6,1.6),Math.random()<.6?SIG_COL:0xffffff,1,.6,1.5,-.15,.3);
  if(SIG.giu&&SIG.t>.3&&G.state==='play'&&!P.dead&&Math.abs(P.x-SIG.x)<1.15&&P.y<2.2&&!(G.finT>0))sigPrendi();}
// nelle finestre il sigillo è quello vero, scolpito: la pallina disegnata resta solo se il modello non è ancora arrivato
const _aoSig=askOpen;askOpen=function(o){const r=_aoSig.apply(this,arguments),i=$('askIc'),u=o.icon==='sh-seal'&&CV_PAL.merce?boPic('seal',...BO_M.seal):'';i.style.cssText=u?`background:center/contain no-repeat url(${u});width:112%;border-radius:0;box-shadow:none;transform:translate(-50%,-50%);image-rendering:pixelated`:'';return r;};
const sigTesto=()=>`Fa cominciare una scalata dal santuario del piano ${WARP_F}: scegli 3 potenziamenti e un mercante te ne vende altri 3. Si usa una volta sola, e il gioco te lo chiede quando sali. Ne hai ${WARP.n}.`;
function sigPrendi(){const x=SIG.x,y=SIG.y;sigVia();burst(x,y,SIG_COL,60,8,5,.2,.3);burst(x,y,0xffffff,24,6,4,.2,.3);fxRing(x,y,.3,SIG_COL,3.2,.7,true,0);sfx('chestEpic');P.vx=0;P.atk=null;G.state='ask';showMeds(false);
  const fine=()=>{$('askNo').parentNode.hidden=false;$('askBox').classList.remove('sig');G.state='play';$('touch').hidden=!isTouch;showMeds(true);clearInput();canvas.focus();P.invul=Math.max(P.invul,.8);};
  askOpen({icon:'sh-seal',ey:'Hai trovato un oggetto raro',t:'Sigillo del Santuario',d:sigTesto(),yes:'Preso!',no:'',time:MP.live()?8:0,onYes:fine,onNo:fine});$('askNo').parentNode.hidden=true;$('askBox').classList.add('sig');}
// chi va via senza raccoglierlo ce l'ha lo stesso: glielo si dice
function sigSegue(){if(!SIG.g&&!SIG.avv)return;sigVia();SIG.avv=false;setTimeout(()=>toast('Sigillo del Santuario','È con te: lo trovi dal mercante, in «Per la scalata»'),2600);}
const _sfSig=startFloor;startFloor=function(){sigSegue();return _sfSig.apply(this,arguments);};
const _ecSig=enterCellar;enterCellar=function(){sigSegue();return _ecSig.apply(this,arguments);};
const _upSig=update;update=function(dt){const r=_upSig.apply(this,arguments);try{sigTick(dt);}catch(e){console.warn('sigillo',e);sigVia();SIG.avv=false;}
  if(G.sigDetto&&G.state==='play'&&!(G.warpN>0)){G.sigDetto=false;if(SGM.g)toast('Un mercante ti aspettava',`Vende altri ${sgmOfferte().length} potenziamenti: è a sinistra della porta`);}return r;};

/* ---------- il mercante del piano 13: tre potenziamenti diversi da quelli già scelti ----------
   Un po' più caro del Patto del mercante errante (che al piano 13 chiede 215 rubini o il 20% della vita). Se ne può comprare più di uno. */
const SGM_X=-21.2,SGM_GEM=260,SGM_HP=.24,SGM={g:null,of:null};
function sgmOfferte(){if(SGM.of)return SGM.of;const L=[];for(let k=0;k<30&&L.length<3;k++)for(const u of rollUpgrades(3))if(L.length<3&&u.id!=='heal'&&!u.evo&&!(G.lv[u.id]>0)&&!(k<20&&G.sigVisti.has(u.id))&&!L.some(q=>q.u===u))L.push({u,preso:false});return SGM.of=L;}
const _bsSg=buildSafeRoom;buildSafeRoom=function(){const r=_bsSg.apply(this,arguments);SGM.g=null;SGM.of=null;if(!G.sigMerc||G.floor!==WARP_F||G.pvp)return r;G.sigMerc=false;
  // gli arredi di quel punto lasciano il posto alla bancarella
  const B=new THREE.Box3();for(const c of SA.g.children){B.setFromObject(c);if(B.isEmpty()||B.max.x-B.min.x>9||B.min.y>2.8||B.max.y<.1||B.max.z<-2.95)continue;if(B.max.x>SGM_X-2.2&&B.min.x<SGM_X+2.2)c.visible=false;}
  const g=SGM.g=travelMerchantModel();g.position.set(SGM_X,0,-1.55);g.rotation.y=.12;SA.g.add(g);const pr=g.userData.parts;if(pr&&pr.lamp)G.props.push({o:pr.lamp,flick:1});
  G.safeInter.push({x:SGM_X,y:2.9,name:'Mercante',safe:1,sub:()=>{const n=sgmOfferte().filter(o=>!o.preso).length;return n?`${n} potenziament${n===1?'o':'i'} in vendita`:'Ha venduto tutto';},act:()=>sgmApri()});return r;};
const sgmBox=document.createElement('section');sgmBox.className='screen';sgmBox.id='sgmBox';sgmBox.hidden=true;sgmBox.setAttribute('role','dialog');sgmBox.setAttribute('aria-labelledby','sgmT');
sgmBox.innerHTML='<div class="sh-frame mbx-frame"><header class="sh-top mbx-top"><img id="sgmPic" class="sh-port" alt="" hidden><div class="sh-title"><div class="eyebrow">Mercante del santuario</div><h2 id="sgmT">Tre potenziamenti</h2><p class="mb-q">«Il sigillo ti ha portato lontano, viandante. Io ti porto più in alto.»</p></div><div class="mbx-have" id="sgmHave"></div></header><div class="mbx-opts" id="sgmOpts"></div><div class="row"><button class="ghost" id="sgmClose">Chiudi</button></div></div>';document.body.appendChild(sgmBox);
{const st=document.createElement('style');st.textContent=`#sgmBox{z-index:60;background:rgba(8,9,13,.93)}#sgmBox .mbx-card.preso{opacity:.6}#sgmBox :is(.sh-title,.sh-port){visibility:visible}#sgmBox .sgm-ok{width:100%;padding:9px 4px;font-weight:700;font-size:14px;color:#7ff0e4;border:2px solid #3fcfc0;background:rgba(16,40,36,.9);text-align:center}
#askBox.sig .ask-ic{animation:sigGira 2.6s ease-in-out infinite;filter:drop-shadow(0 0 18px rgba(127,208,255,.8))}#askBox.sig .eyebrow{color:#7fd0ff}#askBox.sig h2{color:#bfe8ff}@keyframes sigGira{50%{transform:translateY(-6px) scale(1.06)}}@media (prefers-reduced-motion:reduce){#askBox.sig .ask-ic{animation:none}}`;document.head.appendChild(st);}
const sgmHp=()=>Math.max(1,Math.round(S.maxHp*SGM_HP));
function sgmCard(o,i){const u=o.u,lv=G.lv[u.id]||0,h=sgmHp(),s=UPG.includes(u)?`Livello ${lv||1} di ${u.max}`:'';
  return `<article class="mbx-card${o.preso?' preso':''}" style="--rc:#7fd0ff;--rcg:rgba(127,208,255,.28)"><div class="mbx-pic">${svg(u.icon)}</div><b>${esc(u.name)}</b><small>${o.preso?s:'Potenziamento'}</small><p>${u.desc()}</p>${o.preso?'<div class="sgm-ok">Preso</div>':`<div class="mbx-pay"><button class="sh-buy mb-hp" data-sgm="${i}" data-pay="hp" ${P.hp-h<1?'disabled':''} aria-label="Paga ${h} vita"><i class="hp-i" aria-hidden="true"></i><span>${h}</span></button><button class="sh-buy" data-sgm="${i}" data-pay="gem" ${rubDisp()<SGM_GEM?'disabled':''} aria-label="Paga ${SGM_GEM} rubini"><i class="cn" aria-hidden="true"></i><span>${fmtC(SGM_GEM)}</span></button></div>`}</article>`;}
function sgmDisegna(){$('sgmOpts').innerHTML=sgmOfferte().map(sgmCard).join('');$('sgmHave').innerHTML=`<span><i class="hp-i" aria-hidden="true"></i>${Math.ceil(P.hp)}</span><span><i class="cn" aria-hidden="true"></i>${fmtC(COINS.n)}</span>`;}
const sgmFuoco=()=>{if(PAD.on||!isTouch){const b=sgmBox.querySelector('[data-sgm]:not(:disabled)')||$('sgmClose');if(b)b.focus();}};
function sgmApri(){if(!SGM.g||G.state!=='play'||P.dead)return;G.state='sgm';clearInput();['prompt','bUse','touch'].forEach(id=>$(id).hidden=true);const pi=travelPortrait(),pe=$('sgmPic');if(pi)pe.src=pi;pe.hidden=!pi;sgmDisegna();sgmBox.hidden=false;sfx('ui');setTimeout(sgmFuoco,50);}
function sgmChiudi(){sgmBox.hidden=true;if(G.state==='sgm'){G.state='play';$('touch').hidden=!isTouch;clearInput();canvas.focus();}}
$('sgmClose').onclick=()=>{sfx('ui');sgmChiudi();};
$('sgmOpts').addEventListener('click',e=>{const b=e.target.closest('[data-sgm]');if(!b||b.disabled||G.state!=='sgm')return;const o=sgmOfferte()[+b.dataset.sgm];if(!o||o.preso||(G.lv[o.u.id]||0)>=o.u.max)return;
  if(b.dataset.pay==='hp'){const c=sgmHp();if(P.hp-c<1)return;P.hp-=c;RK.lastHp=P.hp;}else{if(rubDisp()<SGM_GEM)return;COINS.n-=rubSpesa(SGM_GEM);saveCoins();coinHud();tributo(SGM_GEM);}
  o.u.apply();G.lv[o.u.id]=(G.lv[o.u.id]||0)+1;o.preso=true;sfx('lvl');burst(P.x,P.y+1.2,SIG_COL,30,5,3,.3);sgmDisegna();sgmFuoco();});
addEventListener('keydown',e=>{if(e.key==='Escape'&&G.state==='sgm'){e.preventDefault();e.stopPropagation();sgmChiudi();}},true);
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{SIG,SGM,WARP,sigCade,sgmOfferte,ingombri,postoLibero,quota:()=>QPL,stBuildMerchant:()=>{buildMerchant();return merchant;},entry:()=>G.entry,sf:f=>startFloor(f),nf:()=>nextFloor()});
// una volta sola: 100 sigilli all'account di zero (il segno resta nel salvataggio, anche online)
setInterval(()=>{try{if(WARP.z100||!rubGratis())return;WARP.n+=100;WARP.z100=1;saveWarp();toast('Sigillo del Santuario',`Te ne arrivano 100: ora ne hai ${WARP.n}`);}catch(e){}},2500);
