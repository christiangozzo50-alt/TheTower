/* =========================================================
   LE CANTINE (piani 1-10 della Torre dei Re): dieci stanze diverse sotto le stesse volte.
   Muro a tre facce (conci grandi, mattoni, intonaco scrostato), lesene con le fiaccole, arcate, finestre con l'inferriata,
   e il numero del piano al centro del muro: ogni piano lo scrive con qualcosa di suo.
   Forme: eroi/c_cantine (programma: modelli/oggetti/cantine.py).
   ========================================================= */
const CNT={on:false,LES:[-29,-18,-8.2,3.6,10.75,20.4],NX:-2.3,NY:8.05,muri:{},cv:null,vale:f=>EV.on&&!G.tutorial&&!G.pvp&&f<=10&&zoneIndex(f)===0&&!(FERRO&&T2.on)&&!isSafeFloor(f)};
if(EV.on)cvCarica('cantine');
/* ---------- i muri: disegnati una volta, uguali per tutti (il caso ha un seme suo, così in co-op non sposta nient'altro) ---------- */
function cntMuro(k){if(CNT.muri[k])return CNT.muri[k];return CNT.muri[k]=withSeed(811+k*97,()=>{const z=ZONES[0],[c,g]=cv(512,512);
  const pietre=(x0,y0,x1,y1,h,w0,w1,base,lo,hi,r)=>{for(let y=y0,q=0;y<y1-2;y+=h,q++){let x=x0-(q%2?rand(w0*.3,w0*.6):0);while(x<x1-2){let w=rand(w0,w1);if(x1-(x+w)<w0*.6)w=x1-x;g.fillStyle=shade(base,rand(lo,hi));rrect(g,x+2,y+2,w-4,h-4,r);g.fillStyle='rgba(255,255,255,.06)';g.fillRect(x+7,y+3,w-14,3);g.fillStyle='rgba(0,0,0,.18)';g.fillRect(x+7,y+h-7,w-14,4);
    if(Math.random()<.16){g.strokeStyle='rgba(0,0,0,.28)';g.lineWidth=2;g.beginPath();let a=x+rand(8,w-8),b=y+4;g.moveTo(a,b);for(let i=0;i<3;i++)g.lineTo(a+=rand(-9,9),b+=h/4);g.stroke();}x+=w;}}};
  g.fillStyle=z.mortar;g.fillRect(0,0,512,512);
  if(k===0)pietre(0,0,512,512,64,82,136,z.wall,.80,1.16,7);
  else{const cotto=new THREE.Color(z.wall).lerp(new THREE.Color(0x7a4636),k===1?.52:.44).getHex();pietre(0,0,512,512,25.6,46,58,cotto,.74,1.14,3);
    if(k===2){const in_=new THREE.Color(z.wall).lerp(new THREE.Color(0xb09a7c),.36).getHex(),m=cv(512,512),h=m[1];h.fillStyle=shade(in_,.92);h.fillRect(0,0,512,512);
      for(let i=0;i<70;i++){h.fillStyle=`rgba(${Math.random()<.5?'255,235,200':'20,14,20'},${rand(.02,.06)})`;h.beginPath();h.ellipse(rand(0,512),rand(0,512),rand(20,80),rand(10,40),rand(0,3),0,TAU);h.fill();}
      h.globalCompositeOperation='destination-out';for(const [x,y,r] of [[92,120,70],[150,170,44],[384,60,54],[330,330,82],[404,372,56],[60,430,62],[232,470,40]]){for(const ox of [0,512,-512])for(const oy of [0,512,-512]){h.beginPath();for(let i=0;i<=15;i++){const a=i/15*TAU,q=r*(.78+.22*Math.sin(a*3+x)+.12*Math.sin(a*7+y));h.lineTo(x+ox+Math.cos(a)*q*1.25,y+oy+Math.sin(a)*q*.8);}h.fill();}}
      g.save();g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=7;g.shadowOffsetY=4;g.drawImage(m[0],0,0);g.restore();}}
  for(let i=0;i<7;i++){const x=rand(0,490),L=rand(120,360),gr=g.createLinearGradient(0,0,0,L);gr.addColorStop(0,'rgba(0,0,0,.22)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x,0,rand(6,20),L);}
  grime(g,512,512,1800,.15);return tex(c,.12,.125);});}
/* ---------- il numero ---------- */
// ogni cifra è una linea spezzata in un riquadro largo 2 e alto 3,6: sopra ci si mettono botti, bottiglie, salsicce…
const CNT_CIFRE=[[[.1,.5,.1,3.1,.6,3.6,1.4,3.6,1.9,3.1,1.9,.5,1.4,0,.6,0,.1,.5]],[[.35,2.85,1.1,3.6,1.1,0],[.35,0,1.85,0]],[[.05,3.0,.55,3.6,1.45,3.6,1.9,3.1,1.9,2.4,.05,0,1.95,0]],[[.05,3.6,1.9,3.6,.95,2.15,1.6,1.95,1.95,1.45,1.95,.5,1.45,0,.5,0,.0,.45]],[[1.5,0,1.5,3.6,0,1.15,2.05,1.15]],[[1.85,3.6,.2,3.6,.1,2.1,1.3,2.2,1.9,1.65,1.9,.55,1.4,0,.05,0]],[[1.7,3.6,.75,3.05,.1,1.8,.1,.5,.6,0,1.4,0,1.9,.5,1.9,1.4,1.4,1.95,.25,1.8]],[[.05,3.6,1.95,3.6,.75,0]],[[1,1.95,.25,2.35,.25,3.2,.7,3.6,1.3,3.6,1.75,3.2,1.75,2.35,1,1.95,1.9,1.45,1.9,.45,1.4,0,.6,0,.1,.45,.1,1.45,1,1.95]],[[.3,0,1.25,.55,1.9,1.8,1.9,3.1,1.4,3.6,.6,3.6,.1,3.1,.1,2.2,.6,1.65,1.75,1.8]]];
function cntLinee(t){const L=[],W=t.length*2.5-.5;[...t].forEach((c,i)=>{for(const q of CNT_CIFRE[+c]||[]){const p=[];for(let k=0;k<q.length;k+=2)p.push([q[k]+i*2.5-W/2,q[k+1]-1.8]);L.push(p);}});return L;}
// punti a passo costante lungo le linee (con l'angolo), senza sovrapporre dove una linea torna su se stessa
function cntPunti(t,passo){const R=[];for(const p of cntLinee(t)){let tot=0;const S=[];for(let i=1;i<p.length;i++){const l=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);S.push(l);tot+=l;}
  const n=Math.max(1,Math.round(tot/passo)),d=tot/n;for(let k=0;k<=n;k++){let u=k*d,i=0;while(i<S.length-1&&u>S[i]){u-=S[i];i++;}const v=Math.min(1,u/S[i]),x=lerp(p[i][0],p[i+1][0],v),y=lerp(p[i][1],p[i+1][1],v);if(R.some(r=>Math.hypot(r[0]-x,r[1]-y)<passo*.72))continue;R.push([x,y,Math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0])]);}}return R;}
