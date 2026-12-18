/* =========================================================
   PESO E INERZIA: "agili ma pesanti"
   - nel fermo immagine del colpo chi lo subisce trema nella direzione dell'urto
   - la testa arriva un attimo dopo il busto, il braccio libero ha inerzia
   - la lama si allunga appena nel punto più veloce del fendente
   - i nemici caricano il colpo tirandosi indietro e scattano in avanti quando parte
   ========================================================= */
const _syW=syncEnemy;
syncEnemy=function(e,dt){const r=_syW.apply(this,arguments),root=e.parts&&e.parts.root;if(!root||e.dead)return r;
  if(G.hitstop>0&&e.flash>0){const a=Math.min(.13,.05+G.hitstop*.9)*(e.type==='boss'?.6:1);e.shk=((e.shk||0)+1);root.position.x+=(e.shk%2?1:-1)*a*(SETTINGS.calm?.4:1);}
  // carica e scatto: si legge dalla sagoma, non solo dal lampeggio
  if(e.type!=='boss'&&!(e.spawnT>0)){const w=e.warn>0?clamp(e.warn,0,1):0,go=/^(strike|slam|dive|dash|leap)$/.test(e.state)&&e.t<.12?1-e.t/.12:0,sq=w*w*.09,st=go*.14;
    if(w||go){root.scale.y*=1-sq+st*(e.fly?.2:.35);root.scale.x*=1+sq*.8+st;root.position.x-=e.face*w*.13;}}
  return r;};
const _uhW=updHeroVisual;
updHeroVisual=function(dt){const R0=hero,wi=R0&&R0.wInr;if(wi){R0.head.rotation.x-=wi.h;if(wi.b)R0.arms[1].sh.rotation.x-=wi.b;wi.h=wi.b=0;}
  _uhW(dt);const R=hero;if(!R||!R.torso||!R.head||P.dead||!(dt>0)||G.state==='cine')return;const W_=R.wInr||(R.wInr={h:0,b:0,hv:0,hp:0,bp:0,bv:0,l:R.torso.rotation.x});
  const v=clamp((R.torso.rotation.x-W_.l)/Math.max(dt,.004),-9,9);W_.l=R.torso.rotation.x;
  // molla smorzata: la spinta viene dalla velocità del busto
  const step=(p,vv,tg,k,c)=>{const n=Math.min(3,Math.ceil(dt/.012));let h=dt/n;for(let i=0;i<n;i++){vv+=((tg-p)*k-vv*c)*h;p+=vv*h;}return [p,vv];};
  [W_.hp,W_.hv]=step(W_.hp,W_.hv,-v*.035,320,22);[W_.bp,W_.bv]=step(W_.bp,W_.bv,-v*.06+clamp(-P.vy*.006,-.12,.12),150,13);
  W_.h=clamp(W_.hp,-.28,.28);R.head.rotation.x+=W_.h;if(!R.shield&&!(P.atk&&P.atk.hand==='B')&&!TWO_H[G.weapon.type]){W_.b=clamp(W_.bp,-.4,.4);R.arms[1].sh.rotation.x+=W_.b;}
  // lama più lunga nel momento di massima velocità
  const A=P.atk;for(const [w,h] of [[R.wpnF,'F'],[R.wpnB,'B']]){if(!w)continue;if(w.userData.sy0==null)w.userData.sy0=w.scale.y;let k=0;if(A&&A.hand===h&&A.t>=A.wind&&A.t<A.wind+A.act)k=Math.sin(Math.PI*(A.t-A.wind)/A.act);w.scale.y=w.userData.sy0*(1+.13*k);}
  if(G.hitstop>0&&P.hurtT>0&&!SETTINGS.calm){R.root.position.x+=(Math.floor(G.hitstop*90)%2?1:-1)*.05;}};
