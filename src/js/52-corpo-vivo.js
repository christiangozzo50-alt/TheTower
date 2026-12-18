/* =========================================================
   CORPO VIVO: le pose muovevano tutto di profilo, come una figurina. Qui si aggiunge quello che mancava:
   - il bacino ruota e bascula a ogni passo, il petto ruota al contrario
   - nei colpi parte prima l'anca, poi il busto, poi il braccio, e la lama passa in diagonale
   - le armi lunghe si tengono davvero con due mani
   - braccia staccate dal corpo, piedi larghi in guardia, testa che segue il nemico
   - atterraggi con rimbalzo, nemici che camminano e cadono con il peso giusto
   Sono tutte aggiunte sopra la posa: si tolgono all'inizio del fotogramma dopo, quindi tempi e portata dei colpi non cambiano.
   ========================================================= */
const VIVO={on:!/corpo-fisso/.test(location.hash)};
const vvAdd=(L,o,ax,v)=>{if(!o||!v)return;o.rotation[ax]+=v;L.push(o,ax,v);};
const vvOff=L=>{for(let i=0;i<L.length;i+=3)L[i].rotation[L[i+1]]-=L[i+2];L.length=0;};
// molla: segue il bersaglio con un po' di ritardo e di rimbalzo
function vvS(S,k,tg,dt,f,z){let o=S[k];if(!o)o=S[k]=[tg,0];const w=f*6.283,n=Math.min(4,Math.ceil(dt/.01)),h=dt/n;for(let i=0;i<n;i++){o[1]+=((tg-o[0])*w*w-2*z*w*o[1])*h;o[0]+=o[1]*h;}if(!isFinite(o[0])){o[0]=tg;o[1]=0;}return o[0];}
const vvNear=(x,y,r)=>{let b=null,d=r;for(const e of G.enemies||[]){if(e.dead||e.spawnT>0||e.vanish)continue;const q=Math.abs(e.x-x)+Math.abs(e.y-y)*.6;if(q<d){d=q;b=e;}}return b;};

