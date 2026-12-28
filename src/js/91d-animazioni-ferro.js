/* =========================================================
   COME SI MUOVONO GLI ABITANTI DELLA TORRE DI FERRO: macchine, non creature
   - Il servo (mcS): ogni snodo va a velocità fissa verso la posizione voluta, a scatti, e quando arriva sbatte e vibra.
   - Le cariche salgono a denti di cricchetto, il colpo è una molla che si libera, poi la macchina resta un attimo incastrata.
   - Dove c'è qualcosa di appeso o di liquido (teste a molla, manici, metallo fuso) si usa la molla morbida dei mostri (moM).
   Come nella prima torre i tempi li decide il gioco: qui si guarda solo lo stato. #mostri-prima riporta i movimenti vecchi.
   mecGuardiano è chiamata da 72b, prima dell'entrata in scena; gli altri si muovono dopo tutti gli altri sistemi.
   ========================================================= */
function mcS(S,k,tg,v,p,dt){const a=S[k]||(S[k]={x:tg,g:tg,u:tg,a:0,t:9,m:0});if(Math.abs(tg-a.g)>p||tg===a.u)a.g=tg;a.u=tg;const d=a.g-a.x,s=v*dt;if(Math.abs(d)>s){a.x+=d>0?s:-s;a.m=d>0?1:-1;}else{a.x=a.g;if(a.m){a.a=a.m*Math.min(.075,v*.0052);a.t=0;a.m=0;}}
  a.t+=dt;return a.t<.4?a.x+a.a*Math.exp(-a.t*13)*Math.sin(a.t*64):a.x;}
const mcDenti=(w,n)=>Math.min(n,Math.floor(w*n+.35))/n;                       // la carica sale a n scatti
const mcTri=u=>{u=((u%1)+1)%1;return u<.5?4*u-1:3-4*u;};                      // onda a denti: avanti e indietro a velocità fissa
function mcTic(e,A,n,x,y){if(n!==A.dn){if(n>(A.dn||0)&&Math.abs(e.x-P.x)<12){burst(e.x+x*e.face,e.y+y,0xffc46a,3,2.4,1.4,.5);if(audioOk())note(620+n*260,{dur:.025,vol:.016,type:'square'});}A.dn=n;}}
const mcSbuffo=(e,x,y,n,r,vx,vy)=>t2Nuvola(e.x+x*e.face,e.y+y,.2,{n:n||1,r:r||.2,w:.15,vx:(vx||0)*e.face,vy:vy==null?1.4:vy,d:.5});
/* ---------- corpi con scheletro: quote assolute, stessi nomi di ENB (73) ---------- */
function mcPosa(R,o){const A=R.arms,L=R.legs;R.torso.rotation.set(o.p,o.ty,o.tz,'XYZ');if(R.chest!==R.torso)R.chest.rotation.set(o.cx||0,o.cy||0,0,'XYZ');R.head.rotation.set(o.hx,o.hy,o.hz||0,'XYZ');
  A[0].sh.rotation.set(o.as,0,-o.az,'XYZ');A[0].el.rotation.set(o.ae,0,0,'XYZ');A[0].wr.rotation.set(o.aw-(o.p+(o.cx||0)+o.as+o.ae),0,0,'XYZ');A[1].sh.rotation.set(o.bs,0,o.bz,'XYZ');A[1].el.rotation.set(o.be,0,0,'XYZ');A[1].wr.rotation.set(0,0,0,'XYZ');
  let m=0;const c=Math.cos(o.sp);[[L[0],o.h0,o.k0,-1],[L[1],o.h1,o.k1,1]].forEach(([l,h,k,s])=>{l.hip.rotation.set(h,0,s*o.sp,'XYZ');l.knee.rotation.set(k,0,0,'XYZ');l.foot.rotation.set(clamp(-(h+k),-1.1,.9),0,-s*o.sp,'XYZ');m=Math.max(m,(.48*Math.cos(h)+.43*Math.cos(h+k))*c);});
  R.pelvis.rotation.set(0,0,0,'XYZ');R.pelvis.position.set(0,m+.04+(o.y||0),0);}
// passo di latta: gamba dritta a terra, ginocchio che scatta su, e a ogni appoggio un colpo
function mcPasso(A,o,amp,ap,k){for(let i=0;i<2;i++){const q=((A.u+i*.5)%1+1)%1,d=.56;let h,g;if(q<d){h=ap*(-1+2*q/d);g=.05;}else{const s=(q-d)/(1-d);h=ap*(1-2*moE(.1,.75,s));g=.05+k*(s<.55?moE(0,.3,s):1-moE(.62,.95,s));h-=g*.35;}o['h'+i]=h*amp;o['k'+i]=g*amp+.04*(1-amp);}
  const n=Math.floor(A.u*2);if(n!==A.np){A.np=n;if(amp>.5){A.ur=0;A.lato=n%2?1:-1;return true;}}return false;}
