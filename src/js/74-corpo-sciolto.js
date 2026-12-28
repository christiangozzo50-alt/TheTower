/* =========================================================
   CORPO SCIOLTO: niente scatti, niente marionette
   Le pose dei file precedenti restano la traccia; qui si decide come il corpo la segue.
   - l'arma ha una posizione e una direzione sue, che si muovono con continuità: il braccio, il polso e l'altra mano la seguono
     (prima la lama, passando da "avanti" a "dietro", veniva ribaltata di colpo per non bucare il pavimento)
   - in corsa ogni arma si porta secondo il peso: spade e katane basse di lato, asce, martelli e falci sulla spalla, lance lungo il fianco
   - bacino, schiena, petto, testa e braccia arrivano uno dopo l'altro, ognuno con il suo peso
   - stessa cura per nemici e guardiani con uno scheletro
   Si aggiunge alla fine e si toglie all'inizio del fotogramma dopo: portata e momento dei colpi non cambiano.
   #corpo-prima nell'indirizzo lo spegne.
   ========================================================= */
const SCI={on:MOV.on&&!/corpo-prima/.test(location.hash)};
const scV=(x,y,z)=>new THREE.Vector3(x,y,z),scQ0=()=>new THREE.Quaternion();
/* ---------- molle: seguono il bersaglio con velocità continua ---------- */
const scA=scV(),scB=scV(),scC=scQ0(),scD=scQ0();
// rotazione: o={q,w} · f ritmo (più alto = più pronto) · z smorzamento (<1 supera appena e torna)
function scGira(o,tg,f,z,dt){if(!o.v){o.q.copy(tg);o.w.set(0,0,0);o.v=1;return o.q;}const n=Math.min(6,Math.ceil(dt*f/.35)),h=dt/n;
  for(let i=0;i<n;i++){scC.copy(o.q).invert().premultiply(tg);if(scC.w<0)scC.set(-scC.x,-scC.y,-scC.z,-scC.w);const s=Math.hypot(scC.x,scC.y,scC.z),a=2*Math.atan2(s,scC.w);if(s>1e-6)scA.set(scC.x,scC.y,scC.z).multiplyScalar(a/s);else scA.set(0,0,0);
    o.w.addScaledVector(scA,f*f*h).multiplyScalar(1/(1+2*z*f*h));const l=o.w.length();if(l*h>1e-7){scD.setFromAxisAngle(scB.copy(o.w).multiplyScalar(1/l),l*h);o.q.premultiply(scD).normalize();}}return o.q;}
function scVai(o,tg,f,z,dt){if(!o.v){o.p.copy(tg);o.w.set(0,0,0);o.v=1;return o.p;}const n=Math.min(6,Math.ceil(dt*f/.35)),h=dt/n;for(let i=0;i<n;i++){o.w.addScaledVector(scA.copy(tg).sub(o.p),f*f*h).multiplyScalar(1/(1+2*z*f*h));o.p.addScaledVector(o.w,h);}return o.p;}
const scN=(S,k,tg,f,dt)=>{let o=S[k];if(!o)return (S[k]=[tg,0])[0];const n=Math.min(6,Math.ceil(dt*f/.35)),h=dt/n;for(let i=0;i<n;i++){o[1]=(o[1]+(tg-o[0])*f*f*h)/(1+2*f*h);o[0]+=o[1]*h;}return o[0];};
const scGQ=()=>({q:scQ0(),w:scV()}),scGP=()=>({p:scV(),w:scV()});
/* ---------- come si porta ogni arma ----------
   h: mano rispetto alla spalla [fuori(-)/dentro(+), su, avanti] · d: dove punta l'arma · g: guardia, c: tranquillo, r: corsa, via: passaggio tra le due
   m: prontezza (le pesanti arrivano dopo) · due: due mani in guardia · osc: quanto oscilla in corsa */
