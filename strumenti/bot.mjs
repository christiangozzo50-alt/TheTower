// giocatore simulato: gioca N piani da un punto dato, senza disegnare, e misura vita persa, tempo e morti
import {apri} from './banco.mjs';
const prove=JSON.parse(process.argv[2]);const N=+(process.env.N||3),AB=process.env.AB||0.62;
const b=await apri();await b.p.waitForTimeout(1500);
await b.p.evaluate(()=>{window.__X(`
window.BOT=(()=>{let T=performance.now();const Q=[];const st=window.setTimeout.bind(window);
 window.requestAnimationFrame=()=>0;performance.now=()=>T;window.setTimeout=(f,d)=>{const o={f,t:T+(+d||0),k:1};Q.push(o);return o;};const ct=window.clearTimeout.bind(window);window.clearTimeout=o=>{if(o&&o.k!=null)o.k=0;else ct(o);};
 pixRender=()=>{};updCamera=()=>{};updInterLabels=()=>{};updHud=()=>{};T2.pronta=true;FE.prova=true;T2.piani=200;openNameGate=()=>{};document.getElementById('nameGate').hidden=true;sfx=()=>{};avvScegli=()=>null;openShop=()=>{};
 const se9=spawnEnemy;spawnEnemy=function(){const e=se9.apply(this,arguments),t=window.TAR;if(e&&t&&!e.tar){e.tar=1;const D=e.arch==='dragon',k=Math.max(0,Math.min(1,(G.floor-25)/50)),a=D?t[2]:t[0]*k,b=D?t[3]:t[1]*k;e.dmg*=1-a;e.hp*=1-b;e.maxHp*=1-b;}return e;};const pd0=playerDie;playerDie=function(){if(BOT.imm){BOT.extra=(BOT.extra||0);P.hp=1;return;}return pd0.apply(this,arguments);};
 const passo=()=>{T+=33.3;for(let i=0;i<Q.length;i++)if(Q[i].k&&Q[i].t<=T){const o=Q[i];o.k=0;try{o.f();}catch(e){}}if(Q.length>200)for(let i=Q.length-1;i>=0;i--)if(!Q[i].k)Q.splice(i,1);frame(T);};
 let mossa=0,schiv=0;
 function pensa(ab){clearInput();const F=G.enemies.filter(e=>!e.dead&&e.spawnT<=0);if(G.state==='upgrade'){const i=[0,1,2].find(i=>offered[i]&&/dmg|hp|armor|crit|spd/.test(offered[i].id));pickCard(i==null?0:i);return;}if(G.state==='loot'){closeLoot(true);return;}if(G.state==='pause')resume();if(G.state!=='play')return;
  if(G.cleared){const c=(G.chests||[]).find(c=>!c.open&&!c.fx);if(c&&Math.abs(c.y)<2){if(Math.abs(P.x-c.x)<1)input.usePressed=true;else input[P.x<c.x?'right':'left']=true;return;}if(G.cage&&!G.cage.broken){const x=G.cage.x;if(Math.abs(P.x-x)<1.6){P.face=x>P.x?1:-1;input.atkPressed=true;}else input[P.x<x?'right':'left']=true;return;}input.right=true;if(Math.random()<.02)input.jumpPressed=true;return;}
  if(!F.length){input[P.x<0?'right':'left']=Math.abs(P.x)>4;return;}
  const bend=P.hp<S.maxHp*.55&&(G.pickups||[]).find(p=>!p.done&&p.y<1);
  let t=null,bd=1e9;for(const e of F){const d=Math.abs(e.x-P.x)+(e.fly?Math.max(0,e.y-2)*1.5:0)+(e.hp/e.maxHp);if(d<bd){bd=d;t=e;}}
  const dx=t.x-P.x,ad=Math.abs(dx),per=F.some(e=>(e.warn>.45||e.state==='dive'||e.state==='charge')&&Math.abs(e.x-P.x)<(e.type==='boss'?6:3.4))||(G.projs||[]).some(p=>p.owner==='e'&&Math.hypot(p.x-P.x,p.y-P.y-1)<2.6)||(G.warns||[]).some(w=>Math.abs(w.x-P.x)<(w.w||1.5)/2+.6);
  if(per&&T>schiv){schiv=T+650;if(Math.random()<ab){input.dashPressed=true;input[dx>0?'left':'right']=Math.random()<.6;return;}}
  const gittata=WTYPES[G.weapon.type].cast?7:(WTYPES[G.weapon.type].hit[1]+.3);
  if(bend&&Math.random()<.7){input[P.x<bend.x?'right':'left']=true;return;}
  if(ad>gittata*.85)input[dx>0?'right':'left']=true;else{if(Math.sign(dx)!==P.face&&ad>.2){input[dx>0?'right':'left']=true;}if(P.stam>25){input.atkPressed=true;if(t.y>1.8){input.up=true;if(P.onGround)input.jumpPressed=true;}}}
  if(T>mossa&&ad<4){mossa=T+400;if(P.abilCd<=0)input.abilPressed=true;else if((P.abil2Cd||0)<=0)input.abil2Pressed=true;else if((P.abil3Cd||0)<=0)input.abil3Pressed=true;}}

 // giocatore bravo: schiva quando il colpo sta per arrivare, salta le onde, lascia le zone rosse, si allontana dalla folla quando la schivata e' scarica
 const AT={e:new WeakMap()};let bo={};
 function pensa2(ab){clearInput();if(G.state!=='play'||G.cleared)return pensa(ab);const F=G.enemies.filter(e=>!e.dead&&e.spawnT<=0);if(!F.length)return pensa(ab);
  const px=P.x,py=P.y+1,via=x=>{input[(x>px?'left':'right')]=true;},ver=x=>{input[(x>px?'right':'left')]=true;};
  let min=9,da=0,salta=false;const pronta=(P.dashCd||0)<=0&&P.stam>=20&&P.dashT<=0;
  for(const e of F){const q=AT.e.get(e)||{w:0},w=e.warn||0,rt=Math.max(0,(w-q.w)/.0333);AT.e.set(e,{w,id:w<q.w?{}:q.id||{},rt});const ad=Math.abs(e.x-px),B=e.type==='boss',R=B?(e.state==='stompWind'?4.2:e.state==='tailWind'?5.6:e.state==='breathWind'?9:5):e.type==='brute'||e.type==='minotaur'?4.2:3.2;
   if(w>0&&rt>0&&ad<R+e.w/2&&(e.y<3.2)){const rem=(1-w)/rt;if(rem<min){min=rem;da=e;}}
   const vx=e.vx||0;if(/^(swoop|dive|charge|strike|dash|lunge|leap)/.test(e.state)&&Math.abs(e.y-P.y)<(e.type==='boss'?7:3.6)&&(px-e.x)*vx>0){const rem=Math.max(0,(ad-e.w/2-.4))/Math.max(4,Math.abs(vx));if(rem<min&&ad<9){min=rem;da=e;}}}
  for(const p of G.projs||[]){if(p.owner!=='e'||p.dead)continue;const dx=px-p.x,dy=py-(p.y+(p.h||0)/2),vv=p.vx*p.vx+p.vy*p.vy;if(vv<1)continue;const t=(dx*p.vx+dy*p.vy)/vv;if(t<0||t>.6)continue;const cx=p.x+p.vx*t-px,cy=p.y+p.vy*t+(p.g?-.5*p.g*t*t:0)-P.y;if(Math.abs(cx)<.9&&cy>-.9&&cy<2.4){if(p.kind==='shock'){if(t<.28)salta=true;continue;}const t2=Math.max(0,t-1.25/Math.sqrt(vv));if(t2<min){min=t2;da=p;}}}
  const wa=(G.warns||[]).find(w=>!w.done&&Math.abs(w.x-px)<(w.w||1.5)/2+.75);
  if(salta&&P.onGround){if(!bo.s||T>bo.s){bo.s=T+500;if(Math.random()<ab){input.jumpPressed=true;input.jumpHeld=true;}}}
  if(min<.12&&pronta){if(bo.d!==da){bo.d=da;bo.t=T;if(Math.random()<ab){input.dashPressed=true;if(da.state==='breathWind'||da.owner||Math.abs(da.vx||0)>6||Math.random()<.5)ver(da.x);else via(da.x);return;}}}
  if(da&&da.owner&&min<.45&&!pronta&&P.onGround&&(!bo.j||T>bo.j)){bo.j=T+500;if(Math.random()<ab){input.jumpPressed=true;input.jumpHeld=true;via(da.x);return;}}
  if(da&&!da.owner&&Math.abs(da.vx||0)>12&&min<.35&&!pronta&&P.onGround){input.jumpPressed=true;input.jumpHeld=true;ver(da.x);return;}
  const D=G.boss&&G.boss.arch==='dragon'&&!G.boss.dead?G.boss:null;
  if(D&&D.state==='breath'){const dietro=D.x-D.face*3.4;if((px-D.x)*D.face>-1){if(Math.abs(px-D.x)<9&&Math.abs(px-D.x)<6)ver(dietro);else via(D.x);if(pronta&&Math.random()<ab*.3)input.dashPressed=true;return;}}
  if(wa){const l=wa.x>px;input[l?'left':'right']=true;if(wa.max-wa.t<.16&&pronta&&Math.random()<ab)input.dashPressed=true;return;}
  if(min<.5&&!pronta&&(P.dashCd||0)>min&&!da.owner){via(da.x);if(P.onGround&&Math.random()<.1)input.jumpPressed=true;return;}
  const vic=F.filter(e=>Math.abs(e.x-px)<3.4&&e.y<3),cen=vic.reduce((a,e)=>a+e.x,0)/(vic.length||1);
  const benda=P.hp<S.maxHp*.75&&(G.pickups||[]).find(p=>!p.done&&p.y<1);if(benda&&Math.abs(benda.x-px)<16&&(P.hp<S.maxHp*.5||vic.length<2)){ver(benda.x);return;}
  if(vic.length>=4&&!pronta&&!P.atk){via(cen);return;}
  // in mezzo alla folla si combatte dal bordo
  let t=null,bd=1e9;for(const e of F){const d=Math.abs(e.x-px)+(e.fly?Math.max(0,e.y-2)*1.5:0)+(e.hp/e.maxHp);if(d<bd){bd=d;t=e;}}
  const dx=t.x-px,ad=Math.abs(dx),git=WTYPES[G.weapon.type].cast?8:(WTYPES[G.weapon.type].hit[1]+.2+t.w*.35);
  if(ad>git*.9)ver(t.x);else{if(Math.sign(dx)!==P.face&&ad>.2)ver(t.x);if(P.stam>32){input.atkPressed=true;if(t.y>1.8){input.up=true;if(P.onGround||P.vy<2&&Math.random()<.2){input.jumpPressed=true;input.jumpHeld=true;}}}}
  if(T>mossa&&ad<4.5){mossa=T+350;if(P.abilCd<=0)input.abilPressed=true;else if((P.abil2Cd||0)<=0)input.abil2Pressed=true;else if((P.abil3Cd||0)<=0)input.abil3Pressed=true;}}
 return {async gioca(o){window.__fr=window.__fr||Object.fromEntries(Object.keys(TYPES).map(k=>[k,TYPES[k].from]));if(o.f<=100)for(const k in TYPES)TYPES[k].from=o.solo&&!/^(slime|guard|bat|mage)$/.test(k)?999:window.__fr[k];const ci=CLASSES.findIndex(c=>c.id===o.c);UNL.u[o.c]=true;torreVai(o.f>100?2:1,true);if(o.ferro!=null)CLASSES[ci].ferro=o.ferro;setClass(ci);const p=prog(o.c);p.lv=o.lv;p.xp=0;const n=o.lv-1;p.alloc={dmg:Math.min(99,Math.round(n*.45)),hp:Math.round(n*.35),arm:Math.round(n*.1),crit:Math.round(n*.1)};p.pts=0;if(o.alloc)p.alloc=Object.assign({},o.alloc);
   INV.items.length=0;for(const k in INV.eq)delete INV.eq[k];const E=INV.eq[o.c]={},gf=o.gf||o.f;for(const k of ['elmo','corazza','guanti'])if(o.r>=0)E[k]=invAdd(makeGear(k,o.r,gf)).id;E.weapon=invAdd(makeWeapon(CLASSES[ci].weapon,o.rw!=null?o.rw:Math.max(0,o.r),gf,0)).id;
   if(o.up)for(const k in E)upMetti(itemById(E[k]).w||itemById(E[k]).g,o.up);window.TAR=o.t||null;const R={piani:[],morto:0};for(const q of Q)q.k=0;Q.length=0;G.won=false;BOT.imm=o.imm!==0;MP.live=()=>false;G.state='menu';PAR.via=true;try{startRun();}finally{PAR.via=false;}startFloor(o.f);G.fade=0;G.fadeTarget=0;
   if(o.carte){for(const [k,n] of Object.entries(o.carte)){const u=UPG.find(u=>u.id===k);for(let i=0;i<n;i++){u.apply();G.lv[k]=(G.lv[k]||0)+1;}}P.hp=S.maxHp;}
   R.hp=S.maxHp;R.arm=+S.armor.toFixed(2);R.dan=Math.round(weaponDamage());let f=G.floor,t0=G.time,h0=P.hp,per=0,last=P.hp,fr=0,e0=null;
   while(R.piani.length<(o.n||3)&&fr<o.lim){fr++;(o.bravo?pensa2:pensa)(o.ab);{const pd=playerDie;}passo();if(P.hp<last)per+=last-P.hp;if(o.imm!==0&&!P.dead){P.hp=S.maxHp;}last=P.hp;if(!e0&&G.enemies.length)e0=1;
     if(G.boss&&!G.boss.dead)R.boss=+(G.boss.hp/G.boss.maxHp).toFixed(2);if(G.boss)R.visto=1;if(R.visto&&(G.state==='win'||G.won)){R.vinto=1;R.perso=+(per/S.maxHp).toFixed(2);R.t=Math.round(G.time-t0);break;}if(P.dead||G.state==='over'){R.morto=G.floor;R.cosi=per;break;}
     if(G.floor!==f){R.piani.push([f,+(per/S.maxHp).toFixed(2),Math.round(G.time-t0)]);f=G.floor;t0=G.time;per=0;if(o.cura){P.hp=Math.min(S.maxHp,P.hp+S.maxHp*o.cura);last=P.hp;}}
     if(fr%120===0)await new Promise(r=>st(r,0));}
   if(fr>=o.lim)R.fermo=[G.floor,G.state,G.enemies.filter(e=>!e.dead).map(e=>e.type+':'+Math.round(e.x)+','+Math.round(e.y)).slice(0,4),G.queue.length,Math.round(P.x),G.cleared];return R;}};})();1`);});
