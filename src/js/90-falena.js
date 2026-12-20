
/* =========================================================
   FALENA: skin esclusiva dell'Assassino
   Un supereroe mascherato tutto nostro: tuta nera, occhi e ali rosse, antenne piumate, mantello ad ali di falena. Convintissimo della propria aura, ma non resiste a una fiamma accesa.
   Ce l'hanno solo i giocatori in FAL.chi (nome registrato): non si vende e non esce dalle casse. Gli altri la vedono addosso a loro in co-op, nelle sfide, nel santuario e da spettatori, con pose, frasi ed effetti (in fondo al file).
   Forma: modelli/eroi/falena.py → eroi/assassino3-4.bin. Qui ci sono battute, punti aura (solo per scena), pose, ali e polvere di luce; niente cambia danni o tempi dei colpi.
   ========================================================= */
const FAL={sk:3,chi:['zero','lilk00'],col:0xff2a34,aura:0,auT:0,t:0,pausa:6,fermo:0,vit:0,prec:'',S:[],ult:{},att:[],ev:[],evN:0,hp0:0,ht0:0};
SKINS.assassino[FAL.sk]={name:'Falena',desc:'Il paladino della notte, con un\'aura spaventosa. Nessuno sa chi c\'è sotto la maschera. Tenere lontano dalle candele.',riservata:true,col:'#ff2a34',
 body:{skin:0xd8b090,shirt:0x25252d,sleeve:0x25252d,fore:0x17171d,pants:0x25252d,boot:0x17171d,glove:0x17171d,eyeGlow:0xff2a34},
 // finché la figura scolpita non è scaricata
 make(R,K){const main=K.ds(0x25252d),av=K.m(0x3a3a45),ram=K.m(0x8e1620);SP.hood(R,main,{depth:0.76});SP.lowMask(R,av);SP.belt(R,ram,null,{t:0.035});SP.capelet(R,av,{len:0.1,r1:0.25});SP.cape(R,K.ds(0xb0141e),{len:0.28,n:3,w0:0.4,w1:0.6});
  for(const s of [-1,1])M(R.head,G3.tube([[s*0.06,0.16,0.08],[s*0.14,0.32,0.1],[s*0.27,0.4,0.04]],0.014,0.006,14,8),ram,null);}};