const _uhV=updHeroVisual;
updHeroVisual=function(dt){const R0=hero;if(R0&&R0.vv){vvOff(R0.vv.L);if(R0.vv.py){R0.pelvis.position.y-=R0.vv.py;R0.vv.py=0;}if(R0.vv.px){R0.pelvis.position.x-=R0.vv.px;R0.vv.px=0;}}
  _uhV(dt);const R=hero;if(!VIVO.on||!R||!R.legs||!R.chest||!(dt>0)||G.state==='cine'&&!P.atk&&!(Math.abs(P.vx)>.5)||P.dead||P.rebirth||!AV2())return;
  const V=R.vv||(R.vv={L:[],S:{},py:0,px:0}),L=V.L,S_v=V.S,an=anOf(R),st=G.state,show=st==='select'||st==='wardrobe',A=P.atk,sp=Math.abs(P.vx),run=P.onGround&&sp>.6&&!show,amp=run?Math.min(1,sp/6.5):0,ty=G.weapon&&G.weapon.type,two=!!TWO_H[ty]&&!R.shield,calm=an.calm||0,tm=G.time;
  let hy=0,hr=0,cy=0,cx=0,aF=-.14,aB=.15,spl=0,hd=0,px=0,ty2=0;      // anca (giro, bascula), petto (giro, piega), braccia, piedi larghi, sguardo, peso di lato
  const lF=R.legs[0].hip.rotation.x,lB=R.legs[1].hip.rotation.x;
  if(run){const d=clamp((lB-lF)/1.6,-1,1);hy=d*.26*amp;cy=-d*.34*amp;const ph=6.283*(an.cyc||0);hr=Math.sin(ph)*.075*amp;px=Math.sin(ph)*.022*amp;aF=-.16-.05*amp;aB=.18+.05*amp;cx=.06*amp;}
  else if(P.onGround){const g=show?0:1-calm;spl=.10*g+.04;aF=-.14-.10*g;aB=.16+.10*g;hy=-.30*g;cy=.20*g;px=Math.sin(tm*1.35)*.016*(1-g*.4);hr=Math.sin(tm*1.35)*.02;cx=Math.sin(tm*(1.5+.9*g))*.022;hd=.10*g;}
  else if(!show){const up=clamp(P.vy/12,-1,1);spl=.05;aF=-.30-.22*(1-Math.abs(up));aB=.42+.35*(1-Math.abs(up))+Math.max(0,-up)*.25;cx=up*.08;hy=.14;cy=-.16;hr=.05*up;}
  if(show){aF=-.46;aB=.24;hy=-.10;cy=.06;}      // in vetrina l'arma sta di lato, non davanti al corpo
  if(P.dashT>0){aF=-.45;aB=.7;hr=.10;hy=.30;cy=-.2;}
  if(an.landT>0&&P.onGround){const k=an.landK||.3;spl+=.12*k;aB+=.35*k;aF-=.2*k;}
  // sguardo: la testa cerca il nemico più vicino davanti
  if(st==='play'&&!A){const e=vvNear(P.x,P.y,9);let lk=0,hp=0;if(e){const dx=(e.x-P.x)*P.face;if(dx>-1.5){hp=clamp(Math.atan2(P.y+1.5-(e.y+e.h*.75),Math.max(1.2,Math.abs(dx))),-.5,.4);lk=1;}}ty2=hp*lk*.8;}
  // due mani sull'impugnatura: le spalle si chiudono finché le mani si toccano
  if(two){const w=Math.min(1,an.th||0);aF=lerp(aF,.26,w);aB=lerp(aB,-.40,w);}
  let f=3.2,z=.72;
  if(A){const w=A.wind,ac=A.act,t=A.t,An=ANIM[A.anim]||{},rv=A.rev?-1:1,side=A.hand==='B'?-1:1,pw=(A.fin?1.3:1)*(ATK_AMP[WTYPES[ty].anim]||1);f=9;z=.85;
    const c=t<w?0:t<w+ac?1:2,k=c===0?easeOutCubic(clamp(t/w,0,1)):c===1?clamp((t-w)/ac,0,1):1-easeInOutCubic(clamp((t-w-ac)/Math.max(.01,A.rec),0,1));
    // l'anca è in anticipo sul busto: a metà fendente ha già finito
    const hipS=c===0?-.40*k:c===1?lerp(-.40,.26,easeOutQuart(Math.min(1,k*1.7))):.26*k,chS=c===0?-.30*k:c===1?lerp(-.30,.16,easeOutCubic(k)):.16*k;
    const arc=An.kind==='arc';if(A.mv!=='na'&&A.mv!=='da'){hy=hipS*rv*side*pw*(arc?1:.8);cy=chS*rv*side*pw*(arc?1:.7);}
    hr=(c===0?.06*k:c===1?lerp(.06,-.08,k):-.08*k)*side;px=(c===0?.03*k:c===1?lerp(.03,-.035,k):-.035*k)*side;cx=c===0?-.07*k:c===1?lerp(-.07,.10,k):.10*k;spl=.10;
    // lama in diagonale: parte larga, attraversa il corpo
    if(arc&&A.mv!=='na'&&A.mv!=='da'){const open=two?-.10:-.52,close=two?.42:.30,q=c===0?lerp(aF,open*rv+(rv<0?.05:0),k):c===1?lerp(open*rv,close*rv,easeInOutCubic(k)):lerp(aF,close*rv,k);if(A.hand==='B')aB=-q;else aF=q;if(two)aB=lerp(aB,-.40+(q-.26)*.8,.9);}
    else if(!two){const q=c===0?-.30*k:c===1?lerp(-.30,.10,k):.10*k;if(A.hand==='B')aB=.14-q;else aF=-.10+q;}
    if(!two&&A.hand!=='B'&&!R.shield)aB=c===0?.35*k+.15:c===1?lerp(.5,.75,k):lerp(.15,.75,k);hd=-.10;}
  if(R.shield&&!A)aB=Math.min(aB,.20);
  if(P.hurtT>0){const e=clamp(P.hurtT/.25,0,1);hy+=(P.hitBack?.3:-.3)*e;aB+=.5*e;aF-=.35*e;cx-=.12*e;f=8;}
  if(P.spinT>0||P.flipT>0||P.dragon){hy=cy=hr=0;}
  hy=vvS(S_v,'hy',hy,dt,f,z);cy=vvS(S_v,'cy',cy,dt,f*.82,z);hr=vvS(S_v,'hr',hr,dt,f,.8);cx=vvS(S_v,'cx',cx,dt,f*.8,.7);aF=vvS(S_v,'aF',aF,dt,A?13:4.5,A?.95:.62);aB=vvS(S_v,'aB',aB,dt,A?8:4,.6);spl=vvS(S_v,'sp',spl,dt,5,.9);px=vvS(S_v,'px',px,dt,5,.9);const hp=vvS(S_v,'hp',ty2,dt,3,.9),hh=vvS(S_v,'hh',hd,dt,3,.9);
  vvAdd(L,R.pelvis,'y',hy);vvAdd(L,R.pelvis,'z',hr);vvAdd(L,R.torso,'y',cy-hy*.55);vvAdd(L,R.torso,'z',-hr*1.25);vvAdd(L,R.chest,'x',cx);vvAdd(L,R.chest,'y',cy*.35);
  vvAdd(L,R.head,'y',-(hy*.45+cy*1.35)*.85+hh);vvAdd(L,R.head,'x',hp-cx*.7);vvAdd(L,R.head,'z',hr*.4);
  for(const [i,l] of R.legs.entries()){const s=i?1:-1;vvAdd(L,l.hip,'z',s*spl-hr);vvAdd(L,l.hip,'y',-hy*(run?.35:.72));if(l.foot)vvAdd(L,l.foot,'z',-s*spl*.9);}
  vvAdd(L,R.arms[0].sh,'z',aF);vvAdd(L,R.arms[1].sh,'z',aB);
  // il busto ruota ma la lama resta di piatto verso chi guarda: la spalla compensa il giro (altrimenti asce e lame spariscono di taglio)
  {const k=vvS(S_v,'cn',A?.85:two?.5:0,dt,7,1),yw=-(R.pelvis.rotation.y+R.torso.rotation.y+R.chest.rotation.y)*clamp(k,0,1);for(const i of [0,1])if(i===0||two||(A&&A.hand==='B')){const s=R.arms[i].sh;if(s.rotation.order!=='YXZ')s.rotation.order='YXZ';vvAdd(L,s,'y',yw);}}
  // gomiti che si aprono un po' in guardia, e polso libero che segue
  if(!two&&!A){vvAdd(L,R.arms[1].el,'z',-aB*.45);vvAdd(L,R.arms[0].el,'z',-aF*.35);}
  if(show){const s=R.arms[0].sh;s.rotation.order='YXZ';vvAdd(L,s,'y',-.75);}
  // affondi: l'arma non scivola più fuori dalla mano, è il corpo che si allunga in avanti
  if(A&&R.wpnF&&R.wpnF.position.y<-.14){const o=-.14-R.wpnF.position.y;R.wpnF.position.y=-.14;R.root.position.x+=P.face*o*.75;vvAdd(L,R.torso,'x',o*.35);vvAdd(L,R.head,'x',-o*.3);}
  // rimbalzo del bacino: botta quando si tocca terra, molleggio della guardia
  if(P.onGround&&V.air){(S_v.by||(S_v.by=[0,0]))[1]-=clamp(-(V.vy||0),0,26)*.045;}V.air=!P.onGround;if(!P.onGround)V.vy=P.vy;
  const bounce=!run&&P.onGround&&!A&&!show?Math.abs(Math.sin(tm*3.1))*.018*(1-calm):0,by=clamp(vvS(S_v,'by',bounce,dt,3.4,.42),-.16,.07);
  V.py=by;V.px=px;R.pelvis.position.y+=by;R.pelvis.position.x+=px;
  // le ginocchia assorbono il rimbalzo, così i piedi restano a terra
  if(P.onGround&&by<0&&!run){const q=Math.acos(clamp(1+by/.92,.6,1));for(const l of R.legs){vvAdd(L,l.hip,'x',-q*.95);vvAdd(L,l.knee,'x',q*1.9);if(l.foot)vvAdd(L,l.foot,'x',-q*.95);}}
  else if(P.onGround&&by>0&&!run){R.pelvis.position.y-=by*.0;}
};

