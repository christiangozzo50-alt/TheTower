/* =========================================================
   DIVA DELLA BRACE: skin esclusiva del Lanciere
   Una popstar di fuoco tutta nostra: coda di capelli accesa, giacca corta, stivali rossi, occhiali a cuore e microfono. Parla ai suoi fan (le "braciole") come se fosse sempre in diretta.
   Ce l'hanno solo i giocatori in DIV.chi (nome registrato): non si vende e non esce dalle casse. Gli altri la vedono addosso a loro in co-op, nelle sfide, nel santuario e da spettatori, con pose, frasi e fiamme (in fondo al file).
   Forma: modelli/eroi/diva.py → eroi/lanciere3-4.bin. Qui ci sono frasi, pose da ferma, ingresso, bacio ai guardiani, balletto e fuoco; niente cambia danni o tempi dei colpi. Usa gli attrezzi di 90-falena.js.
   ========================================================= */
const DIV={sk:3,chi:['zero','anvswer'],col:0xff6a1a,t:0,pausa:6,fermo:0,vit:0,ing:0,bac:0,S:[],ult:{},ev:[],evN:0,hp0:0,ht0:0,cT:18,auT:0};
const DV_VIT=3.5,DV_ING=1.7,DV_BAC=1.25;
SKINS.lanciere[DIV.sk]={name:'Diva della brace',desc:'Capelli di fuoco, tacchi a spillo e zero pazienza. Sempre in diretta, sempre bollente. Tenere lontano dall\'acqua.',riservata:true,col:'#ff6a1a',
 body:{skin:0xd89a72,shirt:0xc9200f,sleeve:0xc9200f,fore:'skin',pants:0x211a24,boot:0xc9200f,glove:0x1b141c,hair:0xf2460e},
 // finché la figura scolpita non è scaricata
 make(R,K){const red=K.ds(0xc9200f),fu=K.ds(0xff7a16),oro=K.m(0xffbe32);SP.shell(R,red,0.3,0.68,0.02);SP.belt(R,K.m(0x8f120e),oro);SP.skirt(R,red,{len:0.2,n:2,w:0.25});M(R.head,G3.hring(0.21,0.03,1.02),fu,[0,0.1,0]);flow2(R,R.head,[0,0.2,-0.18],5,0.2,0.16,0.06,fu,0.5,0.9,0.03);}};
