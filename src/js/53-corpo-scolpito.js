/* =========================================================
   CORPO SCOLPITO PER TUTTI
   1) eroi e nemici con uno scheletro usano un corpo modellato: muscoli, viso, dita, stivali; gli scheletri hanno ossa vere
   2) i colori d'acciaio e d'oro riflettono come metallo
   3) ogni personaggio, arma e guardiano riceve ombre nelle pieghe e spigoli illuminati, calcolati una volta quando nasce
   4) mantelli con pieghe, spallacci a lame bordate, bracciali e schinieri con spigolo
   ========================================================= */
BMD_COR.n='cor';
/* ---------- metallo: lo dice il colore ---------- */
function metalOf(c){const C=c&&c.isColor?c:new THREE.Color(c);const h=C.getHex(),r=(h>>16&255)/255,g=(h>>8&255)/255,b=(h&255)/255,mx=Math.max(r,g,b),mn=Math.min(r,g,b),l=(mx+mn)/2;
  if(b>=r+.018&&b>=g&&g>=r&&mx-mn<.14&&l>.22&&l<.93)return .62+.2*Math.min(1,l);            // acciaio e ferro
  if(r>.62&&r>g&&g>b&&g>.40&&g<.80&&b<.46&&(r-b)>.34&&(g-b)>.16&&(r-g)>.09&&(r-g)<.32)return .6;   // oro, ottone, bronzo
  return 0;}
let MT_OFF=false;   // creature di pietra: grigie ma non di metallo
const mtTag=m=>{if(MT_OFF&&m)m.userData.mt=0;if(m&&m.isMeshToonMaterial&&m.userData.mt==null&&m.side!==THREE.DoubleSide)m.userData.mt=m.emissiveIntensity>1?0:metalOf(m.color);return m;};
const _kitS=kitFor;kitFor=function(R){const K=_kitS(R),m0=K.m;K.m=(c,o)=>mtTag(m0(c,o));return K;};
const _wkS=wkit;wkit=function(rarity,effect,hero){const K=_wkS(rarity,effect,hero);for(const [k,v] of [['metal',.85],['steel',.6],['gold',.65]])if(K[k])K[k].userData.mt=v;return K;};

/* ---------- ombre nelle pieghe ----------
   Il personaggio viene "riempito" in una griglia di cubetti; ogni punto guarda quanti cubetti pieni ha davanti da vicino. */
