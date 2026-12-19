
/* =========================================================
   BARILI ESPLOSIVI: barile scolpito, miccia che si consuma e uno scoppio vero
   Palla di fuoco fatta di sbuffi che cambiano colore (bianco, giallo, arancio, rosso, fumo), onda di fuoco a terra fin dove fa male,
   lingue di fiamma, doghe e cerchi che volano, terra bruciata. Tutti gli sbuffi sono un disegno solo: costa poco anche con più barili.
   Forme: eroi/c_scoppio (programma: modelli/oggetti/ambienti.py).
   ========================================================= */
const SCB={L:[],pronto:false,segni:[]},SC_MAX=110;
if(EV.on)setTimeout(()=>cvCarica('scoppio'),5200);
function scBarile(g){if(!EV.on||!CV_PAL.scoppio){if(EV.on)cvCarica('scoppio');return false;}scPrepara();arr(g,'scoppio.barile',{k:1.08,r:[0,rand(-.35,.35),0]});g.userData.sc=1;return true;}
/* ---------- sbuffi: una forma ripetuta, colore per copia, ombreggiatura già dipinta ---------- */
const scCol=(()=>{const K=[[0,0xfffbe0],[.10,0xffe36a],[.26,0xff9a22],[.44,0xe8481a],[.60,0x7a2a22],[.76,0x3c3038],[1,0x24202a]].map(([t,c])=>[t,new THREE.Color(c)]);return (t,o)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1];return o.copy(a[1]).lerp(b[1],clamp((t-a[0])/(b[0]-a[0]),0,1));};})();
function scForma(n){const D=avPezzo('scoppio.'+n),s=avGeo(D,arrP('scoppio.'+n),'a'),g=new THREE.BufferGeometry(),N=s.attributes.normal,c=new Float32Array(N.count*3);for(let i=0;i<N.count;i++){const y=N.getY(i),q=y>.35?1:y>-.15?.86:.66;c[i*3]=q;c[i*3+1]=q*(.55+.45*q);c[i*3+2]=q*(.4+.6*q);}      // tre toni netti, come il resto del gioco
  g.setAttribute('position',s.attributes.position);g.setAttribute('color',new THREE.BufferAttribute(c,3));g.setIndex(s.index);g.userData.keep=true;return g;}
function scPrepara(){if(SCB.pronto)return;SCB.pronto=true;SCB.M={};const mb=new THREE.MeshBasicMaterial({vertexColors:true}),mo=new THREE.MeshBasicMaterial({color:0x2a0c08,side:THREE.BackSide});mb.userData.keep=mo.userData.keep=true;
  for(const n of ['nuvola','nuvola2','lingua']){const g=scForma(n),q=n==='lingua'?30:SC_MAX,a=new THREE.InstancedMesh(g,mb,q),b=new THREE.InstancedMesh(g,mo,q);a.setColorAt(0,new THREE.Color(1,1,1));for(const m of [a,b]){m.frustumCulled=false;m.count=0;m.userData.keep=true;scene.add(m);}b.renderOrder=-1;SCB.M[n]={a,b,q};}
  SCB.bruc=slTex(256,256,(g,w)=>{const R=w/2,q=g.createRadialGradient(R,R,0,R,R,R);q.addColorStop(0,'rgba(8,5,5,.92)');q.addColorStop(.35,'rgba(14,9,8,.78)');q.addColorStop(.7,'rgba(20,12,10,.35)');q.addColorStop(1,'rgba(20,12,10,0)');g.fillStyle=q;g.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,r=R*(i%2?.98:rand(.62,.86));g[i?'lineTo':'moveTo'](R+Math.cos(a)*r,R+Math.sin(a)*r);}g.fill();});
  }