for(const o of prove){const A=[];for(let i=0;i<N;i++){const r=await b.p.evaluate(o=>window.BOT.gioca(o),Object.assign({ab:+AB,n:3,lim:16000},o));A.push(r);}
  const pf=A.flatMap(a=>a.piani.map(x=>x[1])),tm=A.flatMap(a=>a.piani.map(x=>x[2])),m=a=>a.length?(a.reduce((x,y)=>x+y,0)/a.length).toFixed(2):'-';
  console.log(JSON.stringify({o:[o.nome,o.c,'f'+o.f,'lv'+o.lv,'r'+o.r].join(' '),hp:A[0].hp,arm:A[0].arm,dan:A[0].dan,perso:m(pf),sec:m(tm),morti:A.map(a=>a.morto),vinti:A.filter(a=>a.vinto).length,persoD:A.map(a=>a.perso),tD:A.map(a=>a.t),restaBoss:A.map(a=>a.vinto?0:a.boss),cosi:A.map(a=>+(a.cosi/a.hp).toFixed(1)),piani:A.map(a=>a.piani.length),fermo:A.find(a=>a.fermo)?.fermo}));}
console.log([...new Set(b.err)].filter(x=>!/Canvas2D|404|ninja/.test(x)).slice(0,6));await b.chiudi();
