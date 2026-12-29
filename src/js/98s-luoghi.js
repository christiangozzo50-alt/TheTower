
/* =========================================================
   IL LUOGO DI OGNI EROE: lo sfondo del piedistallo delle classi
   Al posto della sala col rosone si vede casa sua: cortile del castello, giardino dei ciliegi, cimitero... Restano pedana, anelli d'oro e armi.
   Forme: modelli/oggetti/luoghi.py → eroi/c_l_<eroe>-4.bin (si scaricano solo quando si guarda quell'eroe). Cielo, terreno e luci sono qui.
   Per aggiungerne uno: una voce in LUO. Chi non c'è tiene la sala di prima.
     cielo(g,w,h) e terra(g,w): disegni · f: [colore dello sfondo, nebbia da, a] · sole: [hemi, forza, sole, forza, colore del sole]
     metti(a,L): a(nome,opzioni) posa un arredo · aria: [come si muove, quanti, colori, misura] · luci(c): come S.luci delle sale
   ========================================================= */
const LUO={},LUOS={on:null,m:{},ver:0};
const luRnd=s=>()=>{s=s*16807%2147483647;return s/2147483647;};
const luGrad=(g,w,h,L)=>{const q=g.createLinearGradient(0,0,0,h);L.forEach(([p,c])=>q.addColorStop(p,c));g.fillStyle=q;g.fillRect(0,0,w,h);};
function luNube(g,x,y,r,c,R){g.fillStyle=c;for(let i=0;i<9;i++){g.beginPath();g.ellipse(x+(R()-.5)*r*3.4,y+(R()-.5)*r*.35,r*(.5+R()*.6),r*(.16+R()*.16),0,0,TAU);g.fill();}}
function luMonti(g,w,h,y,amp,c,R,k){g.fillStyle=c;g.beginPath();g.moveTo(0,h);let v=0;for(let x=0;x<=w;x+=w/k){v=R();g.lineTo(x,y-amp*v);}g.lineTo(w,h);g.fill();}
function luDisco(g,x,y,r,c,al){const q=g.createRadialGradient(x,y,r*.8,x,y,r*3.4);q.addColorStop(0,al);q.addColorStop(1,al.replace(/[\d.]+\)$/,'0)'));g.fillStyle=q;g.fillRect(x-r*4,y-r*4,r*8,r*8);g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill();}
// lastricato a giri, coi colori dati: [fuga, pietre...]
function luLastre(g,w,C,R,giri){const q=w/2;g.fillStyle=C[0];g.fillRect(0,0,w,w);g.save();g.translate(q,q);let r0=.10;for(let k=0;k<giri;k++){const r1=r0+1.32/giri,n=Math.round(TAU*(r0+r1)/2/(1.32/giri*1.25)),of=R();for(let i=0;i<n;i++){const s=TAU/n,p=.012/r1;g.fillStyle=C[1+Math.floor(R()*(C.length-1))];g.beginPath();g.arc(0,0,q*(r1-.008),(i+of)*s+p,(i+1+of)*s-p);g.arc(0,0,q*(r0+.008),(i+1+of)*s-p,(i+of)*s+p,true);g.fill();}r0=r1;}g.restore();}
const luMacchie=(g,w,n,c,a,b,R)=>{for(let i=0;i<n;i++){g.fillStyle=c[Math.floor(R()*c.length)];g.beginPath();g.ellipse(R()*w,R()*w,a+R()*(b-a),(a+R()*(b-a))*.6,R()*3,0,TAU);g.fill();}};