const AOD=(()=>{const L=[];for(let i=0;i<13;i++){const z=1-(i+.5)/13*.92,a=i*2.39996,r=Math.sqrt(1-z*z);L.push([r*Math.cos(a),r*Math.sin(a),z]);}return L;})();
const AOMEM=new Map();
// un materiale legge i colori dei vertici solo se li hanno tutti i pezzi che lo usano
function aoUse(users){for(const [m,L] of users)if(m.isMeshToonMaterial&&!m.vertexColors&&L.every(q=>q.geometry.attributes.color)){m.vertexColors=true;m.needsUpdate=true;}}
function sculptShade(root,o){o=o||{};root.updateMatrixWorld(true);const ms=[],box=new THREE.Box3(),v=new THREE.Vector3(),inv=new THREE.Matrix4().copy(root.matrixWorld).invert(),M4=new THREE.Matrix4();let tot=0;
  root.traverse(q=>{if(!q.isMesh||q.material===OUT||!q.visible||Array.isArray(q.material)||!q.geometry.attributes.position||q.material.transparent)return;const g=q.geometry;tot+=g.attributes.position.count;ms.push(q);});
  if(!ms.length||tot>90000)return;
  // stesso modello già calcolato (un altro cavaliere, la stessa spada): si riusano le ombre
  const mem=o.key&&AOMEM.get(o.key);
  if(mem&&mem.length===ms.length&&ms.every((q,i)=>!mem[i]||mem[i].length===q.geometry.attributes.position.count*4)){const us=new Map();ms.forEach((q,i)=>{const a=us.get(q.material)||[];a.push(q);us.set(q.material,a);if(mem[i]&&!q.geometry.userData.ao){q.geometry.setAttribute('color',new THREE.BufferAttribute(mem[i],4));q.geometry.userData.ao=true;}});aoUse(us);return;}
  const P_=[];for(const q of ms){M4.multiplyMatrices(inv,q.matrixWorld);const a=q.geometry.attributes.position,w=new Float32Array(a.count*3);for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(M4);w[i*3]=v.x;w[i*3+1]=v.y;w[i*3+2]=v.z;box.expandByPoint(v);}P_.push(w);}
  const sz=box.getSize(new THREE.Vector3()),cs=Math.max(o.cell||.026,Math.max(sz.x,sz.y,sz.z)/96),nx=Math.ceil(sz.x/cs)+3,ny=Math.ceil(sz.y/cs)+3,nz=Math.ceil(sz.z/cs)+3,bx=box.min.x-cs,by=box.min.y-cs,bz=box.min.z-cs,G_=new Uint8Array(nx*ny*nz),at=(x,y,z)=>{const i=(x-bx)/cs|0,j=(y-by)/cs|0,k=(z-bz)/cs|0;return i<0||j<0||k<0||i>=nx||j>=ny||k>=nz?0:G_[i+nx*(j+ny*k)];};
  const put=(x,y,z)=>{G_[((x-bx)/cs|0)+nx*(((y-by)/cs|0)+ny*((z-bz)/cs|0))]=1;};
  ms.forEach((q,mi)=>{const w=P_[mi],I=q.geometry.index,n=I?I.count:w.length/3;for(let i=0;i<n;i+=3){const a=(I?I.getX(i):i)*3,b=(I?I.getX(i+1):i+1)*3,c=(I?I.getX(i+2):i+2)*3;
    const e=Math.max(Math.abs(w[a]-w[b])+Math.abs(w[a+1]-w[b+1])+Math.abs(w[a+2]-w[b+2]),Math.abs(w[a]-w[c])+Math.abs(w[a+1]-w[c+1])+Math.abs(w[a+2]-w[c+2]),Math.abs(w[b]-w[c])+Math.abs(w[b+1]-w[c+1])+Math.abs(w[b+2]-w[c+2])),s=Math.min(14,Math.max(1,Math.ceil(e/cs/1.3)));
    for(let u=0;u<=s;u++)for(let t=0;t<=s-u;t++){const p=u/s,r=t/s,k=1-p-r;put(w[a]*k+w[b]*p+w[c]*r,w[a+1]*k+w[b+1]*p+w[c+1]*r,w[a+2]*k+w[b+2]*p+w[c+2]*r);}}});
  const dirs=isTouch?AOD.filter((_,i)=>i%2===0):AOD,nm=new THREE.Matrix3(),N=new THREE.Vector3(),users=new Map();
  ms.forEach(q=>{const a=users.get(q.material)||[];a.push(q);users.set(q.material,a);});
  ms.forEach((q,mi)=>{const g=q.geometry,m=q.material;if(g.userData.ao||g.userData.keep&&g.attributes.color&&!o.keep||!m.isMeshToonMaterial||m.map||m.emissiveIntensity>1||!g.attributes.normal)return;
    const w=P_[mi],nn=g.attributes.normal,n=nn.count;nm.getNormalMatrix(M4.multiplyMatrices(inv,q.matrixWorld));
    // spigoli: quanto i vicini stanno sotto o sopra il piano del punto
    const cv=new Float32Array(n),cn=new Uint16Array(n),I=g.index,W3=new Float32Array(n*3);for(let i=0;i<n;i++){N.fromBufferAttribute(nn,i).applyMatrix3(nm).normalize();W3[i*3]=N.x;W3[i*3+1]=N.y;W3[i*3+2]=N.z;}
    if(I)for(let i=0;i<I.count;i+=3)for(let e=0;e<3;e++){const a=I.getX(i+e),b=I.getX(i+(e+1)%3),dx=w[b*3]-w[a*3],dy=w[b*3+1]-w[a*3+1],dz=w[b*3+2]-w[a*3+2],l=Math.hypot(dx,dy,dz);if(l<1e-5)continue;cv[a]+=(W3[a*3]*dx+W3[a*3+1]*dy+W3[a*3+2]*dz)/l;cn[a]++;cv[b]-=(W3[b*3]*dx+W3[b*3+1]*dy+W3[b*3+2]*dz)/l;cn[b]++;}
    const oc=g.attributes.color,c=new Float32Array(n*4),mt=m.vertexColors?0:(m.userData.mt||0);
    for(let i=0;i<n;i++){const x=w[i*3],y=w[i*3+1],z=w[i*3+2],a=W3[i*3],b=W3[i*3+1],d=W3[i*3+2];let ux,uy,uz;if(Math.abs(b)<.9){ux=d;uy=0;uz=-a;}else{ux=0;uy=-d;uz=b;}const ul=Math.hypot(ux,uy,uz)||1;ux/=ul;uy/=ul;uz/=ul;const vx=b*uz-d*uy,vy=d*ux-a*uz,vz=a*uy-b*ux;let h=0;
      const sx=x+a*cs*1.35,sy=y+b*cs*1.35,sz_=z+d*cs*1.35;for(const D of dirs){const ex=ux*D[0]+vx*D[1]+a*D[2],ey=uy*D[0]+vy*D[1]+b*D[2],ez=uz*D[0]+vz*D[1]+d*D[2];if(at(sx+ex*cs*.9,sy+ey*cs*.9,sz_+ez*cs*.9))h+=1;else if(at(sx+ex*cs*2.3,sy+ey*cs*2.3,sz_+ez*cs*2.3))h+=.72;else if(at(sx+ex*cs*4.2,sy+ey*cs*4.2,sz_+ez*cs*4.2))h+=.38;}
      const ao=1-h/dirs.length,k=cn[i]?clamp(-cv[i]/cn[i]*.6,-.16,.18):0,s=(.50+.56*ao)*(1+k);
      if(oc){c[i*4]=oc.getX(i)*s;c[i*4+1]=oc.getY(i)*s;c[i*4+2]=oc.getZ(i)*s;c[i*4+3]=oc.itemSize>3?oc.getW(i):0;}else{c[i*4]=c[i*4+1]=c[i*4+2]=s;c[i*4+3]=mt;}}
    g.setAttribute('color',new THREE.BufferAttribute(c,4));g.userData.ao=true;});
  if(o.key){if(AOMEM.size>90)AOMEM.clear();AOMEM.set(o.key,ms.map(q=>q.geometry.userData.ao?q.geometry.attributes.color.array:null));}
  aoUse(users);}
