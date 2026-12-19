
/* =========================================================
   IL SANTUARIO: un rifugio dove fermarsi
   Di base è una stanza col camino: poltrone, libri, coperte, un gatto che dorme. Nello shop ci sono altre ambientazioni
   (giardino segreto, taverna, accampamento): ognuno vede la sua, anche in co-op, perché i posti sono gli stessi per tutti.
   Ci si può sedere accanto al fuoco, accarezzare il gatto e ascoltare la musica del posto.
   Forme: eroi/c_rifugio, c_giardino, c_taverna, c_campo (programma: modelli/oggetti/ambienti.py).
   Musica: audio/sant-* (programma: modelli/musica/santuario.py).
   ========================================================= */
const SA_FUOCO=1.4,SA_SEDILI=[{x:-1.35,f:1},{x:4.15,f:-1}],SA_Z=-1.25,SA_GATTO=1.4;
const SA={via:[],g:null,gatto:null,car:0,t:0,tema:''};
const SANT=[
  {id:'rifugio',n:'Rifugio col camino',p:0,css:'#ffb347',hex:0xff9a3a,d:'Una stanza di legno con il camino acceso, le poltrone, la libreria e la neve che cade dietro le finestre',file:['rifugio'],
    luce:0xff9a4a,sedia:'Poltrona',hemi:[0xffd9b0,.52],sun:.34,bg:0x120a08,room:[0xffb070,.42],torce:0xffa850,atm:{sh:[1.05,.92,.90],hi:[1.10,1.01,.86],bl:1.15,fog:.02,ray:0,p:['scintille',0xffb060,26]},suolo:'legno',siede:.60},
  {id:'giardino',n:'Giardino segreto',p:7500,css:'#7fe08a',hex:0x7fe08a,d:'Una serra senza tetto sotto la luna: fontana, alberi in fiore, lucciole e un\'amaca dove riposare',file:['rifugio','giardino'],notte:1,
    luce:0xffc878,sedia:'Panchina',hemi:[0xa8c4f0,.62],sun:.50,bg:0x0c1428,room:[0xa8c8ff,.42],torce:0xffd08a,atm:{sh:[.84,.98,1.10],hi:[1.02,1.06,.92],bl:1.15,fog:.07,ray:0,p:['fuochi',0xd8ff7a,80]},suolo:'prato',siede:.56},
  {id:'taverna',n:'Taverna accogliente',p:6500,css:'#ffd27a',hex:0xffc050,d:'Boccali, botti e una zuppa che bolle nel pentolone: manca solo chi racconta una storia',file:['rifugio','taverna'],
    luce:0xffa040,sedia:'Sgabello',hemi:[0xffdcae,.56],sun:.36,bg:0x140c06,room:[0xffc070,.48],torce:0xffb050,atm:{sh:[1.04,.93,.88],hi:[1.10,1.03,.84],bl:1.1,fog:.04,ray:0,p:['polvere',0xffd08a,60]},suolo:'legno',siede:.56},
  {id:'campo',n:'Accampamento',p:5000,css:'#8fb8ff',hex:0xff8a3a,d:'Tende, zaini e un falò tra le rovine, sotto un cielo pieno di stelle',file:['rifugio','campo'],cielo:1,
    luce:0xff8a30,sedia:'Tronco',hemi:[0xa8b4e8,.66],sun:.46,bg:0x0a0c1c,room:[0x9ab0ff,.32],torce:0xffa050,atm:{sh:[.88,.90,1.14],hi:[1.07,1.0,.92],bl:1.2,fog:.10,ray:0,p:['braci',0xff9a4a,50]},suolo:'terra',siede:.56}];
