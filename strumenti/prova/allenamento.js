/* SOLO PROVA PRIVATA: una sfida contro il computer, per provare arene, HUD e mosse da soli. L'avversario è finto: manda gli stessi messaggi che manderebbe un altro telefono. */
{const AL={on:false,o:null},EA=['cavaliere','samurai','berserker','lanciere','paladino','assassino','negromante','monaco'];let vecchi=null;
 const nuovo=(o,t)=>Object.assign(o,{x:7,y:0,vx:0,vy:0,f:-1,hp:o.mh,atk:null,dead:false,stun:0,ht:0,iv:.6,da:0,pensa:.5,acd:.6,cd:[2,4,6],colpi:[],t:t||0});
 const parte=(modo)=>{if(AL.on||G.state!=='cellar')return;const id=EA.filter(e=>e!==G.cls.id)[Math.random()*(EA.length-1)|0],c=CLASSES.find(c=>c.id===id);AL.on=true;AL.dif=modo;AL.o=nuovo({id,c,mh:Math.round(c.hp*PVK.hp)});AL.round=0;
  vecchi={send:MP.send,bcast:MP.bcast,sendTo:MP.sendTo,on:MP.on,host:MP.host,conns:MP.conns,myPid:MP.myPid};MP.finta=true;MP.on=true;MP.host=true;MP.myPid=0;MP.conns=[{pid:1,c:{open:true,send(){},close(){}}}];
  MP.send=MP.bcast=m=>riceve(m);MP.sendTo=(p,m)=>riceve(m);mpPlayer(1).name='Computer';Promise.all([evCarica(id+'0'),ankCarica(id)]).catch(()=>0).then(()=>{stato();pvpBegin(msg());});};
 const msg=()=>({t:'pvpgo',mode:'1v1',seed:(Math.random()*1e9)|0,teams:{0:0,1:1},names:{0:MP.name(),1:'Computer'}});
 const fine=()=>{if(!vecchi)return;Object.assign(MP,vecchi);vecchi=null;MP.finta=false;AL.on=false;for(const R of MP.players.values())mpRemoveHero(R);MP.players.clear();};
 const _pq=pvpQuit;pvpQuit=function(){const era=AL.on;const r=_pq.apply(this,arguments);if(era)fine();return r;};
 function riceve(m){const o=AL.o;if(!m||!AL.on)return;if(m.t==='pvpgo'){PVGO.ack.add(1);return;}
  if(m.t==='pvpre'){setTimeout(()=>AL.on&&mpMsg({t:'pvpre',pid:1},1),900);return;}
  if(m.t==='pvphit'&&m.to===1&&!o.dead&&!(o.iv>0||o.da>0)){o.hp-=m.d*.94;o.ht=.25;o.iv=.14;o.stun=.14+Math.min(.42,(m.st||0)*.3+(m.su?.18:0));o.vx=(m.dir<0?-1:1)*(3+m.kb*.8);if(m.ky>0)o.vy=Math.max(4,m.ky*.85);o.atk=null;o.colpi=o.colpi.filter(q=>o.t-q[0]<1.6);o.colpi.push([o.t,m.d]);
   if(o.colpi.reduce((a,q)=>a+q[1],0)>o.mh*PVK.tetto){o.colpi=[];o.iv=1.05;}if(o.hp<=0){o.hp=0;o.dead=true;stato();const l=Math.max(0,(PV.lives[1]||1)-1);mpMsg({t:'pvpdie',pid:1,lives:l,by:0},1);}}}
 function stato(){const o=AL.o,s=mpMyState();Object.assign(s,{pid:1,x:r2(o.x),y:r2(o.y),z:0,vx:r2(o.vx),vy:r2(o.vy),f:o.f,g:o.terra?1:0,d:o.dead?1:0,hp:Math.round(o.hp),mh:o.mh,ft:0,sr:0,lt:0,da:r2(Math.max(0,o.da)),ht:r2(Math.max(0,o.ht)),iv:r2(Math.max(0,o.iv)),sh:0,rg:0,br:0,dr:null,ch:0,sp:0,th:0,kd:0,ct:0,c:o.id,sk:0,sv:'',w:[o.c.weapon,3,0,''],ws:1,atk:o.atk,cd:o.cd.map((v,i)=>r2(clamp(v/12,0,1)))});
  for(const k of ['mn','mo','mt','md','fa','fe','dv','de','pe','au','sv'])delete s[k];if(o.mn){s.mn=o.mn;o.mn=null;}mpMsg(s,1);}
 const colpo=(o,d,x)=>{if(P.dead||G.state!=='play'||o.dead)return;const dir=P.x>=o.x?1:-1;mpMsg(Object.assign({t:'pvphit',to:0,from:1,dir,fx:r2(o.x),ef:''},d),1);};
 let tm=0;
 const _at=arenaTick;arenaTick=function(dt){const r=_at.apply(this,arguments);if(AL.on)try{tick(dt);}catch(e){console.warn('allenamento',e);}return r;};
 function tick(dt){const o=AL.o,gio=G.state==='play'&&!P.dead,R=MP.players.get(1);if(!PV.on)return;if(PV.round!==AL.round){AL.round=PV.round;nuovo(o,o.t);if(PV.round<=1)o.cd=[2,4,6];}
  o.t+=dt;for(const k of ['stun','ht','iv','da','pensa','acd'])o[k]-=dt;for(let i=0;i<3;i++)o.cd[i]=Math.max(0,o.cd[i]-dt);const f=AL.dif;
  if(o.atk){o.atk.t+=dt;const A=o.atk;if(!A.fatto&&A.t>=A.wind){A.fatto=1;const dx=P.x-o.x;if(Math.abs(dx)<(WTYPES[o.c.weapon].range||2)+.7&&Math.abs(P.y-o.y)<1.9&&(dx*o.f>-.3))colpo(o,{d:o.dan*PVK.dan*f*(1+.25*((o.n||0)%3===2)),kb:5,ky:0,st:0});}if(A.t>=A.wind+A.act+A.rec)o.atk=null;}
  if(gio&&!o.dead&&!(o.stun>0)){const dx=P.x-o.x,ad=Math.abs(dx),sp=(o.c.speed||7)*.86,reach=(WTYPES[o.c.weapon].range||2)+.2;if(!(o.da>0)){if(!o.atk)o.f=dx>=0?1:-1;o.vx=o.atk?o.vx*.8:ad>reach?o.f*sp:o.vx*.6;}
   if(o.pensa<=0){o.pensa=lerp(.42,.16,f);if(ad<5.2&&!o.atk){const L=[2,1,0].filter(i=>o.cd[i]<=0&&(i===2?ad<4.5:ad<3.4));if(L.length&&Math.random()<.35+.3*f){mossa(o,L[0]);return;}}
    if(o.terra&&(P.y>o.y+1.6&&Math.random()<.6||Math.random()<.04))o.vy=17;if(P.atk&&ad<3&&Math.random()<.22*f&&o.da<=-1){o.da=.2;o.vx=(Math.random()<.5?-1:1)*17;}}
   if(ad<reach&&Math.abs(P.y-o.y)<1.8&&o.acd<=0&&!o.atk&&!(o.da>0)){o.n=(o.n||0)+1;ghostRun(R,()=>{P.atk=null;P.combo=o.n%3;P.comboT=1;startAttack(true);const A=P.atk;if(A){const a={};for(const k of AKEYS)if(A[k]!==undefined)a[k]=A[k];a.t=0;o.atk=a;}});o.dan=o.dan||makeWeapon(o.c.weapon,0,1,0).dmg;o.acd=lerp(.75,.34,f);}}
  else if(!(o.stun>0))o.vx*=.85;
  o.vy-=46*dt;o.x=clamp(o.x+o.vx*dt,G.bounds.left+.6,rightBound(P)-.6);const g=groundAt(o.x,o.y+.15);o.y+=o.vy*dt;o.terra=false;if(o.y<=g&&o.vy<=0){o.y=g;o.vy=0;o.terra=true;}
  tm+=dt;if(tm>.045){tm=0;stato();}}
 function mossa(o,i){const n=i+1,ab=o.c[['ability','ability2','ability3'][i]],T=SUP[ab.id];o.cd[i]=ab.cd*.85+2;o.acd=.9;o.vx*=.3;o.mn=[ab.id,(o.mc=(o.mc||0)+1),0];stato();mpMsg({t:'afx',pid:1,n,id:ab.id},1);
  const vic=(r)=>Math.abs(P.x-o.x)<r&&Math.abs(P.y-o.y)<3.2;
  if(i===2&&T){const t=T.t||.9;later(t,()=>{if(o.dead)return;o.mn=['f_'+ab.id,(o.mc=(o.mc||0)+1),0];});later(t+T.h,()=>vic(T.r)&&colpo(o,{d:AL.o.mh*.30*(.7+.3*AL.dif),kb:11,ky:9,st:.6,su:1}));}
  else later(.38,()=>vic(3.4)&&colpo(o,{d:(o.dan||16)*PVK.dan*(i?2.6:2)*AL.dif,kb:7,ky:4,st:.2}));}
 const st=document.createElement('style');st.textContent='#pvS{position:fixed;left:50%;bottom:calc(96px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:60;display:flex;gap:6px}#pvS button{min-height:38px;padding:6px 14px;background:#0f2a2c;color:#7ff0e4;border:2px solid #7ff0e4;font:700 14px system-ui,sans-serif;cursor:pointer}#pvS[hidden]{display:none}';document.head.appendChild(st);
 const D=document.createElement('div');D.id='pvS';D.hidden=true;D.innerHTML='<button data-d=".65">Sfida il computer · facile</button><button data-d="1.1">Tosta</button>';document.body.appendChild(D);D.onclick=e=>{const b=e.target.closest('button');if(b){D.hidden=true;parte(+b.dataset.d);}};
 setInterval(()=>{D.hidden=G.state!=='cellar'||nearInter&&nearInter.id!=='online'||P.x<20||AL.on||!!G.tutorial||SALA.on;},400);window.__AL={AL,parte};}
/* SOLO PROVA PRIVATA: la ruota è già aperta e il tempo si può mandare avanti */
{if((STATS.best||0)<5)STATS.best=5;oraChiedi=async()=>{if(!ORA.ok){ORA.s=Date.now();ORA.p=performance.now();ORA.ok=true;}return true;};oraChiedi();const b=document.createElement('button');b.textContent='Prova: +30 minuti';b.style.cssText='position:fixed;left:16px;bottom:12px;z-index:99999;min-height:36px;padding:6px 12px;background:#0f2a2c;color:#7ff0e4;border:2px solid #7ff0e4;font:700 13px system-ui,sans-serif';b.hidden=true;document.body.appendChild(b);b.onclick=()=>{ORA.prova+=18e5;ruoFirma='';ruoGiorno();ruoDisegna();};setInterval(()=>{b.hidden=G.state!=='ruota'||RUO.fase!=='';},300);}