/* ---------- di chi è ---------- */
const falMia=()=>{try{return !!store.get('nameok',false)&&FAL.chi.includes(nameKey(MP.name()));}catch(e){return false;}};
const _suFa=skinUnlocked;skinUnlocked=function(id,v){const s=SKINS[id]&&SKINS[id][v];if(s&&s.riservata)return id==='assassino'&&falMia();return _suFa(id,v);};
const falOn=()=>!!hero&&!!G.cls&&G.cls.id==='assassino'&&hero.skin===SKINS.assassino[FAL.sk];
setInterval(()=>{if(store.get('falena',0)||!falMia()||G.state!=='cellar')return;store.set('falena',1);toast('Skin Falena','È tua: la trovi nell\'armadio, tra le skin dell\'Assassino');},5000);
// il fregio dell'elmo si posa sulla fronte, non sulle antenne
{const _ff=evFronte;evFronte=function(R){const D=R.evD;if(D&&D.nome==='assassino3'&&!D.fronte)D.fronte={y:.095,rx:.142,zf:.150,zb:.178};return _ff(R);};}
/* ---------- colore dei poteri: rosso quando la si indossa ---------- */
{const base=CLS_COL.assassino,_sh=setHero;setHero=function(){const r=_sh.apply(this,arguments);CLS_COL.assassino=falOn()?FAL.col:base;FAL.S.length=0;FAL.vit=0;FAL.fermo=0;return r;};if(falOn())CLS_COL.assassino=FAL.col;}
/* ---------- cosa è appena successo, da raccontare agli altri (vedi in fondo) ---------- */
const falEv=(...a)=>{const t=performance.now();FAL.ev=FAL.ev.filter(e=>t-e.t<1600).slice(-9);FAL.ev.push({t,a:[++FAL.evN,...a]});};
/* ---------- battute ---------- */
const FA_B={
 piano:['Niente paura, cittadini! È arrivata la Falena. Le scale le ha fatte a piedi.','Altro piano, altra giustizia. Con permesso.','+1000 aura solo per l\'ingresso. Vi è piaciuto l\'ingresso?','Ho due ali e prendo le scale. Nessuno dica niente.','Nessuno conosce il mio volto. Qui dentro non lo vedo più nemmeno io.','Sento una presenza oscura. Ah no, è il mantello.','Chi ha spento la luce? Ottimo. Cioè, peccato.','Piano nuovo. Profumo di muffa, di pericolo e un po\' di lana.','Regola numero uno: entrare con stile. Regola due: non inciampare.','Ho lasciato il costume di ricambio al piano terra. Pazienza.','Se qualcuno chiede, il buco nel maglione non sono stato io.','La città dorme. Anch\'io dovrei, ma ho preso un impegno.'],
 boss:['Sei grosso. Anche l\'armadio di mia nonna era grosso, e l\'ho sconfitto.','Facciamo così: ti arrendi e ti faccio l\'autografo.','Questa posa l\'ho provata allo specchio. Tre ore.','Guardiano contro Falena. Aura contro… che cos\'è quell\'odore?','Ti avverto: so volare. Più o meno. In discesa.','Hai un bel faccione. Sarebbe un peccato se arrivasse un pugno.','Un attimo, mi sistemo la maschera. Ecco. Ora puoi avere paura.','Il cattivo sei tu o devo aspettare quello vero?'],
 torcia:['Quella torcia è… LUMINOSA. No! Prima il dovere.','Solo un\'occhiatina alla fiamma. Solo una.','Ciao, bella. Vieni spesso in questa torre?','È solo fuoco. Caldo, dorato, bellissimo fuoco…','Il mio dottore dice di stare lontano dalle lampade. Ma lui non capisce.','Se mi avvicino ancora un po\' prendo fuoco. Mi avvicino ancora un po\'.'],
 combo:['Contate i colpi, io ho perso il conto!','E uno, e due, e… quanti erano?','Sentite? È la mia aura che applaude!','Colpo d\'ala! Colpo d\'antenna! Colpo di fortuna!','Questo l\'ho imparato da un tutorial!','Scusa! Scusa! Scusa! No, non è vero.'],
 male:['Ahi! Questo costume si lava solo a mano!','Non mi hai fatto male. Sto piangendo per la scena.','Le ali no! Sono in affitto!','Time out! Non vale? Va bene, non vale.','Mi serve una benda. E una coccola.','Tranquilli, è tutto sotto controllo. Tranne il sangue.'],
 vitt:['La notte è salva. Niente autografi, grazie. Va bene, uno.','Aura alle stelle. Prego, potete applaudire.','Fatto. Ora dov\'era quella bella torcia?','Pulito, elegante, velocissimo. Parlo di me.','Qualcuno ha fatto il video? No? Devo rifarlo?','E anche stasera si torna a casa. Dopo altri novanta piani.','Giustizia è fatta. Ora merenda.','Un altro lavoro da professionista della lana.'],
 morte:['Dite alla lampada… che l\'ho amata davvero…','Aura… a zero…','Non cancellate… la mia cronologia…','Lo sapevo… dovevo fare… la farfalla…'],
 caso:['Ho le antenne che fischiano. O è il vento, o ho lasciato il gas acceso.','Se fossi una farfalla mi farebbero le foto. Invece no, mi tirano la ciabatta.','Chissà chi spolvera qui dentro. Nessuno, ecco chi.','Da piccolo volevo fare la lucciola.','Con grandi ali arrivano grandi… correnti d\'aria.','Questo mantello costa più della torre. Non toccatelo.','Parlo da solo? No, narro le mie imprese. È diverso.','Ma i mostri pagano l\'affitto?','Ho fame. Qualcuno ha un golfino?','Il mio nemico giurato è l\'armadio con la naftalina.','Silenzio. Troppo silenzio. Infatti sto parlando io.','Se mi vede mia madre vestito così…','Il segreto del fascino? Entrare di profilo.','Un giorno racconterò questa storia. E sarà più bella di com\'è.','Le ragnatele mi mettono ansia. Motivi personali.','Di giorno sono una persona normale. Cioè, dormo.','Attenzione! No, niente, falso allarme. Bella voce però, eh?','Ho contato i mattoni. Ne manca uno. Sospetto.'],
 schivata:['Mancato! Vuoi gli occhiali?','Leggero come una piuma. Anzi, come una falena.','Quasi! Ritenta, sarai più fortunato.','Visto che mossa? Rifalla al rallentatore.','Troppo lento! Stavi caricando?'],
 cassa:['Un forziere! Fa\' che sia una lampada, fa\' che sia una lampada…','Lo prendo in custodia. Per la giustizia. Per sempre.','Se c\'è dentro un maglione, pranzo risolto.'],
 santuario:['Un camino acceso. Nessuno mi svegli per i prossimi cent\'anni.','Cinque minuti seduto. Anche la notte fa una pausa.','Il gatto mi fissa le antenne. Nessuno faccia movimenti bruschi.'],
 mercante:['Accetti buoni sconto da supereroe?','Quanto per quella lanterna? No, non è per me. È per un amico.'],
 barile:['Boom! L\'avevo previsto. Quasi.','Chi ha messo un barile esplosivo in mezzo alla stanza? Geniale.']};
