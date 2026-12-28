/* =========================================================
   SUONI VERI E MUSICA D'ORCHESTRA
   I rumori sono registrazioni (pubblico dominio, vedi audio/CREDITI.md) montate in un file solo; la musica è
   scritta per il gioco e suonata con campioni di un'orchestra vera, divisa in quattro strati che partono insieme:
   calma, lotta, ottoni, gloria. Tra un'ondata e l'altra resta la calma; in lotta entrano gli altri, e più sali più sono.
   Se i file non si caricano restano i rumori generati di prima; la musica invece tace e riprova dopo un po'.
   ========================================================= */
const SBI={"swL":[[0.1,0.218],[0.3527,0.2],[0.5877,0.231],[0.8534,0.225],[1.1134,0.103],[1.2517,0.083],[1.3693,0.061],[1.4651,0.056]],"swM":[[1.5564,0.296],[1.887,0.344],[2.2659,0.376],[2.6769,0.283],[2.9951,0.302],[3.3324,0.394]],"swH":[[3.7615,0.498],[4.2942,0.412],[4.7412,0.396],[5.1727,0.496]],"ring":[[5.7041,0.303],[6.0418,0.352],[6.4285,0.303],[6.7669,0.301],[7.1028,0.4],[7.5375,0.414]],"flesh":[[7.9868,0.275],[8.297,0.357],[8.6893,0.328],[9.0523,0.302],[9.3892,0.276],[9.7003,0.332],[10.0675,0.303],[10.4051,0.359]],"punch":[[10.7996,0.332],[11.1669,0.353],[11.5552,0.345],[11.9355,0.304],[12.274,0.338],[12.6472,0.352],[13.0339,0.352]],"thud":[[13.4205,0.491],[13.9462,0.477],[14.4584,0.5],[14.9934,0.495],[15.5234,0.307]],"clash":[[15.8657,0.362],[16.2625,0.252],[16.5492,0.257],[16.8409,0.223],[17.0985,0.239],[17.3725,0.198]],"steel":[[17.6059,0.179],[17.8202,0.192],[18.0468,0.203],[18.2844,0.226],[18.545,0.393],[18.9728,0.187]],"plate":[[19.1944,0.247],[19.4765,0.247],[19.7586,0.263],[20.0563,0.247],[20.3384,0.226],[20.5996,0.227]],"bone":[[20.8613,0.158],[21.0543,0.123],[21.2118,0.147],[21.3941,0.156],[21.5846,0.124],[21.7438,0.145],[21.924,0.167],[22.1259,0.132],[22.2931,0.113]],"crack":[[22.4409,0.336],[22.8119,0.418],[23.2652,0.554],[23.8545,0.515],[24.4041,0.6]],"slime":[[25.039,0.311],[25.3847,0.409],[25.8284,0.352],[26.2151,0.252],[26.5021,0.302],[26.8391,0.389],[27.2633,0.25]],"splat":[[27.5484,0.597],[28.1801,0.593],[28.8078,0.432]],"rock":[[29.275,0.383],[29.6927,0.391],[30.1186,0.617],[30.7707,0.74],[31.5454,0.56],[32.1401,0.536]],"wood":[[32.711,0.21],[32.9564,0.33],[33.3215,0.287]],"boom":[[33.6431,1.69],[35.3684,0.636],[36.0394,0.444],[36.5183,0.556]],"fStone":[[37.1092,0.3],[37.4437,0.295],[37.7736,0.297],[38.1058,0.297],[38.4381,0.292],[38.7655,0.296]],"fPlate":[[39.0966,0.127],[39.2589,0.133],[39.4269,0.166],[39.6279,0.148],[39.811,0.1],[39.9462,0.123],[40.1041,0.13],[40.2693,0.13]],"fLeather":[[40.4343,0.25],[40.7193,0.188],[40.9418,0.25],[41.2268,0.25]],"fSnow":[[41.5117,0.349],[41.8962,0.353],[42.2846,0.348],[42.6673,0.356],[43.0585,0.354],[43.448,0.352]],"fWood":[[43.8346,0.229],[44.0983,0.229],[44.3619,0.229],[44.6255,0.211],[44.8713,0.211]],"fSoft":[[45.1171,0.278],[45.4299,0.278],[45.7426,0.278],[46.0554,0.205],[46.2954,0.28],[46.6104,0.28]],"cloth":[[46.9254,0.227],[47.1877,0.227],[47.4499,0.265],[47.7498,0.184]],"land":[[47.9686,0.274],[48.2773,0.392],[48.7045,0.196]],"chain":[[48.9354,0.483],[49.4534,0.44],[49.9283,0.652]],"door":[[50.6151,0.7],[51.35,0.7],[52.0848,0.582]],"stoneDoor":[[52.7023,1.392]],"fire":[[54.1296,0.828],[54.9929,0.772],[55.7998,0.867],[56.7014,0.537]],"ice":[[57.2733,0.432],[57.7406,0.283],[58.0586,0.693]],"magic":[[58.787,1.299],[60.1207,1.299],[61.455,1.11],[62.6004,0.497],[63.1325,0.427]],"bow":[[63.5942,0.143],[63.7721,0.128],[63.9353,0.139],[64.1097,0.129]],"arrow":[[64.2736,0.241],[64.5497,0.411],[64.9962,0.413],[65.444,0.414]],"vImp":[[65.8933,0.192],[66.1201,0.236],[66.3908,0.276],[66.7021,0.229],[66.9657,0.236],[67.2366,0.261]],"vImpD":[[67.5322,0.503],[68.0698,0.445],[68.5498,0.664]],"vBrute":[[69.2485,0.257],[69.5402,0.331],[69.9059,0.441],[70.3824,0.536],[70.9536,0.543]],"vBruteD":[[71.5319,1.198],[72.7647,1.2],[73.9997,1.195]],"vUndead":[[75.2295,0.377],[75.641,0.414],[76.09,0.415],[76.5402,0.411],[76.9867,0.28],[77.3015,0.281]],"vUndeadD":[[77.6171,0.592],[78.2443,0.579],[78.858,0.598],[79.491,0.592]],"vGhost":[[80.1177,1.551],[81.7038,1.289]],"vBat":[[83.0278,0.388],[83.4513,0.394]],"vDark":[[83.88,0.503],[84.4184,0.592],[85.0453,0.586],[85.6661,0.522],[86.2231,0.507]],"roar":[[86.7648,0.906],[87.7055,0.979],[88.7195,0.982],[89.7364,0.879],[90.6504,0.87],[91.5555,1.324],[92.9146,1.5]],"vHero":[[94.4496,0.329],[94.8139,0.386],[95.235,0.413],[95.6828,0.356],[96.0738,0.273],[96.3822,0.356]],"wings":[[96.7729,0.533]]};   // gruppo: [inizio, durata] di ogni variante, in secondi
const SB={b:null,o:0,last:{},n:0,load:false,bad:false};
const audF=(f,k=0)=>fetch('audio/'+f+'-1.mp3').then(r=>{if(!r.ok)throw new Error(f+' '+r.status);return r.arrayBuffer();}).catch(e=>{if(k>=5||/ 404$/.test(e&&e.message))throw e;return new Promise(r=>setTimeout(r,900*Math.pow(1.8,k))).then(()=>audF(f,k+1));});   // se la rete inciampa riprova
// la decodifica a frequenza ridotta su telefono dimezza la memoria
const audD=(ab,hz)=>new Promise((ok,no)=>{const C=window.OfflineAudioContext||window.webkitOfflineAudioContext,c=new C(1,1,hz);const p=c.decodeAudioData(ab,ok,no);if(p&&p.catch)p.catch(no);});
function sbLoad(){if(SB.load||!AU.ctx)return;SB.load=true;audF('colpi').then(a=>audD(a,isTouch?32000:44100)).then(b=>{const d=b.getChannelData(0),n=Math.min(d.length,b.sampleRate*.4|0);let i=0;while(i<n&&Math.abs(d[i])<.4)i++;
  SB.o=i<n?i/b.sampleRate-.05:0;SB.b=b;}).catch(e=>{SB.bad=true;console.warn('suoni veri non caricati',e);});}
