/* =========================================================
   LA MORTE DEI NEMICI: ognuno a modo suo, in circa mezzo secondo
   Prima cadevano tutti all'indietro come tavole. Ora lo scheletro si sfascia, la melma si spiaccica, l'automa perde i pezzi…
   Non cambia niente nel gioco: esperienza, monete e conteggi arrivano da killEnemy, come sempre. I colpi critici continuano a far
   esplodere il nemico, e l'ultimo colpo al rallentatore resta com'era: di là non si passa.
   MN_U: corpi con scheletro umano · MN_C: creature · MN_F: abitanti della Torre di Ferro (vengono prima).
   Ogni voce: D quanto dura la caduta · f(M,u,dt,N) la muove, u = secondi dal colpo. Il corpo resta lì; sprofonda quando ce ne sono più di dieci (corpiConta, in 16).
   #morti-prima nell'indirizzo riporta quelle vecchie.
   ========================================================= */
const MN={on:!/morti-prima/.test(location.hash),geo:new Map(),fila:new Set()};
const mnA=new THREE.Vector3(),mnB=new THREE.Vector3(),MN_GIU=new THREE.Vector3(0,-1,0),mnT=()=>MN.tmp||(MN.tmp=ankPosa());
/* ---------- smontare un corpo ----------
   La pelle è una sola e si stirerebbe fra un pezzo e l'altro: la si taglia una volta per tipo, ogni triangolo all'osso che lo muove di più. */
const mnPerni=R=>[R.pelvis,R.head,R.arms[0].sh,R.arms[0].el,R.arms[1].sh,R.arms[1].el,R.legs[0].hip,R.legs[0].knee,R.legs[1].hip,R.legs[1].knee,R.torso,R.arms[0].wr];
function mnGruppo(R,perni,o){while(o&&o!==R.root){const i=perni.indexOf(o);if(i>=0)return i;o=o.parent;}return 0;}
function mnTaglia(s,R){const perni=mnPerni(R),B=s.skeleton.bones,gr=B.map(b=>mnGruppo(R,perni,b)),g=s.geometry,ix=g.index.array,at=g.attributes,SI=at.skinIndex,SW=at.skinWeight,n=at.position.count,ch=s.geometry.uuid;let r=MN.geo.get(ch);if(r)return r;
  const di=new Uint8Array(n),os=new Uint8Array(n);R.root.updateMatrixWorld(true);for(let v=0;v<n;v++){let m=-1,k=0;for(let j=0;j<4;j++){const w=SW.array[v*SW.itemSize+j]||0;if(j<SW.itemSize&&w>m){m=w;k=SI.array[v*SI.itemSize+j];}}di[v]=gr[k]||0;os[v]=k;}
  const T=perni.map(()=>[]);for(let i=0;i<ix.length;i+=3){const a=di[ix[i]],b=di[ix[i+1]],c=di[ix[i+2]];T[b===c?b:a].push(ix[i],ix[i+1],ix[i+2]);}
  r=T.map((L,k)=>{if(!L.length)return null;const bi=B.indexOf(perni[k]),m=new THREE.Matrix4();if(bi>=0)m.multiplyMatrices(s.skeleton.boneInverses[bi],s.bindMatrix);const nu=new Map(),id=[],or=[];for(const v of L){let q=nu.get(v);if(q==null){q=or.length;nu.set(v,q);or.push(v);}id.push(q);}
    const u=new THREE.BufferGeometry();for(const a in at){if(/^skin/.test(a))continue;const A=at[a],z=A.itemSize,o=new A.array.constructor(or.length*z);for(let i=0;i<or.length;i++)for(let j=0;j<z;j++)o[i*z+j]=A.array[or[i]*z+j];u.setAttribute(a,A.isFloat16BufferAttribute?new THREE.Float16BufferAttribute(o,z):new THREE.BufferAttribute(o,z,A.normalized));}
    u.setIndex(id);if(bi>=0)u.applyMatrix4(m);else{      // le macchine hanno ossa loro, appese agli snodi: ognuna porta i suoi vertici
      const pi=perni[k].matrixWorld.clone().invert(),Q=new Map(),P_=u.attributes.position,N_=u.attributes.normal;for(let i=0;i<or.length;i++){const b=os[or[i]];let q=Q.get(b);if(!q){const w=new THREE.Matrix4().multiplyMatrices(pi,B[b].matrixWorld).multiply(s.skeleton.boneInverses[b]).multiply(s.bindMatrix);Q.set(b,q=[w,new THREE.Matrix3().getNormalMatrix(w)]);}mnA.fromBufferAttribute(P_,i).applyMatrix4(q[0]);P_.setXYZ(i,mnA.x,mnA.y,mnA.z);if(N_){mnA.fromBufferAttribute(N_,i).applyNormalMatrix(q[1]);N_.setXYZ(i,mnA.x,mnA.y,mnA.z);}}}
    u.computeBoundingSphere();u.userData.keep=true;return u;});
  MN.geo.set(ch,r);return r;}