const SANT_BY={};for(const s of SANT)SANT_BY[s.id]=s;
const SAM=Object.assign({own:[],sel:'rifugio'},store.get('santema',{}));const saveSam=()=>store.set('santema',SAM);const samOwn=id=>id==='rifugio'||SAM.own.includes(id);
const santOra=()=>samOwn(SAM.sel)&&SANT_BY[SAM.sel]||SANT[0];
function santAmb(){return santOra().notte?'notte':'fuoco';}
/* ---------- fondali disegnati ---------- */
const SAT={};const saTex=k=>SAT[k]||(SAT[k]=saFai(k));
function saFai(k){const fuori=k==='giardino'||k==='campo';const t=slTex(2048,512,(g,w,h)=>{const M=w/57.5;     // pixel per metro: il fondale copre 57,5 x 14,4 metri
  const Y=m=>h-m*M,rett=(c,x,y,a,b)=>{g.fillStyle=c;g.fillRect(x*M,Y(y+b),a*M,b*M);};
  if(!fuori){const tav=k==='taverna',mu=tav?['#8a6a48','#7c5c3c']:['#7d5f4c','#715242'];g.fillStyle=mu[0];g.fillRect(0,0,w,h);for(let i=0;i<2600;i++){g.fillStyle=`rgba(${Math.random()<.5?'40,20,10':'255,230,190'},${Math.random()*.06})`;g.fillRect(Math.random()*w,Math.random()*h,rand(3,16),rand(2,7));}
    if(tav){for(let i=0;i<60;i++){const x=rand(0,57),y=rand(3,12);g.fillStyle=shade('#8f7866',rand(.8,1.1));for(let j=0;j<3;j++)rrect(g,(x+rand(-.5,.5))*M,Y(y+rand(-.3,.3)),rand(.4,.8)*M,rand(.2,.34)*M,4);}}
    else for(let x=.6;x<57.5;x+=1.2)for(let y=3.8;y<13;y+=1.2){g.fillStyle='rgba(255,214,150,.10)';g.save();g.translate(x*M+(Math.round(y/1.2)%2?.6*M:0),Y(y));g.rotate(Math.PI/4);g.fillRect(-4,-4,8,8);g.restore();}
    // zoccolo di assi
    const hz=tav?1.9:2.9;for(let x=0;x<57.5;x+=.46){rett(shade(tav?'#5c3c22':'#6a4329',rand(.82,1.12)),x,0,.44,hz);rett('rgba(0,0,0,.35)',x+.43,0,.035,hz);}rett(tav?'#42291a':'#4c2e1c',0,hz,57.5,.20);rett('rgba(255,220,160,.14)',0,hz+.15,57.5,.05);rett('#3a2416',0,0,57.5,.28);
    // travi
    const tr=tav?4.1:6.7;for(let x=1.2;x<57.5;x+=tr)rett('#3f281a',x,0,.42,14.4),rett('rgba(255,210,150,.10)',x,0,.06,14.4);if(tav)for(const y of [5.2,9.4])rett('#3f281a',0,y,57.5,.40);else rett('#3f281a',0,8.6,57.5,.44);
    if(tav){g.strokeStyle='#3f281a';g.lineWidth=.36*M;for(let x=1.2,i=0;x<57.5;x+=tr,i++)if(i%2){g.beginPath();g.moveTo((x+.2)*M,Y(5.3));g.lineTo((x+tr)*M,Y(9.4));g.stroke();}}}
  else{const gi=k==='giardino',c=g.createLinearGradient(0,0,0,h);for(const [p,q] of gi?[[0,'#0b1a3e'],[.5,'#1d3f74'],[.82,'#3f7a9a'],[1,'#5aa0a0']]:[[0,'#070a22'],[.45,'#141c48'],[.78,'#3a3468'],[1,'#7a4a62']])c.addColorStop(p,q);g.fillStyle=c;g.fillRect(0,0,w,h);
    for(let i=0;i<(gi?240:520);i++){const s=Math.random()<.12?3:Math.random()<.4?2:1;g.fillStyle=`rgba(255,${rand(235,255)|0},${rand(210,255)|0},${rand(.3,1)})`;g.fillRect(Math.random()*w,Math.random()*h*.72,s,s);}
    if(!gi){g.save();g.translate(w*.52,h*.28);g.rotate(-.16);for(let i=0;i<900;i++){g.fillStyle=`rgba(${rand(170,220)|0},${rand(180,220)|0},255,${rand(.05,.22)})`;const r=(Math.random()+Math.random()-1)*70;g.fillRect(rand(-w*.6,w*.6),r,rand(1,4),rand(1,3));}g.restore();}
    const lx=gi?w*.60:w*.30,ly=Y(gi?7.3:7.9),R=(gi?1.35:.85)*M;const al=g.createRadialGradient(lx,ly,R*.8,lx,ly,R*4.2);al.addColorStop(0,'rgba(255,250,220,.42)');al.addColorStop(1,'rgba(255,250,220,0)');g.fillStyle=al;g.fillRect(lx-R*5,ly-R*5,R*10,R*10);g.fillStyle='#fff6dc';g.beginPath();g.arc(lx,ly,R,0,TAU);g.fill();g.fillStyle='rgba(200,190,170,.35)';for(const [a,b,r] of [[-.3,-.2,.22],[.35,.25,.28],[.1,-.5,.14]]){g.beginPath();g.arc(lx+a*R,ly+b*R,r*R,0,TAU);g.fill();}
    const colline=(col,b,a,f,s)=>{g.fillStyle=col;g.beginPath();g.moveTo(0,h);for(let x=0;x<=w;x+=8)g.lineTo(x,Y(b+Math.sin(x*f+s)*a+Math.sin(x*f*2.3+s*2)*a*.4));g.lineTo(w,h);g.fill();};
    const abeti=(col,b,n,q)=>{g.fillStyle=col;for(let i=0;i<n;i++){const x=(i+Math.random()*.8)/n*w,H=rand(q*.6,q)*M,y=Y(b+rand(-.3,.2));for(let j=0;j<3;j++){const a=H*(.30-.07*j);g.beginPath();g.moveTo(x-a,y-H*j*.24);g.lineTo(x+a,y-H*j*.24);g.lineTo(x,y-H*(.46+j*.27));g.fill();}}};
    const tondi=(col,b,n,q)=>{g.fillStyle=col;for(let i=0;i<n;i++){const x=(i+Math.random()*.8)/n*w,y=Y(b+rand(-.2,.4)),r=rand(q*.6,q)*M;for(let j=0;j<5;j++){g.beginPath();g.arc(x+Math.cos(j*1.3)*r*.6,y-r*.6+Math.sin(j*1.7)*r*.35,r*.62,0,TAU);g.fill();}g.fillRect(x-r*.1,y-r*.3,r*.2,r*2.2);}};
    if(gi){colline('#2b5a78',4.2,.8,.006,1);tondi('#23506a',3.9,26,1.7);colline('#1d4a58',2.6,.5,.009,3);tondi('#1b4550',2.8,34,1.5);      // siepe in primo piano con i fiori
      for(let x=0;x<57.5;x+=.35){g.fillStyle=shade('#2c6a44',rand(.75,1.15));g.beginPath();g.arc(x*M,Y(1.15+Math.sin(x*1.7)*.16),rand(.35,.6)*M,0,TAU);g.fill();}rett('#24563a',0,0,57.5,1.1);for(let i=0;i<420;i++){g.fillStyle=pick(['#ff9ab8','#fff2f6','#ffd27a','#c7a8ff']);const s=rand(2,5);g.fillRect(Math.random()*w,Y(rand(.1,1.7)),s,s);}}
    else{colline('#2a2850',5.2,1.2,.004,2);abeti('#1e2044',4.0,44,3.4);colline('#191a38',2.9,.5,.008,5);abeti('#131530',2.3,38,4.4);colline('#15142a',1.1,.25,.012,1);
      // archi in rovina in lontananza
      g.fillStyle='#34325c';for(const x of [9,24.5,46]){for(const d of [0,2.4])g.fillRect((x+d)*M,Y(5.4-(d?1.1:0)),.6*M,5*M);g.beginPath();g.arc((x+1.5)*M,Y(5.1),1.5*M,Math.PI,Math.PI*1.72);g.lineWidth=.5*M;g.strokeStyle='#34325c';g.stroke();}}}});return t;}
function saSuolo(k){const n='s_'+k;if(SAT[n])return SAT[n];const [c,g]=cv(256,256);
  if(k==='legno'){for(let i=0;i<4;i++){g.fillStyle=shade('#7a5032',rand(.86,1.10));g.fillRect(0,i*64,256,62);g.fillStyle='rgba(0,0,0,.4)';g.fillRect(0,i*64+61,256,3);g.fillRect((i*103+30)%256,i*64,3,62);for(let j=0;j<6;j++){g.fillStyle=`rgba(${j%2?'0,0,0':'255,220,170'},.08)`;g.fillRect(rand(0,200),i*64+rand(4,56),rand(30,90),2);}}grime(g,256,256,200,.08);}
  else{const p=k==='prato';g.fillStyle=p?'#3c7a46':'#86694c';g.fillRect(0,0,256,256);for(let i=0;i<2600;i++){g.fillStyle=p?`rgba(${rand(50,120)|0},${rand(130,190)|0},${rand(50,90)|0},${rand(.2,.6)})`:`rgba(${rand(90,170)|0},${rand(75,125)|0},${rand(50,85)|0},${rand(.15,.45)})`;g.fillRect(Math.random()*256,Math.random()*256,p?2:rand(2,5),p?rand(3,8):rand(2,4));}
    for(let i=0;i<(p?40:60);i++){g.fillStyle=p?pick(['#fff2f6','#ffd27a','#ff9ab8']):pick(['#7a6a58','#4a3a2c','#5f7a42']);g.fillRect(Math.random()*256,Math.random()*256,3,3);}}
  return SAT[n]=tex(c,10,2);}