/* ---------- di chi è ---------- */
const divMia=()=>{try{return !!store.get('nameok',false)&&DIV.chi.includes(nameKey(MP.name()));}catch(e){return false;}};
const _suDv=skinUnlocked;skinUnlocked=function(id,v){return id==='lanciere'&&v===DIV.sk?divMia():_suDv(id,v);};
const divOn=()=>!!hero&&!!G.cls&&G.cls.id==='lanciere'&&hero.skin===SKINS.lanciere[DIV.sk];
setInterval(()=>{if(store.get('diva',0)||!divMia()||G.state!=='cellar')return;store.set('diva',1);toast('Skin Diva della brace','È tua: la trovi nell\'armadio, tra le skin del Lanciere');},5600);
// sopra quella chioma un elmo intero non ci sta: si porta il fregio, come un diadema
{const _ec=evCoperta;evCoperta=function(D){return D.nome==='lanciere3'||_ec(D);};const _ff=evFronte;evFronte=function(R){const D=R.evD;if(D&&D.nome==='lanciere3'&&!D.fronte)D.fronte={y:.118,rx:.158,zf:.152,zb:.172};return _ff(R);};}
/* ---------- colore dei poteri: fuoco quando la si indossa ---------- */
{const base=CLS_COL.lanciere,_sh=setHero;setHero=function(){const r=_sh.apply(this,arguments);CLS_COL.lanciere=divOn()?DIV.col:base;DIV.S.length=0;DIV.vit=DIV.fermo=DIV.ing=DIV.bac=0;return r;};if(divOn())CLS_COL.lanciere=DIV.col;}
const divEv=(...a)=>{const t=performance.now();DIV.ev=DIV.ev.filter(e=>t-e.t<1600).slice(-9);DIV.ev.push({t,a:[++DIV.evN,...a]});};
/* ---------- frasi ---------- */
const DV_B={
 piano:['Ciao braciole mie! Nuovo piano, stesso fuoco.','Siamo in diretta! Un cuoricino se mi vedete bruciare.','Room tour della torre: muffa, ossa e finalmente io.','Si è alzata la temperatura? Sì, sono entrata.','Get ready with me: oggi si picchia sui tacchi.','Spoiler: qui finisce tutto alla griglia.','Luce pessima. Per fortuna la porto io.','Zero gradi di stile, qui dentro. Rimedio subito.','Giorno cento che salgo la torre finché non mi danno la spunta blu.','Piano nuovo, outfit uguale. È ignifugo, non giudicate.','Entrata in scena. Rifacciamola, veniva meglio con più fumo.'],
 boss:['Un bacio di fuoco per te. Ustione in omaggio.','Ragazzi, collab con il guardiano! Lui non lo sa ancora.','Sei grosso. Ottimo, ci esce una grigliata per tutti.','Titolo del video: "Cucino un guardiano, finisce benissimo".','Ti taggo, così i tuoi parenti sanno dove trovarti.','Tu sei il boss? Tesoro, io sono la caldaia.','Ultime parole? Brevi però, il video dura quindici secondi.','Ti vedo teso. Tranquillo, ti sciolgo io.'],
 selfie:['Selfie! Dite tutti: BRACE!','Questa la posto. Filtro? Sono io il filtro.','Ne scatto altre quaranta e scelgo la prima.','Un attimo, il mio lato migliore. Cioè, tutti e due.','Didascalia: "Al naturale". Ho i capelli in fiamme.','Storia caricata. Telefono fuso. Di nuovo.','È venuta mossa. Colpa del calore.','Taggo la torre, magari mi paga l\'affitto.'],
 combo:['Questa combo va in tendenza!','Sono bollente, non toccate! Anzi, tocco io.','Al sangue, media, ben cotta… fatto!','Un like per ogni schiaffo!','Sto andando a fuoco! No, davvero.','Ricetta veloce: tre colpi, fiamma alta, servire.'],
 male:['Ahi! Questo lo taglio nel montaggio.','Mi hai spento un ciuffo! Un CIUFFO!','Ti segnalo, ti blocco e poi ti brucio.','Non mi hai fatto male. È contenuto drammatico.','Mi sto raffreddando. Brutto segno.','Questo non era nel contratto con lo sponsor.','Pubblicità! Torniamo tra un attimo.'],
 vitt:['Piano pulito! Iscrivetevi e accendete la campanella.','Ben cotti tutti. Buon appetito, braciole!','E con questo balletto vi saluto. Scherzo, si sale.','Video finito. Nemici pure.','Codice sconto BRACE10: dieci per cento di mostri in meno.','Ho spaccato. Anche il pavimento, un pochino.','Non rubatemi i passi. Sono caldi di forno.','Volete il tutorial? Passo uno: essere me.','Standing ovation! Ah no, sono tutti stesi.'],
 morte:['Diretta… terminata…','Mi sono… spenta…','Cancellate… quel filmato…','Braciole… giratevi… a metà cottura…','Connessione… persa…'],
 caso:['Ho fuso la terza cover del telefono questa settimana.','I miei capelli? Zero piega, duemila gradi.','Qui non c\'è campo. Questa sì che è una torre dell\'orrore.','Cento piani e nemmeno una presa per il caricabatterie.','Non sono acida. Sono piccante.','Il mio menù preferito? Tutto alla griglia.','Mi hanno detto di volare basso. Con questi tacchi? Impossibile.','Ho chiesto al mercante se accetta visibilità. Vuole monete.','Se mi sciolgo è colpa della regia.','Domanda per le braciole: fuoco alto o fuoco altissimo?','Dovevo solo stare calma. Fatto. Che noia.','Queste scale contano come allenamento gambe, vero?','Ho più follower io che gradini questa torre.','Unboxing della settimana: un barile. Non è finita bene.','Il mio segreto di bellezza? Dormire nel camino.','Volevo fare la cometa. Poi ho scoperto i social.','Commento fissato in alto: "regina". L\'ho scritto io.','Sento odore di bruciato. Tranquilli, sono sempre io.'],
 schivata:['Troppo lento! Sei in buffering?','Visualizzato e ignorato.','Mi hai mancata e ti sei pure scottato.','Schivata al rallentatore. Grazie, regia!','Sono fuoco, tesoro: non mi prendi.'],
 cassa:['Unboxing! Zitti tutti, si sente il legno.','Pacco dallo sponsor! Grazie, sponsor che non conosco.','Se dentro c\'è dell\'acqua faccio causa.','Haul di oggi: tutto quello che c\'è qui.'],
 santuario:['Un camino! Ciao, cugino.','Pausa benessere. Maschera viso: cenere.','Cinque minuti e riparto. Ci ricarichiamo, io e il telefono.','Che bel calduccio. Di solito è merito mio.'],
 mercante:['Mi fai lo sconto? Ti faccio una storia.','Ho un codice sconto. L\'ho inventato adesso.','Regalami qualcosa e ti taggo. No? Freddo, freddissimo.'],
 barile:['Boom! Questo diventa virale.','Fuochi d\'artificio gratis! Prego.','Non sono stata io. Va bene, sono stata io.']};