const sculptOk=/ombre-piatte/.test(location.hash)?()=>{}:(r,o)=>{try{sculptShade(r,o);}catch(e){console.warn('ombre non calcolate',e);}};

/* ---------- corpo ---------- */
const hexC=m=>m.color.getHex();
function corPal(R,o){const h=c=>new THREE.Color(c),sk=hexC(R.skinM),p={pelle:sk,camicia:hexC(R.shirtM),manica:hexC(R.sleeveM),avamb:hexC(R.foreM),calzoni:hexC(R.pantsM),stivale:hexC(R.bootM),suola:0x2a1e18,guanto:hexC(R.gloveM),sopr:hexC(R.hairM),bocca:h(sk).multiplyScalar(.62).lerp(h(0x8a2a2a),.25).getHex(),bianco:0xffffff,occhio:o.eyeGlow||0x17121c,scuro:0x14101a,cuoio:h(hexC(R.bootM)).lerp(h(0x2a1a10),.45).getHex(),acciaio:0xb8bec8,osso:sk,occhi:o.eyeGlow||0xffc060,ao:.82,mt:{occhio:o.eyeGlow?1:0}};
  p.k='c'+[p.pelle,p.camicia,p.manica,p.avamb,p.calzoni,p.stivale,p.guanto,p.sopr,p.occhio].join('.');return p;}
const _bbS=buildBody;
buildBody=function(o){const R=_bbS(o),B=R.B,D=BMD_COR;const old=[];R.model.traverse(q=>{if(q.isMesh&&q.material!==OUT)old.push(q);});for(const q of old){if(q.parent)q.parent.remove(q);q.geometry.dispose();for(const u of q.children)u.geometry.dispose();}
  const bone=o.skin!=null&&(o.shirt==='skin'||o.shirt===o.skin)&&o.sleeve===o.skin&&o.bones,pal=corPal(R,o),m=bmMat(),put=(b,par,f,s,ol)=>{const q=bmMesh(D,b,pal,m,par,f,ol);q.scale.set(s==null?B:s,1,s==null?B:s);return q;};
  R.mats.push(m);R.bodyM=m;R.bodyPal=pal;R.hands=[];R.boots=[];R.eyes=[];R.bodyP={};const bare=o.feet==='bare'||o.feet==='sandal',nudo=c=>c===hexC(R.skinM);
  R.bodyP.bacino=[put('bacino',R.pelvis)];
  R.torsoMesh=put(nudo(pal.camicia)?'busto':'bustoV',R.torso);R.bodyP.collo=[put('collo',R.chest)];R.headMesh=put('testa',R.head,false,1);R.bodyP.orecchi=[put(o.ears==='elf'?'orecchioE':'orecchio',R.head,false,1,.009)];
  put('faccia',R.face,false,1,0);if(o.eyes!==false)R.eyes.push(put('occhi_',R.face,false,1,0));
  R.bodyP.gambe=[];R.bodyP.braccia=[];
  R.legs.forEach((l,i)=>{const f=i===0,nk=nudo(pal.calzoni);R.bodyP.gambe.push([put(nk?'cosciaN':'coscia',l.hip,f),put(nk?'stincoN':'stinco',l.knee,f)]);if(bare){const q=put('piede',l.foot,f);R.bodyP.gambe[i].push(q);if(o.feet==='sandal')put('lacci',l.foot,f,null,.008);}else R.boots.push(put('stivale',l.foot,f));});
  R.arms.forEach((a,i)=>{const f=i===0;R.bodyP.braccia.push([put(nudo(pal.manica)?'spalla':'spallaV',a.sh,f),put(nudo(pal.avamb)?'avam':'avamV',a.el,f)]);R.hands.push(put('mano',a.el,f,1));});
  return R;};
