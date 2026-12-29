/* =========================================================
   LE DUE SALE: ARMERIA REALE (armadio) E ALTARE DEGLI EROI (piedistallo)
   Quando si apre l'armadio o il piedistallo, al posto del seminterrato compare una sala costruita apposta:
   - armeria: due cavalieri di pietra alti il triplo dell'eroe, stendardi, lame alle pareti, pedana con anello di luce
     che prende il colore della rarità di quello che stai provando
   - altare: rosone, sfera di anelli d'oro che gira, armi piantate in cerchio e il colosso di pietra dell'eroe scelto che sale da terra
   Le luci sono quelle che la stanza aveva già, solo spostate: così la scheda grafica non deve ricompilare niente e non ci sono scatti.
   Trascinando sull'eroe lo si gira.
   ========================================================= */
const SALA_ST=new Set(['select','wardrobe','shop','ask','forge','board','menu']);   // gli stati in cui una sala può restare aperta
const SALA={on:null,set:{},via:[],luci:[],c:new THREE.Color(0xffb347),cT:new THREE.Color(0xffb347),t:0,rot:0,vr:0,giu:null,tocco:0,lampo:0,gesto:null,parte:null,sal:null};
const SL_MAT=()=>SALA.m||(SALA.m={pietra:mat(0x3b3944,{roughness:.9}),scura:mat(0x1d1c25,{roughness:.95}),chiara:mat(0x5d5a66,{roughness:.85}),lama:mat(0x4c4a56,{roughness:.6}),oro:toon(0xd9a441,{emissive:0x5a3a08,emissiveIntensity:.35}),ferro:toon(0x4c5262),
  luce:new THREE.MeshBasicMaterial({color:0xffb347}),alone:new THREE.MeshBasicMaterial({color:0xffb347,transparent:true,opacity:.55,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide})});
const slCil=(r0,r1,h,m,x,y,z,p,n)=>mesh(new THREE.CylinderGeometry(r0,r1,h,n||48),m,x,y,z,p);
const slAnello=(r,t,m,x,y,z,p,piatto)=>{const o=mesh(new THREE.TorusGeometry(r,t,8,72),m,x,y,z,p,true);if(piatto)o.rotation.x=Math.PI/2;return o;};
/* ---------- disegni: pavimento, rune, rosone, stendardo ---------- */
function slTex(w,h,f){const [c,g]=cv(w,h);f(g,w,h);const t=new THREE.CanvasTexture(c);t.minFilter=THREE.LinearMipmapLinearFilter;t.anisotropy=4;return t;}
const slPavimento=()=>slTex(1024,1024,(g,w)=>{const R=w/2;g.translate(R,R);g.fillStyle='#17161d';g.beginPath();g.arc(0,0,R,0,TAU);g.fill();
  const giri=[[.98,.80,28],[.78,.58,20],[.56,.36,14],[.34,0,8]];for(const [a,b,n] of giri)for(let i=0;i<n;i++){const s=TAU/n;g.fillStyle=shade(i%2?'#34323e':'#2a2833',rand(.82,1.15));g.beginPath();g.arc(0,0,R*a,i*s+.006/a,(i+1)*s-.006/a);g.arc(0,0,R*b,(i+1)*s-.006/a,i*s+.006/a,true);g.fill();}
  g.strokeStyle='#b98a35';for(const [r,l] of [[.985,7],[.79,5],[.57,6],[.35,7]]){g.lineWidth=l;g.beginPath();g.arc(0,0,R*r,0,TAU);g.stroke();}
  g.lineWidth=4;for(let i=0;i<8;i++){const a=i/8*TAU+TAU/16;g.beginPath();g.moveTo(Math.cos(a)*R*.35,Math.sin(a)*R*.35);g.lineTo(Math.cos(a)*R*.57,Math.sin(a)*R*.57);g.stroke();}
  g.fillStyle='#b98a35';for(let i=0;i<8;i++){const a=i/8*TAU;g.save();g.rotate(a);g.beginPath();g.moveTo(R*.60,0);g.lineTo(R*.68,R*.035);g.lineTo(R*.77,0);g.lineTo(R*.68,-R*.035);g.fill();g.restore();}
  for(let i=0;i<1600;i++){g.fillStyle=`rgba(${Math.random()<.5?'0,0,0':'255,240,210'},${Math.random()*.07})`;const a=Math.random()*TAU,r=Math.sqrt(Math.random())*R;g.fillRect(Math.cos(a)*r,Math.sin(a)*r,rand(2,7),rand(2,5));}});
