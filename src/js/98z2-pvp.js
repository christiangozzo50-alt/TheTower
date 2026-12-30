
/* =========================================================
   PVP RIFATTO (le regole restano: round, 3 vite a testa, vince chi resta in piedi)
   1) armi pari: contano eroe e bravura. Vita, arma e difesa sono quelle base dell'eroe, le tre mosse sono tutte sbloccate;
      equipaggiamento, livelli e punti si vedono addosso ma non danno vantaggi (PVP_PARI=false per tornare a prima)
   2) colpi: chi li prende viene spinto e stordito davvero, si possono fare serie, ma dopo un terzo di vita persa in fretta scatta il «respiro»
   3) HUD da duello: ritratti, vita con la scia del danno, stamina, vite, ricarica delle tre mosse anche dell'avversario
   4) presentazione coi ritratti, numero del round, K.O. al rallentatore, schermata finale con statistiche, rango e rivincita
   Messaggi: pvphit (d,dir,kb,ky,st,ef,su) · pvpst statistiche · pvpre rivincita. Lo stato (s) porta in più cd: le ricariche.
   ========================================================= */
const PVP_PARI=true,PVK={hp:2.4,dan:.45,crit:1.6,tetto:.36,finestra:1.6,suprema:.36,inv:.14};
const PVS={me:null,altri:{},subiti:[],serie:0,serieT:0,re:new Set(),foto:{},lag:{},ko:null};
const pvStat=()=>({dan:0,colpi:0,ko:0,serie:0,sup:0,sch:0});
/* ---------- armi pari ---------- */
function pvPari(){if(!G.pvp||!PVP_PARI)return;const c=G.cls;Object.assign(S,{maxHp:Math.round(c.hp*PVK.hp),lvDmg:0,rar:1,atkSpd:1,speed:c.speed,armor:Math.min(.18,c.armor),crit:c.crit,stamMax:120,reach:1,dmgMul:1,jump:17,extraJumps:c.jumps,lifesteal:0,lsUp:0,cdMul:.85,stamRegen:52,wave:0});
  if(G.weapon&&!G.weapon.pari){const w=G.weapon,b=makeWeapon(w.type,0,1,0);G.weapon=Object.assign({},w,{dmg:b.dmg,atkSpd:0,crit:0,perk:null,effect:null,cdMul:1,pari:1,reach:0});}}
const _rsPv=resetStats;resetStats=function(){const r=_rsPv.apply(this,arguments);pvPari();return r;};
/* ---------- colpi ---------- */
const _hePv=hitEnemy;hitEnemy=function(e,base,dir,o){if(!e||e.pvp==null)return _hePv.apply(this,arguments);o=o||{};if(e.dead||e.spawnT>0||!(base>0)||G.state!=='play')return false;const R=MP.players.get(e.pvp);
  if(!R||R.dead||(PV.lives[e.pvp]||0)<=0||R.invul>0||R.dashT>0||R.dragon)return false;if(R.shieldT>0){popNum(e.x,e.y+e.h+.3,'Parato','info');sfx('block');burst(e.x-dir*.4,e.y+1.2,0x7fc8ff,8,4,1);return false;}
  const crit=!!o.crit||Math.random()<S.crit+(o.critBonus||0),su=G.inAbil&&G.abSlot===3?1:0;let d=base*(crit?PVK.crit:1)*PVK.dan;const mh=R.mh||260;d=Math.max(1,Math.round(Math.min(d,mh*PVK.suprema)));
  popNum(e.x,e.y+e.h+.3,String(d),crit||su?'crit':'');burst(e.x-dir*.1,e.y+1.1,crit?0xffb347:0xff5d67,crit?14:8,7,2);fxSlash(e.x,e.y+1.1,.3,crit?0xffd27a:0xffffff,crit?1.1:.8,0,rand(-.7,.7),.18);
  if(o.melee){G.hitstop=Math.max(G.hitstop,crit?.075:.05);sfx((WSND[G.weapon.type]||{}).hit||'hit');}else sfx('hit');if(crit)shake(.18);
  PV.dmg+=d;const M=PVS.me;if(M){M.dan+=d;M.colpi++;if(su&&!PVS.supT){M.sup++;PVS.supT=1;setTimeout(()=>{PVS.supT=0;},2500);}PVS.serie=G.time-PVS.serieT<1.4?PVS.serie+1:1;PVS.serieT=G.time;M.serie=Math.max(M.serie,PVS.serie);}
  arEsulta(crit||su?.35:.10);MP.send({t:'pvphit',to:e.pvp,from:MP.myPid,d,dir:dir<0?-1:1,fx:r2(P.x),kb:r2(clamp(Math.abs(o.kb==null?5:o.kb),0,14)),ky:r2(clamp(o.ky||0,0,13)),st:r2(clamp(o.stun||0,0,1)),ef:o.effect||'',su});return true;};
