/* =========================================================
   MOVENZE: i corpi veri si muovono da persone vere
   - ogni eroe ha la sua camminata, la sua guardia e il suo modo di stare fermo
   - i piedi restano piantati dove poggiano: il peso si sposta sopra di loro e quando serve fanno un passo
   - le due mani stringono davvero l'asta, l'elsa lunga, la corda dell'arco
   - scheletri a scatti, orchi pesanti, stregoni e ombre curvi: tutti con i piedi per terra
   Tutto si aggiunge dopo la posa e si toglie all'inizio del fotogramma dopo: tempi e portata dei colpi non cambiano.
   #movenze-prima nell'indirizzo lo spegne.
   ========================================================= */
const MOV={on:EV.on&&!/movenze-prima/.test(location.hash)};
/* ---------- carattere di ogni eroe ----------
   c: corsa {lean piega, tw giro spalle, bn molleggio, cr abbassato, sB/eB braccio libero, aB ampiezza}
   g: guardia (posa del corpo) · o: ondeggiare {f ritmo, a ampiezza, hop saltello} · q: da tranquillo */
const STILE={
  cavaliere:{c:{lean:-.04,bn:.012},g:{hF:-.40,kF:.48,hB:.42,kB:.34,crouch:.095,lean:.10,shB:-.95,elB:-1.15},o:{f:1.5,a:.012},q:{lean:-.05,head:-.03}},
  berserker:{c:{lean:.12,bn:.035,tw:1.7,cr:.04},g:{hF:-.62,kF:.85,hB:.50,kB:.62,crouch:.185,lean:.30,head:-.24},o:{f:2.1,a:.030,r:.06},q:{lean:.06,hF:-.16,hB:.14,kF:.22,kB:.20,crouch:.03}},
  lanciere:{c:{lean:.05,tw:.8},g:{hF:-.50,kF:.62,hB:.56,kB:.40,crouch:.13,lean:.14,head:-.08},o:{f:1.8,a:.014},q:{lean:-.06}},
  assassino:{c:{lean:.26,tw:.55,cr:.07,sB:.95,eB:-.18,sF:.75,eF:-.15},g:{hF:-.78,kF:1.18,hB:.42,kB:1.02,crouch:.27,lean:.44,head:-.36,shB:.30,elB:-1.0,shF:-.35,elF:-1.25},o:{f:2.4,a:.016,r:.04},q:{lean:.04,crouch:.04,kF:.22,kB:.30}},
  mago:{c:{lean:-.08,tw:.7,sB:-.2,eB:-1.1},g:{hF:-.20,kF:.22,hB:.24,kB:.20,crouch:.030,lean:-.04,shB:-1.05,elB:-1.35},o:{f:1.2,a:.010,m:.22},q:{lean:-.04,shB:-.18,elB:-1.0}},
  criomante:{c:{lean:-.04,tw:.6,sB:.35,eB:-.5},g:{hF:-.16,kF:.20,hB:.26,kB:.34,crouch:.045,lean:-.08,head:.04,shB:-.75,elB:-1.75},o:{f:1.1,a:.012,m:.30,r:.035},q:{lean:-.05,hB:.18,kB:.34,hF:-.02,kF:.02,shB:.05,elB:-.35}},
  tempesta:{c:{lean:.14,tw:1.1,bn:.010},g:{hF:-.46,kF:.54,hB:.46,kB:.44,crouch:.11,lean:.12,shB:-1.35,elB:-.75},o:{f:3.0,a:.010,m:.18,j:.05},q:{lean:-.02}},
  druido:{c:{lean:.02,bn:.022,tw:1.2},g:{hF:-.40,kF:.48,hB:.44,kB:.46,crouch:.10,lean:.16,shB:-.70,elB:-1.1},o:{f:1.1,a:.020,r:.05,m:.14},q:{lean:.02,hF:-.12,hB:.14}},
  astromante:{c:{lean:-.02,tw:.6,sB:.45,eB:-.45},g:{hF:-.24,kF:.26,hB:.28,kB:.26,crouch:.045,lean:-.02,shB:-.95,elB:-1.10},o:{f:1.0,a:.010,m:.34},q:{lean:-.04,hF:-.06,hB:.10,kB:.14,shB:-.20,elB:-.55}},
  negromante:{c:{lean:.14,tw:.7,cr:.03},g:{hF:-.34,kF:.46,hB:.36,kB:.46,crouch:.095,lean:.34,head:-.22},o:{f:1.0,a:.022,r:.045},q:{lean:.18,head:-.12,crouch:.03}},
  paladino:{c:{lean:-.12,bn:.030,tw:1.2},g:{hF:-.46,kF:.50,hB:.46,kB:.34,crouch:.11,lean:.05},o:{f:1.4,a:.018,r:.03},q:{lean:-.08,head:-.02,hF:-.10,hB:.12}},
  arciere:{c:{lean:.10,tw:.8,cr:.02},g:{hF:-.36,kF:.40,hB:.40,kB:.34,crouch:.075,lean:.02,shB:-.65,elB:-1.6},o:{f:1.7,a:.010},q:{lean:-.04,hB:.16,kB:.30}},
  samurai:{c:{lean:.08,tw:.35,bn:-.020,cr:.05},g:{hF:-.64,kF:.74,hB:.66,kB:.40,crouch:.18,lean:.16,head:-.14},o:{f:.8,a:.006},q:{lean:-.05,hF:-.10,hB:.10}},
  monaco:{c:{lean:.06,tw:1.4,bn:.015},g:{hF:-.42,kF:.62,hB:.38,kB:.58,crouch:.125,lean:.14,shF:-.92,elF:-1.95,shB:-.62,elB:-2.05,head:-.06},o:{f:2.6,a:.006,hop:.022,m:.10},q:{lean:-.04,shB:-.30,elB:-1.1}}};