const cntQ=(i,k)=>((Math.sin(i*127.1+k*311.7)*43758.5453)%1+1)%1;   // piccolo caso fisso: non consuma quello del gioco
const CNT_NUM={
  botti(g,t){cntPunti(t,.64).forEach(([x,y],i)=>arr(g,'cantine.n_fondo',{p:[x,y,0],k:.80,r:[0,0,cntQ(i,1)*3],col:{cuoio2:0xb98048,cuoio:0x7a5230,acciaio2:0x6a6e7a}}));},
  salsicce(g,t){cntPunti(t,.50).forEach(([x,y,a],i)=>arr(g,'cantine.n_salsiccia',{p:[x,y,.02],k:[1,1.12,1],r:[0,0,a+(cntQ(i,2)-.5)*.22]}));},
  bottiglie(g,t){const w=t.length*2.5+.5,h=4.5;arr(g,'cantine.n_asse',{p:[0,0,-.06],k:[w*1.02,h/.31,.3],col:{cuoio2:0x1c1420,cuoio:0x1c1420,acciaio2:0x1c1420}});for(const s of [-1,1]){arr(g,'cantine.n_asse',{p:[s*w/2,0,0],k:[h+.2,.9,3],r:[0,0,Math.PI/2]});arr(g,'cantine.n_asse',{p:[0,s*h/2,0],k:[w+.35,.9,3.2]});}
    cntPunti(t,.47).forEach(([x,y],i)=>arr(g,'cantine.n_bottiglia',{p:[x,y,0],k:1.30,r:[0,0,cntQ(i,3)-.5],col:i%7===3?{stoffa2:0x8a2c3a}:null}));},
  assi(g,t){for(const p of cntLinee(t))for(let i=1;i<p.length;i++){const [a,b]=[p[i-1],p[i]],l=Math.hypot(b[0]-a[0],b[1]-a[1]);arr(g,'cantine.n_asse',{p:[(a[0]+b[0])/2,(a[1]+b[1])/2,(i%3)*.05],k:[l+.26,1.15,1],r:[0,0,Math.atan2(b[1]-a[1],b[0]-a[0])+(cntQ(i,4)-.5)*.10]});}},
  candele(g,t){cntPunti(t,.44).forEach(([x,y],i)=>arr(g,'cantine.n_candela',{p:[x*1.12,y-.12,0],k:[1.45,.85+cntQ(i,5)*.3,1.45]}));const F=new THREE.MeshBasicMaterial({color:0xffc04a}),F2=new THREE.MeshBasicMaterial({color:0xfff4cc});cntPunti(t,.44).forEach(([x,y],i)=>{x*=1.12;const yy=y-.12+(.85+cntQ(i,5)*.3)*.12+.18;for(const [q,k,z] of [[F,.125,.25],[F2,.065,.36]]){const f=mesh(sph(k,8,6),q,x,yy,z,g,true);f.scale.y=1.75;f.userData.skipOl=true;}});avvAlone(g,3.4,0xff9a3c,0,0,.3,.16);},
  ceppi(g,t){cntPunti(t,.49).forEach(([x,y],i)=>arr(g,'cantine.n_tronco',{p:[x,y,0],k:1.42+cntQ(i,6)*.18,r:[0,0,cntQ(i,7)*6],col:{stoffa3:0xf2c668,cuoio2:0xb07a34}}));},
  ossa(g,t){const v=[];for(const p of cntLinee(t))for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.round(l/.95));for(let k=0;k<n;k++){const u=(k+.5)/n;arr(g,'cantine.n_osso',{p:[lerp(a[0],b[0],u),lerp(a[1],b[1],u),0],k:[l/n/.98,1.25,1.1],r:[0,0,Math.atan2(b[1]-a[1],b[0]-a[0])+(cntQ(i,k)-.5)*.12]});}
    for(const q of [a,b])if(!v.some(r=>Math.hypot(r[0]-q[0],r[1]-q[1])<.8)){v.push(q);arr(g,'cantine.n_teschio',{p:[q[0],q[1],.12],k:.95,r:[0,(cntQ(v.length,8)-.5)*.7,(cntQ(v.length,9)-.5)*.5]});}}},
  calce:1,inciso:1,vino:1};
