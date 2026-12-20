/* =========================================================
   LA FILATRICE (prima eroina della Torre di Ferro, liberata al piano 110)
   - La frusta: il manico è un modello, la corda è viva. A riposo pende, striscia e si arriccia; nel colpo un'onda parte dalla mano
     e corre fino alla punta, come in una frusta vera, e lo schiocco cade quando la punta arriva in fondo.
   - Quattro zampe meccaniche sulla schiena che si muovono da sole (aspetto "La vedova d'acciaio").
   - Mosse: Laccio, Ragnatela di cavi, Telaio impazzito. Famiglio: il Ragnetto a molla.
   Forme: eroi/filatrice<n>, c_filatrice (zampe), c_fruste, c_famiferro (programmi: modelli/ferro_eroi/filatrice.py)
   ========================================================= */
/* ---------- la frusta: modelli e modo di tenerla ---------- */
WMODELS.frusta=[{n:'Frusta di cavo'},{n:'Nerbo',dmg:1.12,cd:1.08,len:.94},{n:'Gatto a tre code',dmg:.95,crit:.05,len:.92},{n:'Catena',dmg:1.06,cd:1.05,len:1.04},{n:'Coda di scorpione',crit:.06,dmg:.96,len:1.02},{n:'Colata',dmg:1.08,len:1.04},{n:'Arco Voltaico',dmg:1.08,len:1.06}];   // le ultime due sono le esclusive (file 96)
WNEW.frusta=[0,1,2,3,4,5,6];
// s: tratto ripetuto · r: spessore in mano e in punta · l: lunghezza di un tratto · gira: un tratto sì e uno no di traverso · n: code
const FRU_T=[{s:'cavo',r:[.034,.019],l:.14},{s:'treccia',r:[.046,.024],l:.15},{s:'treccia',r:[.027,.016],l:.14,n:3},{s:'anello',r:[.040,.034],l:.105,gira:1},{s:'lamella',r:[.048,.028],l:.14},{s:'colata',r:[.046,.034],l:.135,gira:1},{s:'elettro',r:[.044,.030],l:.120}];
const FRU_PAL={5:{acciaio:0x5a4448,acciaio2:0x2c2226,oro:0xc87a3a,cuoio:0x3a2220,gemma:0xff6a1e},6:{acciaio:0xcfe0f0,acciaio2:0x2e4468,oro:0xf0b450,cuoio:0x20304c,gemma:0x7af2ff}};
const fruPal=(v,r,ec)=>{const P_=avPal(r,FRU_PAL[v]?null:ec);if(FRU_PAL[v])return Object.assign(P_,FRU_PAL[v]);if(v===1||v===2){P_.cuoio=[0x5a3424,0x3f6a44,0x2c4690,0x5a2a8a,0xa83226,0x7a1426,0x3a7aa8][r];}return P_;};
WEAPONS.frusta=WMODELS.frusta.map((m,v)=>({name:m.n,desc:'',make(g,K){const r=Math.max(0,RARITY.indexOf(K.R)),D=EV.on&&avPezzo('fruste.manico'+v);
  if(!D){cvCarica('fruste').then(()=>avArrivate('frusta'));mesh(new THREE.CylinderGeometry(.022,.026,.32,8),toon(0x4a3426),0,0,0,g,true);return -.2;}
  const ec=K.gem?K.gem.color.getHex():null,pal=fruPal(v,r,ec),k='fr'+v+r+'|'+ec,G_=g;avMesh(D,pal,k,g);g.userData.vera=1;g.userData.vero={};g.userData.lama=D.lg;
  const T=FRU_T[v],F=g.userData.fru={g,G_,v,T,pal,k,code:[],L:1.6,viva:0,r},rot=new THREE.Group();g.add(rot);avMesh(avPezzo('fruste.rotolo'+v),pal,k,rot);rot.position.y=-.02;rot.rotation.y=Math.PI/2;F.rot=rot;g.userData.tipZ=0;return -.2;}}));