const sbOk=()=>!!SB.b;
// S(gruppo, volume, {rate:tono, at:ritardo, dur:taglio, lp:ovatta})
function S_(g,v,o){if(!SB.b||SB.n>44)return false;const L=SBI[g];if(!L)return false;o=o||{};let i=Math.floor(Math.random()*L.length);if(L.length>1&&i===SB.last[g])i=(i+1)%L.length;SB.last[g]=i;
  const c=AU.ctx,s=c.createBufferSource(),a=c.createGain(),t=c.currentTime+(o.at||0),r=(o.rate||1)*AU.pv*rand(.96,1.04),d=Math.min(L[i][1],o.dur||9);
  s.buffer=SB.b;s.playbackRate.value=r;a.gain.value=v*rand(.88,1.06);let n=s;if(o.lp){const f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=o.lp;s.connect(f);n=f;}
  if(o.dur&&o.dur<L[i][1]){a.gain.setValueAtTime(a.gain.value,t+d/r*.6);a.gain.linearRampToValueAtTime(0,t+d/r);}
  n.connect(a);a.connect(AU.out||AU.sfx);SB.n++;s.onended=()=>{SB.n--;};s.start(t,L[i][0]+SB.o,d);return true;}

/* ---------- di cosa è fatto chi viene colpito ---------- */
const MAT_E={slime:'slime',guard:'bone',archer:'bone',knight:'plate',gargoyle:'rock',wraith:'ghost',shade:'ghost',slimeKing:'slime',golem:'rock',skelKing:'bone',bknight:'plate',gargoyleLord:'rock',shadeLord:'ghost',fungus:'splat',fungusKing:'splat',spider:'splat',scorpionKing:'plate'};
const matOf=e=>e?(MAT_E[e.arch]||MAT_E[e.type]||'flesh'):'flesh';
const HITM={flesh(v,r){S_('flesh',.9*v,{rate:r});},bone(v,r){S_('bone',1*v,{rate:r});S_('flesh',.25*v,{rate:r*1.2});},plate(v,r){S_('steel',.62*v,{rate:r*.95});S_('plate',.6*v,{rate:r});},slime(v,r){S_('slime',.95*v,{rate:r});},
  splat(v,r){S_('flesh',.6*v,{rate:r});S_('slime',.5*v,{rate:r*.85});},rock(v,r){S_('rock',.75*v,{rate:r*1.15,dur:.3});S_('punch',.4*v,{rate:r*.8});},ghost(v,r){S_('cloth',.8*v,{rate:r*.8});S_('magic',.22*v,{rate:r*1.3,dur:.35});}};
