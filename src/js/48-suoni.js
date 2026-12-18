/* =========================================================
   SUONI
   1) ogni stanza ha il suo riverbero   2) i rumori arrivano da destra o da sinistra
   3) passi diversi per terreno e armatura   4) colpi a tre strati: scatto, materiale, corpo
   5) sottofondo vivo: gocce, fuoco, catene, vento, pagine…
   ========================================================= */
const ROOM=[[1.3,.20,2600],[1.1,.18,3200],[0.8,.12,2400],[0.9,.12,3000],[2.4,.32,2000],[1.5,.22,2800],[2.0,.28,4600],[1.8,.24,3600],[2.2,.28,3200],[0.7,.09,5200]],ROOM_C=[0.9,.14,2600];   // durata, quantità, brillantezza
const REV={k:'',c:null,w:null};
function revBuild(sec,lp){const c=AU.ctx,n=Math.floor(c.sampleRate*sec*(isTouch?.7:1)),b=c.createBuffer(2,n,c.sampleRate);
  for(let ch=0;ch<2;ch++){const d=b.getChannelData(ch);let y=0;for(let i=0;i<n;i++){const t=i/n,a=1-Math.exp(-6.283*lp*(1-.6*t)/c.sampleRate);y+=((Math.random()*2-1)-y)*a;d[i]=y*Math.pow(1-t,2.6);}
    for(let k=0;k<5;k++){const i=Math.floor(c.sampleRate*(.011+k*.013+ch*.004));if(i<n)d[i]+=.5/(k+1);}}return b;}   // primi rimbalzi sulle pareti
function revTick(){if(!audioOk())return;const R=G.scene==='tower'?ROOM[zoneIndex(G.floor)]:ROOM_C,k=R.join();if(REV.k===k)return;REV.k=k;const c=AU.ctx;
  if(!REV.w){REV.w=c.createGain();REV.w.connect(AU.master);REV.m=c.createGain();REV.m.gain.value=.5;AU.music.connect(REV.m);}
  if(REV.c){try{AU.sfx.disconnect(REV.c);REV.m.disconnect(REV.c);}catch(e){}REV.c.disconnect();}
  REV.c=c.createConvolver();REV.c.buffer=revBuild(R[0],R[2]);AU.sfx.connect(REV.c);REV.m.connect(REV.c);REV.c.connect(REV.w);REV.w.gain.setTargetAtTime(R[1]*2.2,c.currentTime,.1);}
/* posizione: AU.px è il punto della stanza da cui parte il rumore */
const _sfxP=sfx;
sfx=function(n){if(AU.px==null||!audioOk()||!AU.ctx.createStereoPanner)return _sfxP.apply(this,arguments);
  const d=AU.px-camPos.x,p=clamp(d/13,-.85,.85);if(Math.abs(p)<.08)return _sfxP.apply(this,arguments);
  const s=AU.ctx.createStereoPanner(),g=AU.ctx.createGain();s.pan.value=p;g.gain.value=1/(1+Math.max(0,Math.abs(d)-9)*.12);s.connect(g);g.connect(AU.sfx);AU.out=s;try{return _sfxP.apply(this,arguments);}finally{AU.out=null;}};
const _uePan=updEnemy;updEnemy=function(e,dt){AU.px=e.x;try{return _uePan.apply(this,arguments);}finally{AU.px=null;}};
const _kePan=killEnemy;killEnemy=function(e){const o=AU.px;AU.px=e?e.x:null;try{return _kePan.apply(this,arguments);}finally{AU.px=o;}};
/* passi */
const STEP_Z=['pietra','pietra','legno','terra','pietra','metallo','ghiaccio','pietra','tappeto','neve'],HEAVY_F=new Set(['cavaliere','paladino','samurai','lanciere','berserker']);
const STEPS={pietra(v){hiss({dur:.05,vol:.07*v,f:900,q:.8});note(120,{dur:.05,vol:.05*v,f2:70});},legno(v){note(150,{type:'triangle',dur:.07,vol:.08*v,f2:90});hiss({dur:.04,vol:.04*v,f:600,q:1.2});},
  terra(v){hiss({dur:.08,vol:.07*v,f:420,q:.6,type:'lowpass'});},metallo(v){note(410,{type:'triangle',dur:.06,vol:.03*v,f2:300});hiss({dur:.05,vol:.06*v,f:1500,q:1});},
  ghiaccio(v){hiss({dur:.06,vol:.06*v,f:3600,q:1.6});note(900,{dur:.04,vol:.015*v});},tappeto(v){hiss({dur:.06,vol:.05*v,f:260,q:.5,type:'lowpass'});},neve(v){hiss({dur:.1,vol:.06*v,f:1900,f2:900,q:.5});}};