// la corda: N punti che seguono la fisica o il colpo, e sopra i tratti d'acciaio
const FRU_N=17,fruA=new THREE.Vector3(),fruB=new THREE.Vector3(),fruC=new THREE.Vector3(),fruQ=new THREE.Quaternion(),fruQ2=new THREE.Quaternion(),fruM=new THREE.Matrix4(),fruI=new THREE.Matrix4(),fruS=new THREE.Vector3(),fruY=new THREE.Vector3(0,1,0),fruU=new THREE.Vector3();
function fruNasce(F){const n=F.T.n||1,D=avPezzo('fruste.'+F.T.s),Dp=avPezzo('fruste.punta'+F.v);if(!D||!Dp)return false;F.M=Math.round(4.0/F.T.l);
  for(let c=0;c<n;c++){const g=new THREE.Group();g.matrixAutoUpdate=false;F.g.add(g);const a=new THREE.InstancedMesh(avGeo(D,F.pal,F.k),avMat(),F.M),h=new THREE.InstancedMesh(D.hg,OUT,F.M);for(const q of [a,h]){q.frustumCulled=false;q.userData.skipOl=true;g.add(q);}a.castShadow=true;
    const p=new THREE.Group();g.add(p);avMesh(Dp,F.pal,F.k,p);F.code.push({g,a,h,p,P:new Float32Array(FRU_N*3),O:new Float32Array(FRU_N*3),ok:0});}
  // scia dello schiocco
  const t=F.tr={n:14,v:[]},G1=new THREE.BufferGeometry();G1.setAttribute('position',new THREE.BufferAttribute(new Float32Array(t.n*6),3));G1.setAttribute('aAge',new THREE.BufferAttribute(new Float32Array(t.n*2).fill(1),1));const sd=new Float32Array(t.n*2);for(let i=0;i<t.n;i++)sd[i*2+1]=1;G1.setAttribute('aSide',new THREE.BufferAttribute(sd,1));const ix=[];for(let i=0;i<t.n-1;i++){const b=i*2;ix.push(b,b+1,b+2,b+1,b+3,b+2);}G1.setIndex(ix);
  const mt=ribMat.clone();mt.userData.keep=false;const ec=G.weapon&&G.weapon.effect?EFFECTS[G.weapon.effect].color:F.r?RARITY[F.r].hex:0xffe8c8;mt.uniforms.uColor.value=new THREE.Color(ec);mt.uniforms.uOp.value=.8;t.m=new THREE.Mesh(G1,mt);t.m.frustumCulled=false;t.m.userData.skipOl=true;t.m.matrixAutoUpdate=false;F.code[0].g.add(t.m);return true;}
/* colpi: piano verticale 'v' (a: angolo, 0 avanti, π/2 su, π dietro) o orizzontale 'h' (a: 0 avanti, π/2 verso chi guarda, π dietro; y: altezza della punta)
   da a0 a a1; rit: quanto ritardo c'è tra mano e punta (l'onda) */