const PORTA={
  spada:{m:15,osc:.13,g:{h:[-.05,-.41,.28],d:[.10,.62,.76]},c:{h:[-.13,-.55,.07],d:[-.16,-.50,.84]},r:{h:[-.17,-.50,-.10],d:[-.26,-.36,-.88]},via:{h:[-.26,-.42,.10],d:[-.93,-.16,.10]}},
  katana:{m:16,osc:.08,due:1,g:{h:[.10,-.40,.33],d:[.06,.58,.81]},c:{h:[-.12,-.56,.04],d:[-.16,-.52,.82]},r:{h:[-.15,-.49,-.08],d:[-.24,-.30,-.92]},via:{h:[-.24,-.40,.12],d:[-.93,-.14,.10]}},
  ascia:{m:11,osc:.05,due:1,spalla:1,g:{h:[.06,-.43,.27],d:[.02,.60,.80]},c:{h:[.02,-.20,.27],d:[-.02,.60,-.80]},r:{h:[.0,-.16,.27],d:[-.04,.55,-.83]},via:{h:[-.04,-.22,.36],d:[-.10,.99,.05]}},
  martello:{m:10,osc:.05,due:1,spalla:1,g:{h:[.06,-.45,.26],d:[.02,.64,.77]},c:{h:[.02,-.20,.27],d:[-.02,.60,-.80]},r:{h:[.0,-.16,.27],d:[-.04,.55,-.83]},via:{h:[-.04,-.22,.36],d:[-.10,.99,.05]}},
  pala:{m:11,osc:.05,due:1,spalla:1,g:{h:[.06,-.44,.27],d:[.02,.60,.80]},c:{h:[.02,-.20,.27],d:[-.02,.60,-.80]},r:{h:[.0,-.16,.27],d:[-.04,.55,-.83]},via:{h:[-.04,-.22,.36],d:[-.10,.99,.05]}},
  falce:{m:11,osc:.05,due:1,spalla:1,g:{h:[.06,-.38,.28],d:[.02,.82,.57]},c:{h:[-.10,-.24,.30],d:[0,1,.03]},r:{h:[.0,-.16,.27],d:[-.06,.58,-.81]},via:{h:[-.04,-.20,.36],d:[-.10,.99,.05]}},
  lancia:{m:13,osc:.07,due:1,g:{h:[.02,-.40,.10],d:[.04,.10,.99]},c:{h:[-.12,-.22,.30],d:[0,1,.03]},r:{h:[-.16,-.53,.02],d:[-.05,.17,.98]},via:{h:[-.08,-.45,.08],d:[-.03,.14,.99]}}};
const scBase=(()=>{const x=scV(),y=scV(),z=scV(),m=new THREE.Matrix4();return (d,rov,q)=>{y.set(-d[0],-d[1],-d[2]).normalize();x.set(rov?-1:1,0,0).addScaledVector(y,-(rov?-1:1)*y.x).normalize();z.crossVectors(x,y);return q.setFromRotationMatrix(m.makeBasis(x,y,z));};})();
for(const k in PORTA){const p=PORTA[k];for(const s of ['g','c','r','via']){const o=p[s];o.H=scV(...o.h);o.Q=scQ0();}scBase(p.g.d,0,p.g.Q);scBase(p.c.d,0,p.c.Q);if(p.spalla||k==='lancia'){scBase(p.r.d,0,p.r.Q);scBase(p.via.d,0,p.via.Q);}
  else{scBase(p.r.d,1,p.r.Q);p.via.Q.setFromRotationMatrix(new THREE.Matrix4().makeBasis(scV(0,.1,1).normalize(),scV(1,.17,-.02).normalize(),scV(-.17,1,-.1).normalize()));p.via.Q.normalize();}}      // la lama passa di fuori, di lato: mai sotto il pavimento