const slRune=()=>slTex(512,512,(g,w)=>{const R=w/2;g.translate(R,R);g.strokeStyle=g.fillStyle='#fff';for(const [r,l] of [[.96,7],[.72,5]]){g.lineWidth=l;g.beginPath();g.arc(0,0,R*r,0,TAU);g.stroke();}
  g.lineWidth=7;const S=[[[0,-1],[0,1]],[[0,-1],[.7,-.2],[0,.2]],[[-.6,-1],[.6,1]],[[.6,-1],[-.6,1]],[[-.6,0],[.6,0]],[[-.6,1],[0,.2],[.6,1]],[[-.6,-1],[0,-.2],[.6,-1]]];
  for(let i=0;i<20;i++){g.save();g.rotate(i/20*TAU);g.translate(R*.84,0);g.scale(R*.07,R*.07);g.lineWidth=.42;for(const k of [i%7,(i*3+2)%7]){g.beginPath();S[k].forEach((p,j)=>g[j?'lineTo':'moveTo'](p[0],p[1]));g.stroke();}g.restore();}});
const slRosone=()=>slTex(512,512,(g,w)=>{const R=w/2;g.translate(R,R);g.fillStyle='#0a0910';g.fillRect(-R,-R,w,w);const pet=(r0,r1,n,k,off)=>{for(let i=0;i<n;i++){g.save();g.rotate((i+(off||0))/n*TAU);const q=rand(.45,1);g.fillStyle=`rgb(${[0,1,2].map(()=>Math.round(255*q)).join()})`;const m=(r0+r1)/2*R,a=(r1-r0)/2*R*.92,b=Math.PI*m/n*k;g.beginPath();g.ellipse(m,0,a,b,0,0,TAU);g.fill();g.restore();}};
  pet(.70,.95,24,.82);pet(.40,.69,12,.84,.5);pet(.14,.39,8,.80);g.fillStyle='#fff';g.beginPath();g.arc(0,0,R*.11,0,TAU);g.fill();});
const slStendardo=()=>slTex(128,256,(g,w,h)=>{g.fillStyle='#6d1420';g.fillRect(0,0,w,h);for(let i=0;i<w;i+=16){g.fillStyle=`rgba(0,0,0,${.06+.10*Math.abs(Math.sin(i*.2))})`;g.fillRect(i,0,8,h);}
  g.strokeStyle='#e0ab45';g.lineWidth=6;g.strokeRect(9,-10,w-18,h-14);g.fillStyle='#f0bd52';g.translate(w/2,h*.46);   // la fiamma dello studio
  g.beginPath();g.moveTo(0,-58);g.bezierCurveTo(10,-30,36,-14,30,16);g.bezierCurveTo(26,40,10,46,0,46);g.bezierCurveTo(-10,46,-26,40,-30,16);g.bezierCurveTo(-33,0,-22,-8,-18,-24);g.bezierCurveTo(-8,-18,-4,-34,0,-58);g.fill();
  g.fillStyle='#6d1420';g.beginPath();g.moveTo(2,-12);g.bezierCurveTo(6,4,16,10,12,26);g.bezierCurveTo(8,38,-8,38,-12,26);g.bezierCurveTo(-15,14,-2,8,2,-12);g.fill();});
/* ---------- pezzi comuni ---------- */
function slBase(g,r){const M_=SL_MAT();const p=mesh(new THREE.CircleGeometry(r,64),mat(0xffffff,{map:slPavimento(),roughness:.7}),0,0,0,g,true);p.rotation.x=-Math.PI/2;p.receiveShadow=true;
  const f=mesh(new THREE.PlaneGeometry(60,40),M_.scura,0,-.02,0,g,true);f.rotation.x=-Math.PI/2;f.receiveShadow=true;return p;}
function slColonna(g,x,z,h,r){const M_=SL_MAT();slCil(r,r*1.06,h,M_.pietra,x,h/2,z,g,10);for(let i=0;i<5;i++){const a=i/5*Math.PI;slCil(r*.20,r*.20,h,M_.chiara,x+Math.cos(a)*r*.98,h/2,z+Math.sin(a)*r*.98,g,8);}
  mesh(rbox(r*3,.34,r*3,.05),M_.chiara,x,.17,z,g);slCil(r*1.5,r*1.2,.24,M_.chiara,x,.46,z,g,12);slCil(r*1.6,r*1.1,.4,M_.chiara,x,h-.1,z,g,12);slAnello(r*1.14,.05,M_.oro,x,h-.42,z,g,true);slAnello(r*1.2,.05,M_.oro,x,.66,z,g,true);}
