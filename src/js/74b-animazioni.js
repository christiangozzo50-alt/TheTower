/* =========================================================
   ANIMAZIONI A POSE CHIAVE
   Le pose sono scritte una per una in modelli/animazioni/<nome>.py, si guardano in Blender e si cuociono in eroi/anim_<nome>-N.bin.
   Qui si riproducono sullo scheletro del gioco:
   - la fase di ogni colpo segue i tempi veri (carica, colpo, ritorno): portata, danni e ritmo non cambiano
   - passando da un movimento all'altro si parte sempre da com'è il corpo in quell'istante: niente salti
   - nei colpi il piede d'appoggio resta dov'è mentre il corpo avanza
   Chi non ha ancora le sue pose, e i momenti speciali (morte, mosse, filmati), usano le animazioni di prima.
   #animazioni-prima nell'indirizzo le spegne; #mosse-prima spegne solo le mosse speciali.
   ========================================================= */
const ANK={on:SCI.on&&!/animazioni-prima/.test(location.hash),ver:1,set:new Map(),corso:new Map(),salta:false,mosse:!/mosse-prima/.test(location.hash)};
// file rifatti dopo la pubblicazione (il nome cambia perché il telefono tiene in memoria quello vecchio)
const ANK_V2=new Set(['cavaliere','berserker','lanciere','assassino','mago','criomante','tempesta','druido','astromante','negromante','paladino','arciere','samurai','monaco','filatrice','fuochista']);
// movimenti catturati da attori (modelli/animazioni/vere.py); #animazioni-disegnate riporta quelli di prima
const ANK_V4=/animazioni-disegnate/.test(location.hash)?new Set():new Set(['cavaliere','berserker','lanciere','assassino','mago','criomante','tempesta','druido','astromante','negromante','paladino','arciere','samurai','monaco']);
const ANK_NB=16,ANK_W=ANK_NB*4+3;
function ankCarica(n){if(!ANK.on||ANK.set.has(n))return Promise.resolve(ANK.set.get(n));let p=ANK.corso.get(n);if(p)return p;
  p=fetch('eroi/anim_'+n+'-'+(n.slice(0,2)==='p_'&&ANK_V4.size?2:ANK_V4.has(n)?4:ANK_V3.has(n)?3:ANK_V2.has(n)?2:ANK.ver)+'.bin').then(r=>{if(!r.ok)throw new Error(r.status);return r.arrayBuffer();}).then(gonfiaPresto).then(u=>{u=u.slice();const dv=new DataView(u.buffer),hl=dv.getUint32(0,true),H=JSON.parse(new TextDecoder().decode(u.subarray(4,4+hl))),D=new Int16Array(u.buffer,4+hl),C={};
    for(const h of H){const f=new Float32Array(h.f*ANK_W);for(let c=0;c<ANK_W;c++){let a=0;const k=c<ANK_NB*4?1/32767:1/8000;for(let i=0;i<h.f;i++){a=(a+D[h.o+c*h.f+i])<<16>>16;f[i*ANK_W+c]=a*k;}}
      C[h.n]={nome:h.n,n:h.f,ciclo:!!h.c,t:h.t,fasi:h.t.length,f};}
    ANK.set.set(n,C);return C;}).catch(e=>{setTimeout(()=>ANK.corso.delete(n),8000);console.warn('animazioni non scaricate',n,e&&e.message);});
  ANK.corso.set(n,p);return p;}
// chi ha anche il gesto del colpo finale (s_f_<mossa>)
const ANK_V3=new Set(['cavaliere','berserker','lanciere','assassino','criomante','tempesta','negromante','paladino','arciere','samurai']);
/* ---------- posa: 16 rotazioni + bacino ---------- */
const ankPosa=()=>new Float32Array(ANK_W);
function ankNorm(o,i){const l=1/(Math.hypot(o[i],o[i+1],o[i+2],o[i+3])||1);o[i]*=l;o[i+1]*=l;o[i+2]*=l;o[i+3]*=l;}
// u: fase (cicli 0..1, colpi 0..numero di fasi)
function ankLeggi(C,u,o){let x=C.ciclo?(((u%1)+1)%1)*C.n:clamp(u/C.fasi,0,1)*(C.n-1),i=Math.floor(x),k=x-i,j=i+1;if(C.ciclo){i%=C.n;j%=C.n;}else j=Math.min(C.n-1,j);const a=i*ANK_W,b=j*ANK_W,f=C.f;
  for(let q=0;q<ANK_NB*4;q+=4){const s=f[a+q]*f[b+q]+f[a+q+1]*f[b+q+1]+f[a+q+2]*f[b+q+2]+f[a+q+3]*f[b+q+3]<0?-k:k;for(let r=0;r<4;r++)o[q+r]=f[a+q+r]*(1-k)+f[b+q+r]*s;ankNorm(o,q);}
  for(let q=ANK_NB*4;q<ANK_W;q++)o[q]=f[a+q]*(1-k)+f[b+q]*k;return o;}