const reCol=(R,L,slot,m)=>{const p=Object.assign({},R.bodyPal,{[slot]:hexC(m)});p.k=R.bodyPal.k+slot+hexC(m);p.mt=Object.assign({},p.mt,{[slot]:m.userData.mt||0});for(const h of L){const b=slot==='guanto'?'mano':'stivale';h.geometry=bmGeo(BMD_COR,b,p,L.indexOf(h)===0);}};
SP.hands=function(R,m){reCol(R,R.hands,'guanto',m);};SP.boots=function(R,m){reCol(R,R.boots,'stivale',m);};
/* scheletri: al posto della pelle color osso, le ossa */
const _skS=skeleton;
skeleton=function(R,K,bone,eyeC,o){o=o||{};if(!BMD_COR.o_testa)return _skS(R,K,bone,eyeC,o);const D=BMD_COR,B=R.B,sk=hexC(R.skinM),P0=R.bodyPal,pal=Object.assign({},P0,{k:P0.k+'o'+eyeC,osso:hexC(bone),occhi:eyeC,ao:.62,mt:{occhio:0}}),m=R.bodyM,s=B/.85*.5+.5,put=(b,par,f)=>{const q=bmMesh(D,b,pal,m,par,f);q.scale.set(s,1,s);return q;},del=q=>{if(q&&q.parent)q.parent.remove(q);};
  R.face.visible=false;del(R.headMesh);R.bodyP.orecchi.forEach(del);R.bodyP.collo.forEach(del);R.headMesh=bmMesh(D,'o_testa',pal,m,R.head,false);put('o_collo',R.chest);
  if(!o.noRibs){del(R.torsoMesh);R.torsoMesh=put('o_busto',R.torso);}
  if(P0.calzoni===sk||!o.noRibs&&P0.calzoni===P0.pelle){R.bodyP.bacino.forEach(del);put('o_bacino',R.pelvis);R.legs.forEach((l,i)=>{R.bodyP.gambe[i].forEach(del);put('o_coscia',l.hip,i===0);put('o_stinco',l.knee,i===0);});}
  if(P0.stivale===sk){R.boots.forEach(del);R.boots=[];R.legs.forEach((l,i)=>put('o_piede',l.foot,i===0));}
  R.arms.forEach((a,i)=>{const L=R.bodyP.braccia[i];if(P0.manica===sk){del(L[0]);put('o_spalla',a.sh,i===0);}if(P0.avamb===sk){del(L[1]);if(P0.guanto===sk)del(R.hands[i]);put('o_braccio',a.el,i===0);}});
  return K.g(eyeC,2);};

/* ---------- pezzi comuni ---------- */
// stoffa con pieghe che si aprono verso il basso e continuano da un telo all'altro
const _f2S=flow2;
flow2=function(R,par,pos,n,len,w0,w1,m,base,amp,cv,jag,th){const segs=_f2S.apply(this,arguments);if(w0<.15)return segs;const ph=(pos[0]*7+pos[2]*3)%6.28,K=w0>.3?3.4:2.3,A=w0>.3?.034:.016;
  segs.forEach((g,i)=>{for(const q of g.children){if(!q.isMesh||q.material!==m)continue;const fold=geo=>{const a=geo.attributes.position,wm=lerp(w0,w1,(i+.5)/n)/2;for(let k=0;k<a.count;k++){const t=clamp((i-a.getY(k)/len)/n,0,1),u=a.getX(k)/wm;a.setZ(k,a.getZ(k)+(A*t+.003)*Math.cos(u*Math.PI*K*.5+ph)+A*.35*t*Math.sin(u*Math.PI*K+1.3));}a.needsUpdate=true;};
    fold(q.geometry);q.geometry.computeVertexNormals();for(const h of q.children)if(h.material===OUT)fold(h.geometry);}});return segs;};