function slArco(g,x,z,y,w,m){const L=new THREE.CatmullRomCurve3([[-w,0],[-w*.94,w*.5],[-w*.55,w*1.15],[0,w*1.6],[w*.55,w*1.15],[w*.94,w*.5],[w,0]].map(p=>new THREE.Vector3(p[0],p[1],0)));return mesh(new THREE.TubeGeometry(L,40,w*.11,8,false),m,x,y,z,g);}
function slBraciere(S,g,x,z,h){const M_=SL_MAT();slCil(.07,.09,h,M_.ferro,x,h/2,z,g,8);for(let i=0;i<3;i++){const a=i/3*TAU,o=mesh(rbox(.06,.06,.5,.02),M_.ferro,x+Math.sin(a)*.2,.05,z+Math.cos(a)*.2,g);o.rotation.y=a;}
  slCil(.34,.16,.26,M_.oro,x,h+.1,z,g,16);slCil(.29,.29,.04,M_.luce,x,h+.22,z,g,16);const f=new THREE.Mesh(new THREE.SphereGeometry(.05,4,3),new THREE.MeshBasicMaterial({color:0xff9a3a}));f.position.set(x,h+.5,z);g.add(f);S.fiamme.push({o:f,s:1.25,up:-.42});}
function slRaggio(g,m,r0,r1,h,x,y,z){return mesh(new THREE.CylinderGeometry(r0,r1,h,40,1,true),m,x,y,z,g,true);}
function slBraci(S,g,n,rx,rz){const p=new Float32Array(n*3);for(let i=0;i<n;i++){p[i*3]=rand(-rx,rx);p[i*3+1]=rand(0,6);p[i*3+2]=rand(-rz,1.6);}const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.BufferAttribute(p,3));
  const o=new THREE.Points(b,new THREE.PointsMaterial({color:0xffc070,size:.045,transparent:true,opacity:.85,depthWrite:false,blending:THREE.AdditiveBlending}));o.frustumCulled=false;g.add(o);S.tinte.push([o.material,1.1]);
  S.anim.push((dt,t)=>{const a=b.attributes.position;for(let i=0;i<n;i++){let y=a.getY(i)+dt*(.25+(i%5)*.12);if(y>6)y=0;a.setY(i,y);a.setX(i,a.getX(i)+Math.sin(t*1.3+i)*dt*.12);}a.needsUpdate=true;});}
// figure scolpite trasformate in pietra
const SL_SASSO=(()=>{const P_={};EVS.forEach((s,i)=>P_[s]=[0x6a6774,0x565360,0x5d5a68,0x514e5b,0x625f6d,0x4d4a57,0x55525f,0x787582,0x6c6976,0x86764c,0x2c2a33,0x7a7784,0x8a8794,0x3c3a44,0x5a5765,0xffc46a,0x686573,0x7c7986][i]||0x5d5a68);for(const k in P_)if(k!=='gemma'){const h=P_[k];P_[k]=Math.round((h>>16)*.62)<<16|Math.round((h>>8&255)*.62)<<8|Math.round((h&255)*.66);}P_.mt={acciaio:.10,acciaio2:.08,oro:.15,gemma:0};return P_;})();
function slStatua(R,D){let pm=null;R.root.traverse(o=>{if(o.isSkinnedMesh&&o.material!==OUT){o.geometry=evGeo(D,SL_SASSO,'sasso');pm=o;}else if(o.isMesh&&!o.isSkinnedMesh&&o.material!==OUT)o.material=SL_MAT().chiara;else if(o.isPoints||o.isSprite)o.visible=false;});return pm;}
const slQ=new THREE.Vector3();
function slPosa(R,b){const A=R.arms,L=R.legs;L.forEach((l,i)=>{l.hip.rotation.set(0,(i?1:-1)*.10,(i?1:-1)*.10);l.knee.rotation.set(0,0,0);if(l.foot)l.foot.rotation.set(0,0,-(i?1:-1)*.10);});R.head.rotation.set(.20,0,0);
  for(const a of A){for(const o of [...a.wr.children])a.wr.remove(o);a.wr.rotation.set(.5,0,0);}
  const w=applyVariant(buildWeaponMesh('spada',2,null),{type:'spada',rarity:2,v:1}).g;w.traverse(o=>{if(o.isMesh&&o.material!==OUT)o.material=SL_MAT().lama;if(o.isPoints||o.isSprite)o.visible=false;});w.position.set(0,1.20,.36);w.scale.set(1.25,1.0,1.25);b.add(w);
  R.root.updateMatrixWorld(true);A.forEach((a,i)=>{slQ.set((i?1:-1)*.035,i?1.30:1.25,.34);R.model.localToWorld(slQ);R.chest.worldToLocal(slQ);slQ.sub(a.sh.position);catena2(a.sh,a.el,slQ,.34,.335,-1,1);});}

