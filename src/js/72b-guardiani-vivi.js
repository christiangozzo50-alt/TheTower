/* =========================================================
   GUARDIANI SENZA SCHELETRO UMANO: Re Melma, Fungo dell'Abisso, Gargoyle, Imperatore Scorpione, Idra, Occhio, Golem, Drago
   Stesse molle dei mostri piccoli (74c-mostri.js), più lente: ogni gesto si carica, colpisce quando colpisce il gioco e poi pesa.
   Tempi e danni li decidono BOSS_KITS e bDragon: qui si guarda solo lo stato (Wind = carica, e.warn va da 0 a 1; rest/recover = colpo partito).
   Sta prima di 73-entrata-guardiani.js, che somma la sua entrata a queste pose.
   ========================================================= */
// il collo piega a metà e la testa lo segue
const gvA=new THREE.Vector3(),gvE=new THREE.Euler();
function gvCollo(c,rx,ry){if(!c)return;c.j.rotation.set(rx,c.s*ry,0);const qx=c.q.x*c.s;c.h.position.copy(gvA.set(c.h0.x-qx,c.h0.y-c.q.y,c.h0.z-c.q.z).applyEuler(gvE.set(rx,ry,0)));c.h.position.x+=qx;c.h.position.y+=c.q.y;c.h.position.z+=c.q.z;}
const gvSet=(L,n,ax,v)=>{if(n)enPiu(L,n.rotation,ax,v-n.rotation[ax]);};
const MOV_G={
  slimeKing(e,p,A,N,dt,c){const {st,w,tm}=c,aria=!e.onGround,h=st==='hopWind',sp=st==='spitWind',m=(k,t,f,z)=>moM(N,k,t,f,z,dt);
    if(A.aria&&!aria)moSp(N,'q',-Math.min(9.5,3+Math.abs(A.vy||0)*.42));if(!A.aria&&aria)moSp(N,'q',4.5);A.aria=aria;if(aria)A.vy=e.vy;
    if(c.via&&c.da==='spitWind'){moSp(N,'q',-5.5);moSp(N,'rx',7);}else if(c.via&&c.da==='hopWind'&&!aria)moSp(N,'q',6);if(c.colpo){moSp(N,'q',-1.4);moSp(N,'rz',-e.lastDir*1.6);}
    const wk=moE(0,.9,w),q=clamp(m('q',c.br?-.30+Math.sin(tm*3)*.03:aria?clamp(Math.abs(e.vy)*.021-.04,-.03,.30):h?-.40*wk+Math.sin(tm*38)*.012*w:sp?.20*wk+Math.sin(tm*30)*.014*w:Math.sin(tm*2.0)*.045,aria?11:9.5,aria?.45:.15),-.52,.42),sy=1+q,sx=1/Math.sqrt(Math.max(.45,sy));
    const am=m('am',clamp(c.sp/2,0,1),6,.8);p.blobG.scale.set(sx*(1+Math.sin(tm*4.1)*.012),sy*(1+Math.sin(tm*6)*.02*am),sx*(1-Math.sin(tm*4.1+1)*.012));
    p.blobG.rotation.set(m('rx',sp?-.26*wk:h?.06*wk:c.br?.10:0,8.5,.20),0,m('rz',aria?clamp(-e.vx*.018*Math.sign(e.vy||1),-.28,.28):h?-e.face*.05*wk:Math.sin(tm*1.3)*.02,7.5,.18));p.body.rotation.y=m('ry',e.face*(sp?.80:.60),7,.7);p.body.rotation.z=0;
    // la corona non è attaccata: resta indietro, salta e ricade
    if(p.corona){const v=N.q[1];p.corona.position.y=(p.corona.y0==null?(p.corona.y0=p.corona.position.y):p.corona.y0)+Math.max(-.10,m('cy',clamp(-v*.16,-.05,.75),15,.32));p.corona.rotation.set(m('cx',clamp(-N.rx[1]*.05,-.3,.3)+(c.br?.18:0),9,.22),0,m('cz',clamp(-N.rz[1]*.07,-.35,.35)+clamp(-e.vx*.012,-.15,.15),8,.20));}},
  fungusKing(e,p,A,N,dt,c){if(!p.cap)return;const {st,w,tm}=c,sp=st==='spitWind',h=st==='hopWind',vo=st==='volleyWind',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.6:z,dt),am=m('am',clamp(c.sp/1.2,0,1),7);A.u=(A.u||0)+dt*(.35+c.sp*.42)*(am>.03?1:0);const F=6.283*A.u,sa=Math.abs(Math.sin(F)),la=Math.sin(F);
    if(c.via){if(c.da==='spitWind'){moSp(N,'q',2.4);moSp(N,'cs',-3.6);moSp(N,'cy',2.2);}else if(c.da==='hopWind'){moSp(N,'q',-6.5);moSp(N,'cy',-3);moSp(N,'cs',5);}else{moSp(N,'be',7);moSp(N,'cx',3);}}
    if(c.colpo){moSp(N,'cx',-c.verso*2);moSp(N,'be',-c.verso*1.2);}if(am>.3&&A.sa>.25&&sa<.25){moSp(N,'q',-1.7);moSp(N,'cy',-.8);}A.sa=sa;
    const wk=moE(0,.88,w),pul=(sp?Math.sin(e.t*24)*.022:0)*wk,q=clamp(m('q',c.br?-.12:sp?-.17*wk:h?.13*wk:Math.sin(tm*1.5)*.016,11,.22),-.32,.24),gonf=sp?.09*wk:0;
    p.g.scale.set(1-q*.5+gonf+pul,1+q,1-q*.5+gonf+pul);p.g.position.y=sa*.075*am+m('gy',h?.13*wk+Math.sin(tm*40)*.006*w:0,h?9:30,.8);p.g.rotation.set(m('rx',.06*am,6),0,la*.075*am+(c.br?Math.sin(tm*2)*.04:0));p.body.rotation.y=m('ry',e.face*(vo||c.rip&&c.da==='volleyWind'?.95:.62),6,.8);
    // il gambo si piega a metà e il cappello lo segue in ritardo
    const be=clamp(m('be',vo?-.52*wk:c.br?.20:Math.sin(tm*1.1)*.05,8,.26),-.7,.52),bz=m('bz',-la*.10*am+Math.sin(tm*.9)*.05,6,.35),J=p.snodi&&p.snodi.gambo&&p.snodi.gambo[0];if(J)J[0].rotation.set(be,0,bz);
    gvA.set(0,.64,0).applyEuler(gvE.set(be,0,bz));p.cap.position.set(gvA.x,.46+gvA.y+clamp(m('cy',h?.03*wk:sp?-.05*wk:0,13,.22),-.14,.2),gvA.z);
    const cs=clamp(m('cs',sp?.19*wk:vo?-.05*wk:0,12,.24),-.15,.32)+pul*1.5;p.cap.scale.set(1+cs,1-cs*.5,1+cs);p.cap.rotation.set(be*.9+m('cx',vo?-.14*wk:c.br?.06:0,7,.24),0,bz+m('ch',la*.10*am,6,.25)+Math.sin(tm*1.3)*.025);
    const f=p.snodi&&p.snodi.fila&&p.snodi.fila[0];if(f)f[0].rotation.set(m('fx',-be*.7-clamp(c.vf*.04,-.2,.2),5,.25)+Math.sin(tm*1.7)*.05,0,m('fz',-bz-la*.10*am,5,.22)+Math.sin(tm*1.4+1)*.05);},
  gargoyleLord(e,p,A,N,dt,c){const {st,w,vf,vy,tm}=c,di=st==='diveWind',pi=st==='pillarsWind',vo=st==='volleyWind',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.7:z,dt),wk=moE(0,.85,w),n=e.mv&&e.mv.n,pic=c.rip&&n==='Picchiata di pietra'&&A.via&&e.t<.70,terra=st==='posaB'||c.br||e.y<.75&&!pic;
    // la picchiata si vede davvero: negli ultimi istanti piomba sul segno a terra, dove il gioco la fa cadere
    if(pic){const q=(G.warns||[]).find(o=>o.w===3&&!o.done);A.tx=q?q.x:A.tx;const k=Math.pow(moE(.44,.72,e.t),1.6);if(A.tx!=null){p.root.position.x=lerp(e.x,A.tx,k);p.root.position.y=lerp(e.y+.7*moE(0,.4,e.t),.4,k);}}else A.tx=null;
    if(A.pic&&!pic){moSp(N,'q',-6);moSp(N,'rx',2);}A.pic=pic;if(e.landT>0&&!(A.lt>0))moSp(N,'q',-5);A.lt=e.landT;if(c.via&&c.da==='volleyWind'){moSp(N,'b',-9);moSp(N,'q',3);}if(c.via&&c.da==='pillarsWind')moSp(N,'b',-7);if(c.colpo)moSp(N,'rx',-1.4);
    const te=m('te',terra?1:0,6),pc=m('pc',pic?1:0,14),ch=m('ch',vo?wk:0,9),amp=m('amp',terra?.05:pic?.06:di||vo?.25:pi?.35:1,7),b=m('b',terra?.50:pic?1.05:di?.95:pi?.80:vo?.30:.18,pic?14:8,.5),fr=m('fr',di?3:terra?.5:1.05+clamp(vy*.10,-.25,.7),5);
    const r=MO_AL.ali(p,A,dt,fr,amp,b,{y:.75*te+.85*pc+1.25*ch,p1:.95*te+.35*pc+.75*ch,p2:.75*te+.25*pc+.55*ch,g1:.35*te+.5*pc+.95*ch,g2:.30*pc+.65*ch,x:0});
    const an=terra?Math.sin(tm*4.2)*.022:0,q=clamp(m('q',terra?-.05:0,11,.25),-.28,.16)+an;p.g.scale.set(1-q*.5,1+q,1-q*.5);p.g.position.y=(1-te)*(m('gy',-r.s0*.10*amp,14,.7)+Math.sin(tm*1.2)*.04);
    p.body.rotation.set(m('rx',pic?(e.t<.42?-.45:.72):di?-.40*wk:pi?-.24*wk:vo?.26*wk:st==='posaB'||c.br?.26:terra?.12:.08+clamp(vf*.05,-.22,.32),pic||c.rip&&terra?13:6,.6),m('ry',e.face*(pic?1.05:.78),6),m('rz',clamp(-e.vx*.022,-.2,.2)*(1-te),5));
    if(p.head)p.head.rotation.set(m('hx',pic?-.30:di?-.30*wk:pi?-.45*wk:vo?.35*wk:c.rip&&e.t<.3?-.25:st==='posaB'||c.br?.42+Math.sin(tm*4.2-.6)*.06:-.03,8,.55),Math.sin(tm*.8)*.18*(terra||pic?.4:1),0);
    const J=p.snodi&&p.snodi.codaG&&p.snodi.codaG[0];if(J)J.forEach((j,i)=>j.rotation.set(m('t'+i,(pic?-.30:di?.22*w:terra?.10:clamp(vy*.025,-.22,.22))+Math.sin(tm*1.7-i*.9)*.09,8-i*1.4,.32),Math.sin(tm*1.2-i*.8)*(.15+.05*i)+m('tl'+i,-e.vx*e.face*.018,6-i,.35),0));},
  scorpionKing(e,p,A,N,dt,c){const {st,w,vf,tm}=c,sp=st==='spitWind',sw=st==='swipeWind',sk=st==='swipe',h=st==='hopWind',aria=!e.onGround,m=(k,t,f,z)=>moM(N,k,t,f,z==null?.6:z,dt),v=vf/2.4,am=m('am',!aria&&!sk?clamp(c.sp/1.1,0,1):0,10);A.u=(A.u||0)+dt*v/.70;const F=12.566*A.u,wk=moE(0,.85,w),fr=c.rip&&c.da==='spitWind'?1-moE(.16,.5,e.t):0;
    if(A.aria&&!aria){moSp(N,'y',-3);moSp(N,'rx',1.2);}A.aria=aria;if(c.colpo)moSp(N,'y',-.6);
    const y=clamp(m('y',c.br?-.20:h?-.17*wk:sp?-.05*wk:sw?-.05*wk:Math.sin(tm*1.6)*.012,12,.34),-.26,.12),gy=y+Math.abs(Math.sin(F))*.018*am,rx=m('rx',aria?clamp(-e.vy*.022,-.42,.20):h?-.14*wk:sp?.10*wk:sw?-.10*wk:sk?.07:0,9,.5);
    p.g.position.set(0,gy,m('z',sw?-.20*wk:sk?.22:h?-.06*wk:0,sk?20:7,.5));p.g.rotation.set(rx,Math.sin(F*.5)*.05*am,Math.sin(F*.5+.7)*.03*am);p.g.scale.setScalar(1);p.body.rotation.y=m('ry',e.face*1.05,6,.8);const av=m('av',aria?1:0,11);
    moZampe(p,A,A.u,am,{J:p.snodi&&p.snodi.zampaS,fasi:[0,.5,.5,0,.05,.55],R:.86,passo:.20,alza:.18,giu:-gy*(1-av),apri:.16*av+(c.br?.12:0),piega:.22*av,dz:i=>av*[.30,.02,-.34][i>>1],su:i=>(rx*[.40,.02,-.38][i>>1])*(1-av)+(h?Math.sin(tm*34+i)*.008*w:0)+(am<.2&&!aria?Math.max(0,Math.sin(tm*.9+i*2.1)-.88)*.9:0)});
    // la coda: si arma, frusta (il veleno parte in quell'istante), poi dondola
    const J=p.snodi&&p.snodi.coda&&p.snodi.coda[0],q=(i,a)=>Math.sin(tm*1.25-i*.7)*a;p.tail.rotation.set(m('c0',c.br?.34:fr?.55*fr:sp?-.46*wk:aria?-.25:sk?-.14:q(0,.05)+.04*Math.sin(F)*am,fr?24:7,fr?.6:.28),Math.sin(tm*.9)*.09,0);
    if(J)J.forEach((j,i)=>j.rotation.set(m('c'+(i+1),c.br?[.34,.22,.10][i]:fr?[.40,.12,-.50][i]*fr:sp?[-.26,-.14,.34][i]*wk:aria?-.10:q(i+1,.06),fr?22-i*3:6.5-i*.7,fr?.55:.26),0,Math.sin(tm*1.0-(i+1)*.6)*.06));
    // chele: aperte e tirate indietro, poi una dopo l'altra (il secondo colpo del gioco arriva subito dopo il primo)
    const due=c.rip&&c.da==='swipe'&&e.t<.34;p.claws.forEach((g,i)=>{const d=i?1:-1,k=q(i*2,.05),io=sk&&i===1||due&&i===0;if(!g.z0)g.z0=g.position.z;g.position.z=g.z0+m('cz'+i,sw?-.18*wk:io?.34:0,io?26:8,.5);g.rotation.set(m('cu'+i,c.br?.16:sw?-.48*wk:io?.04:h?-.2*wk:aria?-.35:-.04+k,io?22:7,.5),d*m('ca'+i,sw?.78*wk:io?-.26:.08+k,io?25:7,.42),0);
      const j=p.snodi&&p.snodi.chela&&p.snodi.chela[i]&&p.snodi.chela[i][0];if(j)j.rotation.set(0,m('cg'+i,sw?-.80*wk:io?.34:-.10-k,io?25:8,.42),0);});},
  salamanderKing(e,p,A,N,dt,c){const {st,w,vf,tm}=c,vo=st==='volleyWind',sl=st==='slamWind',dw=st==='dashWind',da=st==='dash',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.6:z,dt),wk=moE(0,.85,w),v=vf/2.4,am=m('am',clamp(c.sp/1.4,0,1),10);A.u=(A.u||0)+dt*v/(da?1.15:.62);const F=6.283*A.u,s=Math.sin(F);
    const fuoco=c.rip&&c.da==='volleyWind'&&e.mv&&e.mv.n==='Tre fiammate',nf=e.hp<e.maxHp*.5?3:2,tf=fuoco&&e.t<nf*.45-.12?e.t%.45:9,sputa=tf<.24;if(fuoco&&tf<(A.tf==null?9:A.tf)){moSp(N,'z',1.6);moSp(N,'n0',3);moSp(N,'n1',3);moSp(N,'n2',3);}A.tf=fuoco?tf:null;
    if(c.via&&c.da==='slamWind'){moSp(N,'y',-3.4);moSp(N,'rx',2.6);}if(c.colpo)moSp(N,'rx',-.6);
    // si alza sulle zampe dietro e ricade: il perno sono le zampe posteriori
    const rx=clamp(m('rx',c.br?.06:sl?-.42*wk:vo?-.12*wk:dw?-.05*wk:da?.05:0,c.via||c.rip&&e.t<.3?20:7,.42),-.55,.14),y=clamp(m('y',c.br?-.15:dw?-.08*wk:Math.sin(tm*1.8)*.008,11,.4),-.18,.08)+Math.abs(s)*(da?.05:.012)*am;
    p.g.position.set(0,y-.38*Math.sin(rx),m('z',vo?-.12*wk:dw?-.24*wk:da?.15:0,da?16:7,.5));p.g.rotation.set(rx,s*(da?.05:.10)*am,Math.cos(F)*.035*am);const go=m('go',vo||sl?.07*wk:0,8,.4)+Math.sin(tm*1.8)*.010;p.g.scale.set(1+go,1+go,1);p.body.rotation.y=m('ry',e.face*1.0,6,.8);
    const fa=da?[0,.15,.5,.65]:[0,.5,.5,0];p.legs.forEach((g,i)=>{const d=i%2?1:-1,q=((A.u+fa[i])%1+1)%1,k=q<.6?1-2*q/.6:-1+2*moE(.6,1,q),su=q<.6?0:Math.sin(Math.PI*(q-.6)/.4),dav=i<2;g.rotation.set(-rx*(dav?.2:1),-d*k*(da?.70:.48)*am,d*(su*.5*am+(c.br?.45:0)+(dav?clamp(-rx*1.3,0,.6):0)));});
    // tre colli, ognuno per conto suo: serpeggiano, si tirano indietro, scattano
    const L=p.colli||[];p.heads.forEach((h,i)=>{const f=tm*1.25+i*2.1,mor=da?Math.max(0,Math.sin(e.t*16.7-i*2.09)):0,nx=m('n'+i,c.br?.55+.08*Math.sin(tm*3+i):vo?-.55*wk:sl?-.38*wk:dw?-.34*wk:da?.10+.42*mor:sputa?.24:Math.sin(f)*.14,da?20:sputa?16:7,.45),ny=m('m'+i,(i===0?-1:i===2?1:0)*(vo?.16*wk:sputa?-.10:0)+Math.sin(f*.8+1)*.16,6,.6);
      gvCollo(L[i],nx,ny);const te=m('h'+i,c.br?.25:vo?.30*wk:sl?-.10*wk:da?-.35*mor:sputa?-.05:Math.sin(f-.9)*.10,da?20:9,.5);h.rotation.set(nx*.35+te,ny*.6+Math.sin(f*.7)*.08,Math.sin(f*.9)*.05);
      const j=h.children.find(q=>q.isGroup&&Math.abs(q.position.y+.08)<.01);if(j)j.rotation.x=m('j'+i,sputa?.62:da?.10+.62*Math.max(0,Math.sin(e.t*16.7-i*2.09+1.2)):vo?.16*wk:sl?.40*wk:.04+.05*Math.max(0,Math.sin(f*1.3)),sputa||da?26:9,.5);});
    const J=p.snodi&&p.snodi.codaL&&p.snodi.codaL[0],on=i=>Math.sin(F-1.0-i*.8)*(.20+.05*i)*am+Math.sin(tm*1.4-i*.75)*.13*(1-am);p.tail.rotation.set(m('tx',c.br?-.10:sl?-rx*.7+.10:vo||dw?.36*wk:.05,7,.4),on(0),0);if(J)J.forEach((j,i)=>j.rotation.set(m('tx'+i,c.br?-.06:sl?.10*wk:vo||dw?.22*wk:.03,7-i,.32),on(i+1),0));},
  eyeLord(e,p,A,N,dt,c){const {st,w,vf,vy,tm}=c,fw=st==='fireWind',fi=st==='fire',ri=st==='ringWind',or=st==='orbsWind',m=(k,t,f,z)=>moM(N,k,t,f,z==null?.65:z,dt),wk=moE(0,.8,w),terra=st==='posaB'||c.br,anelli=c.rip&&c.da==='ringWind'&&e.t<1.5;
    if(c.via){moSp(N,'te',c.da==='ringWind'?5:3);moSp(N,'z',-1.6);moSp(N,'ir',3);}if(e.landT>0&&!(A.lt>0))moSp(N,'q',-3);A.lt=e.landT;if(c.colpo)moSp(N,'rz',e.lastDir*2);
    const ey=e.y+2.2,mira=fi?Math.atan2(ey,Math.max(.4,16*e.t)):clamp(Math.atan2(ey-(P.y+1),Math.max(2,Math.abs(P.x-e.x)))*.7,-.45,.5);   // lo sguardo segue il raggio che corre sul pavimento
    const tr=fw?Math.sin(tm*52)*.02*w*w:fi?Math.sin(tm*60)*.012:0;p.g.position.set(tr,2.2+m('gy',terra?-.62:fw?.18*wk:0,5,.6)+Math.sin(tm*(terra?2.6:1.4))*(terra?.03:.12),m('z',fw?-.22*wk:fi?-.12:0,9,.4));
    p.g.rotation.set(fi?m('rx',mira,22,.8):m('rx',terra?.30:mira,5,.6),0,m('rz',clamp(-e.vx*.035,-.22,.22)+Math.sin(tm*.9)*.05,5,.28));p.body.rotation.y=m('ry',e.face*(fi||fw?1.0:.80),6,.8);const q=m('q',fw?-.05*wk:or?.06*wk:terra?-.04:0,10,.28);p.g.scale.set(1-q*.5,1+q,1-q*.5);
    const guiz=Math.max(0,Math.sin(tm*.61)*Math.sin(tm*1.7)-.86)*4;p.iris.scale.setScalar(clamp(m('ir',fw?lerp(1,.50,wk):fi?1.32+Math.sin(tm*44)*.05:or?1+.42*wk:terra?.80:1,fw?9:12,.4),.4,1.6));if(p.iris.x0==null)p.iris.x0=p.iris.position.x;p.iris.position.x=p.iris.x0+(fw||fi?0:Math.sin(tm*.7)*.07+guiz*.05);
    // gli anelli accelerano quando la mossa è la loro
    A.gi=(A.gi||0)+dt*m('vg',ri?2+9*wk:anelli?9:fw?-3*wk:terra?-.4:.2,5,.8);(p.rings||[]).forEach((g,i)=>{g.rotateX((i%2?1:-1)*A.gi*(.8+i*.25));g.scale.setScalar(1+m('ra'+i,ri?-.10*wk:anelli?.12:0,9,.35));});
    const te=m('te',terra?.95:ri?.85*wk:fw?.70*wk:fi?-.12:or?.35*wk:.08,7,.26),L=(p.snodi&&p.snodi.tent)||[],vx=m('vx',clamp(-vf*.045,-.4,.4),4.5,.4),vv=clamp(-vy*.05,-.25,.35);
    (p.tent||[]).forEach((g,i)=>{const a=i/p.tent.length*TAU,o=Math.sin(tm*1.5+i*1.1)*.10,f=te*.62+o+.04;g.rotation.set(-(f+vv)*Math.sin(a)+vx,0,(f+vv)*Math.cos(a));(L[i]||[]).forEach((j,k)=>j.rotation.set(Math.cos(tm*1.5+i*1.1-k*.8)*.10,0,te*(.28-.20*k)*(terra?.7:1)+Math.sin(tm*1.5+i*1.1-(k+1)*.85)*(.16+.05*k)+vv*.5));});},
  golem(e,p,A,N,dt,c){if(!p.gomiti||p.gomiti.length<2)return;const {st,w,tm}=c,n=e.mv&&e.mv.n,sl=st==='slamWind',ca=st==='chargeWind',vo=st==='volleyWind',air=st==='slamAir',cor=st==='charge',ve=n==='Vento della vetta',giuW=1-moE(.84,1,w)*.8,m=(k,t,f,z)=>moM(N,k,t,f,z==null?.65:z,dt),wk=moE(0,.62,w),su=c.rip?1-moE(.22,.75,e.t):0;
    // il Terremoto batte tre volte: fra un colpo e l'altro le braccia risalgono
    if(e.landT>0&&(!(A.lt>0)||e.landT>A.lt+.05)){A.tq=0;moSp(N,'y',-2.6);moSp(N,'to',1.5);}else A.tq=(A.tq==null?9:A.tq)+dt;A.lt=e.landT;const te=n==='Terremoto'&&c.rip&&e.t<1.3,ri=te&&e.t<1.15?moE(.12,.34,A.tq)*(1-moE(.47,.58,A.tq)):0;
    if(c.via&&(c.da==='slamWind'||c.da==='volleyWind'&&!ve)){moSp(N,'y',-2.4);}if(c.colpo)moSp(N,'to',-.35);
    const am=m('am',!air&&e.onGround?clamp(c.sp/1.1,0,1):0,8),cy=cor?3.4:2.05;A.u=(A.u||0)+dt*c.vf/cy;const F=6.283*A.u,s=Math.sin(F),co=Math.cos(F),pa=Math.floor(A.u*2);if(am>.5&&pa!==A.pa&&!G.bi){burst(e.x+e.face*.5,e.y+.1,0xb9ad98,4,2.4,.8);if(!SETTINGS.calm)shake(.06);}A.pa=pa;
    const gi=m('gi',c.br?1:sl?.42*wk:ca?.30*wk:air?.5:su*(c.da==='chargeWind'?.2:.85)+(te?.55*(1-ri):0),c.rip&&e.t<.25?20:8,.55);   // quanto piega le ginocchia
    let giu=0;p.legs.forEach((l,i)=>{const f=F+(i?Math.PI:0),h0=Math.sin(f)*-.42*am,k0=Math.max(0,Math.cos(f))*-1*0+Math.max(0,-Math.cos(f)*0+Math.sin(f+2.2))*.75*am,h=h0-gi*.62+(i?-.10:.10)*gi,k=k0+gi*1.15;l.rotation.x=h;p.ginocchi[i].rotation.x=k;l.rotation.z=(i?1:-1)*.10*gi;const L=.50*Math.cos(h)+.75*Math.cos(h+k);giu=Math.max(giu,L);});
    p.body.position.y=(giu-1.25)*(air?.4:1)+m('y',0,15,.4)*.35+(am>.05?Math.abs(co)*-.03*am:0);p.body.scale.setScalar(1);p.body.rotation.z=co*.045*am;
    const to=m('to',c.br?.42:sl?-.34*wk:ca?-.18*wk:vo?(ve?-.30*wk:-.16*wk):air?(e.vy>0?-.35:.50):cor?.48:c.rip&&c.da==='slamWind'?(te?.52-.70*ri:.55*su):c.rip&&c.da==='chargeWind'?-.30*su:c.rip&&c.da==='volleyWind'?(ve&&e.t<1.5?.30:.38*su):.05+Math.sin(tm*1.3)*.022+.05*am,c.rip&&e.t<.25||te&&A.tq<.12?19:7,.5);
    p.torso.rotation.set(to,-e.face*.30+s*.13*am+m('ty',vo&&!ve?-.42*wk:c.rip&&c.da==='volleyWind'&&!ve?.34*su:0,c.rip&&e.t<.2?20:8,.5),-co*.05*am);
    const petto=ca?Math.sin(e.t*24)*moE(.12,.3,w):0,r=Math.sin(tm*1.3-.5)*.04;
    p.arms.forEach((a,i)=>{const d=i?1:-1,mio=i===1;let x=.06+r+(i?-1:1)*s*.34*am,z=.06,g=-.28-.10*am;   // riposo: pugni bassi da gorilla
      if(c.br){x=-.30;g=-.10;}else if(sl){x=-2.75*wk*giuW;z=.22*wk;g=-.28-.55*wk;}else if(ca){x=-.95*wk+(i?1:-1)*petto*.30;z=-.10*wk;g=-.28-1.35*wk+(i?1:-1)*petto*.35;}
      else if(vo&&ve){x=.75*wk;z=.55*wk;g=-.9*wk;}else if(vo){x=mio?-2.6*wk*giuW:.35*wk;z=mio?.25*wk:.12;g=mio?-.9*wk:-.4;}else if(air){x=e.vy>0?-2.8:-1.1;g=e.vy>0?-.5:-.1;z=.15;}else if(cor){x=-.55+(i?1:-1)*s*.5;g=-1.2;}
      else if(c.rip&&c.da==='slamWind'){x=te?lerp(-.86,-2.75,ri):lerp(.05,-.86,su);g=te?lerp(-.10,-.8,ri):lerp(-.28,-.10,su);z=.06;}
      else if(c.rip&&c.da==='chargeWind'){x=lerp(.05,-1.05,su);z=lerp(.06,.95,su);g=lerp(-.28,-.55,su);}
      else if(c.rip&&c.da==='volleyWind'){if(ve){const q=e.t<1.5?1:su;x=lerp(.05,-1.40,q);z=.10+.10*q;g=-.18+Math.sin(tm*30+i)*.03*q;}else{x=lerp(.05,mio?-.92:.40,su);g=lerp(-.28,mio?-.05:-.5,su);}}
      const f=(c.rip&&e.t<.25)||te||w>.84?21:cor?14:w>0?13:8;x-=to*(sl||air?0:.75);a.rotation.set(m('ax'+i,x,f,.55),0,d*m('az'+i,z,f,.6));p.gomiti[i].rotation.set(m('ag'+i,g,f*.85,.45),0,0);});
    p.head.rotation.set(m('hx',c.br?.35:ca?-.30*wk:sl?-.10*wk:c.rip&&c.da==='chargeWind'?-.45*su:ve&&c.rip&&e.t<1.5?-.25:-to*.55,7,.5),Math.sin(tm*.7)*.14*(am<.5&&!w?1:0)-(p.torso.rotation.y+e.face*.30)*.6,0);
    if(p.core)p.core.emissiveIntensity=(e.hp<e.maxHp*.5?2.0:1.3)+Math.sin(tm*4)*.25+(w>0?1.6*wk:0)+su*1.2-(c.br?1.1:0);},
  dragon(e,p,A,N,dt,c){const {st,w,tm}=c,L=A.L,m=(k,t,f,z)=>moM(N,k,t,f,z==null?.6:z,dt),sn=p.snodi||{},wk=moE(0,.85,w),r=(o,ax,v)=>{if(o)enPiu(L,o.rotation,ax,v);},pos=(ax,v)=>enPiu(L,p.g.position,ax,v),posa=st==='posa'&&e.y<.8,terra=posa||c.br||e.phase===2&&!(st==='trans'&&e.y>.2);
    if(e.landT>0&&!(A.lt>0))moSp(N,'y',st==='rest'?-3.2:-2.4);A.lt=e.landT;if(e.tailT>0&&!(A.ct>0)){A.cd=0;moSp(N,'y',-1.6);}A.ct=e.tailT;A.cd=(A.cd==null?9:A.cd)+dt;if(c.colpo)moSp(N,'co',.5);
    if(!terra){      // in volo: si tira indietro e scatta in avanti quando sputa
      const lan=c.rip&&c.da==='fireWind'?1-moE(.12,.45,e.t):0,b=m('b',st==='fireWind'?-.20*wk:st==='meteorWind'?-.30*wk:st==='swoopWind'?-.34*wk:lan?.16*lan:0,lan?17:6,.5);r(p.g,'x',b);pos('z',m('bz',st==='fireWind'?-.35*wk:st==='swoopWind'?-.5*wk:lan?.45*lan:0,lan?15:6,.5));pos('y',m('y',0,9,.4));r(p.neck,'x',m('nk',st==='meteorWind'?-.45*wk:lan?.25*lan:st==='swoop'?.18:0,9,.5)-b*.5);if(lan)r(p.jaw,'x',.5*lan);
      if(st==='trans'&&e.phase===2&&e.y<3.2)p.legs.forEach(l=>r(l,'x',-.55*moE(3.2,.6,e.y)*1));N.im=[0,0];return;}
    const v=e.phase===2?e.vx*e.face:0,am=m('am',clamp(Math.abs(v)/.7,0,1),7);A.u=(A.u||0)+dt*v/1.75;const F=6.283*A.u;
    // la zampata: si impenna sulle zampe dietro e ricade nell'istante del colpo
    const st0=st==='stompWind',im=m('im',st0?-.62*moE(0,.62,w)*(1-moE(.86,1,w)*.55):0,st0&&w<.8?7:24,.55),av=clamp(-im/.5,0,1);
    const bw=st==='breathWind',br=st==='breath',tw=st==='tailWind',ro=st==='roarWind',col=A.cd<.55?1-moE(.20,.55,A.cd):0;
    const gx=im+m('gx',bw?-.13*wk:br?.07:ro?-.14*wk:c.br?.10:posa?.05:0,7,.5);r(p.g,'x',gx);pos('y',-.70*Math.sin(Math.min(0,gx))+m('y',c.br?-.42:posa?-.30:bw?-.05*wk:br?-.10:tw?-.10*wk:0,10,.38)+Math.sin(tm*(posa||c.br?3.6:1.7))*(posa||c.br?.035:.014)+Math.abs(Math.sin(F))*.03*am);pos('z',m('z',bw?-.32*wk:br?.22:st0?-.10*wk:0,br?13:6,.5)+(br?Math.sin(tm*42)*.012:0));
    r(p.g,'y',m('gy',tw?-.34*wk:col?.42*col:0,col?18:7,.5)+Math.sin(F)*.05*am);r(p.g,'z',Math.sin(F)*.035*am);
    // zampe: passo in diagonale, e piegate quanto il corpo è sceso
    const giu=clamp(-(N.y?N.y[0]:0)-0,0,.6);p.legs.forEach((l,i)=>{const f=F+(i===0||i===3?0:Math.PI),dav=i<2,h=-Math.sin(f)*.40*am-(dav?.95*av:0)-gx*(dav?0:1)-giu*(dav?1.1:-.9),k=Math.max(0,Math.sin(f+2.1))*.75*am+(dav?1.15*av:0)+giu*(dav?2.0:-1.5);gvSet(L,l,'x',h);const g=sn.zampa&&sn.zampa[i];if(g)gvSet(L,g[0],'x',k);});
    // coda: si alza sopra la schiena e schianta dietro
    p.tail.forEach((q,i)=>{const su=tw?[.42,.38,.34,.30][i]*moE(0,.6,w)*(1-moE(.84,1,w)):col?[-.12,-.10,.02,.10][i]*col-(e.tailT>0?.5:0):st0?-gx*(i?.10:.55):ro?.10*wk:0;r(q,'x',m('t'+i,su,col||tw&&w>.84?26-i*3:tw?13-i:7-i*.6,col?.6:.45));r(q,'y',m('s'+i,tw?.10*wk*(i%2?1:-1):0,7,.4)+Math.sin(F-1-i*.8)*.08*am);});
    const ci=m('ci',c.br?.55:posa?.40+Math.sin(tm*3.6-.7)*.05:bw?-.28*wk:br?.06:st0?-gx*.6:ro?-.30*wk:0,8,.5)+m('co',0,9,.3);r(p.neck,'x',ci);for(const [a,b] of sn.collo||[]){r(a,'x',ci*.25);r(b,'x',br?Math.sin(e.t*2.8)*.10:0);r(a,'y',br?Math.sin(e.t*3.4)*.07:0);}
    if(p.head)r(p.head,'x',-ci*.65-(posa||c.br?-.15:0)+(ro?-.20*wk:0));r(p.jaw,'x',posa||c.br?.16+.08*Math.sin(tm*3.6):0);
    const al=m('al',ro?-.75*wk:st0?-.60*av:bw?-.22*wk:posa||c.br?.22:0,ro?6:8,.45);for(const q of p.wings)r(q,'x',al);for(const [a,b] of sn.ala||[]){const ap=m('ap',ro?.85*wk:st0?.75*av:bw?.25*wk:posa||c.br?.30:0,7,.5);r(a,'y',-ap*.85);r(b,'y',-ap*.75);}}};