/* ---------- misure nello spazio del corpo (senza lo specchio di quando si gira) ---------- */
const scM=new THREE.Matrix4(),scM2=new THREE.Matrix4(),scS=scV();
function scCatena(R,fine,qo,po){scM.identity();for(const o of [R.pelvis,R.torso,R.chest]){o.updateMatrix();scM.multiply(o.matrix);if(o===fine)break;}scM.decompose(po,qo,scS);return qo;}
const scSalva=(S,o)=>{const r=o.rotation;S.push(o,r.x,r.y,r.z,r.order);},scRimetti=S=>{for(let i=0;i<S.length;i+=5)S[i].rotation.set(S[i+1],S[i+2],S[i+3],S[i+4]);S.length=0;};
const scQc=scQ0(),scPc=scV(),scQi=scQ0(),scHr=scV(),scQr=scQ0(),scHt=scV(),scQt=scQ0(),scT1=scV(),scT2=scV(),scQ1=scQ0(),scQ2=scQ0(),scE=new THREE.Euler();
// braccio: la mano va al punto H (spazio del corpo, dalla spalla) e regge l'arma con orientamento Q
function scBraccio(a,Qc,H,Q,fuori,N,dt){scQi.copy(Qc).invert();scT1.copy(H).applyQuaternion(scQi);if(a.sh.rotation.order!=='XYZ')a.sh.rotation.order='XYZ';a.sh.quaternion.setFromEuler(scE.set(0,0,fuori,'XYZ'));catena2(a.sh,a.el,scT1,.34,.32,-1,1);
  // il pugno si orienta sull'impugnatura: gira l'avambraccio, non solo il polso
  scQ1.copy(Qc).multiply(a.sh.quaternion).multiply(a.el.quaternion);scQ2.copy(scQ1).invert();scT2.set(0,-1,0).applyQuaternion(Q).applyQuaternion(scQ2);const l=Math.hypot(scT2.x,scT2.z);let gi=0;if(l>.15){let g=Math.atan2(scT2.x,scT2.z);const g0=N.gir?N.gir[0]:0;g-=Math.PI*Math.round((g-g0)/Math.PI);g=clamp(g,-1.25,1.25)*Math.min(1,(l-.15)*2.5);gi=g;}
  {const g=dt>0?scN(N,'gir',gi,24,dt):N.gir?N.gir[0]:0;scQ2.setFromAxisAngle(scT2.set(0,1,0),g);a.el.quaternion.multiply(scQ2);scQ1.multiply(scQ2);}
  a.wr.quaternion.copy(scQ1.invert()).multiply(Q);}