/* ---------- armeria ---------- */
// A: la sala comune. Chi ha una stanza sua (file 98u) la spegne e tiene la pedana
function slArmeria(){const g=new THREE.Group(),A=new THREE.Group(),M_=SL_MAT(),S={g,sala:A,fiamme:[],tinte:[],anim:[],cam:{}};g.add(A);const e=new THREE.Group();e.position.y=-.42;g.add(e);{const f=new THREE.Group();f.position.y=-.42;A.add(f);slBase(f,8.2);}
  slCil(2.25,2.35,.16,M_.pietra,0,.08,0,e);slCil(1.80,1.90,.15,M_.chiara,0,.235,0,e);slCil(1.38,1.46,.11,M_.scura,0,.365,0,e);slAnello(2.27,.035,M_.oro,0,.16,0,e,true);slAnello(1.82,.035,M_.oro,0,.31,0,e,true);
  const r=slAnello(1.40,.045,M_.luce,0,.415,0,e,true);const ru=mesh(new THREE.PlaneGeometry(2.6,2.6),M_.alone.clone(),0,.008,0,g,true);ru.material.map=slRune();ru.rotation.x=-Math.PI/2;S.tinte.push([ru.material,1]);S.anim.push(dt=>{ru.rotation.z+=dt*.18;});S.rune=ru;
  // parete di fondo: tre nicchie a sesto acuto
  mesh(new THREE.PlaneGeometry(34,14),M_.scura,0,6,-6.3,A,true);for(const [x,w] of [[0,2.15],[-4.9,1.55],[4.9,1.55]]){slArco(A,x,-5.9,3.1,w,M_.chiara);for(const s of [-1,1])slCil(w*.11,w*.11,3.5,M_.chiara,x+s*w,1.35,-5.9,A,8);
    mesh(new THREE.PlaneGeometry(w*1.9,6.4),mat(0x100f16),x,2.9,-6.2,A,true);}
  for(const s of [-1,1]){slColonna(A,s*2.75,-5.2,7.6,.30);slColonna(A,s*7.2,-4.6,7.6,.36);}
  // stendardi che ondeggiano
  const tx=slStendardo(),bm=mat(0xffffff,{map:tx,side:THREE.DoubleSide,roughness:.95});for(const [x,z,k] of [[0,-5.6,1.25],[-4.9,-5.6,1],[4.9,-5.6,1]]){const q=new THREE.PlaneGeometry(1.5*k,3.3*k,6,12),m=mesh(q,bm,x,3.9+.3*k,z,A,true);slCil(.045,.045,1.8*k,M_.oro,x,3.9+.3*k+1.66*k,z,A,8).rotation.z=Math.PI/2;const b=q.attributes.position,b0=b.array.slice();
    S.anim.push((dt,t)=>{for(let i=0;i<b.count;i++){const y=b0[i*3+1],d=(1.65*k-y)/3.3;b.setZ(i,Math.sin(t*1.5+d*4+x)*.12*d+Math.sin(b0[i*3]*5+t)*.03);}b.needsUpdate=true;});}
  // lame appese a ventaglio ai lati
  const lame=['spada','ascia','lancia','katana','martello','falce'];for(const s of [-1,1]){const V=new THREE.Group();V.position.set(s*4.0,1.75,-4.6);V.rotation.y=-s*.35;A.add(V);const sc=slCil(.5,.5,.1,M_.ferro,0,0,0,V,24);sc.rotation.x=Math.PI/2;slAnello(.5,.05,M_.oro,0,0,.06,V);
    lame.slice(s<0?0:3,s<0?3:6).forEach((w,i)=>{try{const b=applyVariant(buildWeaponMesh(w,3,null),{type:w,rarity:3,v:0}).g;b.traverse(o=>{if(o.isPoints||o.isSprite)o.visible=false;});const p=new THREE.Group();p.rotation.z=(i-1)*.95+(s<0?.1:-.1);b.position.y=-.55;b.rotation.y=Math.PI/2;p.add(b);p.position.z=.10+i*.05;V.add(p);}catch(x){}});}
  for(const s of [-1,1])slBraciere(S,A,s*2.35,-2.3,1.0);
  const ra=slRaggio(g,M_.alone.clone(),.55,1.5,7.5,0,3.7,0);ra.material.opacity=.07;S.tinte.push([ra.material,1]);S.raggio=ra;slBraci(S,A,46,4.5,4.5);
  // due cavalieri giganti di pietra, spada a terra
  const metti=()=>{const D=EV.dati.get('n_knight');if(!D||S.stat)return;S.stat=true;for(const s of [-1,1])try{const q=evAttacca(evSpoglia(BUILD.knight(),'n_knight',null)),R=q.rig;if(q.bar)q.bar.visible=false;slStatua(R,D);if(R.root.parent)R.root.parent.remove(R.root);const b=new THREE.Group();b.add(R.root);slPosa(R,b);b.scale.setScalar(1.82);b.position.set(s*2.5,.5,-3.9);b.rotation.y=-s*.34;A.add(b);mesh(rbox(2.0,.9,1.7,.06),M_.pietra,s*2.5,.06,-3.9,A);mesh(rbox(2.1,.10,1.8,.04),M_.oro,s*2.5,.45,-3.9,A);}catch(x){console.warn('statua',x);}};
  S.pronta=metti;metti();if(!S.stat&&EV.on)evCarica('n_knight').then(()=>{metti();if(SALA.on==='armeria')slMateriali(S);});
  S.luci=(c)=>[[1.8,3.2,3.8,0xffe6c4,.42,12],[-2.0,2.8,-1.5,c,.85,7],[2.0,2.8,-1.5,c,.85,7],[-2.35,1.9,-2.0,0xff9a3a,.75,6],[2.35,1.9,-2.0,0xff9a3a,.75,6],[0,5.0,-4.0,0xffb060,.55,9],[0,.4,1.3,c,.25,4]];
  return S;}

