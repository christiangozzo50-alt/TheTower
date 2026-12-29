
/* =========================================================
   SIGILLO DEL SANTUARIO
   - Quando un guardiano lo lascia (6%, file 20) esce in un raggio azzurro, cade a terra e aspetta: raccoglierlo apre una scheda a gioco fermo.
     È già salvato appena il guardiano muore: se te ne vai senza prenderlo ti segue da solo.
   - Si usa all'altare di ogni santuario: diventa una benedizione che dura fino al santuario dopo (98o).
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
const sigTesto=()=>`Portalo all'altare di un santuario: scegli una benedizione forte fra tre, e dura fino al santuario dopo. Si usa una volta sola. Ne hai ${WARP.n}.`;
function sigPrendi(){const x=SIG.x,y=SIG.y;sigVia();burst(x,y,SIG_COL,60,8,5,.2,.3);burst(x,y,0xffffff,24,6,4,.2,.3);fxRing(x,y,.3,SIG_COL,3.2,.7,true,0);sfx('chestEpic');P.vx=0;P.atk=null;G.state='ask';showMeds(false);
  const fine=()=>{$('askNo').parentNode.hidden=false;$('askBox').classList.remove('sig');G.state='play';$('touch').hidden=!isTouch;showMeds(true);clearInput();canvas.focus();P.invul=Math.max(P.invul,.8);};
  askOpen({icon:'sh-seal',ey:'Hai trovato un oggetto raro',t:'Sigillo del Santuario',d:sigTesto(),yes:'Preso!',no:'',time:MP.live()?8:0,onYes:fine,onNo:fine});$('askNo').parentNode.hidden=true;$('askBox').classList.add('sig');}
// chi va via senza raccoglierlo ce l'ha lo stesso: glielo si dice
function sigSegue(){if(!SIG.g&&!SIG.avv)return;sigVia();SIG.avv=false;setTimeout(()=>toast('Sigillo del Santuario','È con te: lo trovi dal mercante, in «Per la scalata»'),2600);}
const _sfSig=startFloor;startFloor=function(){sigSegue();return _sfSig.apply(this,arguments);};
const _ecSig=enterCellar;enterCellar=function(){sigSegue();return _ecSig.apply(this,arguments);};
const _upSig=update;update=function(dt){const r=_upSig.apply(this,arguments);try{sigTick(dt);}catch(e){console.warn('sigillo',e);sigVia();SIG.avv=false;}return r;};

{const st=document.createElement('style');st.textContent=`#askBox.sig .ask-ic{animation:sigGira 2.6s ease-in-out infinite;filter:drop-shadow(0 0 18px rgba(127,208,255,.8))}#askBox.sig .eyebrow{color:#7fd0ff}#askBox.sig h2{color:#bfe8ff}@keyframes sigGira{50%{transform:translateY(-6px) scale(1.06)}}@media (prefers-reduced-motion:reduce){#askBox.sig .ask-ic{animation:none}}`;document.head.appendChild(st);}
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{SIG,WARP,sigCade,ingombri,postoLibero,quota:()=>QPL,stBuildMerchant:()=>{buildMerchant();return merchant;},entry:()=>G.entry,sf:f=>startFloor(f),nf:()=>nextFloor()});
// una volta sola: 100 sigilli all'account di zero (il segno resta nel salvataggio, anche online)
setInterval(()=>{try{if(WARP.z100||!rubGratis())return;WARP.n+=100;WARP.z100=1;saveWarp();toast('Sigillo del Santuario',`Te ne arrivano 100: ora ne hai ${WARP.n}`);}catch(e){}},2500);