const saNotte=()=>SAT.vetro||(SAT.vetro=slTex(96,160,(g,w,h)=>{const c=g.createLinearGradient(0,0,0,h);c.addColorStop(0,'#0e1a3c');c.addColorStop(.7,'#33508a');c.addColorStop(1,'#8aa0c8');g.fillStyle=c;g.fillRect(0,0,w,h);for(let i=0;i<24;i++){g.fillStyle='rgba(255,255,255,.8)';g.fillRect(Math.random()*w,Math.random()*h*.6,1,1);}g.fillStyle='#fff3d0';g.beginPath();g.arc(66,34,9,0,TAU);g.fill();g.fillStyle='#1a2a4c';for(let i=0;i<7;i++){const x=i*16-4,y=rand(30,52);g.beginPath();g.moveTo(x,h);g.lineTo(x+10,h-y);g.lineTo(x+20,h);g.fill();}g.fillStyle='#dfe8fa';g.beginPath();g.moveTo(0,h);for(let x=0;x<=w;x+=6)g.lineTo(x,h-10-Math.sin(x*.09)*4);g.lineTo(w,h);g.fill();}));
/* ---------- pezzi ricorrenti ---------- */
// filo di lucine: una forma sola ripetuta, un solo disegno
function saLucine(g,x0,x1,y,z,n,cols){const m=new THREE.InstancedMesh(new THREE.SphereGeometry(.055,6,5),new THREE.MeshBasicMaterial({color:0xffffff}),n),o=new THREE.Object3D(),c=new THREE.Color();const N=Math.max(1,Math.round((x1-x0)/4.6));const pt=[];for(let i=0;i<n;i++){const u=i/(n-1),a=(u*N)%1,yy=y-Math.sin(a*Math.PI)*.75;o.position.set(x0+(x1-x0)*u,yy-.06,z);o.updateMatrix();m.setMatrixAt(i,o.matrix);c.set(cols[i%cols.length]);m.setColorAt(i,c);}
  for(let i=0;i<=N*10;i++){const u=i/(N*10),a=(u*N)%1;pt.push(new THREE.Vector3(x0+(x1-x0)*u,y-Math.sin(a*Math.PI)*.75,z));}m.frustumCulled=false;m.userData.lum=1;g.add(m);mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pt),N*12,.012,4,false),toon(0x2a2024),0,0,0,g,true);SA.lucine.push(m);}
function saLanterna(g,x,y,z,k,alto){const p=new THREE.Group();p.position.set(x,alto,z);g.add(p);mesh(new THREE.CylinderGeometry(.03,.03,alto-y,5),toon(0x2e2a30),0,-(alto-y)/2,0,p,true);arr(p,'arredo.lanterna',{p:[0,y-alto-.25*k,0],k,col:{gemma:0xffc46a}});G.props.push({o:p,swing:.03});}
const saFiamma=(g,x,y,z,r,c)=>{const f=mesh(new THREE.SphereGeometry(r,5,4),new THREE.MeshBasicMaterial({color:c||0xff9a3a}),x,y,z,g,true);G.props.push({o:f,flick:1});return f;};
const saFinestra=(g,x,y,k)=>{const q=new THREE.Group();q.position.set(x,y,-2.98);q.scale.setScalar(k);g.add(q);mesh(new THREE.PlaneGeometry(1.62,2.72),new THREE.MeshBasicMaterial({map:saNotte()}),0,1.33,-.12,q,true);arr(q,'rifugio.finestra',{});
  // neve dietro il vetro
  const n=16,m=new THREE.InstancedMesh(new THREE.PlaneGeometry(.035,.035),new THREE.MeshBasicMaterial({color:0xffffff}),n),o=new THREE.Object3D(),s=Array.from({length:n},()=>[rand(-.72,.72),rand(0,2.4),rand(.25,.6),rand(0,6)]);m.position.z=-.10;m.frustumCulled=false;q.add(m);SA.anim.push((dt,t)=>{for(let i=0;i<n;i++){const a=s[i];a[1]-=dt*a[2]*.6;if(a[1]<.05)a[1]=2.35;o.position.set(a[0]+Math.sin(t+a[3])*.05,a[1],0);o.updateMatrix();m.setMatrixAt(i,o.matrix);}m.instanceMatrix.needsUpdate=true;});};
// il gatto: corpo che respira, testa e coda a parte
function saGatto(g,x,y,z,col){const q=new THREE.Group();q.position.set(x,y,z);g.add(q);const c=new THREE.Group(),t=new THREE.Group(),d=new THREE.Group();q.add(c,t,d);arr(c,'rifugio.gattocorpo',{col});t.position.set(.31,.20,.17);t.rotation.set(.25,.35,.12);arr(t,'rifugio.gattotesta',{col});d.position.set(-.30,.07,.02);arr(d,'rifugio.gattocoda',{col});q.scale.setScalar(1.12);q.rotation.y=-.12;SA.gatto={q,c,t,d,x,z};}
const SA_TETTO=7.5;
function saTetto(g,c){const a=toon(c),b=toon(shade2(c,.72));mesh(new THREE.BoxGeometry(58,.2,7.4),b,-3.75,SA_TETTO+.62,.4,g,true);for(let x=-31;x<25.8;x+=2.84)mesh(rbox(.42,.46,7.2,.06),a,x,SA_TETTO+.30,.4,g,true);mesh(rbox(57.2,.62,.50,.08),a,-3.6,SA_TETTO,.9,g,true);for(const x of [-30.6,-19.2,-4.1,9,24.9])mesh(rbox(.46,SA_TETTO,.40,.06),a,x,SA_TETTO/2,-2.98,g,true);
  for(const x of [-19.2,-4.1,9])for(const s of [-1,1]){const q=mesh(rbox(.30,1.9,.30,.05),a,x+s*.72,SA_TETTO-.75,-2.9,g,true);q.rotation.z=s*-.78;}}