SP.pauldron=function(R,m,o){o=o||{};const n=o.layers||3,r=(o.r||.11)*R.B,tr_=o.trim||m;
  for(const [i,a] of R.arms.entries()){const s=i===0?-1:1;
    for(let k=n-1;k>=0;k--){const q=r*(1.06-k*.06),y=.034-k*.042,z=1.12;const g=G3.dome(q,.53,.78,z),p=g.attributes.position;for(let j=0;j<p.count;j++){const y0=p.getY(j)/q;if(k===0&&y0<.62){const an=Math.atan2(p.getX(j),p.getZ(j)),f=1+.022*Math.cos(an*9)*(1-Math.abs(y0)/.62);p.setX(j,p.getX(j)*f);p.setZ(j,p.getZ(j)*f);}}g.computeVertexNormals();
      const d=M(a.sh,g,k===0?m:(o.m2||m),[s*(.010+k*.010),y,0],{r:[0,0,-s*(.36+k*.10)],ol:k===0?.014:.009});M(d,G3.hring(q*1.005,k===0?.0115:.0075,z),k===0?tr_:m,[0,-.004,0],{ol:0});}
    if(o.trim){M(a.sh,G3.tube([[s*.02,.058,r*1.02],[s*.05,.100,r*.5],[s*.06,.112,0],[s*.05,.100,-r*.5],[s*.02,.058,-r*1.02]],.0085,.0085,16,6),o.trim,null,{ol:0});M(a.sh,G3.ell(.017,.015,.017,10,8),o.trim,[s*.062,.118,0],{ol:0});}
    if(o.spikes)for(let k=0;k<o.spikes;k++){const zz=(k-(o.spikes-1)/2)*.07;M(a.sh,G3.tube([[s*(.07-Math.abs(zz)*.3),.07-Math.abs(zz)*.3,zz],[s*.12,.13,zz*1.2],[s*.135,.215-Math.abs(zz)*.5,zz*1.5]],.026,.002,8,8),o.spikeM||m,null);}}};
SP.bracer=function(R,m,o){o=o||{};const r0=(o.r0||.064)*R.B,r1=(o.r1||.052)*R.B,L=o.len||.16,y=o.y==null?-.18:o.y,rm=o.ring||m;for(const a of R.arms){const pts=[[r1+.001,-L/2],[r1+.004,-L/2+.02],[lerp(r1,r0,.5)+.004,0],[r0+.004,L/2-.03],[r0+.012,L/2],[r0+.004,L/2+.002],[r0-.004,L/2-.02]];
    const g=G3.lathe(pts,22),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),q=Math.hypot(x,z)||1,k=1+.10*Math.exp(-Math.pow((Math.abs(Math.atan2(x,z))-1.57)/.22,2));p.setX(i,x*k);}g.computeVertexNormals();M(a.el,g,m,[0,y,0]);
    M(a.el,G3.hring(r0+.011,.0062,1),rm,[0,y+L/2,0],{ol:0});M(a.el,G3.hring(r1+.003,.0062,1),rm,[0,y-L/2+.004,0],{ol:0});for(const yy of [-.25,.2])M(a.el,G3.hring(lerp(r1,r0,.5+yy)+.0035,.005,1),m,[0,y+L*yy,0],{ol:0});}};