const DV_L=['+1.000 like','+3.000 like','+10.000 like','+1 milione di like','+500 cuori','nuovo follower!'];
const divLike=(i,x,y)=>{popNum(x,y,DV_L[i],'like');divEv('l',i,r2(x),r2(y));};
const divDi=(k,p,forza)=>{if(!divOn()||G.scene!=='tower'||!(Math.random()<p)||!forza&&(DIV.pausa>0||AVV_BU.length))return;const L=DV_B[k];let i=Math.floor(Math.random()*L.length);if(i===DIV.ult[k])i=(i+1)%L.length;DIV.ult[k]=i;DIV.pausa=rand(16,26);avvDi(P,L[i]);divEv('d',k,i);};
const _sfDv=startFloor;startFloor=function(f){const r=_sfDv.apply(this,arguments);DIV.vit=DIV.ing=DIV.bac=DIV.balla=0;DIV.vinto=false;DIV.auT=0;DIV.entra=divOn()&&!G.tutorial&&!isBossFloor(G.floor);if(divOn()&&!G.tutorial)later(isBossFloor(G.floor)?1.6:.5,()=>{if(G.state==='play')divDi(isBossFloor(G.floor)?'boss':'piano',isBossFloor(G.floor)?.9:.45);});return r;};
function divCaso(dt){if(!divOn()||G.state!=='play'||P.dead||G.tutorial||G.pvp)return;if((DIV.cT-=dt)>0)return;DIV.cT=rand(22,48);divDi(G.safe?'santuario':merchant&&merchant.near?'mercante':'caso',.85);}
const _pdDv=perfectDodge;perfectDodge=function(){const r=_pdDv.apply(this,arguments);divDi('schivata',.35);return r;};
const _ocDv=openChest;openChest=function(c){const era=c&&c.open,r=_ocDv.apply(this,arguments);if(c&&!era)divDi('cassa',.5);return r;};
const _omDv=openMerch;openMerch=function(){divDi('mercante',.7);return _omDv.apply(this,arguments);};
const _scDv=scScoppio;scScoppio=function(){const r=_scDv.apply(this,arguments);divDi('barile',.5);return r;};
function divPreso(){const h=P.hp,t=P.hurtT;if(divOn()&&h<DIV.hp0&&t>DIV.ht0+.01){if(P.dead||h<=0)divDi('morte',1,true);else if(h<S.maxHp*.35)divDi('male',.6);}DIV.hp0=h;DIV.ht0=t;}
/* ---------- fuoco ----------
   Le stesse fiamme delle torce, ma attaccate a lei: sulla coda di capelli e sulla punta della lancia. In più quelle che partono dai colpi forti e vivono un attimo. */
const DV_N=56,dvGeo=flmGeo.clone(),dvC=new THREE.InstancedBufferAttribute(new Float32Array(DV_N*3),3),dvS=new THREE.InstancedBufferAttribute(new Float32Array(DV_N),1);dvGeo.setAttribute('aC',dvC);dvGeo.setAttribute('aS',dvS);dvGeo.userData.keep=true;
const dvI=new THREE.InstancedMesh(dvGeo,flmM,DV_N);dvI.frustumCulled=false;dvI.count=0;dvI.userData.skipOl=true;scene.add(dvI);
const DV_R=new Set(),DV_F=[],dvO=new THREE.Object3D(),dvV=new THREE.Vector3(),dvW=new THREE.Vector3(),dvK=new THREE.Color();let dvT0=0;
// punti accesi: [osso, x, y, z, grandezza]
const dvPunti=R=>{const s=R.flows[0]&&R.flows[0].segs;return s?[[R.head,0,.225,-.27,.34,0],[s[0],.05,-.16,-.12,.30,1],[s[1],-.05,-.14,-.12,.34,2],[s[2],.02,-.10,-.10,.38,3]]:[];};
const dvMette=(n,x,y,z,s,ry,c,se)=>{dvO.position.set(x,y,z);dvO.rotation.set(0,0,ry);dvO.scale.set(s*.82,s,s);dvO.updateMatrix();dvI.setMatrixAt(n,dvO.matrix);dvK.setHex(c);dvC.setXYZ(n,dvK.r,dvK.g,dvK.b);dvS.setX(n,se%17);};
function dvFiamme(){const ora=performance.now()/1000,dt=Math.min(.05,Math.max(0,ora-dvT0));dvT0=ora;let n=0;
  for(const R of DV_R){let vis=true,top=R.root;for(let p=R.model;p;p=p.parent){top=p;if(!p.visible){vis=false;break;}}if(top!==scene){if(vis)DV_R.delete(R);continue;}if(R.spenta)continue;
    for(const [o,x,y,z,s,i] of R.dvP||(R.dvP=dvPunti(R))){if(n>=DV_N)break;dvV.set(x,y,z);o.localToWorld(dvV);const b=1+Math.sin(ora*(5+i)+i*2)*.12;dvMette(n++,dvV.x,dvV.y-s*.30,dvV.z,s*b,0,i===3?0xffb020:0xff6414,i*3.7+1);}
    if(R.tipF&&R.wpnF&&n<DV_N-1){R.tipF.getWorldPosition(dvV);R.arms[0].wr.getWorldPosition(dvW);const dx=dvV.x-dvW.x,dy=dvV.y-dvW.y,dz=dvV.z-dvW.z,l=Math.hypot(dx,dy,dz)||1;for(const [q,s] of [[.02,.25],[-.15,.21]]){const b=1+Math.sin(ora*7+q*9)*.10;dvMette(n++,dvV.x+dx/l*q,dvV.y+dy/l*q-s*.28,dvV.z+dz/l*q+.03,s*b,0,0xff6414,9+q*10);}}}
  for(let i=DV_F.length-1;i>=0;i--){const f=DV_F[i];f.t+=dt;const k=f.t/f.d;if(k>=1){DV_F.splice(i,1);continue;}f.x+=f.vx*dt;f.y+=f.vy*dt;if(n<DV_N)dvMette(n++,f.x,f.y,f.z,f.s*Math.min(1,k*5)*(1-k*k),f.ry*(1-k),f.c,f.se);}
  dvI.count=n;if(n){dvI.instanceMatrix.needsUpdate=true;dvC.needsUpdate=true;dvS.needsUpdate=true;}}