STILE.ninja=STILE.assassino;
const stile=()=>STILE[G.cls&&G.cls.id]||STILE[G.cls&&G.cls.base]||STILE.cavaliere;
const _rpMv=runPose2;runPose2=function(t,speed,dt){_rpMv(t,speed,dt);if(!MOV.on)return;const c=stile().c,an=anOf(hero),amp=Math.min(1,speed/6.5),ph=2*Math.PI*an.cyc-Math.PI,sw=Math.sin(ph),fr=P.skidT>0?0:1;
  t.lean+=(c.lean||0)*amp*fr;if(c.tw)t.twist*=c.tw;t.crouch+=(c.cr||0)*amp-(c.bn||0)*Math.abs(Math.cos(ph))*amp*1.6+(c.bn>0?c.bn*.6*amp:0);
  if(c.sB!=null&&!hero.shield){t.shB=lerp(t.shB,c.sB+sw*.14,amp);t.elB=lerp(t.elB,c.eB,amp);}if(c.sF!=null&&G.weapon.type==='pugnali'){t.shF=lerp(t.shF,c.sF-sw*.14,amp);t.elF=lerp(t.elF,c.eF,amp);}};
const _ipMv=idlePose2;idlePose2=function(t,dt){const s0=[t.shF,t.elF];_ipMv(t,dt);if(!MOV.on)return;const S_=stile(),R=hero,an=anOf(R),c=an.calm||0,g=1-c,o=S_.o,tm=G.time+(R.mvs||(R.mvs=Math.random()*9)),fid=an.fid?1-Math.sin(Math.min(1,an.fid.t/1.1)*Math.PI):1,arms=/^(sh|el)/;
  for(const [T,w] of [[S_.g,g],[S_.q,c]])for(const k in T){if(arms.test(k)){if(/B$/.test(k)?(R.shield&&G.cls.id!=='cavaliere'||TWO_H[G.weapon.type]&&!R.shield):!/^(pugni|pugnali)$/.test(G.weapon.type))continue;t[k]=lerp(t[k],T[k],w*(w===c?fid:1));}else t[k]=lerp(t[k],T[k],w);}
  const b=Math.sin(tm*o.f),b2=Math.sin(tm*o.f*.5+1);t.crouch+=(b*.5+.5)*o.a*(.5+.5*g);t.lean+=b*o.a*.9;if(o.r)t.twist+=b2*o.r;
  if(o.m&&!TWO_H[G.weapon.type]&&!R.shield){t.shB+=b2*o.m*.5;t.elB+=Math.sin(tm*o.f*.5+2.4)*o.m*.7;}      // la mano libera tesse l'incantesimo
  if(o.j)t.shB+=(Math.sin(tm*31)*Math.sin(tm*7)>.72?1:0)*o.j*g;
  if(o.hop){const h=Math.abs(Math.sin(tm*o.f*1.6));t.crouch-=h*o.hop*g-.02*g;t.hop=h*g;t.shF+=h*.07*g;t.shB+=(1-h)*.07*g;}};