const FRU_C={c0:{p:'v',a0:2.35,a1:-.10,rit:.75},c1:{p:'h',a0:2.75,a1:-.12,y:.05,rit:.8},c2:{p:'h',a0:2.7+TAU,a1:-.10,y0:1.25,y:.05,rit:.9},sl:{p:'v',a0:1.5,a1:0,rit:.55,onda:1},dl:{p:'h',a0:-2.4,a1:.25,y:-.72,rit:.7},ul:{p:'v',a0:-1.0,a1:1.35,rit:.7},na:{p:'h',a0:3.0+TAU*.5,a1:-1.2,y:-.1,rit:.45},sa:{p:'v',a0:2.2,a1:-.25,rit:.7},da:{p:'v',a0:.6,a1:-1.45,rit:.5},ua:{p:'v',a0:-.2,a1:2.7,rit:.6}};
function fruTick(R,dt){const W_=R.wpnF,F=W_&&W_.userData.fru;if(!F||!(dt>0))return;if(!F.code.length&&!fruNasce(F))return;F.rot.visible=false;F.viva=1;
  const A=P.atk,X=R.fruX,f=P.face,sc=weaponScale(),lm=(wModel(G.weapon).len||1),piena=3.75*lm*Math.max(1,sc),W2=W_;W2.updateWorldMatrix(true,false);
  fruA.set(0,-.20,0).applyMatrix4(W2.matrixWorld);fruB.set(0,-1,0).transformDirection(W2.matrixWorld);fruI.copy(W2.matrixWorld).invert();
  const terra=(P.onGround?P.y:Math.min(P.y,0))+.03,st=G.state;let fase=0,k=0,C=null;
  if(A&&A.hand!=='B'){C=FRU_C[A.mv==='nl'?'c'+((P.combo||0)%3+3)%3:A.mv]||FRU_C.c0;if(A.t<A.wind){fase=1;k=A.t/A.wind;}else if(A.t<A.wind+A.act*1.15){fase=2;k=(A.t-A.wind)/(A.act*1.15);}else if(A.t<A.wind+A.act*1.15+.07){fase=3;k=1;}}
  // si allunga nel colpo, poi lei la raccoglie
  const mostra=/^(select|wardrobe|shop|cine)$/.test(st),gr=mostra?.60:1;const vuole=mostra&&!A?2.7:X?piena:fase===1?lerp(1.7,piena*.8,k):fase>=2?piena:st==='play'&&P.onGround&&Math.abs(P.vx)<.6&&!A?1.75:1.55;F.L+=(vuole-F.L)*Math.min(1,dt*(fase>=2||X?40:fase===1?16:5.5));
  F.code.forEach((c,ci)=>{const Pn=c.P,O=c.O,seg=F.L*(ci?1-.07*ci:1)/(FRU_N-1);
    if(!c.ok||Math.abs(Pn[0]-fruA.x)+Math.abs(Pn[1]-fruA.y)>2.6){for(let i=0;i<FRU_N;i++){Pn[i*3]=O[i*3]=fruA.x-f*i*.01+ci*.01;Pn[i*3+1]=O[i*3+1]=Math.max(terra,fruA.y-i*seg);Pn[i*3+2]=O[i*3+2]=fruA.z+Math.sin(i*.9)*.05;}c.ok=1;}
    let cin=0;
    if(X){X.t+=ci?0:dt;cin=1;const u=X.t/X.d,va=clamp(X.t/X.su,0,1),to=clamp((X.t-X.d+.16)/.16,0,1),e=X.e&&!X.e.dead?X.e:null;if(e){X.x=e.x;X.y=e.y+e.h*.55;}const q=easeOutCubic(va)*(1-to),n=FRU_N-1;
      for(let i=0;i<FRU_N;i++){const s=i/n,on=Math.sin(s*9-X.t*34)*(1-va)*.45*s,gi=e&&s>.86?(s-.86)/.14*TAU*1.4:0;fruB.set(lerp(fruA.x,X.x,s*q)+(gi?Math.sin(gi)*.45*q:0),lerp(fruA.y,X.y,s*q)+on+(gi?(s-.93)*1.2*q:0),lerp(fruA.z,0,s*q)+(gi?Math.cos(gi)*.40*q:0));const j=i*3;O[j]=Pn[j];O[j+1]=Pn[j+1];O[j+2]=Pn[j+2];Pn[j]+=(fruB.x-Pn[j])*.75;Pn[j+1]+=(fruB.y-Pn[j+1])*.75;Pn[j+2]+=(fruB.z-Pn[j+2])*.75;}if(u>=1)R.fruX=null;}
    else if(fase){cin=1;let x=fruA.x,y=fruA.y,z=fruA.z;const n=FRU_N-1,K=1+C.rit,mo=fase===1?Math.min(1,dt*lerp(8,26,k)):.86;
      for(let i=0;i<FRU_N;i++){const j=i*3,s=i/n;if(i){let a=fase===1?C.a0+s*.35*Math.sign(C.a0-C.a1):C.a0+(C.a1-C.a0)*eS(clamp(k*K-C.rit*s,0,1));if(C.onda)a+=Math.sin(s*8-k*9)*.5*(1-k);if(ci)a+=(ci===1?.13:-.13)*s;
            if(C.p==='v'){x+=Math.cos(a)*f*seg;y+=Math.sin(a)*seg;z+=(ci?(ci===1?.10:-.10):.02)*seg+(fruA.z>0?-seg*.05:0);}else{const gy=clamp(((C.y0==null?C.y:lerp(C.y0,C.y,fase===1?0:eS(k)))+P.y+1.05-y),-.9,.9)*.28;x+=Math.cos(a)*f*seg;z+=Math.sin(a)*seg*.85;y+=gy*seg*2.2;}}
        const yy=Math.max(terra,y);O[j]=Pn[j];O[j+1]=Pn[j+1];O[j+2]=Pn[j+2];const m=i<2?1:mo;Pn[j]+=(x-Pn[j])*m;Pn[j+1]+=(yy-Pn[j+1])*m;Pn[j+2]+=(z-Pn[j+2])*m;}
      if(fase===2&&k>.72&&A&&!A.crk&&!ci){A.crk=1;const j=(FRU_N-1)*3,c1=F.tr.m.material.uniforms.uColor.value.getHex();if(G.scene==='tower'){burst(Pn[j],Pn[j+1],0xfff4dc,5,5,1,.2,Pn[j+2]);fxRing(Pn[j],Pn[j+1],Pn[j+2],c1,A.fin?1.1:.6,.18,true,0);}}}
    if(!cin){// fisica: cade, striscia, si arriccia in fondo
      const att=Math.pow(.10,dt),g=-17*dt*dt;for(let i=1;i<FRU_N;i++){const j=i*3,x=Pn[j],y=Pn[j+1],z=Pn[j+2],giu=y<terra+.02,d=giu?Math.pow(.0004,dt):att;let vx=clamp((x-O[j])*d,-.5,.5),vy=clamp((y-O[j+1])*att,-.5,.5),vz=clamp((z-O[j+2])*d,-.4,.4);O[j]=x;O[j+1]=y;O[j+2]=z;const s=i/(FRU_N-1);if(giu&&s>.6){vx+=-f*Math.sin(s*11+ci)*.0012;vz+=Math.cos(s*11+ci)*.0016;}Pn[j]=x+vx;Pn[j+1]=y+vy+g;Pn[j+2]=z+vz;}
      Pn[0]=fruA.x;Pn[1]=fruA.y;Pn[2]=fruA.z;// il primo tratto continua il manico
      Pn[3]=lerp(Pn[3],fruA.x+fruB.x*seg,.7);Pn[4]=lerp(Pn[4],fruA.y+fruB.y*seg,.7);Pn[5]=lerp(Pn[5],fruA.z+fruB.z*seg,.7);
      for(let it=0;it<7;it++){for(let i=1;i<FRU_N;i++){const a=(i-1)*3,b=i*3,dx=Pn[b]-Pn[a],dy=Pn[b+1]-Pn[a+1],dz=Pn[b+2]-Pn[a+2],l=Math.hypot(dx,dy,dz)||1e-4,e=(l-seg)/l,w=i===1?0:.5,w2=i===1?1:.5;Pn[a]+=dx*e*w;Pn[a+1]+=dy*e*w;Pn[a+2]+=dz*e*w;Pn[b]-=dx*e*w2;Pn[b+1]-=dy*e*w2;Pn[b+2]-=dz*e*w2;}
        for(let i=2;i<FRU_N;i++){const a=(i-2)*3,b=i*3,dx=Pn[b]-Pn[a],dy=Pn[b+1]-Pn[a+1],dz=Pn[b+2]-Pn[a+2],l=Math.hypot(dx,dy,dz)||1e-4,mi=seg*1.86;if(l<mi){const e=(l-mi)/l*.42,w=i===2?0:1;Pn[a]+=dx*e*w;Pn[a+1]+=dy*e*w;Pn[a+2]+=dz*e*w;Pn[b]-=dx*e;Pn[b+1]-=dy*e;Pn[b+2]-=dz*e;}}   // il cavo è rigido: fa curve larghe, non spigoli
        for(let i=1;i<FRU_N;i++)if(Pn[i*3+1]<terra)Pn[i*3+1]=terra;}}
    // i tratti
    c.g.matrix.copy(fruI);c.g.matrixWorldNeedsUpdate=true;const M=F.M,T=F.T,n=Math.min(M,Math.max(4,Math.ceil(F.L/T.l))),pt=(s,o)=>{const u=s*(FRU_N-1),i=Math.min(FRU_N-2,Math.floor(u)),t=u-i,q=w=>{const p0=Pn[Math.max(0,i-1)*3+w],p1=Pn[i*3+w],p2=Pn[(i+1)*3+w],p3=Pn[Math.min(FRU_N-1,i+2)*3+w];return .5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t*t*t);};return o.set(q(0),q(1),q(2));};
    pt(0,fruB);for(let i=0;i<n;i++){const s=(i+1)/n;pt(s,fruC);fruU.copy(fruC).sub(fruB);const l=fruU.length()||.001;fruQ.setFromUnitVectors(fruY,fruU.multiplyScalar(1/l));if(T.gira&&i%2)fruQ.multiply(fruQ2.setFromAxisAngle(fruY,Math.PI/2));const r=lerp(T.r[0],T.r[1],s)*Math.min(1.25,sc)*gr;fruM.compose(fruB,fruQ,fruS.set(r,l*(T.gira?1.15:1),r));c.a.setMatrixAt(i,fruM);fruM.compose(fruB,fruQ,fruS.set(r*1.02+.004*gr,l*(T.gira?1.15:1),r*1.02+.004*gr));c.h.setMatrixAt(i,T.s==='cavo'||T.s==='treccia'?fruM:fruM);fruB.copy(fruC);}
    c.a.count=c.h.count=n;c.a.instanceMatrix.needsUpdate=c.h.instanceMatrix.needsUpdate=true;c.p.position.copy(fruC);c.p.quaternion.copy(fruQ);c.p.scale.setScalar(Math.min(1.3,sc)*(mostra?.8:1.15));});
  // scia della punta, solo nel colpo
  {const t=F.tr,c=F.code[0],Pn=c.P,e=(FRU_N-1)*3,h=(FRU_N-4)*3,v=t.v,on=fase===2;v.unshift([Pn[e],Pn[e+1],Pn[e+2],Pn[h],Pn[h+1],Pn[h+2],on?0:1]);if(v.length>t.n)v.pop();const p=t.m.geometry.attributes.position.array,ag=t.m.geometry.attributes.aAge.array;let vede=false;for(let i=0;i<t.n;i++){const q=v[Math.min(i,v.length-1)];if(i)q[6]=Math.min(1,q[6]+dt*(7/ t.n)*1.6);p.set([q[3],q[4],q[5],q[0],q[1],q[2]],i*6);ag[i*2]=ag[i*2+1]=q[6];if(q[6]<1)vede=true;}t.m.visible=vede&&!!(A||X);t.m.geometry.attributes.position.needsUpdate=t.m.geometry.attributes.aAge.needsUpdate=true;}}
