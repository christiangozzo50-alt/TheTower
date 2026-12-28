/* =========================================================
   IL FUOCHISTA (secondo eroe della Torre di Ferro, liberato al piano 120)
   - La pala rovente: due mani, colpi lenti e larghi. Il terzo colpo della serie, la falciata e lo schianto lasciano braci a terra.
   - Mosse: Palata di brace, Bocca di forno, Alta pressione. Famiglio: la Salamandra di carbone.
   Forme: eroi/fuochista<n>, c_pale, c_famiferro (programma: modelli/ferro_eroi/fuochista.py)
   ========================================================= */
WMODELS.pala=[{n:'Pala da carbone'},{n:'Badile',dmg:1.12,cd:1.09,wid:1.12},{n:'Forcone da scorie',dmg:.94,crit:.05,len:1.04},{n:'Vanga a punta',dmg:.96,cd:.92,len:1.05},{n:'Mestolo da colata',dmg:1.05,cd:1.03},{n:'Colata',dmg:1.08,wid:1.1},{n:'Arco Voltaico',dmg:1.08}];   // le ultime due sono le esclusive (file 96)
WNEW.pala=[0,1,2,3,4,5,6];
const PALA_PAL={5:{acciaio:0x6a5054,acciaio2:0x2c2226,oro:0xc87a3a,cuoio:0x3a2220,cuoio2:0x2a1a18,gemma:0xff6a1e},6:{acciaio:0xcfe0f0,acciaio2:0x2e4468,oro:0xf0b450,cuoio:0x20304c,cuoio2:0x18243c,gemma:0x7af2ff}};
WEAPONS.pala=WMODELS.pala.map((m,v)=>({name:m.n,desc:'',make(g,K){const r=Math.max(0,RARITY.indexOf(K.R)),D=EV.on&&avPezzo('pale.pala'+v);
  if(!D){cvCarica('pale').then(()=>avArrivate('pala'));mesh(new THREE.CylinderGeometry(.022,.022,1.35,8),toon(0x6a4a30),0,-.28,0,g,true);mesh(rbox(.32,.42,.04,.02),toon(0x4a4e58),0,-1.14,0,g,true);return -1.36;}
  const ec=K.gem?K.gem.color.getHex():null,P_=avPal(r,PALA_PAL[v]?null:ec);if(ec==null&&!PALA_PAL[v])P_.gemma=0xff7a22;P_.scuro=0x221e20;if(PALA_PAL[v])Object.assign(P_,PALA_PAL[v]);
  avMesh(D,P_,'pa'+v+r+'|'+ec,g);g.userData.vera=1;g.userData.vero={};g.userData.lama=D.lg;g.userData.tipZ=0;return v===3?-1.44:-1.36;}}));
const _avPa=avCarica;avCarica=function(t){return t==='pala'?cvCarica('pale'):_avPa.apply(this,arguments);};
/* ---------- come colpisce ---------- */
COMBOS.pala=[{kind:'arc',from:1.35,to:4.95},{kind:'arc',from:5.3,to:2.2,rev:1},{kind:'arc',from:2.6,to:6.0,leanK:1.35}];
COMBOS.pala.forEach((sp,i)=>{const b=ANIM.heavy,a=Object.assign({},b,sp);for(const k of ['wind','act','rec','lunge','sfx'])a[k]=b[k];delete a.flip;ANIM['c_pala_'+i]=a;});
STILE.fuochista={c:{lean:.08,bn:.030,tw:1.4,cr:.03},g:{hF:-.52,kF:.68,hB:.48,kB:.50,crouch:.14,lean:.18,head:-.14},o:{f:1.5,a:.026,r:.05},q:{lean:.02,hF:-.12,hB:.14,kF:.14,kB:.18,crouch:.02}};
GEAR_PAL.fuochista={a:0x3a3430,b:0x454a54,t:0xc8641e};ABTHEME.fuochista='fire';CLASS_ROLE.fuochista='assaltatore';for(const c of CLASSES)if(c.id==='fuochista')c.role='assaltatore';
SHOP_POSE.fuochista={crouch:.12,ff:.40,fb:-.36,lean:-.06,twist:.40,head:-.06,shF:-2.2,elF:-.5,wrF:-.2,shB:-1.0,elB:-1.1,wrB:0,sB:.35,ry:.5};
SHOWS.fuochista=o=>{const {p,at,snd,seg,L,win,S,X,Y,Z,col,F,B,swing,rot}=o;   // due palate, poi pianta la pala: si apre il forno e la caldaia sfiata
  for(const k of [.45,1.05])if(at(k)){swing('heavy');}if(at(.62)||at(1.22)){B(F(1.0,.9),0xff7a1e,14,6,3,.6);B(F(1.0,.9),0x2a2422,8,5,3,.8);snd('heavy');}if(p>.4&&p<1.7)S.rot=rot;
  const g=win(1.8,2.35);if(g>0)L(g,{shF:-2.9,elF:-.25,shB:-2.8,elB:-.35,lean:-.18,head:-.25,crouch:.04});if(at(2.35))swing('heavy');
  if(at(2.5)){P.landT=.16;snd('slam');snd('boom');fxRing(...F(.9,.04),col,2.4,.5);fxRing(...F(.9,.05),0xffe08a,1.3,.4);B(F(.9,.1),0xff6a1e,34,5,11,.2);B(F(.9,.1),0xffd070,20,4,13,.2);}
  if(p>2.5&&p<3.2&&Math.random()<.7){S.rot=rot;B([X+rand(-.3,.3),Y+1.9,Z],0xdfe6ea,1,1,3,-.3);B(F(.9,.2),Math.random()<.5?0xff7a1e:0xffc04a,3,2,8,.1);}};