/* ---------- ossa a catena: due segmenti raggiungono un punto ---------- */
const mvA=new THREE.Vector3(),mvB=new THREE.Vector3(),mvC=new THREE.Vector3(),mvD=new THREE.Vector3(),mvM=new THREE.Matrix4(),mvN=new THREE.Matrix4(),mvQ=new THREE.Quaternion(),mvQ2=new THREE.Quaternion(),mvX=new THREE.Vector3(),mvE=new THREE.Euler();
// d: vettore radice→punto nello spazio del genitore; piega: +1 ginocchio, -1 gomito. Mescola con peso w
function catena2(su,giu,d,L1,L2,piega,w){const l=clamp(d.length(),Math.abs(L1-L2)+.02,L1+L2-.002),co=clamp((l*l-L1*L1-L2*L2)/(2*L1*L2),-1,1),k=Math.acos(co)*piega;mvA.copy(d).normalize();
  mvB.set(0,-(L1+L2*Math.cos(k)),-L2*Math.sin(k)).normalize();mvX.set(1,0,0).applyQuaternion(su.quaternion);mvX.addScaledVector(mvA,-mvX.dot(mvA));if(mvX.lengthSq()<1e-4)return;mvX.normalize();
  mvC.crossVectors(mvA,mvX);mvD.set(1,0,0);const n0=mvE._n||(mvE._n=new THREE.Vector3());n0.crossVectors(mvB,mvD);mvM.makeBasis(mvA,mvX,mvC);mvN.makeBasis(mvB,mvD,n0).transpose();mvM.multiply(mvN);mvQ.setFromRotationMatrix(mvM);
  if(w<1)su.quaternion.slerp(mvQ,w);else su.quaternion.copy(mvQ);mvQ2.setFromEuler(mvE.set(k,0,0));if(w<1)giu.quaternion.slerp(mvQ2,w);else giu.quaternion.copy(mvQ2);}
const mvSalva=(S,o)=>{S.push(o,o.rotation.x,o.rotation.y,o.rotation.z);};
const mvRimetti=S=>{for(let i=0;i<S.length;i+=4)S[i].rotation.set(S[i+1],S[i+2],S[i+3]);S.length=0;};
const mvAgg=o=>{o.updateMatrix();o.matrixWorld.multiplyMatrices(o.parent.matrixWorld,o.matrix);};
/* ---------- piedi piantati ----------
   M: memoria del modello · peso: quanto conta · terra: altezza del pavimento nello spazio del modello */