SP.greave=function(R,m,km,o){o=o||{};const B=R.B,L=o.len||.28;for(const l of R.legs){const g=G3.lathe([[.0555*B,-L/2-.04],[.058*B,-L/2],[.066*B,-L*.1],[.0735*B,L*.25],[.072*B,L*.44],[.079*B,L*.5],[.071*B,L*.49]],22),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),an=Math.atan2(x,z);p.setZ(i,z+.012*Math.exp(-Math.pow(an/.3,2))+(z<0?-.010*Math.exp(-Math.pow((p.getY(i)-L*.12)/(L*.3),2)):0));}g.computeVertexNormals();M(l.knee,g,m,[0,-.2,.003]);
    M(l.knee,G3.hring(.078*B,.0065,1.05),km||m,[0,-.2+L*.49,.004],{ol:0});M(l.knee,G3.hring(.0575*B,.006,1.05),km||m,[0,-.2-L/2-.03,.004],{ol:0});
    if(km){const c=M(l.knee,G3.dome(.070*B,.46,.95,.9),km,[0,-.002,.016],{r:[1.42,0,0],ol:.010});M(c,G3.hring(.069*B,.006,.9),km,[0,.008,0],{ol:0});for(const s of [-1,1])M(l.knee,G3.ell(.012,.034,.030,10,8),km,[s*.072*B,0,.002],{ol:.006});}}};
SP.belt=function(R,m,bm,o){o=o||{};const y=o.y==null?.05:o.y,r=tR(y,R.B)+(o.off||.012),zs=(tR(y,R.B)*TZ+(o.off||.012))/r,h=(o.t||.026)*1.25;const g=G3.lathe([[r-.004,-h],[r+.010,-h*.9],[r+.013,0],[r+.010,h*.9],[r-.004,h]],36);g.scale(1,1,zs);M(R.torso,g,m,[0,y,0]);
  for(const s of [-1,1])M(R.torso,G3.hring(r+.010,.0038,zs),bm&&o.t?m:m,[0,y+s*h*.82,0],{ol:0});
  if(bm){const z=tZ(y,0,R.B,(o.off||.012)+.022);if(o.buckle)M(R.torso,o.buckle,bm,[0,y,z]);else{M(R.torso,G3.shape(s=>{const a=.044,b=h+.012;s.moveTo(-a,-b);s.lineTo(a,-b);s.lineTo(a,b);s.lineTo(-a,b);s.lineTo(-a,-b);const q=new THREE.Path();q.moveTo(-a*.55,-b*.55);q.lineTo(-a*.55,b*.55);q.lineTo(a*.55,b*.55);q.lineTo(a*.55,-b*.55);q.lineTo(-a*.55,-b*.55);s.holes.push(q);},.010,.004),bm,[0,y,z]);M(R.torso,G3.rb(.05,.010,.012,.004),bm,[.008,y,z+.008],{ol:0});}
    for(const a of [-1.1,-.75,.75,1.1])M(R.torso,G3.ell(.008,.008,.006,6,5),bm,[Math.sin(a)*(r+.013),y,Math.cos(a)*(r+.013)*zs],{ol:0});}};

/* ---------- dove si applicano le ombre ---------- */
const _bhSco=buildHero;buildHero=function(cls){const R=_bhSco(cls);if(!R.bm)sculptOk(R.root);return R;};
const STONE=new Set(['gargoyle','gargoyleLord','golem']),stone=(k,f)=>{const o=MT_OFF;MT_OFF=STONE.has(k);try{return f();}finally{MT_OFF=o;}};
const _otS=optTemplate;optTemplate=function(t){const had=OPT.tpl.has(t),T=stone(t,()=>_otS(t));if(!had&&T)sculptOk(T.root,{cell:.03});return T;};
{const f0=partsFresh;partsFresh=function(type){const p=stone(type,()=>f0(type));if(!OPT.tpl.get(type))sculptOk(p.root,{cell:.03,key:'n'+type});return p;};}
const _bpS=bossParts;bossParts=function(d){const p=stone(d.arch,()=>_bpS(d));if(!p.sculpt)sculptOk(p.root,{cell:.045});return p;};
const _gbS=gearBuild;gearBuild=function(R,cls,gear){const r=_gbS(R,cls,gear);if(!R.bm)for(const g of R.gearObjs||[]){g.traverse(q=>{if(q.isMesh)mtTag(q.material);});sculptOk(g,{cell:.02});}return r;};
const _bwS=buildWeapon2;buildWeapon2=function(type,v,rarity,effect,hero){const W=_bwS.apply(this,arguments);W.g.traverse(q=>{if(q.isMesh&&q.material!==OUT)mtTag(q.material);});sculptOk(W.g,{cell:.018,key:'w'+[type,v,rarity,effect,hero,typeof G3Q==='number'?G3Q:1].join()});return W;};
OPT.tpl.clear();if(typeof FPOOL!=='undefined'){FPOOL.m.clear();}
if(hero&&G.cls)setHero(G.cls);