/* ---------- altare ---------- */
// A: la sala vera e propria (muri, colonne, bracieri). Chi ha un luogo tutto suo (file 98s) la spegne e tiene pedana, anelli e armi
function slAltare(){const g=new THREE.Group(),A=new THREE.Group(),M_=SL_MAT(),S={g,sala:A,fiamme:[],tinte:[],anim:[]};g.add(A);slBase(A,9.5);
  slCil(2.45,2.6,.17,M_.pietra,0,.085,0,g);slCil(1.85,1.98,.17,M_.chiara,0,.255,0,g);slCil(1.22,1.34,.18,M_.scura,0,.43,0,g);for(const [r,y] of [[2.47,.17],[1.87,.34]])slAnello(r,.035,M_.oro,0,y,0,g,true);
  slAnello(1.24,.05,M_.luce,0,.515,0,g,true);const ru=mesh(new THREE.PlaneGeometry(2.3,2.3),M_.alone.clone(),0,.53,0,g,true);ru.material.map=slRune();ru.rotation.x=-Math.PI/2;S.tinte.push([ru.material,1]);S.rune=ru;
  const ru2=mesh(new THREE.PlaneGeometry(7.4,7.4),M_.alone.clone(),0,.03,0,g,true);ru2.material.map=ru.material.map;ru2.material.opacity=.28;ru2.rotation.x=-Math.PI/2;S.tinte.push([ru2.material,1]);S.anim.push(dt=>{ru.rotation.z+=dt*.5;ru2.rotation.z-=dt*.08;});
  // fondo: rosone acceso del colore dell'eroe, navata di colonne
  mesh(new THREE.PlaneGeometry(40,18),M_.scura,0,8,-10.2,A,true);const ro=mesh(new THREE.CircleGeometry(3.1,48),new THREE.MeshBasicMaterial({map:slRosone(),color:0xffffff}),0,5.2,-10.0,A,true);S.tinte.push([ro.material,.9]);slAnello(3.2,.22,M_.chiara,0,5.2,-9.95,A);slAnello(3.45,.06,M_.oro,0,5.2,-9.8,A);
  for(const s of [-1,1]){for(const [x,z] of [[3.6,-3.4],[4.3,-6.2],[5.0,-9.0]])slColonna(A,s*x,z,8.5,.34);for(const [x,z] of [[3.6,-3.4],[4.3,-6.2]])mesh(rbox(.3,.3,3.1,.05),M_.chiara,s*(x+.35),7.4,z-1.4,A);}
  for(const z of [-3.4,-6.2])slArco(A,0,z,6.2,z===-3.4?3.6:4.3,M_.pietra);
  // raggio di luce che scende dal rosone
  const ra=slRaggio(g,M_.alone.clone(),.7,1.35,9,0,4.9,0);ra.material.opacity=.08;S.tinte.push([ra.material,1]);S.raggio=ra;
  // sfera di anelli d'oro dietro l'eroe
  const sf=new THREE.Group();sf.position.set(0,1.95,-1.7);g.add(sf);S.sfera=sf;[[1.78,.035,.35,0],[1.60,.03,-.5,.9],[1.42,.028,.7,-.7]].forEach(([r,t,v,in_],i)=>{const a=new THREE.Group();a.rotation.x=in_*.35;a.rotation.y=in_*.5;sf.add(a);const b=new THREE.Group();a.add(b);slAnello(r,t,M_.oro,0,0,0,b);
    for(let k=0;k<12;k++){const q=k/12*TAU,o=mesh(rbox(.05,k%3?.10:.20,.05,.01),k%3?M_.oro:M_.luce,Math.cos(q)*r,Math.sin(q)*r,0,b,true);o.rotation.z=q-Math.PI/2;}S.anim.push(dt=>{b.rotation.z+=dt*v*(1+SALA.lampo*5);});});
  // le armi delle classi piantate in cerchio
  ['ascia','falce','spada','katana','martello','lancia'].forEach((w,i)=>{try{const a=(i<3?-1:1)*(.62+(i%3)*.36),b=applyVariant(buildWeaponMesh(w,2,null),{type:w,rarity:2,v:1}).g;b.traverse(o=>{if(o.isPoints||o.isSprite)o.visible=false;});const p=new THREE.Group();p.position.set(Math.sin(a)*3.1,w==='spada'||w==='katana'?1.32:w==='lancia'?1.2:.75,.15-Math.cos(a)*2.2);p.rotation.set(0,a,(i<3?-1:1)*.10);
      if(w!=='spada'&&w!=='katana')b.rotation.set(Math.PI,0,0);b.scale.multiplyScalar(1.1);p.add(b);g.add(p);mesh(new THREE.DodecahedronGeometry(.26,0),M_.pietra,p.position.x,.08,p.position.z,g);}catch(x){}});
  for(const s of [-1,1])slBraciere(S,A,s*3.0,-.4,1.15);slBraci(S,A,70,5,7);
  S.luci=(c)=>[[1.6,4.0,4.4,0xffe6c4,.45,13],[-2.3,3.4,-1.4,c,.95,8],[2.3,3.4,-1.4,c,.95,8],[0,.8,-4.2,c,.75,8],[-3.0,2.1,-.1,0xff9a3a,.7,6],[3.0,2.1,-.1,0xff9a3a,.7,6],[0,5.4,-8.2,c,.7,8]];
  return S;}
