
/* =====================================================================
   LA RUOTA DELLA FORTUNA (seminterrato, nella campata tra armadio e scale)
   Ogni giorno sei giri gratis: subito al primo ingresso, poi dopo 30 minuti, 1, 2, 5 e 10 ore. Il tempo passa anche a gioco chiuso;
   i giri non usati si accumulano e a mezzanotte (ora italiana) si riparte da capo.
   Forme: modelli/oggetti/ruota.py → eroi/c_ruota. Gli spicchi del modello sono larghi quanto la probabilità: RUO_SP deve restare uguale a SPICCHI.
   ===================================================================== */

/* ---------- l'ora vera: quella del server del sito, non quella del telefono (se no basterebbe cambiare la data) ---------- */
const ORA={ok:false,s:0,p:0,busy:null,prova:0};
async function oraChiedi(){if(ORA.busy)return ORA.busy;ORA.busy=(async()=>{try{const a=performance.now(),r=await fetch('versione.txt?ora='+Date.now(),{cache:'no-store'});if(!r.ok)return false;
    const d=Date.parse(r.headers.get('date')||''),b=performance.now();ORA.s=(d>0?d:Date.now())+(b-a)/2;ORA.p=b;ORA.ok=true;return true;}catch(e){return false;}finally{ORA.busy=null;}})();return ORA.busy;}