const pdV=new THREE.Vector3(),pdW=new THREE.Vector3(),pdI=new THREE.Matrix4(),pdQ=new THREE.Quaternion();
function piedi(R,M,dt,peso,colpo,passo){const L=R.legs,mo=R.model;if(!(peso>.01)||!L[0].foot){M.pi=null;return;}
  R.root.updateMatrixWorld(true);const F=M.pi||(M.pi=[null,null]),T=[];let giu=0;pdI.copy(R.pelvis.matrixWorld).invert();
  for(let i=0;i<2;i++){const f=L[i].foot;f.getWorldPosition(pdV);const wx=pdV.x,wz=pdV.z;mo.worldToLocal(pdV);const alto=Math.max(0,pdV.y-.11);      // quanto il piede è alzato nella posa voluta
    let s=F[i];if(!s||Math.abs(wx-s.x)>1.3){const u=!s&&M.ul&&G.time-M.ut<.12&&Math.abs(M.ul[i][0]-wx)<.8?M.ul[i]:null;s=F[i]={x:u?u[0]:wx,z:u?u[1]:wz,t:1,x0:wx,z0:wz,d:0};}
    const altro=F[1-i],dist=Math.hypot(wx-s.x,(wz-s.z)),soglia=colpo?.07:passo||.17;
    if(s.t>=1&&dist>soglia&&(!altro||altro.t>=.55||dist>.42)){s.t=0;s.x0=s.x;s.z0=s.z;s.d=dist;s.T=colpo?.085:.15+dist*.10;}
    let su=alto;if(s.t<1){s.t=Math.min(1,s.t+dt/s.T);const e=s.t*s.t*(3-2*s.t);s.x=s.x0+(wx-s.x0)*e;s.z=s.z0+(wz-s.z0)*e;su=Math.max(su,Math.sin(Math.PI*s.t)*Math.min(.16,.035+s.d*.20));s.p=Math.sin(Math.PI*Math.min(1,s.t*1.15));}else s.p=0;
    pdW.set(s.x,0,s.z);mo.worldToLocal(pdW);T.push([pdW.x,.048+su,pdW.z,s.p]);}
  // se una gamba non arriva, il bacino scende
  const py=R.pelvis.position.y;for(let i=0;i<2;i++){pdV.set(L[i].hip.position.x,L[i].hip.position.y,L[i].hip.position.z).applyMatrix4(R.pelvis.matrix);const o=Math.hypot(T[i][0]-pdV.x,T[i][2]-pdV.z),mx=Math.sqrt(Math.max(.02,.897*.897-o*o));giu=Math.max(giu,(pdV.y-T[i][1])-mx);}
  giu=clamp(giu,0,.34)*peso;if(giu>0){R.pelvis.position.y-=giu;M.giu=giu;mvAgg(R.pelvis);pdI.copy(R.pelvis.matrixWorld).invert();}
  for(let i=0;i<2;i++){const l=L[i];mvSalva(M.S,l.hip);mvSalva(M.S,l.knee);mvSalva(M.S,l.foot);const tal=Math.min(.8,Math.max(0,-T[i][2]-.26)*1.7+T[i][3]*.5);pdV.set(T[i][0],T[i][1]+.135*Math.sin(tal),T[i][2]+.135*(1-Math.cos(tal)));mo.localToWorld(pdV).applyMatrix4(pdI).sub(l.hip.position);catena2(l.hip,l.knee,pdV,.48,.43,1,peso);
    // pianta del piede: di piatto, con la punta appena in fuori; il tallone si alza se il ginocchio è molto avanti o durante il passo
    pdQ.copy(R.pelvis.quaternion).multiply(l.hip.quaternion).multiply(l.knee.quaternion).invert();mvQ.setFromEuler(mvE.set(tal,(i?1:-1)*.16,0,'YXZ'));pdQ.multiply(mvQ);if(peso<1)l.foot.quaternion.slerp(pdQ,peso);else l.foot.quaternion.copy(pdQ);}}
/* ---------- passi: camminata e corsa ----------
   Il piede d'appoggio resta fermo sul pavimento mentre il corpo gli passa sopra (tallone, pianta, punta), l'altro gira e va avanti.
   cyc: punto del ciclo · g: falcata (passoDi) · peso: quanto conta. Il bacino scende se la gamba d'appoggio non arriva: mai un piede a mezz'aria mentre dovrebbe reggere. */
