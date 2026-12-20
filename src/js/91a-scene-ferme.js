/* =========================================================
   DURANTE LE SCENE NESSUNO TI ATTACCA
   Scene: arrivo al piano, entrata del guardiano, rinascita e ogni volta che la telecamera lascia l'eroe per mostrare qualcosa
   (un avvenimento, un campione, il prigioniero, il meteorite). I nemici restano fermi dove sono e niente può ferirti;
   quando la telecamera è tornata sull'eroe passa ancora un attimo, così fai in tempo a vedere dove sei.
   Chi entra in scena proprio in quel momento (campione che atterra, ladro che fa le beffe, giganti che cadono) si muove lo stesso.
   ========================================================= */
const SCF={fine:0,dopo:.8};
const scenaOra=()=>G.scene==='tower'&&!G.pvp&&!G.tutorial&&(G.state==='enter'||G.state==='bossintro'||!!P.rebirth||!!(G.camFocus&&G.camFocus.t>0&&!G.camFocus.sa));
const scenaFerma=()=>scenaOra()||G.scene==='tower'&&!G.pvp&&!G.tutorial&&G.time<SCF.fine;
const _frSf=updFloor;updFloor=function(dt){if(scenaOra())SCF.fine=G.time+SCF.dopo;return _frSf.apply(this,arguments);};
const _enSf=updEnter;updEnter=function(){const r=_enSf.apply(this,arguments);if(G.state==='play')SCF.fine=G.time+SCF.dopo;return r;};
const _fbSf=finishBossIntro;finishBossIntro=function(){const r=_fbSf.apply(this,arguments);SCF.fine=G.time+SCF.dopo;return r;};
const _sfSf=startFloor;startFloor=function(){SCF.fine=0;return _sfSf.apply(this,arguments);};
const _ueSf=updEnemy;updEnemy=function(e,dt){if(e.dead||e.net||e.spawnT>0||e.beffa>0||e.cala||e.vola||!scenaFerma())return _ueSf.apply(this,arguments);
  e.flash-=dt;e.flinch-=dt;e.vx=0;if(e.fly){e.vy=0;return;}e.vy+=GRAV*dt;moveBody(e,dt);};
const _hpSf=hurtPlayer;hurtPlayer=function(){if(!MP.ghost&&scenaFerma())return;return _hpSf.apply(this,arguments);};