const hitM=(v,r)=>{(HITM[AU.mat]||HITM.flesh)(v,r||1);};
const _heVero=hitEnemy;hitEnemy=function(e){const o=AU.mat;AU.mat=matOf(e);try{return _heVero.apply(this,arguments);}finally{AU.mat=o;}};
/* voci: chi attacca, chi cade */
const VOC={imp:['vImp','vImpD',1.05],brute:['vBrute','vBruteD',.85],knight:['vUndead','vUndeadD',.8],guard:['vUndead','vUndeadD',1],archer:['vUndead','vUndeadD',1.08],mage:['vDark','vUndeadD',1.1],shaman:['vDark','vUndeadD',.95],bat:['vBat','vBat',1],
  wraith:['vGhost','vGhost',1.1],shade:['vDark','vGhost',.8],slime:['slime','splat',1],spider:['vBat','splat',.6],fungus:['slime','splat',.7],gargoyle:['vDark','rock',.7]};
let vocT=0;
function voice(e,die){if(!sbOk()||!e||e.vanish)return;const boss=e.type==='boss',t=AU.ctx.currentTime;if(!die&&(t-vocT<.22||Math.random()>(boss?1:.62)))return;vocT=t;
  if(boss){const u=matOf(e);if(die){S_('roar',1.1,{rate:.62});S_(u==='bone'?'crack':u==='slime'?'splat':'rock',1,{rate:.6,at:.12});}else S_(Math.random()<.5?'roar':'vBruteD',.42,{rate:.85,dur:.8});return;}
  const V=VOC[e.type]||['vDark','vUndeadD',1];S_(V[die?1:0],(die?.62:.4)*(V[0]==='vGhost'?.7:1),{rate:V[2]*(e.elite?.86:1),dur:die?1:.45});}