const psP=[new THREE.Vector3(),new THREE.Vector3()],psA=[0,0];
function passi(R,M,peso,cyc,g,quota){const L=R.legs,mo=R.model;if(!(peso>.01)||!L[0].foot)return;R.root.updateMatrixWorld(true);const D2=g.d*g.len,zA=D2*lerp(.50,.42,g.a),zB=zA-D2,lift=lerp(.13,.40,g.a);let giu=0;
  for(let i=0;i<2;i++){const T=psP[i],s=((cyc+i*.5)%1+1)%1;L[i].foot.getWorldPosition(T);mo.worldToLocal(T);T.x=lerp(T.x,(i?1:-1)*lerp(.085,.055,g.a),.8);let an,y,z,reg=0;
    if(s<g.d){const k=s/g.d,h=Math.max(0,(k-.58)/.42);an=h*h*.85-Math.max(0,1-k/.16)*.22*(1-g.a*.7);z=zA-D2*k;reg=1;y=.05+(quota?quota(z):0);}
    else{const u=(s-g.d)/(1-g.d),e=u*u*(3-2*u),w=Math.sin(Math.PI*u);z=lerp(zB,zA,e)-.10*Math.sin(2*Math.PI*u)*(1-u);an=lerp(.85,-.12,Math.min(1,u*1.25));y=.05+lift*Math.pow(Math.sin(Math.PI*Math.pow(u,.60)),1.35);
      z=lerp(z,T.z,.45*w*g.a);y=lerp(y,Math.max(.05,T.y),.45*w*g.a);
      if(quota){const sw=(1-g.d)*g.len,q0=quota(zB-sw*u),q1=quota(zA+sw*(1-u));y+=q0+(q1-q0)*Math.min(1,e*1.6)+.10*w;}}      // sulle scale: dal gradino dov'era a quello dove va
    // il piede gira sulla punta: la caviglia sale e va avanti
    if(an>0){y+=.135*Math.sin(an);z+=.135*(1-Math.cos(an));}else y+=.05*Math.sin(-an);
    T.y=y;T.z=z;psA[i]=an;if(reg){pdV.copy(L[i].hip.position).applyMatrix4(R.pelvis.matrix);const o=Math.hypot(T.x-pdV.x,z-pdV.z),mx=Math.sqrt(Math.max(.02,.900*.900-o*o));giu=Math.max(giu,pdV.y-y-mx);}}
  giu=clamp(giu,0,.30)*peso;if(giu>0){R.pelvis.position.y-=giu;M.giu=giu;mvAgg(R.pelvis);}pdI.copy(R.pelvis.matrixWorld).invert();const ws=M.ul||(M.ul=[[0,0],[0,0]]);
  for(let i=0;i<2;i++){const l=L[i],T=psP[i];mvSalva(M.S,l.hip);mvSalva(M.S,l.knee);mvSalva(M.S,l.foot);mo.localToWorld(T);ws[i][0]=T.x;ws[i][1]=T.z;T.applyMatrix4(pdI).sub(l.hip.position);catena2(l.hip,l.knee,T,.48,.43,1,peso);
    pdQ.copy(R.pelvis.quaternion).multiply(l.hip.quaternion).multiply(l.knee.quaternion).invert();mvQ.setFromEuler(mvE.set(psA[i],(i?1:-1)*.08,0,'YXZ'));pdQ.multiply(mvQ);if(peso<1)l.foot.quaternion.slerp(pdQ,peso);else l.foot.quaternion.copy(pdQ);}
  M.ut=G.time;}