const _seGv=syncEnemy;
syncEnemy=function(e,dt){const p0=e.parts;if(e.type==='boss'&&p0&&p0.mos&&p0.mos.L)enVia(p0.mos.L);const r=_seGv.apply(this,arguments);if(e.type!=='boss')return r;if(T2.on){try{mecGuardiano(e,dt);}catch(x){console.warn('ferro',x);}return r;}const p=e.parts,f=MOV_G[e.arch];if(!f||!MOS.on||T2.on||!p||e.dead||e.pvp!=null||!(dt>0)||e.arch!=='golem'&&!p.cvOk)return r;
  let A=p.mos;if(!A||A.e!==e)A=p.mos={e,N:{},L:[],st:'',da:'',fz:0};const st=e.state||'',rip=st==='rest'||st==='recover',via=rip&&!/^(rest|recover)$/.test(A.st)&&A.st!=='';if(via){A.da=A.st;A.via=/Wind$/.test(A.st);}
  const c={st,w:e.warn>0&&/Wind$/.test(st)?clamp(e.warn,0,1):0,sp:Math.abs(e.vx||0),vf:(e.vx||0)*e.face,vy:e.vy||0,tm:G.time+(e.seed||0),colpo:e.flash>0&&!(A.fz>0),verso:e.lastDir===e.face?-1:1,rip,via,da:A.da,br:e.brk>0||e.stunT>0};A.fz=e.flash;f(e,p,A,A.N,dt,c);A.st=st;return r;};