const shade2=(h,k)=>new THREE.Color(h).multiplyScalar(k).getHex();
/* ---------- le quattro ambientazioni ---------- */
const SA_FA={
  rifugio(g){const R=(n,o)=>arr(g,'rifugio.'+n,o),F=SA_FUOCO;
    R('camino',{p:[F,0,-2.45],k:1.10});for(const [x,y,r] of [[-.36,.62,.1],[0,.72,.31],[.36,.62,.1]])saFiamma(g,F+x,y,-1.95,r,0xff8a2a);for(const x of [-1.43,-1.23,1.43])saFiamma(g,F+x,x>1?2.36:x<-1.4?2.42:2.31,-2.05,.05,0xffc46a);
    R('tappetone',{p:[F,.035,-.45],k:[1.55,1,1.02]});for(const s of SA_SEDILI)R('poltrona',{p:[s.x,0,SA_Z-.10],r:[0,s.f*.78,0],k:.98,col:s.f<0?{stoffa:0x4a7a4e,stoffa2:0xc04a3a}:undefined});R('tavolino',{p:[-2.75,0,-1.9],k:.95});
    R('cuscino',{p:[SA_GATTO,.03,-.50],k:[1.10,.75,.85],col:{stoffa:0x2f5f9a,stoffa3:0xe8d8b0}});saGatto(g,SA_GATTO-.02,.21,-.50);R('ciotola',{p:[2.65,0,-.75]});
    R('lettone',{p:[BED_X,0,-2.0],k:1.06});R('quadro',{p:[BED_X+.2,3.35,-3.0],k:1.25});R('quadro',{p:[-14.0,3.0,-3.0],k:1.05,col:{iride:0xc87a4a,stoffa2:0x7a4a5a}});
    for(const x of [-28.2,-21.3,12.7])R('libreria',{p:[x,0,-2.72],k:1.12});R('libreria',{p:[22.6,0,-2.72],k:1.12});for(const x of [-24.8,-9.1,10.35,19.7])saFinestra(g,x,1.25,1.12);
    R('poltrona',{p:[-24.8,0,-1.75],r:[0,.2,0],col:{stoffa:0x3f6ea8,stoffa2:0xe0b050}});R('tappetone',{p:[-24.8,.02,-1.1],k:[1.0,1,.8],col:{stoffa:0x3f6ea8}});for(const x of [-30,-14.2,5.75,16.9,24.5])R('pianta',{p:[x,0,-2.35],k:x===5.75?.85:1.1});
    R('catasta',{p:[15.1,0,-2.4],k:1.05});R('tavolino',{p:[21.0,0,-1.7]});R('cuscino',{p:[18.9,0,-1.6],k:[1,.8,.8],col:{stoffa:0x4a7a4e}});R('cuscino',{p:[20.4,0,-1.2],k:[.9,.8,.75],col:{stoffa:0xe0a040}});R('tappetone',{p:[19.8,.02,-1.1],k:[1.0,1,.8],col:{stoffa:0x8a5a9a}});
    saTetto(g,0x4a2c1a);saLucine(g,-30,25,6.2,-2.6,110,[0xffd27a,0xffb060,0xfff0c8]);for(const x of [-20,-9.6,6.4,17])saLanterna(g,x,5.0,-1.2,1.7,SA_TETTO);},
  giardino(g){const R=(n,o)=>arr(g,'giardino.'+n,o),F=SA_FUOCO,v=[{bocca:0xff9ab8},{bocca:0xc7a8ff,stoffa2:0x4a9a6a},{bocca:0xffd27a,stoffa2:0x78a848}];
    R('fontana',{p:[F,0,-2.05],k:[1.22,1.15,1.0]});SA.anim.push(()=>{if(Math.random()<.35)burst(F+rand(-.8,.8),rand(.7,1.3),0xc8f0ff,1,.6,.8,.35,-2.0+rand(0,.7));});for(const s of SA_SEDILI)R('panchina',{p:[s.x,0,SA_Z-.12],r:[0,s.f*.55,0],k:.92});
    R('amaca',{p:[BED_X,0,-1.85],k:1.02});R('pergola',{p:[-17,0,-2.72],k:[1.32,1.55,1.1]});for(const [x,k,i] of [[-27.4,1.5,0],[-21.6,1.15,1],[-9.3,1.22,0],[10.6,1.4,2],[16.4,1.15,1],[22.4,1.5,0]])R('albero',{p:[x,0,-2.55],k:[k*(i===1?-1:1),k,k*.7],col:v[i]});
    for(const [x,i,k] of [[-30,0,1.3],[-24.4,1,1.2],[-19.6,2,.9],[-14.3,0,1.05],[-8.3,2,.85],[-3.9,1,.9],[5.6,0,.95],[9.1,2,1.0],[12.6,0,1.2],[14.2,1,1.0],[19.2,2,1.25],[24.4,1,1.1]])R('cespuglio',{p:[x,0,-2.3+(i%2)*.4],k,col:v[i]});
    for(const x of [-28.6,-23,-13.2,-2.9,4.95,13.4,17.9,20.8])R('felce',{p:[x,0,-1.75],k:1.05});R('panchina',{p:[-23.9,0,-2.0],k:1.05});R('panchina',{p:[18.2,0,-2.1],k:1.05});
    for(const [x,z] of [[-19.4,-1.9],[-14.6,-1.9],[-.1,-2.6],[2.9,-2.6],[9.6,-1.8],[20.6,-1.8]]){mesh(new THREE.CylinderGeometry(.045,.06,2.3,7),toon(0x2c3440),x,1.15,z,g);arr(g,'arredo.lanterna',{p:[x,2.35,z],k:1.35,col:{gemma:0xffe08a}});}
    arr(g,'rifugio.cuscino',{p:[SA_GATTO,.02,-.45],k:[1.0,.7,.75],col:{stoffa:0xe07a9a}});saGatto(g,SA_GATTO-.02,.18,-.45,{stoffa3:0xf2ece0,cuoio2:0xc8b8a8,lana:0xffffff});saLucine(g,-16,10,5.2,-2.7,60,[0xfff0a8,0xd8ff9a]);},
  taverna(g){const R=(n,o)=>arr(g,'taverna.'+n,o),F=SA_FUOCO;
    R('pentolone',{p:[F,0,-1.95],k:1.18});for(const [x,r] of [[-.25,.1],[.05,.12],[.32,.1]])saFiamma(g,F+x,.34,-1.65,r,0xff8a2a);SA.anim.push((dt,t)=>{if(Math.random()<dt*5)burst(F+rand(-.35,.35),1.35,0xfff0d8,1,.25,.9,-.15,-1.9);});
    for(const s of SA_SEDILI)R('sgabello',{p:[s.x,0,SA_Z],k:[1.12,1.04,1.12]});arr(g,'arredo.tappeto',{p:[F,.045,-.55],k:[2.0,1.6,1.1],col:{stoffa:0x7a2a22,stoffa3:0xd9a441}});
    R('bancobar',{p:[-25.2,0,-1.95],k:1.12});for(const x of [-27,-25.6,-24.2])R('sgabello',{p:[x,0,-.62]});for(const [x,k] of [[-21.2,1],[13.2,1.05],[19.2,1]]){R('tavola',{p:[x,0,-1.75],k});for(const s of [-1,1])R('sgabello',{p:[x+s*.75,0,-.85]});}
    for(const [x,y] of [[-21.2,4.4],[-1.6,4.7],[4.4,4.7],[13.2,4.4]])R('dispensa',{p:[x,y,-2.6]});for(const [x,y,k] of [[-14.4,0,1.1],[-13.5,0,1.0],[-13.95,.98,.95],[-9.0,0,1.05],[5.6,0,1.0],[9.4,0,1.1],[22.6,0,1.1],[23.6,0,1.05],[23.1,1.0,1]])arr(g,'arredo.botte',{p:[x,y,-2.5],k});
    arr(g,'rifugio.lettone',{p:[BED_X,0,-2.0],k:1.06,col:{iride:0xc8a060,stoffa2:0x7a4a3a}});arr(g,'rifugio.quadro',{p:[BED_X+.2,3.3,-3.0],k:1.2});arr(g,'rifugio.catasta',{p:[16.3,0,-2.45]});for(const x of [-11.5,10.6,16.3])saFinestra(g,x===-11.5?-29.6:x,1.5,1.0);
    arr(g,'rifugio.cuscino',{p:[SA_GATTO+.05,.02,-.50],k:[1.0,.7,.75],col:{stoffa:0x8a5a2a}});saGatto(g,SA_GATTO+.03,.18,-.50,{stoffa3:0x6a6a76,cuoio2:0x44444e,lana:0xd8d4d0});saTetto(g,0x3c2416);saLucine(g,-30,25,6.3,-2.6,96,[0xffc060,0xffe0a0]);for(const x of [-23,-12.5,-3.4,6.2,15,21.5])saLanterna(g,x,4.9,-1.2,1.9,SA_TETTO);},
  campo(g){const R=(n,o)=>arr(g,'campo.'+n,o),F=SA_FUOCO;
    R('falo',{p:[F,0,-1.85],k:1.30});for(const [x,y,r] of [[-.26,.40,.12],[.0,.62,.31],[.26,.42,.12]])saFiamma(g,F+x,y,-1.65,r,0xff8a2a);for(const s of SA_SEDILI)R('tronco',{p:[s.x,0,SA_Z-.10],r:[0,s.f*-.35,0],k:[.86,1.08,1.05]});
    for(const [x,c,r] of [[-24.6,0xc98a3a,.12],[12.9,0x5a7aa8,-.12],[19.4,0xa84a3a,.05]])R('tenda',{p:[x,0,-1.75],r:[0,r,0],k:1.12,col:{stoffa3:c}});R('giaciglio',{p:[BED_X,0,-1.75],k:1.08});arr(g,'rifugio.catasta',{p:[-8.9,0,-2.3],k:.9});
    for(const [x,k,r] of [[-29.2,1.25,0],[-21.2,1.0,2],[-14.0,1.15,1],[-3.9,.95,3],[9.9,1.2,0],[16.2,1.05,2],[23.6,1.3,1]])R('rovina',{p:[x,0,-2.4],k:[k,k,k*.8],r:[0,r,0]});for(const x of [-19.8,-9.9,5.6,22.0])R('stendardo',{p:[x,0,-2.5],k:1.1,col:x===5.6?{stoffa:0x3f6ea8}:undefined});
    for(const [x,z,r] of [[-26.6,-1.0,.5],[-22.6,-1.2,-.4],[-3.35,-1.2,.3],[5.75,-1.3,-.5],[11.0,-1.2,.2],[21.3,-1.1,-.3]])R('zaino',{p:[x,0,z],r:[0,r,0],k:1.05,col:x%2?undefined:{stoffa2:0x8a4a3a}});for(const x of [-28,-13,14.9])arr(g,'giardino.felce',{p:[x,0,-1.6]});arr(g,'arredo.cassa',{p:[-27.4,0,-2.3],r:[0,.3,0]});arr(g,'arredo.cassa',{p:[16.9,0,-1.5],r:[0,-.4,0],k:.9});
    for(const [x,z] of [[-19,-2.0],[-14.9,-1.8],[9.1,-1.5],[17.4,-2.2]]){mesh(new THREE.CylinderGeometry(.04,.05,1.9,6),toon(0x4a3222),x,.95,z,g);arr(g,'arredo.lanterna',{p:[x,1.95,z],k:1.25,col:{gemma:0xffc46a}});}
    arr(g,'rifugio.cuscino',{p:[SA_GATTO+.05,.02,-.40],k:[1.0,.7,.72],col:{stoffa:0x3f6ea8}});saGatto(g,SA_GATTO+.03,.18,-.40,{stoffa3:0x2e2c38,cuoio2:0x1c1a24,lana:0xf0ece4});}};