const MEC_R={
  guard(e,p,R,A,N,dt,c){const {st,w,tm}=c,o=A.o||(A.o={}),S=(k,t,v,q)=>mcS(N,k,t,v,q==null?.10:q,dt),am=c.aria?0:clamp(c.sp/1.1,0,1);A.u=(A.u||0)+dt*c.vf/(1.50*(e.sc||1));A.ur=(A.ur||0)+dt;if(mcPasso(A,o,am,.40,.95))mcSbuffo(e,-.25,1.15,1,.10,-1,1.2);
    if(c.colpo){moSp(N,'mz',-e.lastDir*e.face*9);moSp(N,'mx',5);N.scossa=.22;}N.scossa=Math.max(0,(N.scossa||0)-dt);const sc=N.scossa>0?Math.sin(tm*90)*.09*N.scossa/.22:0,urto=am>.4?Math.exp(-A.ur*15)*Math.sin(A.ur*52):0,rip=st==='rest',inc=rip&&e.t<.24;
    // a riposo la testa cerca a scatti, come un faro rotto
    const cer=[0,.55,0,-.6,-.25,.35][Math.floor(tm*1.15)%6]*(st==='move'&&am<.3?1:0);let q=[.04+.06*am,(am>.2?.10*Math.sign(mcTri(A.u)):0),.055*(A.lato||0)*am,-.90,.10,-1.55,-2.70,.16*mcTri(A.u)*am-.12,.14,-.55,.03,cer],v=9;
    if(c.br){q=[.52,0,.10,-.35,.05,-.15,-.05,-.40,.08,-.10,.55,.15];v=4;if(Math.random()<dt*7)burst(e.x+rand(-.2,.2),e.y+1.6,0xffd070,3,3,2,.6);}
    else if(c.aria){q=[-.15,0,.12,-1.6,.6,-.7,-2.2,-1.9,.8,-.5,-.2,0];o.h0=-.7;o.k0=1.1;o.h1=.25;o.k1=.6;v=16;}
    else if(st==='wind'){const n=mcDenti(w,4);mcTic(e,A,n,-.2,1.5);q=[-.02-.14*n,-.62*n,0,-.90-1.75*n,.10+.10*n,-1.55+1.05*n,-2.70-1.05*n,-.12-.85*n,.20+.2*n,-.55-.5*n,.06,.50*n];v=17;o.h0=-.10-.32*n;o.k0=.10+.45*n;o.h1=.10+.28*n;o.k1=.10+.30*n;}
    else if(st==='strike'||inc){q=[.34,.66,0,-1.42,.05,-.06,-1.52,.55,.30,-.75,-.20,-.45];v=st==='strike'?46:20;o.h0=-.72;o.k0=.62;o.h1=.55;o.k1=.14;if(st==='strike'&&A.st!=='strike'){mcSbuffo(e,-.35,1.3,3,.17,-3,1);}}
    if(st!=='wind')A.dn=0;const vi=inc||st==='strike'&&e.t>.08?Math.sin(tm*70)*.02:0,K=['p','ty','tz','as','az','ae','aw','bs','bz','be','hx','hy'];K.forEach((k,i)=>o[k]=S(k,q[i],k==='aw'||k==='as'?v*1.25:v));
    for(const k of ['h0','k0','h1','k1'])o[k]=S(k,o[k],am>.3?13:v,.03);o.sp=.07;o.p+=vi+sc;o.tz+=urto*.05+sc;o.as+=vi*1.5;o.hz=moM(N,'mz',0,21,.13,dt)+urto*.10;o.hx+=moM(N,'mx',0,19,.13,dt);o.y=Math.sin(tm*74)*.003+(am>.4?-Math.exp(-A.ur*17)*.035:0);mcPosa(R,o);},
  mage(e,p,R,A,N,dt,c){const {st,w,tm}=c,o=A.o||(A.o={}),am=c.aria?0:clamp(c.sp/1.0,0,1),S=(k,t,v,q)=>mcS(N,k,t,v,q==null?.08:q,dt);A.u=(A.u||0)+dt*c.vf/(1.05*(e.sc||1));A.ur=(A.ur||0)+dt;mcPasso(A,o,am,.28,.55);if(c.colpo){moSp(N,'mz',-e.lastDir*e.face*8);N.scossa=.2;}N.scossa=Math.max(0,(N.scossa||0)-dt);const sc=N.scossa>0?Math.sin(tm*90)*.08*N.scossa/.2:0,urto=am>.4?Math.exp(-A.ur*14)*Math.sin(A.ur*48):0,ln=e.castT>0;
    const cer=[0,.45,.45,0,-.5,-.2][Math.floor(tm*.9)%6]*(am<.3?1:0);let q=[.03+.05*am,0,.07*(A.lato||0)*am,-.80,.16,-.95,0,-.10+.12*mcTri(A.u)*am,.10,-.35,.02,cer],v=6.5;
    if(c.br){q=[.46,0,-.10,-.50,.05,-.4,-.35,-.35,.08,-.1,.50,.1];v=4;if(Math.random()<dt*7)burst(e.x+rand(-.2,.2),e.y+1.8,0xffd070,3,3,2,.6);}
    else if(c.aria){q=[-.15,0,.1,-1.7,.5,-.6,-.4,-1.8,.8,-.5,-.2,0];v=14;}
    else if(st==='wind'){const n=mcDenti(w,3);mcTic(e,A,n,.5,2.3);q=[-.06-.13*n,-.18*n,0,-.80-1.45*n,.16+.12*n,-.95+.75*n,.12*n,-.10-1.35*n,.10+.55*n,-.35-.15*n,.02-.22*n,0];v=13;}
    else if(ln){q=[.26,.30,0,-1.50,.05,-.05,-.80,.35,.35,-.55,-.16,0];v=36;if(!A.ct)mcSbuffo(e,-.2,2.2,3,.16,-2,1.6);}A.ct=ln;if(st!=='wind')A.dn=0;
    ['p','ty','tz','as','az','ae','aw','bs','bz','be','hx','hy'].forEach((k,i)=>o[k]=S(k,q[i],v));for(const k of ['h0','k0','h1','k1'])o[k]=S(k,o[k],10,.03);o.sp=.05;o.p+=sc;o.tz+=urto*.05+sc;o.hz=moM(N,'mz',0,15,.14,dt)+urto*.08;o.y=am>.4?-Math.exp(-A.ur*15)*.028:Math.sin(tm*60)*.002;mcPosa(R,o);}};