function ankMischia(o,p,k){if(k<=0)return o;for(let q=0;q<ANK_NB*4;q+=4){const s=o[q]*p[q]+o[q+1]*p[q+1]+o[q+2]*p[q+2]+o[q+3]*p[q+3]<0?-k:k;for(let r=0;r<4;r++)o[q+r]=o[q+r]*(1-k)+p[q+r]*s;ankNorm(o,q);}for(let q=ANK_NB*4;q<ANK_W;q++)o[q]+=(p[q]-o[q])*k;return o;}
const ankOssa=R=>R.ankO||(R.ankO=[R.pelvis,R.torso,R.chest,R.head,R.arms[0].sh,R.arms[0].el,R.arms[0].wr,R.arms[1].sh,R.arms[1].el,R.arms[1].wr,R.legs[0].hip,R.legs[0].knee,R.legs[0].foot,R.legs[1].hip,R.legs[1].knee,R.legs[1].foot]);
function ankCattura(R,o){const O=ankOssa(R);for(let i=0;i<ANK_NB;i++){const q=O[i].quaternion;o[i*4]=q.x;o[i*4+1]=q.y;o[i*4+2]=q.z;o[i*4+3]=q.w;}const p=R.pelvis.position;o[64]=p.x;o[65]=p.y-.95;o[66]=p.z;return o;}
const ankStato=R=>R.ank||(R.ank={S:[],p:null,k:'',ult:ankPosa(),off:ankPosa(),t:9,T:.1,ora:ankPosa(),tmp:ankPosa(),pi:[{},{}],v:0});
function ankRimetti(M,R){if(!M.S.length)return;scRimetti(M.S);R.pelvis.position.copy(M.p);if(M.wp!=null&&R.wpnF){R.wpnF.position.y=M.wp;M.wp=null;}}
/* Mostra la posa M.ora. chiave: quale movimento è; se cambia, la differenza con la posa di un attimo fa svanisce in T secondi. */
const akQ=scQ0(),akR=scQ0(),akI=scQ0();
function ankMostra(R,M,chiave,T,dt,opz){const O=ankOssa(R),o=M.ora;if(!M.p)M.p=scV();if(chiave!==M.k){if(M.v){for(let i=0;i<ANK_NB;i++){const q=i*4;akQ.set(o[q],o[q+1],o[q+2],o[q+3]).invert();akR.set(M.ult[q],M.ult[q+1],M.ult[q+2],M.ult[q+3]).multiply(akQ);if(akR.w<0)akR.set(-akR.x,-akR.y,-akR.z,-akR.w);M.off[q]=akR.x;M.off[q+1]=akR.y;M.off[q+2]=akR.z;M.off[q+3]=akR.w;}for(let q=64;q<67;q++)M.off[q]=M.ult[q]-o[q];M.t=0;M.T=T;}M.k=chiave;}
  M.t+=dt;const x=clamp(M.t/M.T,0,1),k=x>=1?0:1-x*x*(3-2*x);
  for(let i=0;i<ANK_NB;i++){const q=i*4;scSalva(M.S,O[i]);akQ.set(o[q],o[q+1],o[q+2],o[q+3]);if(k>0){akR.set(M.off[q],M.off[q+1],M.off[q+2],M.off[q+3]);akI.identity().slerp(akR,k);akQ.premultiply(akI);}O[i].quaternion.copy(akQ);}
  M.p.copy(R.pelvis.position);R.pelvis.position.set(o[64]+M.off[64]*k,.95+o[65]+M.off[65]*k,o[66]+M.off[66]*k);}
/* ---------- il piede d'appoggio non scivola ---------- */
const apA=scV(),apB=scV(),apC=scV(),apQ=scQ0(),apM=new THREE.Matrix4(),apK=[scQ0(),scQ0()];
// da fermi, un piede rimasto lontano dal suo posto ci torna con un passetto (uno alla volta)
function ankPiedi(R,M,dt,passi){R.root.updateMatrixWorld(true);apM.copy(R.pelvis.matrixWorld).invert();const mo=R.model;
  for(let i=0;i<2;i++){const l=R.legs[i],s=M.pi[i];apA.set(0,-.03,.135).applyMatrix4(l.foot.matrixWorld);const y=mo.worldToLocal(apB.copy(apA)).y,giu=y<.055,alt=M.pi[1-i];let su=0;
    if(giu&&!s.on){s.on=1;s.x=apA.x+(s.dx||0);}else if(!giu)s.on=0;let d=0;if(s.on){d=s.x-apA.x;if(Math.abs(d)>.42){s.on=0;}}
    
    if(passi&&s.on&&!s.pa&&!alt.pa&&Math.abs(d)>.045)s.pa={t:0,d,T:.13+Math.abs(d)*.18};
    if(s.pa){s.pa.t+=dt;const u=Math.min(1,s.pa.t/s.pa.T);d=s.pa.d*(1-u*u*(3-2*u));su=Math.sin(Math.PI*u)*Math.min(.11,.03+Math.abs(s.pa.d)*.22);s.x=apA.x+d;if(u>=1||!passi)s.pa=null;}
    else if(!s.on)d=(s.dx||0)*Math.pow(.0005,dt);s.dx=d;if(Math.abs(d)<.004)continue;
    apK[i].copy(R.pelvis.quaternion).multiply(l.hip.quaternion).multiply(l.knee.quaternion).multiply(l.foot.quaternion);l.foot.getWorldPosition(apB);apB.x+=d;apB.y+=su;apB.applyMatrix4(apM).sub(l.hip.position);
    catena2(l.hip,l.knee,apB,.48,.43,1,1);apQ.copy(R.pelvis.quaternion).multiply(l.hip.quaternion).multiply(l.knee.quaternion).invert();l.foot.quaternion.copy(apQ.multiply(apK[i]));}}
