
/* =========================================================
   MOSSE SUPREME: la terza mossa è sempre la più forte
   Ogni terza mossa finisce con un colpo tutto suo: torrioni che scoppiano, l'ascia gigante, il corvo, la montagna di ghiaccio…
   Le forme sono in Blender (modelli/mosse/finali.py → eroi/fx_finali-1.bin). SUP è la tavola delle regole:
   t quando parte dopo la mossa · h quanto manca al colpo da quando si vede · mul danno (in colpi d'arma) · r raggio · o opzioni del colpo.
   Tarata misurando le tre mosse di ogni eroe su un manichino e su cinque: la terza deve battere le altre due in tutti e due i casi.
   Le mosse degli altri giocatori arrivano con le posizioni vere: messaggio 'mfx' (prima la replica le rifaceva a occhio, dove credeva che fosse il compagno).
   ========================================================= */
const SUP={
  bastione:{t:.45,h:.42,mul:9.5,r:5.4,o:{kb:14,ky:9,stun:1.2}},
  terremoto:{t:.95,h:.30,mul:6.5,r:5.6,o:{kb:11,ky:13,hs:.6}},
  pioggialance:{t:.55,h:.34,mul:11,r:5.2,davanti:1,o:{kb:8,ky:11,hs:.6}},
  mille:{t:.62,h:.30,mul:10.5,r:5.6,o:{kb:9,ky:8,crit:true,k:.5}},
  fenice:{t:.62,h:.10,mul:10,r:5.8,vicino:13,o:{kb:12,ky:10,effect:'fuoco'}},
  bufera:{t:1.5,h:.26,mul:10,r:5.6,davanti:1,o:{kb:5,ky:10,stun:1.8,effect:'gelo'}},
  tempestafulmini:{t:1.75,h:.22,mul:4,r:5.6,o:{kb:7,ky:10,stun:.9,effect:'fulmine'}},
  orso:{t:.35,h:.22,mul:8,r:5.2,o:{kb:12,ky:9,hs:.5}},
  supernova:{t:.02,h:.52,mul:8,r:7.4,o:{kb:14,ky:9,hs:.6}},
  nube:{t:.55,h:.36,mul:7.5,r:5.4,davanti:.6,o:{kb:4,ky:8,effect:'vampiro'},cura:.04},
  scudodivino:{t:.55,h:.34,mul:9.5,r:5.4,o:{kb:13,ky:12,stun:.8},cura:.06},
  colpopreciso:{t:.30,h:.34,mul:8.5,r:5.2,davanti:1,o:{kb:11,ky:9,hs:.5}},
  vuoto:{t:.42,h:.36,mul:9,r:6.4,davanti:.7,o:{kb:9,ky:6,hs:.5}},
  ascesa:{suolo:1,h:.04,mul:8.5,r:5.8,o:{kb:13,ky:12,hs:.6}},
  sostituzione:{t:.45,h:.32,mul:10,r:5.6,o:{kb:9,ky:10,hs:.6}},
};
/* ---------- aspetto ---------- */
MS_SOL.iceberg=[0x0d3a78,0x4fa6e2,0xbfeeff];
const supF=(n,pal,o)=>mkF(n,pal,Object.assign({rip:[2,1.4],vel:[-1.4,.3],cal:1.0,int:.92},o||{}));
const supMio=(x,y)=>Math.abs(x-(MSR||P).x)<1.7&&Math.abs(y-(MSR||P).y)<2.5;   // l'effetto è addosso a chi lo lancia: gli va dietro, non davanti
function supBotto(x,y,pal,s){const su=supMio(x,y);MSZ=su?-1.3:0;try{supBotto2(x,y,pal,su?s*.92:s,su);}finally{MSZ=0;}}
function supBotto2(x,y,pal,s,su){msScoppio(x,y+.7,.85*s,pal,true);msOnda(x,y+.05,6.4*s,pal,.75);msOnda(x,y+1.1,4.6*s,pal,.5,true,1);msCorona(x,y,2.1*s,pal,.7,.95);const r=mkS('cerchio_rocce','roccia');
  if(r){r.position.set(x,y,0);msVivi(r,1,(r,k)=>{const e=easeOutBack(Math.min(1,k*5));r.position.y=y-.8+.8*e-(k>.65?(k-.65)/.35*1:0);r.scale.set(2.5*s,(su?.55:.8)*s,(su?1.1:1.8)*s);msU(r,'uA',k>.8?(1-k)/.2:1);});}}