const _ueVoc=updEnemy;updEnemy=function(e,dt){const s0=e.state,r=_ueVoc.apply(this,arguments);if(e.state==='wind'&&s0!=='wind'&&!e.dead&&audioOk()){const o=AU.px;AU.px=e.x;try{vocAt(e);}catch(x){}AU.px=o;}return r;};
function vocAt(e){const d=AU.px-camPos.x,p=clamp(d/13,-.85,.85);if(!AU.ctx.createStereoPanner)return voice(e);const s=AU.ctx.createStereoPanner();s.pan.value=p;s.connect(AU.sfx);const o=AU.out;AU.out=s;try{voice(e);}finally{AU.out=o;}}
const _keVoc=killEnemy;killEnemy=function(e){const o=AU.who;AU.who=e&&!e.dead?e:null;try{return _keVoc.apply(this,arguments);}finally{AU.who=o;}};

/* ---------- rumori: versione registrata, altrimenti quella generata ---------- */
const heavyC=()=>!!(G.cls&&HEAVY_F.has(G.cls.id)),VOCE_M=new Set(['cavaliere','berserker','lanciere','samurai','monaco','paladino']);let urlo=0;
const VERI={
  swing(){S_('swM',.75);},heavy(){S_('swH',.95);S_('swM',.35,{rate:.8});},stab(){S_('swL',.75,{rate:1.15});},thrust(){S_('swM',.6,{rate:1.25});S_('swL',.4);},
  hit(){S_('punch',.8);},slash(){hitM(1);S_('thud',.34);},chop(){hitM(1.1,.9);S_('thud',.75,{rate:.9});},blunt(){S_('punch',.8,{rate:.85});S_('thud',1,{rate:.85});hitM(.6,.9);},
  pierce(){hitM(.95,1.15);S_('thud',.22);},stabhit(){hitM(.72,1.25);},crit(){hitM(1.15);S_('thud',1);S_('crack',.5,{rate:1.15,dur:.3});S_('steel',.3,{rate:.75});},
  magic(){hitM(.5,1.1);S_('magic',.34,{rate:1.5,dur:.35});},block(){S_('clash',.8);S_('steel',.55,{rate:.85});},
  hurt(){S_('punch',.75,{rate:.95});if(heavyC())S_('plate',.6);const t=AU.ctx.currentTime;if(G.cls&&VOCE_M.has(G.cls.id)&&t-urlo>.7){urlo=t;S_('vHero',.42,{rate:.92});}},
  jump(){S_('cloth',.65);S_('fLeather',.35,{rate:1.15});if(heavyC())S_('plate',.2);},flip(){S_('cloth',.6,{rate:1.1});S_('swL',.4,{rate:.9,at:.04});},
  dash(){S_('swH',.55,{rate:1.35});S_('cloth',.8);if(heavyC())S_('plate',.28,{at:.03});},land(){S_('land',.85);if(heavyC())S_('plate',.3);},
  die(){if(AU.who)voice(AU.who,true);S_('thud',.5);S_('flesh',.4,{rate:.8});},
  bones(){for(let i=0;i<5;i++)S_('bone',rand(.35,.75),{at:i*.055+Math.random()*.05,rate:rand(.85,1.2)});S_('crack',.55);if(AU.who)voice(AU.who,true);},
  slam(){S_('thud',1.15,{rate:.72});S_('rock',.85);S_('boom',.3,{rate:1.1,dur:.6});},boom(){S_('boom',1);S_('rock',.45,{at:.1});},
  roar(){S_('roar',1);S_('roar',.5,{rate:.7,at:.05});},gate(){for(let i=0;i<3;i++)S_('chain',.55,{at:i*.3});S_('stoneDoor',.6);S_('door',.9,{at:1.0,rate:.85});},
  arrow(){S_('bow',.6);S_('arrow',.4,{at:.02});},zap(){S_('magic',.3,{rate:1.7,dur:.3});S_('ice',.18,{rate:1.4,dur:.15});},orb(){S_('magic',.3,{rate:1.15,dur:.6});},
  chestRattle(){S_('wood',.3,{rate:.9});S_('chain',.25,{rate:1.2,dur:.2});},chestBurst(){S_('wood',.9);S_('door',.6,{rate:1.2});S_('magic',.3);},fuse(){S_('fire',.1,{rate:1.6,dur:.12});},
};
for(const k in VERI){const old=SFX[k];SFX[k]=function(){if(sbOk())VERI[k]();else if(old)old();};}
{const alt={equip(){S_('plate',.5,{rate:1.15});S_('cloth',.4);},chest(){S_('door',.5,{rate:1.35});S_('wood',.3,{rate:.8});},win(){S_('boom',.25);}};for(const k in alt){const old=SFX[k];SFX[k]=function(){if(sbOk())alt[k]();old();};}}
for(const k of ['magic','flip','heavy','crit'])SFX_RAW.add(k);
/* fendenti: ogni arma ha peso e lama suoi */
const SWV={spada(){S_('swM',.75);S_('ring',.16);},katana(){S_('swL',.8,{rate:.95});S_('ring',.3,{rate:1.1});},ascia(){S_('swH',.9);S_('swM',.3,{rate:.75});},martello(){S_('swH',1.05,{rate:.82});S_('cloth',.3);},
  lancia(){S_('swM',.6,{rate:1.22});S_('swL',.35);},falce(){S_('swH',.75,{rate:1.12});S_('ring',.14,{rate:.8});},pugnali(){S_('swL',.75,{rate:1.12});},pala(){S_('swH',.9,{rate:.95});S_('ring',.16,{rate:.62});},frusta(){S_('swL',.6,{rate:.8});S_('clash',.28,{rate:1.9,at:.10,dur:.08});hiss({at:AU.ctx.currentTime+.10,dur:.045,vol:.42,f:5200,f2:1500,q:.7});},pugni(){S_('swL',.4,{rate:.85});S_('cloth',.7);},
  arco(){S_('bow',.8);S_('arrow',.5,{at:.02});},bastone(){S_('swL',.35,{rate:.9});S_('magic',.34,{rate:1.35,dur:.45});}};