const MEC_M={
  // corvo a molla: tre battiti secchi, poi plana con le ali bloccate finché la carica finisce
  bat(e,p,A,N,dt,c){const {st,w,vf,vy,tm}=c,wi=st==='wind',di=st==='dive',cor=1.05-clamp(vy*.06,-.2,.5);A.u=((A.u||0)+dt/cor)%1;const bat=A.u<.60,f=Math.floor(A.u/.10)%2;let z=bat?(f?-.62:.72):.20,z2=bat?(f?.25:-.35):-.05,y=0,v=bat?15:7;
    if(wi){const n=mcDenti(w,3);mcTic(e,A,n,0,.5);z=.25+.95*n;z2=.18*n;y=.10;v=16;}else A.dn=0;if(di){z=.16;z2=-.25;y=1.02;v=26;}if(A.st==='dive'&&!di){moSp(N,'pi',-8);mcSbuffo(e,-.3,.4,2,.12,-1,1);}if(c.colpo)N.scossa=.2;N.scossa=Math.max(0,(N.scossa||0)-dt);
    const a=mcS(N,'z',z,v,.04,dt),b=mcS(N,'z2',z2,v,.04,dt),yy=mcS(N,'y',y,v,.04,dt),L=p.snodi&&p.snodi.alaC||[];p.wings.forEach((g,i)=>{const s=i%2?1:-1;g.rotation.set(0,s*yy,s*a);if(L[i])L[i][0].rotation.set(0,.35*yy,b);});
    const tr=N.scossa>0?Math.sin(tm*95)*.12*N.scossa/.2:wi?Math.sin(tm*80)*.03*w:0;p.body.rotation.set(moM(N,'pi',di?clamp(Math.atan2(-vy,Math.max(1,Math.abs(vf))),-.3,1.2):wi?-.45:clamp(vf*.05,-.2,.3)+(bat?0:.08),12,.32,dt)-c.fl*.5,mcS(N,'ry',e.face*(di?1.2:.75),11,.1,dt),mcS(N,'rz',clamp(-e.vx*.05,-.35,.35),4,.10,dt)+tr);p.body.position.set(0,.06+moM(N,'gy',bat?(f?.07:-.05):-.02,24,.4,dt),0);p.body.scale.setScalar(CV_PIP);},
  // morchia: più densa e lenta della melma, i bulloni le ballano dentro
  slime(e,p,A,N,dt,c){const {tm}=c,aria=!e.onGround,car=!aria&&e.hopT<.34&&!(e.hitstun>0)?1-e.hopT/.34:0;if(A.aria&&!aria)moSp(N,'q',-Math.min(11,4+Math.abs(A.vy||0)*.7));if(!A.aria&&aria)moSp(N,'q',4);A.aria=aria;if(aria)A.vy=e.vy;if(c.colpo){moSp(N,'q',-4);moSp(N,'rz',-e.lastDir*4);}
    const q=clamp(moM(N,'q',aria?clamp(Math.abs(e.vy)*.045-.05,-.02,.40):-.46*moE(0,1,car)+Math.sin(tm*1.8)*.045,12,aria?.6:.27,dt),-.58,.55),sx=1/Math.sqrt(Math.max(.42,1+q));p.blobG.scale.set(sx*(1+Math.sin(tm*3.1)*.018),1+q,sx*(1-Math.sin(tm*3.1+1)*.018));p.blobG.rotation.set(0,0,0);p.body.rotation.set(0,moM(N,'ry',e.face*.62,7,.8,dt),moM(N,'rz',aria?clamp(-e.vx*.05*Math.sign(e.vy||1),-.45,.45):e.face*.12*car,9,.28,dt));},
  // crogiolo: due gambe di ferro, un manico che dondola e un ventre pieno di metallo che sciaborda
  fungus(e,p,A,N,dt,c){const F=p.fon;if(!F||!F.g)return;const {st,w,tm}=c,wi=st==='wind',pu=e.mode==='puff',am=clamp(c.sp/.7,0,1),ln=e.castT>0;A.u=(A.u||0)+dt*c.vf/1.02;const s=mcTri(A.u),n=wi?mcDenti(w,pu?3:4):0,np=Math.floor(A.u*2);if(wi)mcTic(e,A,n,0,1.6);else A.dn=0;if(np!==A.np){A.np=np;if(am>.5){moSp(N,'li',np%2?3:-3);moSp(N,'y',-1.2);moSp(N,'mx',2.2);}}
    if(ln&&!A.ct){moSp(N,'y',pu?-1.5:2);moSp(N,'mx',9);mcSbuffo(e,-.4,1.2,3,.2,-1.5,1.6);}A.ct=ln;if(c.colpo){moSp(N,'li',-e.lastDir*5);moSp(N,'mx',-c.verso*5);}
    const y=moM(N,'y',wi&&!pu?-.13*n:0,20,.28,dt),tip=mcS(N,'tip',c.br?.55:wi?(pu?-.48*n:-.62*n):ln?(pu?1.12:.70):st==='rest'&&e.t<.42?(pu?.95:.35):.05*am,ln?26:wi?13:5,.04,dt);p.g.scale.setScalar(1);p.g.position.y=y;p.g.rotation.set(0,0,0);p.cap.scale.setScalar(1);p.cap.position.set(0,1,0);p.body.rotation.y=mcS(N,'ry',e.face*(wi||ln||st==='rest'?.95:.62),7,.08,dt);
    p.cap.rotation.set(tip,0,mcS(N,'ro',.09*Math.sign(s)*am,3.2,.03,dt)+moM(N,'li',0,8,.10,dt)*.10+(wi?Math.sin(tm*70)*.012*w:0));F.m.rotation.x=moM(N,'mx',wi?-.55*n:-tip*.6,8,.12,dt)+Math.sin(tm*1.6)*.05;
    F.g.forEach((g,i)=>{const d=i?1:-1,q=((A.u+i*.5)%1+1)%1,h=q<.55?-1+2*q/.55:1-2*(q-.55)/.45,su=q<.55?0:Math.sin((q-.55)/.45*Math.PI);g.rotation.set(mcS(N,'g'+i,h*.42*am-(wi?.10*d*n:0),8,.02,dt),0,d*(y<0?-y*1.6:0));g.position.y=.70+su*.10*am;});
    F.b.forEach((g,i)=>{const d=i?1:-1;g.rotation.set(mcS(N,'b'+i,c.br?.1:wi?(pu?-1.15*n:-1.9*n):ln?(pu?-.55:-.75):-.10+(i?-1:1)*.38*s*am,ln?26:wi?14:7,.05,dt),0,d*mcS(N,'z'+i,wi?.12+.35*n:.12,9,.04,dt));});
    if(w>.2&&Math.random()<dt*22||ln&&Math.random()<dt*50)burst(e.x+rand(-.3,.3)+(ln?e.face*.7:0),e.y+1.5,Math.random()<.5?0xff8a2e:0xffd070,1,1.5,3,.5);},
  // tizzone: una ruota che rotola davvero; la faccia resta indietro, e quando si accende gira a vuoto e saltella
  imp(e,p,A,N,dt,c){const F=p.fon;if(!F||!F.r)return;const {tm}=c,fu=e.state==='fuse',k=fu?moE(0,.75,e.t):0,aria=!e.onGround;A.vg=fu?lerp(7,46,k)*-e.face:(aria?A.vg||0:-(e.vx||0)/.78);A.a=(A.a||0)+A.vg*dt;if(A.aria&&!aria){moSp(N,'q',-6);burst(e.x,e.y+.1,0xffb04a,6,4,2,.6);}A.aria=aria;if(c.colpo)moSp(N,'fz',-e.lastDir*12);
    F.r.rotation.set(0,0,A.a);F.f.rotation.set(0,0,moM(N,'fz',clamp(-(e.vx||0)*.075,-.5,.5),9,.16,dt)+(fu?Math.sin(tm*56)*.13*k:0));const q=clamp(moM(N,'q',aria?clamp(Math.abs(e.vy)*.02,0,.16):0,20,.22,dt),-.3,.25),g=1+(fu?.10*Math.abs(Math.sin(e.t*(10+16*k)))+.30*k:0),sa=fu?Math.abs(Math.sin(e.t*17))*.10*(1+k):0;
    p.g.scale.set(g*(1-q*.5),g*(1+q),g);p.g.position.set(fu?Math.sin(tm*61)*.03*k:0,sa+.79*(g-1)*0,0);p.g.rotation.set(0,0,0);p.body.rotation.y=moM(N,'ry',e.face*(fu?.25:.55),9,.8,dt);F.f.position.y=F.r.position.y+(fu?0:Math.sin(tm*9)*.015);if(p.belly&&p.belly.emissive)p.belly.emissiveIntensity=fu?2+k*2:.6;
    if(!(e.spawnT>0)&&Math.random()<dt*(fu?46:c.sp>1?16:7))burst(e.x+(fu?rand(-.5,.5):-e.face*.5),e.y+(fu?.15:rand(.1,1)),Math.random()<.5?0xff7a1e:0xffc04a,1,fu?5:1.4,fu?3:2,-.1);}};
