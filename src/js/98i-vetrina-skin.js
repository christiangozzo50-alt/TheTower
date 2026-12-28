/* =====================================================================
   VETRINA DELLE SKIN (bottega)
   - 5 skin al giorno (file 30), in fila.
   - Miniature: l'eroe in piedi con l'arma in mano, come nella selezione
     della classe (prima alcune pose accucciate lo nascondevano).
   - Anteprima grande: l'eroe rifà le mosse della selezione della classe
     (SHOWS, file 11), con colpi, effetti e salti, sul modello della skin.
   ===================================================================== */
function vsBase(t,cls,time){const wr=WREST[cls.weapon]||WREST.spada,br=BREST[cls.id]||BREST_DEF,b=Math.sin(time*2);
  t.shF=wr.sh;t.elF=wr.el;t.wrF=wr.wr;t.shB=br.sh;t.elB=br.el;t.wrB=br.wr;t.crouch=.02+b*.012;t.hF=-.12;t.kF=.2;t.hB=.1;t.kB=.12;t.head=-.05+b*.03;t.lean=-.04;return t;}
function vsArma(R,cls){try{const a=applyVariant(buildWeaponMesh(cls.weapon,3,null),{type:cls.weapon,rarity:3,v:0});R.arms[0].wr.add(a.g);R.wpnF=a.g;R.tipF=a.tip;
    if(cls.weapon==='pugnali'){const b=applyVariant(buildWeaponMesh(cls.weapon,3,null),{type:cls.weapon,rarity:3,v:0});R.arms[1].wr.add(b.g);R.wpnB=b.g;R.tipB=b.tip;}}catch(e){}
  for(const a of R.arms)a.wr.traverse(o=>{if(o.isPoints)o.visible=false;});}
skinModel=function(k){const o=sParse(k),c=clsOf(o.cid),R=buildSkin(c,o.sk);vsArma(R,c);applyPose(R,vsBase(tgBase(),c,0),1,1);
  for(const f of R.flows||[])f.segs.forEach((g,i)=>{g.rotation.x=i===0?f.base+.05:.1;});
  R.root.updateMatrixWorld(true);let low=Infinity;const v=new THREE.Vector3();for(const l of R.legs){if(!l.foot)continue;l.foot.getWorldPosition(v);low=Math.min(low,v.y-.07);}if(low<Infinity)R.model.position.y-=low;
  R.root.userData.ry=.55;R.root.userData.R=R;R.root.userData.cls=c;recolor(R.root,o.v);return R.root;};
for(const k in THUMB)delete THUMB[k];

// un colpo "finto" sul modello della vetrina, come startAttack(true) per l'eroe vero
function vsColpo(V,R,cls){const T=WTYPES[cls.weapon]||WTYPES.spada,M=MOVES.nl,key=T.cast?T.anim:(M.anim||T.anim),An=ANIM[key];if(!An)return;
  V.combo=V.comboT>0?V.combo+1:0;const useB=An.alt==='hand'&&V.combo%2===1,arm=R.arms[useB?1:0];
  const A={t:0,wind:An.wind,act:An.act,rec:An.rec,hand:useB?'B':'F',anim:key,mv:'nl',fin:false,r0:{sh:arm.sh.rotation.x,el:arm.el.rotation.x,wr:arm.wr.rotation.x},rest:useB?(BREST[cls.id]||BREST_DEF):(WREST[cls.weapon]||WREST.spada)};
  if(An.kind==='arc'){let f=An.from,t=An.to;if(An.flip&&V.combo%2===1){f=An.flip[0];t=An.flip[1];}A.from=near(f,A.r0.sh);A.to=A.from+(t-f);A.restSh=near(A.rest.sh,A.to);}
  else{A.wSh=near(An.w.sh,A.r0.sh);A.aSh=A.wSh+(An.a.sh-An.w.sh);A.restSh=near(A.rest.sh,A.aSh);}
  V.atk=A;V.comboT=(T.cd||.4)+.4;}