const _ftDv=flmTick;flmTick=function(){_ftDv();dvFiamme();};
const dvLingua=(x,y,vx,vy,s,d,c,z)=>{if(DV_F.length<30)DV_F.push({x,y,z:z==null?.35:z,vx,vy,s,d,t:0,c:c||0xff6414,ry:clamp(-vx*.10,-.7,.7),se:Math.random()*17});};
// fiammata di un colpo forte; scintille solo se servono (allo spettatore arrivano già con gli altri effetti)
function dvVampa(x,y,dir,grande,sc){const n=grande?6:3;for(let i=0;i<n;i++)dvLingua(x+rand(-.25,.25),y-.35+rand(-.2,.3),dir*rand(.8,3.4),rand(.4,1.9),rand(.45,.8)*(grande?1.35:1),rand(.28,.5),i%3?0xff6414:0xffa81e);if(sc){burst(x,y,0xff7a1e,grande?14:6,4,3,.1,.4);burst(x,y,0xffd24a,grande?6:2,3,3,-.05,.5);}}
// cerchio di lingue attorno ai piedi (ingresso e balletto)
function dvCerchio(x,y,sc){for(let i=0;i<9;i++){const a=i/9*TAU;dvLingua(x+Math.sin(a)*.55,y-.05,Math.sin(a)*1.5,.5,.42+(i%2)*.14,.55+(i%3)*.08,i%2?0xff6414:0xffa81e,Math.cos(a)*.55);}if(sc){fxRing(x,y+.06,0,DIV.col,2.2,.45);burst(x,y+.4,DIV.col,16,4,4,.15);}}
/* cuori: quelli piccoli del selfie e il bacio che vola sul guardiano */
const dvCuoreG=(()=>{const s=new THREE.Shape();s.moveTo(0,-.5);s.bezierCurveTo(-.16,-.28,-.56,-.06,-.56,.22);s.bezierCurveTo(-.56,.56,-.12,.60,0,.26);s.bezierCurveTo(.12,.60,.56,.56,.56,.22);s.bezierCurveTo(.56,-.06,.16,-.28,0,-.5);const g=new THREE.ShapeGeometry(s,8);g.userData.keep=true;return g;})(),DV_C=[];
function dvCuore(x,y,o){if(DV_C.length>=10)return;const m=new THREE.MeshBasicMaterial({color:o.c||0xff3f86,transparent:true,depthWrite:false,side:THREE.DoubleSide,fog:false}),q=new THREE.Mesh(dvCuoreG,m);q.position.set(x,y,.9);q.scale.setScalar(.01);q.userData.skipOl=true;scene.add(q);DV_C.push(Object.assign({q,m,t:0,x,y,x0:x,y0:y,d:.9,s:.22,f:Math.random()*6},o));}
function dvCuori(dt){for(let i=DV_C.length-1;i>=0;i--){const c=DV_C[i];c.t+=dt;const k=c.t/c.d;if(k>=1){if(c.tx!=null){dvVampa(c.tx,c.ty,0,true,!SPEC.on);fxRing(c.tx,c.ty,.6,0xff3f86,1.6,.4,true,0);for(let j=0;j<4;j++)dvCuore(c.tx+rand(-.5,.5),c.ty+rand(0,.5),{s:rand(.16,.28),d:rand(.6,.9)});}scene.remove(c.q);c.m.dispose();DV_C.splice(i,1);continue;}
  if(c.tx!=null){const e=k*k*(3-2*k);c.x=lerp(c.x0,c.tx,e);c.y=lerp(c.y0,c.ty,e)+Math.sin(Math.PI*k)*1.1;if((c.fi=(c.fi||0)-dt)<0){c.fi=.05;dvLingua(c.x,c.y-.2,0,.6,.38,.3);}}else{c.x+=Math.sin(c.t*6+c.f)*.5*dt;c.y+=1.3*dt;}
  const b=1+Math.sin(c.t*16)*.10;c.q.position.set(c.x,c.y,.9);c.q.scale.setScalar(Math.min(1,k*6)*c.s*b);c.q.rotation.z=Math.sin(c.t*5+c.f)*.22;c.m.opacity=c.tx!=null?1:1-k*k;}}