const ankLibera=M=>{for(const s of M.pi){s.on=0;s.dx=0;s.pa=null;}};
/* ---------- eroi: quale movimento, e a che punto ---------- */
const ANK_E={cavaliere:{arma:'spada'},berserker:{arma:'ascia'},lanciere:{arma:'lancia'},assassino:{arma:'pugnali'},mago:{arma:'bastone'},criomante:{arma:'bastone'},tempesta:{arma:'bastone'},druido:{arma:'bastone'},astromante:{arma:'bastone'},negromante:{arma:'falce'},paladino:{arma:'martello'},arciere:{arma:'arco'},samurai:{arma:'katana'},monaco:{arma:'pugni'},filatrice:{arma:'frusta'},fuochista:{arma:'pala'}};
// chi ha le clip delle sue mosse speciali (s_<mossa>, da modelli/animazioni/speciali.py) non torna più alle pose di prima
const ankMosseVive=C=>!!(ANK.mosse&&C&&G.cls.ability&&C['s_'+G.cls.ability.id]);
const ankSpeciale=C=>P.dead||P.rebirth||P.bearT>0||P.slowT>0&&!P.atk||!ankMosseVive(C)&&(P.spinT>0||P.dragon||P.chargeT>0||P.throwT>0||P.punchT>0||P.shieldT>0&&!P.atk&&G.cls.id==='cavaliere'||typeof msInPosa==='function'&&msInPosa());
/* Mosse speciali: il tempo è quello del gioco, quindi il gesto cade dove cade l'effetto (che non cambia).
   Chi corre o è in aria muove le gambe per conto suo e fa la mossa col busto; chi corre dopo il colpo non resta impalato: la coda va più svelta. */
const ANK_INTERE=new Set(['carica','fenice','iaido','turbine','tempestalame','drago','ascesa']),ankPreso=()=>P.chargeT>0||P.spinT>0||!!P.dragon;   // il corpo intero anche in aria, finché dura lo scatto, il giro o il balzo
const ANK_SUOI=new Set(['raffica','centopugni','mille','f_mille']);   // fanno partire colpi loro: il gesto è uno solo, della mossa
const ANK_SCUDO=new Set(['scudo','scudodivino']);
function ankMossa(C,M,dt){if(!ankMosseVive(C)){M.mos=null;return null;}
  if(P.msS!=null&&M.m0!==P.msS){const da=G.time-P.msS;M.m0=P.msS;const c=C['s_'+P.msN];if(c&&da>=0&&da<.6){M.mos={c,id:P.msN,h:P.hurtT||0,d:0,t:Math.max(0,da-dt),A:P.atk,n:(M.nm=(M.nm||0)+1)};M.coda=M.das=M.col=M.att=M.fr=null;}}
  let X=M.mos;const tiene=C.s_tiene&&P.shieldT>0;
  if(X){const t=X.c.t,h=t[0]+(t.length>2?t[1]:0),colpito=(P.hurtT||0)>X.h+.01;X.h=P.hurtT||0;
    if(P.dashT>0||colpito&&!ankPreso()&&!tiene||P.atk&&P.atk!==X.A&&!(ANK_SUOI.has(X.id)&&X.t<h))X=M.mos=null;
    else if(X.id==='drago'||X.id==='ascesa'){   // qui comanda il volo: sale, si rovescia, piomba; all'atterraggio riparte il tempo
      if(P.dragon==='up'){X.t=t[0]*clamp((21-P.vy)/19,0,.999);}else if(P.dragon){X.d+=dt;X.t=t[0]+t[1]*Math.min(.999,X.d/t[1]);}else if(!X.d)X=M.mos=null;else X.t=Math.max(X.t,t[0]+t[1])+dt;}
    else X.t+=dt*(X.t>h&&P.onGround&&Math.abs(P.vx)>2.5&&Math.abs(P.vx)>=(M.vs||0)-.05&&!ankPreso()?2.2:1);}
  if(X){let u=0,q=X.t;const t=X.c.t;while(u<t.length&&q>=t[u])q-=t[u++];X.u=u>=t.length?t.length:u+q/t[u];
    if(ANK_SCUDO.has(X.id)&&tiene&&X.u>=2)X=M.mos=null;else if(u>=t.length)X=M.mos=null;}
  if(X){M.ti=0;return X;}
  if(tiene&&!P.atk&&!(P.dashT>0)){M.ti=(M.ti||0)+dt;return {c:C.s_tiene,id:'tiene',u:M.ti/C.s_tiene.t[0]};}
  const sc=C.s_scudo||C.s_scudodivino;if(M.ti>0&&!tiene&&!P.atk&&!(P.dashT>0)&&sc){M.ti=0;return M.mos={c:sc,id:'posa',h:P.hurtT||0,d:0,t:sc.t[0]+sc.t[1],u:2,n:(M.nm=(M.nm||0)+1)};}
  M.ti=0;return null;}