const CNT_STILE=['','botti','calce','salsicce','bottiglie','inciso','assi','vino','candele','ceppi','ossa'];
// i tre dipinti: calce colata, vino schizzato, inciso nella pietra
function cntDipingi(f){const st=CNT_STILE[f];if(!CNT.cv){const [c,g]=cv(640,512);CNT.cv=c;CNT.tx=new THREE.CanvasTexture(c);CNT.tx.anisotropy=4;CNT.tx.userData.keep=true;const m=mat(0xffffff,{roughness:.95,map:CNT.tx,alphaTest:.42}),ge=new THREE.PlaneGeometry(6.25,5);m.userData.keep=ge.userData.keep=true;CNT.pl=new THREE.Mesh(ge,m);CNT.pl.receiveShadow=true;CNT.pl.userData.skipOl=true;}
  const g=CNT.cv.getContext('2d'),t=String(f);withSeed(4001+f,()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetX=g.shadowOffsetY=0;g.clearRect(0,0,640,512);g.textAlign='center';g.textBaseline='middle';g.lineCap=g.lineJoin='round';
    const L=cntLinee(t).map(p=>p.map(([x,y])=>[320+x*102,256-y*102]));
    if(st==='inciso'){// lastra di pietra con la cifra scavata
      g.fillStyle='#767d90';rrect(g,150,14,340,484,16);g.fillStyle='#949cb2';rrect(g,158,18,324,470,12);for(let i=0;i<26;i++){g.fillStyle=`rgba(${Math.random()<.5?'0,0,0':'255,255,255'},${rand(.02,.06)})`;g.beginPath();g.ellipse(rand(180,460),rand(40,470),rand(14,60),rand(8,26),rand(0,3),0,TAU);g.fill();}
      g.strokeStyle='#494d5b';g.lineWidth=5;g.strokeRect(178,38,284,430);g.font='330px Bungee, Impact, sans-serif';for(const [x,y,c] of [[5,7,'#c6cde0'],[-5,-6,'#14151c'],[0,0,'#262934']]){g.fillStyle=c;g.fillText(t,320+x,272+y);}
      g.strokeStyle='#33363f';g.lineWidth=4;g.beginPath();g.moveTo(470,60);for(const [x,y] of [[440,96],[448,130],[414,168],[420,196]])g.lineTo(x,y);g.stroke();g.fillStyle='rgba(86,120,62,.75)';for(let i=0;i<26;i++){g.beginPath();g.ellipse(rand(160,300),rand(446,490),rand(6,22),rand(4,9),0,0,TAU);g.fill();}}
    else{const vino=st==='vino',col=vino?'122,22,44':'208,200,180';
      // pennellate: tante setole affiancate lungo la cifra
      for(const p of L)for(let s=0;s<(vino?16:26);s++){const o=(s/(vino?15:25)-.5)*(vino?58:62),q=rand(-6,6);g.strokeStyle=`rgba(${col},${rand(.35,.85)})`;g.lineWidth=rand(3,7);g.beginPath();p.forEach(([x,y],i)=>{const a=x+o*.72+rand(-2,2)+(i?0:q),b=y+o*.72+rand(-2,2)+(i?0:q);i?g.lineTo(a,b):g.moveTo(a,b);});g.stroke();}
      // colature
      for(const p of L)for(let i=0;i<(vino?13:9);i++){const k=Math.floor(rand(1,p.length)),u=Math.random(),x=lerp(p[k-1][0],p[k][0],u)+rand(-14,14),y=lerp(p[k-1][1],p[k][1],u),l=rand(40,vino?170:120),w=rand(3,7);const gr=g.createLinearGradient(0,y,0,y+l);gr.addColorStop(0,`rgba(${col},.85)`);gr.addColorStop(1,`rgba(${col},.55)`);g.fillStyle=gr;rrect(g,x-w/2,y,w,l,w/2);g.beginPath();g.arc(x,y+l,w*.85,0,TAU);g.fill();}
      for(let i=0;i<(vino?60:34);i++){const p=L[0][Math.floor(rand(0,L[0].length))],a=rand(0,TAU),r=rand(30,vino?180:120);g.fillStyle=`rgba(${col},${rand(.4,.9)})`;g.beginPath();g.arc(p[0]+Math.cos(a)*r,p[1]+Math.sin(a)*r*.8,rand(1.5,vino?9:5),0,TAU);g.fill();}
      if(vino){g.strokeStyle=`rgba(${col},.5)`;g.lineWidth=7;for(const [x,y,r] of [[120,410,38],[532,120,34]]){g.beginPath();g.arc(x,y,r,.4,5.9);g.stroke();}}}
    CNT.fatto=f;});CNT.tx.needsUpdate=true;}