/* ---------- punti aura: solo per scena, non cambiano niente ---------- */
const falAuraN=(n,x,y)=>popNum(x,y,(n>0?'+':'')+n+' aura',n>0?'aura':'aura giu');
const falAura=(n,x,y)=>{FAL.aura+=n;falAuraN(n,x,y);falEv('a',n,r2(x),r2(y));};
const falDi=(k,p,forza)=>{if(!falOn()||G.scene!=='tower'||!(Math.random()<p)||!forza&&(FAL.pausa>0||AVV_BU.length))return;const L=FA_B[k];let i=Math.floor(Math.random()*L.length);if(i===FAL.ult[k])i=(i+1)%L.length;FAL.ult[k]=i;FAL.pausa=rand(16,26);avvDi(P,L[i]);falEv('d',k,i);};
const _sfFa=startFloor;startFloor=function(f){avvZitto(P);for(const R of MP.players.values())avvZitto(R);const r=_sfFa.apply(this,arguments);FAL.vit=0;FAL.vinto=false;FAL.auT=0;if(falOn()&&!G.tutorial)later(isBossFloor(G.floor)?1.6:1.1,()=>{if(G.state==='play')falDi(isBossFloor(G.floor)?'boss':'piano',isBossFloor(G.floor)?.9:.4);});return r;};
// ogni tanto parla da solo, in un momento qualunque; nel santuario e davanti al mercante ha le sue
FAL.cT=18;function falCaso(dt){if(!falOn()||G.state!=='play'||P.dead||G.tutorial||G.pvp)return;if((FAL.cT-=dt)>0)return;FAL.cT=rand(22,48);falDi(G.safe?'santuario':merchant&&merchant.near?'mercante':'caso',.85);}
const _pdFa=perfectDodge;perfectDodge=function(){const r=_pdFa.apply(this,arguments);falDi('schivata',.35);return r;};
const _ocFa=openChest;openChest=function(c){const era=c&&c.open,r=_ocFa.apply(this,arguments);if(c&&!era)falDi('cassa',.5);return r;};
const _omFa=openMerch;openMerch=function(){falDi('mercante',.7);return _omFa.apply(this,arguments);};
const _scFaB=scScoppio;scScoppio=function(){const r=_scFaB.apply(this,arguments);falDi('barile',.5);return r;};
function falPreso(){const h=P.hp,t=P.hurtT;if(falOn()&&h<FAL.hp0&&t>FAL.ht0+.01){falAura(-50,P.x,P.y+2.7);if(P.dead||h<=0)falDi('morte',1,true);else if(h<S.maxHp*.35)falDi('male',.6);}FAL.hp0=h;FAL.ht0=t;}
/* ---------- colpi: polvere luminosa, e sui colpi forti una falena di luce ---------- */
const falSagoma=(()=>{let g;return()=>{if(g)return g;const s=new THREE.Shape();s.moveTo(0,-.42);for(const q of [1,-1]){const P_=[[.10,-.20,.30,-.52,.42,-.34],[.52,-.16,.34,.02,.22,.04],[.56,.08,.82,.36,.74,.54],[.50,.60,.16,.40,0,.16]];if(q>0)for(const c of P_)s.bezierCurveTo(c[0],c[1],c[2],c[3],c[4],c[5]);else{s.bezierCurveTo(-.16,.40,-.50,.60,-.74,.54);s.bezierCurveTo(-.82,.36,-.56,.08,-.22,.04);s.bezierCurveTo(-.34,.02,-.52,-.16,-.42,-.34);s.bezierCurveTo(-.30,-.52,-.10,-.20,0,-.42);}}g=new THREE.ShapeGeometry(s,6);g.userData.keep=true;return g;};})();
const FA_V=[];
const falVola=(x,y,dir,gr)=>{falVolaN(x,y,dir,gr);falEv('v',r2(x),r2(y),dir,gr);};
function falVolaN(x,y,dir,gr){if(FA_V.length>=6)return;const m=new THREE.MeshBasicMaterial({color:FAL.col,transparent:true,opacity:.95,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending}),q=new THREE.Mesh(falSagoma(),m);q.position.set(x,y,.9);q.userData.skipOl=true;scene.add(q);FA_V.push({q,m,t:0,d:.55,vx:dir*rand(.6,1.6),vy:rand(1.6,2.6),gr:gr||.55,f:Math.random()*6});}
function falVoli(dt){for(let i=FA_V.length-1;i>=0;i--){const v=FA_V[i];v.t+=dt;const k=v.t/v.d;if(k>=1){scene.remove(v.q);v.m.dispose();FA_V.splice(i,1);continue;}v.q.position.x+=v.vx*dt;v.q.position.y+=v.vy*dt;const b=.55+.45*Math.abs(Math.sin(v.t*22+v.f)),s=v.gr*(.6+.9*easeOutCubic(k));v.q.scale.set(s*b,s,s);v.q.rotation.z=Math.sin(v.t*9+v.f)*.18;v.m.opacity=.95*(1-k*k);}}
function falPolvere(x,y,dir){burst(x-dir*.2,y,FAL.col,5,3.2,2.4,.12,.5);burst(x,y,0xff9c90,3,1.8,2.2,-.05,.6);}
const _heFa=hitEnemy;hitEnemy=function(e,base,dir,o){const h=e&&e.hp,r=_heFa.apply(this,arguments);if(r&&o&&o.melee&&!COMP.redir&&falOn()&&e.hp<h){const y=e.y+e.h*.55;falPolvere(e.x,y,dir);falEv('p',r2(e.x),r2(y),dir);if(e.critKill||h-e.hp>base*1.7){falVola(e.x,y+.3,dir,.42);if(G.time-FAL.auT>.45||G.time<FAL.auT){FAL.auT=G.time;falAura(100,e.x,e.y+e.h+1.0);}}if(G.cmb&&G.cmb%15===0)falDi('combo',.7);}return r;};
/* ---------- pose: si aggiungono sopra a quelle del gioco e si tolgono al fotogramma dopo ---------- */
// mani sui fianchi e petto in fuori · rapita da una fiamma che vede solo lei
const FA_P={eroe:{torso:[-.10,0,0],head:[-.16,.10,0],shF:[.30,0,-.62],elF:[-.95,0,.75],shB:[.30,0,.62],elB:[-.95,0,-.75],sp:.12,gira:.72},
 fiamma:{torso:[.30,0,0],head:[-.42,0,.14],shF:[-.75,0,-.10],elF:[-.45,0,0],shB:[-1.45,0,.10],elB:[-.25,0,0],sp:0},
 vitt:{torso:[-.16,0,0],head:[-.30,0,0],shF:[-2.55,0,-.55],elF:[-.15,0,0],shB:[-2.55,0,.55],elB:[-.15,0,0],sp:.16,gira:.86},
 inchino:{torso:[.72,0,0],head:[.20,0,0],shF:[-.9,0,.45],elF:[-1.35,0,0],shB:[.75,0,.60],elB:[-.10,0,0],sp:.06,gira:.80}};