/* ---------- mano libera sull'arma ---------- */
const mnP=new THREE.Vector3(),mnS=new THREE.Vector3(),mnI=new THREE.Matrix4();
const PRESA={pala:[-.38,.16],ascia:[-.34,.12],martello:[-.34,.12],lancia:[.40,-.40],falce:[-.46,.22],katana:[.115,.10],spada:[.125,.11]};
function mano(R,M,w,dt,W_,A){W_=W_||R.wpnF;if(!(w>.01)||!W_||!R.arms[1])return;const b=R.arms[1];A=A||PRESA[G.weapon.type];if(!A)return;R.chest.updateMatrixWorld(true);mnI.copy(R.chest.matrixWorld).invert();mnS.copy(b.sh.position);
  let best=null,bd=9;const n=9;for(let i=0;i<n;i++){const y=lerp(A[0],A[1],i/(n-1));if(Math.abs(y)<.10)continue;mnP.set(0,y/(W_.scale.y||1),0);W_.localToWorld(mnP).applyMatrix4(mnI).sub(mnS);const d=mnP.length(),c=Math.max(0,d-.60)*4+Math.abs(y-(M.my==null?A[0]:M.my))*.35+Math.abs(y-A[0])*.12;if(c<bd){bd=c;best=y;}}
  if(best==null)return;M.my=M.my==null?best:M.my+(best-M.my)*Math.min(1,dt*18);mnP.set(0,M.my/(W_.scale.y||1),0);W_.localToWorld(mnP).applyMatrix4(mnI).sub(mnS);const fuori=Math.max(0,mnP.length()-.655);w*=1-clamp((fuori-.06)/.24,0,1);if(w<.01)return;
  mvSalva(M.S,b.sh);mvSalva(M.S,b.el);b.sh.rotation.order='XYZ';catena2(b.sh,b.el,mnP,.34,.335,-1,w);}