CNT.PIATTI=new Set(['arcata','finestra','nicchia','cella','grata','ceppi','mensola','trave','legnaia','cantinetta','formaggi']);const cntSenzaOmbra=g=>g.traverse(o=>{o.castShadow=false;});
const _dfCn=drawFloorNumber;drawFloorNumber=function(f){if(!CNT.vale(f))return _dfCn.apply(this,arguments);numCanvas.getContext('2d').clearRect(0,0,512,256);numTex.needsUpdate=true;if(CNT_NUM[CNT_STILE[f]]===1)cntDipingi(f);};
/* ---------- cosa c'è in ogni stanza: [pezzo, x, …] nel verso di chi guarda ---------- */
// m muro · t a terra contro il muro · c a terra, col centro nel mezzo · s dal soffitto · b barile vero
const CNT_STANZE=[null,
  {m:0,l:'t bottegigante -23.2|t bottegigante -13.2 .94|c scaletta -10.4|t cantinetta -5.6|c tavolaccio -1.6|t bottegigante 7.2 .9|t bottegigante 15.4|m grata 22.9|c cassetta 1.6',b:[-19.4,-16.6,11.9,18.6],s:'lampada -20.6|lampada 5.2|lampada 17.6'},
  {m:2,l:'t formaggi -26|c farina -21.4|m trave -13.2 5.0|t formaggi -14.8|c tavolaccio -11.2|m mensola -5.6 3.2|c cassetta -5.4|c farina .6|m mensola 7.2 3.5|t cantinetta 7.2|m trave 15.6 4.6|c tino 13.2|t formaggi 17.2|m grata 23',b:[-23.8,-2.6,4.9],s:'lampada -9.4|lampada 9.2|lampada 19'},
  {m:1,l:'c torchio -24|c tino -21|c cassetta -15.6|m nicchia -12.4|c alambicco -5.2|c tino .4|c torchio 7.2|c cassetta 13|t cantinetta 16.6|m grata 23',b:[-26.8,-9.9,-2.4,18.9],s:'trave -24.4 4.1|lampada -14.6|lampada 11.9|lampada 22.4'},
  {m:0,l:'t cantinetta -26|t cantinetta -22.8|c scaletta -20.8|t cantinetta -15.6|m nicchia -12|c tavolaccio -5|t cantinetta .9|t bottegigante 7.2 .9|m nicchia 13.6|t cantinetta 17|c cassetta 22.8',b:[-12,13.6,-2.6],s:'lampada -24.4|lampada -8.9|lampada 9.6|lampada 18.8'},
  {m:0,l:'m cella -23.4|m ceppi -15.6|m cella -12 .9|c palla -5.6|m ceppi 1.2|m cella 7.2 .86|c palla 13.4|m ceppi 17|m grata 23.2',b:[-19.6,4.6],s:'gabbia -20 1.25|gabbia 13 1.15|lampada 18.8'},
  {m:1,l:'t legnaia -26|t legnaia -22.6|c ceppo -15.4|t carbone -12|c carriola -5.4|t legnaia .6|t carbone 7.2|c scaletta 5.2|t legnaia 14|c ceppo 17.6|m grata 23',b:[-19.6,-9.9,11.9],s:'lampada -17|lampada 5.6|lampada 21.6'},
  {m:2,l:'c alambicco -25.6|c torchio -22|t bottegigante -13.2 .94|c scaletta -10.3|c tavolaccio -5.4|c alambicco .8|c tino 7.2|t cantinetta 13.2|c alambicco 17|c cassetta 23',b:[-19.5,-16.5,4.8,9.4],s:'lampada -15.8|lampada 1.2|lampada 12'},
  {m:0,l:'m nicchia -26|t cantinetta -22.4|m nicchia -15.6|m nicchia -12|c tavolaccio -5.4|m ceppi 1.2|m nicchia 7.2|t formaggi 13.2|c farina 17|m grata 23',b:[-26,-15.4,7.2],s:'gabbia -19.6 1.1|lampada 4.9|gabbia 18.8 1.1'},
  {m:1,l:'t carbone -25.4|c carriola -21.6|t legnaia -15.4|c ceppo -11.8|t legnaia -5.4|c carriola .4|t legnaia 7.2|t carbone 13.6|t legnaia 17.4|c ceppo 23',b:[-18.6,-2.4,10.9],s:'trave -13.4 4.2|lampada -21|lampada 6.2|lampada 20.8'},
  {m:0,l:'m cella -23.4|t bottegigante -13.2 .94|m ceppi -5.8|m ceppi .6|m cella 7.2 .86|c palla -9.8|m cella 15.6',b:[-18.9,11.6],s:'gabbia -18.8 1.3|gabbia 4 1.2|gabbia 21.4 1.1'}];