// arma che cade dall'alto: h secondi di caduta, poi resta piantata e si consuma
function supCade(nome,x,y,s,h,pal,f,o){const m=supF(nome,pal,o);if(!m)return false;const D=h+.95;let giu=false;const su=supMio(x,y);m.position.set(x,y+11,su?-1.1:1.3);if(!su){m.renderOrder=6;m.material.depthTest=false;}
  msVivi(m,D,(m,k)=>{const t=k*D,u=Math.min(1,t/h);m.position.y=y+(1-u*u*u)*9-(u>=1?.25*s:0);const v=u<1?1.12-.12*u:1+.06*Math.sin((t-h)*40)*Math.max(0,1-(t-h)*6);m.scale.set(s*f/v,s*v,s);if(u>=1&&!giu){giu=true;supBotto(x,y,pal,.72);}msU(m,'uDis',t>h+.5?(t-h-.5)/.45*1.25:0);});
  msSigillo(x,y,h+.15,2.4,pal,1);return true;}
Object.assign(MSF,{
  sup_bastione:(x,y,f,h,pal)=>{const P_=[[-2.7,1.05],[2.7,1.05],[0,1.35]];if(!MS.geo.get('torrione'))return false;P_.forEach(([dx,s],i)=>{const m=supF('torrione',pal,{rip:[1,1],vel:[-.3,0],cal:.95,int:.62});if(!m)return;m.position.set(x+dx,y-3,i===2?-.9:-.2);const D=h+.5;
      msVivi(m,D,(m,k)=>{const t=k*D,e=easeOutBack(Math.min(1,Math.max(0,t-i*.05)/.17));m.position.y=y-4.2*(1-e);m.scale.set(s*(t>h?1+(t-h)*1.4:1),s,s);msU(m,'uDis',t>h?(t-h)/.5*1.3:0);if(t<.2&&Math.random()<.6)burst(x+dx+rand(-.6,.6),y+.1,0xb9ad98,2,4,3);});});
    later(h,()=>{supBotto(x,y,pal,1.05);for(const s of [-1,1])msScoppio(x+s*2.7,y+1.4,.8,pal,false);msSchegge(x,y,7,.5);});return true;},
  sup_terremoto:(x,y,f,h,pal)=>supCade('ascia',x,y,1.55,h,pal,f||1),
  sup_pioggialance:(x,y,f,h,pal)=>supCade('lancia_col',x,y,1.25,h,pal,1),
  sup_scudodivino:(x,y,f,h,pal)=>{const r=mkF('raggi',pal,{rip:[1,2],vel:[-2.5,0],cal:1.1});if(r){r.position.set(x,y+4.2,-.6);msVivi(r,h+.7,(r,k,dt)=>{r.scale.setScalar(1.2+3.4*easeOutQuart(k));r.rotation.y+=dt*.5;msU(r,'uDis',Math.max(0,(k-.45)/.55)*1.2);});}return supCade('spada_sacra',x,y,1.35,h,pal,1);},
  sup_mille:(x,y,f,h,pal)=>{const c=supF('corvo',pal,{rip:[1.4,1.2]});if(!c)return false;const D=h+.75;c.position.set(x,y+1,-.7);
    msVivi(c,D,(c,k)=>{const t=k*D,e=easeOutBack(Math.min(1,t/.2)),b=Math.sin(t*17);c.scale.set(1.75*e*(1-.10*Math.max(0,b)),1.75*e*(1+.08*b),1.75);c.position.y=y+.3+(t>h?(t-h)*3.2:0);msU(c,'uDis',t>h+.12?(t-h-.12)/.6*1.25:0);});
    later(h,()=>{for(let i=0;i<9;i++){const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.4,int:1.25});if(!s)break;const a=i/9*Math.PI+rand(-.1,.1);s.position.set(x+rand(-2.6,2.6),y+rand(.5,2.6),.35);s.rotation.z=a;const L=rand(1.2,2);msVivi(s,.4+i*.02,(s,k)=>{s.scale.set(.5+.5*k,L*(.6+.6*easeOutQuart(k)),1);msU(s,'uDis',k*1.2);});}msOnda(x,y+1.1,5,pal,.5,true,1);msCorona(x,y,2,pal,.6,1.2);});return true;},
  sup_fenice:(x,y,f,h,pal)=>{const A=[];const g=msGruppo(x,y+1.2,-.3);for(const s of [1,-1]){const w=mkF('fenice_ala',pal,{rip:[1.3,1.2],vel:[-1.8,.2],cal:1.25,int:1.15});if(!w)return false;g.add(w);A.push(w);}
    msVivi(g,1.05,(g,k)=>{const t=k*1.05,e=easeOutBack(Math.min(1,t/.16));g.position.y=y+1.2+t*2.6;A.forEach((w,i)=>{const s=i?1:-1;w.scale.set(s*1.75*e,1.75*e,1.4);w.rotation.z=-s*(.25+Math.sin(t*13)*.32);msU(w,'uDis',t>.5?(t-.5)/.55*1.25:0);});});
    later(h,()=>{supBotto(x,y,pal,1.15);for(let i=0;i<9;i++)later(i*.02,()=>msFiamma(x+rand(-4.6,4.6),y+.02,rand(.7,1.2),rand(1,1.6),pal));});return true;},
  sup_bufera:(x,y,f,h,pal)=>{const c=mkS('iceberg','iceberg',{rim:.35,glow:.1});if(!c)return false;const D=h+1.15;c.position.set(x,y,0);
    msVivi(c,D,(c,k)=>{const t=k*D,e=easeOutBack(Math.min(1,Math.max(0,t-h*.4)/(h*.6)));c.scale.set(1.35*Math.max(.01,e),1.3*Math.max(.01,e),1.2);msU(c,'uA',t>h+.75?1-(t-h-.75)/.4:1);});
    msSigillo(x,y,h+.2,2.6,pal,1,'sig_gelo');later(h,()=>{msOnda(x,y+.05,6.4,pal,.75);msBreve('scoppio',pal,x,y+1.2,1.6,.55,{cal:.9,vel:[-2,.3]},(m,k)=>m.scale.setScalar(.7+1.9*easeOutQuart(k)));msCorona(x,y,2.2,pal,.7,1);});return true;},
  sup_tempestafulmini:(x,y,f,h,pal)=>{for(let i=0;i<3;i++){const n=mkF('nube',pal,{rip:[1.2,1.2],vel:[.3,-.5],cal:.55,int:.7});if(!n)return false;n.position.set(x+(i-1)*2.1,y+7.2,-.8);msVivi(n,h+.6,(n,k)=>{const e=Math.min(1,k*5);n.scale.set(2.2*e,1.1*e,1.4);msU(n,'uDis',k>.6?(k-.6)/.4*1.2:.1);});}
    msSigillo(x,y,h+.2,2.8,pal,1,'sig_tuono');later(h,()=>{for(let i=0;i<5;i++)later(i*.035,()=>msSaetta(x+rand(-1.4,1.4),y+8,x+rand(-.35,.35),y,.4+i*.1,pal));for(const s of [-1,1])for(let i=0;i<2;i++)msSaetta(x,y+.3,x+s*rand(3,5.4),y+rand(.2,2.4),.6,pal);supBotto(x,y,pal,1.05);});return true;},
  sup_orso:(x,y,f,h,pal)=>{if(!MS.geo.get('artigli'))return false;[[0,1,.0],[1,-1,.13]].forEach(([i,s,d])=>later(Math.max(.01,h-.10+d),()=>{const m=supF('artigli',pal,{rip:[3,1],vel:[-4,0],cal:1.15,int:1.05});if(!m)return;m.position.set(x+f*1.2,y+1.5,.5);m.rotation.z=0;
      msVivi(m,.55,(m,k)=>{const e=easeOutQuart(Math.min(1,k*3));m.scale.set(f*s*(1.3+.9*e),1.3+.9*e,1);msU(m,'uDis',k>.3?(k-.3)/.7*1.25:0);});}));later(h,()=>supBotto(x,y,pal,.95));return true;},
  sup_supernova:(x,y,f,h,pal)=>{for(let i=0;i<4;i++)later(h+i*.05,()=>msOnda(x,y+1.2,5+i*1.8,pal,.7,true,1));later(h,()=>supBotto(x,y,pal,1.3));return true;},
  sup_nube:(x,y,f,h,pal)=>{const m=supF('falce',pal,{rip:[1.6,1.4]});if(!m)return false;const D=h+.55;m.position.set(x-f*1.6,y+2.3,.3);
    msVivi(m,D,(m,k)=>{const t=k*D,u=Math.min(1,t/h),a=u<.55?-easeOutCubic(u/.55)*.9:lerp(-.9,1.9,easeOutQuart((u-.55)/.45));m.rotation.z=-f*a;const e=easeOutBack(Math.min(1,t/.14));m.scale.set(f*1.75*e,1.75*e,1.75);msU(m,'uDis',t>h+.1?(t-h-.1)/.45*1.25:0);});
    later(h*.62,()=>{const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.4,int:1.2});if(s){s.position.set(x-f*1,y+1.6,.35);s.rotation.z=f>0?-.35:Math.PI+.35;msVivi(s,.45,(s,k)=>{s.scale.setScalar(2.4+1.5*easeOutQuart(k));msU(s,'uDis',k*1.15);});}});
    later(h,()=>{supBotto(x,y,pal,.95);for(let i=0;i<4;i++)later(i*.06,()=>msTeschio(x+rand(-2.6,2.6),y+.6,pal,true));});return true;},
  sup_colpopreciso:(x,y,f,h,pal)=>{const m=supF('aquila',pal,{rip:[1.8,1.2],vel:[-2.4,.2]});if(!m)return false;const x0=x-f*7,y0=y+6.6,D=h+.4;m.rotation.z=Math.atan2(y+1-y0,(x-x0)*1)*1;
    msVivi(m,D,(m,k)=>{const t=k*D,u=t/h;m.position.set(lerp(x0,x,Math.min(1.25,u)),lerp(y0,y+1,Math.min(1,u*u)),.3);m.scale.set(1.9*f,1.9*(1+.12*Math.sin(t*26)),1.9);m.rotation.z=-f*.72*(1-Math.max(0,u-1));msU(m,'uDis',u>1?(t-h)/.4*1.3:0);if(Math.random()<.8)burst(m.position.x-f*1.4,m.position.y+.8,pal[1],2,2,.5,-.2);});
    later(h,()=>supBotto(x,y,pal,1));return true;},
  sup_vuoto:(x,y,f,h,pal)=>{const m=supF('oni',pal,{rip:[1.2,1.2],vel:[-.8,.3],cal:1.05});if(!m)return false;const D=h+.6;m.position.set(x,y+2.5,-1);
    msVivi(m,D,(m,k)=>{const t=k*D,e=easeOutBack(Math.min(1,t/.16));m.scale.setScalar(1.9*e*(t>h?1+(t-h)*.9:1));m.position.x=x+(t<h?rand(-.03,.03):0);msU(m,'uDis',t>h?(t-h)/.6*1.25:0);});
    for(let i=0;i<8;i++)later(h*.25+i*.03,()=>{const s=mkF('fendente',pal,{rip:[3,1],vel:[-4,0],cal:1.45,int:1.25});if(!s)return;s.position.set(x+rand(-3.2,3.2),y+rand(.4,2.8),.4);s.rotation.z=rand(-.6,.6)+(i%2?Math.PI/2:0)-Math.PI/2;msVivi(s,.38,(s,k)=>{s.scale.set(.18,rand(1.9,2.1)*Math.min(1,k*6),1);msU(s,'uDis',k>.3?(k-.3)/.7*1.2:0);});});
    later(h,()=>{const s=mkF('fendente',pal,{rip:[3,1],vel:[-4,0],cal:1.5,int:1.3});if(s){s.position.set(x,y+1.2,.5);s.rotation.z=-Math.PI/2;msVivi(s,.6,(s,k)=>{s.scale.set(.35*(1-k*.6),6*Math.min(1,k*7),1);msU(s,'uDis',k>.35?(k-.35)/.65*1.2:0);});}msOnda(x,y+1.1,5.4,pal,.5,true,1);msCorona(x,y,2,pal,.6,1);});return true;},
  sup_ascesa:(x,y,f,h,pal)=>{for(const s of [-1,1]){const m=mkF('palmo',pal,{rip:[2,1.5],vel:[-1.6,.4],cal:1.25,int:1.15});if(!m)return false;m.position.set(x+s*.8,y+1.7,.1);msVivi(m,.75,(m,k)=>{const e=easeOutQuart(k);m.position.x=x+s*(.8+4.2*e);m.scale.set(s*(2+1.6*e),2+1.6*e,2);msU(m,'uDis',k>.35?(k-.35)/.65*1.25:0);});}
    supBotto(x,y,pal,1.15);return true;},
  sup_sostituzione:(x,y,f,h,pal)=>{const g=msGruppo(x,y+6.5,.2),a=mkS('shuriken','acciaio',{glow:.2,rim:.4}),b=mkF('shuriken',pal,{cal:.8,int:.6});if(!a||!b)return false;g.add(a);g.add(b);const D=h+.7;
    msVivi(g,D,(g,k,dt)=>{const t=k*D,u=Math.min(1,t/h);g.rotation.z-=dt*(t<h?34:20);g.position.y=y+1.3+(1-u*u)*6;g.scale.setScalar(4.4*Math.min(1,t/.1+.2));msU(b,'uDis',t>h+.2?(t-h-.2)/.5*1.25:0);msU(a,'uA',t>h+.3?Math.max(0,1-(t-h-.3)/.35):1);});
    msSigillo(x,y,h+.15,2.4,pal,1,'sig_enso');later(h,()=>supBotto(x,y,pal,1));return true;},
});
/* ---------- regole ---------- */
{const d=document.createElement('div');d.id='abilBuio';document.body.appendChild(d);}
function supBuio(col){const b=$('abilBuio');if(!b)return;b.style.setProperty('--c','#'+(col||0x7ff0e4).toString(16).padStart(6,'0'));b.classList.remove('on');void b.offsetWidth;b.classList.add('on');}
const supPal=()=>MS_PAL[G.cls.id]?G.cls.id:(G.cls.base&&MS_PAL[G.cls.base]?G.cls.base:'cavaliere');
function supColpo(id){const T=SUP[id];if(!T||P.dead)return;const L=G.bounds.left+.5,R=rightBound(P)-.5,f=P.face||1,y=P.y>.05&&P.onGround?P.y:0;
  let x=P.x;if(T.davanti){const e=nearest(1,P.x+f*3,7)[0];x=clamp(e?e.x:P.x+f*3.4*T.davanti,L,R);}
  if(T.vicino){const e=nearest(1,P.x,T.vicino)[0];if(e)x=clamp(e.x,L,R);}
  const pc=supPal(),visto=fxMossa('sup_'+id,x,y,f,T.h,pc);if(!visto)fxPillar(x,y,0,FX(),1.6,9,.6);
  // il gesto che chiama il colpo (clip s_f_ in 74b): cade nello stesso istante, e lo vedono anche gli altri giocatori
  {const C=ANK.set.get(G.cls.id);if(C&&C['s_f_'+id]){P.msN='f_'+id;P.msS=G.time;P.msC=((P.msC||0)+1)%1000;P.mossaDur=0;}}
  // durante la caduta l'eroe non subisce colpi: è il momento della mossa
  P.invul=Math.max(P.invul||0,T.h+.15);P.intero=G.time+T.h+.2;
  later(T.h,()=>{if(P.dead)return;const o=Object.assign({hs:.4,unblockable:true},T.o),m=T.mul*(o.k||1);delete o.k;shake(.8);G.camPunch=Math.max(G.camPunch||0,.8);G.hitstop=Math.max(G.hitstop,.11);sfx('boom');padRumble(.9);
    const n=aoe(x,y+1,T.r,m,o);if(T.cura&&n)heal(Math.round(S.maxHp*T.cura*Math.min(3,n)));});}