const falQ=new THREE.Quaternion(),falE=new THREE.Euler(),FA_N={};
function falSalva(F,o){F.S.push(o,o.quaternion.clone());}
// le pose delle braccia sono intere (sostituiscono), busto e testa si sommano
function falPosa(F,R,p,k,rip){if(!(k>.004))return;if(!rip)F.att.push(p,k);if(p.gira)R.model.rotation.y*=1-p.gira*k;const [a,b]=R.arms;for(const [o,v,som] of [[R.torso,p.torso,1],[R.head,p.head,1],[a.sh,p.shF],[a.el,p.elF],[b.sh,p.shB],[b.el,p.elB]]){falSalva(F,o);falQ.setFromEuler(falE.set(v[0],v[1],v[2],'XYZ'));if(som)falQ.premultiply(o.quaternion);o.quaternion.slerp(falQ,k);}
  for(const [i,l] of R.legs.entries()){falSalva(F,l.hip);l.hip.rotation.z+=(i?1:-1)*p.sp*k;}}
const falK=(t,d,i,f)=>Math.min(1,t/i)*Math.min(1,Math.max(0,(d-t)/f)),falS=k=>k*k*(3-2*k);
// alone rosso alle spalle: la tuta è nera, e senza questo di profilo si perderebbe contro i muri scuri
const falLuce=(()=>{let t;return()=>{if(t)return t;const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.45,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return t=new THREE.CanvasTexture(c);};})();
function falAlone(F,R){const on=!P.dead&&/^(play|cellar|climb|enter|bossintro)$/.test(G.state);let m=F.alo;if(m&&m.parent!==R.root){if(m.parent)m.parent.remove(m);m=F.alo=null;}if(!on){if(m)m.visible=false;return;}
  if(!m){m=F.alo=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:falLuce(),color:0xd01420,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));m.userData.skipOl=true;m.renderOrder=-1;R.root.add(m);}
  const b=Math.sin(G.time*2.3),v=F.vit>0?1:0;m.visible=R.model.visible;m.position.set(0,1.02,-.55);m.scale.set(2.3+b*.10+v*.9,3.0+b*.14+v*.9,1);m.material.opacity=.40+b*.05+v*.18;}