function cntStanza(f){const L=levelGroup,S=CNT_STANZE[f],boss=isBossFloor(f),z=ZONES[0],A=(n,x,y,zz,k,r)=>arr(L,n.includes('.')?n:'cantine.'+n,{p:[t2X(x),y,zz],k:k||1,r:r?[0,r,0]:null,poi:CNT.PIATTI.has(n)?cntSenzaOmbra:null});
  wallMat.map=cntMuro(S.m);wallMat.needsUpdate=true;
  // lesene sotto le fiaccole e arcate da una all'altra
  for(const x of CNT.LES)A('pilastro',x,0,-3.42,[1,1,.8]);const V=CNT.LES;for(let i=1;i<V.length;i++){const a=V[i-1],b=V[i],m=(b-a)/2;A('arcata',(a+b)/2,7.25,-3.36,[m/4.85,1,.8]);}
  for(const x of WIN_X)A('finestra',x,7,-3.22);
  const rr=()=>rand(-.10,.10);
  for(const q of S.l.split('|')){const [d,n,x,k]=q.split(' ');if(d==='m'){const alto=n==='trave'||n==='mensola';A(n,+x,alto?+k:0,-3.17,alto?1:+k||1);}else if(d==='t')A(n,+x+rr(),0,n==='carbone'?-2.95:-3.12,+k||1);else A(n,+x+rr(),0,n==='scaletta'?-3.12:n==='tavolaccio'?-2.1:-2.25,+k||1,rr());}
  // dal soffitto: dondolano appena
  S.s.split('|').forEach((q,i)=>{const [n,x,k]=q.split(' '),g=new THREE.Group(),kk=n==='trave'?1:+k||1.1;if(n==='trave'){A('trave',+x,+k,-3.1);return;}g.position.set(t2X(+x),CEIL-.2,n==='gabbia'?-2.2:-1.7);L.add(g);arr(g,'cantine.'+n,{p:[0,n==='gabbia'?-2.4*kk:0,0],k:kk});G.props.push({o:g,swing:.03+i*.012});});
  const wood=toon(0x7a5a3a),metal=toon(0x8a8f99);for(const x of S.b)addBarrel(t2X(x+rand(-.25,.25)),-1.75,wood,metal);
  for(const x of [-7,2.4,12.2,-17])if(Math.random()<.6)A('cantina.candeliere',x,0,-2.5);A('cantina.topo',rand(-20,18),0,-1.75,1,rand(-1,1));
  roomLight.color.setHex(z.light);roomLight.intensity=.5;
  if(boss){const dm=(geo,m,x,y,zz,par,ol)=>{const o=mesh(geo,m,x,y,zz,par||L,true);if(ol)outline(o,ol);return o;};buildBossRoom(bossFor(f),dm,{wood,woodD:toon(0x4a3220),metal,bone:toon(0xe8e0cc),gold:toon(0xd9b45a)});}
  // il numero: nel mezzo del muro, dentro l'arcata grande; dai guardiani sta dentro il loro sigillo
  const st=CNT_STILE[f],g=new THREE.Group();g.position.set(boss?-3:t2X(CNT.NX),boss?7.2:CNT.NY,boss?-2.98:-3.17);if(boss)g.scale.setScalar(.80);L.add(g);
  if(CNT_NUM[st]===1){if(CNT.fatto!==f)cntDipingi(f);g.add(CNT.pl);}else CNT_NUM[st](g,String(f));CNT.g=g;}