const vsV3=new THREE.Vector3();
function vsMostra(dt,g,R,cls){const V=g.userData.V||(g.userData.V={t:0,prev:-1,combo:0,comboT:0,atk:null,land:0,sh:0,rot:null}),posto=SALA.set.bottega.posto,k=g.scale.x||1;
  V.t+=dt;const CY=4.4,c=Math.floor(V.t/CY),p=V.t%CY,pp=p<V.prev?-1:V.prev;V.prev=p;
  const at=x=>pp<x&&p>=x,snd=n=>{if(c<1)sfx(n);},seg=(a,b)=>clamp((p-a)/(b-a),0,1),
    L=(q,o)=>{if(q<=0)return;for(const n in o)t[n]=lerp(t[n],o[n],q);},
    win=(a,b,fi,fo)=>Math.min(easeInOutCubic(seg(a,a+(fi||.2))),1-easeInOutCubic(seg(b-(fo||.2),b)));
  const id=cls.id,col=cls.fx||CLS_COL[id]||0xffffff,rot=1.05,t=vsBase(tgBase(),cls,G.time);
  posto.localToWorld(vsV3.set(0,0,0));const X=vsV3.x,Y=vsV3.y,Z=vsV3.z;
  const F=(d,h)=>{posto.localToWorld(vsV3.set(Math.sin(rot)*d*k,h*k,Math.cos(rot)*d*k));return [vsV3.x,vsV3.y,vsV3.z];},
    tipW=()=>{const o=R.tipF;if(!o)return F(.8,1.6);o.getWorldPosition(vsV3);return [vsV3.x,vsV3.y,vsV3.z];},
    B=(pt,cl,n,sp,up,gr)=>burst(pt[0],pt[1],cl,n,sp||3,up==null?1:up,gr==null?.3:gr,pt[2]),
    swing=n=>{vsColpo(V,R,cls);snd(n||'swing');},
    orbit=(r,h,cl,sp,n)=>{for(let i=0;i<(n||2);i++){const a=G.time*(sp||6)+i*TAU/(n||2);B([X+Math.cos(a)*r,Y+h*k+Math.sin(G.time*3+i)*.2,Z+Math.sin(a)*r],cl,1,.3,.3,0);}};
  const S={ox:0,oy:0,hide:false,rot:null,spin:0,sc:1};
  // le mosse scrivono sullo stato del giocatore: lo si mette da parte e si rimette com'era
  const sv=[P.shieldT,P.rageT,P.landT];P.shieldT=0;P.rageT=0;P.landT=0;
  try{(SHOWS[id]||SHOWS.mago)({p,at,snd,seg,L,win,t,S,X,Y,Z,col,F,tipW,B,swing,orbit,rot});}catch(e){console.warn('vetrina',e);}
  V.sh=P.shieldT>0;if(P.landT>0)V.land=P.landT;P.shieldT=sv[0];P.rageT=sv[1];P.landT=sv[2];
  // posizione e rotazione
  const tr=S.rot!=null?S.rot:.55+Math.sin(V.t*.7)*.2;V.rot=V.rot==null?tr:lerp(V.rot,tr,damp(dt,10));
  g.rotation.y=V.rot+S.spin+SALA.rot;g.position.x=S.ox*k;g.position.y=S.oy*k;g.visible=!S.hide;if(S.sc!==1)g.scale.multiplyScalar(S.sc);
  // posa: colpo, scudo, atterraggio
  V.comboT-=dt;if(V.atk){V.atk.t+=dt;if(V.atk.t>V.atk.wind+V.atk.act+V.atk.rec)V.atk=null;}
  if(V.land>0){V.land-=dt;const q=Math.max(0,V.land/.16);t.crouch=.3*q;t.kF=1.2*q;t.kB=1.2*q;t.hF=-.65*q;t.hB=-.55*q;}
  if(V.sh&&id==='cavaliere'){t.shB=-1.25;t.elB=-.85;}
  let ap=null;const A=V.atk;
  if(A){ap=atkPose(A);t.lean+=ap.lean;t.twist=ap.tw;t.hF=lerp(t.hF,-.5,ap.st);t.kF=lerp(t.kF,.45,ap.st);t.hB=lerp(t.hB,.5,ap.st);t.kB=lerp(t.kB,.22,ap.st);t.crouch=Math.max(t.crouch,(.08+ap.cr)*ap.st);
    if(ap.cr){t.kF=lerp(t.kF,1.3,ap.st);t.hF=lerp(t.hF,-1,ap.st);t.kB=lerp(t.kB,1.1,ap.st);}}
  applyPose(R,t,damp(dt,18),damp(dt,16));
  if(ap){const arm=R.arms[A.hand==='B'?1:0];arm.sh.rotation.x=ap.sh;arm.el.rotation.x=ap.el;arm.wr.rotation.x=ap.wr;}
  const q=V.land>0?V.land/.16:0;R.model.scale.set(1+q*.1,1-q*.1,1+q*.1);
  if(R.tick&&R.tick.length)for(const f of R.tick)f(R,G.time,dt);
  for(const f of R.flows||[])f.segs.forEach((s,i)=>{const tg=(i===0?f.base:.1)+Math.sin(G.time*5-i*.9)*.05*(1+i*.5)+(S.oy>.05?.4:0);s.rotation.x+=(tg-s.rotation.x)*damp(dt,12-i*2.5);});}

const _ucVs=updCamera;updCamera=function(dt){_ucVs(dt);if(SALA.on!=='bottega')return;const g=BO.m,it=BO.it;
  if(g&&it&&it.sk&&g.userData.R&&!CV.on)try{vsMostra(dt,g,g.userData.R,g.userData.cls);}catch(e){console.warn('vetrina',e);g.userData.R=null;}};

if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{BO,vsMostra,thumbOf,dailySkins:()=>dailySkins()});
