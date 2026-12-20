import {apri} from './banco.mjs';const b=await apri({w:1000,h:560});await b.p.waitForTimeout(2500);
console.log(await b.X(`(()=>{let T=performance.now();const rf=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;performance.now=()=>T;pixRender=()=>{};openNameGate=()=>{};sfx=()=>{};avvScegli=()=>null;playerDie=()=>{};ntip=()=>{};openUpgrade=()=>{G.upPending=false;};planHazards=()=>[];
 const R=[];PROG.cavaliere={lv:80,xp:0,pts:0,alloc:{},x2:1};setClass(0);G.state='menu';startRun();
 let av=[],colpi=[];const aa=altAccendi;altAccendi=function(o,rem,rosso){const r=aa.apply(this,arguments);if(r)av.push([G.time,rosso,o.type||o.kind||'zona',rem]);return r;};
 const hp=hurtPlayer;hurtPlayer=function(d,fx){if(!(P.invul>0))colpi.push(G.time);return hp.apply(this,arguments);};
 const passo=()=>{T+=16.7;frame(T);};
 for(const [t,f,ds] of [['guard',30,2],['knight',30,2.2],['shade',40,4],['brute',40,2.8],['imp',30,5],['fungus',30,3],['scorpion',45,2.8],['minotaur',70,3.2],['minotaur',70,11],['bat',30,5],['wraith',30,5],['spider',30,4],['gargoyle',30,4],['slime',10,4],['mage',30,8],['archer',30,9],['eye',60,9],['salamander',50,5],['shaman',50,9],
   ['boss',10],['boss',15],['boss',25],['boss',60],['boss',85],['boss',100]]){
  startFloor(f);G.fade=0;G.fadeTarget=0;G.queue=[];for(let i=0;i<150&&G.state!=='play';i++)passo();G.queue=[];for(const e of [...G.enemies]){e.dead=true;scene.remove(e.parts.root);}G.enemies=[];G.solids=[];G.state='play';G.bi=null;
  P.x=0;P.y=0;P.vx=0;const e=spawnEnemy(t,{x:ds||6});e.elite=false;e.hp=e.maxHp=1e12;e.spawnT=0;e.cd=.3;av=[];colpi=[];const N=t==='boss'?2600:1400;
  for(let i=0;i<N;i++){S.maxHp=P.hp=1e12;P.dot=null;P.slowT=0;P.kbT=0;if(t!=='boss'||f!==100)P.x=clamp(P.x,-3,3);G.queue=[];if(G.state!=='play'&&G.state!=='cine')G.state='play';passo();if(e.dead)break;}
  const ok=[];let persi=0;for(const c of colpi){const a=av.filter(a=>a[0]<=c+.001&&c-a[0]<.75).pop();if(a)ok.push(c-a[0]);else persi++;}const falsi=av.filter(a=>!colpi.some(c=>c>=a[0]-.02&&c-a[0]<.75)).length;ok.sort((x,y)=>x-y);
  R.push([t+(t==='boss'?' '+f+' '+(e.def&&e.def.arch):ds>10?' carica':''),'colpi '+colpi.length,'avvisati '+ok.length,'senza '+persi,'a vuoto '+falsi,'anticipo '+(ok.length?ok[0].toFixed(2)+'-'+ok[ok.length>>1].toFixed(2)+'-'+ok[ok.length-1].toFixed(2):'-'),'rossi '+av.filter(a=>a[1]).length].join(' | '));}
 return R.join('\\n');})()`));console.log(b.err.filter(x=>!/Canvas2D|404/.test(x)).slice(0,8));await b.chiudi();