function pvSubisci(m){const d0=+m.d;if(!G.pvp||P.dead||G.state!=='play'||!Number.isFinite(d0)||d0<=0)return;if(PV.teams[m.from]!=null&&PV.teams[m.from]===PV.teams[MP.myPid])return;
  if(P.dashT>0||P.dragon||P.invul>0){if(P.dashT>0&&PVS.me)PVS.me.sch++;return;}if(P.shieldT>0){popNum(P.x,P.y+2.3,'Parato','info');sfx('block');return;}
  const d=Math.max(1,Math.round(Math.min(d0,S.maxHp*PVK.suprema)*(1-Math.min(.5,S.armor+(P.bearT>0?.2:0))))),dir=m.dir<0?-1:1,kb=clamp(+m.kb||5,0,14),ky=clamp(+m.ky||0,0,13),st=clamp(+m.st||0,0,1);
  PV.lastBy=m.from;P.hp-=d;P.invul=PVK.inv;P.kbT=.12+Math.min(.42,st*.30+(m.su?.18:0));P.hurtT=.25;P.vx=dir*(3+kb*.8);if(ky>0||!P.onGround)P.vy=Math.max(4,ky*.85);P.atk=null;P.punchT=0;P.spinT=0;
  if(/gelo|slow/.test(m.ef)&&P.slowT<=0)P.slowT=1.1;
  shake(m.su?.6:.22);popNum(P.x,P.y+2.1,'-'+d,'hurt');burst(P.x,P.y+1,0xe0434f,10,6,2);sfx('hurt');padRumble(m.su?.8:.35);G.hitstop=Math.max(G.hitstop,.04);{const h=$('hurt');h.style.transition='none';h.style.opacity=.8;requestAnimationFrame(()=>{h.style.transition='opacity .35s';h.style.opacity=0;});}arEsulta(.12);
  const t=G.time;PVS.subiti=PVS.subiti.filter(q=>t-q[0]<PVK.finestra);PVS.subiti.push([t,d]);if(PVS.subiti.reduce((a,q)=>a+q[1],0)>S.maxHp*PVK.tetto&&P.hp>0){PVS.subiti=[];P.invul=1.05;P.kbT=.1;P.dashCd=0;P.stam=Math.max(P.stam,60);popNum(P.x,P.y+2.9,'Respiro!','info');fxRing(P.x,P.y+1,0,0x7ff0e4,2.4,.4,true);}
  if(P.hp<=0){P.hp=0;playerDie();}}
/* ---------- ritratti ---------- */
const pvInfo=pid=>{const me=pid===MP.myPid,R=me?null:MP.players.get(pid),id=me?G.cls.id:R&&R.c;return {me,R,id,cls:CLASSES.find(c=>c.id===id),sk:me?skinOf(G.cls.id):R&&R.sk||0,sv:me?varOf(G.cls.id):R&&R.sv||'',nome:PV.names[pid]||(me?MP.name():pName(pid))};};
function pvFoto(pid,grande){const I=pvInfo(pid);if(!I.cls)return '';const k=[I.id,I.sk,I.sv,grande?1:0].join('.');if(PVS.foto[k])return PVS.foto[k];const n=I.id+(I.sk||0);if(EV.on&&!EV.dati.has(n)&&!EV.no.has(n)){evCarica(n).then(()=>{pvpHud();});return '';}
  try{const R=buildSkin(I.cls,I.sk);poseShop(R,I.cls);if(I.sv&&I.sv!=='base')recolor(R.root,I.sv);R.root.rotation.y=PV.teams[pid]===0||PV.teams[pid]===undefined?.55:-.55;const q=grande?{cx:0,cy:1.32,h:1.75,dist:9}:{cx:0,cy:1.62,h:.86,dist:9},u=psURL(psShot(R.root,grande?300:96,grande?330:96,q,false));disposeObj(R.root);return PVS.foto[k]=u;}catch(e){console.warn('ritratto',e);return '';}}