const mnPelli=R=>{const L=[];R.model.traverse(o=>{if(o.isSkinnedMesh)L.push(o);});return L;};
function mnSmonta(M){const R=M.p.rig,perni=mnPerni(R),L=mnPelli(R);if(!L.length)return false;const G_=L.map(s=>mnTaglia(s,R));L.forEach((s,i)=>{G_[i].forEach((g,k)=>{if(!g)return;const m=new THREE.Mesh(g,s.material);m.castShadow=s.castShadow;m.receiveShadow=s.receiveShadow;m.userData.skipOl=true;m.renderOrder=s.renderOrder;perni[k].add(m);});s.visible=false;});M.rotto=1;return true;}
// il taglio si prepara poco dopo che il primo del suo tipo è entrato, non nell'istante in cui muore
const MN_ROMPE=()=>T2.on?['guard','mage']:['guard','archer'];
function mnPrepara(e){const R=e.parts&&e.parts.rig;if(!R||!R.pelle&&!R.ossa||MN.fila.has(e.type+T2.on))return;MN.fila.add(e.type+T2.on);const L=mnPelli(R);L.forEach((s,i)=>setTimeout(()=>{try{mnTaglia(s,R);}catch(x){}},500+i*250));}
/* ---------- pezzi ---------- */
// v: velocità (nelle unità del corpo) · r: a che altezza si ferma · sdraia: il pezzo è lungo e si corica
function mnPezzo(M,o,v,r,giro,sdraia){if(!o||!o.parent)return null;mgStacca(M,o,v,r,giro||[0,0]);const q=M.pz[M.pz.length-1];if(sdraia){mnA.copy(sdraia===true?MN_GIU:sdraia).applyQuaternion(o.quaternion);mnB.set(mnA.x,0,mnA.z*.6);if(mnB.lengthSq()<.02)mnB.set((v[0]||M.d)>0?1:-1,0,.25);q.giace=new THREE.Quaternion().setFromUnitVectors(mnA,mnB.normalize()).multiply(o.quaternion);}return q;}
/* ---------- corpi interi: quote assolute, gli stessi nomi di mcPosa (91d). ca: quanto è caduto (+ in avanti), y: bacino ---------- */
const MN_0={p:.05,ty:0,tz:0,cx:0,cy:0,hx:0,hy:0,hz:0,as:-.3,az:.2,ae:-.6,aw:-1,bs:-.2,bz:.2,be:-.7,h0:-.2,k0:.3,h1:.2,k1:.3,sp:.08,y:0,ca:0,sx:0},mnO={};
function mnPosa(M,F,u,dt){const R=M.p.rig,o=mnO;let i=0;while(i<F.length-1&&u>F[i+1][0])i++;const a=F[i],b=F[i+1]||a,x=b[0]>a[0]?clamp((u-a[0])/(b[0]-a[0]),0,1):1,k=b[2]==='giu'?x*x:b[2]==='va'?1-(1-x)*(1-x):x*x*(3-2*x);for(const n in MN_0){const v=a[1][n]==null?MN_0[n]:a[1][n],w=b[1][n]==null?MN_0[n]:b[1][n];o[n]=v+(w-v)*k;}
  mcPosa(R,o);const w=moE(0,M.lega||.10,M.t);if(w<1){const c=ankCattura(R,mnT());ankMischia(c,M.ini,1-w);const O=ankOssa(R);for(let j=0;j<ANK_NB;j++)O[j].quaternion.set(c[j*4],c[j*4+1],c[j*4+2],c[j*4+3]);R.pelvis.position.set(c[64],c[65]+.95,c[66]);}
  const s=(M.p.rigScale||1)*M.s0,ca=o.ca*(M.lega?1:w);M.root.rotation.z=-M.f*ca;M.root.position.y+=Math.sin(Math.min(Math.PI/2,Math.abs(ca)))*.20*s;M.root.position.x+=M.f*(o.sx*s-Math.sin(ca)*.45*s);}