const akS=scQ0(),akU=scQ0();
// o = gambe e bacino (corsa, aria); m = mossa intera. k: quanto le gambe vanno per conto loro
function ankBusto(o,m,k){for(let i=0;i<ANK_NB;i++){const q=i*4;if(i===1){   // il busto tiene la direzione che ha nella mossa, qualunque cosa faccia il bacino
      akQ.set(o[0],o[1],o[2],o[3]);akR.set(m[0],m[1],m[2],m[3]);akS.set(m[4],m[5],m[6],m[7]);akU.copy(akR).multiply(akS);akI.copy(akR).slerp(akQ,k).invert().multiply(akU);akI.slerp(akS,.22*k);
      M4[0]=akI.x;M4[1]=akI.y;M4[2]=akI.z;M4[3]=akI.w;}}
  const t=[M4[0],M4[1],M4[2],M4[3]];for(let q=4;q<40;q++)o[q]=m[q];for(let r=0;r<4;r++)o[4+r]=t[r];
  const g=(a,b)=>{for(let q=a;q<b;q+=4){akQ.set(m[q],m[q+1],m[q+2],m[q+3]);akR.set(o[q],o[q+1],o[q+2],o[q+3]);akQ.slerp(akR,k);o[q]=akQ.x;o[q+1]=akQ.y;o[q+2]=akQ.z;o[q+3]=akQ.w;}};g(0,4);g(40,64);
  for(let q=64;q<67;q++)o[q]=m[q]+(o[q]-m[q])*k;return o;}