let stepL=0;
function stepSnd(speed){if(!audioOk()||speed<2.5||G.state==='select')return;const v=Math.min(1,speed/8)*rand(.75,1.05);AU.pv=(stepL^=1)?rand(.94,1):rand(1,1.08);
  try{STEPS[G.scene==='tower'?STEP_Z[zoneIndex(G.floor)]:'pietra'](v);if(G.cls&&HEAVY_F.has(G.cls.id))hiss({dur:.035,vol:.03*v,f:5200,q:5});}catch(e){}AU.pv=1;}
/* colpi a strati */
const body=(v,f)=>{note(f||88,{dur:.13,vol:.2*v,f2:42});hiss({dur:.07,vol:.1*v,f:340,q:.5,type:'lowpass'});},snap=v=>hiss({dur:.012,vol:.3*v,f:5200,q:.5});
const wet=v=>hiss({dur:.09,vol:.11*v,f:900,f2:300,q:1.6});
Object.assign(SFX,{
  slash(){snap(.8);hiss({dur:.09,vol:.2,f:4200,f2:1600,q:1.1});body(.75);wet(1);},
  chop(){snap(1);note(150,{type:'square',dur:.1,vol:.1,f2:58,lp:900});body(1.2,78);wet(1.3);},
  blunt(){snap(.6);body(1.5,70);hiss({dur:.12,vol:.14,f:260,q:.5,type:'lowpass'});},
  pierce(){snap(1);hiss({dur:.05,vol:.2,f:5000,f2:2200,q:2});body(.6,120);wet(.8);},
  stabhit(){snap(.9);hiss({dur:.04,vol:.15,f:5200,q:1.5});body(.4,140);wet(.7);},
  crit(){snap(1.3);body(1.4,64);note(1480,{type:'triangle',dur:.22,vol:.045,f2:1400});note(2217,{type:'triangle',dur:.3,vol:.03});hiss({dur:.2,vol:.1,f:6500,f2:2500,q:.8});},
  block(){for(const [f,v] of [[1240,.05],[1873,.04],[2790,.028],[3920,.016]])note(f,{type:'triangle',dur:.34,vol:v,f2:f*.985});snap(1);hiss({dur:.06,vol:.14,f:4200,q:2});},   // acciaio contro acciaio
  hurt(){body(1.2,96);note(190,{type:'sawtooth',dur:.16,vol:.07,f2:85,lp:800});hiss({dur:.1,vol:.1,f:700,q:.7});},
  slam(){note(64,{dur:.62,vol:.38,f2:30});snap(.8);hiss({dur:.5,vol:.24,f:480,f2:70,type:'lowpass'});for(let i=0;i<4;i++)hiss({at:AU.ctx.currentTime+.09+i*.06+Math.random()*.03,dur:.04,vol:.05,f:rand(900,2400),q:2.5});},   // detriti che ricadono
  boom(){note(52,{dur:.95,vol:.44,f2:24});snap(1.4);hiss({dur:.75,vol:.3,f:900,f2:50,type:'lowpass'});hiss({dur:.3,vol:.12,f:2600,f2:600,q:.6});for(let i=0;i<6;i++)hiss({at:AU.ctx.currentTime+.15+i*.08+Math.random()*.05,dur:.05,vol:.045,f:rand(700,2600),q:2.5});},
  dash(){hiss({dur:.22,vol:.2,f:380,f2:2600,q:.7});hiss({at:AU.ctx.currentTime+.05,dur:.14,vol:.08,f:5200,f2:2600,q:1.2});},
  roar(){const t=AU.ctx.currentTime;for(const [f,v,d] of [[86,.11,0],[91,.09,.02],[129,.05,.04]])note(f,{type:'sawtooth',at:t+d,dur:1.15,vol:v,f2:f*.58,lp:620,attack:.08});hiss({dur:1,vol:.16,f:340,f2:820,q:.7});note(42,{dur:1.1,vol:.2,f2:30,attack:.06});},
  gate(){for(let i=0;i<7;i++)hiss({at:AU.ctx.currentTime+i*.13,dur:.07,vol:.07,f:rand(1400,2100),q:5});hiss({dur:1.1,vol:.1,f:180,f2:520,q:2});note(58,{at:AU.ctx.currentTime+1,dur:.4,vol:.22,f2:34});},
});
/* sottofondo della stanza */
const AMB={src:null,g:null,f:null,k:'',next:0};
const amb1={goccia(){const f=rand(900,1700);note(f,{dur:.07,vol:.035,f2:f*1.9});note(f*1.2,{at:AU.ctx.currentTime+.09,dur:.05,vol:.015,f2:f*2.1});},
  fuoco(){for(let i=0;i<3+Math.random()*4;i++)hiss({at:AU.ctx.currentTime+Math.random()*.5,dur:.015+Math.random()*.02,vol:rand(.02,.06),f:rand(1500,4500),q:2.5});},
  catena(){for(let i=0;i<5;i++)note(rand(1700,3400),{type:'triangle',at:AU.ctx.currentTime+i*rand(.05,.1),dur:.07,vol:.012});},
  pagina(){hiss({dur:.28,vol:.03,f:3200,f2:5200,q:1});},foglie(){hiss({dur:.8,vol:.025,f:3800,f2:2600,q:.6});},lamento(){const f=rand(170,240);note(f,{dur:1.9,vol:.018,f2:f*.72,attack:.6,lp:700});},
  incudine(){const t=AU.ctx.currentTime;for(const [f,v] of [[980,.02],[1570,.014],[2630,.009]])note(f,{type:'triangle',at:t,dur:.5,vol:v});},ghiaccio(){hiss({dur:.05,vol:.05,f:5200,q:3});note(2300,{dur:.3,vol:.012,f2:1500});},
  raffica(){hiss({dur:1.8,vol:.045,f:420,f2:900,q:1.4});},campana(){for(const [f,v] of [[196,.02],[392,.012],[523,.008]])note(f,{dur:3,vol:v});},trave(){note(95,{type:'sawtooth',dur:.4,vol:.012,f2:70,lp:500});}};
