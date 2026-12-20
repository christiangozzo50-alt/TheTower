/* =========================================================
   GUARDIANI PIÙ TOSTI: le mosse sono le stesse, ma durano di più, picchiano un po' più forte, respirano meno
   e sotto un terzo di vita entrano in «Ultima furia»: a volte attaccano con la mossa dopo senza fermarsi. Ogni attacco resta annunciato.
   La durezza cresce: poca al piano 5 e al 10, dove arriva chi ha appena cominciato, piena dal 25. I nemici normali non cambiano.
   ========================================================= */
const gtK=f=>clamp((PD(f)-5)/20,0,1);   // 0 al piano 5, piena dal 25
const GT={hp:f=>f>=TOP_FLOOR?1.25:1.1+.4*gtK(f),dmg:f=>1+.15*gtK(f),ritmo:f=>.03+.08*gtK(f),furia:1/3,catena:.45};
const gtOn=e=>e&&e.type==='boss'&&!G.horde&&!G.pvp&&!G.tutorial;
const _seGt=spawnEnemy;spawnEnemy=function(t,o){const e=_seGt.apply(this,arguments);if(gtOn(e)&&!(MP.live()&&!MP.host)&&!e.gt){e.gt=1;const k=GT.hp(G.floor);e.hp*=k;e.maxHp*=k;e.dmg*=GT.dmg(G.floor)*(e.arch==='dragon'?.78:1);   // il Drago picchia meno: un eroe vestito come si deve regge sempre almeno un colpo
 }return e;};
const _ubGt=updBoss;updBoss=function(e,dt,dir,dist){if(!gtOn(e)||e.spawnT>0||e.arch==='dragon')return _ubGt.apply(this,arguments);
  const f=e.hp<e.maxHp*GT.furia,st=e.state;e.t+=dt*(GT.ritmo(G.floor)+(f?.1:0));
  if(f&&!e.furiaGt){e.furiaGt=1;sfx('roar');shake(.5);popNum(e.x,e.y+e.h+1,'Ultima furia!','crit');burst(e.x,e.y+e.h*.5,0xff4a2a,50,9,4,.3);fxRing(e.x,.1,0,0xff4a2a,5,.6);fxRing(e.x,e.y+e.h*.5,0,0xff4a2a,3,.5,true);}
  const r=_ubGt.apply(this,arguments);
  if(f&&G.floor>5){if(Math.random()<dt*9)burst(e.x+rand(-e.w/2,e.w/2),e.y+rand(.2,e.h),0xff5a2a,1,1,2.4,-.35);
    if(e.state!==st&&(e.state==='rest'||e.state==='recover')){if(!e.catGt&&Math.random()<GT.catena){e.catGt=1;e.rec=Math.min(e.rec||.8,.12);}else e.catGt=0;}
    else if(e.state==='move'&&st!=='move'&&e.catGt)e.t=Math.max(e.t,.62);}
  return r;};