/* ---------- braci dopo i colpi larghi ---------- */
const FUO={t:0,last:-1,busy:false,acceso:null};
const fuocoSuo=()=>G.cls&&G.cls.id==='fuochista';
function fuoBrace(x,r,d,mul,y){addZone({x:clamp(x,-HALF+1,rightBound(P)+1),r,t:d,dmg:weaponDamage()*mul,col:0xff5a14,h:1.6,eff:null});if(!MP.ghost)burst(x,.2,0xffb04a,8,4,3,.7);}
function fuochistaTick(dt){const R=hero;if(!R||!fuocoSuo()||!(dt>0))return;const A=P.atk;
  if(G.scene==='tower'&&A&&!A.brace&&!A.noHit&&P.onGround&&A.t>A.wind+A.act*.6&&(A.mv==='nl'&&((P.combo||0)%3+3)%3===2||A.mv==='dl'||A.mv==='da')){A.brace=1;fuoBrace(P.x+P.face*1.55,1.15,2.4,.15);}
  if(FUO.t>0){FUO.t-=dt;if(G.scene!=='tower'||P.dead)FUO.t=0;const m=R.mats&&R.mats[0];if(m&&m.emissive){FUO.acceso=m;m.emissive.setHex(0xff5a14);m.emissiveIntensity=.26+.14*Math.sin(G.time*13);}
    if(Math.random()<dt*24)burst(P.x-P.face*.25+rand(-.1,.1),P.y+1.95,Math.random()<.35?0xff8a2e:0xe4ecf0,1,1,4,-.4);if(FUO.t<=0){sfx('tired');popNum(P.x,P.y+2.5,'Pressione finita','info');}}
  if(FUO.t<=0&&FUO.acceso){const m=FUO.acceso;FUO.acceso=null;if(m.userData.baseE)m.emissive.copy(m.userData.baseE);m.emissiveIntensity=m.userData.baseI==null?.07:m.userData.baseI;}}
const _uhFu=updHeroVisual;updHeroVisual=function(dt){const r=_uhFu.apply(this,arguments);if(!MP.ghost)try{fuochistaTick(dt);}catch(e){console.warn('fuochista',e);}return r;};
const _usFu=useStam;useStam=function(n){return _usFu.call(this,FUO.t>0&&fuocoSuo()?n*1.6:n);};
// sotto pressione ogni colpo esplode addosso a chi sta intorno
const _heFu=hitEnemy;hitEnemy=function(e,base,dir,o){const h0=e&&!e.dead?e.hp:null,r=_heFu.apply(this,arguments);
  if(FUO.t>0&&h0!=null&&(r||e.hp<h0)&&!FUO.busy&&!MP.ghost&&!G.inAbil&&!G.pvp&&fuocoSuo()&&!(o&&(o.noCombo||o.env||o.card||o.chained))&&G.scene==='tower'&&G.time-FUO.last>.09){FUO.last=G.time;FUO.busy=true;
    try{const x=e.x,y=e.y+e.h*.5;sfx('boom');shake(.16);burst(x,y,0xff6a1e,22,8,4,.3);burst(x,y,0xffe08a,10,5,3,.2);fxRing(x,y,.1,0xff7a1e,2.3,.28,true,0);for(const q of foes())if(Math.abs(q.x-x)<2.2+q.w/2&&Math.abs(q.y+q.h/2-y)<2.4)_heFu(q,weaponDamage()*(q===e?.35:.55),q.x>=x?1:-1,{kb:4,ky:4,hs:.2,noCombo:true,card:true,unblockable:true,effect:'fuoco'});}finally{FUO.busy=false;}}
  return r;};