LUO.cavaliere={f:[0xd99a6a,16,48],sole:[0xd8c4d0,.50,.46,0xffc890],
  cielo(g,w,h){const R=luRnd(7);luGrad(g,w,h,[[0,'#263c74'],[.36,'#44599a'],[.54,'#8a6f9c'],[.70,'#cf8a72'],[.82,'#e8ab72'],[1,'#b87a5c']]);for(const [x,y,r] of [[.16,.30,60],[.80,.24,70],[.34,.48,40],[.66,.44,46],[.93,.50,44]]){luNube(g,x*w,y*h,r,'rgba(196,140,140,.42)',R);luNube(g,x*w,y*h-6,r*.7,'rgba(232,176,150,.42)',R);}
    luMonti(g,w,h,h*.84,h*.12,'#6f5c80',R,14);luMonti(g,w,h,h*.90,h*.08,'#4c4468',R,22);},
  terra(g,w){const R=luRnd(3);luLastre(g,w,['#4a4238','#8d8378','#7d746c','#9a8f82','#857a70'],R,13);luMacchie(g,w,70,['rgba(86,122,58,.5)','rgba(70,104,50,.4)'],4,16,R);},
  metti(a,L){a('mura',{p:[0,0,-3.4]});a('porta',{p:[0,0,-3.2],k:.86});a('armi',{p:[-3.9,0,-3.0],r:[0,.42,0],k:1.05});a('manichino',{p:[3.7,0,-2.7],r:[0,-.45,0],k:1.15});a('fieno',{p:[5.2,0,-4.3],r:[0,-.35,0],k:1.1});a('fieno',{p:[-6.2,0,-4.9],r:[0,.6,0],k:1});
    // stendardi azzurri dalle torri, mossi dal vento
    const tx=slTex(96,224,(g,w,h)=>{g.fillStyle='#2f62b8';g.fillRect(0,0,w,h);g.fillStyle='#244c92';for(let i=0;i<w;i+=16)g.fillRect(i,0,7,h);g.strokeStyle='#e0ab45';g.lineWidth=8;g.strokeRect(6,-8,w-12,h+2);g.fillStyle='#f4f0e4';g.fillRect(w/2-7,h*.28,14,h*.40);g.fillRect(w/2-24,h*.38,48,14);}),bm=mat(0xffffff,{map:tx,side:THREE.DoubleSide,roughness:.95});
    for(const s of [-1,1]){const q=new THREE.PlaneGeometry(.92,2.3,4,10),m=mesh(q,bm,s*2.36,2.75,-8.33,L.g,true);const b=q.attributes.position,b0=b.array.slice();L.anim.push((dt,t)=>{for(let i=0;i<b.count;i++){const d=(1.15-b0[i*3+1])/2.3;b.setZ(i,Math.sin(t*1.7+d*4+s)*.14*d+.04);b.setX(i,b0[i*3]+Math.sin(t*.9+d*2+s)*.06*d);}b.needsUpdate=true;});}},
  fiamme:[[-1.42,2.05,-8.9,.8],[1.42,2.05,-8.9,.8]],aria:['pulviscolo',46,[0xffe2a8,0xfff3d8],.05],
  luci:c=>[[1.8,3.6,4.2,0xffe6c4,.50,10],[-2.3,3.2,-1.2,c,.55,6],[2.3,3.2,-1.2,c,.55,6],[0,1.6,-10.2,0xffb060,.9,5],[-1.5,2.3,-8.2,0xff9a3a,.45,4],[1.5,2.3,-8.2,0xff9a3a,.45,4],[0,.6,1.4,c,.25,4]]};

LUO.samurai={f:[0x5a4a86,15,46],sole:[0xb4a4e0,.50,.36,0xffc0cc],
  cielo(g,w,h){const R=luRnd(19);luGrad(g,w,h,[[0,'#231f4e'],[.40,'#54428a'],[.66,'#b06a9a'],[.84,'#f0a08e'],[1,'#e8907e']]);for(let i=0;i<120;i++){g.fillStyle=`rgba(255,240,255,${.3+R()*.6})`;g.fillRect(R()*w,R()*h*.45,2,2);}luDisco(g,w*.60,h*.41,46,'#ffe6cc','rgba(255,190,190,.38)');g.fillStyle='rgba(236,206,190,.55)';for(const [x,y,r] of [[-14,-8,11],[13,12,8],[4,-24,6]]){g.beginPath();g.arc(w*.60+x,h*.41+y,r,0,TAU);g.fill();}
    for(const [x,y,r] of [[.20,.46,56],[.86,.52,50],[.50,.60,60]])luNube(g,x*w,y*h,r,'rgba(255,176,176,.38)',R);
    // il monte innevato
    g.fillStyle='#5c4a80';g.beginPath();g.moveTo(w*.14,h*.90);g.lineTo(w*.33,h*.50);g.lineTo(w*.38,h*.50);g.lineTo(w*.58,h*.90);g.fill();g.fillStyle='#f6dfe8';g.beginPath();g.moveTo(w*.33,h*.50);g.lineTo(w*.38,h*.50);g.lineTo(w*.43,h*.60);g.lineTo(w*.40,h*.585);g.lineTo(w*.375,h*.63);g.lineTo(w*.35,h*.585);g.lineTo(w*.32,h*.62);g.lineTo(w*.285,h*.60);g.fill();luMonti(g,w,h,h*.90,h*.07,'#43386a',R,26);},
  terra(g,w){const R=luRnd(5),q=w/2;g.fillStyle='#cfc3b4';g.fillRect(0,0,w,w);g.lineWidth=5;for(let i=0;i<40;i++){g.strokeStyle=i%2?'#b5a798':'#ded3c4';g.beginPath();g.arc(q,q,q*.24+i*12,0,TAU);g.stroke();}luMacchie(g,w,170,['#f2a0bc','#ffc8d8','#f7b6ca'],3,6,R);g.fillStyle='#5f8a48';for(let i=0;i<90;i++){const a=R()*TAU,r=q*(.80+R()*.3);g.beginPath();g.ellipse(q+Math.cos(a)*r,q+Math.sin(a)*r,16+R()*34,12+R()*22,a,0,TAU);g.fill();}},
  metti(a,L){a('pagoda',{p:[0,0,-2.6],k:.92});a('torii',{p:[0,0,-2.0],k:.86});a('ciliegio',{p:[-4.7,0,-3.7],r:[0,.15,0],k:1.12});a('ciliegio',{p:[4.9,0,-4.4],r:[0,Math.PI-.3,0],k:1.12});a('lanterna',{p:[-2.95,0,-2.5],k:.95});a('lanterna',{p:[2.95,0,-2.5],k:.95});a('rocce',{p:[-6.4,0,-2.5],r:[0,.5,0]});a('rocce',{p:[5.6,0,-2.2],r:[0,-.3,0]});},
  aria:['petali',95,[0xffc2d6,0xf08fb2,0xfff2f4],.10],
  luci:c=>[[1.6,3.6,4.2,0xffe6e0,.50,10],[-2.3,3.2,-1.2,c,.50,6],[2.3,3.2,-1.2,c,.50,6],[-2.95,1.4,-1.8,0xffb860,.55,3.5],[2.95,1.4,-1.8,0xffb860,.55,3.5],[0,3.4,-5.4,0xff9ab0,.40,6],[0,2.2,-10.6,0xffc060,.55,6]]};