const _wsV=wsfx;wsfx=function(fin){if(!sbOk()||!audioOk())return _wsV(fin);AU.pv=rand(.95,1.06);try{(SWV[G.weapon.type]||SWV.spada)();if(fin){S_('swH',.5,{rate:.8});S_('thud',.28,{rate:.8});}if(heavyC()&&Math.random()<.6)S_('plate',.14);}catch(e){}AU.pv=1;};
/* abilità: il gesto sopra, la magia sotto */
const ABV={shield(k){S_('clash',.8,{rate:.75});S_('plate',.6);S_('magic',.3,{rate:.8});},rage(k){S_('vBrute',.7,{rate:.85});S_('roar',.4,{rate:1.1});},wind(k){S_('swH',1,{rate:.9});S_('swM',.6,{rate:.7,at:.06});},shadow(k){S_('swL',.8,{rate:.7});S_('cloth',.7);S_('vGhost',.14,{rate:1.4,dur:.5});},
  fire(k){S_('fire',1);S_('fire',.5,{rate:.7,at:.06});},ice(k){S_('ice',.9);S_('ice',.5,{rate:1.4,at:.08});},thunder(k){S_('boom',.6,{rate:1.5,dur:.5});S_('ice',.35,{rate:1.8,dur:.12});S_('boom',.5,{rate:.8,at:.08});},nature(k){S_('wood',.7,{rate:.8});S_('fSoft',.8,{rate:.7,at:.08});S_('rock',.3);},
  star(k){S_('magic',.8,{rate:1.25});},dark(k){S_('vDark',.6,{rate:.6});S_('magic',.5,{rate:.6});},holy(k){S_('magic',.7,{rate:.9});S_('ring',.3,{rate:.6});},bow(k){S_('bow',.9);S_('arrow',.7,{at:.02});},blade(k){S_('ring',.7,{rate:.9});S_('swL',.8);},chi(k){S_('punch',.8,{rate:.8});S_('punch',.8,{rate:.75,at:.1});S_('swH',.4);}};