/* ---------- entrare e uscire ---------- */
function saVia(){for(const o of SA.via)o.visible=true;SA.via=[];if(SA.g){if(SA.g.parent)SA.g.parent.remove(SA.g);for(const o of SA.propri||[])disposeObj(o);SA.g=null;}SA.gatto=null;SA.lucine=[];SA.anim=[];G.sit=null;G.pet=null;if(SA.tema){SA.tema='';G.zoneBuilt=-1;}}
const _blSa=buildLevel;buildLevel=function(f){saVia();const r=_blSa.apply(this,arguments);if(isSafeFloor(f)&&!G.pvp){while(levelGroup.children.length)disposeObj(levelGroup.children.pop());decClear();G.props=[];G.barrels=[];G.solids=[];}return r;};
const _ssSa=showScene;showScene=function(s){if(s!=='tower')saVia();return _ssSa.apply(this,arguments);};
const saPrepara=()=>{cvCarica('arredo');for(const f of santOra().file.concat(santOra().id==='campo'?['giardino']:[]))cvCarica(f);};
buildSafeRoom=function(){const T=santOra();saVia();SA.tema=T.id;SA.T=T;saPrepara();safeG=new THREE.Group();scene.add(safeG);const g=SA.g=new THREE.Group();safeG.add(g);
  // la stanza della torre si nasconde: muro, finestre, numero, travi e fiaccole lasciano il posto al fondale
  const via=o=>{if(o&&o.visible){o.visible=false;SA.via.push(o);}},fuori=T.notte||T.cielo;via(stanzaG);for(const t of towerTorches)via(t.flame);via(rayG);
  const bm=fuori?new THREE.MeshBasicMaterial({map:saTex(T.id),fog:false}):mat(0xffffff,{map:saTex(T.id),roughness:1});bm.userData.keep=true;const bk=mesh(new THREE.PlaneGeometry(57.5,14.4),bm,-3.75,7.0,-3.16,g,true);bk.receiveShadow=!fuori;bk.geometry.userData.keep=false;
  floorMat.map=saSuolo(T.suolo);floorMat.needsUpdate=true;G.zoneBuilt=-2;
  SA_FA[T.id](g);
  // piedistallo, armadio e le due luci di sempre: una sul piedistallo, l'altra nel fuoco
  arr(g,'arredo.altare',{p:[SAFE_PED_X,0,-1.35],k:.95,col:{gemma:0x7ff0e4,bianco:0x77727f,pelo:0x56525f}});const ru=mesh(new THREE.RingGeometry(.62,.80,6),new THREE.MeshBasicMaterial({color:0x7ff0e4,transparent:true,opacity:.8,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}),SAFE_PED_X,1.0,-1.35,g,true);ru.rotation.x=-Math.PI/2;G.props.push({o:ru,spin:.6});
  const cr=mesh(new THREE.OctahedronGeometry(.26),new THREE.MeshBasicMaterial({color:0x7ff0e4}),SAFE_PED_X,2.05,-1.35,g,true);G.props.push({o:cr,spin:1.4});const l=new THREE.PointLight(0x7ff0e4,.9,8,2);l.position.set(SAFE_PED_X,2.4,.1);safeG.add(l);
  if(cellarWD){const w=cellarWD.clone();w.position.set(WD_X,0,-2.3);g.add(w);}const fl=SA.fuoco=new THREE.PointLight(T.luce,1.2,13,1.5);fl.position.set(SA_FUOCO,1.9,.5);safeG.add(fl);
  hemi.color.setHex(T.hemi[0]);hemi.intensity=T.hemi[1];sun.intensity=T.sun;scene.background.setHex(T.bg);scene.fog.color.setHex(T.bg);roomLight.color.setHex(T.room[0]);roomLight.intensity=T.room[1];for(const t of towerTorches)if(t.light){t.light.color.setHex(T.torce);t.base=.95;}
  const pr=()=>{const q=prog(G.cls.id);return q.pts?`${q.pts} punti da spendere`:'Nessun punto da spendere';};
  G.safeInter=[{x:SAFE_PED_X,y:3.2,name:'Piedistallo',sub:pr,act:()=>openSafePed()},{x:WD_X,y:3.3,name:'Armadio',sub:()=>'Cambia equipaggiamento',act:()=>openWardrobe()},{x:BED_X,y:2.5,name:T.id==='giardino'?'Amaca':T.id==='campo'?'Giaciglio':'Letto',sub:()=>'Riposa e salva: riparti da qui la prossima volta (non se muori)',act:()=>restBed()},
    ...SA_SEDILI.map(s=>({x:s.x,y:2.2,name:T.sedia,sub:()=>T.notte?'Siediti accanto alla fontana':'Siediti accanto al fuoco',act:()=>saSiedi(s)})),{x:SA_GATTO,y:1.25,name:'Gatto',sub:()=>'Accarezzalo',act:()=>saCarezza()}];
  G.safeInter.forEach(i=>{i.safe=1;});};
