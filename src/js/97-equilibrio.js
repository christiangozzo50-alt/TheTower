/* =========================================================
   COMBATTERE CON LA TESTA
   1) avviso: poco prima che un colpo arrivi si accende una stella gialla (schivala: schivata perfetta) o un punto esclamativo rosso
      (colpo ad area: spostati). Un anello si chiude e tocca la stella proprio quando il colpo arriva. Si spegne dalle impostazioni.
   2) equilibrio: guardiani, élite, bruti e minotauri hanno una seconda barra gialla. Scende con schivate perfette, contrattacchi e colpi vari;
      vuota, il nemico crolla a terra e per un po' prende il 50% di danno in più.
   3) colpi vari: ripetere sempre la stessa mossa rende meno, alternarle rende di più. Nei primi dieci piani non c'è penalità.
   In co-op l'equilibrio lo tiene chi ospita (messaggio 'eq' e due numeri in fondo alla fotografia dei nemici).
   ========================================================= */
const CB={e:null,src:null,rosso:false,zona:false,inAtk:false,dopo:0,ult:9};
const cbOn=()=>G.scene==='tower'&&!G.pvp;
/* ---------- equilibrio ---------- */
const eqTipo=e=>!e||e.pvp!=null||G.pvp||isThief(e)?null:e.type==='boss'?{k:.42,reg:6,ferma:2.8,imm:8}:e.type==='brute'||e.type==='minotaur'||e.champ?{k:.8,reg:12,ferma:2.4,imm:5}:e.elite?{k:1.1,reg:14,ferma:2.2,imm:4}:null;
const eqOspite=()=>MP.live()&&!MP.host;
const cbFermo=e=>e.type==='boss'||!TYPES[e.type]?'move':TYPES[e.type].fly?'hover':'move';
function eqTogli(e,n){if(!(n>0)||e.dead)return;const T=eqTipo(e);if(!T)return;if(eqOspite()){if(e.net)MP.send({t:'eq',f:G.floor,id:e.id,n:r2(n)});return;}
  if(e.brk>0||e.eqImm>0||e.spawnT>0)return;e.eq=(e.eq==null?100:e.eq)-n*T.k;e.eqT=0;if(e.eq<=0)eqRompi(e,T);}
function eqRompi(e,T){if(e.vanish||e.state==='trans'){e.eq=1;return;}   // mentre svanisce o cambia fase non può cadere: cade al colpo dopo
  Object.assign(e,{eq:0,brk:T.ferma,stunT:Math.max(e.stunT||0,T.ferma),warn:0,act:null,pull:null,t:0,hitstun:0,state:cbFermo(e),vx:-(e.face||1)*2.5,landT:.25});eqFesta(e);}
function eqFesta(e){sfx('eqRotto');shake(.4);G.hitstop=Math.max(G.hitstop,.12);popNum(e.x,e.y+e.h+1,'Equilibrio spezzato!','crit');fxRing(e.x,e.y+e.h*.5,.2,0xffe27a,2.2+e.w*.6,.45,true);burst(e.x,e.y+e.h*.6,0xffe27a,34,8,4,.3);padRumble(.6);}
function cbStordisci(e,s){if(e.dead||e.type==='boss')return;if(eqOspite()){if(e.net)MP.send({t:'eq',f:G.floor,id:e.id,st:s});return;}if(e.phased||e.state==='fuse')return;e.stunT=Math.max(e.stunT||0,s);e.warn=0;e.state=cbFermo(e);e.t=0;e.cd=Math.max(e.cd||0,.6);}
const _mmCb=mpMsg;mpMsg=function(m,from){if(!m||m.t!=='eq')return _mmCb.apply(this,arguments);if(!MP.host||G.scene!=='tower'||m.f!==G.floor)return;const e=G.enemies.find(x=>x.id===m.id&&!x.dead);if(!e)return;if(+m.st>0)cbStordisci(e,Math.min(1.2,+m.st));if(+m.n>0)eqTogli(e,Math.min(60,+m.n));};
// numeri da mandare agli ospiti e a chi guarda
const eqFoto=e=>eqTipo(e)?[Math.max(0,Math.round(e.eq==null?100:e.eq)),e.brk>0?1:0]:[100,0];
function eqLeggi(e,a){const b=!!a[31];if(b&&!e.brk)eqFesta(e);e.eq=a[30]==null?100:a[30];e.brk=b?1:0;}
const _ueCb=updEnemy;updEnemy=function(e,dt){const era=CB.e;CB.e=e;try{
    if(!(e.spawnT>0)&&!e.net){if(e.eqImm>0)e.eqImm-=dt;
      if(e.brk>0){e.brk-=dt;if(e.fly&&e.y>.42)e.y=Math.max(.4,e.y-13*dt);if(e.brk<=0){const T=eqTipo(e);e.brk=0;e.eq=100;e.eqImm=T?T.imm:4;}}
      else if(e.eq<100&&(e.eqT=(e.eqT||0)+dt)>3.5){const T=eqTipo(e);e.eq=Math.min(100,e.eq+(T?T.reg:12)*dt);}}
    const t0=e.t,s0=e.state,r=_ueCb.apply(this,arguments);if(e.state===s0)altAllunga(e,t0);return r;}finally{CB.e=era;}};