/* ---------- i due guardiani ---------- */
function mcGambe(p,A,N,dt,am,cy,vf,gi,o){A.u=(A.u||0)+dt*vf/cy;const L=p.snodi.gambaB,n=Math.floor(A.u*2);let y=0,giu=false;p.legs.forEach((l,i)=>{const q=((A.u+i*.5)%1+1)%1,d=.60;let h,k=0;if(q<d)h=o.ap*(-1+2*q/d);else{const s=(q-d)/(1-d);h=o.ap*(1-2*moE(.05,.80,s));k=o.k*(s<.5?moE(0,.35,s):1-moE(.6,.95,s));h-=k*.45;}h=mcS(N,'h'+i,h*am-gi*.60,o.v,.02,dt);k=mcS(N,'k'+i,k*am+gi*1.15,o.v*1.4,.02,dt);l.rotation.set(h,0,(i?1:-1)*.09*gi);L[i][0].rotation.set(k,0,0);y=Math.max(y,.52*Math.cos(h)+.73*Math.cos(h+k));});
  if(n!==A.np){A.np=n;A.lato=n%2?1:-1;giu=am>.45;}return [y-1.25,giu];}
const MEC_G={
  capo(e,p,A,N,dt,c){const {st,w,tm}=c,S=(k,t,v,q)=>mcS(N,k,t,v,q==null?.06:q,dt),f=e.face,sl=st==='slamWind',vo=st==='volleyWind',ca=st==='chargeWind',rg=e.hp<e.maxHp*.5,da=c.da,T=A.tr=c.via?0:(A.tr==null?9:A.tr)+dt,car=/Wind$/.test(st),am=c.br||car?0:clamp(c.sp/1.0,0,1);
    if(car)A.fi=0;else if(c.via)A.fi=1;const mos=A.fi?da:'',su=mos==='slamWind'?(T<.30?1:rg&&T<.95?1:0):0,ri=mos==='slamWind'&&rg&&T<.62?moE(.12,.34,T)*(1-moE(.385,.445,T)):0,na=mos==='chargeWind'&&T<2.15,alz=na?moE(1.05,1.5,T)*(1-moE(1.66,1.75,T)):0,bat=na&&T>1.70;
    if(sl||vo||ca)mcTic(e,A,mcDenti(w,sl?5:3),-.6,3.2);else A.dn=0;const n=mcDenti(w,sl?5:3),giuW=sl?1-moE(.86,1,w)*.85:1;
    if(c.via&&da==='slamWind'||mos==='slamWind'&&rg&&T>=.45&&!A.b2||bat&&!A.b3){moSp(N,'y',-3);moSp(N,'mz',6);for(const s of [-1,1])mcSbuffo(e,s*.5,4.2,3,.34,0,5);if(bat)A.b3=1;else if(!c.via)A.b2=1;}if(c.via)A.b2=A.b3=0;
    // lo sfiato: la caldaia spinge via il vapore due volte, e lui sobbalza
    if(mos==='volleyWind')for(const [k,t] of [['s1',.75],['s2',1.35]])if(T>=t&&A[k]!==A.nv){A[k]=A.nv;moSp(N,'y',2.6);moSp(N,'mz',-5);for(const s of [-1,1])mcSbuffo(e,s*.6,4.2,3,.4,0,6);}if(c.via)A.nv=(A.nv||0)+1;if(c.colpo)moSp(N,'mz',-e.lastDir*f*2.2);
    const gi=S('gi',c.br?.95:sl?.35*n:vo?.55*n:ca?.35*n:su?.75*(1-ri*.6):bat?.75:0,su||bat?14:4),[gy,passo]=mcGambe(p,A,N,dt,am,2.05,c.vf,gi,{ap:.40,k:.85,v:7});if(passo){A.ur=0;moSp(N,'y',-1.1);moSp(N,'mz',(A.lato||1)*2.2);burst(e.x+f*.5,e.y+.1,0xb9ad98,4,2.4,.8);if(!SETTINGS.calm&&!G.bi)shake(.07);mcSbuffo(e,-.5,4.25,1,.24,-.5,3);}A.ur=(A.ur||0)+dt;
    const mot=Math.sin(tm*58)*(vo?.02+.05*w:.004)*(c.br?.4:1);p.body.position.y=gy+moM(N,'y',0,19,.24,dt)*.35+Math.sin(tm*58)*.004;p.body.scale.setScalar(1);p.body.rotation.z=S('bz',.045*(A.lato||0)*am,1.6,.01);
    p.torso.rotation.set(S('to',c.br?.40:sl?-.26*n*giuW:vo?.10*n:ca?-.10*n:su?.46-.6*ri:bat?.48:na?.16-.42*alz:.04,su||bat||sl&&w>.86?15:3.6)+mot,-f*.38+S('ty',sl?-.34*n:su?.30:na?.28*(1-alz):.08*mcTri(A.u)*am,su?14:4),mot*.5+S('tz',-.05*(A.lato||0)*am,1.6,.01));
    p.head.rotation.set(S('hx',c.br?.35:sl?-.15*n:vo?.25*n:-.05,6)+Math.abs(moM(N,'mz',0,20,.12,dt))*.04,S('hy',(am<.3&&!w&&!A.fi?[0,.5,0,-.4][Math.floor(tm*.8)%4]:0)+f*.20,7),N.mz?N.mz[0]*.5:0);
    const Q=p.snodi.braccioB,q0=[.10+.22*mcTri(A.u)*am,-.30,.06],q1=[.10-.22*mcTri(A.u)*am,-.45,.08];let v0=6,v1=6;
    if(c.br){q0[0]=q1[0]=-.35;q0[1]=q1[1]=-.05;}else if(sl){q0[0]=-2.95*n*giuW;q0[1]=-.30-.75*n;q1[0]=.10+.45*n;q1[1]=-.45-.6*n;v0=w>.86?22:12;}else if(su){q0[0]=lerp(-.98,-2.5,ri);q0[1]=lerp(-.06,-1.0,ri);q1[0]=.75;q1[1]=-.8;v0=26;}
    else if(vo){q0[0]=-.35*n;q1[0]=-.35*n;q0[2]=q1[2]=.10+.75*n;q0[1]=q1[1]=-.3-.9*n;v0=v1=8;}else if(mos==='volleyWind'&&T<1.5){q0[0]=q1[0]=-.25;q0[2]=q1[2]=.95;q0[1]=q1[1]=-.45;v0=v1=12;}
    else if(ca){q1[0]=-1.5*n;q1[1]=-.2;q0[0]=.4*n;v1=9;}else if(na){const g=mcTri(T*2.1);q1[0]=bat?-.6:-1.30+.30*g;q1[1]=bat?-.5:-.55-.45*g;v1=9;q0[0]=bat?-.98:lerp(.35,-2.9,alz);q0[1]=bat?-.06:-.3-.7*alz;v0=T>1.6?26:9;}
    p.arms.forEach((a,i)=>{const q=i?q1:q0,v=i?v1:v0,d=i?1:-1;a.rotation.set(S('a'+i,q[0]-(sl||ca?0:p.torso.rotation.x*.6),v),0,d*S('z'+i,q[2],v));Q[i][0].rotation.set(S('g'+i,q[1],v),0,0);});if(c.br&&Math.random()<dt*9)burst(e.x+rand(-1,1),e.y+rand(2,4),0xffd070,4,4,2,.6);
    if(rg&&Math.random()<dt*5)mcSbuffo(e,-.5,4.25,1,.22,-.4,3);},
  forno(e,p,A,N,dt,c){const {st,w,tm}=c,m=(k,t,f,z)=>moM(N,k,t,f,z==null?.65:z,dt),f=e.face,sl=st==='slamWind',vo=st==='volleyWind',ca=st==='chargeWind',so=st==='soffio',n=e.mv&&e.mv.n,sof=n==='Colate dal soffitto',car=/Wind$/.test(st),rg=e.hp<e.maxHp*.5,T=A.tr=c.via?0:(A.tr==null?9:A.tr)+dt;if(car||so)A.fi=0;else if(c.via)A.fi=1;const mos=A.fi?c.da:'',wk=moE(0,.80,w),am=car||so||c.br?0:clamp(c.sp/.7,0,1);
    const pg=mos==='slamWind'&&T<(rg?1.15:.55),ri=pg&&rg?moE(.26,.56,T)*(1-moE(.665,.745,T)):0,giuW=1-moE(.88,1,w)*.8,cola=mos==='volleyWind'&&!sof&&T<1.25,sfi=mos==='volleyWind'&&sof&&T<1.8,stan=c.rip&&!pg&&!cola&&!sfi;
    if(c.via&&c.da==='slamWind'||pg&&rg&&T>=.75&&!A.b2){if(!c.via)A.b2=1;moSp(N,'y',-3.4);moSp(N,'to',1.6);for(const s of [-1,1])mcSbuffo(e,s*1.1,2.6,3,.36,s*2,2.5);}if(c.via)A.b2=0;if(c.colpo)moSp(N,'to',-.22);
    const gi=m('gi',c.br?.9:sl?.45*wk:ca?.40*wk:so?.55:pg?.85*(1-ri*.7):cola?.35:stan?.30:0,pg?16:5),[gy,passo]=mcGambe(p,A,N,dt,am,1.75,c.vf,gi,{ap:.32,k:.70,v:5});if(passo){moSp(N,'y',-1.5);moSp(N,'tz',(A.lato||1)*.35);burst(e.x+f*.5,e.y+.1,0xb9ad98,6,3,.9);burst(e.x+rand(-.4,.4),e.y+4.4,0xff8a2e,4,3,5,.3);if(!SETTINGS.calm&&!G.bi)shake(.10);}
    const br=Math.sin(tm*(stan?4.2:1.5)),tr=so?Math.sin(tm*47)*.012:ca?Math.sin(tm*40)*.012*w:0,go=m('go',ca?.075*wk:so?-.03:0,7,.4)+br*(stan?.014:.006);p.body.position.y=gy+m('y',0,14,.3)*.35;p.body.scale.set(1+go,1+go*.6,1+go);p.body.rotation.z=m('bz',.05*(A.lato||0)*am,5,.4);
    const to=m('to',c.br?.34:sl?-.24*wk*giuW:vo?(sof?-.22*wk:.10*wk):ca?-.26*wk:so?.24:pg?.40-.55*ri:cola?.16+.08*Math.sin((T-.10)/.24*Math.PI):sfi?-.16:stan?.20+br*.03:.02+br*.012,c.rip&&T<.25||pg?15:5,.5);p.torso.rotation.set(to+tr,m('ty',cola?.22*Math.cos((T-.10)/.24*Math.PI):0,12,.6)+tr,m('tz',0,8,.3));p.head.rotation.set(m('hx',-to*.45+(sfi?-.12:stan?.10:0),6,.5)+Math.sin(tm*31)*.004,m('hy',am<.3&&!w&&!A.fi?Math.sin(tm*.5)*.14:0,4),0);
    const Q=p.snodi.braccioH,ps=mcTri(A.u);p.arms.forEach((a,i)=>{const d=i?1:-1,s=i?-1:1;let x=.05+s*.22*ps*am,g=-.22,z=.10,fr=6;
      if(c.br){x=-.25;g=-.05;}else if(sl){x=-2.70*wk*giuW;g=-.22-.55*wk;z=.10+.16*wk;fr=w>.88?18:7;}else if(pg){x=lerp(-.92,-2.4,ri);g=lerp(-.08,-.7,ri);fr=ri>0?14:20;}
      else if(vo){x=sof?-2.5*wk:-.75*wk;g=sof?-.35:-.22-.8*wk;z=.10+(sof?.35:.15)*wk;}else if(cola){const h=Math.floor((T+.02)/.24)%2===i;x=h?-1.15:.10;g=h?-.10:-.9;fr=17;}
      else if(sfi){x=-2.55+.30*Math.sin(T/.38*TAU+i*Math.PI);g=-.35;z=.42;fr=10;}else if(ca){x=.62*wk;g=-.22-.95*wk;z=.10+.40*wk;}else if(so){x=-.55;g=.02;z=.34;fr=12;}else if(stan){x=-.42+br*.03;g=-.15;z=.16;fr=4.5;}
      a.rotation.set(m('a'+i,x-(sl||vo&&sof||sfi?0:to*.6),fr,.5),0,d*m('z'+i,z,fr*.8,.55));Q[i][0].rotation.set(m('g'+i,g,fr*.9,.42),0,0);});}};
