/* =========================================================
   PIÙ SCELTE NEL COMBATTIMENTO (in tutti i piani, da soli e in co-op)
   - Parata: giù + schivata, nell'attimo in cui arriva il colpo. Respinge anche frecce e magie, stordisce chi attacca e prepara il contrattacco.
     Più rischiosa della schivata: se sbagli il tempo resti fermo un attimo.
   - Scaraventata: un colpo su un nemico stordito lo lancia contro gli altri, contro il muro o contro gli oggetti della stanza.
     Anche il terzo colpo della catena lancia, se dietro c'è qualcuno da travolgere.
   ========================================================= */
const PRY={t:0,rec:0,cd:0,pose:0,fatte:0,W:.30};
Object.assign(SFX,{parata(){note(1320,{type:'triangle',dur:.22,vol:.11,f2:1980});note(660,{type:'square',dur:.10,vol:.05,f2:990,lp:2600});hiss({dur:.14,vol:.14,f:5200,f2:2600,q:.8});}});
const _upPry=updPlayer;updPlayer=function(dt){PRY.cd-=dt;PRY.pose-=dt;
  if(PRY.t>0){PRY.t-=dt;if(PRY.t<=0)PRY.rec=.20;}else if(PRY.rec>0)PRY.rec-=dt;
  if(input.dashPressed&&input.down&&P.onGround&&!P.dead&&P.dashT<=0&&!P.dragon&&!(P.spinT>0)&&!(P.chargeT>0)&&mosseOn()&&G.state==='play'){input.dashPressed=false;
    if(PRY.cd<=0&&useStam(12)){PRY.t=PRY.W;PRY.rec=0;PRY.cd=.62;PRY.pose=PRY.W+.12;P.atk=null;const d=(input.right?1:0)-(input.left?1:0);if(d)P.face=d;sfx('swing');fxRing(P.x+P.face*.6,P.y+1.2,.25,0xffe9a8,.95,.24,true);}}
  if(PRY.t>0||PRY.rec>0){input.atkPressed=false;input.jumpPressed=false;const h=input.atkHeld,l=input.left,r=input.right;input.atkHeld=input.left=input.right=false;try{return _upPry.apply(this,arguments);}finally{input.atkHeld=h;input.left=l;input.right=r;}}
  return _upPry.apply(this,arguments);};
function parataOk(fx){const e=cbDa(fx);PRY.t=0;PRY.rec=0;PRY.cd=.12;PRY.pose=.28;PRY.fatte++;P.invul=Math.max(P.invul,.55);P.pdT=1.6;P.stam=Math.min(S.stamMax,P.stam+18);P.face=fx>=P.x?1:-1;
  sfx('parata');shake(.18);G.hitstop=Math.max(G.hitstop,.10);G.abilSlow=Math.max(G.abilSlow||0,.28);padRumble(.6);popNum(P.x,P.y+2.6,'Parata!','crit');fxRing(P.x+P.face*.8,P.y+1.2,.3,0xffe9a8,1.9,.35,true);burst(P.x+P.face*.8,P.y+1.2,0xfff0c0,18,8,2,.2);altSpegni(true);
  // frecce e magie tornano indietro
  let p=null,bd=3;for(const q of G.projs)if(!q.dead&&q.owner==='e'&&PARRY[q.kind]){const d=Math.hypot(q.x-P.x,q.y-P.y-1);if(d<bd){bd=d;p=q;}}
  if(p){p.dead=true;const s=p.src&&!p.src.dead?p.src:e&&!e.dead?e:null,x=P.x+P.face*.9,y=P.y+1.3,a=s?Math.atan2(s.y+s.h*.55-y,s.x-x):P.face>0?0:Math.PI;pProj({x,y,vx:Math.cos(a)*20,vy:Math.sin(a)*20,kind:p.kind==='arrow'?'arrow':'bolt',col:0xffe27a,sz:1.1,w:.7,h:.6,dmg:weaponDamage()*1.6,life:1.4,homing:3,kb:8});return;}
  if(!e||e.dead)return;if(eqTipo(e))eqTogli(e,e.type==='boss'?34:45);if(e.type!=='boss'&&Math.abs(e.x-P.x)<5){if(e.scudoG)scudoVia(e);cbStordisci(e,1.7);}}
const _hpPry=hurtPlayer;hurtPlayer=function(d,fx){
  if(PRY.t>0&&!(MP.redir>=0)&&!COMP.redir&&!MP.ghost&&!P.dead&&G.state==='play'&&!(P.invul>0)&&!(P.dashT>0)&&!G.hurtDa&&mosseOn()){const z=CB.rosso,da_=cbDa(fx);const rosso=CB.rosso||!!(da_&&cbArea(da_));CB.rosso=z;
    if(!rosso){parataOk(fx);return;}popNum(P.x,P.y+2.6,'Non si para!','info');}
  return _hpPry.apply(this,arguments);};
// posa: arma di traverso davanti al petto
const _uhPry=updHeroVisual;updHeroVisual=function(){const r=_uhPry.apply(this,arguments);if(PRY.pose>0&&hero&&hero.arms&&!P.atk&&G.state==='play'){const k=Math.min(1,PRY.pose/.10),a=hero.arms[0],b=hero.arms[1];a.sh.rotation.x=lerp(a.sh.rotation.x,-1.35,k);a.el.rotation.x=lerp(a.el.rotation.x,-1.0,k);if(b){b.sh.rotation.x=lerp(b.sh.rotation.x,-1.15,k);b.el.rotation.x=lerp(b.el.rotation.x,-1.1,k);}}return r;};