// le raffiche già partite si fermano quando il guardiano crolla
const _bsCb=bkSeq;bkSeq=function(e,n,gap,fn){return _bsCb(e,n,gap,i=>{if(!(e.brk>0))fn(i);});};
/* ---------- colpi vari ---------- */
const VAR={q:[],k:1,t:0},VAR_K=[1,1.15,1.1,1,.92,.86,.8],VAR_P={nl:5,sl:7,dl:8,ul:8,na:7,sa:7,da:10,ua:7};
const varPrincipiante=()=>PD(G.floor)<=10;
function varSegna(id){if(!cbOn()){VAR.k=1;return;}if(G.time-VAR.t>4)VAR.q.length=0;VAR.t=G.time;VAR.q.push(id);if(VAR.q.length>6)VAR.q.shift();let k=VAR_K[VAR.q.filter(x=>x===id).length];if(VAR.q.length<3||varPrincipiante()&&k<1)k=VAR.q.length<3?1:Math.max(1,k);VAR.k=k;
  if(k<=.86)ntip('vario','Cambia colpo','Se ripeti sempre la stessa mossa fai meno danno. Alterna colpi in alto, in basso, in corsa e in aria: fai fino al 15% di danno in più.');}
const _saCb=startAttack;startAttack=function(v){const r=_saCb.apply(this,arguments);if(!v&&P.atk)varSegna(P.atk.mv);return r;};
const _usCb=useSlot;useSlot=function(n){const k=SLOT[n]&&SLOT[n].cd,c=k?P[k]:0,r=_usCb.apply(this,arguments);if(k&&P[k]>0&&!(c>0))varSegna('ab'+n);return r;};
const _uaCb=updAttack;updAttack=function(){CB.inAtk=true;try{return _uaCb.apply(this,arguments);}finally{CB.inAtk=false;}};
const _spCb=spawnProj;spawnProj=function(o){if(o&&o.owner==='e'&&CB.e)o.src=CB.e;
  if(o&&o.owner==='p'&&CB.inAtk&&!G.inAbil&&!MP.ghost&&cbOn()&&P.atk&&P.atk.casted&&typeof o.dmg==='number'){o.dmg*=VAR.k;
    if(P.pdT>0){P.pdT=0;o.dmg*=3;o.ctr=1;popNum(P.x,P.y+2.7,'Contrattacco!','crit');shake(.25);}}   // anche chi combatte da lontano ha il suo contrattacco
  return _spCb.apply(this,arguments);};
const _heCb=hitEnemy;hitEnemy=function(e,base,dir,o){if(!e||!cbOn()||e.pvp!=null||typeof base!=='number')return _heCb.apply(this,arguments);o=o||{};
  let w=o.env?18:o.card||o.noCombo?1.2:G.inAbil?7:4;if(o.melee&&!G.inAbil&&P.atk&&!o.card&&!o.env&&!o.noCombo){base*=VAR.k;w=(VAR_P[P.atk.mv]||5)+(P.atk.fin?4:0)+(P.pdT>0?18:0);if(VAR.k>1)w*=1.2;else if(VAR.k<1)w*=.7;}
  if(e.brk>0)base*=1.5;const r=_heCb.call(this,e,base,dir,o);if(r&&!e.dead)eqTogli(e,w);return r;};
