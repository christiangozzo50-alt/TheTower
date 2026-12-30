
/* =========================================================
   LA CANTINA DEL CASTELLO: il seminterrato della prima torre, in pietra, con volte, botti e torce.
   La fucina di ferro di prima non è buttata: sta tutta in cellarFe e sarà il seminterrato della Torre di Ferro.
   cantinaStile('pietra'|'ferro') cambia abito: muri, arredi, luci e colore dell'aria. Postazioni e misure sono le stesse.
   Forme: modelli/oggetti/cantina.py → eroi/c_cantina.
   ========================================================= */
const CANT={stile:'ferro',col:[-14.3,-8.6,-3.75,.35,5.0,9.9,9.9+CBAY,18.1+CBAY],y0:3.45,su:2.6,onda:null,topo:{t:6,g:null}};
CANT.vz=z=>z>0?CANT.su:CANT.su*Math.sqrt(Math.max(0,1-(z/3.2)**2));
// campata: dal pilastro a al pilastro b (ai lati la volta prosegue dentro il muro)
CANT.camp=(()=>{const c=CANT.col,L=[[c[0]-5.4,c[0]]];for(let i=1;i<c.length;i++)L.push([c[i-1],c[i]]);L.push([c[c.length-1],c[c.length-1]+5]);return L;})();
/* ---------- pietra: muro a conci, lastre del pavimento, intonaco delle volte ---------- */
CANT.muro=(base,fuga,h0,h1,l0,l1,n)=>{const [c,g]=cv(512,512);g.fillStyle=fuga;g.fillRect(0,0,512,512);let y=0;const tinte=['#8b8478','#7d776d','#969080','#716c65','#85796a'];
  while(y<512){let h=Math.round(rand(h0,h1));if(512-y-h<h0*.6)h=512-y;let x=-Math.round(rand(0,l0));const x0=x;while(x<512+x0){let w=Math.round(rand(l0,l1));if(x+w>512+x0-l0*.5)w=512+x0-x;const col=shade(base||pick(tinte),rand(.78,1.08));
      for(const dx of [0,512]){g.fillStyle=col;rrect(g,x+dx+2,y+2,w-4,h-4,5);g.fillStyle='rgba(255,240,210,.10)';g.fillRect(x+dx+6,y+3,w-12,3);g.fillStyle='rgba(0,0,0,.20)';g.fillRect(x+dx+5,y+h-7,w-10,4);}
      for(let i=0;i<w*h/260;i++){g.fillStyle=Math.random()<.5?'rgba(0,0,0,.12)':'rgba(255,245,220,.07)';g.fillRect(x+rand(5,w-9),y+rand(5,h-9),rand(2,6),rand(2,4));}x+=w;}y+=h;}
  if(n)for(let i=0;i<n;i++){const x=rand(0,512),y2=rand(300,512),r=rand(10,30);g.fillStyle='rgba(84,104,62,.16)';for(let k=0;k<10;k++)g.fillRect(x+rand(-r,r),y2+rand(-r,r)*.6,rand(3,9),rand(2,6));}
  grime(g,512,512,2200,.16);return c;};
CANT.lastre=()=>{const [c,g]=cv(512,512);g.fillStyle='#1d1813';g.fillRect(0,0,512,512);for(let r=0;r<5;r++){const y=r*512/5,h=512/5;let x=r%2?-60:0;const x0=x;while(x<512+x0){let w=Math.round(rand(96,150));if(x+w>512+x0-70)w=512+x0-x;const col=shade(pick(['#776d5e','#6b6256','#80735f','#625a50']),rand(.82,1.06));
      for(const dx of [0,512]){g.fillStyle=col;rrect(g,x+dx+3,y+3,w-6,h-6,9);g.fillStyle='rgba(255,240,210,.08)';g.fillRect(x+dx+10,y+5,w-20,3);}for(let i=0;i<26;i++){g.fillStyle=Math.random()<.6?'rgba(0,0,0,.13)':'rgba(255,245,220,.06)';g.fillRect(x+rand(6,w-12),y+rand(6,h-10),rand(2,8),rand(2,4));}x+=w;}}
  grime(g,512,512,1800,.18);return c;};
