/* =====================================================================
   FESTE DEL CALENDARIO
   Si accendono e si spengono da sole con la data del telefono o del computer. Una festa cambia quattro cose:
   addobbi (stanze e seminterrato), nemici (un personaggio della festa), una regola di gioco, premi che dopo non si prendono più.
   Per aggiungerne una: una voce in FESTE, i suoi pezzi in modelli/oggetti/feste.py → eroi/c_feste, i premi in FST_PREMI.
   Per provarla fuori stagione: #festa=capodanno nell'indirizzo; #festa=no le spegne.
   Capodanno (29 dicembre - 6 gennaio): lenticchie d'oro, bancarella dell'Anno Nuovo, l'Anno Vecchio che non vuole andarsene, razzi nei barili.
   ===================================================================== */
const FESTE={capodanno:{n:'Capodanno nella torre',da:[12,29],a:[1,6],gett:'lenticchie d\'oro',get1:'lenticchia d\'oro',
  dentro:'Raccogli le lenticchie d\'oro e portale alla bancarella, accanto al piedistallo.',regola:'Dai barili può partire un razzo che punta i nemici.',col:0xffd27a}};
function fstOggi(d){d=d||new Date();const h=/[#&]festa=(\w+)/.exec(location.hash);if(h)return FESTE[h[1]]?h[1]:null;const q=(d.getMonth()+1)*100+d.getDate();
  for(const k in FESTE){const a=FESTE[k].da[0]*100+FESTE[k].da[1],b=FESTE[k].a[0]*100+FESTE[k].a[1];if(a<=b?q>=a&&q<=b:q>=a||q<=b)return k;}return null;}
const FST={k:fstOggi(),ra:[],col:null,vis:null,det:{},v:null};
const fstOn=()=>!!FST.k&&EV.on,fstF=()=>FESTE[FST.k];
// l'anno che comincia: da agosto in poi è il prossimo
const fstAnno=()=>{const d=new Date();return d.getFullYear()+(d.getMonth()>6?1:0);};
function fstGiorni(){const f=fstF();if(!f)return 0;const d=new Date(),o=new Date(d.getFullYear(),d.getMonth(),d.getDate());let e=new Date(d.getFullYear(),f.a[0]-1,f.a[1]);if(e<o)e=new Date(d.getFullYear()+1,f.a[0]-1,f.a[1]);return Math.round((e-o)/864e5);}
/* ---------- gettoni: quelli avanzati a festa finita diventano rubini ---------- */
const FSS=Object.assign({k:null,anno:0,n:0},store.get('feste',{})),fstSalva=()=>store.set('feste',FSS),FST_CAMBIO=5;
function fstConta(){const an=fstAnno();if(FSS.n>0&&(FSS.k!==FST.k||FSS.k&&FSS.anno!==an)){const r=FSS.n*FST_CAMBIO,n=FSS.n;FSS.n=0;fstSalva();addCoins(r);setTimeout(()=>toast('La festa è finita',`${n} gettoni avanzati sono diventati ${fmtC(r)} rubini`),2600);}if(FST.k&&(FSS.k!==FST.k||FSS.anno!==an)){FSS.k=FST.k;FSS.anno=an;fstSalva();}}
const fstPiu=n=>{fstConta();FSS.n+=n;fstSalva();fstHud();};
/* ---------- premi ---------- */
VARS.gala={n:'Veglione',p:0,c:'#ff8ac0',festa:'capodanno',r:4};
TEMI.gala={n:'Gran veglione',d:'Cilindro, frange d\'oro e papillon: il primo a brindare, l\'ultimo ad andare via.',via:['piuma'],pol:'coriandoli',c:{acciaio:0x3a3f78,acciaio2:0x23264e,oro:0xf2c04a,stoffa:0x2a2e66,stoffa2:0xe04a86,stoffa3:0xf078b0,cuoio:0x1e1c38,cuoio2:0x3a3660,bianco:0xfbf6ee,gemma:0xffe08a,capelli:0x2a2e66,pelo:0x2a2e66,lana:0xf4ece0}};
TEMA_N.gala=[['Maschera di mezzanotte','Mezza maschera con le piume, spalline leggere e coriandoli che la seguono.'],['Ultimo rintocco','L\'orologio di mezzanotte dietro la testa e due calici che non si svuotano mai.']];
TEMA_POL.coriandoli={n:14,v:-.38,r:.58,f:'p',s:.026,c:0xffd27a,giro:.8};
{const L=[{id:'tr_festa',cat:'trail',n:'Scia di stelline',d:'I fendenti lasciano scintille come una stellina di Capodanno',r:3,col:0xffc84a,festa:'capodanno'},
  {id:'kf_festa',cat:'kill',n:'Gran finale',d:'Ogni nemico sconfitto diventa un fuoco d\'artificio',r:4,col:0xff8ac0,festa:'capodanno'},
  {id:'au_festa',cat:'aura',n:'Coriandoli',d:'Coriandoli che ti piovono sempre addosso',r:2,col:0xff8ac0,festa:'capodanno'},
  {id:'ti_festa',cat:'title',n:'Re del veglione',d:'Per chi ha fatto festa nella torre',r:2,festa:'capodanno'}];for(const c of L){c.p=COS_P[c.r];COS_LIST.push(c);COS_BY[c.id]=c;}}
const FST_PREMI={capodanno:[{t:'skin',v:'gala',p:120},{t:'cos',v:'kf_festa',p:80},{t:'cos',v:'tr_festa',p:60},{t:'cos',v:'au_festa',p:40},{t:'cos',v:'ti_festa',p:15}]};
// non si vendono e non si regalano: niente bottega, niente rinnovo delle skin
{const f=(L,t)=>L.filter(t),_ct=cosToday;cosToday=function(){const L=COS_LIST.splice(0),q=L.filter(c=>!c.festa);COS_LIST.push(...q);try{return _ct.apply(this,arguments);}finally{COS_LIST.length=0;COS_LIST.push(...L);}};
  const senza=fn=>function(){const g=VARS.gala;delete VARS.gala;try{return fn.apply(this,arguments);}finally{VARS.gala=g;}};dailySkins=senza(dailySkins);
  const _rv=regValida;regValida=function(k){if(typeof k==='string'&&(k.startsWith('k:')&&COS_BY[k.slice(2)]&&COS_BY[k.slice(2)].festa||k.startsWith('s:')&&(VARS[sParse(k.slice(2)).v]||{}).festa))return false;return _rv.apply(this,arguments);};
  const _sr=skVarRar;skVarRar=function(v){const V=VARS[v];return V&&V.festa?V.r:_sr(v);};
  const _ws=wrSkins;wrSkins=function(){const L=_ws.apply(this,arguments);for(const x of L)if(x.k&&(VARS[sParse(x.k).v]||{}).festa)x.sub=`${RARITY[x.r].name} · premio di Capodanno`;return L;};}
// la skin ha i suoi pezzi nel file delle feste
const _tmFst=temaMetti;temaMetti=function(R,v){if(v==='gala'&&EV.on&&!CV_PAL.feste){cvCarica('feste').then(()=>{if(CV_PAL.feste&&R.tema!==v)try{_tmFst(R,v);}catch(e){console.warn('veglione',e);}temaMini(R.cls);});return;}return _tmFst.apply(this,arguments);};
/* ---------- fuochi d'artificio ---------- */
const FST_C=[0xff4d6a,0xffd27a,0x7fe08a,0x8fdcff,0xff8ac0,0xc7a8ff];
function fstBotto(x,y,k,z){const a=pick(FST_C),b=pick(FST_C);k=k||1;burst(x,y,a,Math.round(26*k),7.5*k,2.4,.32,z);burst(x,y,b,Math.round(16*k),4.5*k,2,.30,z);burst(x,y,0xffffff,Math.round(7*k),2.5,1,.2,z);fxRing(x,y,z||0,a,1.9*k,.42,true,0);flashLight(x,y,a,2.2*k,.35);
  if(audioOk()){const d=Math.abs(x-P.x),v=Math.max(0,1-d/26);if(v>.05){note(150,{dur:.16,vol:.13*v*k,f2:46});for(let i=0;i<5;i++)note(1500+Math.random()*2200,{dur:.03,vol:.018*v,type:'square',at:AU.ctx.currentTime+.10+i*.045+Math.random()*.03});}}}
const _kfFst=killFx;killFx=function(c,x,y,big){if(c.id!=='kf_festa')return _kfFst.apply(this,arguments);const k=big?1.5:.8;burst(x,y,0xffd27a,10,2,9,.1);later(.22,()=>fstBotto(x,Math.min(CEIL-1,y+2.6),k));if(big)for(let i=1;i<4;i++)later(.22+i*.2,()=>fstBotto(x+rand(-3,3),rand(4,8),1));};
const _auFst=auraTick;auraTick=function(dt){const r=_auFst.apply(this,arguments),c=cosOf('aura');if(c&&c.id==='au_festa'&&auraT===.075&&hero&&hero.root.visible)burst(P.x+rand(-.8,.8),P.y+rand(2.0,2.6),pick(FST_C),1,.5,.2,.10,(P.z||0)+rand(-.4,.4));return r;};
const _utFst=updTrail;updTrail=function(dt){const r=_utFst.apply(this,arguments),c=cosOf('trail');if(c&&c.id==='tr_festa'&&P.atk&&P.atk.t>P.atk.wind&&P.atk.t<P.atk.wind+P.atk.act+.06&&Math.random()<dt*46){const a=(P.atk.t-P.atk.wind)*9-1;burst(P.x+P.face*(1.0+Math.cos(a)*.7),P.y+1.2+Math.sin(-a)*.9,Math.random()<.6?0xffe08a:0xffffff,2,1.6,1.4,.35,(P.z||0)+.2);}return r;};
// razzo: esce dal barile, sale, cerca un nemico e scoppia
function fstRazzo(x){if(FST.ra.length>5)return;const g=new THREE.Group();g.position.set(x,.8,.1);scene.add(g);arr(g,'feste.razzo',{k:.72});FST.ra.push({g,x,y:.8,vx:rand(-1.5,1.5),vy:4,t:0,a:0});if(audioOk())note(420,{dur:.5,vol:.05,type:'sawtooth',f2:1500});burst(x,.7,0xffe08a,12,3,3);}
function fstRazziTick(dt){for(let i=FST.ra.length-1;i>=0;i--){const r=FST.ra[i];r.t+=dt;if(G.scene!=='tower'){scene.remove(r.g);FST.ra.splice(i,1);continue;}
    let e=null,bd=17;for(const q of G.enemies)if(!q.dead&&!(q.spawnT>0)&&q.pvp==null&&!q.net){const d=Math.hypot(q.x-r.x,q.y+q.h*.5-r.y);if(d<bd){bd=d;e=q;}}
    if(r.t>.42&&e){const d=Math.max(.1,bd),sp=15;r.vx=approach(r.vx,(e.x-r.x)/d*sp,52*dt);r.vy=approach(r.vy,(e.y+e.h*.55-r.y)/d*sp,52*dt);}else{r.vy=approach(r.vy,10,22*dt);r.vx*=1-dt;}
    r.x+=r.vx*dt;r.y+=r.vy*dt;const an=Math.atan2(-r.vx,r.vy);r.a+=(Math.atan2(Math.sin(an-r.a),Math.cos(an-r.a)))*Math.min(1,dt*14);r.g.position.set(r.x,r.y,.1);r.g.rotation.set(0,r.t*7,0);r.g.rotation.order='ZYX';r.g.rotation.z=r.a;if(Math.random()<dt*60)burst(r.x-Math.sin(-r.a)*.5,r.y-Math.cos(r.a)*.5,Math.random()<.5?0xffb45a:0xffe08a,1,.8,-.5,.15);
    if(e&&bd<1.0||r.y>CEIL-1.2||r.y<.15||r.t>3){scene.remove(r.g);FST.ra.splice(i,1);fstBotto(r.x,r.y,1.05);if(Math.abs(r.x-P.x)<9)shake(.14);for(const q of G.enemies)if(!q.dead&&!(q.spawnT>0)&&q.pvp==null&&!q.net&&Math.hypot(q.x-r.x,q.y+q.h*.5-r.y)<2.5+q.w*.4)hzHit(q,weaponDamage()*(q.type==='boss'?1.2:1.7),q.x>=r.x?1:-1,{kb:5,ky:5,stun:.5});}}}
const _blFst=barrelLoot;barrelLoot=function(bx){const r=_blFst.apply(this,arguments);if(fstOn()&&G.scene==='tower'&&!G.pvp&&!G.tutorial&&Math.random()<.35)fstRazzo(bx);return r;};
/* ---------- lenticchie d'oro: cadono, rimbalzano e ti raggiungono ---------- */
FST.le=[];FST.leM=null;const fstO=new THREE.Object3D();
function fstLenti(x,y,n){if(!CV_PAL.feste){fstPiu(n);return;}if(!FST.leM){const D=avPezzo('feste.lenticchia');FST.leM=new THREE.InstancedMesh(avGeo(D,arrP('feste.lenticchia'),'a'),avMat(),48);FST.leM.count=0;FST.leM.frustumCulled=false;FST.leM.userData.skipOl=true;scene.add(FST.leM);}
  for(let i=0;i<n;i++)if(FST.le.length<48)FST.le.push({x,y:y+rand(0,.6),z:rand(-.2,.5),vx:rand(-3.5,3.5),vy:rand(6,11),r:rand(0,6),t:0,w:rand(.7,1.2)});else fstPiu(1);}
function fstLentiTick(dt){const L=FST.le,M=FST.leM;if(!M)return;if(!L.length){if(M.count)M.count=0;return;}let k=0,pr=0;for(const c of L){c.t+=dt;c.r+=dt*7;if(G.scene!=='tower'||c.t>9){c.via=1;pr++;continue;}
    if(c.t<c.w||P.dead){c.vy+=GRAV*.8*dt;c.x+=c.vx*dt;c.y+=c.vy*dt;if(c.y<.2){c.y=.2;c.vy=Math.abs(c.vy)>3?-c.vy*.5:0;c.vx*=.6;}}else{const q=1-Math.exp(-dt*(4+Math.min(1,(c.t-c.w)*2)*18));c.x+=(P.x-c.x)*q;c.y+=(P.y+1.1-c.y)*q;c.z+=(0-c.z)*q;if(Math.hypot(P.x-c.x,P.y+1.1-c.y)<.6){c.via=1;pr++;burst(c.x,c.y,0xffe08a,3,2,1.5,.3);continue;}}
    fstO.position.set(c.x,c.y,c.z);fstO.rotation.set(0,c.r,0);fstO.scale.setScalar(1.05);fstO.updateMatrix();M.setMatrixAt(k++,fstO.matrix);}
  M.count=k;M.instanceMatrix.needsUpdate=true;if(pr){FST.le=L.filter(c=>!c.via);fstPiu(pr);sfx('xp');popNum(P.x,P.y+2.6,'+'+pr+(pr>1?' lenticchie':' lenticchia'),'xp');}}
const _keFst=killEnemy;killEnemy=function(e){const vivo=e&&!e.dead&&fstOn()&&G.scene==='tower'&&!G.pvp&&!G.tutorial&&e.pvp==null,r=_keFst.apply(this,arguments);if(vivo&&e.dead&&!e.escaped)try{if(fstVecchio(e))fstAddio(e);else if(e.type==='boss')fstLenti(e.x,e.y+1.5,8);else if(!e.summon&&Math.random()<.25)fstLenti(e.x,e.y+e.h*.6,1);}catch(x){console.warn('festa',x);}return r;};
/* ---------- l'Anno Vecchio ---------- */
const fstVecchio=e=>e.ename==='Anno Vecchio';
BLOOD.vecchio=[0xffd27a,0xff8ac0];
const FST_V={arriva:['Altri cinque minuti! Non ho finito.','Io da qui non me ne vado.','Il {n}? Troppo giovane, non è pronto.','Chi ha invitato i coriandoli?'],colpo:['Ahia! Rispetto per gli anziani!','Avevo ancora dei propositi da fare!','Dicembre mi è volato…','La schiena! Trecentosessantacinque giorni di schiena!'],
  via:['E va bene… buon anno.','Ricordatevi di me…','Salutatemi febbraio.','Lascio il posto ai giovani.'],bimbo:['Buon {n}!','Ciao! Io sono il {n}!','Quest\'anno si vince!','Auguri a tutti!']};
const fstDice=k=>pick(FST_V[k]).replace('{n}',fstAnno());
function fstVesti(e){const p=e.parts;if(!p||p.fstV||!CV_PAL.feste)return;const R=p.rig;if(!R||!R.arms||!R.head)return;p.fstV=1;const via=[];p.root.traverse(o=>{if(o!==p.root&&(o.isMesh||o.isPoints||o.isSkinnedMesh)&&!avvSotto(o,p.bar)&&!(p.circle&&avvSotto(o,p.circle)))via.push(o);});for(const o of via)o.visible=false;
  const mat=bmMat();mat.emissive.setHex(0xaebfe0);mat.emissiveIntensity=.07;mat.userData.baseE=mat.emissive.clone();mat.userData.baseI=.07;p.mats=[mat];const m=(g,n,o)=>arr(g,'feste.'+n,Object.assign({mat,col:{stoffa2:0x4644b8,oro:0xf2c04a}},o));
  m(R.pelvis,'v_veste');m(R.torso,'v_busto');m(R.head,'v_testa',{k:1.15/(R.head.scale.x||1)});R.arms.forEach(a=>{m(a.sh,'v_braccio');m(a.el,'v_avamb');});m(R.arms[0].wr,'v_bastone',{p:[0,-.06,0]});}
function fstVecchioArriva(x){const _r=Math.random;let e;Math.random=()=>.99;try{e=spawnEnemy('mage',{x});}finally{Math.random=_r;}if(!e)return;Object.assign(e,{elite:false,emod:'',ename:'Anno Vecchio',sc:1.32,stunT:2});e.hp*=3.4;e.maxHp=e.hp;e.w*=1.15;e.h*=1.25;fstVesti(e);FST.v=e;
  later(.8,()=>{if(e.dead)return;avvDi(Object.assign(e,{alt:e.h*1.1+1.5}),fstDice('arriva'),3);if(audioOk())for(let i=0;i<3;i++)note(196,{dur:1.1,vol:.07,type:'triangle',at:AU.ctx.currentTime+i*.55});fxRing(e.x,.12,-.3,0xc7a8ff,3.4,.5);});return e;}
const _sfFst=startFloor;startFloor=function(f){FST.v=null;FST.bi&&fstBimboVia();const r=_sfFst.apply(this,arguments);if(!fstOn()||G.tutorial||G.pvp||G.horde)return r;cvCarica('feste');
  if(f<=1)FST.ult=0;if(evSolo()&&!G.event&&f>=3&&!isBossFloor(f)&&!isSafeFloor(f)&&f-(FST.ult||0)>=4&&(FST.forza||Math.random()<.34)){FST.forza=false;FST.ult=f;later(2.6,()=>{if(G.floor===f&&G.scene==='tower'&&G.state==='play')fstVecchioArriva(clamp(P.x+(P.x>0?-9:9),-HALF+5,GATE_X-6));});}return r;};
const _heFst=hitEnemy;hitEnemy=function(e){const r=_heFst.apply(this,arguments);if(e&&fstOn()&&fstVecchio(e)&&!e.dead&&G.time-(e.parT||-9)>4.5&&Math.random()<.35&&!avvParla(e)){e.parT=G.time;avvDi(Object.assign(e,{alt:e.h*1.1+1.3}),fstDice('colpo'),1.8);}return r;};
// se ne va in un fuoco d'artificio e al suo posto arriva l'Anno Nuovo
function fstAddio(e){const x=e.x,y=e.y;if(e.parts){e.parts.root.visible=false;}G.corpses=(G.corpses||[]).filter(c=>{if(c.e!==e)return true;try{scene.remove(e.parts.root);}catch(q){}return false;});avvZitto(e);fstBotto(x,y+1.8,1.5);shake(.25);sfx('win');popNum(x,y+4,fstDice('via'),'crit');fstLenti(x,y+1.4,12);later(.45,()=>fstBimbo(x,groundAt(x,y)));for(let i=0;i<6;i++)later(.4+i*.3,()=>fstBotto(clamp(x+rand(-7,7),-HALF+2,GATE_X-2),rand(5,10),.9,-1.5));}
function fstBimboModello(par){const g=new THREE.Group();par.add(g);const c=evG(g,0,0,0),t=evG(c,0,.56,0),b=[evG(c,-.17,.47,.02),evG(c,.17,.47,.02)];arr(c,'feste.b_corpo');arr(t,'feste.b_testa');b.forEach((q,i)=>arr(q,'feste.b_braccio',{k:i?[1,1,1]:[-1,1,1]}));return {g,c,t,b,saluta(tm){c.position.y=Math.abs(Math.sin(tm*5))*.05;t.rotation.z=Math.sin(tm*3.1)*.12;b[1].rotation.z=2.5+Math.sin(tm*11)*.38;b[0].rotation.z=-.45-Math.sin(tm*5)*.2;}};}
function fstBimbo(x,y){if(G.scene!=='tower'||!CV_PAL.feste)return;fstBimboVia();const B=fstBimboModello(scene);B.x=x;B.y=y;B.tt=0;FST.bi=B;B.g.scale.setScalar(.01);avvDi({get x(){return B.x;},get y(){return B.g.position.y;},z:0,alt:2.1},fstDice('bimbo'),2.8);if(audioOk())[523,659,784,1047].forEach((f,i)=>note(f,{dur:.18,vol:.06,type:'triangle',at:AU.ctx.currentTime+i*.11}));}
function fstBimboVia(){if(FST.bi){scene.remove(FST.bi.g);disposeObj(FST.bi.g);FST.bi=null;}}
function fstBimboTick(dt){const B=FST.bi;if(!B)return;if(G.scene!=='tower'){fstBimboVia();return;}B.tt+=dt;const u=clamp(B.tt/.45,0,1),v=clamp((B.tt-3.3)/1.5,0,1);B.g.scale.setScalar(Math.max(.01,easeOutBack(u))*1.35);B.g.position.set(B.x,B.y+v*v*9,.4);B.g.rotation.y=(P.x>B.x?.35:-.35)*(1-v)+v*9;B.saluta(B.tt);if(v>0&&Math.random()<dt*50)burst(B.x+rand(-.3,.3),B.g.position.y,Math.random()<.5?0xffe08a:0xffffff,1,1,-2,.2);if(v>=1){fstBotto(B.x,B.y+9.5,1.3);fstBimboVia();}}
/* ---------- addobbi delle stanze ---------- */
// due arredi del piano lasciano il posto a quelli della festa; ghirlande sotto le arcate, lanterne, orologio, cielo di notte coi fuochi
function fstStanza(S,f){if(!fstOn())return;const q=(f*7)%10,L=[['tavolata',2.8,'c'],['palloncini',1.4,'c'],['cassarazzi',2.4,'c'],['bottigliona',1.2,'c'],['palloncini',1.4,'c']],lib=S.l.map((o,i)=>i).filter(i=>S.l[i][2]!=='m');
  for(let k=0;k<Math.min(4,lib.length);k++){const i=lib[(q+k*Math.max(1,Math.floor(lib.length/4)))%lib.length],o=L[(f+k)%L.length];if(S.l[i][0].startsWith('feste.'))continue;S.l[i]=['feste.'+o[0],S.l[i][1],'c',1];}
  S.s=S.s.map((o,i)=>i%2===0?['feste.lanterna',o[1],1.15]:o);S.s.push(['feste.lanterna',-9.6,1],['feste.lanterna',3.9+(f%2)*5.6,1]);}
function fstAddobba(f,O){if(!fstOn())return;const V=CNT.LES;cntCopie(O,'feste.festone',V.slice(1).map((b,i)=>({p:[(V[i]+b)/2,6.42,-2.86],k:[(b-V[i]-.5)/9.2,.85+.25*((i+f)%2),1]})),null,false);
  const o=arr(O,'feste.orologio',{p:[f%2?-21.7:17.8,6.75,-3.12],k:.62});o.userData.fisso=true;for(const m of winMats)m.color.setHex(0x55587e);fstCielo(O);}
function fstCielo(O){const n=WIN_X.length*26,g=new THREE.BufferGeometry(),p=new Float32Array(n*3),c=new Float32Array(n*3);g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('color',new THREE.BufferAttribute(c,3));const m=new THREE.Points(g,new THREE.PointsMaterial({size:.34,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));m.frustumCulled=false;m.userData.skipOl=true;O.add(m);
  FST.cie={m,p,c,w:WIN_X.map((x,i)=>({x,t:-i*.7,k:0,ox:0,oy:0,col:new THREE.Color(FST_C[i%6])}))};}
function fstCieloTick(dt){const C=FST.cie;if(!C)return;if(!C.m.parent||G.scene!=='tower'){FST.cie=null;return;}C.w.forEach((w,j)=>{w.t+=dt;if(w.t>1.9){w.t=-rand(.1,1.6);w.ox=rand(-.35,.35);w.oy=rand(-.2,.7);w.col.setHex(pick(FST_C));}for(let i=0;i<26;i++){const q=(j*26+i)*3,su=w.t<0,a=i*2.4,r=su?0:(1-Math.exp(-w.t*3.2))*(.84-.34*((i*.37)%1)),l=su?0:Math.max(0,1-w.t/1.8);
      C.p[q]=w.x+w.ox*.9+Math.cos(a)*r;C.p[q+1]=7+w.oy+Math.sin(a)*r-(su?0:w.t*w.t*.10);C.p[q+2]=-3.10;const f=l*(.7+.3*Math.sin(G.time*30+i));C.c[q]=w.col.r*f;C.c[q+1]=w.col.g*f;C.c[q+2]=w.col.b*f;}});C.m.geometry.attributes.position.needsUpdate=C.m.geometry.attributes.color.needsUpdate=true;}
CNT.festa=fstStanza;CNT.addobba=fstAddobba;
const _azFst=buildDecor;buildDecor=function(){for(const m of winMats)m.color.setHex(0xffffff);return _azFst.apply(this,arguments);};
/* ---------- il seminterrato: ghirlande fra i pilastri, palloncini e la bancarella dell'Anno Nuovo ---------- */
const FST_X=5.0,CONT_X=2.1,CONT_Y=4.42;
if(fstOn()){cvCarica('feste').then(()=>{if(!CV_PAL.feste)return;const g=new THREE.Group();cellarG.add(g);SEM.mob.add(g);const c=CANT.col,liev=q=>q.traverse(o=>{o.castShadow=false;});FST.cel=g;
    for(let i=1;i<c.length;i++)arr(g,'feste.festone',{p:[(c[i-1]+c[i])/2,4.05,-2.35],k:[(c[i]-c[i-1])/9.2,.62,.8],poi:liev});
    const b=new THREE.Group();b.position.set(FST_X,0,-1.35);g.add(b);arr(b,'feste.bancofesta',{k:.86});arr(g,'feste.palloncini',{p:[-4.4,0,-2.2],k:.72,col:{stoffa:0x3fa8d8,iride:0xd02a3c}});arr(g,'feste.bottigliona',{p:[11.9+CBAY,0,-2.2],k:.55});
    for(const x of [-14.0,-7.4,-.6,8.6]){const q=new THREE.Group();q.position.set(x,5.75,-.9);g.add(q);arr(q,'feste.lanterna',{k:.62,poi:liev});cellarAnims.push((dt,t)=>{q.rotation.z=Math.sin(t*.9+x)*.05;});}
    const B=fstBimboModello(b);B.g.position.set(.05,1.02*.86,-.02);B.g.scale.setScalar(.92);
    // insegna con l'anno nuovo
    const [cn,x]=cv(192,56);x.fillStyle='#7c1226';x.fillRect(0,0,192,56);x.strokeStyle='#f2c04a';x.lineWidth=4;x.strokeRect(3,3,186,50);x.fillStyle='#ffe08a';x.font='bold 30px "Pixelify Sans", monospace';x.textAlign='center';x.textBaseline='middle';x.fillText('BUON '+fstAnno(),96,30);const t=new THREE.CanvasTexture(cn);t.magFilter=THREE.NearestFilter;mesh(new THREE.PlaneGeometry(1.75,.51),new THREE.MeshBasicMaterial({map:t}),0,2.62,.42,b,true);
    fstContatore(g);
    let bt=2;cellarAnims.push((dt,tm)=>{B.saluta(tm);if(G.state!=='cellar')return;if((bt-=dt)<0){bt=rand(1.6,4);const X=P.x+rand(-9,9);burst(X,5.2,pick(FST_C),3,1.2,.4,.12,rand(-1.5,1));}});});
  {const ri=mesh(new THREE.TorusGeometry(1.0,.035,8,48),new THREE.MeshBasicMaterial({color:0xffd27a,transparent:true,opacity:0,depthWrite:false}),FST_X,.03,-.55,cellarG,true);ri.rotation.x=Math.PI/2;ri.scale.set(1,.55,1);SEM.mob.add(ri);
    INTER.push({id:'festa',x:FST_X,y:3.0,name:'Bancarella',sub:()=>`${FSS.n} lenticchie d'oro · ${fstFine()}`,ring:ri,act:()=>fstApri()});$('interLabels').textContent='';}}
const fstFine=()=>{const g=fstGiorni();return g<=0?'ultimo giorno':g===1?'finisce domani':`finisce tra ${g} giorni`;};
/* ---------- il conto alla rovescia: mezzanotte del 31, con l'ora del telefono o del computer ---------- */
const fstMezz=()=>+new Date(fstAnno(),0,1);
function fstContatore(par){if(FST.k!=='capodanno')return;const g=new THREE.Group();g.position.set(CONT_X,CONT_Y,-1.35);par.add(g);arr(g,'feste.contatore',{k:.94});
  const [cn,x]=cv(352,100),t=new THREE.CanvasTexture(cn),m=new THREE.MeshBasicMaterial({map:t});t.magFilter=THREE.NearestFilter;t.colorSpace=THREE.SRGBColorSpace;mesh(new THREE.PlaneGeometry(2.80*.94,.77*.94),m,0,0,.085,g,true);
  let ul='',ub=-1;const riga=(q,y,c,f)=>{x.fillStyle=c;x.font=`bold ${f}px "Pixelify Sans", monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText(q,176,y);},due=n=>String(n).padStart(2,'0');
  const disegna=()=>{const s=Math.ceil((fstMezz()-Date.now())/1000),fatto=s<=0||new Date().getMonth()===0,k=(fatto?'ok'+Math.floor(Date.now()/600)%2:s)+(FST.nitido?'n':'');if(k===ul)return;ul=k;x.fillStyle='#150d18';x.fillRect(0,0,352,100);
    const N=FST.nitido;   // con la scritta nitida davanti, il cartello del disegno resta vuoto
    if(fatto){FST.testo=['BUON ANNO!','BUON ANNO!',String(fstAnno()),''];if(!N){riga('BUON ANNO!',26,'#ff8ac0',24);riga(String(fstAnno()),66,k==='ok1'?'#ffe08a':'#ffb43a',56);}}
    else{const g=Math.floor(s/86400),h=Math.floor(s/3600)%24,mi=Math.floor(s/60)%60,se=s%60;if(s<=10){FST.testo=['','',String(s),s%2?'#ff5a6a':''];if(!N)riga(String(s),52,s%2?'#ff5a6a':'#ffe08a',88);if(s!==ub&&G.state==='cellar'&&audioOk())note(s===1?880:587,{dur:.14,vol:.09,type:'triangle'});ub=s;}
      else{const c=(g?g+'g ':'')+(g?[h,mi]:[h,mi,se]).map(due).join(':');FST.testo=['MANCANO AL '+fstAnno(),'AL '+fstAnno(),c,''];if(!N){riga('MANCANO AL '+fstAnno(),19,'#ff8ac0',20);riga(c,62,'#ffe08a',58);}}}t.needsUpdate=true;};
  FST.conta=disegna;disegna();document.fonts&&document.fonts.ready.then(()=>{ul='';disegna();});let q=0;cellarAnims.push(dt=>{if((q-=dt)<0){q=.1;disegna();}});FST.cart=g;}
/* la stessa scritta ad alta definizione, sopra il cartello: i pixel del gioco sono troppo grossi per cifre così piccole.
   Carattere Chakra Petch: in Pixelify Sans, così piccolo, il 2 sembra una S.
   I secondi si vedono solo nell'ultimo giorno. Dentro le finestre e le sale torna la scritta disegnata. */
const fstT=document.createElement('div');fstT.id='fstConto';fstT.hidden=true;fstT.setAttribute('aria-hidden','true');fstT.innerHTML='<small></small><b></b>';$('interLabels').before(fstT);
const FSTM={x:cv(8,8)[1],a:new THREE.Vector3(),b:new THREE.Vector3(),k:''};
function fstNitido(){const on=!!(FST.cart&&FST.testo&&G.scene==='cellar'&&G.state==='cellar'&&!SALA.on);if(on!==!!FST.nitido){FST.nitido=on;if(FST.conta)FST.conta();}fstT.hidden=!on;if(!on)return;
  const {a,b}=FSTM,W=2.63,H=.72;FST.cart.updateWorldMatrix(true,false);FST.cart.localToWorld(a.set(-W/2,H/2,.09)).project(camera);FST.cart.localToWorld(b.set(W/2,-H/2,.09)).project(camera);
  const sh=schermoH(),x=(a.x+1)/2*innerWidth,y=(1-a.y)/2*sh,w=(b.x-a.x)/2*innerWidth,h=(a.y-b.y)/2*sh;if(!(w>8)||x>innerWidth||x+w<0){fstT.hidden=true;return;}
  fstT.style.transform=`translate(${Math.round(x)}px,${Math.round(y)}px)`;const [lungo,corto,c,col]=FST.testo,k=[lungo,c,col,Math.round(w),Math.round(h)].join('|');if(k===FSTM.k)return;FSTM.k=k;
  const la=(s,p)=>{FSTM.x.font=p+' 100px "Chakra Petch", sans-serif';return FSTM.x.measureText(s).width/100;},l=la(lungo,600)*9<=w*.94?lungo:corto,fl=l?Math.min(Math.max(10,h*.27),w*.94/la(l,600)):0,fc=Math.min(l?h*.9-fl*.95:h*1.05,w*.95/la(c,700));
  const [sm,bg]=fstT.children;fstT.style.width=w+'px';fstT.style.height=h+'px';sm.textContent=l;sm.style.fontSize=fl+'px';bg.textContent=c;bg.style.fontSize=fc+'px';bg.style.color=col||'';}
if(FST.k==='capodanno'){document.fonts&&document.fonts.ready.then(()=>{FSTM.k='';});const _ucCo=updInterLabels;updInterLabels=function(){const r=_ucCo.apply(this,arguments);try{fstNitido();}catch(e){fstT.hidden=true;}return r;};}
/* ---------- finestra della bancarella ---------- */
const FST_ICO='<svg viewBox="0 0 16 16" width="16" height="16" shape-rendering="crispEdges" aria-hidden="true"><path fill="#b8862c" d="M5 2h6v1h2v2h1v6h-1v2h-2v1H5v-1H3v-2H2V5h1V3h2z"/><path fill="#f2c04a" d="M5 3h6v1h1v1h1v5h-1v2h-1v1H5v-1H4v-2H3V5h1V4h1z"/><path fill="#fff0b4" d="M5 5h3v1H6v2H5z"/></svg>';
const fstEl=document.createElement('section');fstEl.className='screen';fstEl.id='festa';fstEl.hidden=true;fstEl.setAttribute('role','dialog');fstEl.setAttribute('aria-label','Bancarella della festa');document.body.appendChild(fstEl);
const fstKey=c=>sKey(c.id,SKINPICK[c.id]||0,'gala'),fstPuo=c=>!!SKINS[c.id]&&!!TEMA_SERIE[c.id];
function fstDisegna(){const c=G.cls,L=FST_PREMI[FST.k]||[];fstEl.innerHTML=`<div class="panel fst-p"><div class="eyebrow">${fstF().n} · ${fstFine()}</div><h2 style="margin:0">Bancarella dell'Anno Nuovo</h2>
  <p class="fst-n">${FST_ICO}<b>${FSS.n}</b> lenticchie d'oro</p><p class="ig-lead" style="margin:0">Le lasciano i nemici, i guardiani e soprattutto l'Anno Vecchio. ${fstF().regola} Finita la festa questi premi non tornano.</p>
  <div class="fst-g">${L.map((o,i)=>{const s=o.t==='skin',C=s?null:COS_BY[o.v],k=s&&fstPuo(c)?fstKey(c):null,own=s?k&&ownsS(k):cosOwn(o.v),no=s&&!k,R=s?RARITY[4]:COS_R[C.r];
    return `<div class="fst-c" style="--rc:${R.css}"><span class="fst-i">${s?(k?`<img src="${thumbOf(k)}" alt="">`:''):cosPic(C)}</span><b>${s?(k?esc(temaTesto(k)[0]):'Gran veglione'):esc(C.n)}</b><small>${s?`Skin per ${esc(c.name)}`:COS_CAT1[C.cat]}</small><p>${s?(no?'Questo eroe non ha una skin della festa: scegline un altro al piedistallo.':esc(temaTesto(k)[1])):esc(C.d)+'.'}</p>${own?'<em>È tuo</em>':`<button data-fst="${i}" ${no||FSS.n<o.p?'disabled':''}>${FST_ICO}${o.p}</button>`}</div>`;}).join('')}</div>
  <div class="row"><button class="mini" id="fstChiudi">Chiudi</button></div></div>`;}
function fstApri(){if(G.state!=='cellar')return;G.state='festa';clearInput();['prompt','bUse','touch'].forEach(id=>$(id).hidden=true);if(!CV_PAL.temi2)cvCarica('temi2');evCarica(evNome(G.cls.id,SKINPICK[G.cls.id]||0));fstDisegna();fstEl.hidden=false;sfx('chest');setTimeout(()=>{const b=fstEl.querySelector('button:not([disabled])');if(b&&(!isTouch||PAD.on))b.focus();},50);}
function fstChiudi(){fstEl.hidden=true;if(G.state==='festa'){G.state='cellar';$('touch').hidden=!isTouch;canvas.focus();}sfx('ui');}
function fstCompra(i){const o=(FST_PREMI[FST.k]||[])[i],c=G.cls;if(!o||FSS.n<o.p)return;let n;if(o.t==='skin'){if(!fstPuo(c))return;const k=fstKey(c);if(ownsS(k))return;OWNS.push(k);store.set('shopskins',OWNS);SSEL[c.id]=k;store.set('shopskinsel',SSEL);setClass(G.clsIdx);n=temaTesto(k)[0];}
  else{if(cosOwn(o.v))return;COS.own.push(o.v);COS.sel[COS_BY[o.v].cat]=o.v;saveCos();cosApply();n=COS_BY[o.v].n;}
  FSS.n-=o.p;fstSalva();sfx('legend');toast(n,o.t==='skin'?`La skin è già addosso a ${c.name}. Per cambiarla vai all'armadio`:'Nuovo cosmetico, già in uso');fstDisegna();for(let q=0;q<4;q++)setTimeout(()=>{if(G.scene==='cellar')fstBotto(P.x+rand(-4,4),rand(3,4.6),.7);},q*230);}
fstEl.addEventListener('click',e=>{const b=e.target.closest('[data-fst]');if(b&&!b.disabled)fstCompra(+b.dataset.fst);else if(e.target.closest('#fstChiudi')||e.target===fstEl)fstChiudi();});
addEventListener('keydown',e=>{if(G.state==='festa'&&e.key==='Escape'){e.preventDefault();e.stopPropagation();fstChiudi();}},true);
const _pbFst=padBack;padBack=function(){if(G.state==='festa'){fstChiudi();return true;}return _pbFst();};
const _miFst=temaMini;temaMini=function(){const r=_miFst.apply(this,arguments);clearTimeout(FST.mt);FST.mt=setTimeout(()=>{if(G.state==='festa')fstDisegna();},260);return r;};
/* ---------- contatore in scalata, avvisi, mezzanotte ---------- */
const fstH=document.createElement('div');fstH.id='fstHud';fstH.hidden=true;document.body.appendChild(fstH);function fstHud(){fstH.innerHTML=FST_ICO+'<b>'+FSS.n+'</b>';}
{const st=document.createElement('style');st.textContent=`#fstConto{position:fixed;left:0;top:0;z-index:3;pointer-events:none;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'Chakra Petch',sans-serif;white-space:nowrap;line-height:.95}#fstConto[hidden]{display:none}
#fstConto small{color:#ff9fcb;font-weight:600}#fstConto b{color:#ffe08a;font-weight:700;font-variant-numeric:tabular-nums;text-shadow:0 0 10px rgba(255,180,60,.45)}
body.in-regalo #fstConto,body.in-sala #fstConto{visibility:hidden}
#fstHud{position:fixed;right:calc(14px + env(safe-area-inset-right,0px));top:calc(50% - 70px);z-index:20;display:flex;align-items:center;gap:6px;padding:4px 9px;background:rgba(12,9,18,.72);border:1px solid #b8862c;color:#ffe9b0;font-size:13px;pointer-events:none}
.fst-p{width:min(980px,100%);gap:12px}.fst-n{margin:0;display:flex;align-items:center;gap:8px;color:var(--ink-2)}.fst-n b{color:#ffe08a;font-size:20px}
.fst-g{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;width:100%}.fst-c{display:flex;flex-direction:column;align-items:center;gap:5px;padding:12px 10px;background:rgba(22,18,28,.92);border:2px solid var(--rc);min-width:0}
.fst-i{display:grid;place-items:center;width:100%;height:92px;overflow:hidden}.fst-i img{max-width:100%;max-height:92px;image-rendering:pixelated}.fst-i .cos-pic{width:84px;height:84px}.fst-c b{color:var(--ink);font-size:15px}.fst-c small{color:var(--rc);font-size:12px}.fst-c p{margin:0;font-size:12px;line-height:1.35;color:var(--ink-2);flex:1}
.fst-c em{font-style:normal;color:var(--xp);font-size:13px;padding:8px 0}.fst-c button{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;min-height:40px;padding:6px 10px;font-size:15px;font-weight:700;background:#ffbe4a;color:#2a1a08;border:0;border-radius:0;cursor:pointer}.fst-c button:disabled{opacity:.45}
@media (max-width:900px),(max-height:520px){.fst-p{gap:7px}.fst-p h2{font-size:18px}.fst-p .ig-lead{font-size:12px}.fst-g{gap:6px}.fst-c{padding:7px 5px;gap:3px}.fst-i,.fst-i img{height:56px;max-height:56px}.fst-i .cos-pic{width:54px;height:54px}.fst-c b{font-size:12px}.fst-c small,.fst-c p{font-size:10.5px}.fst-c button{min-height:36px}}
@media (max-height:420px){.fst-p .ig-lead{display:none}.fst-i,.fst-i img{height:48px;max-height:48px}.fst-c p{font-size:10px;line-height:1.25}}
@media (max-width:560px){.fst-g{grid-template-columns:repeat(2,minmax(0,1fr))}}`;document.head.appendChild(st);}
const _upFst=updParticles;updParticles=function(dt){const r=_upFst.apply(this,arguments);if(FST.k)try{fstRazziTick(dt);fstLentiTick(dt);fstBimboTick(dt);fstCieloTick(dt);}catch(e){console.warn('festa',e);}return r;};
if(FST.k){if(!FSS.k)fstConta();fstHud();setInterval(()=>{fstH.hidden=!(G.scene==='tower'&&G.state==='play'&&!G.pvp&&!G.tutorial&&!SPEC.on);},400);
  // la prima volta di ogni festa: un avviso solo, in cantina e a mani libere
  setInterval(()=>{if(G.state!=='cellar'||G.fadeTarget>0||G.ctut||document.querySelector('.screen:not([hidden]),#newsBox:not([hidden])')||!$('nameGate').hidden)return;fstConta();const id=FST.k+fstAnno();if(store.get('festa-v','')===id)return;store.set('festa-v',id);toast(fstF().n,fstF().dentro);sfx('lvl');for(let q=0;q<5;q++)setTimeout(()=>{if(G.scene==='cellar')fstBotto(P.x+rand(-5,5),rand(3,4.8),.8);},q*260);},1700);
  // la mezzanotte vera: chi sta giocando vede il conto finire
  let era=new Date().getFullYear();setInterval(()=>{const y=new Date().getFullYear();if(y===era)return;era=y;toast(`Buon ${y}!`,'Auguri da tutta la torre');sfx('win');for(let q=0;q<26;q++)setTimeout(()=>{if(!document.hidden)fstBotto(P.x+rand(-10,10),G.scene==='cellar'?rand(3,5):rand(5,11),1.1,rand(-1.5,.5));},q*380);},1000);}
else setTimeout(()=>{if(FSS.n>0)fstConta();},6000);
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{FST,FSS,fstApri,fstVecchioArriva,fstRazzo,fstPiu,fstOggi});