const _daSup=doAbility;doAbility=function(id){const T=SUP[id],r=_daSup.apply(this,arguments);if(!T)return r;if(!MP.ghost)supBuio(FX());if(T.suolo){P.supSuolo=id;return r;}later(T.t,()=>supColpo(id));
  if(id==='orso')later(7.85,()=>supColpo(id));return r;};
const _diSup=dragonImpact;dragonImpact=function(){const r=_diSup.apply(this,arguments),id=P.supSuolo;P.supSuolo=null;if(id){const a=G.inAbil,s=G.abSlot;G.inAbil=true;G.abSlot=3;try{supColpo(id);}finally{G.inAbil=a;G.abSlot=s;}}return r;};
/* ---------- quello che si legge ---------- */
{const D={bastione:'Pianti lo scudo e intorno a te si alzano tre torrioni di luce, che poi esplodono respingendo tutti.',terremoto:'Colpisci il suolo tre volte, poi dal cielo cade un\'ascia gigantesca.',pioggialance:'Una pioggia di lance di luce, e alla fine una lancia colossale si pianta davanti a te.',
  mille:'Salti da un nemico all\'altro, poi il corvo d\'ombra apre le ali e taglia tutto ciò che c\'è intorno.',fenice:'Diventi una fenice, attraversi i nemici ed esplodi in un\'onda di fuoco.',bufera:'Piovono schegge di ghiaccio, poi una montagna di ghiaccio sorge davanti a te e congela tutti.',
  tempestafulmini:'Otto fulmini cadono sui nemici e l\'ultimo, enorme, si abbatte dove sei tu.',orso:'Diventi un orso per otto secondi: apri e chiudi la trasformazione con una doppia artigliata devastante.',supernova:'Una stella collassa ed esplode intorno a te: spazza via tutta la stanza.',
  nube:'Una nube velenosa resta a terra e una falce gigante miete chi ci sta dentro, curandoti.',scudodivino:'Per quattro secondi sei invulnerabile, e una spada sacra cade dal cielo.',colpopreciso:'Una freccia gigante trapassa tutto e un\'aquila di luce piomba sul bersaglio.',
  vuoto:'Un fendente attraversa la stanza e la maschera dell\'Oni fa a pezzi chi resta.',ascesa:'Voli in alto col drago e piombi giù: due palmi giganti travolgono tutto ai lati.',sostituzione:'Lasci un tronco che esplode, attraversi i nemici e uno shuriken gigante cade dal cielo.'};
 for(const c of CLASSES)if(c.ability3&&D[c.ability3.id])c.ability3.desc=D[c.ability3.id];}