const mnUna=(M,k,u,t,fn)=>{if(u>=t&&!M.ev[k]){M.ev[k]=1;fn();}};
const mnTonfo=(M,f,x)=>{if(!SETTINGS.calm)shake(f);sfx('land');burst(M.x+(x||0),M.gy+.12,0xb9ad98,Math.round(6+16*f*2),3.5+3*f,1.6,.8,M.root.position.z);};
const mnCol=M=>M.e.color||0xb9ad98,mnSchizzo=(M,n,y,c,v,g)=>burst(M.x+rand(-.2,.2),M.y+y,c==null?mnCol(M):c,n,v||5,3,g==null?.6:g,M.root.position.z);
const G_INC={h0:-1.45,k0:1.75,h1:.05,k1:1.55},G_DUE={h0:-.35,k0:1.95,h1:-.05,k1:1.65};      // un ginocchio, due ginocchia
const MN_U={
  // il teschio salta via, poi le ossa si slegano una dopo l'altra e cadono dov'erano
  guard:{D:.6,rompe:1,f(M,u,dt){const R=M.p.rig,d=M.d,r=.075;mnUna(M,'a',u,0,()=>{mnPezzo(M,R.head,[d*2.2,5.6,.5],.14,[4,-d*9]);burst(M.x,M.y+1.6,0xf3ead7,8,4,3);});
    mnUna(M,'b',u,.05,()=>{mnPezzo(M,R.arms[1].sh,[d*1.8,2.4,1.1],r,[0,0],true);});mnUna(M,'c',u,.09,()=>{mnPezzo(M,R.arms[0].sh,[d*1.1,2.8,-.6],r,[0,0],true);});
    if(!M.ev.d){R.torso.rotation.x+=dt*4;R.pelvis.position.y-=dt*1.4;}mnUna(M,'d',u,.14,()=>{mnPezzo(M,R.legs[0].hip,[-.5,.5,-.7],r,[0,0],true);mnPezzo(M,R.legs[1].hip,[.6,.7,.8],r,[0,0],true);const q=mnPezzo(M,R.pelvis,[d*.7,.4,0],.16,[0,0],true);if(q)q.vy=-1;sfx('bones');});}},
  // la freccia mancata: il colpo gli porta via tutto insieme
  archer:{D:.6,rompe:1,f(M,u,dt){const R=M.p.rig,d=M.d,r=.07;mnUna(M,'a',u,.02,()=>{burst(M.x,M.y+1.2,0xf3ead7,12,6,3);mnPezzo(M,R.head,[d*4.6,3.2,.6],.14,[3,-d*12]);mnPezzo(M,R.arms[0].sh,[d*3.6,3.8,1.2],r,[0,0],true);mnPezzo(M,R.arms[1].sh,[d*2.6,2.2,-1.0],r,[0,0],true);
      mnPezzo(M,R.legs[0].hip,[d*.8,1.6,-.6],r,[0,0],true);mnPezzo(M,R.legs[1].hip,[-d*.4,1.0,.7],r,[0,0],true);mnPezzo(M,R.pelvis,[d*2.4,1.6,0],.15,[0,0],true);});}},
  // la magia lo lascia tutta insieme: resta il mantello, che si accartoccia
  mage:{D:.62,f(M,u,dt){mnUna(M,'o',u,.04,()=>{const p=M.p;if(p.orb)p.orb.visible=false;if(p.orbRing)p.orbRing.visible=false;if(p.circle)p.circle.visible=false;mnSchizzo(M,16,1.9,mnCol(M),6,-.1);sfx('orb');});
    mnPosa(M,[[0,{}],[.15,{p:-.32,cx:-.2,hx:-.45,as:-2.3,az:.7,ae:-.4,aw:-2.6,bs:-2.2,bz:.8,be:-.4,h0:-.3,k0:.6,h1:.3,k1:.5},'va'],[.40,{...G_DUE,p:.55,cx:.3,hx:.6,as:-.3,ae:-.8,aw:-1.4,bs:-.2,be:-.9},'giu'],[.60,{...G_DUE,p:1.05,cx:.42,hx:.7,as:-1.5,ae:-.3,aw:-1.5,bs:-1.4,be:-.4,bz:.4,ca:.22},'giu']],u,dt);mnUna(M,'g',u,.40,()=>mnTonfo(M,.10));}},
  // le anime che teneva gli scappano dalle mani verso l'alto
  shaman:{D:.75,f(M,u,dt){mnPosa(M,[[0,{}],[.20,{...G_DUE,p:.25,hx:.3,as:-.6,ae:-1.2,aw:-1.6,bs:-.6,be:-1.3},'giu'],[.45,{...G_DUE,p:-.34,cx:-.28,hx:-.6,as:-2.6,az:.6,ae:-.15,aw:-2.8,bs:-2.6,bz:.7,be:-.15},'va'],[.75,{...G_DUE,p:.70,cx:.30,hx:.7,as:-.9,ae:-.3,aw:-1.4,bs:-.8,be:-.3,bz:.5,ca:.75},'giu']],u,dt);
    if(u>.18&&u<.6&&Math.random()<dt*70)burst(M.x+rand(-.3,.3),M.y+rand(1.2,2.2),0x6aff9a,2,1.6,6,-.35);mnUna(M,'o',u,.5,()=>{if(M.p.orb)M.p.orb.visible=false;});mnUna(M,'g',u,.72,()=>mnTonfo(M,.14));}},
  // ferro pesante: un ginocchio, la spada per reggersi, poi giù
  knight:{D:.80,f(M,u,dt){const g=M.d*M.f>0?1:-1;mnPosa(M,[[0,{}],[.20,{...G_INC,p:.30,hx:.35,as:-.95,ae:-.5,aw:-.15,bs:-.3,be:-.9,bz:.35},'giu'],[.40,{...G_INC,p:.20,hx:-.05,as:-.95,ae:-.45,aw:-.1,bs:-.2,be:-1.0,bz:.5},'va'],[.78,g>0?{h0:-.5,k0:.9,h1:.1,k1:.5,p:.15,hx:.1,as:-1.9,ae:-.3,aw:-1.7,bs:-1.4,be:-.6,bz:.6,ca:1.46}:{h0:-.9,k0:1.2,h1:-.2,k1:.5,p:-.1,hx:-.2,as:-.4,az:.9,ae:-.2,aw:.2,bs:-.4,be:-.3,bz:1.1,ca:-1.46},'giu'],[.9,g>0?{h0:-.4,k0:.8,h1:.05,k1:.4,p:.10,hx:0,as:-1.8,ae:-.3,aw:-1.6,bs:-1.4,be:-.6,bz:.6,ca:1.50}:{h0:-.8,k0:1.1,h1:-.15,k1:.4,p:-.05,hx:-.1,as:-.4,az:1,ae:-.2,aw:.3,bs:-.4,be:-.3,bz:1.2,ca:-1.50}]],u,dt);
    mnUna(M,'k',u,.19,()=>mnTonfo(M,.12));mnUna(M,'g',u,.77,()=>{mnTonfo(M,.28,M.d*.8);sfx('block');});}},
  // cerca di restare in piedi, un passo, e viene giù come un albero
  brute:{D:.95,f(M,u,dt){const g=M.d*M.f>0?1:-1;mnPosa(M,[[0,{}],[.16,{h0:-.5,k0:.4,h1:.35,k1:.3,p:-.1*g+.1,hx:-.2,as:-.9,az:.9,ae:-.5,aw:-.8,bs:-.8,bz:1,be:-.6,ca:.08*g},'va'],[.42,{h0:.30,k0:.25,h1:-.45,k1:.35,p:.22*g,hx:.1,as:-1.5,az:1.1,ae:-.4,aw:-1.2,bs:-1.7,bz:1.1,be:-.5,ca:.20*g}],[.90,g>0?{h0:.1,k0:.15,h1:-.1,k1:.25,p:.05,hx:-.2,as:-2.3,az:.7,ae:-.5,aw:-2.2,bs:-2.1,bz:.8,be:-.6,ca:1.48}:{h0:-.5,k0:.5,h1:-.15,k1:.2,p:.1,hx:.35,as:-1.2,az:1.2,ae:-.2,aw:-1,bs:-1.1,bz:1.3,be:-.2,ca:-1.48},'giu'],[1.02,g>0?{h0:.05,k0:.1,h1:-.05,k1:.2,p:.03,hx:0,as:-2.2,az:.7,ae:-.5,aw:-2.1,bs:-2,bz:.8,be:-.6,ca:1.50}:{h0:-.2,k0:.3,h1:-.05,k1:.15,p:.04,hx:0,as:-.6,az:1.3,ae:-.1,aw:-.6,bs:-.5,bz:1.4,be:-.1,ca:-1.50}]],u,dt);
    mnUna(M,'p',u,.40,()=>mnTonfo(M,.12));mnUna(M,'g',u,.89,()=>{mnTonfo(M,.5,M.d*1.4);sfx('slam');});}},
  // un ginocchio, il muso che si alza ancora una volta, e giù con le corna per terra
  minotaur:{D:1.0,f(M,u,dt){mnPosa(M,[[0,{}],[.22,{...G_INC,p:.45,hx:.3,as:-1,ae:-.4,aw:-.2,bs:-1,be:-.4,bz:.3},'giu'],[.52,{...G_INC,p:-.10,cx:-.2,hx:-.5,as:-.4,az:.8,ae:-.9,aw:-.6,bs:-.4,be:-1,bz:.9},'va'],[.92,{h0:.05,k0:.5,h1:.1,k1:.3,p:.12,hx:.15,as:-1.6,az:.8,ae:-.6,aw:-1.5,bs:-1.7,be:-.6,bz:.9,ca:1.46,sx:.25},'giu'],[1.05,{h0:.05,k0:.3,h1:.08,k1:.2,p:.05,hx:-.05,as:-1.6,az:.9,ae:-.5,aw:-1.5,bs:-1.7,be:-.5,bz:1,ca:1.50,sx:.32}]],u,dt);
    mnUna(M,'k',u,.21,()=>mnTonfo(M,.2));mnUna(M,'r',u,.34,()=>{burst(M.x+M.f*.6,M.y+2.4,0xd8d0d0,8,3,1,-.1);});mnUna(M,'g',u,.91,()=>{mnTonfo(M,.5,M.f*1.6);sfx('slam');});}},
  // l'ombra si scioglie e rientra nel pavimento
  shade:{D:.62,via:1,f(M,u,dt){mnPosa(M,[[0,{}],[.18,{p:-.25,cx:-.2,hx:-.5,as:-2.0,az:1.1,ae:-.2,aw:-2.2,bs:-2,bz:1.1,be:-.2,h0:.1,k0:.2,h1:.2,k1:.3},'va'],[.60,{p:.5,hx:.6,as:-.6,az:.9,ae:-.2,aw:-.6,bs:-.6,bz:.9,be:-.2,h0:-.3,k0:.6,h1:.1,k1:.6},'giu']],u,dt);const k=Math.pow(moE(.12,.60,u),1.4),s=M.s0;M.root.scale.set(s*(1+.75*k),s*(1-.95*k),s*(1+.75*k));if(Math.random()<dt*60)burst(M.x+rand(-.6,.6),M.y+rand(0,1.8*(1-k)),Math.random()<.5?0x1a1030:0x6b4fa0,2,1.5,3,-.2);mnUna(M,'s',u,.10,()=>sfx('dash'));}}
};
const MN_C={
  // una botta: si allunga, si spiaccica e resta una pozza che trema
  slime:{D:.5,f(M,u,dt,N){const g=M.p.blobG;if(!N.q)N.q=[g.scale.y-1,3];mnUna(M,'s',u,.10,()=>{N.q[1]=-19;mnSchizzo(M,26,.3,null,8,1.2);sfx('land');});const q=clamp(moM(N,'q',u<.10?.45:-.88,u<.10?20:17,u<.10?.5:.30,dt),-.94,.6),l=1/Math.sqrt(Math.max(.16,1+q)),v=1-moE(1.6,3,u)*.6;
      g.scale.set(l*v*(1+Math.sin(u*31)*.03*Math.max(0,1-u)),(1+q)*v,l*v*(1-Math.sin(u*31)*.03*Math.max(0,1-u)));M.p.body.rotation.z=moM(N,'rz',0,12,.4,dt);if(u<1&&Math.random()<dt*9)burst(M.x+rand(-.6,.6),M.gy+.1,mnCol(M),1,1.2,2);}},
  // viene giù come una foglia: plana di qua e di là, poi si chiude nelle ali e resta un fagottino
  bat:{D:.75,vola:1,libero:1,f(M,u,dt,N){const p=M.p,b=p.body,Z=(i,s,o)=>{const g=p.wings[i],J=(p.snodi&&p.snodi.ala||[])[i]||[];g.rotation.set(0,s*moM(N,'y'+i,o.y,o.v,.6,dt),s*moM(N,'z'+i,o.z,o.v,.5,dt));if(J[0]){J[0].rotation.set(0,moM(N,'g'+i,o.g,o.v,.6,dt),moM(N,'p'+i,-o.p,o.v*.85,.5,dt));J[1].rotation.set(0,moM(N,'h'+i,o.g*.8,o.v*.8,.6,dt),moM(N,'q'+i,-o.p*.8,o.v*.7,.5,dt));}};
      M.gy=groundAt(M.x,M.y);if(!M.tg){if(!N.h){N.h=Math.max(.5,M.y-M.gy);N.x=M.x;N.w=TAU/.62;}      // più è alto, più scende svelto: in tutto mezzo secondo abbondante
        const f=u*N.w,sc=Math.max(2.1,N.h/.72),k=Math.abs(Math.cos(f));M.y+=(u<.07?2.2:-sc*(.45+.95*k))*dt;const x=N.x+M.d*(.5*Math.sin(f)+.45*u);if(x>G.bounds.left+.5&&x<rightBound(M.e)-.5)M.x=x;
        b.rotation.z=moM(N,'rz',-M.d*Math.cos(f)*.75,16,.6,dt);b.rotation.x=moM(N,'rx',.25,10,.6,dt);const c=Math.cos(f)*M.d;p.wings.forEach((g,i)=>{const s=i%2?1:-1;Z(i,s,{y:.12,z:.42+.22*c*s,g:.1,p:-.18,v:17});});
        if(M.y<=M.gy){M.y=M.gy;M.tg=M.t;mnTonfo(M,.03);}}
      else{const v=M.t-M.tg,m=moE(0,.30,v);p.wings.forEach((g,i)=>Z(i,i%2?1:-1,{y:1.25,z:-.05,g:.95,p:.75,v:15}));b.rotation.z=moM(N,'rz',-M.d*1.25,13,.55,dt);b.rotation.x=moM(N,'rx',.55,12,.6,dt);const q=.92-.10*m+(v>.4&&v<.9?Math.sin((v-.4)/.5*Math.PI)*.05:0);b.scale.setScalar(CV_PIP*q);b.position.y=lerp(b.position.y,.17,Math.min(1,dt*16));}}},
  // non era pieno di niente: si sgonfia e schizza via come un palloncino
  imp:{D:.55,via:1,libero:1,f(M,u,dt,N){const p=M.p;if(M.scoppiato){M.fine=1;return;}const k=clamp(u/.52,0,1);N.a=(N.a||0)+dt*(9+20*k);M.x+=(Math.cos(N.a)*3.4+M.d*3.2)*dt;M.y=Math.max(M.gy+.1,M.y+(Math.sin(N.a*1.3)*3.0+3.4*(1-k))*dt);const s=1.12-.72*k;p.g.scale.set(s*(1+Math.sin(u*70)*.10),s*(1-Math.sin(u*70)*.10),s);p.g.rotation.set(Math.sin(N.a)*.6,0,-M.d*N.a*1.2);p.belly.emissiveIntensity=2.2*(1-k);
      if(Math.random()<dt*80)burst(M.x,M.y+.5,Math.random()<.5?0xff7a2e:0xffd070,1,2.5,1.5,-.1);mnUna(M,'v',u,0,()=>sfx('jump'));mnUna(M,'p',u,.51,()=>{burst(M.x,M.y+.4,0xff7a2e,16,6,3,.2);burst(M.x,M.y+.4,0xfff27a,8,4,2,.1);sfx('orb');});}},
  // il lenzuolo si svuota: chi c'era dentro sale via
  wraith:{D:.65,via:1,vola:1,libero:1,f(M,u,dt,N){const p=M.p,k=moE(.08,.62,u);p.g.scale.set(1-.90*k,1+1.1*k,1-.90*k);p.g.position.y+=dt*(.4+5*k);p.g.rotation.x=lerp(p.g.rotation.x,-.35,dt*10);p.body.rotation.y+=dt*(3+26*k)*M.d;p.arms.forEach((a,i)=>{a.rotation.x=lerp(a.rotation.x,-2.9,dt*9);a.rotation.z=(i?1:-1)*(.9-.7*k);});if(Math.random()<dt*70)burst(M.x+rand(-.3,.3)*(1-k),M.y+rand(.2,1.6)+k*1.6,mnCol(M),1,1,4,-.3);mnUna(M,'s',u,.06,()=>sfx('orb'));}},
  // si ribalta e le zampe si chiudono
  spider:{D:.65,f(M,u,dt,N){const p=M.p,g=moE(.02,.34,u),ch=moE(.34,.62,u),z=1-moE(.5,1.3,u);p.g.rotation.set(p.g.rotation.x*(1-g),0,-M.d*Math.PI*g);p.g.position.set(0,.62*g*(1-.12*ch)+Math.sin(g*Math.PI)*.55,0);mnUna(M,'g',u,.33,()=>{mnTonfo(M,.06);N.y=[0,-2.4];});p.g.position.y+=moM(N,'y',0,18,.35,dt)*.4;const J=p.snodi&&p.snodi.zampa;
      p.legs.forEach((l,i)=>{const s=i%2?1:-1,k=Math.sin(M.t*(30+i*2)+i*2)*.30*z*(1-ch*.7);l.rotation.set(0,k*.5+s*[-.4,-.12,.15,.42][i>>1]*(1-ch*.5),s*(.25*g+k+.85*ch));if(J&&J[i]&&J[i][0])J[i][0].rotation.set(0,0,-.2*g-1.35*ch+k*.4);});}},
  // il cappello vola via come un tappo, sotto resta un gambo che si affloscia
  fungus:{D:.65,f(M,u,dt,N){const p=M.p;mnUna(M,'c',u,.05,()=>{mnPezzo(M,p.cap,[M.d*2.2,7.2,.5],.12,[2.5,-M.d*7]);mnSchizzo(M,26,1.5,0xd8c8a0,4,.05);mnSchizzo(M,12,1.5,null,6);sfx('orb');});const m=moE(.10,.55,u),ca=Math.pow(m,1.6),q=moM(N,'q',u<.08?.12:-.20*m,15,.3,dt);p.g.rotation.set(0,0,-M.d*1.36*ca);p.g.position.set(M.d*.1*ca,.14*ca,0);p.g.scale.set(1-q*.4-.12*m,1+q,1-q*.4-.12*m);mnUna(M,'g',u,.54,()=>mnTonfo(M,.08,M.d*.5));}},
  // torna pietra a mezz'aria e va in briciole sul pavimento
  gargoyle:{D:9,vola:1,vy:1.5,f(M,u,dt,N){const p=M.p,g=moE(0,.16,M.t),m=p.cvMat;if(m&&m.color){if(!M.c0)M.c0=m.color.clone();m.color.setRGB(lerp(M.c0.r,.52,g),lerp(M.c0.g,.52,g),lerp(M.c0.b,.56,g));}M.luce=1-g;p.wings.forEach((w,i)=>{const s=i%2?1:-1;w.rotation.set(0,s*.35,s*lerp(w.rotation.z*s,.9,Math.min(1,dt*12)));});p.body.rotation.x=lerp(p.body.rotation.x,-.35,dt*6);p.body.rotation.z-=M.d*dt*2.2*(M.tg?0:1);
      if(M.tg){mnTonfo(M,.22);sfx('boom');for(let i=0;i<13;i++){const c=new THREE.Mesh(chunkGeo,chunkMat([0x6e6e7a,0x80808c,0x565662][i%3]));c.scale.setScalar(rand(.6,1.9));c.position.set(M.x+rand(-.6,.6),M.gy+rand(.2,1.2),M.root.position.z+rand(-.3,.3));c.rotation.set(rand(0,3),rand(0,3),rand(0,3));c.castShadow=true;scene.add(c);const s=rand(1.5,5);G.chunks.push({m:c,vx:rand(-1,1)*s+M.d,vy:rand(1.5,5),vz:rand(-.8,1),rx:rand(-8,8),rz:rand(-8,8),t:0});}burst(M.x,M.gy+.5,0x9a9aa6,20,5,2,.6);M.fine=1;}}},
  // si pianta il pungiglione addosso: un tremito, e le zampe si aprono sotto il peso
  scorpion:{D:.8,f(M,u,dt,N){const p=M.p,J=p.snodi&&p.snodi.coda&&p.snodi.coda[0],a=moE(0,.12,u),c=moE(.14,.26,u),gi=moE(.28,.55,u),tr=u>.24&&u<.6?Math.sin(u*90)*.03:0,l=moE(.5,.85,u);
      p.g.rotation.set(-.22*a*(1-c)+.10*c*(1-gi),0,tr);p.g.position.y=.06*a*(1-gi)-.17*gi;p.tail.rotation.set(lerp(-.3*a,.62,c)*(1-l)-.95*l,.25*l,0);if(J)J.forEach((j,i)=>j.rotation.set(lerp([-.2,-.1,.3][i]*a,[.50,.42,.35][i],c)*(1-l)-[.10,.05,.02][i]*l,.18*l,0));mnUna(M,'p',u,.25,()=>{burst(M.x+M.f*.3,M.y+.9,0xa6e34a,14,4,3,.4);sfx('stab');});mnUna(M,'g',u,.54,()=>mnTonfo(M,.12));
      p.legs.forEach((g,i)=>{const s=i%2?1:-1;g.rotation.set(0,s*(i<2?-.35:i<4?0:.35)*gi,s*(.55*gi+tr*3));const q=p.snodi&&p.snodi.zampaS&&p.snodi.zampaS[i];if(q)q[0].rotation.set(0,0,-.45*gi);});p.claws.forEach((g,i)=>{const s=i?1:-1;g.rotation.set(-.35*a*(1-gi)+.12*gi,s*(.6*a*(1-gi)+.35*gi),0);});}},
  // il fuoco si spegne: si impenna, si gira sul fianco e fuma
  salamander:{D:.7,f(M,u,dt,N){const p=M.p,a=moE(0,.14,u)*(1-moE(.2,.4,u)),r=Math.pow(moE(.14,.52,u),1.3),J=p.snodi&&p.snodi.codaL&&p.snodi.codaL[0];M.luce=1-moE(.1,.6,u);p.g.rotation.set(-.45*a,0,-M.d*1.42*r);p.g.position.set(0,.10*a+.30*r+Math.sin(r*Math.PI)*.12,0);p.head.rotation.set(-.5*a+.1*r,.35*r*M.d*M.f,0);p.jaw.rotation.x=.55*a+.22*r;
      p.legs.forEach((g,i)=>{const s=i%2?1:-1,k=Math.sin(M.t*26+i*2)*.35*(1-moE(.5,1.1,u));g.rotation.set(0,(i<2?.3:-.3)*r+k*r,s*(-.25*r)+k*.4*r);});p.tail.rotation.set(.45*a,Math.sin(u*18)*.5*(1-r),0);if(J)J.forEach((j,i)=>j.rotation.set(.1*a,.25*r+Math.sin(u*18-i)*.3*(1-r),0));mnUna(M,'g',u,.50,()=>mnTonfo(M,.14));if(u<1.4&&Math.random()<dt*24)burst(M.x+M.f*rand(0,.9),M.y+.4,u<.4?0xff7a2e:0x5a5258,1,1.2,3,-.25);}},
  // la pupilla si spalanca, cade e si sgonfia
  eye:{D:.75,vola:1,vy:3,vx:1.4,f(M,u,dt,N){const p=M.p,a=!M.tg,v=a?0:M.t-M.tg,sg=moE(.06,.5,v);if(!a&&!N.giu){N.giu=1;N.q=[0,-8];mnTonfo(M,.12);mnSchizzo(M,16,.4,null,5);}const q=clamp(moM(N,'q',a?.10:-.58*sg,a?12:13,.24,dt),-.72,.3),x=1-q*.55;p.g.scale.set(x,1+q,x);p.g.position.y=lerp(p.g.position.y,a?.65:.50*(1+q),Math.min(1,dt*18));p.g.rotation.set(a?-.2:-.3*sg,0,N.r=(N.r||p.g.rotation.z)-(a?M.d*dt*6:0));if(!a)N.r=lerp(N.r,-M.d*.35,Math.min(1,dt*9));
      p.iris.scale.setScalar(a?1.5+Math.sin(M.t*50)*.12:lerp(1.4,.45,sg));M.luce=1-sg;const L=(p.snodi&&p.snodi.tent)||[],te=moM(N,'te',a?1.0:.85,11,.25,dt);(p.tent||[]).forEach((g,i)=>{const c=i/p.tent.length*TAU,o=Math.sin(M.t*(a?24:4)+i)*.2*(1-sg);g.rotation.set(-(te+o)*Math.sin(c),0,(te+o)*Math.cos(c));(L[i]||[]).forEach((j,k)=>j.rotation.set(0,0,a?.3:.1-.1*k+o*.4));});}}
};
/* ---------- Torre di Ferro: non muoiono, si rompono ---------- */
const mnScint=(M,x,y,n)=>burst(M.x+x,M.y+y,0xffc46a,n||8,5,3,.6,M.root.position.z+.3);
const MN_F={
  // la testa schizza via sulla sua molla, il resto cade dritto come un armadio e all'urto perde un braccio
  guard:{D:.7,rompe:1,f(M,u,dt){const R=M.p.rig,g=M.d*M.f>0?1:-1;if(!M.ev.fermo){mnUna(M,'t',u,.03,()=>{mnPezzo(M,R.head,[M.d*1.4,8.4,.5],.15,[6,-M.d*8]);mnScint(M,0,1.7,14);mcSbuffo(M.e,0,1.8,3,.18,0,2.5);sfx('block');});
      const tr=Math.sin(u*85)*.05*(1-moE(.2,.4,u));M.lega=.05;mnPosa(M,[[0,{}],[.10,{p:-.08+tr,tz:tr,as:-.5,az:.35,ae:-1.2,aw:-2.4,bs:-.7,bz:.35,be:-.9,h0:-.05,k0:.06,h1:.05,k1:.06}],[.24,{p:-.06,tz:tr,as:-.5,az:.35,ae:-1.2,aw:-2.4,bs:-.7,bz:.35,be:-.9,h0:-.05,k0:.06,h1:.05,k1:.06,ca:.10*g}],[.60,{p:0,as:-.5,az:.35,ae:-1.2,aw:g>0?-2.9:-.15,bs:-.7,bz:.35,be:-.9,h0:-.05,k0:.06,h1:.05,k1:.06,ca:1.50*g},'giu']],Math.min(u,.6),dt);
      mnUna(M,'fermo',u,.60,()=>{mnTonfo(M,.24,M.d*.8);sfx('slam');mnScint(M,M.d*1.1,.2,16);mnPezzo(M,R.arms[1].sh,[M.d*3.2,3.4,1.2],.10,[0,0],true);});}else{M.root.position.copy(M.rp);}if(M.ev.fermo&&!M.rp)M.rp=M.root.position.clone();}},
  // gli finisce la carica: si piega a scatti, si blocca, e poi va giù
  mage:{D:.85,rompe:1,f(M,u,dt){const R=M.p.rig;M.luce=u<.5?(Math.sin(u*70)>-.2?1-u*1.6:.1):.05;if(!M.ev.fermo){const n=Math.min(4,Math.floor(u/.10))/4,x=1.05*n;for(let i=1;i<5;i++)mnUna(M,'n'+i,u,i*.10,()=>{mnScint(M,0,1.5,4);if(audioOk())note(760-i*130,{dur:.04,vol:.025,type:'square'});});M.lega=.05;
      const c=moE(.50,.80,u);mnPosa(M,[[0,{p:x*.8,hx:x*.6,as:-.8+x*.5,az:.16,ae:-.95+x*.7,aw:lerp(-.1-x*.8,-2.9,c),bs:-.1-x*.3,be:-.35,h0:-.1-.25*n,k0:.1+.5*n,h1:.05,k1:.1+.4*n,ca:1.42*c*c}]],0,dt);if(M.p.orb&&M.p.orb.visible){M.p.orb.visible=false;burst(M.p.orb.getWorldPosition(mnA).x,mnA.y,0xffd070,12,4,2,.4);}
      mnUna(M,'fermo',u,.80,()=>{mnTonfo(M,.18,M.f*.7);sfx('land');mnScint(M,M.f*1.1,.2,12);mnPezzo(M,R.head,[M.f*3.4,2.4,.7],.15,[2,-M.f*11]);});}else M.root.position.copy(M.rp);if(M.ev.fermo&&!M.rp)M.rp=M.root.position.clone();}},
  // finisce la carica: battiti sempre più lenti, le ali si bloccano aperte e va giù di becco, piantato nel pavimento
  bat:{D:1.0,vola:1,libero:1,f(M,u,dt,N){const p=M.p,b=p.body,L=p.snodi&&p.snodi.alaC||[],Tk=[0,.06,.14,.25,.40],al=(z,y,z2,tr)=>p.wings.forEach((g,i)=>{if(M.ev['w'+i])return;const s=i%2?1:-1;g.rotation.set(tr||0,s*y,s*z);if(L[i])L[i][0].rotation.set(0,.3*y,z2);});M.gy=groundAt(M.x,M.y);
      if(!M.tg&&u<.42){let n=0;while(n<4&&u>=Tk[n+1])n++;mnUna(M,'n'+n,1,0,()=>{mnScint(M,0,.4,5);if(audioOk())note(900-n*150,{dur:.04,vol:.028,type:'square'});});al(mcS(N,'z',n%2?-.45:.80,17-n*2.6,.02,dt),.05,n%2?.2:-.25);M.y=Math.max(M.gy,M.y-(.35+n*.22)*dt);b.rotation.x=moM(N,'rx',-.15+.12*n,10,.4,dt);b.rotation.z=Math.sin(u*60)*.05;M.luce=1-n*.2;}
      else if(!M.tg){mnUna(M,'b',1,0,()=>{sfx('block');N.vy=0;mnScint(M,0,.5,10);});N.vy-=34*dt;M.y+=N.vy*dt;b.rotation.x=moM(N,'rx',1.42,22,.8,dt);b.rotation.z=0;al(mcS(N,'z',.62,14,.02,dt),.15,-.1);M.luce=.15;if(M.y<=M.gy+.02){M.y=M.gy;M.tg=M.t;}}
      if(M.tg){const v=M.t-M.tg,w=Math.exp(-v*5.5)*Math.sin(v*62);mnUna(M,'g',1,0,()=>{mnTonfo(M,.14);mnScint(M,0,.15,14);sfx('stab');N.rx=[1.42,0];});b.rotation.x=1.42+w*.10;b.rotation.z=w*.16;b.position.y=lerp(b.position.y,.30,Math.min(1,dt*30));al(.62+w*.35,.15,-.1+w*.3);M.luce=0;
        mnUna(M,'w0',v,.30,()=>{mnPezzo(M,p.wings[0],[-1.1,1.6,.7],.06,[3,4]);sfx('land');});}}},
  // il crogiolo si rovescia: il metallo fuso esce tutto, le gambe si piegano
  fungus:{D:.75,f(M,u,dt,N){const p=M.p,F=p.fon;if(!F||!F.g){M.fine=1;return;}const v=moE(.05,.40,u),gi=moE(.22,.62,u);p.cap.rotation.set(moM(N,'t',1.95*v,13,.45,dt),0,moM(N,'l',.25*gi*M.d,8,.3,dt));p.g.position.y=moM(N,'y',-.42*gi,17,.35,dt);F.g.forEach((g,i)=>g.rotation.set((i?.9:-.9)*gi,0,(i?1:-1)*.35*gi));F.b.forEach((g,i)=>g.rotation.set(lerp(-1.3*v,.2,gi),0,(i?1:-1)*(.3+.5*v)));F.m.rotation.x=moM(N,'m',-1.4*v,9,.15,dt);
      if(u>.12&&u<.65)for(let i=0;i<2;i++)burst(M.x+M.f*rand(.3,1.1),M.y+rand(.2,1),[0xff6a1e,0xffb04a,0xffe08a][i+(Math.random()<.4?1:0)],2,3,1.5,.9);mnUna(M,'v',u,.32,()=>{sfx('orb');fxRing(M.x+M.f*1.0,M.gy+.05,0,0xff7a1e,1.5,.5);mcSbuffo(M.e,.9,.3,4,.3,.6,2);});mnUna(M,'g',u,.60,()=>{mnTonfo(M,.16);sfx('land');});M.luce=1-moE(.3,1.2,u);}},
  // la faccia si spegne, la ruota va avanti da sola, sbanda e si corica
  imp:{D:1.0,scivola:1,vx:6.5,f(M,u,dt,N){const p=M.p,F=p.fon;if(M.scoppiato){M.fine=1;return;}if(!F||!F.r){M.fine=1;return;}mnUna(M,'f',u,.02,()=>{mnPezzo(M,F.f,[-M.d*1.2,5.5,.8],.10,[5,M.d*7]);mnScint(M,0,.6,14);});N.a=(N.a==null?F.r.rotation.z:N.a)-M.vx/.55*dt;F.r.rotation.z=N.a;const c=moE(.42,.78,u),b=u>.42?Math.sin((u-.42)*24)*.22*Math.exp(-(u-.42)*3.2):Math.sin(u*20)*.10;
      p.g.scale.setScalar(1);p.g.position.set(0,.02+.0*c,0);p.g.rotation.set(1.42*c+b,0,0);p.g.position.y=lerp(0,.12,c);mnUna(M,'g',u,.74,()=>{mnTonfo(M,.12);});if(u<.8&&Math.random()<dt*40)burst(M.x-M.d*.3,M.y+.2,Math.random()<.5?0xff7a1e:0xffc04a,1,1.8,2,.1);M.luce=1-moE(.4,1.4,u);}}
};
MN_F.slime=MN_C.slime;
/* ---------- la regia ---------- */
function mnNuova(c){const e=c.e,p=e&&e.parts;if(!MN.on||!p||!p.root||e.type==='boss'||e.pvp!=null||G.state==='cine'||typeof isThief==='function'&&isThief(e))return null;
  const R=p.rig,E=T2.on?MN_F[e.type]:R?MN_U[e.type]:MN_C[e.type];if(!E)return null;if(R?!(R.legs&&R.legs[0].foot&&R.pelvis&&R.model&&R.arms&&R.arms[1].wr):!p.cvOk&&!(e.type==='slime'&&p.blobG))return null;
  const root=p.root,gy=groundAt(e.x,e.y),aria=e.y>gy+.05;root.visible=true;if(p.bar)p.bar.visible=false;
  const M={e,E,p,root,t:0,tg:0,x:e.x,y:e.y,gy,vy:aria?(E.vy==null?2:E.vy):0,vx:(E.vx==null?1.6:E.vx)*(e.lastDir||-(e.face||1)),d:e.lastDir||-(e.face||1),f:e.face||1,z0:root.position.z,N:{},ev:{},pz:[],s0:e.sc||1,luce:1,scoppiato:e.scoppiato};
  root.rotation.set(0,0,0);if(!aria)M.tg=1e-4;
  if(R){if(R.vv)vvOff(R.vv.L);M.ini=ankCattura(R,ankPosa());R.model.rotation.y=M.f*Math.PI/2;R.model.scale.x=M.f*Math.abs(R.model.scale.x);if(E.rompe&&!mnSmonta(M))return null;}
  return M;}