const _abV=absnd;absnd=function(n){if(!sbOk()||!audioOk())return _abV(n);const f=ABV[ABTHEME[G.cls.id]];if(!f)return _abV(n);AU.pv=rand(.96,1.04);try{f(n);if(n===2)S_('swH',.4,{rate:.8});if(n===3){S_('boom',.7,{rate:.8,at:.03});S_('thud',.8,{rate:.6});duck(.6,.4);}}catch(e){}AU.pv=1;};
/* passi e sottofondo */
const STV={pietra:'fStone',legno:'fWood',terra:'fLeather',metallo:'fStone',ghiaccio:'fSnow',tappeto:'fSoft',neve:'fSnow'};
for(const k in STEPS){const old=STEPS[k];STEPS[k]=v=>{v*=.1;   // appena percepibili
  if(!sbOk())return old(v);S_(STV[k],.34*v,{rate:k==='ghiaccio'?1.2:1});if(heavyC())S_('fPlate',.3*v,{rate:k==='metallo'?1.2:1});else if(k!=='terra')S_('fLeather',.22*v);if(k==='metallo')S_('plate',.08*v,{rate:1.3});};}
{const A={catena(){S_('chain',.14,{rate:rand(.7,1)});},trave(){S_('door',.07,{rate:.6,lp:600});},lamento(){S_('vGhost',.12,{rate:.8,lp:900});},ghiaccio(){S_('ice',.08,{rate:1.2});},foglie(){S_('fSoft',.1,{rate:.6});}};
  for(const k in A){const old=amb1[k];amb1[k]=()=>{if(sbOk())A[k]();else old();};}}

/* ---------- musica ---------- */
const MK=['calma','lotta','ottoni','gloria'],MLEN={t1:58.77551,t2:62.60870,t3:66.20690,boss:41.73913,santF:64,santN:64},MPRE=.15;
const MVF={santF:['sant-calma','sant-fuoco'],santN:['sant-calma','sant-notte']};   // santuario: melodia sua, con sotto il fuoco o la notte
const MV={bank:{},busy:{},key:'',cur:null,old:[],bad:0,lv:[0,0,0,0]};
function mvLoad(k){if(MV.bank[k]||MV.busy[k]||MV.bad>3)return;MV.busy[k]=true;
  // su telefono si decodifica uno strato alla volta, per non bloccare il gioco
  (async()=>{const out=[];for(const n of MVF[k]||MK.map(n=>k+'-'+n))out.push(await audD(await audF(n),isTouch?24000:44100));MV.bank[k]=out;for(const q in MV.bank)if(q!==k&&q!==MV.want&&q!==(MV.cur&&MV.cur.k)&&q!==MV.next)delete MV.bank[q];})().catch(e=>{MV.bad++;setTimeout(()=>{MV.bad=0;},20000);console.warn('musica non caricata',k,e);}).finally(()=>{MV.busy[k]=false;});}
