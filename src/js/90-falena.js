
/* =========================================================
   FALENA: skin esclusiva dell'Assassino
   Un supereroe mascherato tutto nostro: tuta nera, occhi e ali rosse, antenne piumate, mantello ad ali di falena. Convintissimo della propria aura, ma non resiste a una fiamma accesa.
   Ce l'hanno solo i giocatori in FAL.chi (nome registrato): non si vende e non esce dalle casse. Gli altri la vedono addosso a loro in co-op.
   Forma: modelli/eroi/falena.py → eroi/assassino3-4.bin. Qui ci sono battute, punti aura (solo per scena), pose, ali e polvere di luce; niente cambia danni o tempi dei colpi.
   ========================================================= */
const FAL={sk:3,chi:['zero','lilk00'],col:0xff2a34,aura:0,auT:0,t:0,pausa:6,fermo:0,vit:0,prec:'',S:[],ult:{},att:[]};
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
/* ---------- battute ---------- */
const FA_B={
 piano:['Niente paura, cittadini! È arrivata la mia aura. Ci sono anch\'io, dietro.','Altro piano, altra aura. La mia, ovviamente.','+1000 aura solo per l\'ingresso. Vi è piaciuto l\'ingresso?','Scale a piedi, con delle ali così: -200 aura. Nessuno dica niente.','Nessuno conosce il mio volto. Solo la mia aura. Qui dentro non si vede niente.','Sento un\'aura oscura. Ah no, è il mantello.'],
 boss:['Sei grosso, ma la tua aura entra in un ditale.','Facciamo così: ti arrendi e ti lascio un po\' di aura per il viaggio.','Questa posa vale 10.000 aura. L\'ho provata allo specchio.','Guardiano contro Falena. Aura contro… che cos\'è quell\'odore?'],
 torcia:['Quella torcia ha un\'aura… LUMINOSA. No! Prima il dovere.','Se fisso la fiamma perdo aura. Solo un\'occhiatina.','Ciao, bella. Che aura calda che hai.'],
 combo:['Contate i colpi, io conto l\'aura!','Combo infinita, aura infinita!','Sentite? È la mia aura che applaude!'],
 male:['Ahi! Quella era aura nuova!','Sto perdendo sangue. E, peggio, aura.','Le ali no! Metà della mia aura è lì!'],
 vitt:['La notte è salva e la mia aura pure. Niente autografi.','Aura alle stelle. Prego, potete applaudire.','Fatto. Ora dov\'era quella torcia con la bella aura?','Pulito, elegante, pieno di aura. Parlo di me.'],
 morte:['Dite alla lampada… che aveva una bella aura…','Aura… a zero…']};