const _bdCn=buildDecor;buildDecor=function(f){CNT.on=CNT.vale(f);CNT.g=null;if(!CNT.on){if(G.zoneBuilt===0&&wallMat.map!==zoneTex(0).brick){wallMat.map=zoneTex(0).brick;wallMat.needsUpdate=true;}return _bdCn.apply(this,arguments);}return cntStanza(f);};
const _rvCn=riempiVuoti;riempiVuoti=function(){if(CNT.on)return;return _rvCn.apply(this,arguments);};
// il numero non è un arredo da spostare
const _inCn=ingombri;ingombri=function(){const r=_inCn.apply(this,arguments);return CNT.on?r.filter(i=>!i.o||i.o!==CNT.g):r;};
// la porta non si apre mai in una lesena; davanti a un muro crepato o a un avvenimento non resta nessun arredo
const _plCn=postoLibero;postoLibero=function(lo,hi,hw,v,altri){return _plCn.call(this,lo,hi,hw,v,CNT.on&&G.scene==='tower'?(altri||[]).concat(CNT.LES.map(x=>({a:x-.6,b:x+.6,p:14}))):altri);};
const _bwCn=buildWallHz;buildWallHz=function(x){if(CNT.on)sgombra(x,1.4);return _bwCn.apply(this,arguments);};
const _apCn=avvPosto;avvPosto=function(){const x=_apCn.apply(this,arguments);if(CNT.on)sgombra(x,1.5);return x;};