const _avF=avCarica;avCarica=function(t){return t==='frusta'?cvCarica('fruste'):_avF.apply(this,arguments);};   // le fruste stanno in un file loro
/* ---------- come si porta e come si colpisce ---------- */
ATK_AMP.frusta=1.05;
PORTA.frusta={m:15,osc:.12,g:{h:[-.06,-.40,.27],d:[-.10,.35,.93]},c:{h:[-.15,-.56,.05],d:[-.16,-.45,.86]},r:{h:[-.18,-.46,-.10],d:[-.30,-.20,-.92]},via:{h:[-.27,-.42,.10],d:[-.93,-.16,.10]}};
{const p=PORTA.frusta;for(const s of ['g','c','r','via']){const o=p[s];o.H=scV(...o.h);o.Q=scQ0();}scBase(p.g.d,0,p.g.Q);scBase(p.c.d,0,p.c.Q);scBase(p.r.d,1,p.r.Q);p.via.Q.copy(PORTA.spada.via.Q);}
COMBOS.frusta=[{kind:'arc',from:2.55,to:4.95},{kind:'arc',from:1.3,to:4.6,leanK:.8},{kind:'arc',from:2.3-TAU*.5,to:5.0,leanK:1.25}];
COMBOS.frusta.forEach((sp,i)=>{const b=ANIM.frusta,a=Object.assign({},b,sp);delete a.flip;ANIM['c_frusta_'+i]=a;});
STILE.filatrice={c:{lean:.12,tw:.8,cr:.03,sB:.22,eB:-.75},g:{hF:-.50,kF:.58,hB:.52,kB:.44,crouch:.115,lean:.06,head:-.08,shB:-.55,elB:-1.35},o:{f:1.3,a:.016,r:.05,m:.18},q:{lean:-.06,head:-.02,hF:-.10,hB:.18,kB:.30,shB:-.02,elB:-.95}};
GEAR_PAL.filatrice={a:0x2a2036,b:0x565c6c,t:0xa02434};ABTHEME.filatrice='blade';CLASS_ROLE.filatrice='controllo';for(const c of CLASSES)if(c.id==='filatrice')c.role='controllo';
SHOP_POSE.filatrice={crouch:.16,ff:.42,fb:-.38,lean:-.10,twist:.45,head:-.10,shF:-2.35,elF:-.55,wrF:-.3,shB:-.75,elB:-1.25,wrB:0,sB:.5,ry:.5};
SHOWS.filatrice=o=>{const {p,at,snd,L,win,S,X,Y,Z,col,F,B,swing,rot}=o;      // tre schiocchi, poi si aprono le zampe e i cavi scattano
  for(const k of [.5,.95,1.4])if(at(k)){swing('swing');}if(p>.4&&p<1.9)S.rot=rot;const g=win(1.9,3.0);if(g>0){L(g,{shF:-2.6,elF:-.2,shB:-2.5,elB:-.25,lean:-.16,head:-.22,crouch:.06});if(hero)hero.zamM='telaio';if(Math.random()<.7)B([X+rand(-1.3,1.3),Y+rand(.2,2.2),Z],0xdfe6f0,2,2,1,0);}else if(hero)hero.zamM=null;
  if(at(1.9)){snd('ability');fxRing(X,Y+.04,Z,col,2.2,.6);}if(at(2.75)){snd('slam');fxRing(X,Y+1,Z,0xffffff,2.2,.35,true,rot);B([X,Y+1,Z],col,30,7,3,.4);}};