const M4=[0,0,0,1],ankM=ankPosa();
function ankFase(C,A){const a=A.wind,b=a+A.act,t=A.t;return t<a?t/a:t<b?1+(t-a)/A.act:2+Math.min(1,(t-b)/Math.max(.001,A.rec));}
const ankT=ankPosa();
function ankEroe(dt){const R=hero;if(!R)return;const M=ankStato(R),st=G.state;M.S.length=0;
  const E=ANK.on&&R.vero&&R.legs&&G.cls&&ANK_E[G.cls.id],C=E&&G.weapon&&G.weapon.type===E.arma?ANK.set.get(G.cls.id):null;if(E&&!C&&G.cls)ankCarica(G.cls.id);
  if(!C||P.punchT>0&&!ankMosseVive(C)||!(st==='play'||st==='cellar'||st==='spec')||ankSpeciale(C)){M.mos=null;if(M.v){   // si torna alle animazioni di prima: anche qui senza salto
      ankCattura(R,M.ora);if(M.k!=='prima'||M.t<M.T){ankMostra(R,M,'prima',.12,dt);ankCattura(R,M.ult);}else{M.v=0;}}ankLibera(M);M.coda=null;return;}
  if(!M.v){ankCattura(R,M.ult);M.k='prima';M.v=1;}
  const an=anOf(R),A=P.atk,sp=Math.abs(P.vx),terra=P.onGround,o=M.ora;let k='',T=.12,fermi=0;
  const X=ankMossa(C,M,dt),AX=A&&X&&(X.A===A||ANK_SUOI.has(X.id));   // la mossa vince sul colpo che c'era già
  if(M.g!==terra){if(terra&&!P.dead&&(M.vy||0)<-9)M.att={t:0,K:clamp((-M.vy-7)/13,.25,1)};M.g=terra;}M.vy=P.vy;if(!terra)M.att=null;
  if(P.hurtT>0&&!(M.hp>0))M.col={t:0,c:P.hitBack?C.colpitodietro:C.colpito};M.hp=P.hurtT;
  if(P.dashT>0){if(!M.das||!M.das.v)M.das={v:1,t:0,c:terra?C.scatto:C.scattoaria,id:(M.nd=(M.nd||0)+1)};}else if(M.das&&M.das.v){M.das.v=0;M.das.t=0;}
  {const v=M.vs||0;if(terra&&!A&&!(P.dashT>0)&&v>3.5&&sp<v-.3&&M.dv>.3&&!M.fr)M.fr={t:0};else if(M.fr&&sp>v+.05)M.fr=null;M.dv=v-sp;M.vs=sp;}
  if(A&&!AX){const nl=A.mv==='nl',c=C[nl?'nl'+((A.noHit?0:P.combo||0)%3+1):A.mv]||C.nl1;if(M.A!==A){M.A=A;M.na=(M.na||0)+1;}ankLeggi(c,ankFase(c,A),o);k='a'+M.na;T=Math.max(.05,A.wind*1.05);M.coda={c,t:0,aria:!terra};M.das=M.fr=M.col=M.att=null;fermi=terra&&A.mv!=='na'?1:0;}
  else if(X&&(ankPreso()&&ANK_INTERE.has(X.id)||terra&&M.dv>.05&&ANK_INTERE.has(X.id)||terra&&sp<=.6||!terra&&ANK_INTERE.has(X.id))){ankLeggi(X.c,X.u,o);k=X.n?'m'+X.n:'tiene';T=X.n?clamp(X.c.t[0]*.8,.05,.10):.16;fermi=terra&&!ankPreso()?1:0;}
  else if(P.dashT>0&&M.das){ankLeggi(M.das.c,clamp(1-P.dashT/DASH_T,0,1),o);k='d'+M.das.id;T=.045;M.coda=M.col=M.att=M.fr=null;}
  else if(M.col&&M.col.t<M.col.c.t[0]&&!(terra&&sp>5&&M.col.t>.18)){M.col.t+=dt;ankLeggi(M.col.c,M.col.t/M.col.c.t[0],o);k='c';T=.04;M.coda=M.das=null;fermi=terra?1:0;}
  else if(P.flipT>0){ankLeggi(C.capriola,0,o);k='flip';T=.09;M.coda=M.das=null;}
  else if(!terra){M.col=null;const j=S.jump||16,u=P.vy>0?2-2*Math.min(1,P.vy/j):2+Math.min(2,-P.vy/11),lp=clamp((sp-3)/4,0,1);
    if(M.coda&&M.coda.aria&&M.coda.t<M.coda.c.t[3]){M.coda.t+=dt;ankLeggi(M.coda.c,3+M.coda.t/M.coda.c.t[3],o);k='a'+M.na;}
    else if(M.das&&M.das.t<M.das.c.t[1]){M.das.t+=dt;ankLeggi(M.das.c,1+M.das.t/M.das.c.t[1],o);k='d'+M.das.id;}
    else{ankLeggi(C.aria,u,o);if(lp>0)ankMischia(o,ankLeggi(C.balzo,u,ankT),lp);k='aria';T=.10;M.coda=M.das=null;}}
  else if(P.skidT>0&&sp>.6){ankLeggi(C.sbanda,.5,o);k='sb';T=.05;M.coda=M.das=null;fermi=0;}
  else if(M.fr&&sp>.6&&M.fr.t<.40){M.fr.t+=dt;ankLeggi(C.frenata,M.fr.t/.40,o);k='fr';T=.08;M.coda=M.das=null;}
  else if(sp>.6){const c=clamp((sp-2.2)/3.2,0,1);ankLeggi(c<1?C.camminata:C.corsa,an.cyc,o);if(c>0&&c<1)ankMischia(o,ankLeggi(C.corsa,an.cyc,ankT),c);k='corsa';T=M.k[0]==='d'?.14:.11;M.coda=M.das=M.col=M.fr=null;
    // accelerando ci si butta avanti
    akQ.setFromAxisAngle(apC.set(1,0,0),clamp(an.acc/45,-.25,.30)*.6);akR.set(o[4],o[5],o[6],o[7]).premultiply(akQ);o[4]=akR.x;o[5]=akR.y;o[6]=akR.z;o[7]=akR.w;
    if(M.att){M.att.t+=dt;const q=1-M.att.t/.16;if(q>0)o[65]-=.13*M.att.K*Math.sin(Math.PI*Math.min(1,q));else M.att=null;}}
  else{const c=an.calm||0;M.i=(M.i||0)+dt;ankLeggi(C.guardia,M.i/C.guardia.t[0],o);if(c>.001)ankMischia(o,ankLeggi(C.riposo,M.i/C.riposo.t[0],ankT),c);k='fermo';T=.20;fermi=1;
    if(M.coda&&!M.coda.aria&&M.coda.t<M.coda.c.t[3]){M.coda.t+=dt;ankLeggi(M.coda.c,3+M.coda.t/M.coda.c.t[3],o);k='a'+M.na;}
    else if(M.att&&M.att.t<.34){M.coda=null;M.att.t+=dt;ankMischia(o,ankLeggi(C.atterra,M.att.t/.34,ankT),M.att.K);k='att';T=.05;}
    else if(M.das&&M.das.t<M.das.c.t[1]){M.das.t+=dt;ankLeggi(M.das.c,1+M.das.t/M.das.c.t[1],o);k='d'+M.das.id;}
    else if(M.fr&&M.fr.t<.40){M.fr.t+=dt;ankLeggi(C.frenata,M.fr.t/.40,o);k='fr';T=.08;}
    else M.coda=M.das=M.att=M.fr=null;}
  if(X)M.att=null;
  // in corsa o in aria: gambe loro, busto della mossa. Il passaggio fra corpo intero e solo busto è graduale
  if(X){const via=k[0]!=='m'&&k!=='tiene';if(via){ankLeggi(X.c,X.u,ankM);const q=terra?clamp((sp-.6)/2.4,0,1):1;ankBusto(o,ankM,q);k=(X.n?'m'+X.n:'tiene')+(terra?'c':'v');T=X.n?clamp(X.c.t[0]*.8,.07,.10):.16;}}
  M.wp=R.wpnF?R.wpnF.position.y:null;ankMostra(R,M,k,T,dt);if(R.wpnF)R.wpnF.position.y=0;if(A)R.root.position.x=P.x;
  // la testa cerca il nemico più vicino
  {const e=st==='play'?vvNear(P.x,P.y,9):null;let hp=0;if(e&&(e.x-P.x)*P.face>-1)hp=clamp(Math.atan2(P.y+1.5-(e.y+e.h*.75),Math.max(1.2,Math.abs(e.x-P.x))),-.5,.35)*.7;M.hx=(M.hx||0)+(hp-(M.hx||0))*Math.min(1,dt*7);akQ.setFromAxisAngle(apC.set(1,0,0),M.hx);R.head.quaternion.multiply(akQ);}
  if(A&&terra&&M.sc!==A&&A.t>=A.wind&&A.t<A.wind+A.act*1.3&&R.tipF){R.tipF.getWorldPosition(apC);const f=floorUnder(apC.x);if(apC.y<f+.16){M.sc=A;burst(apC.x,f+.05,0xffe2b0,7,4,1.5,.3);burst(apC.x,f+.05,0xb9ad98,6,2.5,.8);}}
  if(fermi)ankPiedi(R,M,dt,!A&&!X&&(k==='fermo'||M.coda&&M.coda.t>.06));else ankLibera(M);
  ankCattura(R,M.ult);if(M.t<M.T||M.hx){const h=12;akQ.setFromAxisAngle(apC.set(1,0,0),-M.hx);akR.copy(R.head.quaternion).multiply(akQ);M.ult[h]=akR.x;M.ult[h+1]=akR.y;M.ult[h+2]=akR.z;M.ult[h+3]=akR.w;}}