LUO.negromante={f:[0x1c2c30,11,36],sole:[0x86a4b4,.46,.32,0xbfffd0],
  cielo(g,w,h){const R=luRnd(31);luGrad(g,w,h,[[0,'#0c1220'],[.45,'#1c3038'],[.75,'#34584c'],[1,'#4c7a58']]);for(let i=0;i<90;i++){g.fillStyle=`rgba(210,255,225,${.2+R()*.5})`;g.fillRect(R()*w,R()*h*.5,2,2);}luDisco(g,w*.375,h*.40,48,'#cdf5c2','rgba(140,240,150,.34)');g.fillStyle='rgba(150,196,150,.55)';for(const [x,y,r] of [[-16,-9,11],[14,12,9],[5,-22,6],[-12,18,6],[25,-5,5]]){g.beginPath();g.arc(w*.375+x,h*.40+y,r,0,TAU);g.fill();}
    for(const [x,y,r] of [[.30,.36,60],[.58,.30,52],[.84,.46,64],[.10,.54,54]])luNube(g,x*w,y*h,r,'rgba(20,34,40,.55)',R);
    luMonti(g,w,h,h*.88,h*.09,'#1c2f33',R,20);g.fillStyle='#13201f';for(let i=0;i<34;i++){const x=R()*w,y=h*.93,b=h*(.05+R()*.10);g.beginPath();g.moveTo(x-9,y);g.lineTo(x,y-b);g.lineTo(x+9,y);g.fill();}g.fillRect(0,h*.92,w,h);
    g.strokeStyle='#0c1220';g.lineWidth=3;for(let i=0;i<9;i++){const x=w*(.24+R()*.42),y=h*(.18+R()*.28),s=6+R()*8;g.beginPath();g.moveTo(x-s,y-s*.5);g.quadraticCurveTo(x-s*.4,y-s*.7,x,y);g.quadraticCurveTo(x+s*.4,y-s*.7,x+s,y-s*.5);g.stroke();}},
  terra(g,w){const R=luRnd(9);g.fillStyle='#2c3a30';g.fillRect(0,0,w,w);luMacchie(g,w,420,['#34463a','#263229','#3c3430','#30382c','#42553c'],8,36,R);const q=w/2;for(let i=0;i<70;i++){const y=q-20-R()*q*.95,x=q+(R()-.5)*170;g.fillStyle=R()<.5?'#5c6472':'#4b5262';g.beginPath();g.ellipse(x,y,14+R()*14,9+R()*8,R(),0,TAU);g.fill();}},
  metti(a,L){a('cripta',{p:[0,0,-2.6],k:.90});a('albero',{p:[-5.0,0,-3.9],r:[0,.12,0],k:1.12});a('albero',{p:[5.3,0,-5.2],r:[0,Math.PI+.2,0],k:1.10});a('lapidi',{p:[-3.7,0,-2.4],r:[0,.4,0],k:.92});a('lapidi',{p:[3.9,0,-2.7],r:[0,-.45,0],k:.95});a('candele',{p:[2.65,0,-1.4],r:[0,-.4,0],k:.85});a('candele',{p:[-2.55,0,-1.5],r:[0,.5,0],k:.75});
    for(const s of [-1,1])for(let i=0;i<3;i++)a('cancellata',{p:[s*(4.0+i*3.1),0,-8.4+i*.2],r:[0,-s*.06,0]});
    // nebbia bassa che scorre
    const tx=slTex(512,128,(g,w,h)=>{const R=luRnd(3);for(let i=0;i<60;i++){const x=R()*w,y=h*(.45+R()*.4),r=20+R()*50;for(const q of [-w,0,w]){const G_=g.createRadialGradient(x+q,y,0,x+q,y,r);G_.addColorStop(0,'rgba(255,255,255,.16)');G_.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=G_;g.fillRect(x+q-r,y-r,r*2,r*2);}}});
    for(const [z,o,v] of [[-1.9,.42,.012],[-4.4,.45,-.008],[-6.9,.55,.006]]){const t=tx.clone();t.needsUpdate=true;t.wrapS=THREE.RepeatWrapping;t.repeat.x=2;const m=mesh(new THREE.PlaneGeometry(30,2.6),new THREE.MeshBasicMaterial({map:t,color:0x9adfb0,transparent:true,opacity:o,depthWrite:false,fog:false}),0,.75,z,L.g,true);m.renderOrder=3;L.anim.push(dt=>{t.offset.x+=dt*v;});}},
  aria:['fuochi',34,[0x8dff6e,0xc8ffb0],.11],
  luci:c=>[[1.6,3.6,4.2,0xe8f0ff,.52,10],[-2.3,3.2,-1.2,c,.55,6],[2.3,3.2,-1.2,c,.55,6],[0,1.4,-7.2,0x8dff6e,.85,4.5],[-2.5,.9,-1.0,0x9aff7a,.45,3],[2.6,.9,-.9,0x9aff7a,.45,3],[0,5.0,-6.0,0xa8d8ff,.35,8]]};