/* ---------- le zampe meccaniche ---------- */
// per ogni zampa: radice sul petto e tre direzioni (s = lato). Modi: ferma, corsa, colpo, telaio
const ZAM=[[-.02,0],[-.19,1]],zaD=[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()],zaP=new THREE.Vector3(),ZAL=[.44,.47];
const ZAP={ferma:[[[.60,.72,-.58],[.50,.12,-.62],[.06,-.95,-.16]],[[.74,.02,-.70],[.44,-.70,-.50],[.02,-1,.10]]],corsa:[[[.45,.62,-.72],[.30,.20,-.90],[.10,-.75,-.60]],[[.60,.10,-.78],[.36,-.45,-.80],[.10,-.96,-.28]]],colpo:[[[.55,.82,-.10],[.35,.35,.86],[-.06,-.55,.84]],[[.88,.30,-.30],[.62,-.10,.70],[.02,-.80,.62]]]};
function zampeFai(R){if(R.zam||!avPezzo('filatrice.zampa1'))return;const pal=Object.assign({mt:{acciaio:.7,acciaio2:.5,oro:.6}},CV_PAL.filatrice),Z=R.zam=[];R.zamG=[];for(const [y,j] of ZAM)for(const s of [-1,1]){const L=[0,1,2].map(i=>{const g=evG(R.chest,0,0,0);g.scale.set(1.4,1,1.4);avMesh(avPezzo('filatrice.zampa'+(i+1)),pal,'zam',g);R.zamG.push(g);return g;});Z.push({s,j,L,r:[s*.10,y,-.16],d:ZAP.ferma[j].map(a=>new THREE.Vector3(a[0]*s,a[1],a[2]).normalize()),f:j*1.7+(s>0?.9:0)});}zampeMuovi(R,0,'ferma');}
function zampeMuovi(R,dt,modo){const t=G.time;for(const z of R.zam){const s=z.s,T=ZAP[modo==='telaio'?'colpo':modo]||ZAP.ferma;T[z.j].forEach((a,i)=>zaD[i].set(a[0]*s,a[1],a[2]));
    if(modo==='ferma'){const w=Math.sin(t*1.5+z.f),q=Math.max(0,Math.sin(t*.7+z.f*2.3)-.82)*5.5;zaD[0].y+=w*.07;zaD[1].y+=w*.10+q*.35;zaD[2].z+=Math.sin(t*1.5+z.f+.8)*.12+q*.7*Math.sin(t*16);}
    else if(modo==='corsa'){const w=Math.sin(t*11+z.f);zaD[0].y+=w*.10;zaD[1].y+=w*.16;zaD[2].y+=Math.sin(t*11+z.f-.9)*.25;}
    else if(modo==='telaio'){const u=(t*3.4+z.f*.37)%1,g=u<.35?eS(u/.35):1-eS((u-.35)/.65);zaD[0].y+=.5-g*.6;zaD[0].x*=1.1-g*.4;zaD[1].y+=.5-g*1.0;zaD[1].z+=g*.9;zaD[2].y+=-g*.4;zaD[2].z+=g*.5;zaD[2].x+=s*(1-g)*.6;}
    const k=dt?Math.min(1,dt*(modo==='telaio'?26:modo==='colpo'?20:9)):1;zaP.set(...z.r);z.d.forEach((v,i)=>{v.lerp(zaD[i].normalize(),k).normalize();const g=z.L[i];g.position.copy(zaP);g.quaternion.setFromUnitVectors(fruY,v);if(i<2)zaP.addScaledVector(v,ZAL[i]);});}}