/* ---------- l'eroe ---------- */
const _uhMv=updHeroVisual;
updHeroVisual=function(dt){const R0=hero,M0=R0&&R0.mv;if(M0){if(M0.giu){R0.pelvis.position.y+=M0.giu;M0.giu=0;}mvRimetti(M0.S);if(M0.ord!=null){R0.arms[1].sh.rotation.order=M0.ord;M0.ord=null;}}
  _uhMv(dt);const R=hero;if(!MOV.on||!R||!R.vero||!R.legs||!(dt>0)||G.state==='cine'&&!P.atk)return;const M=R.mv||(R.mv={S:[],w:0,h:0}),an=anOf(R),A=P.atk,sp=Math.abs(P.vx),st=G.state,gira=P.spinT>0||P.flipT>0||P.dragon||P.dashT>0||P.chargeT>0||P.dead||P.rebirth||an.turnT>0||st==='climb'||st==='enter'||st==='select'||st==='wardrobe';
  const corre=P.onGround&&!gira&&!A&&sp>=.6&&!(P.skidT>0)&&an.g&&(st==='play'||st==='cellar'),fermo=P.onGround&&!gira&&(sp<.6||A)&&!corre;
  M.c=corre?Math.min(1,(M.c||0)+dt/.07):0;if(corre){M.w=0;M.pi=null;passi(R,M,M.c*M.c*(3-2*M.c),an.cyc,an.g);}
  else if(st==='climb'&&P.dead!==true){const v=Math.max(.8,Math.hypot(P.vx,0)),g=passoDi(v);M.cs=((M.cs||0)+dt*v/g.len)%1;M.sa=Math.min(1,(M.sa||0)+dt/.12);const piano=P.climbTurn>.02,f=P.face;
    passi(R,M,M.sa,M.cs,g,piano?null:z=>clamp(Math.floor((P.x+f*z-STAIR_X0)/STAIR_W)+1,0,STAIR_N)*STAIR_RISE-P.y);if(piano)M.sa=Math.max(.6,M.sa);}
  else{M.sa=0;M.w=fermo?Math.min(1,M.w+dt/(A||M.ul&&G.time-M.ut<.12?.03:.08)):0;if(!fermo&&M.pi)M.pi=null;piedi(R,M,dt,M.w*M.w*(3-2*M.w),!!A);}
  const ty=G.weapon.type,due=TWO_H[ty]&&!R.shield&&!P.dead&&!P.dragon&&!(P.throwT>0)&&!(typeof msInPosa==='function'&&msInPosa())&&st!=='select',want=due&&((A&&A.hand!=='B')||P.onGround&&!(P.dashT>0)&&(an.calm||0)<.5||!P.onGround)?1:0;M.h+=(want-M.h)*Math.min(1,dt*(want?18:9));
  M.ord=R.arms[1].sh.rotation.order;if(due)mano(R,M,M.h,dt);else M.ord=null;
  // tendere l'arco: la mano va alla corda e torna indietro
  if(ty==='arco'&&A&&R.wpnF){const k=A.t<A.wind?clamp(A.t/A.wind,0,1):Math.max(0,1-(A.t-A.wind)/.07),b=R.arms[1];if(k>0){R.chest.updateMatrixWorld(true);mnI.copy(R.chest.matrixWorld).invert();mnP.set(0,0,-.40-.26*easeOutCubic(k));R.wpnF.localToWorld(mnP).applyMatrix4(mnI).sub(b.sh.position);mvSalva(M.S,b.sh);mvSalva(M.S,b.el);catena2(b.sh,b.el,mnP,.34,.335,-1,Math.min(1,k*2.2));}}
};
/* ---------- nemici: a ogni razza il suo passo ---------- */
const MVN={guard:{t:'ossa'},archer:{t:'ossa'},skelKing:{t:'ossa',k:.5},mage:{t:'scivola'},shaman:{t:'scivola',l:.16},archmage:{t:'scivola',l:.08},shade:{t:'ombra'},shadeLord:{t:'ombra',l:.05},brute:{t:'pesante'},ogreKing:{t:'pesante',k:.8},minotaur:{t:'toro'},minoKing:{t:'toro',k:.8},knight:{t:'rigido'},bknight:{t:'rigido'}};
const MVP={minotaur:[-.44,-.14],minoKing:[-.44,-.14],brute:[-.30,-.13],shadeLord:[-.58,-.16]};      // armi pesanti: due mani
const _seMv=syncEnemy;
syncEnemy=function(e,dt){const R=e.parts&&e.parts.rig,M0=R&&R.mv;if(M0){if(M0.giu){R.pelvis.position.y+=M0.giu;M0.giu=0;}if(M0.py){R.pelvis.position.y-=M0.py;M0.py=0;}mvRimetti(M0.S);vvOff(M0.L);}
  const r=_seMv.apply(this,arguments),N=MVN[e.type==='boss'?e.arch:e.type];if(!MOV.on||!N||!R||!R.ossa||!(dt>0)||e.dead||e.spawnT>0)return r;
  const M=R.mv||(R.mv={S:[],L:[],w:0,s:e.seed||Math.random()*9}),L=M.L,tm=G.time+M.s,sp=Math.abs(e.vx||0),mv=Math.min(1,sp/3),w=e.warn>0?clamp(e.warn,0,1):0,go=/^(strike|slam|dive|dash|leap)$/.test(e.state),q=N.k||1,ph=2*Math.PI*(e.cyc||0),cal=1-w;let py=0;
  if(N.t==='ossa'){const p=Math.floor(tm*3.2),h=n=>{const x=Math.sin(n*127.1+M.s)*43758.5;return x-Math.floor(x)-.5;},k=Math.min(1,(tm*3.2%1)*5);      // la testa si muove a scatti, il busto traballa
    const a=lerp(h(p-1),h(p),k);vvAdd(L,R.head,'z',a*.42*q*cal);vvAdd(L,R.head,'x',lerp(h(p+40),h(p+41),k)*.26*q*cal);vvAdd(L,R.torso,'z',Math.sin(ph)*.11*mv*q);vvAdd(L,R.chest,'y',a*.16*q);vvAdd(L,R.arms[1].el,'x',a*.22);py=-Math.max(0,Math.sin(ph+.6))*.030*mv*q;}
  else if(N.t==='scivola'){const b=Math.sin(tm*1.6);vvAdd(L,R.torso,'x',(N.l||.05)+.10*mv);vvAdd(L,R.torso,'z',Math.sin(tm*.9)*.035);vvAdd(L,R.arms[1].sh,'x',(-.55+b*.20)*cal);vvAdd(L,R.arms[1].el,'x',(-.65+Math.sin(tm*1.6+1.2)*.28)*cal);vvAdd(L,R.head,'x',-.05+b*.03);}
  else if(N.t==='ombra'){const b=Math.sin(tm*2.0);vvAdd(L,R.torso,'x',(N.l||.22)+.18*mv);vvAdd(L,R.head,'x',-(N.l||.22)*.7);vvAdd(L,R.torso,'z',Math.sin(tm*1.3)*.05);py=-.07-b*.015;}
  else if(N.t==='pesante'){const b=Math.sin(tm*1.5);vvAdd(L,R.torso,'x',.12);vvAdd(L,R.torso,'z',Math.sin(ph)*.15*mv*q+Math.sin(tm*.75)*.025);vvAdd(L,R.chest,'x',b*.035);vvAdd(L,R.head,'x',-.14+b*.03);vvAdd(L,R.arms[1].sh,'x',Math.sin(ph)*.50*mv-.10);vvAdd(L,R.arms[1].el,'x',-.35);py=-Math.pow(Math.max(0,Math.cos(ph*2)),3)*.045*mv-.015;}
  else if(N.t==='toro'){const b=Math.sin(tm*1.8),s=Math.pow(Math.max(0,Math.sin(tm*.8)),8);vvAdd(L,R.torso,'x',.16+.10*mv);vvAdd(L,R.torso,'z',Math.sin(ph)*.12*mv);vvAdd(L,R.head,'x',.02+.30*s*cal+.35*w);vvAdd(L,R.head,'y',Math.sin(tm*.55)*.18*cal*(1-mv));vvAdd(L,R.chest,'x',b*.04);vvAdd(L,R.arms[1].sh,'x',-.15);vvAdd(L,R.arms[1].el,'x',-.55);py=-.03;
    if(w>0&&!go){const g=Math.max(0,Math.sin(tm*11));vvAdd(L,R.legs[1].hip,'x',-.35*g*w);vvAdd(L,R.legs[1].knee,'x',.55*g*w);}}      // raspa a terra prima della carica
  else{const b=Math.sin(tm*1.2);vvAdd(L,R.torso,'x',-.04);vvAdd(L,R.head,'y',Math.sin(tm*.6)*.22*cal*(1-mv));vvAdd(L,R.chest,'x',b*.02);py=-Math.pow(Math.max(0,Math.cos(ph*2)),4)*.022*mv;}
  if(MVP[e.type==='boss'?e.arch:e.type]){vvAdd(L,R.torso,'y',-.42);vvAdd(L,R.head,'y',.36);vvAdd(L,R.arms[0].sh,'z',.22);}
  if(py){R.pelvis.position.y+=py;M.py=py;}
  const terra=e.onGround!==false&&!e.fly&&!e.vanish,fermo=terra&&(sp<.45||go&&sp<6),cammina=terra&&!fermo&&!go&&e.passo&&e.passoT===G.time;M.w=fermo?Math.min(1,M.w+dt/.08):0;if(!fermo)M.pi=null;
  M.c=cammina?Math.min(1,(M.c||0)+dt/.10):0;if(Math.abs(e.x-P.x)<16){if(M.w>0)piedi(R,M,dt,M.w,go,.20);else if(M.c>0)passi(R,M,M.c,e.cyc,e.passo);}
  const A=MVP[e.type==='boss'?e.arch:e.type];if(A&&Math.abs(e.x-P.x)<16)mano(R,M,1,dt,R.arms[0].wr,A);return r;};