/* ---------- HUD ---------- */
const pvIco=(c,n)=>c&&c[SLOT[n].k]?svg(c[SLOT[n].k].icon):'';
function pvCarta(pid){const I=pvInfo(pid),t=PV.teams[pid],L=PV.lives[pid]||0,f=pvFoto(pid);return `<div class="pvc t${t}${I.me?' me':''}${L<=0?' via':''}" data-pid="${pid}"><div class="pvc-f">${f?`<img src="${f}" alt="">`:''}</div><div class="pvc-c"><div class="pvc-n"><b>${esc(I.nome)}</b><span>${I.cls?esc(I.cls.name):''}</span></div>
  <div class="pvc-hp"><i class="lag"></i><i class="fill"></i></div>${I.me?'<div class="pvc-st"><i></i></div>':''}<div class="pvc-r"><span class="pvc-v" aria-label="Vite: ${L}">${[0,1,2].map(i=>`<i class="${i<L?'viva':''}"></i>`).join('')}</span><span class="pvc-a">${[1,2,3].map(n=>`<i data-n="${n}">${pvIco(I.cls,n)}<u></u></i>`).join('')}</span></div></div></div>`;}
let pvKey='';
pvpHud=function(){if(!PV.on)return;const rows=Object.keys(PV.teams).map(Number).sort((a,b)=>a-b),k=JSON.stringify([rows.map(p=>[p,PV.teams[p],PV.lives[p],(I=>[I.id,I.sk,I.sv,I.nome,!!pvFoto(p)])(pvInfo(p))]),PV.round,PV.mode]);if(k===pvKey&&$('pvpHud').firstChild)return;pvKey=k;document.body.classList.add('in-pvp');
  $('pvpHud').className='m'+PV.mode;$('pvpHud').innerHTML=`<div class="pvs s0">${rows.filter(p=>PV.teams[p]===0).map(pvCarta).join('')}</div><div class="pvm"><small>Round</small><b>${Math.max(1,PV.round||1)}</b><span>${esc(ARENA&&ARENA.T?ARENA.T.name:'')}</span></div><div class="pvs s1">${rows.filter(p=>PV.teams[p]===1).map(pvCarta).join('')}</div>`;pvBarre(0);};
function pvBarre(dt){const H=$('pvpHud');for(const el of H.querySelectorAll('.pvc')){const pid=+el.dataset.pid,I=pvInfo(pid),mh=I.me?S.maxHp:(I.R&&I.R.mh)||1,hp=(PV.lives[pid]||0)<=0||(I.me?P.dead:I.R&&I.R.dead)?0:I.me?P.hp:I.R?(I.R.hp==null?mh:I.R.hp):mh,q=clamp(hp/mh,0,1);let l=PVS.lag[pid];if(l==null||q>l)l=q;else l=Math.max(q,l-dt*(.25+(l-q)*1.2));PVS.lag[pid]=l;
    const F=el._f||(el._f=[el.querySelector('.fill'),el.querySelector('.lag'),el.querySelector('.pvc-st i'),[...el.querySelectorAll('.pvc-a u')]]);const s=q.toFixed(3)+l.toFixed(3);if(el._s!==s){el._s=s;F[0].style.transform=`scaleX(${q})`;F[1].style.transform=`scaleX(${l})`;el.classList.toggle('poca',q>0&&q<.28);}
    if(F[2])F[2].style.transform=`scaleX(${clamp(P.stam/S.stamMax,0,1).toFixed(2)})`;const cd=I.me?[P.abilCd,P.abil2Cd,P.abil3Cd].map((v,i)=>I.cls?clamp((v||0)/(I.cls[SLOT[i+1].k].cd*(S.cdMul||1)),0,1):0):(I.R&&I.R.pcd)||[0,0,0];F[3].forEach((u,i)=>{const v=(+cd[i]||0).toFixed(2);if(u._v!==v){u._v=v;u.style.height=v*100+'%';u.parentNode.classList.toggle('ok',v<=0.001);}});}}