const _evFl=evCrea;evCrea=function(cls,v,D){const R=_evFl.apply(this,arguments);if(SKINS[cls.id][v].zampe){if(avPezzo('filatrice.zampa1'))zampeFai(R);else cvCarica('filatrice').then(()=>{if(R.chest.parent)zampeFai(R);});}return R;};
const eroeFerro=dt=>{const R=hero;if(!R)return;try{if(R.wpnF&&R.wpnF.userData.fru)fruTick(R,dt);if(R.zam&&dt>0){const sp=Math.abs(P.vx);zampeMuovi(R,dt,R.zamM||(P.atk||R.fruX?'colpo':sp>2&&P.onGround||P.dashT>0?'corsa':'ferma'));}}catch(e){console.warn('filatrice',e);}};
const _uhFl=updHeroVisual;updHeroVisual=function(dt){const r=_uhFl.apply(this,arguments);eroeFerro(dt);return r;};
const _evvF=eroeVivo;eroeVivo=function(dt){const r=_evvF.apply(this,arguments);eroeFerro(dt);return r;};
/* ---------- le tre mosse ---------- */
const FILA={reti:[]};
function filaRete(x,r,d){const g=new THREE.Group();g.position.set(x,0,-.1);scene.add(g);const m=toon(0xd4dce8,{emissive:0x8a98b0,emissiveIntensity:.5}),ro=toon(0xff5a66,{emissive:0xc02030,emissiveIntensity:.7}),n=9,H=2.5,pt=(a,u)=>new THREE.Vector3(Math.cos(a)*r*Math.sin(u*Math.PI/2),H*Math.cos(u*Math.PI/2)*(1-.12*Math.sin(u*Math.PI))+.04,Math.sin(a)*r*.42*Math.sin(u*Math.PI/2));
  const L=[];for(let i=0;i<n;i++){const a=i/n*TAU+.2;L.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([0,.25,.5,.75,1].map(u=>pt(a,u))),10,.026,4,false));}
  for(const u of [.22,.45,.70,.95]){const q=[];for(let i=0;i<n;i++){const a=i/n*TAU+.2;q.push(pt(a,u));const b=(i+.5)/n*TAU+.2,c=pt(b,u*.93);q.push(c);}L.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q,true),n*5,.019,4,true));}
  for(const q of L){const k=new THREE.Mesh(q,m);k.userData.skipOl=true;g.add(k);}for(let i=0;i<n;i++){const a=i/n*TAU+.2,p=pt(a,1),b=new THREE.Mesh(new THREE.ConeGeometry(.07,.26,6),ro);b.position.set(p.x,.12,p.z);b.rotation.x=Math.PI;g.add(b);}
  g.scale.set(.05,.05,.05);FILA.reti.push({g,x,r,t:0,d,gh:!!MP.ghost});}
