/* =========================================================
   COMANDI E LOTTA
   1) tasti "in anticipo": se premi attacco, schivata o abilità un attimo prima che sia possibile, parte appena può
   2) i nemici attaccano a turno: in mezzo alla folla i colpi si leggono e si possono schivare
   3) frecce ai bordi: chi sta per colpirti da fuori schermo si vede
   4) la telecamera guarda un po' avanti nella direzione in cui corri
   5) vita bassa: bordo che pulsa e battito
   ========================================================= */
/* ---------- 1 · tasti in anticipo ---------- */
const BUF={atk:0,dash:0,a1:0,a2:0,a3:0,dir:null};
const bufClear=()=>{BUF.atk=BUF.dash=BUF.a1=BUF.a2=BUF.a3=0;BUF.dir=null;};
const _upBuf=updPlayer;
updPlayer=function(dt){const fight=G.scene==='tower'&&!G.safe&&!P.dead&&G.state==='play';
  if(!fight){bufClear();return _upBuf(dt);}
  const lv=prog(G.cls.id).lv;
  // schivata: il tasto resta valido 0,16 s
  const dashOk=P.dashCd-dt<=0&&P.dashT<=0&&!P.dragon;
  if(input.dashPressed)BUF.dash=dashOk?0:0.16;else if(BUF.dash>0){BUF.dash-=dt;if(dashOk){input.dashPressed=true;BUF.dash=0;}}
  // attacco: 0,2 s, e ricorda la direzione scelta sul telefono
  const atkOk=P.atkCd-dt<=0&&!P.dragon&&P.dashT<=0&&!(P.spinT>0)&&!(P.chargeT>0);
  if(input.atkPressed){if(atkOk)BUF.atk=0;else{BUF.atk=0.2;BUF.dir=input.atkDir;}}
  else if(BUF.atk>0){BUF.atk-=dt;if(atkOk){input.atkPressed=true;if(BUF.dir&&!input.atkDir)input.atkDir=BUF.dir;BUF.atk=0;BUF.dir=null;}}
  // abilità quasi ricaricate: 0,25 s
  for(const [b,p,c,need] of [['a1','abilPressed','abilCd',0],['a2','abil2Pressed','abil2Cd',LV_ABIL2],['a3','abil3Pressed','abil3Cd',LV_ABIL3]]){if(lv<need)continue;
    const left=(P[c]||0)-dt;if(input[p]){BUF[b]=left>0&&left<=0.25?0.3:0;if(BUF[b])input[p]=false;}else if(BUF[b]>0){BUF[b]-=dt;if(left<=0){input[p]=true;BUF[b]=0;}}}
  return _upBuf(dt);};

/* ---------- 2 · attacchi a turno ---------- */
// quanti nemici normali possono caricare un colpo insieme: 3 all'inizio, 5 dal piano 40 in su. Vita, danni e numero non cambiano.
const turnMax=()=>3+Math.floor(PF(G.floor)/20);
const TURN={n:0,last:-9};
const isReady=e=>e.warn>0||e.state==='wind'||e.state==='fade';
const _ueTurn=updEnemy;
updEnemy=function(e,dt){
  if(e.type!=='boss'&&!G.horde&&!G.pvp&&!isReady(e)&&e.cd-dt<=0&&e.type!=='imp'&&e.type!=='slime'){
    let n=0;for(const o of G.enemies)if(o!==e&&!o.dead&&o.type!=='boss'&&isReady(o))n++;
    if(n>=turnMax()||G.time-TURN.last<0.12)e.cd=dt+0.05+Math.random()*0.15;}
  const was=isReady(e);const r=_ueTurn(e,dt);if(!was&&isReady(e)&&e.type!=='boss')TURN.last=G.time;return r;};

/* ---------- 3 · pericoli fuori schermo ---------- */
const EDGE=[];for(let i=0;i<4;i++){const d=document.createElement('div');d.className='edge-warn';d.hidden=true;d.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12 8 4v5H3v6h5v5z"/></svg>';document.body.appendChild(d);EDGE.push(d);}
const edgeV=new THREE.Vector3();
function edgeTick(){let k=0;
  if(G.scene==='tower'&&G.state==='play'&&!P.dead&&!G.safe&&!G.killcam&&!(G.finT>0)&&!(G.event==='buio')){
    const live=G.enemies.filter(e=>!e.dead&&!(e.spawnT>0)&&e.pvp==null),few=live.length>0&&live.length<=3&&!G.queue.length,L=[];
    for(const e of live){edgeV.set(e.x,e.y+e.h*0.5,0).project(camera);const off=Math.abs(edgeV.x)>1.02;if(!off)continue;
      const hot=e.warn>0&&Math.abs(e.x-P.x)<18;if(hot||few)L.push({s:Math.sign(edgeV.x),y:clamp(edgeV.y,-0.55,0.6),hot,d:Math.abs(e.x-P.x)});}
    L.sort((a,b)=>b.hot-a.hot||a.d-b.d);const used=[];
    for(const o of L){if(k>=EDGE.length)break;let y=(1-o.y)/2*innerHeight;if(touchUI())y=Math.min(y,innerHeight*0.45);   // sul telefono sopra i tasti, non dietro
      if(used.some(u=>u.s===o.s&&Math.abs(u.y-y)<34))continue;used.push({s:o.s,y});
      const el=EDGE[k++];el.hidden=false;el.classList.toggle('hot',o.hot);el.classList.toggle('l',o.s<0);el.style.top=y+'px';}}
  for(;k<EDGE.length;k++)if(!EDGE[k].hidden)EDGE[k].hidden=true;}

/* ---------- 4 · sguardo in avanti ---------- */
G.lookX=0;
function lookTick(dt){const on=G.scene==='tower'&&G.state==='play'&&!P.dead&&!G.killcam&&!(G.finT>0)&&!reduced&&!SETTINGS.calm;
  const t=on?clamp(P.vx/Math.max(4,S.speed),-1,1)*(isTouch?2.4:1.4):0;G.lookX+=(t-G.lookX)*damp(dt,Math.abs(t)>Math.abs(G.lookX)?1.7:2.6);}

/* ---------- 5 · vita bassa ---------- */
const LOWH=document.createElement('div');LOWH.id='lowHp';document.body.appendChild(LOWH);let lowT=0;
function lowTick(dt){const k=P.hp/Math.max(1,S.maxHp),on=G.scene==='tower'&&G.state==='play'&&!P.dead&&!G.safe&&k<0.25;
  if(on!==LOWH.classList.contains('on'))LOWH.classList.toggle('on',on);if(!on){lowT=0;return;}
  lowT-=dt;if(lowT<=0){lowT=k<0.12?0.62:0.9;if(audioOk()){note(58,{dur:.13,vol:.16,f2:40});note(52,{dur:.14,vol:.11,f2:36,at:AU.ctx.currentTime+0.17});}}}

const _ucLot=updCamera;updCamera=function(dt){lookTick(dt);_ucLot(dt);edgeTick();lowTick(dt);};

/* ---------- stanze lunghe: chi è lontano si sbriga ----------
   Oltre i 15 metri (quindi fuori dallo schermo) i nemici corrono di più, così il ritmo resta quello di prima. */
const _ueLun=updEnemy;updEnemy=function(e,dt){const k=e.type!=='boss'&&e.state==='move'&&G.scene==='tower'&&!G.pvp&&Math.abs(e.x-P.x)>15?1.5:1;if(k===1)return _ueLun.apply(this,arguments);e.speed*=k;try{return _ueLun.apply(this,arguments);}finally{e.speed/=k;}};