let pvHT=0;const _uhPv=updHud;updHud=function(){const r=_uhPv.apply(this,arguments);if(G.pvp&&PV.on){const t=performance.now();const dt=Math.min(.1,(t-pvHT)/1000);if(dt>.028){pvHT=t;if((PVS.hudN=(PVS.hudN||0)+1)%12===0)pvpHud();pvBarre(dt);}}return r;};
{const _ms=mpMyState;mpMyState=function(){const m=_ms.apply(this,arguments);if(G.pvp&&G.cls){const c=G.cls;m.cd=[['ability',P.abilCd],['ability2',P.abil2Cd],['ability3',P.abil3Cd]].map(([k,v])=>r2(clamp((v||0)/(c[k].cd*(S.cdMul||1)),0,1)));}return m;};
 const _mr=mpRecvState;mpRecvState=function(pid,m){const r=_mr.apply(this,arguments),R=MP.players.get(pid);if(R){R.sk=m.sk;R.sv=m.sv;if(Array.isArray(m.cd))R.pcd=m.cd.slice(0,3);}return r;};}
/* ---------- presentazione ---------- */
let pvVk='';
vsRender=function(T){const rows=Object.keys(PV.teams).map(Number),k=JSON.stringify(rows.map(p=>[p,PV.teams[p],pvInfo(p).id,pvInfo(p).nome,!!pvFoto(p,true)]));if(k===pvVk&&$('pvpVs').firstChild)return;const primo=!$('pvpVs').firstChild||!$('pvpVs').classList.contains('on');pvVk=k;
  const carta=pid=>{const I=pvInfo(pid),f=pvFoto(pid,true),r=I.me?RATING.r:null;return `<div class="vsp${I.me?' me':''}">${f?`<img src="${f}" alt="">`:'<div class="vsp-x"></div>'}<div class="vsp-n"><b>${esc(I.nome)}</b><span>${I.cls?esc(I.cls.name):'…'}${r!=null?` · ${tierOf(r)}`:''}</span></div></div>`;},sq=t=>rows.filter(p=>PV.teams[p]===t).sort((a,b)=>a-b).map(carta).join('');
  $('pvpVs').innerHTML=`<div class="vsl t0${primo?'':' fermo'}">${sq(0)}</div><div class="vsl t1${primo?'':' fermo'}">${sq(1)}</div><div class="vsx"><i></i><b>VS</b></div><div class="vsa"><small>${PV.mode==='1v1'?'1 contro 1':'2 contro 2'}</small><b>${esc(T.name)}</b><span>Armi pari · 3 vite a testa</span></div>`;};