function filaTick(dt){for(let i=FILA.reti.length-1;i>=0;i--){const w=FILA.reti[i];w.t+=dt;const u=w.t,via=u>w.d,s=via?Math.max(.02,1-(u-w.d)/.22):u<.28?eB(u/.28):1;w.g.scale.set(s,s*(via?1:1+Math.sin(u*38)*.02*Math.max(0,1-(u%.4)*5)),s);
    if(via&&u>w.d+.22||G.scene!=='tower'){scene.remove(w.g);disposeObj(w.g);FILA.reti.splice(i,1);continue;}
    if(!via&&!w.gh)for(const e of foes())if(Math.abs(e.x-w.x)<w.r+e.w/2&&e.y<2.6){e.slowT=Math.max(e.slowT||0,.3);if(e.type!=='boss'){e.vx*=Math.pow(.004,dt);e.x+=clamp(w.x-e.x,-1,1)*dt*.5;if(e.fly)e.vy=Math.min(e.vy||0,0);}}}}
Object.assign(NEWAB,{
  laccio(){const f=P.face,R=hero,L=foes().filter(e=>(e.x-P.x)*f>.4&&Math.abs(e.x-P.x)<11.5&&Math.abs(e.y-P.y)<4).sort((a,b)=>Math.abs(b.x-P.x)-Math.abs(a.x-P.x)),e=L.find(e=>e.type==='boss')||L[0]||null;startAttack(true,'sl');sfx('thrust');
    R.fruX={t:0,d:.62,su:.15,x:e?e.x:P.x+f*8.5,y:e?e.y+e.h*.55:P.y+1.3,e};if(!e){later(.15,()=>burst(P.x+f*8.5,P.y+1.3,0xfff4dc,8,5,1));return;}
    // al volo taglia chi sta in mezzo
    later(.12,()=>{for(const q of L)if(q!==e&&!q.dead)hitEnemy(q,weaponDamage()*.7,f,{kb:2,unblockable:true});});
    later(.17,()=>{if(e.dead)return;fxRing(e.x,e.y+e.h*.5,.3,0xff4a5a,1.1,.3,true,0);sfx('block');shake(.12);const d=Math.abs(e.x-P.x);
      if(e.type==='boss'){hitEnemy(e,weaponDamage()*2.2,f,{kb:0,crit:true,unblockable:true});P.invul=Math.max(P.invul,.5);const x0=P.x,x1=clamp(e.x-f*(e.w/2+1.0),G.bounds.left+.6,rightBound(P)-.6);for(let i=1;i<=11;i++)later(i*.018,()=>{P.x=lerp(x0,x1,eS(i/11));P.vx=0;if(i%3===0)spawnGhost(0xff4a5a);});}
      else{hitEnemy(e,weaponDamage()*1.5,-f,{kb:Math.min(27,2+d*2.5),ky:6,hs:.25,stun:1.7,unblockable:true});for(let i=1;i<=12;i++)later(i*.02,()=>{if(!e.dead&&(e.x-P.x)*f>1.5&&!(MP.live()&&!MP.host))e.x=lerp(e.x,P.x+f*1.35,.24);else if((e.x-P.x)*f<1.2)e.vx=0;});}});},
  ragnatela(){const f=P.face,V=foes().filter(e=>(e.x-P.x)*f>-1&&Math.abs(e.x-P.x)<9.5);let x=P.x+f*4.2,best=0;for(const e of V){const n=V.filter(q=>Math.abs(q.x-e.x)<3).length;if(n>best){best=n;x=e.x;}}x=clamp(x,G.bounds.left+2,rightBound(P)-1.5);const R=hero;startAttack(true,'ul');sfx('ability');R.fruX={t:0,d:.5,su:.16,x,y:P.y+2.6,e:null};
    later(.16,()=>{filaRete(x,3.4,4);sfx('block');shake(.2);for(let i=0;i<9;i++)burst(x+Math.cos(i/9*TAU)*3.3,.2,0xdfe6f0,3,3,1.5);fxRing(x,.06,0,0xff4a5a,3.6,.5);aoe(x,1,3.4,.7,{stun:.8,kb:0});addZone({x,r:3.3,t:4,dmg:weaponDamage()*.34,col:0x6a7488,h:3});});},
  telaio(){const R=hero,n=13;R.zamM='telaio';sfx('ability');fxRing(P.x,P.y+.06,0,0xff4a5a,4.4,.5);P.invul=Math.max(P.invul,.5);
    for(let i=0;i<n;i++)later(.10+i*.16,()=>{if(P.dead)return;const c=foes().filter(e=>Math.hypot(e.x-P.x,(e.y+e.h/2)-(P.y+1))<5.2+e.w/2),a=i*2.4;sfx(i%2?'swing':'stab');aoe(P.x,P.y+1,4.4,.36,{kb:0,noCombo:i%2===1});for(const e of c){if(e.type!=='boss'&&!(MP.live()&&!MP.host)){const d=P.x-e.x;if(Math.abs(d)>1.3)e.x+=clamp(d,-.55,.55);e.stunT=Math.max(e.stunT||0,.22);}}
      for(const s of [-1,1]){const x=P.x+s*rand(1,3.6),y=P.y+rand(.5,2.3);fxSlash(x,y,.3,i%2?0xffffff:0xff4a5a,1.1,s>0?0:Math.PI,rand(-1.2,1.2),.16);}burst(P.x+Math.cos(a)*2.4,P.y+1+Math.sin(a)*.8,0xdfe6f0,4,4,1);});
    later(.10+n*.16+.06,()=>{R.zamM=null;if(P.dead)return;shake(.5);sfx('slam');sfx('boom');G.camPunch=.4;aoe(P.x,P.y+1,5,1.9,{kb:10,ky:8,hs:.4,stun:1});fxRing(P.x,P.y+1,.2,0xffffff,4.6,.3,true,0);fxRing(P.x,P.y+.06,0,0xff4a5a,5.2,.6);for(let i=0;i<14;i++){const a=i/14*TAU;burst(P.x+Math.cos(a)*1.5,P.y+1+Math.sin(a)*1.2,i%2?0xdfe6f0:0xff4a5a,4,8,1);}});}
});
// senza l'aspetto con le zampe, il telaio lo tessono i cavi: intorno a lei gira un cerchio di fili
const _ufFl=updFloor;updFloor=function(dt){const r=_ufFl.apply(this,arguments);filaTick(dt);return r;};
const _ecFl=enterCellar;enterCellar=function(){filaTick(0);if(hero){hero.fruX=null;hero.zamM=null;}return _ecFl.apply(this,arguments);};
/* ---------- il Ragnetto a molla ---------- */
FAMI.filatrice={n:'Ragnetto a molla',un:'Un ragnetto a molla',p:'rag',t:'ragno',h:[0,.10,.17],w:[.15,-.02,-.02],k:[0,.02,-.26],e:[.072,.065,.158,.050,'r'],sp:0xff6a6a,col:{pelo:0xc08a44,lana:0xe8dcc0,capelli:0x3c4048,stoffa:0xc02a34,gemma:0xff5a4a}};
const _fpF=famPosa;famPosa=function(O,t,S){const r=_fpF.apply(this,arguments);if(O.D.t!=='ragno')return r;const so=S.so||0,w=1-so,mi=S.mi||0;   // la chiavetta gira, le zampe remano nell'aria, quando dorme si scarica
  if(O.k)O.k.rotation.set(0,0,t*(3+mi*12+(S.fe?9:0))*w);for(const {q,s} of O.ali)q.rotation.set(Math.sin(t*(5+mi*9)+s)*.12*w,0,s*(Math.sin(t*(5+mi*9))*.14*w+.06-so*.5+mi*.25));return r;};