// la scia dell'arma si disegna dopo, sulla posa giusta
const _rbAk=ribbonUpd;ribbonUpd=function(R){if(ANK.salta)return;return _rbAk(R);};
const ankPrima=()=>{const R=hero;if(R&&R.ank)ankRimetti(R.ank,R);};
const _uhAk=updHeroVisual;
updHeroVisual=function(dt){if(!ANK.on)return _uhAk(dt);ankPrima();{const R=hero,M=R&&R.ank;if(M&&M.v&&P.atk)anOf(R).floorHitAtk=P.atk;}ANK.salta=true;try{_uhAk(dt);}finally{ANK.salta=false;}ankEroe(dt);if(hero&&AV2()&&G.state!=='cine')_rbAk(hero);};
const _evAk=eroeVivo;eroeVivo=function(dt){if(!ANK.on)return _evAk(dt);ankPrima();_evAk(dt);ankEroe(dt);};
const _saAk=startAttack;startAttack=function(){const R=hero,M=R&&R.ank;if(!M||!M.S.length)return _saAk.apply(this,arguments);
  const L=M.S,N=[];for(let i=0;i<L.length;i+=5){const o=L[i],r=o.rotation;N.push([o,r.x,r.y,r.z,r.order]);r.set(L[i+1],L[i+2],L[i+3],L[i+4]);}try{return _saAk.apply(this,arguments);}finally{for(const [o,x,y,z,k] of N)o.rotation.set(x,y,z,k);
  const A=P.atk;if(A&&M.v&&A.mv==='nl'&&WTYPES[G.weapon.type].anim&&(ANIM[WTYPES[G.weapon.type].anim]||{}).alt==='hand')A.hand=!A.noHit&&(P.combo||0)%3===1?'B':'F';}};   // la scia segue la mano che colpisce davvero
/* ---------- nemici e guardiani ----------
   Ognuno ha i suoi movimenti; la fase segue gli stessi tempi con cui il gioco decide il colpo (e.state, e.t). */
// nemici: stato -> [movimento, fase, durata] · poi: come finisce il gesto dopo il lancio
const ANK_N={
  guard:{wind:['stoccata',0,.5],strike:['stoccata',1,.28],rest:['stoccata',2,.6]},
  archer:{wind:['tiro',0,.7],rest:['tiro',1,.6]},
  mage:{wind:['lancio',0,.65],poi:1},
  shaman:{wind:e=>e.mode==='summon'?['evoca',0,.8]:['lancio',0,.8],poi:1},
  knight:{wind:['fendente',0,.6],strike:['fendente',1,.3],rest:['fendente',2,.8]},
  brute:{wind:['schianto',0,.9],slam:['schianto',1,.9]},
  shade:{fade:['sparisce',0,.45],wind:['lame',0,.38],strike:['lame',1,.24],rest:['lame',2,.7]},
  minotaur:{wind:e=>e.mode==='charge'?['caricavvio',0,.85]:['fendente',0,.7],strike:['fendente',1,.3],rest:(e,M)=>M.prec==='charge'?['urto',0,.9]:['fendente',2,.9],charge:'carica'}};