const falTogli=F=>{for(let i=F.S.length-2;i>=0;i-=2)F.S[i].quaternion.copy(F.S[i+1]);F.S.length=0;};
// mio: è il proprio eroe (decide lui quando mettersi in posa e parla); gli altri ricevono i tempi dalla rete
function falAnima(F,R,dt,mio){falAlone(F,R);
  if(!(dt>0)){for(let i=0;i<F.att.length;i+=2)falPosa(F,R,F.att[i],F.att[i+1],true);return;}F.att.length=0;      // a gioco fermo (pausa) la posa resta
  const st=G.state,gioco=st==='play'||st==='cellar',quieto=gioco&&P.onGround&&Math.abs(P.vx)<.3&&!P.atk&&!P.dead&&!(P.hurtT>0)&&!(P.dashT>0)&&!P.rebirth&&!(P.chargeT>0)&&!(P.throwT>0);
  // ali: chiuse a terra, si aprono nei salti e nelle pose
  const v=F.vit>0&&quieto,al=!P.onGround&&gioco?1.42:v?1.6:P.dashT>0?.86:st==='select'||st==='wardrobe'?1.12+Math.sin(G.time*1.7)*.05:1+Math.sin(G.time*1.4)*.02;F.ali=(F.ali==null?1:F.ali)+(al-(F.ali||1))*Math.min(1,dt*(al>1.3?16:7));const ba=!P.onGround&&gioco?Math.sin(G.time*26)*.07:0;R.cape.scale.x=F.ali+ba;
  // in volo e in corsa il mantello si alza e si gira verso chi guarda: di profilo si vede il disegno delle ali
  {const s0=R.flows[0]&&R.flows[0].segs[0],aria=!P.onGround&&gioco,co=gioco&&P.onGround?Math.min(1,Math.abs(P.vx)/7):0,tr=aria?.95:co*.55;F.rol=(F.rol||0)+(tr-(F.rol||0))*Math.min(1,dt*(aria?13:6));if(s0){s0.rotation.y=F.rol;if(aria)s0.rotation.x=Math.max(s0.rotation.x,.75*Math.min(1,F.rol));}}
  if(!P.onGround&&gioco&&!SPEC.on&&Math.random()<dt*14)burst(P.x-P.face*.3,P.y+1.0,FAL.col,1,.5,.2,.10,-.2);      // allo spettatore arriva già con gli altri effetti
  // vittoria: braccia al cielo, poi l'inchino
  if(v){const t=2.6-F.vit;F.vit-=dt;falPosa(F,R,FA_P.vitt,falS(falK(t,1.35,.16,.22)));falPosa(F,R,FA_P.inchino,falS(falK(t-1.3>0?t-1.3:0,1.3,.24,.35)));F.fermo=0;return;}
  if(F.vit>0)F.vit=0;
  // da fermo: prima la posa da eroe, poi la fiamma lo distrae e deve scuotere la testa
  const nem=mio&&G.scene==='tower'&&!G.cleared&&vvNear(P.x,P.y,9);F.fermo=quieto&&!nem&&(mio||F.fermo>0)?F.fermo+dt:0;const f=F.fermo;
  if(f>2.6){const c=(f-2.6)%13;if(c<5.2)falPosa(F,R,FA_P.eroe,falS(falK(c,5.2,.35,.4)));else if(c<10){const u=c-5.2,k=falS(falK(u,4.8,.9,.25));falPosa(F,R,FA_P.fiamma,k);R.head.rotation.z+=Math.sin(G.time*1.6)*.10*k;if(mio&&!F.det&&u>.8){F.det=1;falDi('torcia',.6);}}
    else{F.det=0;const u=c-10;if(u<.9){falSalva(F,R.head);R.head.rotation.y+=Math.sin(u*22)*.42*Math.sin(Math.PI*u/.9);}}}else F.det=0;}