/* ---------- cose nell'aria ---------- */
function luAria(L,[come,n,C,m]){const p=new Float32Array(n*3),co=new Float32Array(n*3),q=new THREE.Color(),F=[];for(let i=0;i<n;i++){p[i*3]=rand(-6.5,6.5);p[i*3+1]=rand(0,6.5);p[i*3+2]=rand(-6,1.6);q.set(C[i%C.length]);co.set([q.r,q.g,q.b],i*3);F.push(rand(0,TAU));}
  const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.BufferAttribute(p,3));b.setAttribute('color',new THREE.BufferAttribute(co,3));const luce=!/petali|neve|pioggia/.test(come),o=new THREE.Points(b,new THREE.PointsMaterial({size:m,vertexColors:true,transparent:true,opacity:luce?.85:1,depthWrite:false,fog:false,blending:luce?THREE.AdditiveBlending:THREE.NormalBlending}));o.frustumCulled=false;L.g.add(o);
  const a=b.attributes.position,V={petali:[-.55,.55],pulviscolo:[.10,.12],fuochi:[.22,.45],neve:[-.65,.40],pioggia:[-8,.05],braci:[1.1,.5]}[come];L.anim.push((dt,t)=>{for(let i=0;i<n;i++){let x=a.getX(i)+(Math.sin(t*1.1+F[i])*V[1]+(come==='petali'?.35:come==='pioggia'?-1.2:0))*dt,y=a.getY(i)+V[0]*(.6+(i%5)*.2)*dt;if(y<0)y=6.5;if(y>6.6)y=0;if(x>6.6)x=-6.6;else if(x<-6.6)x=6.6;a.setXYZ(i,x,y,a.getZ(i));}a.needsUpdate=true;});}