const oraMs=()=>ORA.s+(performance.now()-ORA.p)+ORA.prova;
const oraF=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Rome',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'});
function oraRoma(ms){const o={};for(const q of oraF.formatToParts(new Date(ms)))o[q.type]=+q.value;return {g:Math.floor(Date.UTC(o.year,o.month-1,o.day)/864e5),s:o.hour*3600+o.minute*60+o.second};}
const oraGiorno=()=>oraRoma(oraMs()).g,oraMezz=()=>864e5-oraRoma(oraMs()).s*1000,oraSett=g=>Math.floor((g+3)/7),oraLun=()=>{const g=oraGiorno();return (oraSett(g)+1)*7-3-g;};   // giorni fino a lunedì
setTimeout(oraChiedi,1200);setInterval(()=>{if(!document.hidden)oraChiedi();},6e5);setInterval(()=>{if(!ORA.ok&&!document.hidden)oraChiedi();},15000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)oraChiedi();});
const oraDura=ms=>{const s=Math.max(0,Math.ceil(ms/1000)),h=Math.floor(s/3600),m=Math.floor(s/60)%60,q=String(s%60).padStart(2,'0');return h?`${h}:${String(m).padStart(2,'0')}:${q}`:`${m}:${q}`;};
const oraLe=ms=>new Date(ms).toLocaleTimeString('it-IT',{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Rome'});

/* ---------- premi ---------- */
const RUO_SP=[['r50',12],['viandante',7],['r100',11],['framm',4],['r50',11],['r200',5],['eroe',4],['r100',11],['r1000',2],['r50',11],['viandante',6],['r500',5],['framm',4],['r200',5],['cosm',2]];
const RUO_P={r50:{n:'50 rubini',c:'#a88c58',v:50},r100:{n:'100 rubini',c:'#7a1a28',v:100},r200:{n:'200 rubini',c:'#a83e22',v:200},viandante:{n:'Cassa del viandante',c:'#2a5c36',cr:1},framm:{n:'Frammento di un eroe',c:'#176a74'},
  r500:{n:'500 rubini',c:'#b8661c',v:500},eroe:{n:'Cassa dell\'eroe',c:'#26458c',cr:1},r1000:{n:'1000 rubini',c:'#d89c2c',v:1000,g:1},cosm:{n:'Cosmetico della ruota',c:'#6a2cb4',g:1}};
const RUO_PC={};for(const [k,p] of RUO_SP)RUO_PC[k]=(RUO_PC[k]||0)+p;
const RUO_A=[];{let a=0;for(const [,p] of RUO_SP){RUO_A.push(a);a+=TAU*p/100;}}   // dove comincia ogni spicchio, in senso orario dall'alto
// i cosmetici che si vincono solo qui: più sono rari, più è difficile che escano
{let oro=false;const L=[{id:'ti_ruota',cat:'title',n:'Baciato dalla fortuna',d:'La ruota ti vuole bene',r:2,w:5},{id:'tr_ruota',cat:'trail',n:'Scia della fortuna',d:'Fendenti oro e verde quadrifoglio',r:2,w:5},{id:'fr_ruota',cat:'frame',n:'Cornice quadrifoglio',d:'Bordo verde brillante',r:3,col:'#5fe08a',w:2.5},
  {id:'kf_ruota',cat:'kill',n:'Jackpot',d:'Il nemico esplode in una pioggia di rubini e monete',r:3,col:0xffc84a,w:2.5},{id:'pet_dado',cat:'pet',n:'Dado alato',d:'Un dado con le alucce che ti segue ovunque',r:3,col:0xe9dcb8,w:2.5},{id:'au_ruota',cat:'aura',n:'Ruota del destino',d:'Gli spicchi della ruota ti girano ai piedi',r:4,col:0xffd24a,w:1}];
 for(const c of L){c.festa='ruota';c.p=COS_P[c.r];COS_LIST.push(c);COS_BY[c.id]=c;}   // «festa»: non si vende e non si regala (98n)
 Object.defineProperty(COS_BY.tr_ruota,'col',{get:()=>Math.floor(G.time*6)%2?0xffd24a:0x5fe08a});}
const RUO_COS=()=>COS_LIST.filter(c=>c.festa==='ruota'),ruoCosNo=()=>RUO_COS().filter(c=>!COS.own.includes(c.id));
const _kfRuo=killFx;killFx=function(c,x,y,big){if(c.id!=='kf_ruota')return _kfRuo.apply(this,arguments);const k=big?1.8:1;for(const [col,n] of [[0xffd24a,16],[0xff3f66,12],[0xfff0b4,7]])burst(x,y+.2,col,Math.round(n*k),5,8,.75);fxPillar(x,0,0,0xffc84a,.4*k,4.5*k,.5);fxRing(x,.06,0,0xffd24a,1.9*k,.5);if(!big&&Math.random()<.25||big)popNum(x,y+1.4,'Jackpot!','gem');};
{const C=[0xe9dcb8,0xa52a36,0x3f7a4a,0x2c8a94,0xe89a3a,0x3a5fae,0xe8b23e,0x8a48d0];let i=0,t=0;const _atRuo=auraTick;auraTick=function(dt){const c=cosOf('aura');if(!c||c.id!=='au_ruota')return _atRuo.apply(this,arguments);
  if(!hero||!hero.root.visible||(SPEC.on&&!G.specCos))return;const s=G.state;if(s!=='play'&&s!=='cellar'&&s!=='climb'&&s!=='enter'&&!(s==='shop'&&CV.on))return;t-=dt;if(t>0)return;t=.045;i++;
  for(let q=0;q<2;q++){const k=(i+q*4)%8,a=G.time*2.4+k*TAU/8;burst(P.x+Math.cos(a)*.85,P.y+.10,C[k],1,.10,.25,-.02,(P.z||0)+Math.sin(a)*.42);}};}
const _pmRuo=petModel;petModel=function(id){if(id!=='pet_dado')return _pmRuo.apply(this,arguments);const g=new THREE.Group(),d=new THREE.Group();g.add(d);arr(d,'ruota.dado',{k:1.05});const wings=[-1,1].map(s=>{const w=new THREE.Group();w.position.set(s*.17,.06,-.05);g.add(w);arr(w,'ruota.ala',{k:[s*1.15,1.15,1.15]});return w;});g.userData.parts={wings};return g;};

/* ---------- i giri ---------- */
const RUO_T=[0,30,60,120,300,600].map(m=>m*6e4),RUO_TN=['Subito','30 min','1 ora','2 ore','5 ore','10 ore'],RUO_PIANO=5,RUO_X=9.9+CBAY/2,RUO_Z=-1.72,RUO_Y=1.62;
const RU=Object.assign({d:0,t0:0,n:0,tot:0,pend:null},store.get('ruota',{}));const ruoSalva=()=>store.set('ruota',RU);
const ruoAperta=()=>(STATS.best||0)>=RUO_PIANO;
// un giorno nuovo comincia quando entri nel seminterrato, non prima
function ruoGiorno(){if(!ORA.ok||!ruoAperta()||RUO.fase)return;const g=oraGiorno();if(g>RU.d||RU.d-g>2){RU.d=g;RU.t0=oraMs();RU.n=0;ruoSalva();}}
const ruoMaturi=()=>{if(!ORA.ok||!RU.t0||RU.d!==oraGiorno())return 0;const p=oraMs()-RU.t0;return RUO_T.filter(t=>p>=t).length;};
const ruoPronti=()=>Math.max(0,ruoMaturi()-RU.n);
// quanto manca al prossimo: il giro dopo, oppure mezzanotte
function ruoProssimo(){const m=ruoMaturi(),z=oraMezz();if(m<RUO_T.length){const q=RU.t0+RUO_T[m]-oraMs();if(q<z)return {ms:q,mezz:false};}return {ms:z,mezz:true};}
function ruoSub(){if(!ruoAperta())return `Si sblocca al piano ${RUO_PIANO}`;if(!ORA.ok)return 'Serve la rete';const n=ruoPronti();return n?(n===1?'Un giro pronto':n+' giri pronti'):`Prossimo giro tra ${oraDura(ruoProssimo().ms)}`;}

/* ---------- la ruota nella stanza ---------- */
const RUO={g:new THREE.Group(),disco:new THREE.Group(),lan:new THREE.Group(),fase:'',t:0,a:0,v:0,la:0,lv:0,i:0,z:0,p:null,sp:0,idx:0};
RUO.g.position.set(RUO_X,0,RUO_Z);cellarG.add(RUO.g);SEM.mob.add(RUO.g);
if(EV.on){const liev=q=>q.traverse(o=>{o.castShadow=false;});arr(RUO.g,'ruota.cavalletto');RUO.disco.position.set(0,RUO_Y,.02);RUO.g.add(RUO.disco);arr(RUO.disco,'ruota.disco_legno');arr(RUO.disco,'ruota.disco_spicchi',{poi:liev});arr(RUO.g,'ruota.cresta',{p:[0,3.02,-.22],poi:liev});
  RUO.lan.position.set(0,2.93,.10);RUO.g.add(RUO.lan);arr(RUO.lan,'ruota.lancetta',{poi:liev});for(const [s,h] of [[1,.35],[-1,.30]])CFX.flame(RUO.g,s*.97,h,.26,0xffb050,.34);
  cvCarica('ruota').then(()=>{delete PET_THUMB.pet_dado;});}
{const ri=mesh(new THREE.TorusGeometry(1.0,.035,8,48),new THREE.MeshBasicMaterial({color:0xffd27a,transparent:true,opacity:0,depthWrite:false}),RUO_X,.03,-.55,cellarG,true);ri.rotation.x=Math.PI/2;ri.scale.set(1,.55,1);SEM.mob.add(ri);
  INTER.push({id:'ruota',x:RUO_X,y:3.35,name:'Ruota della fortuna',sub:ruoSub,ring:ri,act:()=>ruoApri()});$('interLabels').textContent='';}

/* ---------- finestra ---------- */
const ruoEl=document.createElement('section');ruoEl.className='screen';ruoEl.id='ruota';ruoEl.hidden=true;ruoEl.setAttribute('role','dialog');ruoEl.setAttribute('aria-label','Ruota della fortuna');document.body.appendChild(ruoEl);
ruoEl.innerHTML=`<aside class="ru-p"><header><h2>Ruota della fortuna</h2><button class="ghost" id="ruVia">Chiudi</button></header><div class="ru-t" id="ruT"></div><button class="big" id="ruGira"></button><p class="ru-n" id="ruN" aria-live="polite"></p>
  <div class="ru-l" id="ruL">${Object.keys(RUO_P).sort((a,b)=>RUO_PC[b]-RUO_PC[a]).map(k=>`<div${RUO_P[k].g?' class="g"':''}><i style="background:${RUO_P[k].c}"></i><span>${RUO_P[k].n}</span><b>${RUO_PC[k]}%</b></div>`).join('')}</div></aside><div class="ru-v" id="ruV" hidden></div>`;
let ruoFirma='';
function ruoDisegna(){if(ruoEl.hidden)return;const m=ruoMaturi(),n=ruoPronti(),gira=!!RUO.fase,q=ruoProssimo(),ok=ORA.ok&&RU.d===oraGiorno(),z=oraMs()+oraMezz(),f=[m,RU.n,RUO.fase,ok,Math.ceil(q.ms/1000)].join();if(f===ruoFirma)return;ruoFirma=f;
  $('ruT').innerHTML=RUO_TN.map((t,i)=>{const s=i<RU.n?'fatto':i<m?'ora':'poi',quando=RU.t0+RUO_T[i],tardi=quando>=z;return `<div class="${s}${tardi?' no':''}"><b>${t}</b><small>${s==='fatto'?'✓':s==='ora'?'Pronto':!ok?'–':tardi?'domani':oraLe(quando)}</small></div>`;}).join('');
  const b=$('ruGira');b.disabled=gira||!n||!ok;b.textContent=RUO.fase==='scheda'?'Hai vinto!':gira?'Gira…':n?(n>1?`Gira la ruota (${n})`:'Gira la ruota'):!ORA.ok?'Serve la rete':q.mezz?`Nuovi giri tra ${oraDura(q.ms)}`:`Prossimo tra ${oraDura(q.ms)}`;
  $('ruN').textContent=!ORA.ok?'Senza rete non si sa che ore sono davvero: riprova appena sei collegato.':'Il tempo passa anche a gioco chiuso. A mezzanotte si riparte con un giro subito.';}
function ruoApri(){if(G.state!=='cellar'||RUO.fase)return;if(!ruoAperta()){toast('La ruota è ferma',`Raggiungi il piano ${RUO_PIANO} e potrai girarla ogni giorno`);sfx('ui');return;}
  ruoGiorno();if(!ORA.ok)oraChiedi().then(()=>{ruoGiorno();ruoDisegna();});G.state='ruota';clearInput();['prompt','bUse','touch'].forEach(id=>$(id).hidden=true);document.body.classList.add('in-ruota');P.vx=0;$('ruV').hidden=true;ruoFirma='';ruoEl.hidden=false;ruoDisegna();sfx('ui');ruoFuoco();}
const ruoFuoco=()=>setTimeout(()=>{if(ruoEl.hidden||isTouch&&!PAD.on)return;const v=$('ruV'),b=!v.hidden?v.querySelector('button'):$('ruGira').disabled?$('ruVia'):$('ruGira');if(b)b.focus();},60);
function ruoChiudi(){if(RUO.fase)return;ruoEl.hidden=true;document.body.classList.remove('in-ruota');if(G.state==='ruota'){G.state='cellar';clearInput();$('touch').hidden=!isTouch;canvas.focus();}sfx('ui');}

/* ---------- un giro ---------- */
function ruoEsce(){let x=Math.random()*100;for(let i=0;i<RUO_SP.length;i++)if((x-=RUO_SP[i][1])<0)return i;return 0;}
function ruoScegliEroe(){const L=CLASSES.filter(c=>!c.ferro&&!UNL.u[c.id]&&UNLOCK[c.id]&&(c.tier||0)<3&&(UNL.frag[c.id]||0)<fragNeed(c));if(!L.length)return null;const w=c=>[6,3,1][c.tier||0]||1;let x=Math.random()*L.reduce((s,c)=>s+w(c),0);for(const c of L)if((x-=w(c))<0)return c;return L[0];}
// il premio si decide e si salva prima che la ruota parta: chiudere il gioco a metà giro non lo cambia e non lo perde
function ruoPremio(k){const p={k};if(k==='framm'){const c=ruoScegliEroe();if(c)p.id=c.id;else p.v=300;}else if(k==='cosm'){const L=ruoCosNo();if(L.length){let x=Math.random()*L.reduce((s,c)=>s+c.w,0);p.id=L[L.length-1].id;for(const c of L)if((x-=c.w)<0){p.id=c.id;break;}}else p.v=1500;}else if(RUO_P[k].v)p.v=RUO_P[k].v;return p;}
function ruoGira(){if(RUO.fase||G.state!=='ruota')return;ruoGiorno();if(!ruoPronti())return;const i=RUO.forza!=null?RUO.forza:ruoEsce(),k=RUO_SP[i][0];RU.n++;RU.tot++;RU.pend=ruoPremio(k);ruoSalva();
  const l=TAU*RUO_SP[i][1]/100,arr_=RUO_A[i]+l*rand(.14,.86);RUO.fase='gira';RUO.t=0;RUO.a0=RUO.a;let g=arr_-RUO.a;g=((g%TAU)+TAU)%TAU-TAU*(6+(Math.random()*2|0));RUO.da=g;RUO.dur=rand(5.4,6.2);RUO.idx=ruoSopra();$('ruV').hidden=true;ruoFirma='';ruoDisegna();sfx('slam');shake(.06);padRumble(.4);}
const ruoSopra=()=>{const a=((RUO.a%TAU)+TAU)%TAU;let i=RUO_A.length-1;while(i>0&&RUO_A[i]>a)i--;return i;};
// dà il premio in sospeso; torna la scheda da mostrare
function ruoDai(){const p=RU.pend;if(!p)return null;RU.pend=null;const D={k:p.k,n:RUO_P[p.k].n,d:'',css:RUO_P[p.k].c,b:null};
  if(p.k==='framm'&&p.id){const c=clsOf(p.id),n=UNL.frag[p.id]=(UNL.frag[p.id]||0)+1,q=fragNeed(c);saveUnl();D.n=`Frammento: ${c.name}`;D.d=n>=q?'Li hai tutti: sbloccalo al piedistallo delle classi.':`Ne hai ${n} su ${q}.`;D.img=heroThumb(c);}
  else if(p.k==='cosm'&&p.id){const c=COS_BY[p.id];if(!COS.own.includes(p.id))COS.own.push(p.id);saveCos();D.n=c.n;D.d=c.d+'. Si vince solo alla ruota.';D.css=COS_R[c.r].css;D.pic=cosPic(c);D.cos=p.id;D.b=['usa','Usalo subito'];D.sopra=`Cosmetico ${COS_R[c.r].n}`;}
  else if(RUO_P[p.k].cr){D.cr=CRATES.find(c=>c.id===p.k);D.o=crateRoll(D.cr);D.d=D.cr.d+'.';D.b=['cassa','Apri la cassa'];}
  else{addCoins(p.v);D.n=p.v+' rubini';D.d=p.k==='framm'?'Hai già tutti gli eroi: al posto del frammento, rubini.':p.k==='cosm'?'Hai già tutti i cosmetici della ruota: al loro posto, rubini.':p.v>=1000?'Che colpo!':'Subito nella tua borsa.';}
  ruoSalva();return D;}
function ruoFine(){const D=ruoDai();if(!D){RUO.fase='';return;}RUO.fase='scheda';RUO.D=D;const v=$('ruV'),raro=RUO_P[D.k].g,col=parseInt(D.css.slice(1),16);v.style.setProperty('--rc',D.css);
  v.innerHTML=`<small>${D.sopra||'Hai vinto'}</small>${D.pic?`<div class="ru-pic">${D.pic}</div>`:D.img?`<div class="ru-pic"><img src="${D.img}" alt=""></div>`:''}<h3>${esc(D.n)}</h3><p>${esc(D.d)}</p><div class="row">${D.b?`<button class="big" data-ru="${D.b[0]}">${D.b[1]}</button>`:''}${D.b&&D.b[0]==='cassa'?'':`<button class="${D.b?'ghost':'big'}" data-ru="via">${D.b?'Dopo':'Continua'}</button>`}</div>`;v.hidden=false;
  const x=RUO_X,z=RUO_Z+.5;for(const [c,n] of [[0xffd27a,raro?46:20],[col,raro?40:18],[0xff3f66,raro?24:8]])burst(x,RUO_Y+.6,c,n,raro?8:5,raro?7:5,.5,z);fxRing(x,RUO_Y,z,col,raro?3.6:2.3,.7,true,0);sfx(raro?'legend':'lvl');sfx('chestBurst');if(raro){shake(.25);for(let q=1;q<5;q++)setTimeout(()=>{if(G.state==='ruota')burst(x+rand(-1.4,1.4),rand(1.6,3.4),pick([0xffd27a,0xff3f66,0x7ff0e4,col]),18,5,4,.5,z);},q*260);}padRumble(raro?1:.5);ruoFirma='';ruoDisegna();ruoFuoco();}
function ruoVia(){RUO.fase='';RUO.D=null;$('ruV').hidden=true;ruoFirma='';ruoDisegna();ruoFuoco();}
ruoEl.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='ruGira')ruoGira();else if(b.id==='ruVia')ruoChiudi();else if(b.dataset.ru&&RUO.fase==='scheda'){const D=RUO.D,a=b.dataset.ru;
  if(a==='cassa'){$('ruV').hidden=true;ruoEl.hidden=true;RUO.fase='cassa';try{crateShow(D.cr,D.o);}catch(x){console.warn('ruota',x);}return;}if(a==='usa'){COS.sel[COS_BY[D.cos].cat]=D.cos;saveCos();cosApply();sfx('equip');}else sfx('ui');ruoVia();}});