/* ---------- le tre mosse ---------- */
Object.assign(NEWAB,{
  palata(){const f=P.face;startAttack(true,'ul');sfx('heavy');
    later(.17,()=>{const x=P.x+f*1.0,y=P.y+1.25;sfx('orb');burst(x,y,0xff7a1e,20,7,4,.6);burst(x,y,0x2a2422,12,6,4,.9);
      for(let i=0;i<7;i++)pProj({x,y,vx:f*(6.2+i*1.75),vy:9.4-i*.62,g:21,w:.55,h:.55,dmg:weaponDamage()*.62,life:1.5,kind:'fire',sz:.50+(i%3)*.12,effect:'fuoco',kb:4});});
    const x0=P.x;for(const [t,d] of [[.86,4.4],[.92,7.0],[.98,9.6]])later(t,()=>{fuoBrace(x0+f*d,1.35,3.2,.20);burst(x0+f*d,.2,0xff7a1e,10,4,3,.6);});},
  bocca(){const f=P.face;startAttack(true,'sa');sfx('heavy');P.invul=Math.max(P.invul,.35);
    later(.24,()=>{const x=clamp(P.x+f*2.9,-HALF+1,rightBound(P)),r=2.1;shake(.5);sfx('slam');sfx('boom');G.camPunch=.4;fxRing(x,.06,0,0xff6a1e,r+.5,.6);fxRing(x,.07,0,0xffe08a,r*.6,.5);if(typeof fonPozza==='function')fonPozza(x,r*.8,1.3,0);
      for(let i=0;i<5;i++)later(i*.13,()=>{fonFiamma(x+(i%2?.9:-.9)*(i?1:0)*rand(.5,1),i?rand(3,4.2):5,i?.62:.95);for(let k=0;k<4;k++)burst(x+rand(-1.3,1.3),.3,k%2?0xff6a1e:0xffc04a,5,3,13,.15);aoe(x,1.6,r+.35,i?.42:1.25,{kb:i?1:3,ky:i?5:15,hs:.35,stun:i?0:.6,effect:'fuoco',noCombo:i>0});});});},
  pressione(){sfx('ability');sfx('legend');if(!MP.ghost){FUO.t=6;popNum(P.x,P.y+2.6,'Alta pressione!','crit');}shake(.3);fxRing(P.x,P.y+.06,0,0xff6a1e,3.4,.5);fxRing(P.x,P.y+1.1,.1,0xffd070,2.2,.35,true,0);burst(P.x,P.y+1.4,0xff7a1e,30,8,5,.2);burst(P.x,P.y+1.6,0xe4ecf0,24,6,6,-.2);aoe(P.x,P.y+1,3.2,.7,{kb:9,ky:6,effect:'fuoco'});}
});
/* ---------- la Salamandra di carbone ---------- */
FAMI.fuochista={n:'Salamandra di carbone',un:'Una salamandra di carbone',p:'sal',t:'salam',h:[0,.05,.24],w:[.09,-.03,-.02],k:[0,0,-.24],e:[.112,.115,.098,.036,'y'],sp:0xff8a3a,col:{pelo:0x2c282c,gemma:0xff7a22,stoffa:0xb03a2a,stoffa3:0x3e4a58,capelli:0x20242c}};
const _fpS=famPosa;famPosa=function(O,t,S){const r=_fpS.apply(this,arguments);if(O.D.t!=='salam')return r;const so=S.so||0,w=1-so,mi=S.mi||0,f=t*(6+mi*8+(S.v||0)*.8);   // nuota nell'aria: zampe alternate, corpo e coda a esse
  for(const {q,s} of O.ali)q.rotation.set(0,Math.sin(f+(s>0?0:Math.PI))*.55*w,s*(-.10*w-so*.5));O.g.rotation.y=Math.sin(f*.5)*.14*w;if(O.k)O.k.rotation.set(.10*w,-Math.sin(f*.5-.9)*.55*w+so*1.0,0);return r;};
/* ---------- i modelli si scaricano quando servono ---------- */
const fuocoPre=()=>{if(fuocoSuo())for(const n of ['pale','famiferro','fonderia'])cvCarica(n).then(()=>{if(n==='pale')avArrivate('pala');});};
const _scFu=setClass;setClass=function(){const r=_scFu.apply(this,arguments);FUO.t=0;fuocoPre();return r;};fuocoPre();if(fuocoSuo())setHero(G.cls);
const _ecFu=enterCellar;enterCellar=function(){FUO.t=0;return _ecFu.apply(this,arguments);};