const scP=o=>{if(SCB.L.length<SC_MAX+30)SCB.L.push(Object.assign({t:0,n:Math.random()<.5?'nuvola':'nuvola2',rx:rand(0,6),ry:rand(0,6),sp:rand(-2.5,2.5),vx:0,vy:0,vz:0,k:3,su:0,da:0,a:1},o));};
const scO=new THREE.Object3D(),scK=new THREE.Color();
function scTick(dt){const L=SCB.L;if(!SCB.pronto)return;const M=SCB.M;if(!L.length){for(const n in M)M[n].a.count=M[n].b.count=0;}
  else{const c={nuvola:0,nuvola2:0,lingua:0};for(const p of L){if(p.da>0){p.da-=dt;continue;}p.t+=dt;const f=Math.exp(-dt*p.k);p.vx*=f;p.vy=p.vy*f+p.su*dt;p.vz*=f;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.ry+=p.sp*dt;const u=p.t/p.d;if(u>=1)continue;const m=M[p.n],i=c[p.n];if(i>=m.q)continue;c[p.n]++;
      const g=u<.22?1-Math.pow(1-u/.22,3):u<.55?1+(u-.22)*.25:(1.08)*(1-Math.pow((u-.55)/.45,1.7)),s=Math.max(.001,p.s*g);scO.position.set(p.x,Math.max(p.y,s*.25),p.z);
      if(p.n==='lingua'){scO.rotation.set(0,p.ry,p.rz||0,'ZYX');scO.scale.set(s*.8,s*p.a,s*.8);}else{scO.rotation.set(p.rx,p.ry,0);scO.scale.setScalar(s);}scO.updateMatrix();m.a.setMatrixAt(i,scO.matrix);m.a.setColorAt(i,scCol(clamp(u*(p.cv||1)+(p.c0||0),0,1),scK));
      if(p.n==='lingua')scO.scale.multiplyScalar(1.12);else scO.scale.setScalar(s+.055);scO.updateMatrix();m.b.setMatrixAt(i,scO.matrix);}
    for(const n in M){const m=M[n];m.a.count=m.b.count=c[n];m.a.instanceMatrix.needsUpdate=m.b.instanceMatrix.needsUpdate=true;m.a.instanceColor.needsUpdate=true;}SCB.L=L.filter(p=>p.t<p.d);}
  if(SCB.segni.length)SCB.segni=SCB.segni.filter(q=>{q.t+=dt;q.m.material.opacity=.95*clamp((14-q.t)/4,0,1);const r=clamp(1-q.t*1.6,0,1);q.m.material.color.setRGB(1+r*2.2,1+r*.7,1);if(q.t>14||!q.m.parent){if(q.m.parent)q.m.parent.remove(q.m);q.m.geometry.dispose();q.m.material.dispose();return false;}return true;});}
const _upSc=updParticles;updParticles=function(dt){_upSc.apply(this,arguments);try{scTick(dt);}catch(e){}};
/* ---------- miccia: la scintilla la percorre, il cerchio a terra mostra fin dove arriva ---------- */
const SC_MIC=[[.24,1.37,.08],[.20,1.25,.10],[.15,1.13,.10],[.17,1.21,.06],[.11,1.25,.03],[.03,1.19,.01],[0,1.08,0]];
function scMiccia(h){const g=h.g;if(h.mic)return;h.mic=new THREE.Mesh(new THREE.SphereGeometry(.05,5,4),new THREE.MeshBasicMaterial({color:0xffb040}));(g.children[0]||g).add(h.mic);FLMS.push({o:h.mic,s:.42,up:-.12});h.mic.layers.disable(0);
  scPrepara2();const r=h.anello=new THREE.Group();r.position.set(h.x,.035,-.2);levelGroup.add(r);const col=0xff8a30,add=(g2,o)=>{const m=new THREE.Mesh(g2,new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:o,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));m.rotation.x=-Math.PI/2;m.renderOrder=2;r.add(m);return m;};
  h.an1=add(new THREE.RingGeometry(BAR_R-.16,BAR_R,64),.75);h.an2=add(new THREE.CircleGeometry(BAR_R,48),.13);h.an3=add(new THREE.RingGeometry(.94,1,64),.9);r.scale.set(1,1,.46);popNum(h.x,2.1,'Miccia accesa!','xp');if(sbOk())S_('fire',.35,{rate:1.5,dur:.9});}
const scPrepara2=()=>{if(EV.on&&CV_PAL.scoppio)scPrepara();};
function scBrucia(h,dt){const u=clamp(1-h.t,0,1),q=u*(SC_MIC.length-1),i=Math.min(SC_MIC.length-2,Math.floor(q)),a=SC_MIC[i],b=SC_MIC[i+1],f=q-i,t=G.time;if(h.mic)h.mic.position.set(lerp(a[0],b[0],f),lerp(a[1],b[1],f),lerp(a[2],b[2],f));
  // si gonfia e trema sempre di più, con tre scatti
  const p=Math.pow(Math.max(0,Math.sin(u*u*19)),3),tr=u*u*.05;h.g.scale.set(1+u*.10+p*.10,1+u*.04-p*.05,1+u*.10+p*.10);h.g.position.x=h.x+Math.sin(t*71)*tr;h.g.rotation.z=Math.sin(t*57)*tr*.9;
  if(Math.random()<.7)burst(h.x+.15,1.35,0xffd27a,1,2.4,1.6,.35,-.6);if(h.an1){h.an1.material.opacity=.45+.45*p;h.an2.material.opacity=.07+u*.14+p*.10;h.an3.scale.setScalar(Math.max(.05,BAR_R*(1-((1-u)*1.0))));}}