/* ---------- da chi arriva il colpo, e schivata perfetta ---------- */
const cbArea=e=>e&&(e.type==='imp'||e.type==='brute'||e.type==='fungus'&&e.mode==='puff'||e.arch==='dragon'&&e.state==='stompWind');
function cbDa(fx){CB.rosso=CB.zona;if(CB.e){CB.rosso=CB.rosso||!!cbArea(CB.e);return CB.e;}
  for(const p of G.projs)if(p.owner==='e'&&(Math.abs(p.x-p.vx-fx)<.01||p.kind==='meteor'&&Math.abs(p.x-fx)<.01)){if(p.kind==='meteor')CB.rosso=true;return p.src||G.boss;}
  let b=null,bd=1.2;for(const e of G.enemies){const d=Math.abs(e.x-fx);if(!e.dead&&d<bd){bd=d;b=e;}}return b;}
const _hpCb=hurtPlayer;hurtPlayer=function(d,fx,eff){if(MP.redir>=0||MP.ghost||!cbOn())return _hpCb.apply(this,arguments);const s=CB.src,r=CB.rosso;CB.src=cbDa(fx);
  try{if(CB.dopo>0&&!(P.dashT>0)&&P.pdDash!==P.dashN&&G.state==='play'&&!P.dead&&!(P.invul>0)&&!(P.shieldT>0)){P.pdDash=P.dashN;perfectDodge(fx);return;}   // un soffio di tolleranza a fine scatto
    return _hpCb.apply(this,arguments);}finally{CB.src=s;CB.rosso=r;}};
const _pdCb=perfectDodge;perfectDodge=function(fx){const e=CB.src;if(CB.rosso){popNum(P.x,P.y+2.6,'Schivato','info');return;}_pdCb.apply(this,arguments);P.invul=Math.max(P.invul,.55);altSpegni(true);   // il resto della combo non ti prende
  if(!e||e.dead)return;if(eqTipo(e))eqTogli(e,e.type==='boss'?36:42);else if(Math.abs(e.x-P.x)<5)cbStordisci(e,1);};
// in co-op chi ospita avvisa l'ospite che il colpo lo ha mancato mentre scattava
function cbOspite(fx){if(CB.ult>.4||P.pdDash===P.dashN||P.dead||G.state!=='play')return;P.pdDash=P.dashN;CB.src=cbDa(fx);try{perfectDodge(fx);}finally{CB.src=null;CB.rosso=false;}}
const _uwCb=updWarns;updWarns=function(){CB.zona=true;try{return _uwCb.apply(this,arguments);}finally{CB.zona=false;}};
// conta il momento in cui premi: se scatti quando un colpo sta per arrivarti addosso (entro PD_W secondi) è perfetta, anche se lo scatto ti porta già fuori portata
const PD_W=.20;
function cbScatto(){if(!cbOn()||G.state!=='play'||P.dead||P.pdT>1.5)return;let b=null,m=PD_W;for(const e of G.enemies)if(!e.dead&&e._fra!=null&&e._fra<=m){m=e._fra;b=e;}for(const p of G.projs)if(!p.dead&&p._fra!=null&&p._fra<=m){m=p._fra;b=p;}
  if(!b)return;P.pdDash=P.dashN;CB.rosso=false;CB.src=b.owner?b.src||G.boss:b;try{perfectDodge(b.x);}finally{CB.src=null;}}
/* ---------- suoni ---------- */
Object.assign(SFX,{avviso(){note(1760,{type:'triangle',dur:.10,vol:.075,f2:2400});note(3520,{type:'sine',dur:.06,vol:.02});},avvisoR(){note(300,{type:'square',dur:.16,vol:.055,f2:215,lp:1400});note(450,{type:'triangle',dur:.12,vol:.05,f2:320});},
  eqRotto(){hiss({dur:.35,vol:.22,f:2600,f2:500,q:.7});note(196,{type:'square',dur:.32,vol:.12,f2:70,lp:1600});note(988,{type:'triangle',dur:.45,vol:.07,f2:740});}});