/* ---------- punti aura: solo per scena, non cambiano niente ---------- */
const falAura=(n,x,y)=>{FAL.aura+=n;popNum(x,y,(n>0?'+':'')+n+' aura',n>0?'aura':'aura giu');};
const falDi=(k,p,forza)=>{if(!falOn()||G.scene!=='tower'||!(Math.random()<p)||!forza&&(FAL.pausa>0||AVV_BU.length))return;const L=FA_B[k];let i=Math.floor(Math.random()*L.length);if(i===FAL.ult[k])i=(i+1)%L.length;FAL.ult[k]=i;FAL.pausa=rand(16,26);avvDi(P,L[i]);};
const _sfFa=startFloor;startFloor=function(f){avvZitto(P);const r=_sfFa.apply(this,arguments);FAL.vit=0;FAL.vinto=false;FAL.auT=0;if(falOn()&&!G.tutorial)later(isBossFloor(G.floor)?1.6:1.1,()=>{if(G.state==='play')falDi(isBossFloor(G.floor)?'boss':'piano',isBossFloor(G.floor)?.9:.4);});return r;};
const _hpFa=hurtPlayer;hurtPlayer=function(){const h=P.hp,r=_hpFa.apply(this,arguments);if(falOn()&&P.hp<h&&!COMP.redir){falAura(-50,P.x,P.y+2.7);if(P.dead||P.hp<=0)falDi('morte',1,true);else if(P.hp<S.maxHp*.35)falDi('male',.6);}return r;};
/* ---------- colpi: polvere luminosa, e sui colpi forti una falena di luce ---------- */
const falSagoma=(()=>{let g;return()=>{if(g)return g;const s=new THREE.Shape();s.moveTo(0,-.42);for(const q of [1,-1]){const P_=[[.10,-.20,.30,-.52,.42,-.34],[.52,-.16,.34,.02,.22,.04],[.56,.08,.82,.36,.74,.54],[.50,.60,.16,.40,0,.16]];if(q>0)for(const c of P_)s.bezierCurveTo(c[0],c[1],c[2],c[3],c[4],c[5]);else{s.bezierCurveTo(-.16,.40,-.50,.60,-.74,.54);s.bezierCurveTo(-.82,.36,-.56,.08,-.22,.04);s.bezierCurveTo(-.34,.02,-.52,-.16,-.42,-.34);s.bezierCurveTo(-.30,-.52,-.10,-.20,0,-.42);}}g=new THREE.ShapeGeometry(s,6);g.userData.keep=true;return g;};})();
const FA_V=[];
function falVola(x,y,dir,gr){if(FA_V.length>=6)return;const m=new THREE.MeshBasicMaterial({color:FAL.col,transparent:true,opacity:.95,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending}),q=new THREE.Mesh(falSagoma(),m);q.position.set(x,y,.9);q.userData.skipOl=true;scene.add(q);FA_V.push({q,m,t:0,d:.55,vx:dir*rand(.6,1.6),vy:rand(1.6,2.6),gr:gr||.55,f:Math.random()*6});}
function falVoli(dt){for(let i=FA_V.length-1;i>=0;i--){const v=FA_V[i];v.t+=dt;const k=v.t/v.d;if(k>=1){scene.remove(v.q);v.m.dispose();FA_V.splice(i,1);continue;}v.q.position.x+=v.vx*dt;v.q.position.y+=v.vy*dt;const b=.55+.45*Math.abs(Math.sin(v.t*22+v.f)),s=v.gr*(.6+.9*easeOutCubic(k));v.q.scale.set(s*b,s,s);v.q.rotation.z=Math.sin(v.t*9+v.f)*.18;v.m.opacity=.95*(1-k*k);}}
const _heFa=hitEnemy;hitEnemy=function(e,base,dir,o){const h=e&&e.hp,r=_heFa.apply(this,arguments);if(r&&o&&o.melee&&!COMP.redir&&falOn()&&e.hp<h){const y=e.y+e.h*.55;burst(e.x-dir*.2,y,FAL.col,5,3.2,2.4,.12,.5);burst(e.x,y,0xff9c90,3,1.8,2.2,-.05,.6);if(e.critKill||h-e.hp>base*1.7){falVola(e.x,y+.3,dir,.42);if(G.time-FAL.auT>.45||G.time<FAL.auT){FAL.auT=G.time;falAura(100,e.x,e.y+e.h+1.0);}}if(G.cmb&&G.cmb%15===0)falDi('combo',.7);}return r;};
/* ---------- pose: si aggiungono sopra a quelle del gioco e si tolgono al fotogramma dopo ---------- */
// mani sui fianchi e petto in fuori · rapita da una fiamma che vede solo lei
const FA_P={eroe:{torso:[-.10,0,0],head:[-.16,.10,0],shF:[.30,0,-.62],elF:[-.95,0,.75],shB:[.30,0,.62],elB:[-.95,0,-.75],sp:.12,gira:.72},
 fiamma:{torso:[.30,0,0],head:[-.42,0,.14],shF:[-.75,0,-.10],elF:[-.45,0,0],shB:[-1.45,0,.10],elB:[-.25,0,0],sp:0},
 vitt:{torso:[-.16,0,0],head:[-.30,0,0],shF:[-2.55,0,-.55],elF:[-.15,0,0],shB:[-2.55,0,.55],elB:[-.15,0,0],sp:.16,gira:.86},
 inchino:{torso:[.72,0,0],head:[.20,0,0],shF:[-.9,0,.45],elF:[-1.35,0,0],shB:[.75,0,.60],elB:[-.10,0,0],sp:.06,gira:.80}};
const falQ=new THREE.Quaternion(),falE=new THREE.Euler(),FA_N={};
function falSalva(o){FAL.S.push(o,o.quaternion.clone());}
// le pose delle braccia sono intere (sostituiscono), busto e testa si sommano
function falPosa(R,p,k,rip){if(!(k>.004))return;if(!rip)FAL.att.push(p,k);if(p.gira)R.model.rotation.y*=1-p.gira*k;const [a,b]=R.arms;for(const [o,v,som] of [[R.torso,p.torso,1],[R.head,p.head,1],[a.sh,p.shF],[a.el,p.elF],[b.sh,p.shB],[b.el,p.elB]]){falSalva(o);falQ.setFromEuler(falE.set(v[0],v[1],v[2],'XYZ'));if(som)falQ.premultiply(o.quaternion);o.quaternion.slerp(falQ,k);}
  for(const [i,l] of R.legs.entries()){falSalva(l.hip);l.hip.rotation.z+=(i?1:-1)*p.sp*k;}}
const falK=(t,d,i,f)=>Math.min(1,t/i)*Math.min(1,Math.max(0,(d-t)/f)),falS=k=>k*k*(3-2*k);
// alone rosso alle spalle: la tuta è nera, e senza questo di profilo si perderebbe contro i muri scuri
function falAlone(){const on=falOn()&&hero.root.visible&&!P.dead&&/^(play|cellar|climb|enter|bossintro)$/.test(G.state);let m=FAL.alo;if(!on){if(m)m.visible=false;return;}
  if(!m){const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.45,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);
    const t=new THREE.CanvasTexture(c),a=new THREE.MeshBasicMaterial({map:t,color:0xd01420,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false});a.userData.keep=true;m=FAL.alo=new THREE.Mesh(new THREE.PlaneGeometry(1,1),a);m.geometry.userData.keep=true;m.userData.skipOl=true;m.renderOrder=-1;}
  if(m.parent!==scene)scene.add(m);const q=hero.root.position,b=Math.sin(G.time*2.3),v=FAL.vit>0?1:0;m.visible=true;m.position.set(q.x,q.y+1.02,q.z-.55);m.scale.set(2.3+b*.10+v*.9,3.0+b*.14+v*.9,1);m.material.opacity=.40+b*.05+v*.18;}