// colpi forti e critici: fiammata
const _heDv=hitEnemy;hitEnemy=function(e,base,dir,o){const h=e&&e.hp,r=_heDv.apply(this,arguments);if(r&&o&&o.melee&&!COMP.redir&&divOn()&&e.hp<h){const y=e.y+e.h*.55,forte=e.critKill||h-e.hp>base*1.7;if(forte||Math.random()<.3){dvVampa(e.x,y,dir,forte,true);divEv('v',r2(e.x),r2(y),dir,forte?1:0);}if(G.cmb&&G.cmb%15===0)divDi('combo',.7);}return r;};
/* ---------- pose: si aggiungono sopra a quelle del gioco e si tolgono al fotogramma dopo ----------
   La lancia resta nella destra, dritta come l'asta di un microfono: si muovono bacino, busto, testa, gambe e mano libera.
   som: si somma alla posa che c'è (bacino, busto, testa, gambe); il braccio libero invece la sostituisce. */
const dvQ=new THREE.Quaternion(),dvE=new THREE.Euler();
function dvOsso(F,o,x,y,z,k,som){if(!o||!(k>.003))return;F.S.push(o,o.quaternion.clone());if(som){dvQ.setFromEuler(dvE.set(x*k,y*k,z*k,'XYZ'));o.quaternion.multiply(dvQ);}else{dvQ.setFromEuler(dvE.set(x,y,z,'XYZ'));o.quaternion.slerp(dvQ,k);}}
const dvBraccio=(F,R,sh,el,k)=>{const b=R.arms[1];dvOsso(F,b.sh,sh[0],sh[1],sh[2],k);dvOsso(F,b.el,el[0],el[1],el[2],k);};
// anca: il peso su una gamba (s>0 la sinistra), l'altra piegata sulla punta; il bacino si regola da solo, così il piede che regge sta sempre a terra
const dvPie=(F,R,l,giu,fuori,k)=>{dvQ.copy(R.pelvis.quaternion).multiply(l.hip.quaternion).multiply(l.knee.quaternion).invert();pdQ.setFromEuler(dvE.set(giu,fuori,0,'YXZ'));dvQ.multiply(pdQ);F.S.push(l.foot,l.foot.quaternion.clone());l.foot.quaternion.slerp(dvQ,k);};
function dvAnca(F,R,s,k){const p=Math.min(1,Math.abs(s)),a=.185*clamp(s,-1.3,1.3);dvOsso(F,R.pelvis,0,0,a,k);dvOsso(F,R.torso,0,0,-a*1.75,k,1);dvOsso(F,R.head,0,0,a*.9,k,1);
  R.legs.forEach((l,i)=>{const lib=(i===1)!==(s>0),q=lib?p:0,v=i?1:-1;dvOsso(F,l.hip,-.36*q,v*.30*q,-a+v*(.045+.05*q),k);dvOsso(F,l.knee,.60*q,0,0,k);dvPie(F,R,l,.42*q,v*(.18+.30*q),k);});F.reg=s>0?1:0;F.rk=k;}