// guardiani: ogni carica ha il suo gesto; il primo che il guardiano possiede
const ANK_G={swipeWind:['fendente','schianto'],comboWind:['fendente','schianto'],slamWind:['schianto','fendente'],leapWind:['salto','evoca'],hopWind:['salto','evoca'],dashWind:['puntata','caricavvio','schianto'],chargeWind:['caricavvio','puntata','schianto'],raiseWind:['evoca'],ringWind:['evoca']},ANK_LAN=['lancio','ossa'];
const ANK_GN=new Set(['skelKing','bknight','shadeLord','ogreKing','minoKing','archmage']);
for(const f of [()=>{const o=bSkel;bSkel=function(e,dt,dir,d,r,sp){e.ankV=sp;return o.apply(this,arguments);};},()=>{const o=bKnight;bKnight=function(e,dt,dir,d,r,sp){e.ankV=sp;return o.apply(this,arguments);};},()=>{const o=bMage;bMage=function(e,dt,dir,d,r,sp){e.ankV=sp;return o.apply(this,arguments);};}])f();
const ankTrova=(C,L)=>{for(const n of L)if(C[n])return n;return null;};
// ritorna [movimento, fase, velocita' della sfumatura] oppure null se in quel momento si sta fermi o si cammina
function ankGuardiano(e,C,M){const st=M.st,t=M.tt,sp=e.ankV||1,kit=e.def&&BOSS_KITS[e.def.floor];
  if(/Wind$/.test(st)){const n=M.cl=ankTrova(C,ANK_G[st]||ANK_LAN)||ankTrova(C,ANK_LAN);if(!n)return null;M.uw=e.act&&!(e.warn>0)?Math.min(1,Math.max(.9,M.uw||0)):Math.min(1,(e.warn||0)*(kit?1:sp));return [n,M.uw,.14];}
  if(st==='swipe'){M.cl='fendente';return C.fendente?['fendente',1+Math.min(1,t/.30),.05]:null;}
  if(st==='combo'){const alt=(e.n||0)%2===1&&C.rovescio;M.cl=alt?'rovescio':'fendente';return C[M.cl]?[M.cl,(alt?0:1)+Math.min(1,t/(.24/sp)),.06]:null;}
  if(st==='dash'||st==='charge'){if(C.carica&&(st==='charge'||!C.puntata)){M.cl='urto';return ['carica',t/C.carica.t[0],.10];}M.cl='puntata';return C.puntata?['puntata',1+Math.min(.98,t/.5),.06]:null;}
  if(/^(leap|hop|slamAir)$/.test(st)&&C.salto){M.cl='salto';const v=e.vy||0;return ['salto',e.onGround&&t>.1?2:1+clamp(.5-v/40,.02,.98),.08];}
  if((st==='rest'||st==='recover')&&M.cl&&C[M.cl]){const c=C[M.cl],r=Math.max(.35,e.rec||.8),pr=M.prec;let u;
    if(M.cl==='urto')u=Math.min(1,t/r);else if(M.cl==='rovescio')u=1+Math.min(1,t/r);else if(c.fasi===2)u=1+Math.min(1,t/r);
    else if(/Wind$/.test(pr))u=t<.3?1+t/.3:2+Math.min(1,(t-.3)/Math.max(.2,r-.3));else u=2+Math.min(1,t/r);return [M.cl,u,.07];}
  if(st==='move')M.cl=null;return null;}