/* ---------- lo scoppio ---------- */
function scScoppio(h){const x=h.x,z=-.5,R=BAR_R;if(h.anello){levelGroup.remove(h.anello);disposeObj(h.anello);h.anello=null;}scPrepara2();const calmo=SETTINGS.calm;
  sfx('boom');if(sbOk()){S_('boom',1,{rate:.72});S_('fire',.9,{rate:.75,at:.05});S_('rock',.6,{at:.16,rate:.8});S_('wood',.7,{at:.05,rate:.8});}
  shake(calmo?.2:.55);G.camPunch=Math.max(G.camPunch||0,.34);G.hitstop=Math.max(G.hitstop||0,.06);flashLight(x,1.6,0xffa040,4.2,.55);
  fxRing(x,.12,z,0xffc46a,R*1.02,.38);fxRing(x,1.1,z,0xffe9b0,2.6,.22,true);burst(x,1,0xffd27a,34,13,5,.45);burst(x,1,0xff7a2e,30,10,6,.5);spray(x,.9,0x3a2a20,16,9,3);
  if(!SCB.pronto)return;
  // cuore: pochi sbuffi grandi; colonna: salgono e diventano fumo; onda: corre a terra fino al bordo del cerchio
  for(let i=0;i<9;i++){const a=i/9*TAU+rand(-.3,.3),r=i?rand(.5,1.25):0;scP({x:x+Math.cos(a)*r*.5,y:1.0+Math.sin(a)*r*.45,z:z+rand(-.3,.6),vx:Math.cos(a)*r*5,vy:Math.sin(a)*r*3.4+1.2,vz:rand(-1,2.4),s:i?rand(.85,1.25):1.7,d:rand(.62,.86),k:4.5,su:2});}
  for(let i=0;i<8;i++)scP({x:x+rand(-.35,.35),y:rand(.8,1.6),z:z+rand(-.3,.3),vx:rand(-1,1),vy:rand(6,12),vz:rand(-.4,.8),s:rand(.62,1.05),d:rand(.95,1.5),k:3.4,su:2.2,da:i*.018,cv:.95});
  for(let i=0;i<6;i++){const a=i/6*TAU;scP({x:x+Math.cos(a)*.5,y:3.3,z:z+Math.sin(a)*.4,vx:Math.cos(a)*4.6,vy:rand(1.6,2.8),vz:Math.sin(a)*2,s:rand(.75,1.0),d:rand(1.0,1.4),k:3.2,su:1.4,da:.14+rand(0,.05),c0:.12});}
  for(let i=0;i<26;i++){const s=i%2?1:-1,v=rand(.35,1),a=rand(-.9,.9);scP({x:x+s*.6,y:.32,z:z+rand(-.4,.6),vx:s*Math.cos(a*.5)*R*4.3*v,vy:rand(.2,1.6),vz:Math.sin(a)*4.2,s:rand(.36,.66)*(1.25-v*.45),d:rand(.42,.70),k:4.4,su:1.5,cv:1.05});}
  for(let i=0;i<14;i++){const a=(i/13-.5)*2.7+rand(-.1,.1);scP({n:'lingua',x:x+Math.sin(a)*.5,y:.9+Math.cos(a)*.4,z:z+rand(0,.8),vx:Math.sin(a)*13,vy:Math.max(.5,Math.cos(a)*12),s:rand(.75,1.2),a:rand(1.0,1.7),d:rand(.26,.42),k:5,rz:-a,cv:.62,sp:0});}
  for(let i=0;i<7;i++)scP({x:x+rand(-2.6,2.6),y:rand(.3,.8),z:z+rand(-.6,.8),vx:rand(-.5,.5),vy:rand(.8,1.8),s:rand(.26,.48),d:rand(1.2,2.0),k:.8,su:.9,da:rand(.25,.55),c0:.52,cv:.5});
  // pezzi del barile
  const pezzo=(n,vx,vy,vz,rx,rz)=>{const g=new THREE.Group();g.position.set(x+rand(-.3,.3),rand(.5,1.1),z+rand(0,.4));g.rotation.set(rand(0,6),rand(0,6),rand(0,6));arr(g,'scoppio.'+n,{});scene.add(g);G.chunks.push({m:g,vx,vy,vz,rx,rz,t:0});};
  for(let i=0;i<9;i++)pezzo(i%3?'doga2':'doga',rand(3,11)*(i%2?1:-1),rand(8,16),rand(-1.5,2.2),rand(-15,15),rand(-15,15));for(let i=0;i<3;i++)pezzo('cerchio',rand(3,8)*(i%2?1:-1),rand(9,15),rand(-.8,1.8),rand(-9,9),rand(-9,9));
  const m=mesh(new THREE.PlaneGeometry(5.6,3.1),new THREE.MeshBasicMaterial({map:SCB.bruc,transparent:true,depthWrite:false}),x,.022,-.35,levelGroup,true);m.rotation.x=-Math.PI/2;m.rotation.z=rand(-.2,.2);m.renderOrder=1;SCB.segni.push({m,t:0});}
// la prima volta la scheda video deve preparare questi materiali: si fa mentre il piano si carica
const _sfSc=startFloor;startFloor=function(){SCB.L=[];SCB.segni=[];const r=_sfSc.apply(this,arguments);if(SCB.pronto&&(G.haz||[]).some(h=>h.k==='barile'))for(const n of ['nuvola','lingua'])scP({n,x:P.x,y:-30,z:0,s:.01,d:.12,k:0});return r;};