function dvTerra(F,R){if(!(F.rk>0))return;const f=R.legs[F.reg].foot;R.pelvis.updateWorldMatrix(true,false);R.legs[F.reg].hip.updateWorldMatrix(false,true);f.getWorldPosition(dvV);R.model.worldToLocal(dvV);const d=(.050-dvV.y)*F.rk;R.pelvis.position.y+=d;F.py=d;F.pyR=R;}
const dvSu=F=>{if(F.py&&F.pyR)F.pyR.pelvis.position.y-=F.py;F.py=0;F.pyR=null;};
const DV_M={fianco:[[.42,0,.72],[-.25,0,-1.55]],nuca:[[-2.35,0,.75],[-2.05,0,-.25]],via:[[-1.15,0,1.25],[-.25,0,0]],selfie:[[-1.62,.10,.34],[-.42,0,0]],alto:[[-2.85,0,.30],[-.22,0,0]],labbra:[[-1.15,0,-.10],[-2.28,0,-.25]],soffia:[[-1.45,0,1.15],[-.12,0,0]]};
const dvS3=k=>k*k*(3-2*k),dvFin=(t,d,i,f)=>dvS3(Math.max(0,Math.min(1,t/i,(d-t)/f)));
/* Tempi (F): fermo da quanto è ferma · vit balletto · ing ingresso · bac bacio. Da questi si ricava tutta la posa, quindi agli altri basta ricevere quattro numeri. */
function dvPosa(F,R){const tm=G.time;F.hz=0;F.tel=0;F.rk=0;let gira=0;
  if(F.vit>0){const t=DV_VIT-F.vit,k=dvFin(t,DV_VIT,.18,.35);gira=.92*k;
    if(t<1.45){const u=t/.36,s=Math.sin(Math.PI*u);dvAnca(F,R,s*1.25,k);const g=u*Math.PI;dvBraccio(F,R,[-2.35+Math.sin(g)*.30,0,.55+Math.cos(g)*.45],[-.75+Math.sin(g+1)*.35,0,0],k);dvOsso(F,R.chest,0,s*.22,0,k,1);F.hz=s*.35;}
    else if(t<2.15){const q=(t-1.45)/.70;R.model.rotation.y+=TAU*dvS3(q);dvBraccio(F,R,[-.35,0,1.35],[-.35,0,0],k);F.hz=-.9*Math.sin(Math.PI*q);F.vola=Math.sin(Math.PI*q);}
    else{const q=dvS3(Math.min(1,(t-2.15)/.16));dvAnca(F,R,1.35,k*q);dvBraccio(F,R,...DV_M.alto,k);dvOsso(F,R.chest,-.14,0,0,k*q,1);dvOsso(F,R.head,-.16,.12,0,k*q,1);}}
  else if(F.bac>0){const t=DV_BAC-F.bac,k=dvFin(t,DV_BAC,.14,.28),q=dvS3(clamp((t-.42)/.16,0,1)),a=DV_M.labbra,b=DV_M.soffia;gira=.80*k;dvAnca(F,R,-.8,k);dvBraccio(F,R,a[0].map((v,i)=>lerp(v,b[0][i],q)),a[1].map((v,i)=>lerp(v,b[1][i],q)),k);dvOsso(F,R.torso,.10*q,0,0,k,1);dvOsso(F,R.head,-.10-.06*q,0,.14*(1-q),k,1);}
  else if(F.ing>0){const t=DV_ING-F.ing,k=dvFin(t,DV_ING,.16,.30);gira=.80*k;const q=dvS3(clamp((t-.62)/.22,0,1)),a=DV_M.alto,b=DV_M.fianco;dvAnca(F,R,1.1,k);dvBraccio(F,R,a[0].map((v,i)=>lerp(v,b[0][i],q)),a[1].map((v,i)=>lerp(v,b[1][i],q)),k);dvOsso(F,R.head,-.14,0,0,k,1);dvOsso(F,R.chest,-.10,0,0,k,1);F.hz=Math.sin(clamp(t/.8,0,1)*Math.PI)*.4;}
  else if(F.fermo>2.2){const c=(F.fermo-2.2)%16.4;
    if(c<5.4){const k=dvFin(c,5.4,.40,.40),s=c<2.8?1:-1,q=dvS3(Math.min(1,Math.abs(c-2.8)/.35));gira=.74*k;dvAnca(F,R,s*q,k);dvBraccio(F,R,...DV_M.fianco,k);dvOsso(F,R.head,-.06,Math.sin(tm*.9)*.16,0,k,1);dvOsso(F,R.chest,-.06+Math.sin(tm*1.8)*.02,0,0,k,1);F.hz=Math.sin(tm*1.8)*.05;}
    else if(c<8.6){const t=c-5.4,k=dvFin(t,3.2,.35,.40),q=dvS3(clamp((t-1.05)/.30,0,1)),r=dvS3(clamp((t-1.7)/.5,0,1));gira=.80*k;dvAnca(F,R,-.9,k);const L=DV_M,m=i=>L.nuca[i].map((v,j)=>lerp(lerp(v,L.via[i][j],q),L.fianco[i][j],r));dvBraccio(F,R,m(0),m(1),k);dvOsso(F,R.head,-.10-.20*Math.sin(Math.PI*q),.42*(1-q)-.45*Math.sin(Math.PI*clamp((t-1.0)/.9,0,1)),.16*(1-q),k,1);F.hz=Math.sin(Math.PI*clamp((t-1.05)/1.1,0,1))*1.15;F.vola=Math.sin(Math.PI*clamp((t-1.05)/.9,0,1))*.8;}
    else if(c>10&&c<15){const t=c-10,k=dvFin(t,5,.40,.40),n=Math.floor(t/1.3),s=n%2?-1:1;gira=.88*k;dvAnca(F,R,s*.85,k);dvBraccio(F,R,...DV_M.selfie,k);dvOsso(F,R.head,-.08,.24,s*.20,k,1);dvOsso(F,R.torso,.04,.14,0,k,1);F.tel=k;}}
  if(gira>0)R.model.rotation.y*=1-gira;dvTerra(F,R);return gira;}
// mentre è in posa la lancia sta dritta al suo fianco, come quando il gioco è tranquillo
const dvCalma=(F,R)=>{if(R&&R.vero&&(F.vit>0||F.ing>0||F.bac>0||F.fermo>1.6)){const an=anOf(R);an.calm=Math.max(an.calm||0,Math.min(1,(an.calm||0)+.12));}};
/* telefono del selfie e lampo */
function dvTelefono(F,R){let g=F.cell;if(g&&g.parent!==R.arms[1].wr){if(g.parent)g.parent.remove(g);g=F.cell=null;}if(!(F.tel>.35)){if(g)g.visible=false;return;}
  if(!g){g=F.cell=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.105,.20,.016),new THREE.MeshBasicMaterial({color:0xff2f78})),s=new THREE.Mesh(new THREE.PlaneGeometry(.088,.175),new THREE.MeshBasicMaterial({color:0xbfe8ff})),o=new THREE.Mesh(new THREE.CircleGeometry(.014,12),new THREE.MeshBasicMaterial({color:0x2a0a16})),l=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:falLuce(),color:0xffffff,transparent:true,depthWrite:false,depthTest:false,blending:THREE.AdditiveBlending,fog:false}));
    s.position.z=-.0095;s.rotation.y=Math.PI;o.position.set(.030,.074,.0095);l.position.set(.03,.07,.05);l.renderOrder=5;g.add(b,s,o,l);g.lampo=l;g.traverse(q=>q.userData.skipOl=true);R.arms[1].wr.add(g);}
  g.visible=true;g.position.set(0,-.15,.03);
  // lo schermo guarda lei: si raddrizza rispetto al corpo, qualunque sia il braccio
  R.arms[1].wr.updateWorldMatrix(true,false);R.arms[1].wr.getWorldQuaternion(dvQ).invert();R.model.getWorldQuaternion(g.quaternion);g.quaternion.premultiply(dvQ);
  const L=F.lampo>0?F.lampo/.16:0;g.lampo.visible=L>0;g.lampo.scale.setScalar(.6+1.6*L);g.lampo.material.opacity=L;}