/* ---------- avviso ---------- */
const avvisoOn=()=>SETTINGS.avviso!==false;
// L: quanto prima del colpo si accende la stella. TW: nessuna carica dura meno di così, se no la stella non farebbe in tempo
const ALT={L:.55,TW:.62,pool:[],ult:-9,zT:-9};
{const st=new THREE.Shape();for(let i=0;i<8;i++){const a=i*Math.PI/4+Math.PI/2,r=i%2?.17:.78;st[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r);}
  const ex=new THREE.Shape();ex.moveTo(-.17,.70);ex.lineTo(.17,.70);ex.lineTo(.10,-.18);ex.lineTo(-.10,-.18);const pt=new THREE.Shape();pt.moveTo(-.14,-.36);pt.lineTo(.14,-.36);pt.lineTo(.14,-.64);pt.lineTo(-.14,-.64);
  ALT.geo=[new THREE.ShapeGeometry(st),new THREE.ShapeGeometry([ex,pt]),new THREE.RingGeometry(.90,1,40)];for(const g of ALT.geo)g.userData.keep=true;
  const M=c=>{const m=new THREE.MeshBasicMaterial({color:c,transparent:true,depthTest:false,depthWrite:false});m.userData.keep=true;return m;};
  for(let i=0;i<4;i++){const g=new THREE.Group(),c=M(0xffffff),k=M(0x1a0d06),r=M(0xffffff),a=new THREE.Mesh(ALT.geo[0],c),b=new THREE.Mesh(ALT.geo[0],k),q=new THREE.Mesh(ALT.geo[2],r);b.position.z=-.01;b.scale.setScalar(1.32);b.renderOrder=60;a.renderOrder=61;q.renderOrder=59;for(const x of [a,b,q]){x.userData.skipOl=true;g.add(x);}g.visible=false;scene.add(g);ALT.pool.push({g,a,b,q,c,r,on:false});}}
function altSpegni(soloGialli){for(const s of ALT.pool)if(s.on&&!(soloGialli&&s.rosso)){s.on=false;s.g.visible=false;}}
function altAccendi(o,rem,rosso,k){if(G.time-ALT.ult<.09)return false;const s=ALT.pool.find(x=>!x.on);if(!s||ALT.pool.filter(x=>x.on).length>=3)return false;ALT.ult=G.time;
  Object.assign(s,{on:true,o,rem:Math.max(.05,rem),tot:Math.max(.12,rem),t:0,rosso,k:k||1});s.a.geometry=s.b.geometry=ALT.geo[rosso?1:0];s.c.color.setHex(rosso?0xff4a30:0xffe14a);s.r.color.setHex(rosso?0xff4a30:0xfff3b0);sfx(rosso?'avvisoR':'avviso');
  if(rosso)ntip('avviso-r','Punto esclamativo rosso','È un colpo che prende tutta la zona: allontanati o salta via. Lo scatto ti salva, ma qui non dà la schivata perfetta.');
  else ntip('avviso','Stella gialla: schiva!','Un nemico sta per colpirti. Quando l\'anello si chiude sulla stella premi Schivata: se passi attraverso il colpo è una schivata perfetta e il tuo prossimo attacco è un contrattacco. L\'avviso si può spegnere dalle impostazioni.');
  return true;}
// tra quanto un nemico in corsa o in picchiata arriva addosso all'eroe
function altArriva(e,alto){const x1=P.x-P.w/2-e.w/2,x2=P.x+P.w/2+e.w/2,y1=P.y-e.h,y2=P.y+P.h;for(let t=0;t<.66;t+=.03){const x=e.x+(e.vx||0)*t,y=Math.max(0,e.y+(e.vy||0)*t+(e.fly?0:.5*GRAV*t*t));if(x>x1&&x<x2&&(alto||y>y1&&y<y2))return t;}return null;}
// cariche allungate: il tempo della carica scorre più piano, così il gesto si vede tutto e il colpo parte dopo
const altT=T=>Math.max(T,ALT.TW),altCarica=e=>{switch(e.type){case 'guard':return .5;case 'bat':return .45;case 'wraith':return .55;case 'shade':return .38;case 'knight':case 'gargoyle':return .6;case 'spider':return e.mode==='web'?null:.4;case 'scorpion':return e.mode==='claw'?.45:null;case 'fungus':return e.mode==='puff'?.6:null;}return null;};
function altAllunga(e,t0){if(e.dead||e.net||!cbOn())return;const st=e.state||'';let T=null;if(e.type==='boss'){if(!st.endsWith('Wind')||!(e.warn>0)||!(e.t>0)||e.warn>=1)return;const K=e.mv&&e.mv.p===st?altDiretta(e.mv):/^(swipe|combo|dash|tail)/.test(st);if(!K)return;T=e.t/e.warn;}else if(st==='wind')T=altCarica(e);
  if(T==null||T>=ALT.TW)return;const d=e.t-t0;if(d>0&&d<.2)e.t=t0+d*T/ALT.TW;}