// il colosso: la stessa figura dell'eroe scelto, di pietra, alta quattro volte
function slColosso(cls){const S=SALA.set.altare;if(!S||!EV.on)return;if(luoMetti(cls)){SALA.col=null;if(S.col){S.g.remove(S.col);disposeObj(S.col);S.col=null;}return;}const n=evNome(cls.id,0);if(SALA.col===n)return;SALA.col=n;evCarica(n).then(D=>{if(!D||SALA.col!==n||SALA.on!=='altare')return;if(S.col){S.g.remove(S.col);disposeObj(S.col);S.col=null;}
    try{const R=evCrea(cls,0,D);slStatua(R,D);const b=new THREE.Group();b.add(R.root);b.userData.vero=R;slPosa(R,b);b.scale.setScalar(3.2);b.position.set(0,-6.2,-6.9);S.g.add(b);S.col=b;S.colT=0;slMateriali(S);}catch(e){console.warn('colosso',e);}});}

/* ---------- entrare e uscire ---------- */
const slMateriali=S=>{S.g.traverse(o=>{if(o.isMesh)o.layers.enable(0);});};
const slVelo=document.createElement('div');slVelo.id='salaVelo';document.body.appendChild(slVelo);
function salaApri(quale,x,z,col){const S=SALA.set[quale]||(SALA.set[quale]=quale==='armeria'?slArmeria():quale==='bottega'?slBottega():slAltare());if(SALA.on)salaChiudi(true);SALA.on=quale;document.body.classList.add('in-sala');S.g.position.set(x,0,z);scene.add(S.g);S.g.visible=true;
  // via tutto il resto, luci comprese: le luci si spostano nella sala
  const tieni=new Set([hero&&hero.root,S.g,partI,trail,streak,bubble,flmI,cshI,hemi,sun,sun.target]);SALA.via=[];SALA.luci=[];
  for(const r of scene.children){if(tieni.has(r)||r.isLight||r.isInstancedMesh||!r.visible)continue;      // i piani della torre qui sono spenti e restano come sono
    r.traverse(o=>{if(o.isPointLight){let v=true;for(let p=o;p;p=p.parent)if(!p.visible)v=false;if(v)SALA.luci.push({l:o,c:o.color.clone(),i:o.intensity,d:o.distance,p:o.position.clone()});}else if((o.isMesh||o.isPoints||o.isSprite||o.isLine)&&o.visible){o.visible=false;SALA.via.push(o);}});}
  SALA.sal=[hemi.intensity,sun.intensity,hemi.color.getHex(),scene.background.getHex(),scene.fog.color.getHex(),scene.fog.near,scene.fog.far];hemi.intensity=.50;sun.intensity=.34;hemi.color.setHex(0x9aa4d8);scene.background.setHex(0x08070c);scene.fog.color.setHex(0x0a0910);scene.fog.near=9;scene.fog.far=26;
  SALA.c.setHex(col);SALA.cT.setHex(col);SALA.t=0;SALA.rot=0;SALA.vr=0;SALA.tocco=0;SALA.lampo=0;SALA.gesto=null;SALA.parte=null;
  flmCollect();for(const f of S.fiamme){FLMS.push(f);f.o.layers.disable(0);}
  slVelo.style.transition='none';slVelo.style.opacity=1;void slVelo.offsetWidth;slVelo.style.transition='';slVelo.style.opacity=0;
  const A=salaCam();camPos.copy(A.p).add(quale==='altare'?vtmp.set(0,2.6,5.5):vtmp.set(0,.9,3.2));camLook.copy(A.l).add(vtmp.set(0,quale==='altare'?1.6:.3,0));
  fxRing(x,quale==='altare'?.56:.05,z,col,3.2,.8);sfx('gate');}
