/* =========================================================
   MOSTRI PICCOLI: melme, pipistrelli, folletti, spettri, ragni, funghi, gargoyle, scorpioni, salamandre, occhi.
   Non hanno uno scheletro umano: qui ognuno ha i suoi snodi (57-creature-vere.js) e la sua fisica.
   - le posizioni volute passano tutte da una molla: si passa da un gesto all'altro senza scatti, e chi è molle rimbalza
   - le zampe hanno appoggio e passo: a terra restano ferme mentre il corpo va avanti
   - ali, code e tentacoli arrivano in ritardo, un tratto dopo l'altro
   Tempi e colpi li decide sempre 09-xp-bende-nemici.js: qui si guarda solo e.state, e.t, e.warn.
   #mostri-prima nell'indirizzo li riporta com'erano.
   ========================================================= */
const MOS={on:EV.on&&!/mostri-prima/.test(location.hash)};
// molla: f ritmo, z smorzamento (1 si ferma, .2 rimbalza a lungo)
function moM(S,k,tg,f,z,dt){let o=S[k];if(!o)return (S[k]=[tg,0])[0];const n=Math.min(6,Math.max(1,Math.ceil(dt*f/.35))),h=dt/n;for(let i=0;i<n;i++){o[1]=(o[1]+(tg-o[0])*f*f*h)/(1+2*z*f*h);o[0]+=o[1]*h;}return o[0];}
const moSp=(S,k,v)=>{const o=S[k]||(S[k]=[0,0]);o[1]+=v;};      // una spinta
const moE=(a,b,x)=>{const k=clamp((x-a)/(b-a),0,1);return k*k*(3-2*k);};
/* ---------- zampe a coppie ----------
   u: ciclo del passo · fasi: quando tocca a ognuna · R: raggio · passo: mezzo appoggio · giu: di quanto è sceso il corpo · apri: zampe larghe */
function moZampe(p,A,u,amp,o){const J=o.J,n=p.legs.length;for(let i=0;i<n;i++){const s=i%2?1:-1,q=((u+o.fasi[i])%1+1)%1,d=.62;let dz,su;if(q<d){dz=o.passo*(1-2*q/d);su=0;}else{const k=(q-d)/(1-d);dz=o.passo*(-1+2*k*k*(3-2*k));su=Math.sin(Math.PI*k)*o.alza;}
    dz=dz*amp+(o.dz?o.dz(i):0);su=su*amp+(o.su?o.su(i):0)+(o.giu||0);const g=p.legs[i];g.rotation.set(0,-s*Math.asin(clamp(dz/o.R,-.8,.8)),s*(su/o.R*1.15+(o.apri||0)));const j=J&&J[i]&&J[i][0];if(j)j.rotation.set(0,0,-su/o.R*.55-(o.piega||0)-(o.apri||0)*.9);}}
const MO_AL={      // battito d'ali: giù veloce, su più lento e raccolta
  ali(p,A,dt,fr,amp,b,o){A.u=(A.u||0)+dt*fr;const u=A.u,s0=drAla(u),s1=drAla(u-.11),s2=drAla(u-.21),v=(drAla(u-.05)-drAla(u-.13))/.08,su=Math.max(0,v*.13)*amp;
    p.wings.forEach((g,i)=>{const s=i%2?1:-1,J=(p.snodi&&p.snodi.ala||[])[i]||[];g.rotation.set(-.16*v*.1*amp+(o.x||0),s*(o.y||0)+s*.10*Math.max(0,-v*.1)*amp,s*(b+s0*.80*amp));
      if(J[0]){J[0].rotation.set(0,(o.g1||0),(s1-s0)*.60*amp-su*.60-(o.p1||0));J[1].rotation.set(0,(o.g2||0),(s2-s1)*.85*amp-su*.35-(o.p2||0));}});return {s0,v};}};