// nella stanza nuova vince il punto più vicino, non il primo della lista
const _usSa=updSafe;updSafe=function(){if(G.sit||G.pet){nearSafe=null;$('prompt').hidden=true;if(isTouch)$('bUse').hidden=true;return;}if(G.safeInter)G.safeInter.ord=0;const L=G.safeInter;if(L&&L.length)G.safeInter=L.slice().sort((a,b)=>Math.abs(P.x-a.x)-Math.abs(P.x-b.x));try{_usSa.apply(this,arguments);}finally{G.safeInter=L;}};
// atmosfera: colori, polvere e luce del posto al posto di quelli della zona
const _aaSa=atmApply;atmApply=function(){const T=G.scene==='tower'&&G.safe&&SA.T&&SA.tema?SA.T:null;if(!T)return _aaSa.apply(this,arguments);const i=zoneIndex(G.floor),a=ATM_ZONE[i];ATM_ZONE[i]=T.atm;try{_aaSa.apply(this,arguments);}finally{ATM_ZONE[i]=a;}RIM.c.value.setHex(T.luce).lerp(_lumC.set(0xffffff),.25);fogM.uniforms.c.value.setHex(T.notte?0x9ad0e8:T.cielo?0x8a90d0:0xffc890);};
/* ---------- sedersi ---------- */
function saSiedi(s){if(G.state!=='play'||G.sit)return;G.sit={s,t:0,su:0};P.atk=null;P.vx=0;P.face=s.f;clearInput();sfx('land');}
function saAlzati(){const q=G.sit;if(!q||q.su||q.t<.35)return;q.su=.001;}
function saCarezza(){if(G.state!=='play'||G.sit||G.pet||!SA.gatto)return;G.pet={t:0,c:0,x0:P.x};P.atk=null;P.vx=0;clearInput();saFusa();}
const _upSa=updPlayer;updPlayer=function(dt){const q=G.sit,c=G.pet;if(!q&&!c)return _upSa.apply(this,arguments);if(!G.safe||P.dead||G.state!=='play'){G.sit=G.pet=null;P.z=0;return _upSa.apply(this,arguments);}
  P.vx=P.vy=0;P.y=0;P.onGround=true;P.atk=null;P.invul=.2;P.stam=S.stamMax;const via=input.left||input.right||input.jumpPressed||input.atkPressed||input.dashPressed||input.usePressed||input.down;
  if(q){q.t+=dt;if(via)saAlzati();if(q.su)q.su+=dt;const k=q.su?1-easeInOutCubic(clamp(q.su/.45,0,1)):easeInOutCubic(clamp(q.t/.55,0,1));P.x+=(q.s.x-P.x)*Math.min(1,dt*9);P.z=SA_Z*k;P.face=q.s.f;if(q.su>.45){P.z=0;G.sit=null;}}
  else{c.t+=dt;const s=c.s||(c.s=c.x0<=SA_GATTO?-1:1),tx=SA_GATTO+s*1.02;P.x+=(tx-P.x)*Math.min(1,dt*8);P.face=-s;P.z=-.12*clamp(c.t/.3,0,1);if(via&&c.t>.5&&c.t<2.2)c.t=2.2;if(c.t>2.65){P.z=0;G.pet=null;}
    if(c.t>.55&&c.t<2.2&&(c.c-=dt)<0){c.c=.34;popNum(SA_GATTO+rand(-.2,.4),1.0,'♥','cuore');}}
  for(const k of ['jumpPressed','atkPressed','dashPressed','usePressed','abilPressed','abil2Pressed','abil3Pressed'])input[k]=false;};