function mnPasso(M,c,dt){M.t+=dt;c.t+=dt;const p=M.p,E=M.E,r=M.root,e=M.e;
  // caduto da un pezzo: non si ricalcola più niente, resta com'è finché non tocca a lui sprofondare
  if(M.ferma){if(c.giu!=null){const k=Math.max(0,(c.t-c.giu)/.8);r.position.y=M.yf-k*k*1.2;if(k>=1)mnVia(M);}return;}
  // il colpo lo spinge ancora un poco, poi l'attrito lo ferma
  if(!E.libero){const x=M.x+M.vx*dt;if(x>G.bounds.left+.5&&x<rightBound(e)-.5)M.x=x;else M.vx=0;M.vx*=Math.exp(-dt*(M.tg?(E.scivola?2.4:9):1.2));M.gy=groundAt(M.x,M.y);
    if(M.y>M.gy+.001){M.vy-=30*dt;M.y+=M.vy*dt;if(M.y<=M.gy){M.y=M.gy;M.vy=0;if(!M.tg)M.tg=M.t;}}}
  r.position.set(M.x,M.y,M.z0);const fl=Math.max(0,1-M.t/.16);for(const m of p.mats){if(!m.emissive)continue;if(fl>0&&!SETTINGS.calm){m.emissive.setHex(0xffffff);m.emissiveIntensity=.8*fl;}else if(m.userData.baseE){m.emissive.copy(m.userData.baseE);m.emissiveIntensity=(m.userData.baseI==null?1:m.userData.baseI)*M.luce;}else if(fl>0||m.emissiveIntensity>.02&&!M.spento)m.emissiveIntensity=0;}if(fl<=0)M.spento=1;
  E.f(M,M.t,dt,M.N);if(M.pz.length)mgPezzi(M,dt);
  if(!c.pool&&M.t>.45&&M.tg&&M.t>M.tg+.12&&G.scene==='tower'&&!E.via){c.pool=1;splat('floor',M.x,M.gy+.022,rand(-.25,.25),bloodOf(e),3.0,0,0);}
  e.x=M.x;e.y=M.y;if(M.fine||E.via&&M.t>E.D){mnVia(M);return;}
  if(M.tg&&M.t>Math.max(E.D,M.tg)+1.8&&(M.gy<=.01||c.giu!=null)){M.ferma=1;M.yf=r.position.y;try{mnFondi(M);}catch(x){console.warn('corpo',e.type,x);}}}