const MOV_M={
  bat(e,p,A,N,dt,c){const {vf,vy,w,st,tm}=c,wi=st==='wind',di=st==='dive',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.8:z,dt);
    const amp=m('amp',wi?.32:di?.10:1,di?22:11),b=m('b',wi?.95:di?.30:.10,di?20:10),fr=m('fr',wi?6.5:di?2:2.7+clamp(vy*.18,-.5,1.3)+Math.abs(vf)*.10,9);
    const ch=m('ch',di?1:0,di?18:8),r=MO_AL.ali(p,A,dt,fr,amp,b,{y:.95*ch,p1:.55*ch,g1:.70*ch,g2:.55*ch,p2:.2*ch,x:-.25*ch});
    if(A.st==='dive'&&!di)moSp(N,'pi',-9);      // finita la picchiata frena aprendo le ali
    const pi=m('pi',di?clamp(Math.atan2(-vy,Math.max(1,Math.abs(vf))),-.3,1.25):wi?-.55-.12*Math.sin(tm*34)*w:.10+clamp(vf*.05,-.25,.35),di?17:9,.6);
    p.body.rotation.set(pi-c.fl*.7,m('ry',e.face*(di?1.15:.62),10),m('rz',clamp(-e.vx*.04,-.3,.3),7)+Math.sin(tm*1.7)*.05);
    p.body.position.set(0,.06+m('gy',(-r.s0*.075+Math.max(0,-r.v)*.004)*amp+(wi?.10*w:0),26,.7)+Math.sin(tm*2.1)*.05,0);const q=di?.10:0;p.body.scale.set(CV_PIP*(1-q*ch),CV_PIP*(1-q*ch),CV_PIP*(1+1.6*q*ch));},
  slime(e,p,A,N,dt,c){const {tm}=c,aria=!e.onGround,car=!aria&&e.hopT<.30&&!(e.hitstun>0)?1-e.hopT/.30:0;
    if(A.aria&&!aria)moSp(N,'q',-Math.min(13,4+Math.abs(A.vy||0)*.95));if(!A.aria&&aria)moSp(N,'q',5);A.aria=aria;if(aria)A.vy=e.vy;if(c.colpo){moSp(N,'q',-5);moSp(N,'rz',-e.lastDir*5);}
    const q=clamp(moM(N,'q',aria?clamp(Math.abs(e.vy)*.035-.04,-.02,.30):-.42*moE(0,1,car)+Math.sin(tm*2.6)*.035,17,aria?.45:.20,dt),-.55,.55),sy=1+q,sx=1/Math.sqrt(Math.max(.45,sy));
    const rz=moM(N,'rz',aria?clamp(-Math.atan2(e.vx,Math.abs(e.vy)+6)*Math.sign(e.vy||1)*.55,-.6,.6):e.face*.16*moE(0,1,car),13,.24,dt);
    p.blobG.scale.set(sx*(1+Math.sin(tm*5.3)*.012),sy,sx*(1-Math.sin(tm*5.3+1)*.012));p.blobG.rotation.set(0,0,0);p.body.rotation.set(0,moM(N,'ry',e.face*.62,9,.7,dt),rz);p.body.position.x=0;},
  imp(e,p,A,N,dt,c){const {sp,tm}=c,fu=e.state==='fuse',aria=!e.onGround,m=(k,t,f,z)=>moM(N,k,t,f,z==null?.7:z,dt),am=m('am',!aria&&!fu?clamp(sp/3,0,1):0,14);A.u=(A.u||0)+dt*sp/.95;const F=6.283*A.u,s=Math.sin(F),co=Math.cos(F);
    if(A.aria&&!aria)moSp(N,'q',-6);A.aria=aria;if(c.colpo)moSp(N,'q',-4);const q=clamp(m('q',aria?clamp(e.vy*.02,-.1,.18):0,20,.28),-.35,.35),k=fu?moE(0,.75,e.t):0,tr=fu?(.02+.05*k)*Math.sin(tm*62):0,g=1+(fu?.10*Math.abs(Math.sin(e.t*(9+14*k)))+.34*k:0);
    p.g.scale.set(g*(1-q*.5),g*(1+q),g*(1-q*.5));p.g.position.set(tr,Math.abs(co)*.055*am,0);p.g.rotation.set(m('lx',fu?-.16:.05+.20*am+(aria?clamp(-e.vy*.03,-.25,.3):0),12)-c.fl*.5,-s*.16*am,s*.17*am+tr*1.6);p.body.rotation.y=m('ry',e.face*(fu?.45:.95),11);p.body.rotation.z=0;
    p.belly.emissiveIntensity=fu?2+Math.sin(e.t*(30+50*k))*(.6+k):.6;
    p.wings.forEach((a,i)=>{const d=i?1:-1;a.rotation.set(m('ax'+i,fu?-2.5+Math.sin(tm*26+i*2)*.5:aria?-1.9:d*s*1.05*am-.12,18,.6),0,d*m('az'+i,fu?.35:aria?.7:.12+.18*am,14,.6));});
    const J=p.snodi&&p.snodi.piedi;if(J)J.forEach((j,i)=>{const h=F+(i?Math.PI:0),av=Math.sin(h),su=Math.max(0,Math.cos(h));j.position.set(j.x0==null?(j.x0=j.position.x):j.x0,.22+su*.10*am-(aria?.05:0)+(fu?Math.max(0,Math.sin(e.t*30+i*Math.PI))*.07*k:0),av*.17*am);j.rotation.set(-av*.5*am+(aria?.6:0),0,0);});},
  wraith(e,p,A,N,dt,c){const {st,w,tm,vf}=c,wi=st==='wind',da=st==='dash',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.75:z,dt);
    p.g.position.y=m('gy',wi?.16*w:0,8)+Math.sin(tm*1.9)*.10;p.body.rotation.y=m('ry',e.face*(da?1.25:wi?.95:.55),da?16:8);
    const lx=m('lx',da?.60:wi?-.42*moE(0,.7,w):clamp(vf*.07,-.22,.32),da?20:8,.6);p.g.rotation.set(lx-c.fl*.5,0,Math.sin(tm*1.3)*.05);const q=m('q',da?.24:wi?-.10*w:0,14,.5);p.g.scale.set(1-q*.45,1+q,1-q*.45);
    p.cloak.rotation.z=Math.sin(tm*1.6)*.03;
    p.arms.forEach((a,i)=>{const d=i?1:-1,k=Math.sin(tm*1.8+i*1.4);a.rotation.set(m('ax'+i,da?-1.95:wi?-.5-1.7*moE(0,.8,w)+Math.sin(tm*30+i)*.05*w:-.32+k*.14+(i?0:-.25),da?24:9,.55),0,d*m('az'+i,wi?.85*moE(.1,.8,w):da?.10:.12+k*.05,10,.6));});},
  spider(e,p,A,N,dt,c){const {st,w,sp,vf,tm}=c,wi=st==='wind',aria=!e.onGround,web=e.mode==='web',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.7:z,dt);
    if(A.aria&&!aria)moSp(N,'y',-3.6);A.aria=aria;if(c.colpo)moSp(N,'y',-2);if(e.castT>0&&!A.ct)moSp(N,'rx',-6);A.ct=e.castT>0;
    const am=m('am',!aria?clamp(sp/1.6,0,1):0,14);A.u=(A.u||0)+dt*vf/.92;const F=12.566*A.u,wk=wi?moE(0,.75,w):0;
    const y=clamp(m('y',wi?(web?.06:-.20)*wk:Math.sin(tm*2.2)*.012,17,.38),-.30,.16),rx=m('rx',aria?clamp(-e.vy*.055,-.55,.6):wi?(web?.42:-.34)*wk:0,15,.55),gy=y+Math.abs(Math.sin(F))*.022*am;
    p.g.position.set(0,gy,wi&&!web?-.12*wk:0);p.g.rotation.set(rx-c.fl*.35,Math.sin(F*.5)*.05*am,Math.sin(F*.5+.6)*.035*am);p.g.scale.setScalar(1);p.body.rotation.y=m('ry',e.face*1.12,11);
    const av=m('av',aria?1:0,14,.6),al=m('al',wi&&!web?wk:0,12,.6);
    moZampe(p,A,A.u,am,{J:p.snodi&&p.snodi.zampa,fasi:[0,.5,.55,.05,.1,.6,.65,.15],R:.98,passo:.25,alza:.24,giu:-gy*(1-av),apri:.18*av,piega:.20*av,
      dz:i=>{const r=i>>1;return av*[.42,.18,-.24,-.50][r]+al*(r===0?.30:r===3?-.10:0);},su:i=>{const r=i>>1;return al*(r===0?.42+Math.sin(tm*22+i)*.05:0)+av*(.10+.10*(r===0?1:0))-rx*[.45,.18,-.10,-.42][r]*(1-av)*-1+(r===0&&!wi&&!aria&&am<.2?Math.max(0,Math.sin(tm*1.1+i*2.2)-.86)*.9:0);}});},
  fungus(e,p,A,N,dt,c){if(!p.cap)return;const {st,w,sp,tm}=c,wi=st==='wind',puff=e.mode==='puff',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.6:z,dt),am=m('am',clamp(sp/.7,0,1),8);A.u=(A.u||0)+dt*(.6+sp*.75)*(am>.03?1:0);const F=6.283*A.u,sa=Math.abs(Math.sin(F)),lato=Math.sin(F);
    if(e.castT>0&&!A.ct){moSp(N,'q',4);moSp(N,'cy',2.6);moSp(N,'cs',-4.5);}A.ct=e.castT>0;if(c.colpo){moSp(N,'q',-3);moSp(N,'cx',-c.verso*7);}
    if(am>.3&&A.sa>.25&&sa<.25)moSp(N,'q',-1.6);A.sa=sa;      // ogni saltello ricade col suo peso
    const wk=wi?moE(0,.85,w):0,pul=wi?Math.sin(e.t*(puff?26:15))*.035*wk:0,q=clamp(m('q',wi?-(puff?.16:.24)*wk:Math.sin(tm*1.9)*.018,14,.24),-.32,.24);
    p.g.scale.set(1-q*.5+(puff?.16*wk:0)+pul,1+q,1-q*.5+(puff?.16*wk:0)+pul);p.g.position.y=sa*.10*am;const rz=lato*.11*am;p.g.rotation.set(m('rx',.10*am-(wi?.10*wk:0),7)-c.fl*.2,0,rz);
    const cs=clamp(m('cs',wi?(puff?.34:.20)*wk:0,15,.26),-.20,.5)+pul*1.4,h=m('h',lato*.16*am,7,.28),cx=m('cx',am*.10,8,.25);
    p.cap.scale.set(1+cs,1-cs*.45+Math.max(0,-cs)*.5,1+cs);p.cap.position.y=1+clamp(m('cy',wi?-.06*wk:0,16,.24),-.2,.22);p.cap.rotation.set(cx,0,h-rz+Math.sin(tm*1.4)*.03);p.body.rotation.y=m('ry',e.face*.6,7,.8);},
  gargoyle(e,p,A,N,dt,c){const {st,w,vf,vy,tm}=c,wi=st==='wind',di=st==='dive',pe=st==='perch',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.75:z,dt);
    if(pe&&A.st!=='perch')moSp(N,'q',-6.5);if(c.colpo)moSp(N,'rx',-3);const des=pe?moE(.95,1.3,e.t):0;      // prima di ripartire riapre le ali
    const te=m('te',pe?1-des:0,9),pi=m('pi',di?1:0,20),amp=m('amp',pe?.03+.4*des:di?.05:wi?.22:1,9),b=m('b',pe?.62-.3*des:di?1.02:wi?.98:.16,di?18:9),fr=m('fr',wi?4.2:pe?1+3*des:1.55+clamp(vy*.12,-.3,.9),7);
    const r=MO_AL.ali(p,A,dt,fr,amp,b,{y:.70*te+.80*pi,p1:1.15*te+.35*pi,p2:.95*te+.25*pi,g1:.35*te+.45*pi,g2:.35*pi,x:0});
    const q=clamp(m('q',0,15,.30),-.30,.2);p.g.scale.set(1-q*.5,1+q,1-q*.5);p.g.position.y=(1-te)*(m('gy',-r.s0*.12*amp,18,.7)+Math.sin(tm*1.5)*.05);
    p.body.rotation.set(m('rx',di?.55:wi?-.40*moE(0,.7,w):pe?0:.12+clamp(vf*.06,-.25,.35),di?18:8,.6)-c.fl*.3,m('ry',e.face*(di?1:.82),8),m('rz',clamp(-e.vx*.03,-.22,.22)*(1-te),6));
    if(p.testa)p.testa.rotation.set(m('hx',wi?-.35*w:di?-.35:pe?.30*(1-moE(.25,.7,e.t))-.12:.10,10,.6),Math.sin(tm*.9)*.22*(pe||!wi&&!di?1:0),0);
    const J=p.snodi&&p.snodi.codaG&&p.snodi.codaG[0];if(J)J.forEach((j,i)=>j.rotation.set(moM(N,'t'+i,(di?-.35:pe?.10:clamp(vy*.03,-.25,.25))+Math.sin(tm*2.2-i*.9)*.10,11-i*2,.35,dt),Math.sin(tm*1.6-i*.8)*(.16+.05*i)+moM(N,'tl'+i,-e.vx*e.face*.02,8-i,.4,dt),0));},
  scorpion(e,p,A,N,dt,c){const {st,w,sp,vf,tm}=c,wi=st==='wind',cl=e.mode==='claw',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.65:z,dt),am=m('am',e.onGround?clamp(sp/1.4,0,1):0,14);A.u=(A.u||0)+dt*vf/.78;const F=12.566*A.u,wk=wi?moE(0,.8,w):0,sk=st==='strike',ca=e.castT>0;
    if(c.colpo)moSp(N,'y',-1.6);const y=clamp(m('y',wi?(cl?-.05:-.10)*wk:Math.sin(tm*2)*.01,16,.4),-.2,.1),gy=y+Math.abs(Math.sin(F))*.015*am,rx=m('rx',wi?(cl?-.10:.14)*wk:sk?.06:0,13,.5);
    p.g.position.set(0,gy,m('z',wi&&cl?-.14*wk:sk?.18:0,sk?26:10,.5));p.g.rotation.set(rx-c.fl*.2,Math.sin(F*.5)*.04*am,0);p.g.scale.setScalar(1);p.body.rotation.y=m('ry',e.face*1.1,10);
    moZampe(p,A,A.u,am,{J:p.snodi&&p.snodi.zampaS,fasi:[0,.5,.5,0,.05,.55],R:.86,passo:.21,alza:.17,giu:-gy,su:i=>-rx*[.45,.05,-.35][i>>1]*-1});
    // coda: si carica all'indietro, frusta in avanti sopra la testa, poi ondeggia finché si ferma
    const J=p.snodi&&p.snodi.coda&&p.snodi.coda[0],st2=wi&&!cl?1:0;p.tail.rotation.set(m('c0',ca?.75:st2?-.42*wk:cl&&(wi||sk)?-.18:Math.sin(tm*1.7)*.05+.05*Math.sin(F)*am,ca?30:10,ca?.7:.30),Math.sin(tm*1.1)*.08,0);
    if(J)J.forEach((j,i)=>j.rotation.set(m('c'+(i+1),ca?[.42,.10,-.45][i]:st2?[-.22,-.10,.30][i]*wk:Math.sin(tm*1.7-(i+1)*.7)*.06,ca?27-i*3:9-i,ca?.6:.28),0,Math.sin(tm*1.3-(i+1)*.6)*.05));
    p.claws.forEach((g,i)=>{const d=i?1:-1,k=Math.sin(tm*2.2+i*2);if(!g.z0)g.z0=g.position.z;g.position.z=g.z0+m('cz'+i,wi&&cl?-.16*wk:sk?.30:0,sk?32:11,.5);g.rotation.set(m('cu'+i,wi?(cl?-.42:-.15)*wk:sk?.05:-.05+k*.05,sk?26:10,.5),d*m('ca'+i,wi&&cl?.72*wk:sk?-.22:.06+k*.06,sk?30:10,.45),0);
      const j=p.snodi&&p.snodi.chela&&p.snodi.chela[i]&&p.snodi.chela[i][0];if(j)j.rotation.set(0,m('cg'+i,wi&&cl?-.75*wk:sk?.30:-.10-k*.06,sk?30:11,.45),0);});},
  salamander(e,p,A,N,dt,c){if(!p.head||!p.jaw)return;const {st,w,sp,vf,tm}=c,wi=st==='wind',br=st==='breath',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.65:z,dt),am=m('am',clamp(sp/1.2,0,1),12);A.u=(A.u||0)+dt*vf/.62;const F=6.283*A.u,wk=wi?moE(0,.85,w):0,s=Math.sin(F);
    if(br&&A.st!=='breath')moSp(N,'z',5);if(c.colpo)moSp(N,'z',-3);const tr=br?Math.sin(tm*48)*.012:0;
    p.g.position.set(tr,m('y',wi?.03*wk:br?-.05:0,11),m('z',wi?-.14*wk:br?.08:0,12,.45));p.g.rotation.set(m('rx',wi?-.17*wk:br?.05:0,11)-c.fl*.2,s*.13*am,Math.cos(F)*.04*am);const go=m('go',wi?.12*wk:0,br?18:8,.4)+Math.sin(tm*2)*.008;p.g.scale.set(1+go,1+go*1.2,1);p.body.rotation.y=m('ry',e.face*1.15,9);
    p.head.rotation.set(m('hx',wi?-.62*wk:br?.12+Math.sin(tm*9)*.05:Math.sin(tm*1.6)*.04,br?20:9,.5),-s*.16*am+(am<.2?Math.sin(tm*.8)*.18:0),0);const ap=m('ap',br?.62+Math.sin(tm*40)*.05:wi?.20*moE(.5,1,w):.05+.03*Math.sin(tm*2.4),br?26:10,.5);p.jaw.rotation.x=ap;
    const fa=[0,.5,.5,0];p.legs.forEach((g,i)=>{const d=i%2?1:-1,q=((A.u+fa[i])%1+1)%1,k=q<.6?1-2*q/.6:-1+2*moE(.6,1,q),su=q<.6?0:Math.sin(Math.PI*(q-.6)/.4);g.rotation.set(0,-d*k*.52*am,d*(su*.45*am+(wi?.08*wk:0)));});
    const J=p.snodi&&p.snodi.codaL&&p.snodi.codaL[0],on=i=>Math.sin(F-1.1-i*.85)*(.26+.05*i)*am+Math.sin(tm*1.9-i*.8)*.13*(1-am);p.tail.rotation.set(m('tx',wi?.52*wk:br?.16:.04,9,.4),on(0),0);if(J)J.forEach((j,i)=>j.rotation.set(m('tx'+i,wi?.20*wk:br?.05:.02,9-i,.35),on(i+1),0));},
  eye(e,p,A,N,dt,c){const {st,w,vf,vy,tm}=c,wi=st==='wind',fi=st==='fire',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.7:z,dt),wk=wi?moE(0,.7,w):0;
    if(fi&&e.n>(A.n||0)){moSp(N,'z',-3.4);moSp(N,'ir',5);moSp(N,'te',4);}A.n=fi?e.n||0:0;if(fi&&A.st!=='fire')moSp(N,'te',6);if(c.colpo)moSp(N,'rz',e.lastDir*6);
    const ax=wi||fi?e.ax:P.x,ay=wi||fi?e.ay:P.y+1,mira=clamp(Math.atan2((e.y+.65)-(ay==null?P.y+1:ay),Math.max(1.5,Math.abs((ax==null?P.x:ax)-e.x))),-.7,.8);
    p.g.position.set(wi?Math.sin(tm*52)*.012*w*w:0,.65+Math.sin(tm*1.8)*.10,0);p.body.position.x=-e.face*0;p.g.rotation.set(m('rx',mira,wi?14:6)-c.fl*.4,0,m('rz',clamp(-e.vx*.05,-.25,.25)+Math.sin(tm*1.2)*.05,6,.3));p.body.rotation.y=m('ry',e.face*1.02,8);const z=m('z',wi?-.10*wk:0,17,.32);p.g.position.z=z;const q=m('sq',wi?-.07*wk:0,13,.3);p.g.scale.set(1-q*.5,1+q,1-q*.5);
    const guiz=Math.max(0,Math.sin(tm*.73)*Math.sin(tm*1.9)-.86)*4;p.iris.scale.setScalar(clamp(m('ir',wi?lerp(1,.58,wk)+moE(.82,1,w)*.9:fi?1.25:1,wi?16:12,.35),.45,1.7));p.iris.position.x=wi||fi?0:Math.sin(tm*.9)*.03+guiz*.02;
    const te=m('te',wi?.62*wk:fi?-.10:.06,11,.28),L=(p.snodi&&p.snodi.tent)||[];(p.tent||[]).forEach((g,i)=>{const a=i/p.tent.length*TAU,on=Math.sin(tm*2.1+i*1.1)*.10,f=te*.6+on+.04,vx=clamp(-vf*.05,-.4,.4),vv=clamp(-vy*.04,-.25,.35);g.rotation.set(-(f+vv)*Math.sin(a)+m('vx',vx,6,.4)*1,0,(f+vv)*Math.cos(a));
      (L[i]||[]).forEach((j,k)=>j.rotation.set(Math.cos(tm*2.1+i*1.1-k*.8)*.10,0,te*(.28-.22*k)+Math.sin(tm*2.1+i*1.1-(k+1)*.85)*(.15+.05*k)+vv*.5));});}};
const _seMo=syncEnemy;
syncEnemy=function(e,dt){const r=_seMo.apply(this,arguments),p=e.parts,f=MOV_M[e.type];if(!MOS.on||!f||!p||!p.cvOk||p.fon||e.dead||e.pvp!=null||!(dt>0)||typeof isThief==='function'&&isThief(e))return r;
  if(Math.abs(e.x-P.x)>19)return r;let A=p.mos;if(!A||A.e!==e)A=p.mos={e,N:{},st:e.state,fz:0};
  const st=e.state||'',nuovo=e.flash>0&&!(A.fz>0),stor=e.stunT>0,c={st,w:e.warn>0?clamp(e.warn,0,1):0,sp:Math.abs(e.vx||0),vf:(e.vx||0)*e.face,vy:e.vy||0,fl:Math.max(0,e.flinch||0)/.2,tm:G.time+(e.seed||0)*3,colpo:nuovo,verso:e.lastDir===e.face?-1:1};A.fz=e.flash;
  f(e,p,A,A.N,dt,c);if(stor&&p.body)p.body.rotation.z+=Math.sin(G.time*7+(e.seed||0))*.16;A.st=st;return r;};
const _upMo=update;update=function(dt){_upMo(dt);CV_T.value=G.time%600;};