function salaChiudi(muto){const S=SALA.set[SALA.on];if(!S)return;SALA.on=null;document.body.classList.remove('in-sala');scene.remove(S.g);for(const o of SALA.via)o.visible=true;for(const q of SALA.luci){q.l.color.copy(q.c);q.l.intensity=q.i;q.l.distance=q.d;q.l.position.copy(q.p);}SALA.via=[];SALA.luci=[];
  const s=SALA.sal;if(s){hemi.intensity=s[0];sun.intensity=s[1];hemi.color.setHex(s[2]);scene.background.setHex(s[3]);scene.fog.color.setHex(s[4]);scene.fog.near=s[5];scene.fog.far=s[6];SALA.sal=null;}
  if(!muto){atmKey='';slVelo.style.transition='none';slVelo.style.opacity=1;void slVelo.offsetWidth;slVelo.style.transition='';slVelo.style.opacity=0;G.snapCam=true;try{atmApply();}catch(e){}}}
const salaTinta=c=>{SALA.cT.set(c);};
// bagliore sull'eroe: quando indossi, potenzi o cambi eroe
function salaLampo(col,forte){if(!SALA.on)return;SALA.lampo=forte?1:.7;salaTinta(col);const r=hero.root.position;fxRing(r.x,r.y+.06,r.z,col,forte?3.4:2.2,.7);if(forte)fxRing(r.x,r.y+1.1,r.z+.2,col,1.9,.5,true,0);burst(r.x,r.y+1,col,forte?46:22,forte?6:4,3,.2,r.z+.3);}

/* ---------- inquadratura: l'eroe sta al centro dello spazio libero fra i pannelli ---------- */
const slP=new THREE.Vector3(),slL=new THREE.Vector3();let slDX=0;
function salaCam(){const arm=SALA.on==='armeria',S=SALA.set[SALA.on].g.position,t=G.time,fov=Math.tan(THREE.MathUtils.degToRad(camera.fov/2));let d,y,ly,gy=arm?0:.52;
  const k=arm?SALA.parte:null,dt=k==='elmo'?[2.5,1.72,1.66]:k==='guanti'?[3.6,1.2,1.12]:k==='corazza'?[3.5,1.45,1.28]:arm?[5.0,1.32,1.02]:[6.1,1.55,1.55];[d,y,ly]=dt;
  d*=arm?1:(camera.aspect<1.5?1.1:1);const box=$(arm?'wardrobe':'classes'),L=box.querySelector(arm?'#wrL':'.sel-list'),R=box.querySelector(arm?'.wr-bottom':'.sel-stats');let fr=0;if(!box.hidden&&L&&R){const a=L.getBoundingClientRect(),b=R.getBoundingClientRect();if(b.left>a.right)fr=((a.right+b.left)/2)/innerWidth*2-1;}
  slDX=-fr*fov*camera.aspect*d;const o=Math.sin(t*.22)*.16;slP.set(S.x+slDX+o,gy+y+Math.sin(t*.31)*.03,S.z+d);slL.set(S.x+slDX,gy+ly,S.z);return {p:slP,l:slL};}