// mio: è il proprio eroe (decide lui i momenti e parla); per gli altri i tempi arrivano dalla rete
function divAnima(F,R,dt,mio){DV_R.add(R);if(!F.mano)R.arms[1].wr.getWorldPosition(F.mano=new THREE.Vector3());R.spenta=!!P.dead&&P.hp<=0;
  if(dt>0){const st=G.state,gioco=st==='play'||st==='cellar',quieto=gioco&&P.onGround&&Math.abs(P.vx)<.3&&!P.atk&&!P.dead&&!(P.hurtT>0)&&!(P.dashT>0)&&!P.rebirth&&!(P.chargeT>0)&&!(P.throwT>0)&&!P.dragon,scena=st==='bossintro';
    const nem=mio&&G.scene==='tower'&&!G.cleared&&vvNear(P.x,P.y,9);
    if(mio&&DIV.entra&&st==='play'){DIV.entra=false;if(quieto&&!G.pvp)F.ing=DV_ING;}
    // il balletto aspetta che ci si fermi, per qualche secondo
    if(mio&&DIV.balla>0){DIV.balla-=dt;if(quieto){DIV.balla=0;F.vit=DV_VIT;F.ing=F.bac=0;}}
    for(const [q,ok] of [['vit',quieto],['ing',quieto],['bac',quieto||scena]]){if(F[q]>0)F[q]=ok?Math.max(0,F[q]-dt):0;}
    F.fermo=quieto&&!nem&&!(F.vit>0||F.ing>0||F.bac>0)&&(mio||F.fermo>0)?F.fermo+dt:0;F.lampo=Math.max(0,(F.lampo||0)-dt);
    // momenti che lasciano un segno: schiocco, giravolta, scatti
    const ti=DV_ING-F.ing,tv=DV_VIT-F.vit,c=F.fermo>2.2?(F.fermo-2.2)%16.4:0,vede=R.root.visible&&R.model.visible,passa=(id,v,s)=>{const era=F['_'+id];F['_'+id]=v;return vede&&era!=null&&era<s&&v>=s&&v-era<.5;};
    if(F.ing>0&&passa('in',ti,.40)){dvCerchio(P.x,P.y,!SPEC.on);dvV.copy(F.mano);dvVampa(dvV.x,dvV.y+.2,0,false,false);if(mio)sfx('ability');}else if(!(F.ing>0))F._in=0;
    if(F.vit>0){if(passa('g1',tv,1.5)){dvCerchio(P.x,P.y,!SPEC.on);if(mio)sfx('swing');}if(passa('g2',tv,2.34)){dvV.copy(F.mano);dvVampa(dvV.x,dvV.y+.25,0,true,!SPEC.on);if(mio)sfx('ability');}}else F._g1=F._g2=0;
    const sc=c>10&&c<15?c-10:0;for(const [i,s] of [[0,1.0],[1,2.3],[2,3.6]])if(passa('s'+i,sc,s)){F.lampo=.16;dvV.copy(F.mano);dvCuore(dvV.x+rand(-.2,.2),dvV.y+.35,{s:rand(.16,.24)});if(mio){sfx('ui');if(i===0)divDi('selfie',.75);if(i===2&&G.scene==='tower')divLike(Math.random()<.2?4:Math.floor(Math.random()*2),P.x+1,P.y+2.9);}}}
  F.vola=0;dvPosa(F,R);dvTelefono(F,R);R.arms[1].wr.getWorldPosition(F.mano);
  // la coda di fuoco segue le pose: frusta di lato e si alza nelle giravolte
  {const s=R.flows[0]&&R.flows[0].segs;if(s){if(dt>0){F.cz=(F.cz||0)+((F.hz||0)-(F.cz||0))*Math.min(1,dt*11);F.cv=(F.cv||0)+((F.vola||0)-(F.cv||0))*Math.min(1,dt*9);}s[0].rotation.z=(F.cz||0)*.55;s[1].rotation.z=(F.cz||0)*.45;s[2].rotation.z=(F.cz||0)*.40;if(F.cv>.01){F.S.push(s[0],s[0].quaternion.clone());dvQ.setFromEuler(dvE.set(.75*F.cv,0,0));s[0].quaternion.multiply(dvQ);}}}}