// un corpo fermo pesa poco: niente ombra, e i pezzi rigidi con lo stesso materiale diventano un disegno solo
function mnFondi(M){const root=M.root,by=new Map(),inv=new THREE.Matrix4(),V=new THREE.Vector3(),N3=new THREE.Matrix3(),R=[];root.updateMatrixWorld(true);inv.copy(root.matrixWorld).invert();
  const vis=(o,f)=>{if(!o.visible)return;f(o);for(const c of o.children)vis(c,f);};vis(root,o=>{if(!o.isMesh)return;o.castShadow=false;const g=o.geometry,a=g.attributes;if(o.isSkinnedMesh||o.isInstancedMesh||Array.isArray(o.material)||!a.position||g.morphAttributes&&g.morphAttributes.position||o.children.some(c=>c.isMesh))return;
    const k=o.material.uuid+'|'+o.renderOrder+'|'+o.receiveShadow+'|'+Object.keys(a).sort().map(n=>n+a[n].itemSize+(n==='position'||n==='normal'?'':a[n].array.constructor.name+a[n].normalized)).join();if(!by.has(k))by.set(k,[]);by.get(k).push(o);});
  for(const L of by.values()){if(L.length<2)continue;let n=0,m=0;for(const o of L){n+=o.geometry.attributes.position.count;m+=optTratto(o.geometry)[1];}const at=L[0].geometry.attributes,g=new THREE.BufferGeometry(),A={},id=n>65535?new Uint32Array(m):new Uint16Array(m);for(const k in at)A[k]=new(k==='position'||k==='normal'?Float32Array:at[k].array.constructor)(n*at[k].itemSize);
    let b=0,w=0;for(const o of L){const q=o.geometry.attributes,c=q.position.count,X=new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld),fl=X.determinant()<0;N3.getNormalMatrix(X);
      for(let i=0;i<c;i++){V.fromBufferAttribute(q.position,i).applyMatrix4(X).toArray(A.position,(b+i)*3);if(q.normal)V.fromBufferAttribute(q.normal,i).applyMatrix3(N3).normalize().toArray(A.normal,(b+i)*3);}
      for(const k in q)if(k!=='position'&&k!=='normal'){const z=q[k].itemSize,S_=q[k].array;if(q[k].isInterleavedBufferAttribute)return;for(let i=0;i<c*z;i++)A[k][b*z+i]=S_[i];}
      const I=o.geometry.index,[s,l]=optTratto(o.geometry);for(let i=s;i<s+l;i+=3){const t=j=>b+(I?I.getX(j):j);id[w++]=t(i);id[w++]=t(fl?i+2:i+1);id[w++]=t(fl?i+1:i+2);}b+=c;}
    for(const k in A)g.setAttribute(k,k!=='position'&&k!=='normal'&&at[k].isFloat16BufferAttribute?new THREE.Float16BufferAttribute(A[k],at[k].itemSize):new THREE.BufferAttribute(A[k],at[k].itemSize,k!=='position'&&k!=='normal'&&at[k].normalized));g.setIndex(new THREE.BufferAttribute(id,1));g.computeBoundingSphere();R.push([L,g]);}
  for(const [L,g] of R){const o=L[0],m=new THREE.Mesh(g,o.material);m.receiveShadow=o.receiveShadow;m.renderOrder=o.renderOrder;m.userData.skipOl=true;root.add(m);for(const q of L)q.visible=false;}}
function mnVia(M){M.fine=1;scene.remove(M.root);disposeObj(M.root);}
const _ucMn=updCorpses;updCorpses=function(dt){corpiConta();let ce=false;for(const c of G.corpses){if(c.mn===undefined)try{c.mn=mnNuova(c);}catch(x){console.warn('morte',c.e&&c.e.type,x);c.mn=null;}if(c.mn)ce=true;}if(!ce)return _ucMn.apply(this,arguments);
  const T=G.corpses,mie=T.filter(c=>c.mn);G.corpses=T.filter(c=>!c.mn);_ucMn.apply(this,arguments);for(const c of mie){try{mnPasso(c.mn,c,dt);}catch(x){console.warn('morte',c.e.type,x);mnVia(c.mn);}if(!c.mn.fine)G.corpses.push(c);}};
// il folletto che scoppia da sé è già scoppiato: niente corpo
const _ibMn=impBoom;impBoom=function(e){e.scoppiato=1;return _ibMn.apply(this,arguments);};
const _seMn=syncEnemy;syncEnemy=function(e){const r=_seMn.apply(this,arguments);if(MN.on&&e.type!=='boss'&&!e.mnPr){e.mnPr=1;if(MN_ROMPE().includes(e.type))mnPrepara(e);}return r;};