const _uhFa=updHeroVisual;
updHeroVisual=function(dt){falTogli(FAL);_uhFa(dt);if(hero&&hero.vero&&falOn())falAnima(FAL,hero,dt,true);else if(FAL.alo){if(FAL.alo.parent)FAL.alo.parent.remove(FAL.alo);FAL.alo=null;}};
const _ufFa=updFloor;updFloor=function(dt){_ufFa.apply(this,arguments);FAL.pausa-=dt;falCaso(dt);if(FAL.vinto||!G.cleared||G.safe||G.tutorial||!falOn())return;FAL.vinto=true;FAL.vit=2.6;falVola(P.x-.9,P.y+1.7,-1,.42);falVola(P.x+.9,P.y+1.7,1,.42);burst(P.x,P.y+1.6,FAL.col,22,4,4,.25);falAura(isBossFloor(G.floor)?1000:500,P.x,P.y+3.2);falDi('vitt',.65);};
const _upFa=update;update=function(dt){const r=_upFa.apply(this,arguments);falPreso();return r;};
const _ptFa=updParticles;updParticles=function(dt){_ptFa.apply(this,arguments);if(FA_V.length)falVoli(dt);};
/* ---------- anche gli altri la vedono: co-op, sfide, santuario, spettatori ----------
   Con lo stato dell'eroe (13-coop-santuario.js, 20 volte al secondo) viaggiano i tempi delle pose e le ultime cose successe, ognuna con il suo numero.
   Chi riceve fa solo quelle nuove. Delle frasi passa solo il numero nell'elenco, mai il testo. Le versioni vecchie del gioco ignorano tutto questo. */