/* ---------- nemici con uno scheletro: stessa cura, in piccolo ---------- */
const _syV=syncEnemy;
syncEnemy=function(e,dt){const R=e.parts&&e.parts.rig,V=R&&R.vv;if(V){vvOff(V.L);}
  const r=_syV.apply(this,arguments);if(!VIVO.on||!R||!R.legs||!R.legs[0]||!R.legs[0].hip||!R.arms||!R.arms[1]||!R.torso||!(dt>0)||e.dead||e.spawnT>0)return r;
  const W=V||(R.vv={L:[],S:{}}),L=W.L,S_v=W.S,lF=R.legs[0].hip.rotation.x,lB=R.legs[1].hip.rotation.x,mv=Math.min(1,Math.abs(e.vx||0)/3),d=clamp((lB-lF)/1.4,-1,1)*mv,w=e.warn>0?clamp(e.warn,0,1):0,go=/^(strike|slam|dash|leap)$/.test(e.state)&&e.t<.22?1-e.t/.22:0,big=e.type==='boss'||e.type==='brute';
  const hy=vvS(S_v,'hy',d*.22-.40*w+.55*go,dt,go?9:4,.8),cy=vvS(S_v,'cy',-d*.28-.35*w+.50*go,dt,go?8:3.4,.75),hr=vvS(S_v,'hr',d*.07,dt,4,.8),ab=vvS(S_v,'ab',.14+(big?.10:0)+.22*w-.12*go+(e.flash>0?.3:0),dt,5,.55),cx=vvS(S_v,'cx',-.10*w+.14*go+Math.sin(G.time*1.9+(e.seed||0))*.025,dt,5,.7);
  vvAdd(L,R.pelvis,'y',hy);vvAdd(L,R.pelvis,'z',hr);vvAdd(L,R.torso,'y',cy-hy*.5);vvAdd(L,R.torso,'z',-hr*1.3);if(R.chest)vvAdd(L,R.chest,'x',cx);if(R.head)vvAdd(L,R.head,'y',-(hy*.5+cy)*.8);
  for(const [i,l] of R.legs.entries())if(l.hip){vvAdd(L,l.hip,'y',-hy*.6);vvAdd(L,l.hip,'z',(i?1:-1)*.05-hr);}
  vvAdd(L,R.arms[0].sh,'z',-ab);vvAdd(L,R.arms[1].sh,'z',ab);return r;};