// chi tira da vicino: la freccia arriva subito, quindi la stella si accende già mentre prende la mira. [carica, velocità del tiro, da dove parte, portata]
const ALT_T={archer:[.7,17,1,18],mage:[.65,9,1.1,14],shaman:[.8,8,1.1,14],eye:[1,21,1.1,16],salamander:[.7,11.5,1.6,7.5]};
const ALT_W={guard:[.5,2.9],knight:[.6,3.1],shade:[.38,3.2]};
// una mossa dei guardiani che colpisce subito, appena finita la carica (le altre hanno già i loro segni a terra o i loro proiettili)
function altDiretta(m){if(m.dir==null){const s=m.f.toString(),p=L=>Math.min(...L.map(x=>{const i=s.indexOf(x);return i<0?1e9:i;}));const a=p(['bkSwing(','bkDash(','e.act=','hurtPlayer(']),b=p(['bkWarn(','bkLater(','bkJump(','bkHold(','bkSeq(','bkPool(']);m.dir=a<1e9&&a<b;}return m.dir;}
function altFra(e,dt){const dx=P.x-e.x,ax=Math.abs(dx),dy=Math.abs(P.y-e.y),w=e.warn||0,v=w>(e._aw||0)?(w-(e._aw||0))/Math.max(dt,1e-3):0,lento=e.slowT>0?.55:1;e._aw=w;CB.rs=false;
  if(e.type==='boss'){if(e.arch==='dragon'){if(e.state==='stompWind'){CB.rs=true;return ax<4.3&&P.y<2.4?.6-e.t:null;}if(e.state==='tailWind')return ax<5.6?.45-e.t:null;if(e.state==='swoop')return altArriva(e,e.y-P.y<4.5);return null;}
    const st=e.state||'';if((e.act||/^(charge|dash|dive)$/.test(st))&&Math.abs(e.vx)>8)return altArriva(e);if(!(w>0)||!(v>0)||!st.endsWith('Wind'))return null;const K=e.mv&&e.mv.p===st?altDiretta(e.mv):/^(swipe|combo|dash|slam|stomp)/.test(st);return K&&ax<(st==='dashWind'?11:7.2)&&dy<4.5?(1-w)/v+(st==='dashWind'?Math.max(0,ax-3)/22:0):null;}
  const W=ALT_W[e.type];if(W)return e.state==='wind'&&ax<W[1]&&dy<2.4?((1-w)*altT(W[0])+.04)/lento:null;
  const D=ALT_T[e.type];if(D)return e.state==='wind'&&w>0&&e.mode!=='summon'&&ax<D[3]&&(e.type!=='salamander'||dy<1.6)?((1-w)*D[0]+Math.max(0,Math.hypot(ax,e.type==='eye'?P.y+.4-e.y:0)-D[2])/D[1])/lento:null;
  switch(e.type){
  case 'brute':CB.rs=true;return e.state==='wind'&&Math.abs(P.x-e.x-e.face*1.9)<2.3&&P.y-e.y<2.6?(1-w)*.9/lento:null;
  case 'imp':CB.rs=true;return e.state==='fuse'&&ax<2.9&&dy<2.6?(.75-e.t)/lento:null;
  case 'fungus':CB.rs=true;return e.state==='wind'&&e.mode==='puff'&&ax<3.8&&dy<3?(1-w)*altT(.6)/lento:null;
  case 'scorpion':return e.state==='wind'&&e.mode==='claw'&&ax<3.5?((1-w)*altT(.45)+.04)/lento:null;
  case 'minotaur':return e.state==='charge'?altArriva(e):e.state==='wind'&&e.mode==='swing'&&ax<4.2?((1-w)*.7+.05)/lento:null;
  case 'bat':return e.state==='dive'?altArriva(e):e.state==='wind'&&w>0?((1-w)*altT(.45)+Math.max(0,Math.hypot(ax,P.y+1-e.y)-1)/(13*spdMul(G.floor)))/lento:null;
  case 'wraith':return e.state==='dash'?altArriva(e):e.state==='wind'&&w>0?((1-w)*altT(.55)+Math.max(0,Math.hypot(ax,P.y+.6-e.y)-.9)/14)/lento:null;case 'spider':return e.state==='leap'?altArriva(e):e.state==='wind'&&e.mode==='leap'&&w>0?((1-w)*altT(.4)+Math.max(.06,.85*(1-(e.w/2+P.w/2)/Math.max(.5,ax))))/lento:null;
  case 'slime':{if(!e.onGround)return altArriva(e);const d=Math.max(0,ax-e.w/2-P.w/2);return d<2.2&&dy<1.6&&!(e.kbT>0)?Math.max(0,e.hopT)+d/(e.speed*1.7):null;}
  case 'gargoyle':{const g=Math.max(0,(e.y-P.y-1.9)/24);return e.state==='dive'?(ax<e.w/2+.9?g:null):e.state==='wind'&&w>0&&ax<3.2?(1-w)*altT(.6)/lento+g:null;}}
  return null;}
