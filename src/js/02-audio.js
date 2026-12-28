/* =========================================================
   AUDIO (suoni e musica generati al volo)
   ========================================================= */
const AU={ctx:null,lastXp:0,pv:1,last:{}};   // pv: variazione di tono del suono che sta partendo
function audioInit(){
  if(AU.ctx){if(AU.ctx.state==='suspended')AU.ctx.resume().catch(()=>{});return;}
  try{const C=window.AudioContext||window.webkitAudioContext;if(!C)return;const c=new C();AU.ctx=c;
    AU.master=c.createGain();
    // limitatore: quando tanti colpi suonano insieme il volume resta pieno ma non gracchia
    const lim=c.createDynamicsCompressor();lim.threshold.value=-9;lim.knee.value=6;lim.ratio.value=12;lim.attack.value=0.003;lim.release.value=0.16;AU.master.connect(lim);lim.connect(c.destination);AU.lim=lim;
    AU.duck=c.createGain();AU.duck.connect(AU.master);AU.music=c.createGain();AU.music.connect(AU.duck);AU.sfx=c.createGain();AU.sfx.connect(AU.master);
    const len=c.sampleRate,b=c.createBuffer(1,len,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<len;i++)d[i]=Math.random()*2-1;AU.noise=b;
    applyVolumes();MUS.next=c.currentTime+0.1;
  }catch(e){AU.ctx=null;}
}
function applyVolumes(){if(!AU.ctx)return;const t=AU.ctx.currentTime;AU.master.gain.setTargetAtTime(SETTINGS.master,t,0.02);AU.music.gain.setTargetAtTime(SETTINGS.music*0.6,t,0.05);AU.sfx.gain.setTargetAtTime(SETTINGS.sfx,t,0.02);}
const audioOk=()=>AU.ctx&&AU.ctx.state==='running';
function note(f,o){o=o||{};const c=AU.ctx,t=o.at||c.currentTime,dur=o.dur||0.15;
  const osc=c.createOscillator(),g=c.createGain();osc.type=o.type||'sine';f*=AU.pv;osc.frequency.setValueAtTime(f,t);if(o.f2)osc.frequency.exponentialRampToValueAtTime(Math.max(20,o.f2*AU.pv),t+dur);
  g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(o.vol||0.2,t+(o.attack||0.004));g.gain.exponentialRampToValueAtTime(0.0001,t+dur);
  let n=osc;if(o.lp){const fl=c.createBiquadFilter();fl.type='lowpass';fl.frequency.value=o.lp;osc.connect(fl);n=fl;}
  n.connect(g);g.connect(o.dest||AU.out||AU.sfx);osc.start(t);osc.stop(t+dur+0.05);}
function hiss(o){o=o||{};const c=AU.ctx,t=o.at||c.currentTime,dur=o.dur||0.15;
  const s=c.createBufferSource();s.buffer=AU.noise;s.loop=true;const fl=c.createBiquadFilter();fl.type=o.type||'bandpass';fl.Q.value=o.q||1;
  fl.frequency.setValueAtTime((o.f||1000)*AU.pv,t);if(o.f2)fl.frequency.exponentialRampToValueAtTime(o.f2*AU.pv,t+dur);
  const g=c.createGain();g.gain.setValueAtTime(o.vol||0.2,t);g.gain.exponentialRampToValueAtTime(0.0001,t+dur);
  s.connect(fl);fl.connect(g);g.connect(o.dest||AU.out||AU.sfx);s.start(t,Math.random()*0.5);s.stop(t+dur+0.05);}