addEventListener('keydown',e=>{if(G.state!=='ruota'||e.key!=='Escape'||RUO.fase==='cassa')return;e.preventDefault();e.stopPropagation();if(RUO.fase==='scheda'){const b=ruoEl.querySelector('[data-ru="via"],[data-ru="cassa"]');if(b)b.click();}else ruoChiudi();},true);
const _pbRuo=padBack;padBack=function(){if(G.state==='ruota'&&RUO.fase!=='cassa'){if(RUO.fase==='scheda'){const b=ruoEl.querySelector('[data-ru="via"]');if(b)b.click();}else ruoChiudi();return true;}return _pbRuo.apply(this,arguments);};
Object.assign(SFX,{ruotaTic(){note(1250+Math.random()*180,{type:'triangle',dur:.035,vol:.075,f2:640});hiss({dur:.025,vol:.05,f:3200,q:2});}});

/* ---------- movimento ---------- */
function ruoTick(dt){const D=RUO.disco,L=RUO.lan,pronti=G.state==='cellar'&&RUO.pr;
  if(RUO.fase==='gira'){RUO.t+=dt;const t=RUO.t,c=.42;let a;if(t<c)a=RUO.a0+Math.sin(t/c*Math.PI/2)*.16;   // un po' di rincorsa all'indietro
    else{const u=Math.min(1,(t-c)/RUO.dur),e=1-Math.pow(1-u,3.1);a=RUO.a0+.16+(RUO.da-.16)*e;}
    RUO.a=a;const i=ruoSopra();if(i!==RUO.idx){RUO.idx=i;RUO.lv+=clamp(3+Math.abs(RUO.va||0)*2.2,3,15);const n=performance.now();if(n-(RUO.tn||0)>38){RUO.tn=n;sfx('ruotaTic');}if((RUO.va||0)>-9)burst(RUO_X,2.72,0xffe2a0,2,1.6,1.4,.3,RUO_Z+.25);}
    if(t>c+RUO.dur+.45)ruoFine();}
  else if(RUO.fase==='cassa'){if($('crateFx').hidden){ruoEl.hidden=false;ruoVia();}}
  else if(pronti)RUO.a+=Math.sin(G.time*.8)*.0006;
  RUO.va=dt>0?(RUO.a-(RUO.ap==null?RUO.a:RUO.ap))/dt:0;RUO.ap=RUO.a;D.rotation.z=RUO.a;
  // la lancetta batte sui pioli e torna su, come una molla
  RUO.lv+=(-RUO.la*420-RUO.lv*13)*dt;RUO.la=clamp(RUO.la+RUO.lv*dt,-.2,.62);L.rotation.z=RUO.la;
  if(pronti&&Math.random()<dt*5){const a=Math.random()*TAU;burst(RUO_X+Math.cos(a)*1.15,RUO_Y+Math.sin(a)*1.15,Math.random()<.5?0xffe2a0:0xffd24a,1,.4,.9,-.08,RUO_Z+.2);}
  if(G.state==='ruota'){const x=RUO_X-1.72;P.x+=(x-P.x)*damp(dt,6);P.vx=0;P.face=1;if(hero)hero.root.position.x=P.x;}}