const _uhFa=updHeroVisual;
updHeroVisual=function(dt){for(let i=FAL.S.length-2;i>=0;i-=2)FAL.S[i].quaternion.copy(FAL.S[i+1]);FAL.S.length=0;_uhFa(dt);falAlone();const R=hero;if(!R||!R.vero||!falOn())return;
  if(!(dt>0)){for(let i=0;i<FAL.att.length;i+=2)falPosa(R,FAL.att[i],FAL.att[i+1],true);return;}FAL.att.length=0;      // a gioco fermo (pausa) la posa resta
  const st=G.state,gioco=st==='play'||st==='cellar',quieto=gioco&&P.onGround&&Math.abs(P.vx)<.3&&!P.atk&&!P.dead&&!(P.hurtT>0)&&!(P.dashT>0)&&!P.rebirth&&!(P.chargeT>0)&&!(P.throwT>0);
  // ali: chiuse a terra, si aprono nei salti e nelle pose
  const v=FAL.vit>0&&quieto,al=!P.onGround&&gioco?1.42:v?1.6:P.dashT>0?.86:st==='select'||st==='wardrobe'?1.12+Math.sin(G.time*1.7)*.05:1+Math.sin(G.time*1.4)*.02;FAL.ali=(FAL.ali==null?1:FAL.ali)+(al-(FAL.ali||1))*Math.min(1,dt*(al>1.3?16:7));const ba=!P.onGround&&gioco?Math.sin(G.time*26)*.07:0;R.cape.scale.x=FAL.ali+ba;
  // in volo e in corsa il mantello si alza e si gira verso chi guarda: di profilo si vede il disegno delle ali
  {const s0=R.flows[0]&&R.flows[0].segs[0],aria=!P.onGround&&gioco,co=gioco&&P.onGround?Math.min(1,Math.abs(P.vx)/7):0,tr=aria?.95:co*.55;FAL.rol=(FAL.rol||0)+(tr-(FAL.rol||0))*Math.min(1,dt*(aria?13:6));if(s0){s0.rotation.y=FAL.rol;if(aria)s0.rotation.x=Math.max(s0.rotation.x,.75*Math.min(1,FAL.rol));}}
  if(!P.onGround&&gioco&&Math.random()<dt*14)burst(P.x-P.face*.3,P.y+1.0,FAL.col,1,.5,.2,.10,-.2);
  // vittoria: braccia al cielo, poi l'inchino
  if(v){const t=2.6-FAL.vit;FAL.vit-=dt;falPosa(R,FA_P.vitt,falS(falK(t,1.35,.16,.22)));falPosa(R,FA_P.inchino,falS(falK(t-1.3>0?t-1.3:0,1.3,.24,.35)));FAL.fermo=0;return;}
  if(FAL.vit>0)FAL.vit=0;
  // da fermo: prima la posa da eroe, poi la fiamma lo distrae e deve scuotere la testa
  const nem=G.scene==='tower'&&!G.cleared&&vvNear(P.x,P.y,9);FAL.fermo=quieto&&!nem?FAL.fermo+dt:0;const f=FAL.fermo;
  if(f>2.6){const c=(f-2.6)%13;if(c<5.2)falPosa(R,FA_P.eroe,falS(falK(c,5.2,.35,.4)));else if(c<10){const u=c-5.2,k=falS(falK(u,4.8,.9,.25));falPosa(R,FA_P.fiamma,k);R.head.rotation.z+=Math.sin(G.time*1.6)*.10*k;if(!FAL.det&&u>.8){FAL.det=1;falDi('torcia',.6);}}
    else{FAL.det=0;const u=c-10;if(u<.9){falSalva(R.head);R.head.rotation.y+=Math.sin(u*22)*.42*Math.sin(Math.PI*u/.9);}}}else FAL.det=0;};
const _ufFa=updFloor;updFloor=function(dt){_ufFa.apply(this,arguments);FAL.pausa-=dt;if(FAL.vinto||!G.cleared||G.safe||G.tutorial||!falOn())return;FAL.vinto=true;FAL.vit=2.6;falVola(P.x-.9,P.y+1.7,-1,.42);falVola(P.x+.9,P.y+1.7,1,.42);burst(P.x,P.y+1.6,FAL.col,22,4,4,.25);falAura(isBossFloor(G.floor)?1000:500,P.x,P.y+3.2);falDi('vitt',.65);};
const _upFa=update;update=function(dt){const r=_upFa.apply(this,arguments);if(FA_V.length)falVoli(dt);return r;};