/* ---------- l'eroe ---------- */
const scStato=R=>R.sc||(R.sc={S:[],N:{},h:scGP(),q:scGQ(),j:new Map(),rw:0,mio:0});
const scJ=(M,o)=>{let j=M.j.get(o);if(!j)M.j.set(o,j=scGQ());return j;};
const _uhSc=updHeroVisual;
updHeroVisual=function(dt){const R0=hero;if(R0&&R0.sc)scRimetti(R0.sc.S);_uhSc(dt);sciolto(dt);};
// compagni in co-op, amico guardato, eroi del filmato: stessa cura
function eroeVivo(dt){if(hero&&hero.sc)scRimetti(hero.sc.S);_updHeroVisual(dt);if(hero&&hero.vero&&SCI.on&&TWO_H[G.weapon.type])twoHands(hero,anOf(hero),dt);sciolto(dt);}
function sciolto(dt){const R=hero;if(!SCI.on||!R||!R.vero||!R.legs||!AV2())return;
  const M=scStato(R),S=M.S,N=M.N,st=G.state,A=P.atk,an=anOf(R),sp=Math.abs(P.vx),vivo=dt>0,mostra=st==='select'||st==='wardrobe'||st==='cine'||st==='shop',fer=P.dead||P.rebirth;
  if(mostra||fer){M.h.v=M.q.v=0;M.j.clear();M.rw=0;return;}
  const [a,b]=R.arms,ty=G.weapon.type,D=PORTA[ty],extra=P.spinT>0||P.dragon||P.chargeT>0||P.throwT>0||P.shieldT>0&&G.cls.id==='cavaliere'||typeof msInPosa==='function'&&msInPosa(),corre=P.onGround&&sp>.9&&!(P.skidT>0)&&(st==='play'||st==='cellar'),scatto=P.dashT>0;
  for(const o of [R.torso,R.chest,R.head,a.sh,a.el,a.wr,b.sh,b.el,b.wr])scSalva(S,o);
  // la posa dei file precedenti: mano e arma come le vorrebbe lei
  scCatena(R,R.chest,scQc,scPc);scQr.copy(scQc).multiply(a.sh.quaternion).multiply(a.el.quaternion);scHr.set(0,-.34,0).applyQuaternion(scQ1.copy(scQc).multiply(a.sh.quaternion)).add(scT1.set(0,-.32,0).applyQuaternion(scQr));scQr.multiply(a.wr.quaternion);
  const amp=Math.min(1,sp/6.5),ph=6.2832*(an.cyc||0)-Math.PI,sw=Math.sin(ph),t=Math.max(dt,1e-4);
  /* schiena: la piega si divide tra busto e petto, il petto arriva dopo, la testa resta in piano e arriva per ultima */
  {const tx=R.torso.rotation.x,cx=R.chest.rotation.x,fr=A?1.7:1,calma=corre&&!A?amp:0,pi=tx*(1-.10*calma);
    if(corre&&!A){R.torso.rotation.x=pi*.64;R.chest.rotation.x=cx+pi*.36-.02*amp+Math.sin(2*ph+.9)*.035*amp;R.torso.rotation.z+=sw*.045*amp;R.chest.rotation.z-=Math.sin(ph-.5)*.06*amp;R.head.rotation.x+=(tx-pi)*-.2+Math.sin(2*ph+2.0)*.03*amp;}
    else if(!A){R.torso.rotation.x=tx*.70;R.chest.rotation.x=cx+tx*.30;}
    else{R.torso.rotation.x=tx*.66;R.chest.rotation.x=cx+tx*.36;}
    if(vivo){for(const [o,f,z] of [[R.torso,24,.85],[R.chest,19,.72],[R.head,14,.70]])o.quaternion.copy(scGira(scJ(M,o),o.quaternion,f*fr,z,dt));}
    else for(const o of [R.torso,R.chest,R.head]){const j=M.j.get(o);if(j)o.quaternion.copy(j.q);}}
  scCatena(R,R.chest,scQc,scPc);
  /* braccio dell'arma */
  if(D){const libero=!A&&!extra&&!(P.hurtT>.12),fineC=A&&A.t>A.wind+A.act+A.rec*.30&&!A.hold,mio=libero||fineC;
    const wr=scatto||corre?1:!P.onGround?M.rw:0;if(vivo)M.rw=clamp(scN(N,'rw',wr,wr?9:8,dt),0,1);const w=M.rw,c=an.calm||0;
    if(mio){// da guardia a corsa passando di lato (o sopra la spalla, per le pesanti)
      const g=D.g,q=D.c;scHt.copy(g.H).lerp(q.H,c);scQt.copy(g.Q).slerp(q.Q,c);if(w>.001){const u=w<.5?w*2:w*2-1,e=u;if(w<.5){scHt.lerp(D.via.H,e);scQt.slerp(D.via.Q,e);}else{scHt.copy(D.via.H).lerp(D.r.H,e);scQt.copy(D.via.Q).slerp(D.r.Q,e);}}
      const gg=1-w,tm=G.time,f=.5+.5*(1-c);scHt.y+=Math.sin(tm*1.9)*.014*gg;scHt.z+=Math.sin(tm*1.9-.8)*.010*gg;
      // in corsa la mano segue il passo e la punta arriva dopo; in aria sale quando si cade
      const o=D.osc*w*amp*(corre?1:0);scHt.z+=sw*o;scHt.y+=-Math.cos(2*ph+.4)*o*.28;
      if(!P.onGround){const k=clamp(-P.vy/14,-1,1);scHt.y+=k*(D.spalla?.05:.16);scHt.x-=.05*Math.abs(k);}
      scQ1.setFromEuler(scE.set((Math.sin(tm*1.9-1.2)*.030*f*gg)+Math.sin(ph-1.1)*o*(D.spalla?.5:1.1),Math.sin(tm*.8)*.03*gg-sw*o*.5,0,'XYZ'));scQt.premultiply(scQ1);
      if(scHt.length()>.645)scHt.setLength(.645);
      // la punta (o il fondo dell'asta) non entra nel pavimento: l'arma si alza prima, con dolcezza
      if(P.onGround&&R.tipF){const k=a.wr.scale.y||1,py=scPc.y+(scT1.copy(a.sh.position).applyQuaternion(scQc)).y+scHt.y;for(const o2 of [R.tipF,R.wpnF&&R.wpnF.userData&&R.wpnF.userData.butt]){if(!o2)continue;scT1.copy(o2.position);for(let p=o2.parent;p&&p!==a.wr;p=p.parent)scT1.applyMatrix4((p.updateMatrix(),p.matrix));scT1.multiplyScalar(k);const L=scT1.length();if(L<.3)continue;scT2.copy(scT1).applyQuaternion(scQt);const y=py+scT2.y;if(y<.05){const s0=clamp(scT2.y/L,-1,1),s1=clamp((.05-py)/L,-1,1),al=Math.asin(s1)-Math.asin(s0);scT1.set(0,1,0).cross(scT2);if(scT1.lengthSq()>1e-6){scQ1.setFromAxisAngle(scT1.normalize(),-al);scQt.premultiply(scQ1);}}}}}
    else{scHt.copy(scHr);scQt.copy(scQr);}
    // pronta nel colpo, morbida quando torna; le armi pesanti arrivano dopo e superano appena
    if(vivo){const inC=A&&!fineC,ca=inC&&A.t<A.wind,f=inC?(ca?Math.min(46,4.4/Math.max(.05,A.wind)):92):extra?40:D.m*(M.mio<.12?.9+M.mio:1.15);M.mio=mio?M.mio+dt:0;scVai(M.h,scHt,f*1.1,inC?1:.80,dt);scGira(M.q,scQt,f,inC?1:.74,dt);}
    scHt.copy(M.h.v?M.h.p:scHt);scBraccio(a,scQc,scHt,M.q.v?M.q.q:scQt,-.30,N,dt);}
  else if(vivo){const f=A?70:extra?40:20;for(const [o,k] of [[a.sh,1],[a.el,.85],[a.wr,.75]])o.quaternion.copy(scGira(scJ(M,o),o.quaternion,f*k,A?1:.75,dt));}
  /* braccio libero: oscilla dalla spalla, il gomito lo segue, il polso per ultimo */
  const due=D&&D.due&&!R.shield;
  if(!R.shield&&!A&&!extra&&corre&&ty!=='pugnali'&&ty!=='arco'){const k=amp,s0=ph+Math.PI;b.sh.rotation.order='XYZ';b.sh.rotation.x=lerp(b.sh.rotation.x,.10+Math.sin(s0)*.80,k);b.el.rotation.x=lerp(b.el.rotation.x,-1.15+Math.sin(s0-.75)*.42,k);b.sh.rotation.z=lerp(b.sh.rotation.z,.16,k);b.sh.rotation.y=lerp(b.sh.rotation.y,0,k);
    if(!D&&(ty==='pugni'||ty==='bastone')){}}
  if(vivo){const f=A?(A.hand==='B'?80:30):scatto?26:18;for(const [o,k] of [[b.sh,1],[b.el,.86],[b.wr,.75]])o.quaternion.copy(scGira(scJ(M,o),o.quaternion,f*k,A?.9:.74,dt));}else for(const o of [b.sh,b.el,b.wr,...(D?[]:[a.sh,a.el,a.wr])]){const j=M.j.get(o);if(j)o.quaternion.copy(j.q);}
  // seconda mano sull'impugnatura: entra ed esce con dolcezza
  if(due){const w0=(A&&A.hand!=='B'||!corre&&P.onGround&&!scatto&&(an.calm||0)<.5&&M.rw<.45)&&!extra&&!(P.throwT>0)?1:0;if(vivo)scN(N,'due',w0,w0?16:13,dt);const w=clamp(N.due[0],0,1);if(w>.02){M.Sm=M.Sm||{S:[],my:null};M.Sm.S.length=0;R.root.updateMatrixWorld(true);mano(R,M.Sm,w,dt);M.Sm.S.length=0;}}
  // l'arco si tende: la mano va davvero alla corda
  if(ty==='arco'&&A&&R.wpnF&&R.mv){const k=A.t<A.wind?clamp(A.t/A.wind,0,1):Math.max(0,1-(A.t-A.wind)/.07);if(k>0){R.root.updateMatrixWorld(true);mnI.copy(R.chest.matrixWorld).invert();mnP.set(0,0,-.40-.26*easeOutCubic(k));R.wpnF.localToWorld(mnP).applyMatrix4(mnI).sub(b.sh.position);b.sh.rotation.order='XYZ';catena2(b.sh,b.el,mnP,.34,.335,-1,Math.min(1,k*2.2));}}
};
// un colpo parte sempre dalla posa dei file precedenti, non da quella ammorbidita
const _saSc=startAttack;startAttack=function(){const M=hero&&hero.sc,L=M&&M.S;if(!L||!L.length)return _saSc.apply(this,arguments);const T=[];for(let i=0;i<L.length;i+=5){const o=L[i],r=o.rotation;T.push([o,r.x,r.y,r.z,r.order]);r.set(L[i+1],L[i+2],L[i+3],L[i+4]);}try{return _saSc.apply(this,arguments);}finally{for(const [o,x,y,z,k] of T)o.rotation.set(x,y,z,k);}};
/* ---------- armi pesanti: un po' più lente, e il colpo vale di più in proporzione (il danno al secondo resta quello) ---------- */
const PESO={pala:1.16,ascia:1.18,martello:1.22,falce:1.14};
const _saPe=startAttack;startAttack=function(){const A0=P.atk;_saPe.apply(this,arguments);const A=P.atk,k=SCI.on&&A&&A!==A0&&G.weapon?PESO[G.weapon.type]:0;if(!k)return;A.wind*=k*1.04;A.act*=k*.98;A.rec*=k;P.atkCd*=k;P.comboT=P.atkCd+.4;A.pesa=k;};
const _hePe=hitEnemy;hitEnemy=function(e,base,dir,o){const A=P.atk;if(A&&A.pesa&&!G.inAbil&&typeof base==='number')base*=A.pesa;return _hePe.call(this,e,base,dir,o);};
/* ---------- nemici e guardiani con uno scheletro ---------- */
const _seSc=syncEnemy;
syncEnemy=function(e,dt){const R=e.parts&&e.parts.rig,M0=R&&R.sc;if(M0)scRimetti(M0.S);const r=_seSc.apply(this,arguments);
  // ci si gira passando di fronte, non allo specchio
  if(SCI.on&&!e.dead&&!(e.spawnT>0)&&!G.bi){const T=e.gir||(e.gir={f:e.face,t:0,D:e.type==='boss'?.30:/^(brute|minotaur|knight)$/.test(e.type)?.24:.17});if(e.face!==T.f){T.f=e.face;T.t=T.D;}
    if(T.t>0&&R&&R.model){T.t-=dt;const k=1-Math.max(0,T.t)/T.D,q=k*k*(3-2*k),f=e.face;R.model.rotation.y=-f*Math.PI/2+f*Math.PI*q;if(k<.5)R.model.scale.x=-Math.abs(R.model.scale.x)*f;}
    else if(!R&&(e.arch==='dragon'||e.arch==='golem')&&dt>0&&e.parts.body)e.parts.body.rotation.y=scN(T,'y',e.face*Math.PI/2,e.arch==='golem'?9:8,dt);}
  if(!SCI.on||!R||!R.ossa||!R.chest||!R.torso||!R.arms||!R.arms[1]||e.dead||e.spawnT>0||Math.abs(e.x-P.x)>17)return r;
  const M=scStato(R),S=M.S,[a,b]=R.arms,vivo=dt>0,go=/^(strike|slam|dive|dash|leap|swipe|spin)$/.test(e.state),w=e.warn>0?clamp(e.warn,0,1):0,gr=e.type==='boss'?.72:/^(brute|minotaur|knight)$/.test(e.type)?.82:1,f=(go||e.castT>0?3.2:e.flash>0?1.8:1)*gr,L=[R.torso,R.chest,R.head,a.sh,a.el,a.wr,b.sh,b.el,b.wr],F=[17,13,10,16,13,12,14,11,10];
  for(const o of L)if(o)scSalva(S,o);const tx=R.torso.rotation.x;R.torso.rotation.x=tx*.68;R.chest.rotation.x+=tx*.34;
  if(G.bi){M.j.clear();return r;}
  L.forEach((o,i)=>{if(!o)return;const j=scJ(M,o);if(vivo)o.quaternion.copy(scGira(j,o.quaternion,F[i]*f,go?1:.72,dt));else if(j.v)o.quaternion.copy(j.q);});
  const A=MVP[e.type==='boss'?e.arch:e.type];if(A&&R.mv){M.Sm=M.Sm||{S:[],my:null};M.Sm.S.length=0;R.root.updateMatrixWorld(true);mano(R,M.Sm,1,dt,a.wr,A);M.Sm.S.length=0;}
  return r;};