const _pbPv=pvpBegin;pvpBegin=function(m){PVS.re.clear();$('pvpEnd').hidden=true;$('pvpEnd').classList.remove('pronta');for(const el of document.querySelectorAll('.pvp-rank'))el.remove();Object.assign(PVS,{me:pvStat(),altri:{},subiti:[],serie:0,lag:{},ko:null});PV.round=0;PV.down={};pvKey=pvVk='';$('pvpHud').innerHTML='';$('pvpVs').innerHTML='';clearTimeout(PV.fineT);try{arCarica(arTipo(m.mode,m.seed));}catch(e){}return _pbPv.apply(this,arguments);};
const _paPv=pvpArena;pvpArena=function(){PV.intro=true;PV.round=0;if(!PVS.me)PVS.me=pvStat();pvPari();const r=_paPv.apply(this,arguments);pvPari();P.hp=S.maxHp;P.stam=S.stamMax;try{setupAbilUi();}catch(e){}$('toast').classList.remove('show');return r;};
/* ---------- round ---------- */
function pvScritta(t,s,c,ms){const el=$('pvpCount');clearTimeout(PVS.scT);el.hidden=false;el.className=c||'';el.innerHTML=`<b>${t}</b>${s?`<small>${s}</small>`:''}`;void el.offsetWidth;el.classList.add('pop');if(ms)PVS.scT=setTimeout(()=>{el.hidden=true;},ms);}
pvpRound=function(){if(!PV.on)return;clearTimeout(PV.rt);PV.pending=false;PV.down={};PVS.subiti=[];PVS.ko=null;const me=MP.myPid,vivo=(PV.lives[me]||0)>0;pvPari();
  if(vivo){if(P.dead)mpRevive();Object.assign(P,{z:0,hp:S.maxHp,stam:S.stamMax,x:pvpSpawnX(),y:0,vx:0,vy:0,atk:null,dot:null,slowT:0,invul:0,dashT:0,shieldT:0,chargeT:0,spinT:0,punchT:0,rageT:0,bearT:0,regenT:0,dragon:null,plunge:false,kbT:0,abilCd:Math.min(P.abilCd||0,3),abil2Cd:Math.min(P.abil2Cd||0,5)});P.abil3Cd=Math.max(P.abil3Cd||0,PV.round?0:6);P.face=P.x<PVA.c?1:-1;if(hero)hero.root.rotation.z=0;$('deathFx').classList.remove('on');G.deathSlow=0;}
  G.timers=[];for(const z of G.zones||[])z.t=0;for(const p of G.projs)p.dead=true;PVS.lag={};G.state='pvpwait';clearInput();$('touch').hidden=true;showMeds(false);
  if(PV.intro&&!$('pvpVs').classList.contains('out')){pvpHud();return;}PV.intro=false;PV.round=(PV.round||0)+1;pvKey='';pvpHud();
  const lv=Object.keys(PV.lives).filter(k=>PV.lives[k]>0),ult=lv.length&&lv.every(k=>PV.lives[k]===1);let n=3;pvScritta('Round '+PV.round,ult?'Ultima vita per tutti!':vivo&&PV.lives[me]===1?'È la tua ultima vita':'Preparati','titolo');sfx('ui');
  const tick=()=>{if(!PV.on){$('pvpCount').hidden=true;return;}if(n>0){pvScritta(n,'','num');sfx('ui');n--;PV.rt=setTimeout(tick,700);}
    else{pvScritta('Combatti!','','via',750);sfx('slam');sfx('roar');shake(.25);arEsulta(.6);if(G.state==='pvpwait')G.state='play';$('touch').hidden=!isTouch;showMeds(true);canvas.focus();}};PV.rt=setTimeout(tick,1050);};
/* ---------- K.O. ---------- */
function pvKO(pid,by){const I=pvInfo(pid),x=I.me?P.x:I.R?I.R.x:PVA.c,y=I.me?P.y:I.R?I.R.y:0;PVS.ko=pid;G.abilSlow=Math.max(G.abilSlow||0,1.0);G.hitstop=Math.max(G.hitstop,.16);G.camPunch=1.1;shake(.8);arEsulta(1);sfx('boom');burst(x,y+1,0xffffff,40,13,4);burst(x,y+1,PV.teams[pid]===0?0x7ff0e4:0xff9a5a,50,10,4);fxRing(x,y+1,0,0xffffff,5,.6,true);
  pvScritta('K.O.',by!=null&&PV.teams[by]!=null?`<span class="t${PV.teams[by]}">${esc(pvInfo(by).nome)}</span> abbatte <span class="t${PV.teams[pid]}">${esc(I.nome)}</span>`:`<span class="t${PV.teams[pid]}">${esc(I.nome)}</span> è a terra`,'ko',1500);pvpHud();}