// posa: vale per te e per chi vedi seduto (si capisce da dove sta: nessun dato in più da mandare)
const saE=new THREE.Vector3();
function saPosa(dt){const R=hero;if(!G.safe||!R||!R.vero&&!R.legs||!R.arms||G.scene!=='tower'||!SA.T)return;const io=P===hero||true,c=G.pet&&!SA.altrui?G.pet:null;let s=null;if(P.z<-.06&&(G.state==='play'))for(const q of SA_SEDILI)if(Math.abs(P.x-q.x)<.30)s=q;if(!s&&!c)return;
  const M=scStato(R),ha=new Set();for(let i=0;i<M.S.length;i+=5)ha.add(M.S[i]);const p=o=>{if(o&&!ha.has(o)){scSalva(M.S,o);ha.add(o);}},L=R.legs,A=R.arms,t=G.time;for(const o of [R.model,R.pelvis,R.torso,R.chest,R.head,A[0].sh,A[0].el,A[0].wr,A[1].sh,A[1].el,A[1].wr,L[0].hip,L[0].knee,L[1].hip,L[1].knee,L[0].foot,L[1].foot])p(o);
  const V=(o,x,y,z,k)=>{o.rotation.x+=(x-o.rotation.x)*k;o.rotation.y+=(y-o.rotation.y)*k;o.rotation.z+=(z-o.rotation.z)*k;};
  if(s){const k=clamp(P.z/SA_Z,0,1),e=k*k*(3-2*k),b=Math.sin(t*1.5),sp=Math.sin(Math.PI*k)*.25;R.model.rotation.y+=(s.f*(R.model.scale.x<0?1:1)*.62-R.model.rotation.y)*e;R.model.scale.x=Math.abs(R.model.scale.x)*(e>.5?1:Math.sign(R.model.scale.x)||1);
    R.root.position.y+=(SA.T.siede+.10-.95*(R.root.scale.y||1))*e;V(R.pelvis,-.08,0,0,e);V(R.torso,.02+b*.012+sp,0,0,e);V(R.chest,.04+b*.02,0,0,e);V(R.head,.10+Math.sin(t*.33)*.05,Math.sin(t*.27)*.28,Math.sin(t*.4)*.05,e);
    L.forEach((l,i)=>{const d=i?1:-1;V(l.hip,-1.28,d*.06,d*.16,e);V(l.knee,1.18+(i?.14:-.04),0,0,e);if(l.foot)V(l.foot,.08,0,0,e);});
    // le mani sulle ginocchia, l'arma appoggiata di fianco
    for(const a of A)if(a.sh.rotation.order!=='XYZ')a.sh.rotation.order='XYZ';V(A[1].sh,-.62+b*.015,0,.12,e);V(A[1].el,-.72,0,0,e);V(A[1].wr,0,0,0,e);V(A[0].sh,-.20+b*.015,0,-.34,e);V(A[0].el,-.62,0,0,e);V(A[0].wr,-.35,0,-.10,e);}
  else{const k=c.t<.35?c.t/.35:c.t>2.25?Math.max(0,1-(c.t-2.25)/.38):1,e=k*k*(3-2*k),m=Math.sin(c.t*6.5)*(c.t>.5&&c.t<2.25?1:0);R.root.position.y-=.40*e*(R.root.scale.y||1);V(R.pelvis,.18,0,0,e);V(R.torso,.36,-.1,0,e);V(R.chest,.12,0,0,e);V(R.head,-.06,.25,0,e);
    V(L[0].hip,-1.35,-.05,-.12,e);V(L[0].knee,1.42,0,0,e);V(L[1].hip,-.50,.05,.14,e);V(L[1].knee,1.72,0,0,e);if(L[1].foot)V(L[1].foot,.45,0,0,e);for(const a of A)if(a.sh.rotation.order!=='XYZ')a.sh.rotation.order='XYZ';V(A[1].sh,-1.02+m*.10,-.2,.05,e);V(A[1].el,-.38-m*.16,0,0,e);V(A[0].sh,.35,0,-.30,e);V(A[0].el,-.5,0,0,e);}}
const _scSa=sciolto;sciolto=function(dt){_scSa.apply(this,arguments);try{saPosa(dt);}catch(e){}};
const _evSa=eroeVivo;eroeVivo=function(dt){SA.altrui=true;try{return _evSa.apply(this,arguments);}finally{SA.altrui=false;}};
/* ---------- fusa ---------- */
function saFusa(){if(!audioOk())return;const c=AU.ctx,t=c.currentTime+.25,d=1.9,n=Math.round(c.sampleRate*d),b=c.createBuffer(1,n,c.sampleRate),x=b.getChannelData(0);let y=0;for(let i=0;i<n;i++){const s=i/c.sampleRate,r=.5+.5*Math.cos(s*Math.PI*2*25),e=Math.min(1,s/.2)*Math.min(1,(d-s)/.4)*(.72+.28*Math.sin(s*Math.PI*2*.62));y+=((Math.random()*2-1)-y)*.10;x[i]=y*r*r*e*2.4;}const q=c.createBufferSource(),g=c.createGain();q.buffer=b;g.gain.value=.8;q.connect(g);g.connect(AU.sfx);q.start(t);}
/* ---------- ogni fotogramma ---------- */
const _ucSa=updCamera;updCamera=function(dt){_ucSa(dt);if(!SA.g||!G.safe||G.scene!=='tower')return;if(G.state==='play'||G.state==='enter'){for(const f of SA.anim)f(dt,G.time);}
  const t=G.time,c=SA.gatto;if(SA.fuoco&&!SALA.on)SA.fuoco.intensity=(SA.T.notte?.7:1.15)*(SA.T.notte?1:1+Math.sin(t*11)*.06+Math.sin(t*17.3)*.05+Math.sin(t*5.1)*.05);
  for(const m of SA.lucine){const k=.82+.18*Math.sin(t*1.7);m.material.color.setScalar(k);}
  if(c){const b=Math.sin(t*1.9),p=G.pet&&G.pet.t>.4&&G.pet.t<2.3?1:0;c.k=(c.k||0)+(p-(c.k||0))*Math.min(1,dt*5);const k=c.k,v=Math.abs(P.x-SA_GATTO)<2.6?1:0;c.v=(c.v||0)+(v-(c.v||0))*Math.min(1,dt*2);c.c.scale.set(1+b*.008,1+b*.028,1+b*.012);
    c.t.position.y=.20+c.v*.05+k*.09+b*.004;c.t.rotation.set(.25-c.v*.10-k*.32,.35+c.v*clamp(P.x-SA_GATTO,-1,1)*.35*(1-k),.12+k*Math.sin(t*3.2)*.16);c.d.rotation.y=Math.sin(t*.7)*.05+k*Math.sin(t*5)*.16+Math.pow(Math.max(0,Math.sin(t*.37)),12)*.3;}};
// da seduti la telecamera si avvicina un po'
const _ucSe=updCamera;updCamera=function(dt){const q=G.sit;if(q&&!SALA.on&&G.state==='play'){if(!G.camFocus||G.camFocus.sa)G.camFocus=null;}_ucSe(dt);if(q&&G.state==='play'&&!SALA.on){SA.zo=(SA.zo||0)+((q.su?0:1)-(SA.zo||0))*Math.min(1,dt*1.6);}else SA.zo=(SA.zo||0)*Math.max(0,1-dt*3);
  if(SA.zo>.002&&G.safe&&G.scene==='tower'&&!SALA.on){const k=SA.zo*.42;camera.position.x+=(SA_FUOCO-camera.position.x)*k;camera.position.y+=(2.6-camera.position.y)*k;camera.position.z+=(4-camera.position.z)*k;camera.lookAt(saE.set(lerp(camLook.x,SA_FUOCO,SA.zo*.8),lerp(camLook.y,2.0,SA.zo*.8),lerp(camLook.z,-1,SA.zo)));}};