const _uhDv=updHeroVisual;
updHeroVisual=function(dt){dvSu(DIV);falTogli(DIV);if(divOn())dvCalma(DIV,hero);_uhDv(dt);if(hero&&hero.vero&&divOn())divAnima(DIV,hero,dt,true);};
const _ufDv=updFloor;updFloor=function(dt){_ufDv.apply(this,arguments);DIV.pausa-=dt;divCaso(dt);if(DIV.vinto||!G.cleared||G.safe||G.tutorial||!divOn())return;DIV.vinto=true;DIV.balla=5;divLike(isBossFloor(G.floor)?3:2,P.x,P.y+3.2);divDi('vitt',.65);};
// il bacio: quando l'inquadratura torna su di lei, prima di "Combatti!"
const _ubDv=updBossIntro;updBossIntro=function(dt){const B=G.bi;_ubDv(dt);if(!B||!B.e||!divOn()||B.t<5.55||B.bacio)return;B.bacio=1;DIV.bac=DV_BAC;const e=B.e;setTimeout(()=>{if(!divOn()||e.dead||P.dead||G.scene!=='tower')return;const a=[P.x+P.face*.75,P.y+1.75,e.x,e.y+e.h*(e.sc||1)*.62];dvBacio(...a);divEv('b',...a.map(r2));sfx('orb');},520);};
const dvBacio=(x,y,tx,ty)=>dvCuore(x,y,{tx,ty,s:.50,d:.75,c:0xff5a3c});
const _upDv=update;update=function(dt){const r=_upDv.apply(this,arguments);divPreso();return r;};
const _ptDv=updParticles;updParticles=function(dt){_ptDv.apply(this,arguments);if(DV_C.length)dvCuori(dt);};
/* ---------- anche gli altri la vedono: co-op, sfide, santuario, spettatori ----------
   Come per la Falena: con lo stato dell'eroe viaggiano i tempi delle pose (dv) e le ultime cose successe (de), ognuna con il suo numero. Delle frasi passa solo il numero nell'elenco. */
const _msDv=mpMyState;mpMyState=function(){const m=_msDv.apply(this,arguments);if(divOn()){const t=performance.now();m.dv=[r2(DIV.vit),r2(DIV.fermo),r2(DIV.ing),r2(DIV.bac),DIV.evN];const L=DIV.ev.filter(e=>t-e.t<1600).map(e=>e.a);if(L.length)m.de=L;}return m;};
const divStato=R=>R.div||(R.div={S:[],vit:0,fermo:0,ing:0,bac:0});
const _riDv=mpRecvInto;mpRecvInto=function(R,m){_riDv.apply(this,arguments);if(!Array.isArray(m.dv)||m.c!=='lanciere'||m.sk!==DIV.sk){R.dvN=null;return;}
  const F=divStato(R),D=[['vit',DV_VIT],['fermo',1e6],['ing',DV_ING],['bac',DV_BAC]];D.forEach(([k,mx],i)=>{const v=falNum(m.dv[i],0,mx);if(Math.abs(v-F[k])>.3||v<=0)F[k]=v;});const n=falNum(m.dv[4],0,1e9);
  if(R.dvN==null||n<R.dvN){R.dvN=n;return;}
  const N0=R.dvN,qui=G.scene==='tower'&&m.sc==='tower'&&m.fl===G.floor&&R.hero&&(SPEC.on?SPEC.built&&G.state==='spec':true);R.dvN=n;if(!qui||!Array.isArray(m.de))return;
  for(const e of m.de.slice(-10)){if(!Array.isArray(e)||!(e[0]>N0))continue;const x=falNum(e[2],-60,60),y=falNum(e[3],-2,30);
    if(e[1]==='d'){const L=Object.prototype.hasOwnProperty.call(DV_B,e[2])&&DV_B[e[2]],t=L&&L[e[3]|0];if(t&&!AVV_BU.some(b=>b.o!==R)){R.alt=3.85;avvDi(R,t);}}
    else if(e[1]==='v')dvVampa(x,y,e[4]<0?-1:1,!!e[5],!SPEC.on);
    else if(e[1]==='b')dvBacio(x,y,falNum(e[4],-60,60),falNum(e[5],-2,30));
    else if(e[1]==='l'&&!SPEC.on){const t=DV_L[e[2]|0];if(t)popNum(falNum(e[3],-60,60),falNum(e[4],-2,30),t,'like');}}};
const _evDv=eroeVivo;eroeVivo=function(dt){const R=hero,mia=R&&R.vero&&divOn(),F=R&&(R.div||mia&&(R.div={S:[],vit:0,fermo:0,ing:0,bac:0}));if(F){dvSu(F);falTogli(F);}if(mia)dvCalma(F,R);_evDv(dt);if(mia){const g=divGioc(R),K=['vit','fermo','ing','bac'];if(g)for(const k of K)F[k]=g[k];divAnima(F,R,dt,false);if(g)for(const k of K)g[k]=F[k];}};
function divGioc(H){for(const M of [MP.players,HUB.players,SPEC.mates])if(M)for(const R of M.values())if(R.hero===H)return divStato(R);return SPEC.R&&SPEC.R.hero===H?divStato(SPEC.R):null;}