function mecCtx(e,A,dt){const st=e.state||'',rip=/^(rest|recover)$/.test(st),via=rip&&!/^(rest|recover)$/.test(A.st)&&A.st!=='';if(via)A.da=A.st;const c={st,rip,via,da:A.da,w:e.warn>0?clamp(e.warn,0,1):0,sp:Math.abs(e.vx||0),vf:(e.vx||0)*e.face,vy:e.vy||0,fl:Math.max(0,e.flinch||0)/.2,tm:G.time+(e.seed||0)*3,colpo:e.flash>0&&!(A.fz>0),verso:e.lastDir===e.face?-1:1,br:e.brk>0||e.stunT>0,aria:!e.fly&&e.onGround===false&&(e.hitstun>0||e.kbT>0||Math.abs(e.vy||0)>2)};A.fz=e.flash;return c;}
const mecStato=(e,p)=>p.mec&&p.mec.e===e?p.mec:(p.mec={e,N:{},st:'',da:'',fz:0});
function mecGuardiano(e,dt){const p=e.parts;if(!MOS.on||!p||e.dead||e.pvp!=null||!(dt>0)||!p.cvOk||!p.snodi||!p.snodi.gambaB)return;const f=p.fornace?MEC_G.forno:MEC_G.capo;if(!(p.fornace?p.snodi.braccioH:p.snodi.braccioB))return;const A=mecStato(e,p);f(e,p,A,A.N,dt,mecCtx(e,A,dt));A.st=e.state||'';}
const _seMc=syncEnemy;
syncEnemy=function(e,dt){const r=_seMc.apply(this,arguments),p=e.parts;if(!T2.on||!MOS.on||e.type==='boss'||!p||!p.cvOk&&e.type!=='slime'||e.dead||e.pvp!=null||!(dt>0)||Math.abs(e.x-P.x)>19||G.state==='cine'||typeof isThief==='function'&&isThief(e))return r;const R=p.rig,q=R?MEC_R[e.type]:MEC_M[e.type];if(!q||R&&!(R.legs&&R.legs[0].foot&&R.pelvis))return r;
  const A=mecStato(e,p),c=mecCtx(e,A,dt);if(R)q(e,p,R,A,A.N,dt,c);else q(e,p,A,A.N,dt,c);A.st=e.state||'';return r;};