const _fprF=famPronto;famPronto=function(){if(G.cls&&G.cls.ferro&&!CV_PAL.famiferro){cvCarica('famiferro');return false;}return _fprF.apply(this,arguments);};
const _fpicF=famPic;famPic=function(cls){if(cls.ferro&&!CV_PAL.famiferro){cvCarica('famiferro');return '';}return _fpicF.apply(this,arguments);};
/* ---------- i modelli si scaricano quando servono ---------- */
const ferroPre=()=>{if(G.cls&&G.cls.id==='filatrice')for(const n of ['fruste','filatrice','famiferro'])cvCarica(n).then(()=>{if(n==='fruste')avArrivate('frusta');});};
const _scFl=setClass;setClass=function(){const r=_scFl.apply(this,arguments);ferroPre();return r;};ferroPre();if(G.cls&&G.cls.id==='filatrice')setHero(G.cls);
// chi sta per essere liberato deve essere già pronto nella cella
const _sfFl=startFloor;startFloor=function(f){for(const w of FILA.reti){scene.remove(w.g);disposeObj(w.g);}FILA.reti.length=0;if(hero){hero.zamM=null;hero.fruX=null;}const r=_sfFl.apply(this,arguments);if(FERRO&&G.floor%10>=7||FERRO&&G.floor%10===0){const id=cageClassAt(Math.ceil(G.floor/10)*10),c=id&&CLASSES.find(c=>c.id===id);if(c&&!UNL.u[id]){evCarica(evNome(id,SKINPICK[id]||0));if(id==='filatrice')cvCarica('filatrice');}}return r;};