function altTick(dt){const vivo=cbOn()&&G.state==='play'&&!P.dead&&!G.safe&&!G.killcam,on=avvisoOn();if(!vivo){altSpegni();return;}if(!on)altSpegni();
  if(dt>0){for(const e of G.enemies){if(e.dead||e.spawnT>0||e.stunT>0||e.brk>0||e.hitstun>0){e._al=false;e._aw=0;e._fra=null;continue;}const r=altFra(e,dt),rs=CB.rs;e._fra=rs?null:r;if(r==null||r>ALT.L+.12){e._al=false;continue;}if(on&&!e._al&&r<=ALT.L&&r>=.08&&altAccendi(e,r,rs,e.type==='boss'?1.35:1)){e._al=true;if(ALT_T[e.type])e._alP=G.time+.35;}}
    for(const p of G.projs){p._fra=null;if(p.owner!=='e'||p.dead||p.kind==='meteor')continue;const vv=p.vx*p.vx+p.vy*p.vy;if(vv<9)continue;const dx=P.x-p.x,dy=P.y+1-p.y,t=(dx*p.vx+dy*p.vy)/vv;if(t<0||t>.85)continue;
      if(Math.abs(p.x+p.vx*t-P.x)>.8||Math.abs(p.y+p.vy*t-.5*(p.g||0)*t*t-P.y-1)>1.5)continue;const r=Math.max(0,t-(.35+p.w/2+(Math.abs(p.vy)>Math.abs(p.vx)?.6:0))/Math.sqrt(vv));p._fra=r;if(!on||p._al||r>ALT.L-.05)continue;if(r<.13){p._al=true;continue;}const s=p.src||p;if(s._alP>G.time-.5){p._al=true;continue;}if(altAccendi(p,r,false,.8)){p._al=true;s._alP=G.time;}}
    if(on&&G.time-ALT.zT>.6)for(const w of G.warns){const r=w.max-w.t;if(w.done||w.cancel||w._al||r>.80||Math.abs(w.x-P.x)>w.w/2+.35)continue;if(altAccendi(P,r,true,1)){w._al=true;ALT.zT=G.time;break;}}}
  for(const s of ALT.pool){if(!s.on)continue;s.t+=dt;s.rem-=dt;const o=s.o;if(s.rem<-.10||o.dead||o!==P&&(o.stunT>0||o.hitstun>0)){s.on=false;s.g.visible=false;continue;}
    let x,y;if(o===P){x=P.x;y=P.y+3.1;}else if(o.kind&&o.owner){x=o.x;y=o.y;}else{const d=P.x>=o.x?1:-1;x=o.x+d*(o.w*.5+.35);y=Math.min(CEIL-1.2,o.y+o.h+(o.type==='boss'?.1:.45));}
    const u=clamp(s.t/.07,0,1),via=s.rem<0?1+s.rem/.10:1,k=s.k*(u<1?.5+.8*u:1.12+.10*Math.sin(s.t*34))*Math.max(.01,via);s.g.visible=true;s.g.position.set(x,y,1.3);s.g.scale.setScalar(1);s.a.scale.setScalar(k*1.15);s.b.scale.setScalar(k*1.62);
    if(!s.rosso){s.a.rotation.z=s.b.rotation.z=(1-u)*1.2;}else s.a.rotation.z=s.b.rotation.z=0;const q=clamp(s.rem/s.tot,0,1);s.q.visible=s.rem>0;s.q.scale.setScalar(s.k*lerp(.80,2.1,q));s.r.opacity=.95-.5*q;}}