const themeOf=f=>f>60?'t3':f>30?'t2':'t1';
function mvStop(p,t){for(const s of p.s){s.g.gain.cancelScheduledValues(t);s.g.gain.setTargetAtTime(0,t,.5);try{s.n.stop(t+3);}catch(e){}}}
function mvStart(k,rate){const c=AU.ctx,t=c.currentTime+.06,p={k,rate,s:[]};for(const b of MV.bank[k]){const n=c.createBufferSource(),g=c.createGain();n.buffer=b;n.loop=true;n.loopStart=MPRE*.5;n.loopEnd=MPRE*.5+MLEN[k];n.playbackRate.value=rate;g.gain.value=0;n.connect(g);g.connect(AU.music);n.start(t,MPRE);p.s.push({n,g});}
  if(MV.cur)mvStop(MV.cur,c.currentTime);MV.cur=p;MV.lv=[0,0,0,0];return p;}
function mvMix(){const f=G.floor||1,m=MUS.mood,I=BAT.I;   // quanto suona ogni strato adesso
  if(G.pvp)return [.7,1,.8,.35];
  if(m==='boss')return [.75,1,G.boss&&G.boss.hp<G.boss.maxHp*.5?1:.62,G.boss&&G.boss.hp<G.boss.maxHp*.5?.75:(f>=50?.35:0)];
  if(m==='safe')return [.62,G.sit?.95:.70,0,0];if(m==='final')return [.8,1,1,1];if(m==='bossintro')return [.9,.0,.0,.5];
  if(G.scene!=='tower'||m==='cellar')return [.8,0,0,0];
  const p=f>60?(f-61)/39:((f-1)%30)/29,H=f/100;   // p: cresce dentro ogni terzo della torre, H: cresce per tutta la torre
  if(I<.12)return [1,.10+.26*p,H*.16,p*H*.3];       // tra un'ondata e l'altra: calma, ma salendo sotto si muove già qualcosa
  return [.72,.72+.28*p,clamp((I-.42)*1.5,0,.55)+.28*p+.22*H,clamp(p*.65+H*.35-.22,0,1)*clamp(I*1.3,0,1)];}
function mvTick(){if(!audioOk())return false;sbLoad();const t=AU.ctx.currentTime,safe=MUS.mood==='safe',tower=G.scene==='tower'&&MUS.mood!=='cellar'&&!safe,bossy=MUS.mood==='boss'||MUS.mood==='final'||MUS.mood==='bossintro';
  const k=safe?(typeof santAmb==='function'&&santAmb()==='notte'?'santN':'santF'):G.pvp?'t2':bossy?'boss':tower?themeOf(G.floor):'t1',rate=bossy?(MUS.mood==='final'?1.04:1):tower&&!G.pvp?[.975,1,1.03][Math.floor((G.floor-1)/10)%3]:1;MV.want=k;
  const nextBoss=tower&&!bossy&&G.floor%5===4;MV.next=nextBoss?'boss':'';
  if(!MV.bank[k])mvLoad(k);else if(nextBoss)mvLoad('boss');
  if(MV.bank[k]&&(!MV.cur||MV.cur.k!==k||Math.abs(MV.cur.rate-rate)>.001))mvStart(k,rate);
  if(!MV.cur)return false;   // finché arriva il tema nuovo continua quello di prima
  if(REV.m)REV.m.gain.value=.12;   // la sala è già nella registrazione
  const L=mvMix(),quiet=G.state==='pause'?.45:1;for(let i=0;i<MV.cur.s.length;i++){const v=L[i]*quiet*1.55,g=MV.cur.s[i].g.gain;if(Math.abs(v-MV.lv[i])>.004){g.cancelScheduledValues(t);g.setTargetAtTime(v,t,v>MV.lv[i]?(i?.35:.6):1.5);MV.lv[i]=v;}}
  return true;}
MUS.hook=mvTick;      // chiamata ogni decimo di secondo dal file 02
// forme scolpite (generate da modelli/): osso -> [vertici, indici, indici con contorno, dati]