const _pdPv=pvpDie;pvpDie=function(){const by=PV.lastBy;_pdPv.apply(this,arguments);$('toast').classList.remove('show');pvKO(MP.myPid,by);};
const _mmPv=mpMsg;mpMsg=function(m,from){if(!m)return;
  if(m.t==='pvphit'){if(MP.host&&m.to!==0){MP.sendTo(m.to,Object.assign(m,{from}));return;}if(MP.host)m.from=from;if(m.to===MP.myPid)pvSubisci(m);return;}
  if(m.t==='pvpst'){const pid=MP.host?from:m.pid;if(MP.host){m.pid=pid;MP.bcast(m,pid);}const o={};for(const k in pvStat())o[k]=Math.max(0,Math.min(99999,Math.round(+m.s[k]||0)));PVS.altri[pid]=o;pvFine();return;}
  if(m.t==='pvpre'){const pid=MP.host?from:m.pid;if(MP.host){m.pid=pid;MP.bcast(m,pid);}PVS.re.add(pid);pvRivincita();return;}
  if(m.t==='pvpdie'){const pid=MP.host?from:m.pid;if(PV.teams[pid]!=null&&m.by===MP.myPid&&PVS.me)PVS.me.ko++;   // prima: se era l'ultima vita, le statistiche partono subito
    const r=_mmPv.apply(this,arguments);if(PV.teams[pid]!=null){$('toast').classList.remove('show');if(m.by!=null||PV.on)pvKO(pid,m.by);}return r;}
  return _mmPv.apply(this,arguments);};
/* ---------- fine della sfida ---------- */
const PV_RANGHI=[[0,'Bronzo','#c98a5a'],[1100,'Argento','#c8d0dc'],[1250,'Oro','#ffd27a'],[1400,'Diamante','#7fe8ff'],[1600,'','']];
function pvFine(){const box=$('pvpList');if(!box||$('pvpEnd').hidden||PVS.win==null)return;const rows=Object.keys(PV.teams).map(Number),vin=rows.filter(p=>PV.teams[p]===PVS.win),mio=vin.includes(MP.myPid)?MP.myPid:vin[0],D=PVS.me||pvStat();
  const st=p=>p===MP.myPid?D:PVS.altri[p],V=[['dan','Danni inflitti'],['colpi','Colpi a segno'],['serie','Serie più lunga'],['sup','Mosse supreme a segno'],['sch','Colpi schivati'],['ko','Abbattuti']],r=RATING.r,o=PVS.rOld==null?r:PVS.rOld,i=Math.max(0,PV_RANGHI.findIndex((q,j)=>r<(PV_RANGHI[j+1]||[1e9])[0])),A=PV_RANGHI[i],B=PV_RANGHI[i+1]||PV_RANGHI[4],pc=v=>clamp((v-A[0])/(B[0]-A[0]),0,1)*100;
  box.innerHTML=`<div class="pf"><div class="pf-e t${PVS.win}">${mio!=null&&pvFoto(mio,true)?`<img src="${pvFoto(mio,true)}" alt="">`:''}<b>${vin.map(p=>esc(pvInfo(p).nome)).join(' e ')||'Nessuno'}</b><small>${vin.length>1?'vincono':'vince'} la sfida</small></div>
   <div class="pf-t"><table><thead><tr><th></th>${rows.map(p=>`<th class="t${PV.teams[p]}${p===MP.myPid?' me':''}">${esc(pvInfo(p).nome)}</th>`).join('')}</tr></thead><tbody>${V.map(([k,n])=>{const L=rows.map(p=>st(p)?st(p)[k]:null),mx=Math.max(...L.map(v=>v||0));return `<tr><th>${n}</th>${L.map(v=>`<td class="${v&&v===mx&&rows.length>1?'su':''}">${v==null?'…':v}</td>`).join('')}</tr>`;}).join('')}</tbody></table>
   <div class="pf-r" style="--rc:${A[2]}"><div><b>${A[1]}</b><span>${r} punti <em class="${r>=o?'piu':'men'}">${r>=o?'+':''}${r-o}</em></span></div><div class="pf-b"><i style="width:${pc(r)}%"></i></div><small>${B[1]&&i<3?`${B[0]-r} punti per ${B[1]}`:'Sei al rango più alto'}${tierOf(o)!==tierOf(r)?' · <b>nuovo rango!</b>':''}</small></div></div></div>`;for(const el of document.querySelectorAll('.pvp-rank'))el.remove();}
{const b=document.createElement('button');b.className='big';b.id='pvpRe';b.textContent='Rivincita';$('pvpBack').before(b);$('pvpBack').className='ghost';b.onclick=()=>{if(PVS.re.has(MP.myPid)||!MP.live())return;sfx('ui');PVS.re.add(MP.myPid);MP.send({t:'pvpre',pid:MP.myPid});pvRivincita();};}
function pvRivincita(){const b=$('pvpRe'),pids=Object.keys(PV.teams).map(Number),viva=MP.live()&&pids.every(p=>p===MP.myPid||MP.players.has(p)),n=pids.filter(p=>PVS.re.has(p)).length,io=PVS.re.has(MP.myPid);b.disabled=!viva||io;b.textContent=!viva?'Avversario uscito':io?`In attesa… ${n}/${pids.length}`:n?`Rivincita (${n}/${pids.length})`:'Rivincita';
  if(MP.host&&viva&&n===pids.length&&G.state==='pvpend'&&!PVS.riparte){PVS.riparte=true;const g={t:'pvpgo',mode:PV.mode,seed:(Math.random()*1e9)|0,teams:PV.teams,names:PV.names};setTimeout(()=>{PVS.riparte=false;if(!MP.live())return;MP.bcast(g);pvpBegin(g);},700);}}