/* ---------- barre e scritte ---------- */
const EQ_M=new THREE.MeshBasicMaterial({color:0xffe14a}),EQ_F=new THREE.MeshBasicMaterial({color:0x2a2008}),EQ_G=new THREE.PlaneGeometry(1.06,.075);EQ_M.userData.keep=EQ_F.userData.keep=EQ_G.userData.keep=true;
const _seCb=syncEnemy;syncEnemy=function(e,dt){const r=_seCb.apply(this,arguments),p=e.parts;if(!p||!p.bar||p.noBar||e.type==='boss')return r;const on=!e.dead&&!!eqTipo(e)&&(e.brk>0||e.eq<100);
  if(on){if(!p.eqB){const g=p.eqB=new THREE.Group(),f=new THREE.Mesh(EQ_G,EQ_F);f.scale.set(1.06,1.5,1);p.eqV=new THREE.Mesh(EQ_G,EQ_M);p.eqV.position.z=.012;f.position.z=.006;g.position.y=-.16;f.userData.skipOl=p.eqV.userData.skipOl=true;g.add(f,p.eqV);p.bar.add(g);}
    p.bar.visible=true;const k=e.brk>0?0:clamp(e.eq/100,0,1);p.eqV.scale.x=Math.max(.001,k);p.eqV.position.x=-(1-k)*.53;}
  if(p.eqB)p.eqB.visible=on;return r;};
{const b=$('bossBar'),d=document.createElement('div');d.className='boss-eq';d.innerHTML='<i></i>';d.setAttribute('aria-hidden','true');b.appendChild(d);const v=document.createElement('em');v.id='comboVar';$('combo').appendChild(v);
  const l=document.createElement('label');l.className='check';l.innerHTML='<input type="checkbox" id="optAvviso"><span>Avviso prima dei colpi nemici</span>';$('optShake').closest('label').before(l);const on=()=>{$('optAvviso').checked=avvisoOn();};
  $('optAvviso').addEventListener('change',()=>{SETTINGS.avviso=$('optAvviso').checked;store.set('settings',SETTINGS);});const _osCb=openSettings;openSettings=function(){const r=_osCb.apply(this,arguments);on();return r;};on();
  const st=document.createElement('style');st.textContent=`.boss-eq{height:6px;margin:3px auto 0;width:72%;background:#1a1408;border:1px solid #4a3a14;overflow:hidden}.boss-eq i{display:block;height:100%;background:#ffe14a;transform-origin:50% 50%}.boss-eq.rotto{border-color:#fff3b0;animation:eqLam .22s steps(2) infinite}.boss-eq.rotto i{background:#fff}
@keyframes eqLam{50%{background:#8a6a1a}}#comboVar{display:block;font-style:normal;font-weight:700;font-size:12px;min-height:1.2em;color:#7ff0e4;text-shadow:1px 1px 0 #000}#comboVar.giu{color:#ff9a7a}@media (max-height:480px){.boss-eq{height:5px;margin-top:2px}}@media (prefers-reduced-motion:reduce){.boss-eq.rotto{animation:none}}`;document.head.appendChild(st);
  const i=d.firstChild;let va='',ea='';const _uhCb=updHud;updHud=function(){const r=_uhCb.apply(this,arguments),B=G.boss;if(B){const x=B.brk>0?1:clamp((B.eq==null?100:B.eq)/100,0,1),k=x.toFixed(3);if(k!==ea){ea=k;i.style.transform=`scaleX(${k})`;}d.classList.toggle('rotto',B.brk>0);}
    const fresco=G.time-VAR.t<1.6&&cbOn(),t=!fresco?'':VAR.k>=1.1?'Colpi vari +'+Math.round((VAR.k-1)*100)+'%':VAR.k<=.92?'Ripetitivo −'+Math.round((1-VAR.k)*100)+'%':'';if(t!==va){va=t;v.textContent=t;v.classList.toggle('giu',VAR.k<1);}return r;};}
const _spwCb=spawnEnemy;spawnEnemy=function(){const e=_spwCb.apply(this,arguments);if(e&&eqTipo(e)&&cbOn()&&!G.tutorial)ntip('equilibrio','Barra gialla: equilibrio','Guardiani e nemici grossi hanno una seconda barra gialla. Scende con schivate perfette, contrattacchi e colpi diversi: quando è vuota crollano e subiscono il 50% di danno in più.');return e;};
const _upCb=update;update=function(dt){const era=P.dashT>0;_upCb.apply(this,arguments);if(P.dashT>0&&!era)cbScatto();if(P.dashT>0){CB.ult=0;CB.dopo=.06;}else{CB.ult+=dt;CB.dopo-=dt;}altTick(dt);};