const mtof=m=>440*Math.pow(2,(m-69)/12);
const arp=(notes,base,step,o)=>notes.forEach((n,i)=>note(mtof(base+n),Object.assign({at:AU.ctx.currentTime+i*step},o)));
const SFX={
  swing(){hiss({dur:.17,vol:.22,f:700,f2:2600,q:.9});},
  heavy(){hiss({dur:.28,vol:.3,f:300,f2:1500,q:.8});note(90,{dur:.2,vol:.12,f2:55});},
  stab(){hiss({dur:.08,vol:.16,f:2400,f2:4400,q:1.2});},
  thrust(){hiss({dur:.15,vol:.22,f:1100,f2:3200,q:1.4});},
  hit(){note(170,{type:'square',dur:.09,vol:.11,f2:70,lp:1200});hiss({dur:.05,vol:.18,f:2200,q:.7});},
  crit(){note(320,{type:'square',dur:.12,vol:.12,f2:120,lp:2000});hiss({dur:.08,vol:.2,f:3200,q:.7});note(1320,{type:'triangle',dur:.12,vol:.05});},
  hurt(){note(220,{type:'sawtooth',dur:.22,vol:.12,f2:90,lp:900});},
  jump(){note(330,{dur:.12,vol:.07,f2:620});},
  flip(){hiss({dur:.25,vol:.12,f:600,f2:2200,q:.7});note(500,{dur:.15,vol:.05,f2:900});},
  dash(){hiss({dur:.2,vol:.18,f:500,f2:2000,q:.6});},
  die(){hiss({dur:.3,vol:.2,f:900,f2:200,q:.8});note(140,{type:'triangle',dur:.25,vol:.1,f2:50});},
  bones(){for(let i=0;i<4;i++)note(rand(600,1100),{type:'square',dur:.04,vol:.04,lp:2500,at:AU.ctx.currentTime+i*0.05});},
  slam(){note(70,{dur:.5,vol:.35,f2:35});hiss({dur:.4,vol:.25,f:400,f2:80,type:'lowpass'});},
  gate(){hiss({dur:1.1,vol:.12,f:200,f2:700,q:3});note(98,{type:'sawtooth',dur:1,vol:.04,lp:500});},
  clear(){arp([0,4,7,12],69,.08,{type:'triangle',dur:.3,vol:.08});},
  pick(){arp([0,7,12],72,.06,{type:'triangle',dur:.25,vol:.08});},
  legend(){arp([0,4,7,11,14,19],67,.07,{type:'triangle',dur:.4,vol:.08});},
  equip(){note(880,{type:'triangle',dur:.2,vol:.07});hiss({dur:.1,vol:.1,f:5000,q:2});},
  ui(){note(660,{dur:.06,vol:.06});},
  ability(){arp([0,5,9,14],64,.04,{dur:.22,vol:.07});},
  block(){note(900,{type:'square',dur:.06,vol:.05,lp:3000});note(1300,{type:'triangle',dur:.12,vol:.05});},
  orb(){note(520,{dur:.2,vol:.04,f2:260});},
  zap(){hiss({dur:.12,vol:.12,f:4000,q:3});note(1800,{type:'square',dur:.06,vol:.03,f2:600});},
  land(){hiss({dur:.06,vol:.07,f:300,q:.8,type:'lowpass'});},
  wake(){arp([0,3,7],57,.12,{dur:.4,vol:.06});},
  xp(){note(rand(1100,1500),{type:'triangle',dur:.06,vol:.025});},
  lvl(){arp([0,4,7,12,16,19],72,.07,{type:'triangle',dur:.35,vol:.08});},
  bandage(){arp([0,5,9],76,.05,{dur:.18,vol:.06});},
  tired(){note(180,{type:'triangle',dur:.12,vol:.05,f2:120});},
  boom(){note(60,{dur:.6,vol:.4,f2:30});hiss({dur:.5,vol:.3,f:600,f2:60,type:'lowpass'});},
  roar(){note(90,{type:'sawtooth',dur:.9,vol:.12,f2:55,lp:700});hiss({dur:.8,vol:.15,f:300,f2:900,q:.6});},
  chest(){note(330,{type:'triangle',dur:.15,vol:.06});arp([0,4,7,12,16],67,.06,{type:'triangle',dur:.3,vol:.07});},
  chestRattle(){hiss({dur:.05,vol:.08,f:1700,q:3});note(120+Math.random()*70,{type:'square',dur:.04,vol:.03});},
  chestBurst(){note(130,{dur:.38,vol:.2,f2:48});hiss({dur:.45,vol:.16,f:900,f2:5200,q:.7});},
  chestEpic(){arp([0,7,12,19,24],72,.075,{type:'triangle',dur:.55,vol:.09});note(1568,{type:'sine',dur:1,vol:.05});},
  arrow(){hiss({dur:.1,vol:.12,f:3000,f2:1500,q:2});},
  fuse(){note(900,{type:'square',dur:.05,vol:.03});},
  win(){arp([0,4,7,12,16,19,24],60,.12,{type:'triangle',dur:.6,vol:.1});},
};
// armi: suono del fendente e dell'impatto diversi per ognuna
const WSND={
  spada:{sw(){hiss({dur:.16,vol:.22,f:900,f2:3200,q:1.1});note(1900,{type:'triangle',dur:.07,vol:.02,f2:2500});},hit:'slash'},
  katana:{sw(){hiss({dur:.11,vol:.24,f:2200,f2:6500,q:2.4});note(2800,{dur:.14,vol:.03,f2:3600});},hit:'slash'},
  ascia:{sw(){hiss({dur:.3,vol:.3,f:240,f2:1100,q:.7});note(115,{dur:.2,vol:.1,f2:70});},hit:'chop'},
  martello:{sw(){hiss({dur:.34,vol:.3,f:150,f2:650,q:.6});note(80,{dur:.26,vol:.14,f2:48});},hit:'blunt'},
  lancia:{sw(){hiss({dur:.12,vol:.22,f:1500,f2:4000,q:2.2});note(640,{type:'triangle',dur:.05,vol:.03});},hit:'pierce'},
  falce:{sw(){hiss({dur:.38,vol:.22,f:480,f2:2600,q:.9});note(210,{dur:.32,vol:.04,f2:430});},hit:'slash'},
  pala:{sw(){hiss({dur:.32,vol:.28,f:190,f2:900,q:.7});note(96,{dur:.24,vol:.11,f2:58});hiss({at:AU.ctx.currentTime+.05,dur:.22,vol:.05,f:2600,f2:900,q:1});},hit:'blunt'},
  frusta:{sw(){hiss({dur:.16,vol:.16,f:700,f2:3400,q:1.6});hiss({at:AU.ctx.currentTime+.11,dur:.05,vol:.5,f:5200,f2:1800,q:.7});note(1900,{at:AU.ctx.currentTime+.11,type:'square',dur:.03,vol:.05,f2:500});},hit:'slash'},
  pugnali:{sw(){hiss({dur:.07,vol:.18,f:3200,f2:5600,q:1.7});},hit:'stabhit'},
  pugni:{sw(){hiss({dur:.08,vol:.16,f:700,f2:1500,q:.8,type:'lowpass'});},hit:'blunt'},
  arco:{sw(){note(170,{type:'triangle',dur:.14,vol:.12,f2:330});hiss({dur:.09,vol:.1,f:2600,f2:1200,q:3});},hit:'pierce'},
  bastone:{sw(){arp([0,7,12],79,.025,{dur:.16,vol:.04});hiss({dur:.18,vol:.08,f:3200,f2:6400,q:4});},hit:'magic'},
};
function wsfx(fin){if(!audioOk())return;AU.pv=rand(0.94,1.06);try{(WSND[G.weapon.type]||WSND.spada).sw();if(fin){note(72,{dur:.32,vol:.16,f2:40});hiss({dur:.2,vol:.12,f:400,f2:150,type:'lowpass'});}}catch(e){}AU.pv=1;}
Object.assign(SFX,{
  slash(){hiss({dur:.07,vol:.22,f:3600,q:1.2});note(240,{type:'square',dur:.06,vol:.06,f2:110,lp:1500});},
  chop(){note(130,{type:'square',dur:.12,vol:.12,f2:60,lp:900});hiss({dur:.1,vol:.2,f:1400,q:.8});},
  blunt(){note(95,{dur:.16,vol:.26,f2:45});hiss({dur:.08,vol:.18,f:500,q:.6,type:'lowpass'});},
  pierce(){hiss({dur:.05,vol:.2,f:4800,q:2});note(320,{type:'square',dur:.05,vol:.05,f2:160,lp:2000});},
  stabhit(){hiss({dur:.04,vol:.18,f:5200,q:1.5});note(420,{type:'square',dur:.04,vol:.04,lp:2400});},
  magic(){arp([0,5],86,.03,{dur:.12,vol:.04});hiss({dur:.1,vol:.12,f:5000,f2:2000,q:3});},
  jump(){note(240,{dur:.1,vol:.07,f2:480});hiss({dur:.06,vol:.05,f:900,q:.6,type:'lowpass'});},
  flip(){hiss({dur:.26,vol:.12,f:900,f2:3000,q:1.4});note(620,{type:'triangle',dur:.12,vol:.04,f2:1240});},
  dash(){hiss({dur:.24,vol:.22,f:1800,f2:280,q:.5,type:'lowpass'});note(150,{dur:.14,vol:.08,f2:70});},
  land(){note(85,{dur:.1,vol:.12,f2:50});hiss({dur:.07,vol:.08,f:280,q:.8,type:'lowpass'});},
  hurt(){note(210,{type:'sawtooth',dur:.2,vol:.12,f2:110,lp:800});note(70,{dur:.12,vol:.12,f2:40});},
});
const ABTHEME={cavaliere:'shield',berserker:'rage',lanciere:'wind',assassino:'shadow',mago:'fire',criomante:'ice',tempesta:'thunder',druido:'nature',astromante:'star',negromante:'dark',paladino:'holy',arciere:'bow',samurai:'blade',monaco:'chi'};
function absnd(n){if(!audioOk())return;const k=n===3?1.6:n===2?1.25:1,t0=AU.ctx.currentTime;try{
  switch(ABTHEME[G.cls.id]){
  case 'shield':note(520,{type:'triangle',dur:.5*k,vol:.07});note(784,{type:'triangle',dur:.6*k,vol:.06});hiss({dur:.2,vol:.12,f:5200,q:5});break;
  case 'rage':note(85,{type:'sawtooth',dur:.8*k,vol:.14,f2:50,lp:650});hiss({dur:.7*k,vol:.16,f:280,f2:950,q:.6});break;
  case 'wind':hiss({dur:.55*k,vol:.2,f:380,f2:2600,q:.5});note(300,{dur:.3,vol:.05,f2:640});break;
  case 'shadow':hiss({dur:.45*k,vol:.18,f:2200,f2:180,q:.7,type:'lowpass'});note(110,{dur:.5*k,vol:.07,f2:55});break;
  case 'fire':hiss({dur:.7*k,vol:.28,f:700,f2:3200,q:.4,type:'lowpass'});for(let i=0;i<6;i++)hiss({at:t0+i*0.07,dur:.04,vol:.1,f:rand(2000,5000),q:3});note(90,{dur:.4,vol:.12,f2:60});break;
  case 'ice':arp([0,7,12,19,24],86,.045,{type:'triangle',dur:.4,vol:.05});hiss({dur:.45*k,vol:.1,f:6500,q:5});break;
  case 'thunder':hiss({dur:.16,vol:.4,f:3000,q:.4});note(55,{dur:1*k,vol:.28,f2:32});hiss({at:t0+0.08,dur:1*k,vol:.22,f:260,f2:90,type:'lowpass'});break;
  case 'nature':note(200,{type:'triangle',dur:.1,vol:.1});note(160,{type:'triangle',dur:.12,vol:.1,at:t0+0.09});hiss({dur:.6*k,vol:.14,f:1600,q:.6});break;
  case 'star':arp([0,4,7,11,14,19],84,.035,{dur:.35,vol:.05});hiss({dur:.5*k,vol:.08,f:8000,q:6});break;
  case 'dark':note(55,{type:'sawtooth',dur:1*k,vol:.14,lp:420});hiss({dur:.8*k,vol:.12,f:1200,q:6});break;
  case 'holy':[0,4,7,12].forEach(s=>note(mtof(72+s),{type:'triangle',dur:1*k,vol:.045,attack:.06}));note(mtof(96),{dur:.6,vol:.03});break;
  case 'bow':note(200,{type:'triangle',dur:.18,vol:.12,f2:140});hiss({dur:.12,vol:.12,f:3000,f2:1500,q:3});break;
  case 'blade':note(2400,{dur:.5*k,vol:.05,f2:2700});hiss({dur:.3,vol:.14,f:6000,q:8});break;
  case 'chi':note(120,{dur:.14,vol:.2,f2:60});note(110,{dur:.14,vol:.2,f2:55,at:t0+0.1});hiss({dur:.3*k,vol:.12,f:600,q:.6,type:'lowpass'});break;
  default:SFX.ability();}
  if(n===3){note(48,{dur:1.2,vol:.3,f2:28});hiss({at:t0+0.05,dur:.9,vol:.2,f:500,f2:60,type:'lowpass'});}
}catch(e){}}
function sfx(n){if(!audioOk())return;if(n==='xp'){const t=AU.ctx.currentTime;if(t-AU.lastXp<0.05)return;AU.lastXp=t;}
  // lo stesso rumore due volte nello stesso istante somma solo volume: se ne sente uno; i colpi non suonano mai identici
  const raw=SFX_RAW.has(n);if(raw){const t=AU.ctx.currentTime;if(t-(AU.last[n]||-1)<0.03)return;AU.last[n]=t;AU.pv=rand(0.94,1.07);}
  if(n==='boom'||n==='roar'||n==='slam')duck(n==='slam'?0.7:0.5,0.35);
  try{SFX[n]();}catch(e){}AU.pv=1;}
const SFX_RAW=new Set(['swing','heavy','stab','thrust','hit','crit','hurt','dash','die','bones','slam','boom','arrow','land','jump','flip','orb','zap','block','slash','chop','blunt','pierce','stabhit','fuse']);
// abbassa per un attimo la musica sotto i botti grossi
function duck(v,d){if(!AU.duck)return;const g=AU.duck.gain,t=AU.ctx.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(v,t,0.015);g.setTargetAtTime(1,t+d*0.4,d);}
const MUS={mood:'cellar',step:0,next:0};
// la musica è solo quella d'orchestra (file 50): finché non è scaricata c'è silenzio, la vecchia musica generata non esiste più
function musicTick(){if(audioOk()&&MUS.hook)MUS.hook();}
setInterval(musicTick,100);