(function(){const C=cellarMe,W=CH+CHR+6,MX=CBAY/2,col=CANT.col,y0=CANT.y0,su=CANT.su;
  const piano=(c,rx,ry)=>tex(c,rx,ry),pm=mat(0xffffff,{roughness:.95,map:piano(CANT.muro(null,'#2a221a',38,56,56,96,16),W/7,2)});
  mesh(new THREE.PlaneGeometry(W,14),pm,MX,4,-3.2,C,true);
  // pavimento: lastre sopra, muro scuro davanti
  const la=mat(0xffffff,{roughness:.9,map:piano(CANT.lastre(),W/6.4,8/6.4)}),fr=mat(0x8a8074,{roughness:.95,map:piano(CANT.muro('#5a5146','#15110d',50,66,90,140,0),W/8,.75)}),bu=mat(0x1c1712,{roughness:1});
  mesh(new THREE.BoxGeometry(W,6,8),[bu,bu,la,bu,fr,bu],MX,-3,.6,C,true);
  const pl=mat(0xc8bcaa,{roughness:.95,map:piano(CANT.muro(null,'#2a221a',38,56,56,96,10),8/7,2)});for(const s of [-1,1])mesh(new THREE.BoxGeometry(2,14,8),pl,s<0?-CH-1:CHR+1,4,.2,C,true);
  mesh(new THREE.BoxGeometry(W,1.6,6.6),bu,MX,y0+su+.86,0,C,true);
  // la volta: ogni campata è un arco, e tutte insieme ne formano uno solo che corre lungo la stanza
  const P_=[],U=[],I=[],NX=14,Z=[-3.2,-3.12,-2.9,-2.55,-2.1,-1.5,-.8,0,1.1,2.2,3.28];
  for(const [a,b] of CANT.camp){const c=(a+b)/2,r=(b-a)/2,o=P_.length/3;let l=0,py=0,px=0;
    for(let i=0;i<=NX;i++){const t=Math.PI*(1-i/NX),x=c+Math.cos(t)*r,f=su*Math.sin(t);if(i)l+=Math.hypot(x-px,f-py);px=x;py=f;for(const z of Z){const g=CANT.vz(z);P_.push(x,y0+Math.max(f,g),z);U.push((a+l)/6.2,z/6.2);}}
    const m=Z.length;for(let i=0;i<NX;i++)for(let j=0;j<m-1;j++){const q=o+i*m+j;I.push(q,q+m,q+1,q+1,q+m,q+m+1);}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P_,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();
  mesh(g,mat(0xf0e6d6,{roughness:.95,map:piano(CANT.muro(null,'#2a221a',26,36,48,80,0),1,1),side:THREE.DoubleSide}),0,0,0,C,true);
  if(!EV.on)return;const ombra=new Set(['colonna','scala','bottona','sacchi','portale']),a=(n,o)=>arr(C,'cantina.'+n,ombra.has(n)?o:Object.assign({poi:g=>g.traverse(q=>{q.castShadow=false;})},o));   // l'ombra la fanno solo le cose grandi
  // pilastri, nervature e archi sul muro
  col.forEach((x,i)=>{a('colonna',{p:[x,0,-2.85],r:[0,i%2?Math.PI:0,0]});a('costola',{p:[x,y0,0],col:{pelo:0x6e675c,capelli:0x58524a}});});
  CANT.camp.forEach(([p,q],i)=>{const r=(q-p)/2,c=(p+q)/2,L=r>3.4;if(i<CANT.camp.length-1)a(L?'arcone':'arco',{p:[c,y0-.02,-3.04],k:[(r-.22)/(L?3.75:2.42),1,1]});});
  // torce sui pilastri: fiamma, alone sul muro, scintille
  const [hc,hg]=cv(64,64),rg=hg.createRadialGradient(32,32,2,32,32,32);rg.addColorStop(0,'rgba(255,190,110,.85)');rg.addColorStop(.35,'rgba(255,130,50,.32)');rg.addColorStop(1,'rgba(255,90,20,0)');hg.fillStyle=rg;hg.fillRect(0,0,64,64);
  const hm=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(hc),transparent:true,opacity:.5,depthWrite:false,blending:THREE.AdditiveBlending});CANT.alone=hm;
  const alone=(x,y,z,s)=>{const m=mesh(new THREE.PlaneGeometry(s,s),hm,x,y,z,C,true);m.renderOrder=1;return m;};
  for(const x of col.slice(0,7)){a('torcia',{p:[x,2.30,-2.53],k:1.15});CFX.flame(C,x,2.96,-2.13,0xff8a2a,1.25);alone(x,3.0,-2.35,3.1);}
  cellarAnims.push((dt,t)=>{hm.opacity=.46+Math.sin(t*9)*.03+Math.sin(t*13.7)*.025;});
  // canna del camino sopra il forno
  const fx=FORGE_X-.45;a('canna',{p:[fx,2.42,-2.5]});
  // lampadari: ruote di carro con le candele. Le otto fiammelle sono una forma sola (e una sola per il loro alone)
  const unite=(L,rx,ry)=>{const b=new THREE.SphereGeometry(1,7,6),n=b.attributes.position.count,pos=new Float32Array(n*3*L.length),ix=[];L.forEach(([x,y,z],k)=>{for(let i=0;i<n;i++){pos[(k*n+i)*3]=x+b.attributes.position.getX(i)*rx;pos[(k*n+i)*3+1]=y+b.attributes.position.getY(i)*ry;pos[(k*n+i)*3+2]=z+b.attributes.position.getZ(i)*rx;}for(const i of b.index.array)ix.push(i+k*n);});b.dispose();const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();return g;};
  const fmA=new THREE.MeshBasicMaterial({color:0xfff2c0}),fmB=new THREE.MeshBasicMaterial({color:0xffb050,transparent:true,opacity:.5,depthWrite:false,blending:THREE.AdditiveBlending});
  const fiammelle=(p,L)=>{mesh(unite(L,.038,.075),fmA,0,0,0,p,true).renderOrder=1;mesh(unite(L,.075,.14),fmB,0,0,0,p,true).renderOrder=1;};
  for(const [x,y] of [[-6.2,5.02],[2.65,5.02],[12.6+CBAY,5.05]]){const p=new THREE.Group();p.position.set(x,y+1.1,.1);C.add(p);arr(p,'cantina.ruotona',{p:[0,-1.1,0],poi:g=>g.traverse(q=>{q.castShadow=false;})});fiammelle(p,[0,1,2,3,4,5,6,7].map(k=>{const q=TAU*(k+.5)/8;return [Math.sin(q)*.78,-.74+.03*(k%3),Math.cos(q)*.78];}));const h=mesh(new THREE.PlaneGeometry(2.6,1.7),hm,0,-.75,.1,p,true);h.renderOrder=1;cellarAnims.push((dt,t)=>{p.rotation.z=Math.sin(t*.55+x)*.012;});}
  // scala di pietra con la porta di quercia in cima
  a('scala',{p:[CSCALA,0,-2.2]});a('uscio',{p:[CSCALA+4.45,7*.48,-3.02],k:.80});a('torcia',{p:[CSCALA+3.15,4.15,-3.1],k:.95});CFX.flame(C,CSCALA+3.15,4.70,-2.75,0xff8a2a,1.0);alone(CSCALA+3.2,4.7,-2.95,2.6);arr(C,'arredo.botte',{p:[CSCALA+3.72,0,-1.95],k:.74});arr(C,'arredo.botte',{p:[CSCALA+4.34,0,-2.05],k:.62});
  // botti grandi, scaffale, sacchi, paglia, provviste appese, gonfaloni
  a('bottona',{p:[10.98+CBAY,0,-2.15],k:.94});a('bottona',{p:[5.15,0,-2.1],k:.86});a('scaffale',{p:[7.45,3.74,-2.9],k:.84});a('sacchi',{p:[-8.55,0,-2.0],k:.92});a('sacchi',{p:[9.35,0,-2.1],k:.72,r:[0,.5,0]});a('paglia',{p:[18.15+CBAY,0,-2.3],k:.95});
  a('appesi',{p:[-1.75,4.72,-2.2],k:.95});a('stemma',{p:[-16.8,5.42,-3.0],k:.92});a('stemma',{p:[11.2+CBAY,5.3,-3.0],k:.95});
  for(const [x,z,r,k] of [[-17.9,1.6,0,1.1],[-13.2,2.6,1,1],[-9.4,.9,2,.9],[-4.4,2.4,.5,1.1],[-.4,.8,2.2,.9],[4.4,2.7,1.2,1],[6.0,-.9,.4,1.1],[9.6,1.2,2.8,1],[11.1,1.6,.8,1],[11.6+CBAY,-.9,.2,1.2],[14.4+CBAY,2.5,1.7,1],[17.3+CBAY,.4,.3,1.2],[17.9+CBAY,-1.2,2,1.2]])a('ciuffo',{p:[x,0,z],r:[0,r,0],k});
  // insegna della bottega, di legno
  {const g=new THREE.Group();g.position.set(SHOP_X-.4,3.72,-1.7);C.add(g);arr(g,'cantina.insegna',{});const [c,x]=cv(128,44);x.fillStyle='#3a2010';x.fillRect(0,0,128,44);x.strokeStyle='#c8963a';x.lineWidth=3;x.strokeRect(2.5,2.5,123,39);x.fillStyle='#ffd88a';x.font='bold 24px "Pixelify Sans", monospace';x.textAlign='center';x.textBaseline='middle';x.fillText('BOTTEGA',64,23);const t=new THREE.CanvasTexture(c);t.magFilter=THREE.NearestFilter;mesh(new THREE.PlaneGeometry(1.46,.50),new THREE.MeshBasicMaterial({map:t}),0,0,.10,g,true);}
  // sul banco: liuto, candela, calamaio e clessidra al posto di grammofono, leve e lampada
  {const g=new THREE.Group();g.position.set(INTER.find(i=>i.id==='bench').x,1.0,-2.05);C.add(g);arr(g,'cantina.liuto',{p:[-.92,0,0],k:.72,r:[0,.25,0]});arr(g,'cantina.calamaio',{p:[-.22,0,.12],k:.85});arr(g,'cantina.clessidra',{p:[.34,0,-.12],k:.72});arr(g,'cantina.candeliere',{p:[1.18,0,-.12],k:.95});CFX.flame(g,1.18,.50,-.12,0xffa040,.5);const h=mesh(new THREE.PlaneGeometry(1.3,1.3),hm,1.18,.5,-.05,g,true);h.renderOrder=1;}
  // porta del gioco in rete: un arco di pietra con le rune e un velo di luce che gira
  {const g=new THREE.Group();g.position.set(CHR-.10,0,-.4);g.rotation.y=-Math.PI/2;C.add(g);arr(g,'cantina.portale',{k:.97});const [c,x]=cv(128,128);x.translate(64,64);for(let i=0;i<150;i++){const a0=i*2.4,r=6+i*.36;x.strokeStyle=`rgba(${pick(['127,240,228','70,190,210','220,255,250'])},${rand(.15,.6)})`;x.lineWidth=rand(1.5,4);x.beginPath();x.arc(0,0,r,a0,a0+rand(.5,1.5));x.stroke();}const t=new THREE.CanvasTexture(c);t.magFilter=THREE.NearestFilter;
    const sg=new THREE.Shape();sg.moveTo(-.78,.1);sg.lineTo(.78,.1);sg.lineTo(.78,1.80);sg.absarc(0,1.80,.78,0,Math.PI);sg.lineTo(-.78,.1);mesh(new THREE.ShapeGeometry(sg,14),new THREE.MeshBasicMaterial({color:0x0a3a40}),0,0,-.02,g,true);
    const v=[];for(const [s,o,z] of [[1.50,.75,.02],[1.1,.6,.05]]){const m=mesh(new THREE.CircleGeometry(s/2,28),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:o,depthWrite:false,blending:THREE.AdditiveBlending}),0,1.45,z,g,true);v.push(m);}v[0].scale.y=1.12;cellarAnims.push(dt=>{v[0].rotation.z+=dt*.55;v[1].rotation.z-=dt*.9;});}
  // pulviscolo d'oro e scintille del forno
  CFX.points(C,{n:40,col:0xffc070,size:.05,op:.75,v:.28,add:true,src:[-11.7,-11.9,-11.5,-5,4,11,-15],z0:-2.0,z1:3.2});
  // il topolino: ogni tanto attraversa di corsa la cantina
  {const g=new THREE.Group();g.visible=false;C.add(g);arr(g,'cantina.topo',{});CANT.topo.g=g;SEM.mob.add(g);const T=CANT.topo;cellarAnims.push((dt,t)=>{if(CANT.stile!=='pietra')return;T.t-=dt;if(!g.visible){if(T.t<0&&G.state==='cellar'){T.v=pick([-1,1]);T.x=clamp(P.x-T.v*rand(5,9),-CH+1,CHR-1);T.z=rand(1.9,3.1);T.d=rand(1.6,2.6);T.f=0;g.visible=true;SEM.mob.add(g);}else return;}
      T.f+=dt;const fermo=T.f>.9&&T.f<1.5;if(!fermo)T.x+=T.v*dt*5.2;g.position.set(T.x,fermo?0:Math.abs(Math.sin(t*26))*.03,T.z);g.rotation.y=T.v>0?0:Math.PI;g.rotation.z=fermo?.35:Math.sin(t*26)*.08;if(T.f>T.d+.6||T.x<-CH+.6||T.x>CHR-.6){g.visible=false;T.t=rand(14,30);}});}
})();
/* ---------- cambio d'abito ---------- */
const CANT_ARIA={ferro:{bg:0x100806,hemi:0xffb070,atm:{sh:[1.04,.90,.90],hi:[1.10,1.0,.86],bl:1.15}},pietra:{bg:0x0d0a08,hemi:0xffdcb8,atm:{sh:[.98,.94,.96],hi:[1.07,1.0,.90],bl:1.05}}};
// le luci sono sempre le stesse otto (aggiungerne farebbe scattare il gioco): cambiano posto, colore e forza
const CANT_LUCI={lava:[[[-8.6,3.0,-1.2,0xff9a4a,1.0,11],[7.4,3.1,-1.0,0xff9a4a,1.05,12]],0],banco:[[-15.6,2.6,-1.0,0xffb060,.95,8]],ped:[[PED_X-1.2,3.0,-.9,0xffb468,.95,9]],scala:[[CSCALA+2.4,4.2,-1.2,0xffa050,1.1,9]]};
function cantinaStile(s){if(!EV.on)s='ferro';if(CANT.stile===s)return;CANT.stile=s;const me=s==='pietra';cellarFe.visible=!me;cellarMe.visible=me;if(SALA.on!=='officina')delete SALA.set.officina;   // la stanza delle impostazioni si rifà con gli attrezzi giusti

  const L=[...CFX.lum.lava.map((l,i)=>[l,CANT_LUCI.lava[0][i]]),[CFX.lum.banco,CANT_LUCI.banco[0]],[CFX.lum.ped,CANT_LUCI.ped[0]],[CFX.lum.scala,CANT_LUCI.scala[0]]];
  for(const [l,n] of L){const q=l.userData.ferro||(l.userData.ferro=[l.position.x,l.position.y,l.position.z,l.color.getHex(),l.intensity,l.distance]),v=me?n:q;l.position.set(v[0],v[1],v[2]);l.color.setHex(v[3]);l.intensity=v[4];l.distance=v[5];const c=cellarLights.find(k=>k.light===l);if(c)c.base=v[4];}
  pedBeam.material.color.setHex(me?0xffd9a0:0x3fcfc0);Object.assign(ATM_CELLAR,CANT_ARIA[s].atm);if(G.scene==='cellar')cellarAmbience();}
const _caCt=cellarAmbience;cellarAmbience=function(){const r=_caCt.apply(this,arguments),a=CANT_ARIA[CANT.stile];scene.background.setHex(a.bg);scene.fog.color.setHex(a.bg);hemi.color.setHex(a.hemi);return r;};
// quale abito: la pietra per la Torre dei Re, la fucina per la Torre di Ferro
CANT.scegli=()=>TORRE===2?'ferro':'pietra';
const _ecCt=enterCellar;enterCellar=function(){cantinaStile(CANT.scegli());return _ecCt.apply(this,arguments);};
cantinaStile(CANT.scegli());
if(EV.on)cvCarica('cantina');