/* ---------- caduta: urto, gambe che cedono, rimbalzo sul pavimento ---------- */
const _ucV=updCorpses;
updCorpses=function(dt){for(const c of G.corpses){const R=c.e.parts&&c.e.parts.rig;if(c.vv){vvOff(c.vv);c.e.parts.root.position.y-=c.vy0||0;c.vy0=0;}}
  _ucV(dt);if(!VIVO.on)return;
  for(const c of G.corpses){const e=c.e,R=e.parts&&e.parts.rig;if(!R||!R.legs||!R.arms||!R.arms[1]||!R.legs[1]||!R.legs[0].hip||!R.torso)continue;const L=c.vv||(c.vv=[]),D=e.type==='boss'?1.5:.75,T=D*.47,k=clamp(c.t/T,0,1),q=Math.sin(k*Math.PI),b=c.t>T?Math.exp(-(c.t-T)*9)*Math.abs(Math.cos((c.t-T)*15)):0;
    // in volo: busto inarcato, braccia che restano indietro; a terra: tutto rimbalza una volta e si ferma
    vvAdd(L,R.torso,'x',-.45*q+.16*b);if(R.head)vvAdd(L,R.head,'x',-.55*q+.3*b);vvAdd(L,R.arms[0].sh,'x',-1.5*q-.5*k+.35*b);vvAdd(L,R.arms[1].sh,'x',-1.9*q-.7*k+.3*b);vvAdd(L,R.arms[0].sh,'z',-.6*k);vvAdd(L,R.arms[1].sh,'z',.75*k);
    vvAdd(L,R.legs[0].hip,'x',-.7*q-.25*k);vvAdd(L,R.legs[1].knee,'x',.9*q+.35*k);vvAdd(L,R.legs[0].hip,'z',-.22*k);vvAdd(L,R.legs[1].hip,'z',.26*k);
    c.vy0=b*(e.type==='boss'?.16:.10);e.parts.root.position.y+=c.vy0;}};