const _sfSa=startFloor;startFloor=function(f){const r=_sfSa.apply(this,arguments);if(G.safe&&SA.T)$('zoneName').textContent=SA.T.n;return r;};
// le forme dell'ambientazione scelta si scaricano con calma, prima di arrivarci
setInterval(()=>{if(EV.on&&G.scene==='tower'&&!G.pvp&&!SA.pron&&(G.floor>=5||isSafeFloor(G.floor+1))){SA.pron=true;saPrepara();}if(G.scene==='cellar')SA.pron=false;},4000);

/* =========================================================
   LE AMBIENTAZIONI NELLA BOTTEGA: al centro compare il plastico in miniatura
   ========================================================= */
const SA_PLA={   // [pezzo, x, y, z, giro, scala, colori]
  rifugio:[['rifugio.tappetone',0,.16,.25,0,.62],['rifugio.camino',0,.16,-.62,0,.52],['rifugio.poltrona',-.92,.17,.18,.75,.50],['rifugio.poltrona',.92,.17,.18,-.75,.50,{stoffa:0x4a7a4e,stoffa2:0xc04a3a}],['rifugio.pianta',1.12,.16,-.72,0,.42],['rifugio.libreria',-1.15,.16,-.72,.25,.42],['gatto',0,.20,.55]],
  giardino:[['giardino.albero',-.72,.16,-.62,0,.46],['giardino.fontana',.10,.16,-.05,0,.50],['giardino.pergola',.98,.16,-.62,-.3,.52],['giardino.cespuglio',-1.05,.16,.15,.3,.5],['giardino.cespuglio',.95,.16,.42,-.4,.42,{bocca:0xffd27a}],['giardino.panchina',-.62,.16,.62,.4,.40],['giardino.felce',1.15,.16,-.05,0,.45]],
  taverna:[['taverna.bancobar',-.18,.16,-.62,.06,.46],['taverna.pentolone',.92,.16,.10,-.2,.52],['taverna.tavola',-.62,.16,.48,.2,.46],['taverna.sgabello',-.25,.16,.88,0,.46],['taverna.sgabello',-1.1,.16,.80,0,.46],['arredo.botte',1.05,.16,-.62,0,.50]],
  campo:[['campo.tenda',-.42,.16,-.52,.15,.52],['campo.falo',.42,.16,.34,0,.50],['campo.tronco',-.42,.16,.66,.4,.46],['campo.tronco',1.05,.16,.34,-1.1,.42],['campo.rovina',1.02,.16,-.66,0,.44],['campo.zaino',-1.12,.16,.25,.4,.52],['campo.stendardo',-1.25,.16,-.55,0,.40]]};
function saPlastico(id){const g=new THREE.Group(),T=SANT_BY[id],c={rifugio:0x7a5032,giardino:0x3c7a46,taverna:0x6a4526,campo:0x5a4634}[id];slCil(1.50,1.58,.14,toon(0x4a3020),0,.07,0,g);slCil(1.46,1.46,.04,toon(c),0,.15,0,g,40);slAnello(1.52,.035,SL_MAT().oro,0,.14,0,g,true);
  for(const [n,x,y,z,r,k,col] of SA_PLA[id]){if(n==='gatto'){const q=new THREE.Group();q.position.set(x,y,z);q.scale.setScalar(.62);g.add(q);arr(q,'rifugio.gattocorpo',{});arr(q,'rifugio.gattotesta',{p:[.31,.20,.17],r:[.25,.35,.12]});continue;}arr(g,n,{p:[x,y,z],r:[0,r,0],k,col});}
  if(id!=='giardino'){const [x,y,z]=id==='rifugio'?[0,.48,-.36]:id==='taverna'?[.92,.34,.22]:[.42,.46,.42];for(const d of [-.08,0,.08])mesh(new THREE.ConeGeometry(.055,.26+(d?0:.10),6),new THREE.MeshBasicMaterial({color:d?0xff8a2a:0xffd27a}),x+d,y,z,g,true);}
  else mesh(new THREE.SphereGeometry(.16,14,10),new THREE.MeshBasicMaterial({color:0xfff6dc}),.45,2.05,-.75,g,true);
  g.userData.ry=-.35;return g;}
const SA_PIC={};function saPic(id){if(SA_PIC[id])return SA_PIC[id];if(SANT_BY[id].file.some(f=>!CV_PAL[f])||!CV_PAL.arredo)return '';try{const g=saPlastico(id);g.rotation.set(.30,-.35,0);g.updateMatrixWorld(true);return SA_PIC[id]=psURL(psShot(g,96,80,{cx:0,cy:.80,h:2.45,dist:9,oy:.4},false));}catch(e){console.warn('plastico',e);return '';}}
BO_T.splice(3,0,['sant','Santuario','casa']);BO_I.casa='<path d="M3 11l9-7 9 7M5 10v10h14V10M12 20c-2 0-3-1.300-3-3 0-2 2-2.500 3-5 1 2.500 3 3 3 5 0 1.700-1 3-3 3z"/>';
const _btSa=boTutto;boTutto=function(){if(shTab!=='sant')return _btSa.apply(this,arguments);for(const f of ['rifugio','giardino','taverna','campo'])if(!CV_PAL[f])cvCarica(f).then(()=>{if(G.state==='shop'&&shTab==='sant'){clearTimeout(SA.rid);SA.rid=setTimeout(()=>{BO.k=null;renderShop();},120);}});
  return SANT.map(T=>{const own=samOwn(T.id),on=santOra()===T;return {id:'q:'+T.id,img:saPic(T.id),n:T.n,css:T.css,hex:T.hex,r:'Ambientazione del santuario',p:own?0:T.p,own,on,d:T.d+'. La vedi tu, ogni volta che arrivi in un santuario.',x:own||COINS.n>=T.p?'':`<span class="bo-no">Ti mancano ${fmtC(T.p-COINS.n)} rubini</span>`,act:own?`<button class="wr-go${on?' on':''}" data-sant="${T.id}" ${on?'disabled':''}><b>${on?'In uso':'Usa'}</b></button>`:`<button class="wr-go" data-sbuy="${T.id}" ${COINS.n<T.p?'disabled':''}><b>Acquista</b><span class="bo-pr">${coinI}${fmtC(T.p)}</span></button>`,mod:()=>saPlastico(T.id),h:1.2,k:.82};});};
$('shop').addEventListener('click',e=>{const b=e.target.closest('[data-sbuy]');if(b&&!b.disabled){const T=SANT_BY[b.dataset.sbuy];if(!T||samOwn(T.id)||!shPay(T.p))return;SAM.own.push(T.id);SAM.sel=T.id;saveSam();toast('Nuova ambientazione!',T.n+' · ti aspetta al prossimo santuario');sfx('legend');SALA.lampo=1;renderShop();return;}
  const u=e.target.closest('[data-sant]');if(u&&!u.disabled){SAM.sel=u.dataset.sant;saveSam();sfx('equip');SALA.lampo=.6;renderShop();}});