const AMB_Z=[[.016,260,['goccia','goccia','fuoco','trave']],[.013,300,['fuoco','catena','incudine']],[.010,240,['pagina','fuoco','trave']],[.018,900,['foglie','goccia','foglie']],[.020,200,['lamento','catena','goccia']],[.026,170,['fuoco','fuoco','incudine']],[.024,700,['ghiaccio','raffica','goccia']],[.018,480,['raffica','trave']],[.010,220,['fuoco','campana','catena']],[.044,620,['raffica','raffica','campana']]],AMB_C=[.018,180,['fuoco','fuoco','incudine','goccia']];
function ambTick(){if(!audioOk())return;revTick();const A=G.scene==='tower'?AMB_Z[zoneIndex(G.floor)]:AMB_C,c=AU.ctx;
  if(!AMB.src){AMB.src=c.createBufferSource();AMB.src.buffer=AU.noise;AMB.src.loop=true;AMB.f=c.createBiquadFilter();AMB.f.type='lowpass';AMB.f.Q.value=.6;AMB.g=c.createGain();AMB.g.gain.value=0;AMB.src.connect(AMB.f);AMB.f.connect(AMB.g);AMB.g.connect(AU.sfx);AMB.src.start();}
  const t=c.currentTime,quiet=document.hidden||G.state==='pause'||G.state==='cine'?0:1;AMB.g.gain.setTargetAtTime(A[0]*quiet*(.75+.25*Math.sin(t*.37)),t,.8);AMB.f.frequency.setTargetAtTime(A[1]*(1+.35*Math.sin(t*.23)),t,1);
  if(quiet&&t>AMB.next){AMB.next=t+rand(1.1,3.6);try{AU.px=camPos.x+rand(-11,11);const p=AU.ctx.createStereoPanner?AU.ctx.createStereoPanner():null;if(p){p.pan.value=rand(-.8,.8);p.connect(AU.sfx);AU.out=p;}amb1[pick(A[2])]();}catch(e){}AU.out=null;AU.px=null;}}
setInterval(ambTick,400);