const _msFa=mpMyState;mpMyState=function(){const m=_msFa.apply(this,arguments);if(falOn()){const t=performance.now();m.fa=[r2(FAL.vit),r2(FAL.fermo),FAL.evN];const L=FAL.ev.filter(e=>t-e.t<1600).map(e=>e.a);if(L.length)m.fe=L;}return m;};
const falStato=R=>R.fal||(R.fal={S:[],att:[],vit:0,fermo:0});
const falNum=(v,a,b)=>typeof v==='number'&&isFinite(v)?clamp(v,a,b):0;
const _riFa=mpRecvInto;mpRecvInto=function(R,m){_riFa.apply(this,arguments);if(!Array.isArray(m.fa)||m.c!=='assassino'||m.sk!==FAL.sk){R.faN=null;return;}
  const F=falStato(R),v=falNum(m.fa[0],0,2.6),q=falNum(m.fa[1],0,1e6),n=falNum(m.fa[2],0,1e9);if(Math.abs(v-F.vit)>.3||v<=0)F.vit=v;if(Math.abs(q-F.fermo)>.3)F.fermo=q;
  if(R.faN==null||n<R.faN){R.faN=n;return;}                       // appena arrivato: si parte da adesso
  const N0=R.faN,qui=G.scene==='tower'&&m.sc==='tower'&&m.fl===G.floor&&R.hero&&(SPEC.on?SPEC.built&&G.state==='spec':true);R.faN=n;if(!qui||!Array.isArray(m.fe))return;
  for(const e of m.fe.slice(-10)){if(!Array.isArray(e)||!(e[0]>N0))continue;const x=falNum(e[2],-60,60),y=falNum(e[3],-2,30);
    if(e[1]==='d'){const L=Object.prototype.hasOwnProperty.call(FA_B,e[2])&&FA_B[e[2]],t=L&&L[e[3]|0];if(t&&!AVV_BU.some(b=>b.o!==R)){R.alt=3.85;avvDi(R,t);}}      // sopra al nome
    else if(e[1]==='v')falVolaN(x,y,e[4]<0?-1:1,falNum(e[5],.2,.6)||.42);
    else if(SPEC.on)continue;                                      // numeri e polvere: allo spettatore arrivano già con gli altri effetti
    else if(e[1]==='a'){const a=Math.round(falNum(e[2],-50,1000));const ax=falNum(e[3],-60,60);if(a)falAuraN(a,Math.abs(ax-R.x)<.8?ax+1.9:ax,falNum(e[4],-2,30));}
    else if(e[1]==='p')falPolvere(x,y,e[4]<0?-1:1);}};
const _evFa=eroeVivo;eroeVivo=function(dt){const R=hero,F=R&&(R.fal||(R.fal={S:[],att:[],vit:0,fermo:0})),mia=R&&R.vero&&falOn();if(F)falTogli(F);_evFa(dt);if(mia){const g=falGioc(R);if(g){F.vit=g.vit;F.fermo=g.fermo;}falAnima(F,R,dt,false);if(g){g.vit=F.vit;g.fermo=F.fermo;}}};
// di quale giocatore è questo eroe (i tempi delle pose stanno con il giocatore, perché l'eroe si rifà quando cambia arma)
function falGioc(H){for(const M of [MP.players,HUB.players,SPEC.mates])if(M)for(const R of M.values())if(R.hero===H)return falStato(R);return SPEC.R&&SPEC.R.hero===H?falStato(SPEC.R):null;}