const ruoV=new THREE.Vector3(),ruoW=new THREE.Vector3();
const _ucRuo=updCamera;updCamera=function(dt){_ucRuo.apply(this,arguments);if(G.scene!=='cellar'){if(RUO.fase||!ruoEl.hidden){RUO.fase='';ruoEl.hidden=true;document.body.classList.remove('in-ruota');}RUO.z=0;return;}if(cellarG.visible&&!SALA.on)try{ruoTick(dt);}catch(e){console.warn('ruota',e);RUO.fase='';}
  RUO.z+=((G.state==='ruota'?1:0)-RUO.z)*damp(dt,4.2);if(RUO.z<.002||SALA.on)return;
  // il riquadro sta a destra: la ruota va al centro dello spazio che resta
  const lar=innerWidth/schermoH(),stretto=lar<1.15,d=stretto?9.6:7.4,h=2*d*Math.tan(camera.fov*Math.PI/360),sp=stretto?0:h*lar*.205,su=stretto?-1.15:0;ruoV.set(RUO_X+sp,1.95+su,RUO_Z+d);ruoW.set(RUO_X+sp,1.86+su,RUO_Z);const e=RUO.z;camera.position.lerp(ruoV,e);ruoV.copy(camLook).lerp(ruoW,e);camera.lookAt(ruoV);};