/* ---------- costruire e scambiare ---------- */
function luCrea(id){const D=LUO[id],g=new THREE.Group(),L={g,D,anim:[],fiamme:[]};
  const c=mesh(new THREE.PlaneGeometry(46,23),new THREE.MeshBasicMaterial({map:slTex(1024,512,D.cielo),fog:false}),0,6.0,-15.5,g,true);c.renderOrder=-5;L.cielo=c;
  const tx=slTex(1024,1024,D.terra),p=mesh(new THREE.CircleGeometry(9.5,64),mat(0xffffff,{map:tx,roughness:.95}),0,0,0,g,true);p.rotation.x=-Math.PI/2;p.receiveShadow=true;
  const t2=tx.clone();t2.needsUpdate=true;t2.wrapS=t2.wrapT=THREE.MirroredRepeatWrapping;t2.repeat.set(3,1.6);const f=mesh(new THREE.PlaneGeometry(57,30),mat(0xb8b8b8,{map:t2,roughness:.95}),0,-.03,-2,g,true);f.rotation.x=-Math.PI/2;
  D.metti((n,o)=>arr(g,'l_'+id+'.'+n,o),L);luAria(L,D.aria);
  for(const [x,y,z,s] of D.fiamme||[]){const o=new THREE.Mesh(new THREE.SphereGeometry(.05,4,3),new THREE.MeshBasicMaterial({color:0xff9a3a}));o.position.set(x,y,z);g.add(o);o.layers.disable(0);L.fiamme.push({o,s,up:-.42});}
  return L;}
// in memoria restano gli ultimi tre: cieli e terreni degli altri si buttano (le forme no, sono piccole) e si ridisegnano se servono
function luLibera(id){const K=LUOS.uso=(LUOS.uso||[]).filter(k=>k!==id);K.push(id);while(K.length>3){const k=K.shift(),L=LUOS.m[k];delete LUOS.m[k];if(L)L.g.traverse(o=>{const m=o.material;if(!m||o.userData.vera||o.userData.hull||m===OUT)return;if(m.map||o.isPoints){if(m.map)m.map.dispose();m.dispose();o.geometry.dispose();}});}}
// vero se l'eroe ha un luogo suo. Si chiama a ogni cambio di eroe con la sala del piedistallo aperta
function luoMetti(cls){const S=SALA.set.altare;if(!S||SALA.on!=='altare')return false;const id=cls.ferro?null:LUO[cls.id]?cls.id:null;
  if(LUOS.on!==id||LUOS.t!==SALA.sal){const era=LUOS.on;LUOS.t=SALA.sal;if(era&&LUOS.m[era])S.g.remove(LUOS.m[era].g);LUOS.on=id;const L=id&&(LUOS.m[id]||(LUOS.m[id]=luCrea(id)));S.sala.visible=!L;if(L){S.g.add(L.g);luLibera(id);}
    const f=L?L.fiamme:S.fiamme,via=new Set(S.fiamme.concat(...Object.values(LUOS.m).map(q=>q.fiamme)));for(let i=FLMS.length-1;i>=0;i--)if(via.has(FLMS[i]))FLMS.splice(i,1);for(const q of f)FLMS.push(q);
    if(!S.luciSala)S.luciSala=S.luci;S.luci=L?L.D.luci:S.luciSala;
    if(L){const D=L.D;hemi.color.setHex(D.sole[0]);hemi.intensity=D.sole[1];sun.intensity=D.sole[2];sun.color.setHex(D.sole[3]);scene.background.setHex(D.f[0]);scene.fog.color.setHex(D.f[0]);scene.fog.near=D.f[1];scene.fog.far=D.f[2];}
    else{hemi.intensity=.50;sun.intensity=.34;hemi.color.setHex(0x9aa4d8);sun.color.copy(LUOS.sole);scene.background.setHex(0x08070c);scene.fog.color.setHex(0x0a0910);scene.fog.near=9;scene.fog.far=26;}
    if(era!==undefined&&SALA.t>.3){slVelo.style.transition='none';slVelo.style.opacity=1;void slVelo.offsetWidth;slVelo.style.transition='';slVelo.style.opacity=0;}}
  return !!id;}
const _saLu=salaApri;salaApri=function(q){LUOS.sole=sun.color.clone();return _saLu.apply(this,arguments);};
const _scLu=salaChiudi;salaChiudi=function(){const a=SALA.on==='altare';if(SALA.on&&LUOS.sole)sun.color.copy(LUOS.sole);const S=SALA.set.altare;if(a&&S){const L=LUOS.m[LUOS.on];if(L){S.g.remove(L.g);for(let i=FLMS.length-1;i>=0;i--)if(L.fiamme.includes(FLMS[i]))FLMS.splice(i,1);}LUOS.on=null;LUOS.t=null;}return _scLu.apply(this,arguments);};
const _ucLu=updCamera;updCamera=function(dt){const r=_ucLu.apply(this,arguments);if(SALA.on==='altare'&&LUOS.on){const L=LUOS.m[LUOS.on];for(const f of L.anim)f(dt,G.time);}return r;};