/* ---------- scaraventata ---------- */
const lancGrosso=e=>e.type==='boss'||e.type==='brute'||e.type==='minotaur'||e.champ||e.thief||e.giga;
function lancia(e,dir,forte,dan){if(e.net){MP.send({t:'lan',f:G.floor,id:e.id,dir,q:forte?1:0,d:Math.round(weaponDamage())});e.stunT=0;if(forte){popNum(e.x,e.y+e.h+.8,'Scaraventato!','crit');sfx('heavy');}return;}
  dan=dan||weaponDamage();if(e.scudoG)scudoVia(e);Object.assign(e,{lancio:{dir,t:0,d:forte?.62:.36,v:forte?21:15,dmg:dan*(forte?1.5:.8),forte,hit:new Set([e])},stunT:0,hitstun:0,kbT:0,warn:0,salto:null,cura:null,state:e.fly?'hover':'move',vx:dir*(forte?21:15),vy:forte?5.5:4,onGround:false,posto:null});
  if(forte){popNum(e.x,e.y+e.h+.8,'Scaraventato!','crit');sfx('heavy');shake(.15);}}
function lancioMuovi(e,dt){const L=e.lancio;ruoTempi(e,dt);L.t+=dt;e.vx=L.dir*L.v*(1-.35*L.t/L.d);e.vy+=GRAV*.42*dt;const x0=e.x;
  if(e.fly){e.x=clamp(e.x+e.vx*dt,-HALF+1,GATE_X-1);e.y=Math.max(.4,e.y+e.vy*dt);}else moveBody(e,dt);
  if(Math.random()<.8)burst(e.x-L.dir*.4,e.y+rand(.3,e.h),0xffe2b0,1,1,.6,0);
  for(const o of G.enemies){if(o.dead||o.spawnT>0||L.hit.has(o)||Math.abs(o.x-e.x)>(o.w+e.w)/2+.45||o.y>e.y+e.h+.2||o.y+o.h<e.y-.2)continue;L.hit.add(o);G.hitstop=Math.max(G.hitstop,.05);sfx('hit');burst((o.x+e.x)/2,e.y+1,0xffffff,10,6,2);
    if(o.scudoG&&L.forte)scudoVia(o);hzHit(o,L.dmg,L.dir,{kb:11,ky:7,hs:.45,stun:L.forte&&o.type!=='boss'?.9:0});if(L.hit.size===3&&L.forte)popNum(o.x,o.y+o.h+1,'Birilli!','crit');}
  if(e.dead)return;
  for(const h of G.haz||[])if(h.state===0&&h.k!=='muro'&&h.k!=='spuntoni'&&Math.abs(h.x-e.x)<1&&Math.abs((h.k==='lampadario'?h.y:h.y||.6)-(e.y+.6))<1.6)hzTrigger(h,null,MP.myPid,false);
  const muro=Math.abs(e.x-x0)<Math.abs(e.vx*dt)*.25&&dt>0;
  if(muro||L.t>=L.d||e.onGround&&L.t>.12&&e.vy<=0&&L.t>L.d*.7){e.lancio=null;e.hitstun=.35;e.vx=L.dir*3;e.landT=.25;if(muro){shake(.3);sfx('slam');burst(e.x+L.dir*.4,e.y+1,0xb9ad98,16,6,2,.4);popNum(e.x,e.y+e.h+.6,'Contro il muro!','crit');hzHit(e,L.dmg,-L.dir,{kb:4,ky:5,hs:.4});}}}
const _hePry=hitEnemy;hitEnemy=function(e,base,dir,o){const o_=o||{},st=e&&e.stunT>0&&!e.dead,q=e&&e.lancio;if(q&&o_.melee)return false;const r=_hePry.apply(this,arguments);
  if(r&&e&&!e.dead&&!q&&!e.lancio&&base>0&&!o_.env&&!o_.card&&!o_.noCombo&&!G.inAbil&&!COMP.redir&&!lancGrosso(e)&&e.pvp==null&&mosseOn()&&!(MP.redir>=0)){
    if(st&&e.stunT>0)lancia(e,dir,true);
    else if(o_.melee&&P.atk&&P.atk.fin&&!e.elite&&!e.scudoG&&G.enemies.some(x=>x!==e&&!x.dead&&!(x.spawnT>0)&&Math.abs(x.y-e.y)<1.5&&(x.x-e.x)*dir>.4&&(x.x-e.x)*dir<4.5))lancia(e,dir,false);}
  return r;};
// in co-op il volo lo calcola chi ospita: l'ospite dice solo chi ha lanciato, da che parte e con che forza
const _mmPry=mpMsg;mpMsg=function(m,from){if(!m||m.t!=='lan')return _mmPry.apply(this,arguments);if(!MP.host||G.scene!=='tower'||m.f!==G.floor||!mosseOn())return;const e=G.enemies.find(x=>x.id===m.id&&!x.dead);
  if(!e||e.lancio||lancGrosso(e)||m.q&&!(e.stunT>0)||m.dir!==1&&m.dir!==-1)return;lancia(e,m.dir,!!m.q,clamp(+m.d||1,1,weaponDamage()*4));};