setInterval(()=>{if(G.scene!=='cellar'||document.hidden)return;if(G.state==='cellar'&&!G.ctut)ruoGiorno();RUO.pr=ruoAperta()?ruoPronti():0;if(G.state==='ruota')ruoDisegna();
  // la prima volta: un avviso solo, a mani libere
  if(RUO.pr&&G.state==='cellar'&&!(G.fadeTarget>0)&&!G.ctut&&!store.get('ruota-v',0)&&!document.querySelector('.screen:not([hidden]),#newsBox:not([hidden])')&&$('nameGate').hidden&&(RUO.av=(RUO.av||0)+1)>6){store.set('ruota-v',1);toast('La ruota della fortuna','È accanto alle scale: un giro gratis subito e altri durante il giorno');sfx('lvl');fxRing(RUO_X,.06,-.4,0xffd27a,2.6,.8);}
  if(RU.pend&&!RUO.fase&&G.state==='cellar'){const D=ruoDai();if(D)toast(D.n,'Il premio del tuo ultimo giro di ruota');}},500);
{const st=document.createElement('style');st.textContent=`#ruota{display:block;padding:0;background:none;pointer-events:none}#ruota[hidden]{display:none}
#ruota .ru-p{pointer-events:auto;position:absolute;right:calc(16px + env(safe-area-inset-right,0px));top:50%;transform:translateY(-50%);display:grid;gap:12px;width:min(400px,40vw);max-height:calc(100% - 20px);overflow:auto;padding:16px 18px;background:rgba(20,14,12,.95);border:2px solid #8a5a30}
.ru-p header{display:flex;align-items:center;justify-content:space-between;gap:10px}.ru-p h2{margin:0;font-size:24px;line-height:1.1;color:#ffd27a}.ru-p header .ghost{min-height:40px;padding:6px 14px;font-size:14px}
.ru-t{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}.ru-t div{display:grid;gap:2px;justify-items:center;padding:7px 2px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);white-space:nowrap}.ru-t b{font-size:12.5px;color:var(--ink)}.ru-t small{font-size:12px;color:var(--ink-2)}
.ru-t .ora{border-color:#ffd27a;background:rgba(255,210,122,.16)}.ru-t .ora small{color:#ffd27a;font-weight:700}.ru-t .fatto{opacity:.5}.ru-t .fatto small{color:var(--xp)}.ru-t .no{opacity:.45}
#ruGira:disabled{opacity:.6;filter:saturate(.5);cursor:default}#ruGira{width:100%;font-variant-numeric:tabular-nums}.ru-n{margin:0;font-size:13px;line-height:1.35;color:var(--ink-2)}
.ru-l{display:grid;gap:3px 14px;grid-template-columns:repeat(auto-fit,minmax(165px,1fr))}.ru-l div{display:grid;grid-template-columns:14px minmax(0,1fr) auto;align-items:center;gap:8px;font-size:13px;color:var(--ink);line-height:1.5}.ru-l i{width:14px;height:14px;border:1px solid rgba(0,0,0,.5)}.ru-l b{font-variant-numeric:tabular-nums}.ru-l .g span,.ru-l .g b{color:#ffd27a}
.ru-v{box-sizing:border-box;pointer-events:auto;position:absolute;left:calc((100% - min(400px,40vw) - 16px)/2);bottom:calc(14px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);display:grid;justify-items:center;gap:5px;width:min(400px,50vw);padding:12px 18px 14px;text-align:center;background:rgba(14,11,18,.95);border:2px solid var(--rc,#ffd27a);animation:ru-su .28s ease-out}@keyframes ru-su{from{translate:0 24px;opacity:0}}
.ru-v[hidden]{display:none}.ru-v small{font-size:14px;color:var(--ink-2)}.ru-v h3{margin:0;font-family:var(--f-display);font-weight:400;font-size:clamp(20px,3vw,30px);line-height:1.12;color:#ffd27a}.ru-v p{margin:0;font-size:14px;line-height:1.35;color:var(--ink)}.ru-v .row{margin-top:4px}.ru-pic{display:grid;place-items:center;height:76px}.ru-pic img{max-height:76px;image-rendering:pixelated}.ru-pic .cos-pic{width:74px;height:74px}
body.in-ruota :is(#cellarHud,#prompt,#touch,#interLabels,#hint,#tutBox,#semOggi,#fstConto){visibility:hidden}
@media (max-height:500px){#ruota .ru-p{gap:7px;padding:9px 12px;width:min(390px,45vw)}.ru-p h2{font-size:18px}.ru-p header .ghost{min-height:36px}.ru-t div{padding:4px 1px}.ru-t b,.ru-t small{font-size:11px}.ru-n{display:none}.ru-l{gap:0 12px;grid-template-columns:repeat(2,minmax(0,1fr))}.ru-l div{font-size:11.5px;gap:6px;grid-template-columns:11px minmax(0,1fr) auto;line-height:1.55}.ru-l span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ru-l i{width:11px;height:11px}.ru-v{width:min(400px,calc(100% - min(390px,45vw) - 70px));padding:8px 10px 10px;gap:3px;left:calc((100% - min(390px,45vw) - 16px)/2)}.ru-v p{font-size:13px}.ru-pic{height:52px}.ru-pic img{max-height:52px}.ru-pic .cos-pic{width:52px;height:52px}}
@media (max-aspect-ratio:23/20){#ruota .ru-p{right:50%;top:auto;bottom:calc(12px + env(safe-area-inset-bottom,0px));transform:translateX(50%);width:calc(100% - 24px);max-height:52%}.ru-v{left:50%;bottom:auto;top:16px;width:min(400px,calc(100% - 24px))}}`;document.head.appendChild(st);}
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{RU,RUO,ORA,ruoApri,ruoGira});