const _pePv=pvpEnd;pvpEnd=function(win){const was=PV.on;if(was){PVS.win=win;PVS.rOld=RATING.r;clearTimeout(PV.vsT);}const r=_pePv.apply(this,arguments);if(!was)return r;try{MP.send({t:'pvpst',pid:MP.myPid,s:PVS.me||pvStat()});}catch(e){}
  $('pvpList').innerHTML='';const mio=win===pvpTeamOf(MP.myPid);setTimeout(()=>pvScritta(mio?'Vittoria!':'Sconfitta','',mio?'vinto':'perso',1500),250);const E=$('pvpEnd');E.style.visibility='hidden';
  setTimeout(()=>{E.style.visibility='';pvFine();pvRivincita();E.classList.add('pronta');},1750);return r;};
const pvEsci=()=>{document.body.classList.remove('in-pvp');$('pvpCount').hidden=true;$('pvpEnd').style.visibility='';PVS.re.clear();};
const _ecPv=enterCellar;enterCellar=function(){const era=G.pvp;pvEsci();const r=_ecPv.apply(this,arguments);if(era||G.weapon&&G.weapon.pari){try{applyLoadout();setupAbilUi();}catch(e){}}return r;};
{const _md=mpDrop;mpDrop=function(){const r=_md.apply(this,arguments);if(G.state==='pvpend')pvRivincita();return r;};const _pg=mpPlayerGone;mpPlayerGone=function(){const r=_pg.apply(this,arguments);if(G.state==='pvpend')pvRivincita();return r;};}
if(window.__T)Object.assign(window.__T,{PVS,pvSubisci,pvKO});
/* ---------- inquadratura (la chiama updCamera, 12): i duellanti stanno sempre nello schermo e non si guarda oltre i muri dell'arena ---------- */
let pvZ=0;function pvInq(rap,dist){if(!ARENA||!ARENA.L)return;const L=[P.x];let su=P.y;for(const [pid,R] of MP.players)if(PV.teams[pid]!=null&&(PV.lives[pid]||0)>0&&Number.isFinite(R.x)){L.push(R.x);su=Math.max(su,R.y||0);}
  const a=Math.min(...L),b=Math.max(...L),z=clamp(((b-a)/2+4.2)/rap,dist*.62,dist*1.02),lim=Math.max(0,(PVA.r-PVA.l)/2+3.2-z*rap),x=clamp((a+b)/2,PVA.c-lim,PVA.c+lim),y=2.6+z*.10+Math.max(0,su-3)*.35;dPos.set(x,y,z);dLook.set(x,y-(touchUI()?1.7:.9),0);}

/* ---------- i nomi sopra la testa hanno il colore della squadra ---------- */
{const _pt=mpPlaceTags;mpPlaceTags=function(){document.body.classList.toggle('pvfine',G.state==='pvpend');if(G.pvp&&G.scene==='tower')for(const [pid,R] of MP.players)if(R.tag&&PV.teams[pid]!=null){const c=PV.teams[pid]===0?'#7ff0e4':'#ff9a54';if(R.tagC!==c+'p'){R.tagC=c+'p';R.tag.style.setProperty('--mc',c);}}return _pt.apply(this,arguments);};}