/* ---------- le mosse degli altri giocatori ---------- */
const mfxOn=()=>!MP.finta&&MP.live()&&G.scene==='tower'&&!MSR&&!(typeof SPEC!=='undefined'&&SPEC.on)&&G.state!=='menu';
const _fmSu0=fxMossa,_fmSup=function(tipo,x,y){const z=MSZ;if(!/^sup_/.test(tipo)&&supMio(x,y))MSZ=-1;try{return _fmSu0.apply(this,arguments);}finally{MSZ=z;}};
// La replica delle mosse dei compagni (ghostRun, 16) rifà suoni e proiettili: le forme arrivano già da 'mfx', al posto esatto, e lì non si ridisegnano
fxMossa=function(tipo,x,y,a,b,pc){if(MP.ghost&&mfxOn())return true;const r=_fmSup.apply(this,arguments);if(r&&mfxOn()&&!MP.ghost)try{MP.send({t:'mfx',pid:MP.myPid,f:G.floor,k:tipo,x:r2(x),y:r2(y),a:r2(+a||0),b:r2(+b||0),c:pc||''});}catch(e){}return r;};
const _mmSup=mpMsg;mpMsg=function(m,from){if(!m||m.t!=='mfx')return _mmSup.apply(this,arguments);const pid=MP.host?from:m.pid;if(MP.host){m.pid=pid;MP.bcast(m,pid);}
  if(pid===MP.myPid||G.scene!=='tower'||!G.pvp&&m.f!==G.floor||typeof m.k!=='string'||!Object.prototype.hasOwnProperty.call(MSF,m.k)||![m.x,m.y,m.a,m.b].every(Number.isFinite))return;const R=MP.players.get(pid);if(!R||(R.mfN=R.mfT===Math.floor(G.time)?(R.mfN||0)+1:0)>40)return;R.mfT=Math.floor(G.time);
  MSR=R;try{_fmSup(m.k,m.x,m.y,m.a,m.b,String(m.c||''));}finally{MSR=null;}if(/^sup_/.test(m.k)){supBuio((MS_PAL[m.c]||MS_PAL.cavaliere)[1]);shake(.3);}};
if(window.__T)Object.assign(window.__T,{SUP,supColpo});