function ankNemico(e,dt){if(T2.on&&MOS.on)return;const p=e.parts,R=p&&p.rig;if(!R||!R.arms||!R.ossa||!R.legs||!R.legs[0].foot)return;const boss=e.type==='boss',n=boss?e.arch:e.type,E=ANK_N[n];if(!(boss?ANK_GN.has(n):E)||e.pvp!=null||typeof isThief==='function'&&isThief(e))return;const C=ANK.set.get(n);if(!C)return void ankCarica(n);
  const M=ankStato(R);M.S.length=0;if(M.e!==e){M.e=e;M.v=0;M.k='';M.prec=M.st='';M.cl=null;M.col=null;ankLibera(M);M.i=Math.random()*3;M.tt=0;}
  if(e.dead||e.spawnT>0||G.bi||e.enW>0||G.state==='cine'||Math.abs(e.x-P.x)>18){M.v=0;return;}
  if(!M.v){ankCattura(R,M.ult);M.k='prima';M.v=1;}
  const o=M.ora,st=e.state||'',sp=Math.abs(e.vx||0),sc=(p.rigScale||1)*(e.sc||1);let k='',T=.12,fermi=1,q=null;
  if(st!==M.st){M.prec=M.st;M.st=st;M.tt=0;if(/ind$|^fade$/.test(st))M.kn=(M.kn||0)+1;}else M.tt+=dt;if(e.t!==M.pt&&e.t>=0)M.tt=e.t;M.pt=e.t;      // in co-op il tempo può non arrivare: allora si conta da soli
  const vola=!!e.fly;
  if(!boss&&e.flash>0&&!(M.fl>0))M.col={t:0,c:e.lastDir===e.face?C.colpitodietro:C.colpito,n:M.nc=(M.nc||0)+1};M.fl=e.flash;
  if(boss)q=ankGuardiano(e,C,M);else{let f=E[st];if(typeof f==='function')f=f(e,M);if(typeof f==='string')q=[f,M.tt/C[f].t[0],.10];else if(f){q=[f[0],f[1]+Math.min(1,M.tt/f[2]),f[1]===0?.14:.05];M.cl=f[0];}
    else if(E.poi&&e.castT>0&&M.cl&&C[M.cl])q=[M.cl,1+(1-e.castT/.3)*.62,.05];}
  if(!boss&&!vola&&e.onGround===false&&(e.hitstun>0||e.kbT>0||e.vy>1)){M.i+=dt;ankLeggi(C.aria,M.i/C.aria.t[0],o);k='aria';T=.09;fermi=0;M.col=null;}
  else if(e.stunT>0||e.brk>0){M.i+=dt;ankLeggi(C.stordito,M.i/C.stordito.t[0],o);k='st';T=.14;M.col=null;}
  else if(M.col&&M.col.t<.36&&!q){M.col.t+=dt;ankLeggi(M.col.c,M.col.t/.36,o);k='c'+M.col.n;T=.05;}
  else if(q){ankLeggi(C[q[0]],q[1],o);k=q[0]+(C[q[0]].ciclo?'':M.kn||0);T=q[2];M.col=null;if(C[q[0]].ciclo||q[0]==='salto'&&!e.onGround||q[0]==='puntata'&&sp>5)fermi=0;}
  else if(sp>.45&&e.onGround!==false&&!vola){const g=passoDi(sp/sc);if(!(e.passoT===G.time))e.cyc=((e.cyc||0)+dt*sp/(g.len*sc))%1;
    ankLeggi(C.passo,Math.sign(e.vx)===-e.face?1-(e.cyc||0):e.cyc||0,o);k='passo';T=.16;fermi=0;const m=clamp(sp/sc/.9,0,1);if(m<1){M.i+=dt;ankMischia(o,ankLeggi(C.guardia,M.i/C.guardia.t[0],ankT),1-m);}}      // chi arretra cammina all'indietro
  else{M.i+=dt;ankLeggi(C.guardia,M.i/C.guardia.t[0],o);k='fermo';T=.22;}
  ankMostra(R,M,k,T,dt);
  if(boss&&e.flash>0){akQ.setFromAxisAngle(apC.set(1,0,0),(e.lastDir===e.face?1:-1)*.10);R.chest.quaternion.multiply(akQ);R.head.quaternion.multiply(akQ);}
  if(fermi&&!vola)ankPiedi(R,M,dt,k==='fermo');else ankLibera(M);ankCattura(R,M.ult);}
// il mantello pende dalle spalle: segue la schiena, poi ricade; in corsa resta indietro ma non si alza mai dritto
function ankMantello(e,R,dt){const G_=e.parts.segs,cp=e.parts.cape;if(!G_||!cp||!(dt>0))return;const M=R.ank,v=Math.abs(e.vx||0);apQ.copy(R.pelvis.quaternion).multiply(R.torso.quaternion).multiply(R.chest.quaternion);apC.set(0,1,0).applyQuaternion(apQ);const fi=Math.atan2(apC.z,apC.y),w=.10+Math.min(.85,v*.085),t=G.time,a=Math.max(-.02,w-fi),r=clamp(w-fi-a,-1.1,0),D=[a,r*.55,r*.45],c=M.cp||(M.cp=[[.1,0],[0,0],[0,0]]);
  cp.rotation.x=0;for(let i=0;i<3;i++){const g=D[i]+Math.sin(t*(2+Math.min(5,v))-i*.9)*(.03+Math.min(.05,v*.008)),f=[13,11,9][i],o=c[i],h=Math.min(.03,dt);o[1]=(o[1]+(g-o[0])*f*f*h)/(1+1.5*f*h);o[0]+=o[1]*h;G_[i].rotation.x=o[0];}}
const _seAk=syncEnemy;
syncEnemy=function(e,dt){if(!ANK.on)return _seAk.apply(this,arguments);const R=e.parts&&e.parts.rig;if(R&&R.ank)ankRimetti(R.ank,R);const r=_seAk.apply(this,arguments);ankNemico(e,dt||0);if(R&&R.ank&&R.ank.v)ankMantello(e,R,dt);return r;};
if(ANK.on){setTimeout(()=>{if(G.cls&&ANK_E[G.cls.id])ankCarica(G.cls.id);for(const k of ['guard','archer','knight','mage'])ankCarica(k);},600);
  setTimeout(async()=>{for(const k of [...Object.keys(ANK_N),...ANK_GN])await ankCarica(k);for(const k in ANK_E){let ok=true;try{const c=CLASSES.find(c=>c.id===k);ok=c&&isUnlocked(c);}catch(e){}if(ok)await ankCarica(k);}},6000);}   // piccoli (20-60 KB l'uno), con calma