/* ---------- come muoiono (la regia è in 80b-morte-guardiani.js) ---------- */
const mcVap=(M,x,y,n,r,vx,vy)=>t2Nuvola(M.x+x,M.gy+y,M.root.position.z+.6,{n:n||2,r:r||.35,w:.3,vx:vx||0,vy:vy==null?3:vy,d:.8});
Object.assign(MG_B,{
  // il Capofficina s'inceppa: ingranaggi che saltano, sfiati da ogni giuntura, la testa parte come un tappo e la caldaia scoppia
  capo:{D:3.7,f(M,p,u,dt,N){const f=M.f,S=(k,t,v)=>mcS(N,k,t,v,.03,dt),Q=p.snodi.braccioB,Z=p.snodi.gambaB,fase=Math.floor(u*7),ca=u<1.55?1:0,r=k=>((Math.sin(fase*12.9898+k*78.233)*43758.5453)%1+1)%1-.5;
      if(!M.ev.rotto)for(let i=0;i<8;i++)mgUna(M,'z'+i,u,.10+i*.19,()=>{sfx('land');shake(.12);const a=rand(-.9,.9),y=rand(1.4,3.6);mcVap(M,a,y,2,.30,a*5,2);burst(M.x+a,M.gy+y,0xffc46a,10,6,3,.6,M.root.position.z+.5);if(audioOk())note(300+i*70,{dur:.05,vol:.03,type:'square'});});
      const gi=moE(1.0,1.5,u),g=S('gi',gi*.95+(ca?Math.abs(r(9))*.35:0),4);let y=0;p.legs.forEach((l,i)=>{const h=-g*(i?.60:.45),k=g*1.15;l.rotation.set(h,0,(i?1:-1)*.10*g);Z[i][0].rotation.set(k,0,0);y=Math.max(y,.52*Math.cos(h)+.73*Math.cos(h+k));});p.body.position.y=y-1.25+Math.sin(M.t*70)*.012*ca;
      if(!M.ev.scoppio)p.torso.rotation.set(S('to',ca?.10+r(1)*.55:.30,9),-f*.34+S('ty',ca?r(2)*1.1:0,11),S('tz',ca?r(3)*.35:0,8));
      if(!M.ev.testa)p.head.rotation.set(S('hx',r(4)*.8,14),S('hy',r(5)*2.6,18),S('hz',r(6)*.6,14));
      p.arms.forEach((a,i)=>{if(M.ev['br'+i])return;const d=i?1:-1;a.rotation.set(S('a'+i,ca?-.6+r(7+i)*2.4:-.2,14),0,d*S('q'+i,ca?.25+Math.abs(r(11+i))*.8:.1,9));Q[i][0].rotation.set(S('g'+i,ca?-.5+r(13+i)*1.2:-.1,14),0,0);});
      const via=(o,v,r_,g_)=>{mgStacca(M,o,v,r_,g_);M.pz[M.pz.length-1].peso=1;};
      mgUna(M,'br1',u,1.28,()=>{via(p.arms[1],[-f*1.6,3,1.1],.46,[0,0]);mgCorica(M,-f,.3);mcVap(M,-f*1.1,3,4,.4,-f*4,2);sfx('slam');});
      mgUna(M,'testa',u,1.62,()=>{via(p.head,[f*1.4,17,.8],.62,[7,-f*9]);sfx('boom');shake(.5);burst(M.x,M.gy+3.6,0xffd070,40,9,9,.5,M.root.position.z+.4);for(let i=0;i<4;i++)later(i*.07,()=>mcVap(M,0,3.6,3,.45,0,8));if(audioOk())for(const q of [880,1108,1320])note(q,{dur:.6,vol:.035,type:'square'});});
      mgUna(M,'br0',u,2.0,()=>{via(p.arms[0],[f*1.5,.8,.5],.50,[0,0]);mgCorica(M,f,-.25);sfx('land');});
      mgUna(M,'scoppio',u,2.28,()=>{sfx('boom');sfx('slam');shake(1);G.camPunch=.5;flashLight(M.x,M.gy+2.4,0xffb050,4,.5);burst(M.x,M.gy+2.4,0xffd070,60,13,6,.5,M.root.position.z+.4);burst(M.x,M.gy+2.4,0x5a2018,40,11,6,.9,M.root.position.z+.4);for(let i=0;i<9;i++)mcVap(M,rand(-1,1),rand(1.6,3.2),2,.55,rand(-6,6),rand(2,6));fxRing(M.x,M.gy+.06,0,0xffb45a,5,.6);
        for(let i=0;i<22;i++){const m=new THREE.Mesh(chunkGeo,chunkMat([0x3c4048,0xb5282a,0xd9a24a][i%3]));m.scale.set(rand(.7,1.8),rand(.4,1.4),rand(.4,1));m.position.set(M.x+rand(-.8,.8),M.gy+rand(1.6,3.2),M.root.position.z+rand(0,.6));m.castShadow=true;scene.add(m);G.chunks.push({m,vx:rand(-9,9),vy:rand(5,13),vz:rand(-1,2),rx:rand(-14,14),rz:rand(-14,14),t:0});}
        via(p.torso,[-f*1.2,3.5,0],.95,[0,0]);M.to=M.pz[M.pz.length-1];M.to.q0=p.torso.quaternion.clone();});
      if(M.to){const k=Math.pow(moE(2.28,2.95,u),1.4);M.to.o.quaternion.setFromEuler(gvE.set(0,0,f*1.42*k)).multiply(M.to.q0);p.legs.forEach((l,i)=>mgUna(M,'l'+i,u,2.42+i*.16,()=>via(l,[(i?1:-1)*.8,.6,.3],.36,[0,(i?-1:1)*1.6])));if(u<3.6&&Math.random()<dt*9)mcVap(M,-f*rand(.2,1.4),1.2,1,.26,0,2);}
      M.luce=u>2.3?.0:.4+.6*(r(20)>0?1:0);}},
  // l'Altoforno si spegne: rovescia tutto quello che ha dentro, si raffredda, si crepa e si schianta in avanti
  forno:{D:4.3,f(M,p,u,dt,N){const f=M.f,m=(k,t,q,z)=>moM(N,k,t,q,z,dt),Q=p.snodi.braccioH,Z=p.snodi.gambaB,ru=moE(0,.35,u)*(1-moE(.70,1.05,u)),ve=moE(.85,1.2,u)*(1-moE(2.1,2.5,u)),fr=moE(1.5,3.0,u),ca=Math.pow(moE(2.65,3.35,u),1.9);
      p.body.rotation.y=f*Math.PI/2*lerp(.60,.86,moE(2.3,3,u));const gi=.35*ru+.65*moE(.9,1.4,u);let y=0;p.legs.forEach((l,i)=>{const h=-gi*(i?.6:.45),k=gi*1.1;l.rotation.set(h,0,(i?1:-1)*.10*gi);Z[i][0].rotation.set(k,0,0);y=Math.max(y,.52*Math.cos(h)+.73*Math.cos(h+k));});p.body.position.y=y-1.25+m('y',0,12,.3)*.3;
      const tr=Math.sin(M.t*46)*.014*(ru+moE(2.2,2.6,u)*(1-ca));p.torso.rotation.set(m('to',-.26*ru+.34*ve+.18*fr,7,.4)+tr,tr,tr);p.head.rotation.set(-.12*ru+.10*fr,0,Math.sin(M.t*31)*.02*ru);const j=p.fornace&&p.fornace.j,ap=m('ja',.72*ru+.85*ve+.55*fr,9,.35);if(j){j.rotation.x=ap;j.position.y=1.06-ap*.16;}
      p.arms.forEach((a,i)=>{const d=i?1:-1;a.rotation.set(m('a'+i,-1.9*ru-.55*ve-.10*fr-ca*1.1,6,.4),0,d*m('z'+i,.75*ru+.35*ve+.10,6,.45));Q[i][0].rotation.set(m('g'+i,-.9*ru-.15*ve,6,.4),0,0);});
      mgUna(M,'rug',u,.25,()=>{sfx('roar');shake(.7);for(let i=0;i<9;i++)later(i*.05,()=>{burst(M.x+rand(-.5,.5),M.gy+4.3,i%2?0xff6a1e:0xffc04a,8,5,12,.1,M.root.position.z);});});
      // la colata: il metallo esce dalla bocca e si allarga davanti (solo da vedere, non brucia)
      if(ve>.3&&u<2.2){if(Math.random()<dt*70)burst(M.x+f*rand(1.0,1.5),M.gy+rand(.9,1.5),Math.random()<.5?0xff6a1e:0xffd070,3,2,-1,1,M.root.position.z+.5);}for(const [i,t] of [1.05,1.35,1.7].entries())mgUna(M,'c'+i,u,t,()=>{fonPozza(M.x+f*(1.7+i*.75),1.0+i*.35,3.2-i*.3,0);sfx('orb');burst(M.x+f*(1.6+i*.6),M.gy+.3,0xff8a2e,16,4,4,.6);});
      mgUna(M,'gin',u,1.3,()=>{mgGiu(M,.5);N.y=[0,-2];});
      const c=p.cvMat;if(c)c.color.setRGB(lerp(1,.50,fr),lerp(1,.50,fr),lerp(1,.56,fr));M.luce=1-fr;for(const [i,t] of [2.05,2.35,2.55].entries())mgUna(M,'k'+i,u,t,()=>{sfx('land');shake(.22);burst(M.x+rand(-.8,.8),M.gy+rand(1.4,3.6),0x9a8a80,16,5,2,.8,M.root.position.z+.6);mcVap(M,rand(-1,1),rand(2,3.6),2,.35,0,2.4);});
      if(u>1.2&&u<2.8&&Math.random()<dt*10)burst(M.x+rand(-.3,.3),M.gy+4.3,0x4a4248,2,1.2,2.5,-.3,M.root.position.z);
      const an=-f*1.36*(ca-Math.max(0,Math.sin(clamp((u-3.35)/.30,0,1)*Math.PI))*.05);M.root.rotation.z=an;M.root.position.y=M.y+Math.sin(Math.min(1.36,Math.abs(an)))*1.05;M.root.position.x=M.x-f*Math.sin(Math.abs(an))*.9;
      mgUna(M,'botto',u,3.32,()=>{mgGiu(M,1.2);sfx('boom');G.camPunch=.6;fxRing(M.x+f*1.4,M.gy+.06,0,0xe8d8c0,5.4,.7);burst(M.x+f*2,M.gy+.4,0x6a5a52,50,10,4,1);for(let i=0;i<6;i++)mcVap(M,f*rand(0,3),.6,2,.5,rand(-2,2),2.6);});}}});