/* ---------- ogni fotogramma ---------- */
const _ucSala=updCamera;
updCamera=function(dt){if(SALA.on&&!SALA_ST.has(G.state))salaChiudi();_ucSala(dt);if(!SALA.on)return;const S=SALA.set[SALA.on],t=G.time;SALA.t+=dt;SALA.lampo=Math.max(0,SALA.lampo-dt*1.5);SALA.c.lerp(SALA.cT,Math.min(1,dt*5));
  for(const f of S.anim)f(dt,t);const pl=1+Math.sin(t*2.2)*.12+SALA.lampo*1.6;M_luce();S.rune.material.opacity=Math.min(1,.50*pl);S.raggio.material.opacity=(.055+.02*Math.sin(t*1.1))*(1+SALA.lampo*5);
  for(const [m,q] of S.tinte)m.color.copy(SALA.c).multiplyScalar(q);
  if(S.col){S.colT+=dt;const e=1-Math.pow(1-Math.min(1,S.colT/1.5),3);S.col.position.y=-6.2*(1-e);if(S.colT<1.4&&Math.random()<.5)burst(S.g.position.x+rand(-1.6,1.6),.2,0x8a8794,1,1.6,1.5,.4,S.g.position.z-4.6);}
  // l'eroe gira col dito e poi torna piano a guardarti
  if(!SALA.giu){SALA.rot+=SALA.vr*dt;SALA.vr*=Math.exp(-dt*3.2);SALA.tocco=Math.max(0,SALA.tocco-dt);if(!SALA.tocco){SALA.rot-=Math.round(SALA.rot/TAU)*TAU;SALA.rot*=Math.exp(-dt*1.4);}}
  if(SALA.gesto){SALA.gesto.t+=dt;if(SALA.gesto.t>SALA.gesto.d)SALA.gesto=null;}
  RIM.c.value.copy(SALA.c).lerp(_lumC.set(0xffffff),.2);RIM.k.value=.60;FILLU.value=.05;};
function M_luce(){const M_=SL_MAT();M_.luce.color.copy(SALA.c).multiplyScalar(1.15+SALA.lampo*.6);}
// le luci della stanza, spostate nella sala (dopo il tremolio delle torce)
const _prSala=pixRender,slV=new THREE.Vector3();
pixRender=function(){if(SALA.on){const S=SALA.set[SALA.on],L=S.luci(SALA.c.getHex()),b=1+SALA.lampo*1.1,t=G.time;SALA.luci.forEach((q,i)=>{const c=L[i],l=q.l;if(!c){l.intensity=0;return;}slV.set(S.g.position.x+c[0],c[1],S.g.position.z+c[2]);l.parent.updateWorldMatrix(true,false);l.parent.worldToLocal(slV);l.position.copy(slV);l.color.set(c[3]);l.distance=c[5];l.intensity=c[4]*(c[3]===0xff9a3a?1+Math.sin(t*12+i)*.10:b);});}_prSala();};
/* ---------- girare l'eroe ---------- */
for(const id of ['wardrobe','classes','shop','forge','board']){const el=$(id);el.addEventListener('pointerdown',e=>{if(e.target!==el||!SALA.on)return;SALA.giu={x:e.clientX,id:e.pointerId,t:performance.now()};SALA.vr=0;try{el.setPointerCapture(e.pointerId);}catch(x){}});
  el.addEventListener('pointermove',e=>{const g=SALA.giu;if(!g||g.id!==e.pointerId)return;const dx=e.clientX-g.x,n=performance.now();SALA.rot+=dx*.011;SALA.vr=SALA.vr*.6+.4*dx*.011/Math.max(.008,(n-g.t)/1000);g.x=e.clientX;g.t=n;SALA.tocco=3.5;});
  for(const k of ['pointerup','pointercancel'])el.addEventListener(k,e=>{if(SALA.giu&&SALA.giu.id===e.pointerId){SALA.giu=null;SALA.vr=clamp(SALA.vr,-9,9);}});}
/* ---------- piedistallo ---------- */
const colCls=c=>c.fx||CLS_COL[c.id]||0x7ff0e4;
const _osSala=openSelect;openSelect=function(){_osSala();salaApri('altare',PED_X,PED_Z,colCls(G.cls));slColosso(G.cls);};
const _scSala=setClass;setClass=function(i){_scSala.apply(this,arguments);if(SALA.on==='altare'){salaLampo(colCls(G.cls),true);slColosso(G.cls);}};
const _csSala=closeSelect;closeSelect=function(){const r=_csSala.apply(this,arguments);if(G.state!=='select'&&SALA.on){SALA.col=null;salaChiudi();}return r;};
const _rsSala=renderSelect;renderSelect=function(){_rsSala.apply(this,arguments);let n=$('selNome');if(!n){n=document.createElement('div');n.id='selNome';$('classes').appendChild(n);}const c=G.cls,R=clsRar(c),ro=typeof ROLES!=='undefined'&&ROLES[roleOf(c)];n.style.setProperty('--rc','#'+colCls(c).toString(16).padStart(6,'0'));n.innerHTML=`<b>${esc(c.name)}</b><span style="color:${R.css}">${R.name}${rarTxt(c)?' · '+rarTxt(c):''}</span><span>${esc(c.wname)}${ro?' · '+esc(ro.name):''}</span>`;};
