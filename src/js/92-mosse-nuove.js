/* =========================================================
   MOSSE SPECIALI RIFATTE
   Le forme degli effetti sono modellate in Blender (modelli/mosse/<gruppo>.py, attrezzi in fx_lib.py) e stanno in
   eroi/fx_<gruppo>-N.bin: si scaricano solo quando servono. Ogni punto porta "calore" (quanto brucia) e fuv (verso della fiamma):
   il materiale qui sotto ci fa scorrere un rumore sopra e lo colora con una rampa di tre colori, così le fiamme si muovono,
   si sfrangiano ai bordi e si consumano quando l'effetto finisce.
   Due gruppi di forme: fuoco (Mago, meteore, esplosioni, fenice: modelli/mosse/fuoco.py) ed eroi (tutto il resto: modelli/mosse/eroi.py).
   Ogni classe colora le stesse forme con la sua tavolozza (MS_PAL) e ha il suo sigillo di lancio (MS_SIG).
   Finché i file non sono arrivati si vedono gli effetti di prima: le regole delle mosse (danni, tempi, aree) non cambiano mai.
   fxMossa(tipo, x, y, a, b, classe) è l'unico ingresso: chi guarda una scalata (spettatore) la riceve e la rifà uguale.
   ========================================================= */
const MS={geo:new Map(),corso:new Map(),pronti:new Set(),no:new Set(),ver:1};
const MS_PAL={fuoco:[0x5a0800,0xff5a10,0xfff1c4]};  // scuro, medio, caldo
function msCarica(g){if(!g||MS.pronti.has(g)||MS.no.has(g))return Promise.resolve(MS.pronti.has(g));let p=MS.corso.get(g);if(p)return p;
  p=scarica('eroi/fx_'+g+'-'+MS.ver+'.bin').then(j=>{for(const k in j.r)MS.geo.set(k,msForma(j.r[k].m,k));MS.pronti.add(g);return true;})
    .catch(e=>{MS.no.add(g);setTimeout(()=>MS.no.delete(g),8000);console.warn('effetti non scaricati',g,e&&e.message);return false;}).finally(()=>MS.corso.delete(g));
  MS.corso.set(g,p);return p;}
const msOk=g=>MS.pronti.has(g)||(msCarica(g),false);
// pezzo: n, triangoli*3, scala, punti int16, fuv uint8 x2, calore uint8, indici uint16 (vedi modelli/mosse/cuoci.py)
function msForma(u,nome){const D=new DataView(u.buffer,u.byteOffset,u.byteLength),n=D.getUint32(0,true),ni=D.getUint32(4,true),s=D.getFloat32(8,true);let o=12;
  const q=new Int16Array(u.buffer,u.byteOffset+o,n*3);o+=n*6;const uv=u.slice(o,o+n*2);o+=n*2;const c=u.slice(o,o+n);o+=n;if(o%2)o++;
  const idx=new Uint16Array(u.buffer.slice(u.byteOffset+o,u.byteOffset+o+ni*2)),pos=new Float32Array(n*3);for(let i=0;i<n*3;i++)pos[i]=q[i]/32767*s;
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('fuv',new THREE.BufferAttribute(uv,2,true));
  g.setAttribute('calore',new THREE.BufferAttribute(c,1,true));g.setIndex(new THREE.BufferAttribute(idx,1));if(/roccia|scheggia/.test(nome))g.computeVertexNormals();
  g.computeBoundingSphere();g.userData.keep=true;return g;}

/* ---------- materiali ---------- */
// rumore che si ripete senza cuciture: R e G sono due rumori diversi
const MS_RUMORE=(()=>{const N=128,d=new Uint8Array(N*N*4);
  const lay=(seed,sz)=>{const g=new Float32Array(sz*sz);let s=seed;for(let i=0;i<g.length;i++){s=(s*16807)%2147483647;g[i]=s/2147483647;}return g;};
  for(const [ch,seed] of [[0,7],[1,131]]){const ott=[[4,.5],[8,.27],[16,.15],[32,.08]].map(([sz,w])=>({sz,w,g:lay(seed*sz+1,sz)}));
    for(let y=0;y<N;y++)for(let x=0;x<N;x++){let v=0;for(const O of ott){const fx=x/N*O.sz,fy=y/N*O.sz,x0=Math.floor(fx),y0=Math.floor(fy),tx=fx-x0,ty=fy-y0,sx=tx*tx*(3-2*tx),sy=ty*ty*(3-2*ty),
        G_=(a,b)=>O.g[((b%O.sz)+O.sz)%O.sz*O.sz+((a%O.sz)+O.sz)%O.sz];v+=O.w*((G_(x0,y0)*(1-sx)+G_(x0+1,y0)*sx)*(1-sy)+(G_(x0,y0+1)*(1-sx)+G_(x0+1,y0+1)*sx)*sy);}
      d[(y*N+x)*4+ch]=Math.max(0,Math.min(255,Math.round((v-0.5)*1.9*255+128)));}}
  for(let i=0;i<N*N;i++)d[i*4+3]=255;
  const t=new THREE.DataTexture(d,N,N,THREE.RGBAFormat);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=t.minFilter=THREE.LinearFilter;t.needsUpdate=true;return t;})();
const MS_VS='attribute vec2 fuv;attribute float calore;varying vec2 vU;varying float vC;void main(){vU=fuv;vC=calore;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}';
const MS_FS='uniform sampler2D uN;uniform float uT,uA,uDis,uInt,uCal;uniform vec2 uVel,uRip;uniform vec3 uC0,uC1,uC2;varying vec2 vU;varying float vC;'+
  'void main(){vec2 p=vU*uRip;float n=texture2D(uN,p+uVel*uT).r;float m=texture2D(uN,p*vec2(.7,1.6)-uVel*uT*.63+.37).g;'+
  'float f=vC*uCal*(.4+1.25*n*m*1.8)-uDis*(1.2-.7*n);if(f<.03)discard;f=min(f,1.3);'+
  'vec3 c=f<.5?mix(uC0,uC1,f*2.):mix(uC1,uC2,min(1.,(f-.5)*1.7));gl_FragColor=vec4(c*uInt,smoothstep(.03,.3,f)*uA);}';
function msFuoco(pal,o){o=o||{};pal=pal||MS_PAL.fuoco;const C=h=>new THREE.Color(h);
  return new THREE.ShaderMaterial({vertexShader:MS_VS,fragmentShader:MS_FS,transparent:true,depthWrite:false,blending:o.normale?THREE.NormalBlending:THREE.AdditiveBlending,side:THREE.DoubleSide,
    uniforms:{uN:{value:MS_RUMORE},uT:{value:rand(0,9)},uA:{value:(o.a==null?1:o.a)*(G.pvp?PV.mode==='2v2'?.72:.86:1)},uDis:{value:o.dis||0},uInt:{value:(o.int||1)*(G.pvp?PV.mode==='2v2'?.48:.55:1)},uCal:{value:o.cal||1},
      uVel:{value:new THREE.Vector2(...(o.vel||[-1.7,.15]))},uRip:{value:new THREE.Vector2(...(o.rip||[2,1]))},uC0:{value:C(pal[0])},uC1:{value:C(pal[1])},uC2:{value:C(pal[2])}}});}
const MS_RVS='attribute float calore;varying float vC;varying vec3 vN;void main(){vC=calore;vN=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}';
const MS_RFS='uniform vec3 uR,uL;uniform float uT,uA,uK;varying float vC;varying vec3 vN;void main(){float l=.3+.7*max(dot(vN,normalize(vec3(.35,.8,.55))),0.);'+
  'float g=vC*(.7+.4*sin(uT*8.+vC*14.))*uK;gl_FragColor=vec4(uR*l+uL*g*1.7,uA);}';
function msRoccia(lava){return new THREE.ShaderMaterial({vertexShader:MS_RVS,fragmentShader:MS_RFS,transparent:true,
  uniforms:{uT:{value:rand(0,9)},uA:{value:1},uK:{value:1},uR:{value:new THREE.Color(0x2a1d18)},uL:{value:new THREE.Color(lava||0xff6a18)}}});}
function msMesh(nome,mat){const g=MS.geo.get(nome);if(!g)return null;const m=new THREE.Mesh(g,mat);m.renderOrder=3;return m;}
const msU=(m,k,v)=>{if(m&&m.material&&m.material.uniforms)m.material.uniforms[k].value=v;};
// effetto che vive dur secondi; alla fine butta via i suoi materiali
let MSZ=0;   // sposta indietro gli effetti: chi li lancia deve restare visibile
function msVivi(o,dur,fn){if(MSZ&&o.position)o.position.z+=MSZ;const mats=[];o.traverse(c=>{if(c.material)mats.push(c.material);});
  return fxAdd(o,dur,(o,k,dt)=>{dt=dt||0;for(const m of mats)if(m.uniforms)m.uniforms.uT.value+=dt;fn(o,k,dt);if(k>=1)for(const m of mats)m.dispose();});}
const msGruppo=(x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z||0);return g;};

/* ---------- pezzi riusabili ---------- */
function msFiamma(x,y,s,dur,pal){const m=msMesh('fiammella',msFuoco(pal,{rip:[1.4,1.2],vel:[-2.4,.2]}));if(!m)return;m.position.set(x,y,rand(-.25,.35));m.rotation.y=rand(0,TAU);const h=rand(.8,1.15);
  msVivi(m,dur,(m,k)=>{const a=Math.min(1,k*6),fl=1+Math.sin(G.time*23+x*7)*0.08;m.scale.set(s*(.6+.4*a)*fl,s*h*easeOutBack(a)*(1-k*.35),s*(.6+.4*a));msU(m,'uDis',Math.max(0,k-.55)/.45*1.1);});}
function msSigillo(x,y,dur,r,pal,giro,nome){const m=msMesh(nome||'sigillo',msFuoco(pal,{rip:[1,3],vel:[.25,-.6],int:1.1}));if(!m)return;m.position.set(x,y+0.04,0);m.rotation.y=rand(0,TAU);giro=giro||1;
  msVivi(m,dur,(m,k,dt)=>{const a=easeOutBack(Math.min(1,k*5));m.scale.set(r*a,1,r*a*0.8);m.rotation.y+=dt*1.6*giro;
    msU(m,'uA',(k<.85?1:(1-k)/.15)*(0.85+0.15*Math.sin(G.time*14)));msU(m,'uDis',k>.7?(k-.7)/.3*.8:0);});}
function msSchegge(x,y,n,s){for(let i=0;i<n;i++){const m=msMesh('scheggia'+(i%3),msRoccia());if(!m)return;m.position.set(x+rand(-.3,.3),y+rand(.1,.5),rand(-.6,.6));m.scale.setScalar(s*rand(.8,1.4));
    const v={x:rand(-6,6)*s,y:rand(6,12),r:rand(-14,14)};msVivi(m,rand(.8,1.1),(m,k,dt)=>{v.y-=26*dt;m.position.x+=v.x*dt;m.position.y+=v.y*dt;if(m.position.y<.08){m.position.y=.08;v.y=Math.abs(v.y)*.3;v.x*=.6;v.r*=.5;}
      m.rotation.x+=v.r*dt;m.rotation.z+=v.r*.7*dt;msU(m,'uA',k<.75?1:(1-k)/.25);msU(m,'uK',1-k*.6);});}}

/* ---------- gli effetti ---------- */
// scoppio di fuoco: palla che si apre a petali, corona di lingue a terra, onda, fiammelle che restano
function msScoppio(x,y,s,pal,grande){const g=msGruppo(x,y,0.2),a=msMesh('scoppio',msFuoco(pal,{rip:[1.6,2],vel:[-2.3,.3],cal:1.15}));if(!a)return;g.add(a);a.rotation.y=rand(0,TAU);
  const terra=y<2.4,c=terra?msMesh('corona',msFuoco(pal,{rip:[1.3,2.5],vel:[-2.6,.2]})):null,w=terra?msMesh('onda',msFuoco(pal,{rip:[1,4],vel:[-1.2,.1],int:1.2})):null;
  if(c){c.position.y=-y+0.05;g.add(c);}if(w){w.position.y=-y+0.04;g.add(w);}
  const dur=grande?1:0.8,S=s*(grande?1.25:1);
  msVivi(g,dur,(g,k,dt)=>{const e=easeOutQuart(Math.min(1,k*2.4));a.scale.setScalar(S*(.25+1.05*e));a.rotation.y+=dt*1.5;msU(a,'uDis',Math.max(0,(k-.18)/.82)*1.25);
    if(c){const ec=easeOutBack(Math.min(1,k*3));c.scale.set(S*(.45+.85*ec),S*(.15+1.25*ec)*(grande?1.4:1),S*(.45+.85*ec)*.75);msU(c,'uDis',Math.max(0,(k-.25)/.75)*1.2);}
    if(w){w.scale.set(S*(.5+2.9*easeOutQuart(k)),1,S*(.5+2.9*easeOutQuart(k))*.75);msU(w,'uA',(1-k)*(1-k));}});
  if(terra)for(let i=0;i<(grande?5:3);i++)msFiamma(x+rand(-1.3,1.3)*s,0.02,s*rand(.55,.85),rand(.9,1.5),pal);
  burst(x,y,0xffd27a,grande?26:16,grande?10:8,3,0.3);burst(x,y,0xff5a10,grande?20:12,6,2,0.4);G.camPunch=Math.max(G.camPunch||0,grande?0.5:0.3);}
// meteora che piomba dall'alto in diagonale (solo aspetto: il danno lo decide chi la chiama)
function msCaduta(x,dur,s,pal){const f=Math.random()<.5?-1:1,x0=x-f*5.5,y0=CEIL+1,g=msGruppo(x0,y0,0.1),r=msMesh('meteora_roccia',msRoccia()),fi=msMesh('cometa_fiamma',msFuoco(pal,{vel:[-2.6,.2]})),cu=msMesh('cometa_cuore',msFuoco(pal,{vel:[-3,.2],int:1.2}));
  if(!r||!fi)return false;const ang=Math.atan2(-(y0-.4),x-x0);for(const q of [fi,cu]){q.rotation.z=ang;q.scale.setScalar(.85*s);g.add(q);}r.scale.setScalar(.8*s);g.add(r);let fatto=false;
  msVivi(g,dur,(g,k,dt)=>{g.position.set(lerp(x0,x,k),lerp(y0,.4,k),0.1);r.rotation.x+=dt*7;r.rotation.y+=dt*5;if(Math.random()<.6)burst(g.position.x,g.position.y,0xff7a2e,1,1,1,-0.3);
    if(k>=1&&!fatto){fatto=true;g.visible=false;msImpatto(x,s,pal);}});return true;}
function msImpatto(x,s,pal){msScoppio(x,.55,s*1.05,pal,true);msSchegge(x,.4,7,s);shake(0.2);}
// cerchio di lancio: sigillo, corona che sale, colonna di fuoco per le mosse più forti
function msLancioFx(x,y,n,pal,sig){const r=[1.9,2.6,3.6][n-1]||2;msSigillo(x,y,n===3?1.3:0.95,r,pal,1,sig);if(n===3)msSigillo(x,y,1.3,r*.62,pal,-1.6,sig);
  const g=msGruppo(x,y,0),c=msMesh('corona',msFuoco(pal,{rip:[1.3,2.5],vel:[-2.8,.2]}));if(!c)return;g.add(c);
  const col=n>1?msMesh('cometa_fiamma',msFuoco(pal,{rip:[2,1],vel:[-3,.25],cal:1.1})):null;if(col){col.rotation.z=-Math.PI/2;col.position.y=-0.3;g.add(col);}
  const dur=n===3?0.9:0.65;
  msVivi(g,dur,(g,k)=>{const e=easeOutBack(Math.min(1,k*3.2));c.scale.set(.7+.5*n*.4*e,(.4+.9*e)*(.8+.25*n),(.7+.5*n*.4*e)*.75);msU(c,'uDis',Math.max(0,(k-.3)/.7)*1.2);
    if(col){const w=(n===3?1.5:1.05)*(k<.15?k/.15:1);col.scale.set((n===3?1.9:1.3)*easeOutQuart(Math.min(1,k*2)),w,w);msU(col,'uDis',Math.max(0,(k-.35)/.65)*1.2);}});
  if(n===3){const w=msMesh('onda',msFuoco(pal,{rip:[1,4],vel:[-1.2,.1],int:1.2}));if(w){w.position.set(x,y+.05,0);msVivi(w,.7,(w,k)=>{w.scale.set(1+7*easeOutQuart(k),1,(1+7*easeOutQuart(k))*.75);msU(w,'uA',(1-k)*(1-k));});}}}
// la fenice: avvolge l'eroe mentre scatta, lascia fiamme a terra, alla fine si impenna e si dissolve in uno scoppio
function msFenice(x,y,f,s,pal){const g=msGruppo(x,y+1,0.05),b=msMesh('fenice_corpo',msFuoco(pal,{rip:[1.6,1.2],vel:[-2.2,.3],cal:1.35,int:1.15})),c=msMesh('fenice_coda',msFuoco(pal,{rip:[2,1],vel:[-2.4,.1]})),
    a1=msMesh('fenice_ala',msFuoco(pal,{rip:[1.3,1.2],vel:[-2,.2],cal:1.25})),a2=msMesh('fenice_ala',msFuoco(pal,{rip:[1.6,1.4],vel:[-2,.2],int:.55,cal:.9}));
  if(!b||!c||!a1)return false;const k0=new THREE.Group();k0.scale.set(f*s,s,s);g.add(k0);
  b.position.set(-.1,0,0);c.position.set(-.1,0,0);a1.position.set(.05,.25,.35);a2.position.set(.12,.25,-.4);for(const q of [a2,c,b,a1])k0.add(q);
  const L=G.bounds.left+0.5,R=rightBound(P)-0.5;let px=x,trail=0,boom=false;
  msVivi(g,1.1,(g,k,dt)=>{const t=k*1.1,fly=Math.min(t,.6);px=clamp(x+f*22*fly,L,R);
    const su=t>.6?(t-.6)*4.5:0,sc=t<.1?.55+.45*easeOutBack(t/.1):t>.6?1+(t-.6)*.9:1;g.position.set(px,y+1+su,0.05);k0.scale.set(f*s*sc,s*sc,s*sc);k0.rotation.z=t>.6?(t-.6)*1.2:Math.sin(t*9)*.05;
    const fl=Math.sin(t*16);a1.rotation.z=fl*.34-.1;a2.rotation.z=Math.sin(t*16-.6)*.3;c.rotation.z=Math.sin(t*11)*.08;
    const d=t<.1?1-t/.1:t>.62?(t-.62)/.48*1.25:0;for(const q of [b,c,a1,a2])msU(q,'uDis',d);
    if(t<.6&&y<2.6){trail-=dt;if(trail<=0){trail=.055;msFiamma(px-f*.5,.02,s*rand(.5,.75),rand(.7,1),pal);burst(px-f*.8,y+1,0xffb347,3,2,1,-0.2);}}
    if(t>.6&&!boom){boom=true;msScoppio(px+f*.4,y+1.3,s*1.1,pal,true);}});return true;}
// cometa infernale: il proiettile (nucleo, cuore, guscio a lingue, tre spire)
function msCometa(pal,sz){const g=new THREE.Group(),n=msMesh('cometa_nucleo',msFuoco(pal,{rip:[2,2],vel:[-1,.6],cal:1.3,int:1.2})),cu=msMesh('cometa_cuore',msFuoco(pal,{rip:[2.4,1],vel:[-3.2,.3],cal:1.05})),
    fi=msMesh('cometa_fiamma',msFuoco(pal,{rip:[2,1],vel:[-2.6,.2]})),sp=msMesh('cometa_spire',msFuoco(pal,{rip:[3,1],vel:[-3.5,0],int:1.1}));
  if(!n||!fi)return null;for(const q of [fi,cu,sp,n])if(q)g.add(q);g.scale.setScalar(sz);const mats=[];g.traverse(q=>{if(q.material)mats.push(q.material);});
  g.userData.anima=(dt,ang)=>{for(const m of mats)m.uniforms.uT.value+=dt;g.rotation.z=ang;n.rotation.x+=dt*9;if(sp)sp.rotation.x-=dt*6;const fl=1+Math.sin(G.time*31)*.05;n.scale.setScalar(fl);};
  g.userData.via=()=>{for(const m of mats)m.dispose();};return g;}
function msMeteoraProj(pal,sz){const g=new THREE.Group(),r=msMesh('meteora_roccia',msRoccia()),fi=msMesh('cometa_fiamma',msFuoco(pal,{vel:[-2.8,.2]})),cu=msMesh('cometa_cuore',msFuoco(pal,{vel:[-3.2,.2],int:1.2}));
  if(!r||!fi)return null;const sc=new THREE.Group();for(const q of [fi,cu])if(q){q.scale.setScalar(.8);sc.add(q);}g.add(sc);r.scale.setScalar(.75);g.add(r);g.scale.setScalar(sz);
  const mats=[];g.traverse(q=>{if(q.material)mats.push(q.material);});
  g.userData.anima=(dt,ang)=>{for(const m of mats)m.uniforms.uT.value+=dt;sc.rotation.z=ang;r.rotation.x+=dt*6;r.rotation.y+=dt*4;};g.userData.via=()=>{for(const m of mats)m.dispose();};return g;}

/* ---------- materiale solido (rocce, ghiaccio, rovi, ossa, lame): luce di lato, bordo acceso, parti calde che brillano ---------- */
const MS_SVS='attribute float calore;varying float vC;varying vec3 vN;varying vec3 vV;void main(){vC=calore;vN=normalize(normalMatrix*normal);vec4 mv=modelViewMatrix*vec4(position,1.0);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}';
const MS_SFS='uniform vec3 uC0,uC1,uC2;uniform float uT,uA,uRim,uGlow;varying float vC;varying vec3 vN;varying vec3 vV;void main(){vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n;'+
  'float l=.28+.72*max(dot(n,normalize(vec3(.35,.8,.55))),0.);float r=pow(1.-max(dot(n,vV),0.),2.);float g=smoothstep(.55,1.,vC)*(.75+.25*sin(uT*7.+vC*9.));'+
  'gl_FragColor=vec4(mix(uC0,uC1,l)+uC2*(r*uRim+g*uGlow),uA);}';
const MS_SOL={roccia:[0x2a221c,0x7a6656,0xff8a3a],ghiaccio:[0x2a6aa8,0xbfeaff,0xffffff],rovi:[0x0e2a0a,0x3f7a2c,0xb8ff7a],osso:[0x4a4030,0xe6dcc2,0x9affc0],acciaio:[0x2a3038,0xaab8c8,0xe8f6ff]};
function msSolido(k,o){o=o||{};const p=MS_SOL[k]||MS_SOL.roccia,C=h=>new THREE.Color(h);
  const m=new THREE.ShaderMaterial({vertexShader:MS_SVS,fragmentShader:MS_SFS,transparent:true,side:THREE.DoubleSide,
    uniforms:{uT:{value:rand(0,9)},uA:{value:1},uRim:{value:o.rim==null?(k==='ghiaccio'?1.1:.35):o.rim},uGlow:{value:o.glow==null?.8:o.glow},uC0:{value:C(p[0])},uC1:{value:C(p[1])},uC2:{value:C(p[2])}}});
  return m;}
// le forme solide hanno bisogno delle normali
const _msFormaN=msForma;msForma=function(u,nome){const g=_msFormaN(u,nome);if(/^(cristallo|corona_ghiaccio|ghiacciolo|spuntone_roccia|cerchio_rocce|rovi|lama|shuriken|nucleo_nero|iceberg)$/.test(nome))g.computeVertexNormals();return g;};
const mkF=(n,pal,o)=>msMesh(n,msFuoco(pal,o));
const mkS=(n,k,o)=>msMesh(n,msSolido(k,o));
// segue l'eroe (da chi guarda resta dove è partito)
// chi guarda: l'effetto segue l'amico che gioca
// MSR: mentre si rifà la mossa di un altro giocatore (98y-supreme.js) è lui quello da seguire
let MSR=null;
const msSegui=(x,y)=>{const R=MSR,g=()=>{if(R)return R.dead||!R.hero?[x,y]:[R.x,R.y];if(typeof SPEC!=='undefined'&&SPEC.on){const R=SPEC.R;return R&&!R.dead&&R.hero&&R.hero.root.visible?[R.x,R.y]:[x,y];}return P.dead?[x,y]:[P.x,P.y];};g.R=R;return g;};
const msFaccia=(f,seg)=>seg&&seg.R?seg.R.face||f||1:(typeof SPEC!=='undefined'&&SPEC.on)?((SPEC.R&&SPEC.R.face)||f||1):(P.face||f||1);
const msSpec=()=>typeof SPEC!=='undefined'&&SPEC.on;
function msOnda(x,y,r,pal,dur,vert,f){const w=mkF('onda',pal,{rip:[1,4],vel:[-1.2,.1],int:1.2});if(!w)return;w.position.set(x,y,0);if(vert){w.rotation.z=Math.PI/2;w.rotation.y=0;if(f<0)w.rotation.z=-Math.PI/2;}
  msVivi(w,dur||.6,(w,k)=>{const s=.4+r*easeOutQuart(k);w.scale.set(s,1,vert?s:s*.75);msU(w,'uA',(1-k)*(1-k));});}
function msCorona(x,y,s,pal,dur,alta){const c=mkF('corona',pal,{rip:[1.3,2.5],vel:[-2.6,.2]});if(!c)return;c.position.set(x,y+.04,0);c.rotation.y=rand(0,TAU);
  msVivi(c,dur||.6,(c,k)=>{const e=easeOutBack(Math.min(1,k*3));c.scale.set(s*(.45+.7*e),s*(.2+1.1*e)*(alta||1),s*(.45+.7*e)*.75);msU(c,'uDis',Math.max(0,(k-.3)/.7)*1.2);});}
function msBreve(nome,pal,x,y,s,dur,o,fn){const m=mkF(nome,pal,o);if(!m)return null;m.position.set(x,y,0);m.scale.setScalar(s);msVivi(m,dur,(m,k,dt)=>{fn&&fn(m,k,dt);msU(m,'uDis',Math.max(0,(k-.45)/.55)*1.2);});return m;}

/* ---------- tavolozze e sigilli per classe ---------- */
Object.assign(MS_PAL,{mago:MS_PAL.fuoco,cavaliere:[0x0a2450,0x5ab0ff,0xeaf6ff],berserker:[0x3a0004,0xff2a1a,0xffd2a8],lanciere:[0x003a3a,0x34e8d8,0xeafffc],assassino:[0x16042e,0x8f5cff,0xf2e2ff],
  criomante:[0x062a55,0x6ccfff,0xf4fdff],tempesta:[0x3a2600,0xffd83a,0xfffef0],druido:[0x0a2a08,0x5fe06a,0xf0ffe0],astromante:[0x1a0840,0xa070ff,0xfff0ff],negromante:[0x12062a,0x8a5aff,0xd8ffe8],
  paladino:[0x3a2400,0xffcc4a,0xfffbea],arciere:[0x1a2a06,0xb8e070,0xfdfff0],samurai:[0x2a0010,0xff3a5a,0xffecf0],monaco:[0x3a1a00,0xffa23a,0xfff6dc],ninja:[0x240004,0xff3838,0xffe6e6],
  fumo:[0x101014,0x55555f,0x9a9aa8],gelo:[0x062a55,0x6ccfff,0xf4fdff],tuono:[0x3a2600,0xffd83a,0xfffef0],vita:[0x0a2a08,0x5fe06a,0xf0ffe0],ciano:[0x003a3a,0x34e8d8,0xeafffc],sangue:[0x3a0004,0xff2a1a,0xffd2a8]});
const MS_SIG={mago:'sigillo',cavaliere:'sig_scudo',berserker:'sig_sangue',lanciere:'sig_lancia',assassino:'sig_ombra',criomante:'sig_gelo',tempesta:'sig_tuono',druido:'sig_natura',
  astromante:'sig_stelle',negromante:'sig_ossa',paladino:'sig_sole',arciere:'sig_bersaglio',samurai:'sig_enso',monaco:'sig_enso',ninja:'sig_enso'};
const msPalDi=c=>{if(!c)return MS_PAL.fuoco;return MS_PAL[c.id]||MS_PAL[c.base]||MS_PAL.cavaliere;};
const msSigDi=c=>c&&(MS_SIG[c.id]||MS_SIG[c.base])||'sigillo';
const msTutto=()=>{const a=msOk('fuoco'),b=msOk('eroi');return a&&b;};

/* ---------- effetti degli eroi ---------- */
const MSF={
  // --- comuni ---
  scoppio:(x,y,a,b,pal)=>{msScoppio(x,y,b||1,pal,a>1);return true;},
  impatto:(x,y,a,b,pal)=>{msImpatto(x,b||1,pal);return true;},
  sigillo:(x,y,a,b,pal,pc)=>{msSigillo(x,y,a||1,b||1.4,pal,1,pc&&MS_SIG[pc]||'sigillo');return true;},
  caduta:(x,y,a,b,pal)=>msCaduta(x,a||0.45,b||1,pal),
  fenice:(x,y,a,b,pal)=>msFenice(x,y,a||1,b||1,pal),
  lancio:(x,y,a,b,pal,pc)=>{msLancioFx(x,y,a||1,pal,MS_SIG[pc]||'sigillo');return true;},
  fiamme:(x,y,a,b,pal)=>{msFiamma(x,y,b||.8,a||1,pal);return true;},
  // --- cavaliere ---
  cupola:(x,y,dur,f,pal)=>{const g=msGruppo(x,y+1.05,0),c=mkF('cupola',pal,{rip:[2,2],vel:[.3,-.4],int:.9,cal:1.1}),s=mkF('scudo',pal,{rip:[1.5,2],vel:[0,-.8],cal:1.2});if(!c||!s)return false;
    g.add(c);g.add(s);const seg=msSegui(x,y);
    msVivi(g,dur,(g,k,dt)=>{const [px,py]=seg(),t=k*dur,a=easeOutBack(Math.min(1,t/.18));g.position.set(px,py+1.05,0);c.scale.setScalar(1.5*a*(1+.03*Math.sin(t*14)));c.rotation.y+=dt*.8;
      const ff=msFaccia(f,seg);s.position.set(ff*.95,0,.1);s.rotation.y=-ff*Math.PI/2+ff*.35;s.scale.setScalar(1.1*a);
      const fine=t>dur-.2?(t-(dur-.2))/.2:0;msU(c,'uA',.75*(1-fine));msU(s,'uDis',fine*1.2);if(fine>0)c.scale.multiplyScalar(1+fine*.4);});return true;},
  ariete:(x,y,f,dur,pal)=>{const g=msGruppo(x,y+1,0.1),s=mkF('scudo',pal,{rip:[1.5,2],vel:[0,-1],cal:1.3,int:1.1}),v=mkF('fendente',pal,{rip:[2,1],vel:[-3,0]});if(!s)return false;g.add(s);if(v){g.add(v);v.rotation.z=f>0?0:Math.PI;}
    const seg=msSegui(x,y);s.rotation.y=-f*Math.PI/2+f*.25;let fatto=false;
    msVivi(g,dur+.3,(g,k,dt)=>{const t=k*(dur+.3),[px,py]=seg();if(t<dur)g.position.set(px,py+1,0.1);s.position.x=f*1.05;s.scale.setScalar(1.35*easeOutBack(Math.min(1,t/.1)));
      if(v){v.position.x=-f*.3;v.scale.set(1.6,1,.55);msU(v,'uA',t<dur?.8:0);}
      if(t>=dur&&!fatto){fatto=true;msOnda(g.position.x+f*1.2,py+1,2.4,pal,.45,true,f);}msU(s,'uDis',t>dur?(t-dur)/.3*1.2:0);
      if(t<dur&&Math.random()<.8)burst(g.position.x-f*.6,py+rand(.3,1.8),pal[1],1,1,0,0);});return true;},
  bastione:(x,y,a,b,pal)=>{const s=mkF('scudo',pal,{rip:[1.5,2],vel:[0,-1],cal:1.3,int:1.15});if(!s)return false;s.position.set(x,y+7,-.2);let colpito=false;
    msVivi(s,1.25,(s,k)=>{const t=k*1.25,cad=Math.min(1,t/.2);s.position.y=y+lerp(7,1.6,cad*cad);s.scale.setScalar(2.6);
      if(cad>=1&&!colpito){colpito=true;msOnda(x,y+.05,5.5,pal,.6);msCorona(x,y,2.1,pal,.7,1.2);const r=mkS('cerchio_rocce','roccia');if(r){r.position.set(x,y-.6,0);msVivi(r,1,(r,k)=>{const e=easeOutBack(Math.min(1,k*4));r.position.y=y-.9+e*.9-(k>.7?(k-.7)/.3*1.1:0);r.scale.set(2.2,1.3,1.6);msU(r,'uA',k>.8?(1-k)/.2:1);});}}
      msU(s,'uDis',t>.85?(t-.85)/.4*1.2:0);});return true;},
  // --- berserker ---
  furia:(x,y,dur,b,pal)=>{const seg=msSegui(x,y),g=msGruppo(x,y,0),c=mkF('corona',pal,{rip:[1.3,2.5],vel:[-3,.2],cal:.9});if(!c)return false;g.add(c);let tf=0;
    msOnda(x,y+1.1,3,pal,.5,true,1);
    msVivi(g,dur,(g,k,dt)=>{const [px,py]=seg(),t=k*dur;g.position.set(px,py,0);const e=easeOutBack(Math.min(1,t/.25));c.scale.set(.75*e,(.55+.12*Math.sin(t*19))*e,.6*e);c.rotation.y+=dt*2;
      msU(c,'uDis',t>dur-.3?(t-(dur-.3))/.3*1.2:.15);tf-=dt;if(tf<=0){tf=.11;msFiamma(px+rand(-.45,.45),py+rand(.1,1.3),rand(.25,.4),.45,pal);}});return true;},
  turbine:(x,y,dur,f,pal)=>{const seg=msSegui(x,y),g=msGruppo(x,y,0),v=mkF('vortice',pal,{rip:[2,1.5],vel:[-2.5,1.2],cal:.95});if(!v)return false;g.add(v);const L=[];
    for(let i=0;i<3;i++){const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.2});if(s){s.rotation.x=Math.PI/2;s.position.y=.5+i*.45;const h=new THREE.Group();h.add(s);g.add(h);L.push(h);}}
    msVivi(g,dur+.2,(g,k,dt)=>{const t=k*(dur+.2),[px,py]=seg();g.position.set(px,py,0);const e=easeOutBack(Math.min(1,t/.15));v.scale.set(1.05*e,.85*e,.8*e);v.rotation.y-=dt*14;
      L.forEach((h,i)=>{h.rotation.y+=dt*(16+i*3);h.scale.setScalar(1.35*e);});const fine=t>dur?(t-dur)/.2:0;msU(v,'uDis',fine*1.2);for(const h of L)msU(h.children[0],'uDis',fine*1.2);});return true;},
  slam:(x,y,i,b,pal)=>{const r=mkS('cerchio_rocce','roccia');if(!r)return false;const S=1+.45*i;r.position.set(x,y,0);
    msVivi(r,.9,(r,k)=>{const e=easeOutBack(Math.min(1,k*5));r.position.y=y-.75+.75*e-(k>.65?(k-.65)/.35*.9:0);r.scale.set(S*1.3,S*(.7+.25*i),S);msU(r,'uA',k>.8?(1-k)/.2:1);});
    msOnda(x,y+.05,2.6+1.3*i,pal,.55);msCorona(x,y,.9+.35*i,pal,.5);
    for(const sd of [-1,1])for(let q=1;q<=2+i;q++){const sp=mkS('spuntone_roccia','roccia');if(!sp)break;const xx=x+sd*q*.95,h=(.55+.25*i)*rand(.8,1.2),d=q*.05;sp.position.set(xx,y,rand(-.4,.4));sp.rotation.set(rand(-.2,.2),rand(0,TAU),sd*-.25);
      msVivi(sp,.75+d,(sp,k)=>{const t=k*(.75+d),u=clamp((t-d)/.1,0,1);sp.scale.set(1,Math.max(.01,h*easeOutBack(u)*(t>.5+d?1-(t-.5-d)/.25:1)),1);});}
    return true;},
  // --- lanciere e monaco: il drago ---
  drago_su:(x,y,f,b,pal)=>{const g=msGruppo(x,y,0),c=mkF('drago_corpo',pal,{rip:[3,1],vel:[-2.4,.2],cal:1.1}),t=mkF('drago_testa',pal,{rip:[2,1.5],vel:[-2,.3],cal:1.2});if(!c||!t)return false;
    const h=new THREE.Group();h.add(c);h.add(t);g.add(h);h.rotation.z=Math.PI/2;h.scale.set(1,f,1);const seg=msSegui(x,y);
    msVivi(g,.75,(g,k,dt)=>{const [px,py]=seg();g.position.set(px,py+.3,0);g.rotation.y+=dt*7;const e=easeOutBack(Math.min(1,k*3));h.scale.set(e*.85,e*.85*f,e*.85);msU(c,'uDis',k>.45?(k-.45)/.55*1.2:0);msU(t,'uDis',k>.5?(k-.5)/.5*1.2:0);});
    return true;},
  drago_giu:(x,y,f,b,pal)=>{const t=mkF('drago_testa',pal,{rip:[2,1.5],vel:[-2,.3],cal:1.3,int:1.15});if(!t)return false;t.rotation.z=-Math.PI/2;t.position.set(x,y+5,.1);t.scale.set(1.5,1.5*f,1.5);
    msVivi(t,.55,(t,k)=>{const d=Math.min(1,k/.25);t.position.y=y+lerp(5,1.6,d*d);msU(t,'uDis',k>.3?(k-.3)/.7*1.25:0);});
    msOnda(x,y+.05,5,pal,.6);msCorona(x,y,1.8,pal,.65,1.3);msScoppio(x,y+.6,.9,pal,false);
    const r=mkS('cerchio_rocce','roccia');if(r){r.position.set(x,y,0);msVivi(r,.9,(r,k)=>{const e=easeOutBack(Math.min(1,k*5));r.position.y=y-.7+.7*e-(k>.65?(k-.65)/.35*.8:0);r.scale.set(1.8,1.1,1.4);msU(r,'uA',k>.8?(1-k)/.2:1);});}
    return true;},
  // --- assassino: dalla posizione di partenza (x,y) a quella d'arrivo (a,b) ---
  ombra:(x,y,a,b,pal)=>{msCorona(x,y,.8,pal,.45,1.3);msBreve('nube',pal,x,y+1,.9,.5,{int:.7,cal:.8,rip:[1.5,1.5],vel:[.5,-1.5]});
    for(const r of [.7,-.7]){const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.3,int:1.2});if(!s)break;s.position.set(a,b+1.1,.3);s.rotation.z=r;msVivi(s,.35,(s,k)=>{s.scale.set(.6+.6*easeOutQuart(k),.6+.6*easeOutQuart(k),1);msU(s,'uDis',k*1.2);});}
    msSigillo(a,b,.6,1.3,pal,1,'sig_ombra');return true;},
  // --- criomante ---
  nova:(x,y,a,b,pal)=>{const c=mkS('corona_ghiaccio','ghiaccio');if(!c)return false;c.position.set(x,y,0);c.rotation.y=rand(0,TAU);
    msVivi(c,1.5,(c,k)=>{const t=k*1.5,e=easeOutBack(Math.min(1,t/.14));c.scale.set(2.1*e,2.2*e*(t>1.1?1-(t-1.1)/.4:1),1.6*e);msU(c,'uA',t>1.2?1-(t-1.2)/.3:1);});
    msOnda(x,y+.05,6,pal,.6);msBreve('scoppio',pal,x,y+1,1.4,.5,{cal:.8,vel:[-2,.3]},(m,k)=>m.scale.setScalar(.6+1.6*easeOutQuart(k)));return true;},
  bufera:(x,y,dur,f,pal)=>{const v=mkF('vortice',pal,{rip:[2,1.5],vel:[-1.5,.9],cal:.7,int:.8});if(!v)return false;v.position.set(x+f*5.5,y,-.6);
    msVivi(v,dur,(v,k,dt)=>{const e=Math.min(1,k*6);v.scale.set(2.6*e,1.9*e,1.8*e);v.rotation.y-=dt*4;msU(v,'uDis',k>.8?(k-.8)/.2*1.2:.2);});return true;},
  // --- druido ---
  rovi:(x,y,s,b,pal)=>{const r=mkS('rovi','rovi',{glow:1});if(!r)return false;r.position.set(x,y,0);r.rotation.y=rand(0,TAU);
    msVivi(r,.95,(r,k)=>{const t=k*.95,e=easeOutBack(Math.min(1,t/.14));r.scale.set(s*e,s*e*(t>.6?1-(t-.6)/.35:1),s*e);msU(r,'uA',t>.75?1-(t-.75)/.2:1);});
    for(let i=0;i<5;i++)msFoglia(x+rand(-.4,.4),y+rand(.2,1.4),pal,.8);return true;},
  linfa:(x,y,dur,b,pal)=>{const seg=msSegui(x,y),g=msGruppo(x,y,0),sg=mkF('sig_natura',pal,{rip:[1,3],vel:[.25,-.6]});if(!sg)return false;g.add(sg);sg.position.y=.04;const F=[];
    for(let i=0;i<8;i++){const l=mkF('foglia',pal,{rip:[1,1],vel:[-1,0],cal:1.2});if(l){g.add(l);F.push(l);}}
    
    msVivi(g,dur,(g,k,dt)=>{const [px,py]=seg(),t=k*dur;g.position.set(px,py,0);const e=easeOutBack(Math.min(1,t/.25)),fine=t>dur-.35?(t-(dur-.35))/.35:0;sg.scale.set(1.7*e,1,1.3*e);sg.rotation.y+=dt;msU(sg,'uA',.8*(1-fine));
      F.forEach((l,i)=>{const a=t*2.6+i/F.length*TAU,h=((t*.55+i/F.length)%1);l.position.set(Math.cos(a)*.95,.2+h*2.2,Math.sin(a)*.6);l.rotation.set(0,-a,Math.sin(t*5+i)*.6);l.scale.setScalar(1.3*e);msU(l,'uDis',fine*1.2+(h>.85?(h-.85)*6:0));});});return true;},
  orso:(x,y,f,b,pal)=>{const o=mkF('orso',pal,{rip:[2,2],vel:[-1.2,.6],cal:1.1});if(!o)return false;o.position.set(x-f*.4,y,-.5);
    msVivi(o,1.3,(o,k)=>{const t=k*1.3,e=easeOutBack(Math.min(1,t/.22)),rug=1+.06*Math.sin(t*30)*(t<.8?1:0);o.scale.set(1.75*e*rug*f,1.75*e*rug,1.75*e*rug);msU(o,'uDis',t>.75?(t-.75)/.55*1.2:0);});
    msOnda(x+f*1.2,y+1.6,3.2,pal,.55,true,f);msSigillo(x,y,1,2.2,pal,1,'sig_natura');return true;},
  // --- astromante ---
  buconero:(x,y,dur,b,pal)=>{const g=msGruppo(x,y+1.4,0),d=mkF('buco_nero',pal,{rip:[1,2],vel:[-.6,-1.2],cal:1.2,int:1.1}),n=MS.geo.get('nucleo_nero');if(!d)return false;d.rotation.x=-1.15;g.add(d);
    let nn=null;if(n){nn=new THREE.Mesh(n,new THREE.MeshBasicMaterial({color:0x000000,transparent:true}));nn.renderOrder=4;g.add(nn);}
    const d2=mkF('buco_nero',pal,{rip:[1,2],vel:[.6,-1.6],cal:.8,int:.8});if(d2){d2.rotation.x=-1.15;d2.rotation.z=.6;g.add(d2);}
    msVivi(g,dur,(g,k,dt)=>{const t=k*dur,e=easeOutBack(Math.min(1,t/.3)),fine=t>dur-.3?(t-(dur-.3))/.3:0,s=(1-fine*.8)*e;d.scale.setScalar(2.6*s);d.rotation.z-=dt*2.5;if(d2){d2.scale.setScalar(1.9*s);d2.rotation.z-=dt*4;}
      if(nn){nn.scale.setScalar(1.25*s);nn.material.opacity=1-fine;}if(Math.random()<.6){const a=rand(0,TAU),r=rand(2,3.5);burst(x+Math.cos(a)*r,y+1.4+Math.sin(a)*r*.5,pal[1],1,1,0,0);}
      if(k>=1&&nn)nn.material.dispose();});return true;},
  supernova:(x,y,a,b,pal)=>{const s=mkF('stella',pal,{rip:[1,1],vel:[0,-1],cal:1.4,int:1.3}),r=mkF('raggi',pal,{rip:[1,2],vel:[-2,0],cal:1.2});if(!s||!r)return false;s.position.set(x,y+1.2,.2);r.position.set(x,y+1.2,-.1);
    let boom=false;msVivi(s,.55,(s,k,dt)=>{s.scale.setScalar(lerp(2.2,.5,easeOutQuart(k)));s.rotation.y+=dt*9;});
    msVivi(r,1.1,(r,k,dt)=>{const t=k*1.1;r.rotation.y+=dt*.6;r.scale.setScalar(t<.5?lerp(3,1,t/.5):1+(t-.5)*14);msU(r,'uDis',t>.55?(t-.55)/.55*1.2:0);
      if(t>=.5&&!boom){boom=true;msScoppio(x,y+1.2,2.1,pal,true);msOnda(x,y+.05,9,pal,.8);msOnda(x,y+1.2,7,pal,.6,true,1);for(let i=0;i<6;i++)msStellaVola(x,y+1.2,i/6*TAU,pal);}});return true;},
  // --- negromante ---
  anima:(x,y,a,b,pal)=>{const m=mkF('anima',pal,{rip:[2,1],vel:[-2.6,.3],cal:1.2});if(!m)return false;m.scale.setScalar(.9);const hx=(x+a)/2,hy=Math.max(y,b)+1.6;
    msVivi(m,.55,(m,k)=>{const u=easeOutQuart(k),px=(1-u)*(1-u)*x+2*(1-u)*u*hx+u*u*a,py=(1-u)*(1-u)*y+2*(1-u)*u*hy+u*u*b,dx=2*(1-u)*(hx-x)+2*u*(a-hx),dy=2*(1-u)*(hy-y)+2*u*(b-hy);
      m.position.set(px,py,.3);m.rotation.z=Math.atan2(dy,dx);msU(m,'uDis',k>.8?(k-.8)/.2*1.2:0);if(k>=1)burst(a,b,pal[1],8,3,1,0.2);});return true;},
  miasma:(x,y,dur,b,pal)=>{const N=[];for(let i=0;i<3;i++){const n=mkF('nube',pal,{rip:[1.2,1.2],vel:[.25,-.5],cal:.75,int:.75});if(!n)return false;n.position.set(x+(i-1)*1.4,y+.3,-.3+i*.2);N.push(n);
      msVivi(n,dur,(n,k,dt)=>{const t=k*dur,e=Math.min(1,t/.4);n.scale.set(1.5*e,.9*e,1.1*e);n.rotation.y+=dt*.3*(i-1);msU(n,'uDis',t>dur-.5?(t-(dur-.5))/.5*1.2:.1);});}
    {let tt=0;const o=new THREE.Object3D();fxAdd(o,dur,(o,k,dt)=>{tt-=dt||0;if(tt<=0&&k<.85){tt=.55;msTeschio(x+rand(-2.4,2.4),y+.3,pal);}});}return true;},
  // --- paladino ---
  aurora:(x,y,a,b,pal)=>{const r=mkF('raggi',pal,{rip:[1,2],vel:[-2.5,0],cal:1.2});if(!r)return false;r.position.set(x,y+1.2,-.3);
    msVivi(r,.9,(r,k,dt)=>{r.scale.setScalar(.5+3.2*easeOutQuart(k));r.rotation.y+=dt*.8;msU(r,'uDis',Math.max(0,(k-.35)/.65)*1.2);});
    msOnda(x,y+.05,5,pal,.6);msCorona(x,y,1.4,pal,.7,1.6);msAureola(x,y+2.5,.9,pal);return true;},
  egida:(x,y,dur,f,pal)=>{const seg=msSegui(x,y),g=msGruppo(x,y,0),A=[];for(const s of [1,-1]){const w=mkF('fenice_ala',pal,{rip:[1.3,1.2],vel:[-1.6,.2],cal:1.1,int:.95});if(!w)return false;w.position.set(0,1.55,-.35);w.scale.set(-s*.8,.8,.8);g.add(w);A.push(w);}
    const h=mkF('aureola',pal,{rip:[1,2],vel:[-1,0],cal:1.2});if(h){h.position.set(0,2.55,0);g.add(h);}const c=mkF('cupola',pal,{rip:[2,2],vel:[.3,-.4],int:.55});if(c){c.position.y=1.05;g.add(c);}
    
    msVivi(g,dur,(g,k,dt)=>{const [px,py]=seg(),t=k*dur;g.position.set(px,py,0);const e=easeOutBack(Math.min(1,t/.3)),fine=t>dur-.35?(t-(dur-.35))/.35:0;
      A.forEach((w,i)=>{w.rotation.z=(i?-1:1)*(.15+Math.sin(t*5)*.18);w.scale.set((i?1:-1)*.8*e,.8*e,.8*e);msU(w,'uDis',fine*1.2);});
      if(h){h.scale.setScalar(e);h.rotation.y+=dt*1.5;msU(h,'uDis',fine*1.2);}if(c){c.scale.setScalar(1.45*e);msU(c,'uA',.5*(1-fine));}});return true;},
  // --- arciere ---
  bersaglio:(x,y,dur,r,pal)=>{msSigillo(x,y,dur||1,r||2,pal,1,'sig_bersaglio');return true;},
  // --- samurai ---
  iaido:(x,y,a,b,pal)=>{const len=Math.abs(a-x),m=mkF('fendente',pal,{rip:[3,1],vel:[-4,0],cal:1.4,int:1.2});if(!m)return false;m.position.set((x+a)/2,y+1.05,.3);m.rotation.z=a>=x?-Math.PI/2:Math.PI/2;
    msVivi(m,.55,(m,k)=>{const w=k<.2?k/.2:1;m.scale.set(.12+.25*(k<.2?1-k/.2:0),Math.max(1,len/1.9)*w,1);msU(m,'uDis',k>.35?(k-.35)/.65*1.2:0);});
    for(let i=0;i<10;i++)burst(lerp(x,a,rand(0,1)),y+1+rand(-.2,.2),0xffc0cc,1,1.5,.6,-0.3);return true;},
  // --- monaco ---
  palmo:(x,y,f,b,pal)=>{const m=mkF('palmo',pal,{rip:[2,1.5],vel:[-1.6,.4],cal:1.2,int:1.1});if(!m)return false;m.position.set(x+f*1.1,y+1.2,.2);m.scale.set(1.5*f,1.5,1.5);
    msVivi(m,.5,(m,k)=>{m.position.x=x+f*(1.1+1.6*easeOutQuart(k));m.scale.set(1.5*f*(1+k*.4),1.5*(1+k*.4),1.5);msU(m,'uDis',k>.35?(k-.35)/.65*1.2:0);});
    msOnda(x+f*1.6,y+1.1,2.6,pal,.45,true,f);return true;},
  pugni:(x,y,f,dur,pal)=>{if(!MS.geo.get('pugno'))return false;const seg=msSegui(x,y);let tt=0;const o=new THREE.Object3D();
    fxAdd(o,dur,(o,k,dt)=>{tt-=dt||0;if(tt>0)return;tt=.045;const [px,py]=seg(),ff=msFaccia(f,seg),m=mkF('pugno',pal,{rip:[2,1],vel:[-3,0],cal:1.25,int:1.1});if(!m)return;
      const yy=py+rand(.6,1.7),zz=rand(-.3,.4),x0=px+ff*.5;m.position.set(x0,yy,zz);m.scale.set(.75*ff,.75,.75);
      msVivi(m,.2,(m,k)=>{m.position.x=x0+ff*(.4+1.3*easeOutQuart(k));msU(m,'uDis',k>.4?(k-.4)/.6*1.2:0);});});return true;},
  // --- ninja ---
  fumo:(x,y,a,b,pal)=>{for(let i=0;i<4;i++){const n=msMesh('nube',msFuoco(MS_PAL.fumo,{rip:[1.2,1.2],vel:[.2,-.6],cal:.9,normale:true}));if(!n)return false;n.position.set(x+rand(-1.2,1.2),y+rand(.3,1.3),rand(-.3,.4));
      const s=rand(.9,1.3);msVivi(n,1.4,(n,k)=>{const e=easeOutQuart(Math.min(1,k*3));n.scale.set(s*1.4*e,s*e,s*e);n.position.y+=.004;msU(n,'uDis',k>.45?(k-.45)/.55*1.1:0);});}
    msSigillo(x,y,.8,1.6,pal,1,'sig_enso');return true;},
  // --- carte ---
  esecuzione:(x,y,a,b,pal)=>{for(const r of [.75,-.75]){const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.4,int:1.2});if(!s)return false;s.position.set(x,y,.3);s.rotation.z=r+Math.PI/2;
      msVivi(s,.4,(s,k)=>{s.scale.setScalar(.55+.5*easeOutQuart(k));msU(s,'uDis',k*1.2);});}msTeschio(x,y+.6,pal,true);return true;},
  giravolta:(x,y,r,b,pal)=>{const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.2});if(!s)return false;s.position.set(x,y,0);s.rotation.x=Math.PI/2;
    msVivi(s,.3,(s,k,dt)=>{s.rotation.z+=dt*22;s.scale.setScalar(r*(.6+.5*easeOutQuart(k)));msU(s,'uDis',k*1.2);});return true;},
  spine:(x,y,a,b,pal)=>{for(let i=0;i<3;i++){const r=mkS('rovi','rovi',{glow:1});if(!r)return false;const xx=x+(i-1)*.7;r.position.set(xx,y,-.2+i*.2);r.rotation.y=rand(0,TAU);
      msVivi(r,.45,(r,k)=>{const e=easeOutBack(Math.min(1,k*4));r.scale.setScalar(.55*e*(k>.6?1-(k-.6)/.4:1));});}return true;},
  gelo:(x,y,r,b,pal)=>{const c=mkS('corona_ghiaccio','ghiaccio');if(!c)return false;c.position.set(x,Math.max(0,y-1),0);
    msVivi(c,.6,(c,k)=>{const e=easeOutBack(Math.min(1,k*5));c.scale.set(r*.6*e,r*.5*e*(k>.6?1-(k-.6)/.4:1),r*.45*e);msU(c,'uA',k>.7?(1-k)/.3:1);});return true;},
  barriera:(x,y,a,b,pal)=>{const c=mkF('cupola',pal,{rip:[2,2],vel:[.3,-.4],cal:1.3});if(!c)return false;c.position.set(x,y+1.05,0);
    msVivi(c,.45,(c,k)=>{c.scale.setScalar(1.3+.7*easeOutQuart(k));msU(c,'uDis',k*1.2);});return true;},
  respiro:(x,y,a,b,pal)=>{msAureola(x,y+2.5,1,pal);msCorona(x,y,1,pal,.8,1.5);msSigillo(x,y,.9,1.8,pal,1,'sig_natura');return true;},
  eco:(x,y,d,len,pal)=>{const s=mkF('fendente',pal,{rip:[2,1],vel:[-3,0],cal:1.3,int:1.1});if(!s)return false;s.position.set(x,y,.2);s.scale.set(.9*d,1.1,1);
    msVivi(s,.32,(s,k)=>{s.position.x=x+d*len*easeOutQuart(k);msU(s,'uDis',k>.5?(k-.5)/.5*1.2:0);});return true;},
  aura:(x,y,r,b,pal)=>{msCorona(x,0,r*.55,pal,.6,.7);return true;},
};
function msFoglia(x,y,pal,dur){const l=mkF('foglia',pal,{rip:[1,1],vel:[-1,0],cal:1.2});if(!l)return;l.position.set(x,y,rand(-.2,.3));const v={x:rand(-2,2),y:rand(1.5,3.5),r:rand(-8,8)};
  msVivi(l,dur,(l,k,dt)=>{v.y-=4*dt;l.position.x+=v.x*dt;l.position.y+=v.y*dt;l.rotation.z+=v.r*dt;l.rotation.y+=v.r*.5*dt;l.scale.setScalar(1.2);msU(l,'uDis',k>.6?(k-.6)/.4*1.2:0);});}
function msTeschio(x,y,pal,grande){const t=mkF('teschio',pal,{rip:[2,2],vel:[0,-1.2],cal:1.15,int:1.1});if(!t)return;t.position.set(x,y,.2);t.rotation.y=-Math.PI/2;
  msVivi(t,grande?.75:1.1,(t,k)=>{const e=easeOutBack(Math.min(1,k*4));t.scale.setScalar((grande?1.1:.7)*e);t.position.y=y+k*(grande?.6:1.6);msU(t,'uDis',k>.5?(k-.5)/.5*1.2:0);});}
function msAureola(x,y,s,pal){const h=mkF('aureola',pal,{rip:[1,2],vel:[-1,0],cal:1.2});if(!h)return;h.position.set(x,y,0);msVivi(h,.9,(h,k,dt)=>{h.scale.setScalar(s*easeOutBack(Math.min(1,k*3)));h.rotation.y+=dt*2;msU(h,'uDis',k>.6?(k-.6)/.4*1.2:0);});}
function msStellaVola(x,y,a,pal){const s=mkF('stella',pal,{rip:[1,1],vel:[0,-1],cal:1.3});if(!s)return;const v={x:Math.cos(a)*9,y:Math.sin(a)*9};s.position.set(x,y,.2);
  msVivi(s,.6,(s,k,dt)=>{s.position.x+=v.x*dt;s.position.y+=v.y*dt;s.rotation.y+=dt*12;s.scale.setScalar(.9*(1-k*.5));msU(s,'uDis',k>.5?(k-.5)/.5*1.2:0);});}
// fulmine spesso al posto della riga sottile (un nastro modellato, tre varianti)
function msSaetta(x1,y1,x2,y2,z,pal){const m=mkF('saetta'+((Math.random()*3)|0),pal||MS_PAL.tempesta,{rip:[3,1],vel:[-6,0],cal:1.5,int:1.2});if(!m)return;
  const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy);m.position.set(x1,y1,z==null?.8:z);m.rotation.z=Math.atan2(dy,dx);m.scale.set(L,3.2+L*.08,3.2+L*.08);
  msVivi(m,.24,(m,k)=>{msU(m,'uA',Math.random()<.25?.3:1);msU(m,'uDis',k*1.1);});}

/* ---------- proiettili delle mosse rifatte ---------- */
function msProjGruppo(parti,sz,spin,anim){const g=new THREE.Group();for(const q of parti)if(q)g.add(q);if(!g.children.length)return null;g.scale.setScalar(sz);const mats=[];g.traverse(q=>{if(q.material)mats.push(q.material);});
  g.userData.anima=(dt,ang)=>{for(const m of mats)if(m.uniforms)m.uniforms.uT.value+=dt;if(spin){g.rotation.z+=dt*spin;}else g.rotation.z=ang;anim&&anim(dt,ang);};g.userData.via=()=>{for(const m of mats)m.dispose();};return g;}
function msLookProj(o){const P_=MS_PAL,k=o.kind,c=o.col,sz=o.sz||1;
  if(k==='spear')return msProjGruppo([mkF('lancia_luce',P_.lanciere,{rip:[3,1],vel:[-3,0],cal:1.2,int:1.15})],1.05,0);
  if(k==='knife'){if(c===0xff4a4a)return msProjGruppo([mkS('shuriken','acciaio',{glow:1.2,rim:.8}),mkF('shuriken',P_.ninja,{cal:.9})],1.1,-26);return msProjGruppo([mkF('pugnale',P_.assassino,{rip:[2,1],vel:[-3,0],cal:1.3,int:1.2})],1.1,0);}
  if(k==='bone')return msProjGruppo([mkS('lama','osso',{glow:.6})],1.2,-18);
  if(k==='wave')return msProjGruppo([mkF('fendente',P_.samurai,{rip:[2.5,1],vel:[-3.5,0],cal:1.35,int:1.2})],(sz||2)*.9,0,null);
  if(k==='arrow'&&c===0xd9e8a1)return msProjGruppo([mkF('freccia',P_.arciere,{rip:[3,1],vel:[-3,0],cal:1.3,int:1.2})],1.15,0);
  if(k==='bolt'){
    if(c===0x8fdcff&&sz>=1.5)return msProjGruppo([mkS('ghiacciolo','ghiaccio'),mkF('cometa_cuore',P_.criomante,{vel:[-3.2,.2],cal:.8})],.85,0);
    if(c===0xbfe6ff&&sz<1)return msProjGruppo([(()=>{const m=mkS('cristallo','ghiaccio');if(m)m.rotation.z=Math.PI/2;return m;})()],.8,0);
    if(c===0xc7a8ff&&sz<1)return msProjGruppo([mkF('stella',P_.astromante,{cal:1.3,int:1.2})],1.05,-10);
    if(c===0xffe08a&&sz>=1.8)return msProjGruppo([mkF('martello',P_.paladino,{rip:[2,2],vel:[0,-1],cal:1.25,int:1.15})],1.25,-16);
    if(c===0xffffff&&Math.abs(sz-1.4)<.05){const w1=mkF('fenice_ala',P_.arciere,{cal:1.1}),w2=mkF('fenice_ala',P_.arciere,{cal:1.1});if(w1){w1.scale.set(.32,.32,.32);w1.position.set(-.3,.05,0);}if(w2){w2.scale.set(.32,-.32,.32);w2.position.set(-.3,-.05,0);}
      return msProjGruppo([mkF('freccia',P_.arciere,{rip:[3,1],vel:[-3,0],cal:1.4,int:1.25}),w1,w2],2.1,0);}}
  return null;}

/* ---------- ingresso unico (anche per chi guarda) ---------- */
// tipo, x, y, due numeri a piacere, classe (per i colori e il sigillo)
function fxMossa(tipo,x,y,a,b,pc){const f=MSF[tipo];if(!f||!msTutto())return false;const pal=MS_PAL[pc]||MS_PAL.fuoco;try{return f(x,y,a,b,pal,pc)!==false;}catch(e){console.warn('mossa',tipo,e);return false;}}
// chiamato da abilityFx (08): cerchio di lancio della classe
function msLancio(n,cls,x,y){if(!cls||!msTutto())return false;fxMossa('lancio',x,y,n,0,MS_PAL[cls.id]?cls.id:(cls.base&&MS_PAL[cls.base]?cls.base:'cavaliere'));return true;}
// chiamato da spawnProj (09): aspetto nuovo dei proiettili delle mosse
function msProiettile(o){if(o.owner!=='p'||!msTutto())return null;let g=null;
  if(o.kind==='cometa')g=msCometa(MS_PAL.fuoco,(o.sz||2.2)*0.58);
  else if(o.kind==='meteor'&&(o.look==='lava'||o.col===0xff6a18))g=msMeteoraProj(MS_PAL.fuoco,1.45);
  else g=msLookProj(o);
  if(!g)return null;o.fxa=msProjAnima;o.onVia=()=>{g.userData.via();if(o.kind==='spear'&&o.vy<-5&&o.y<.6){msOnda(o.x,.05,2,MS_PAL.lanciere,.4);msCorona(o.x,0,.6,MS_PAL.lanciere,.4);}};
  if(o.kind==='spear'&&o.vy<-20)msSigillo(o.x,0,.45,1.1,MS_PAL.lanciere,1,'sig_lancia');
  return g;}
function msProjAnima(p,dt){const a=p.mesh.userData.anima;if(a)a(dt,Math.atan2(p.vy,p.vx));if(p.kind==='wave')p.mesh.scale.x=Math.abs(p.mesh.scale.x)*(p.vx<0?-1:1);
  if(Math.random()<.5)burst(p.x-Math.sign(p.vx||1)*0.6,p.y,p.col||0xffb347,1,1.2,0.5,-0.2);}
// esplosioni dei proiettili con un effetto proprio
function msBoom(p,x,y){if(p.fxBoom)fxMossa(p.fxBoom,x,y,0,p.fxS||1,'mago');}

/* ---------- agganci alle mosse (le regole di gioco non cambiano: qui si aggiunge solo l'aspetto) ---------- */
const MS_AB={
  scudo:(x,y,f)=>fxMossa('cupola',x,y,2,f,'cavaliere'),
  carica:(x,y,f)=>fxMossa('ariete',x,y,f,.42,'cavaliere'),
  bastione:(x,y)=>fxMossa('bastione',x,y,0,0,'cavaliere'),
  furia:(x,y)=>fxMossa('furia',x,y,6,0,'berserker'),
  turbine:(x,y,f)=>fxMossa('turbine',x,y,1.4,f,'berserker'),
  tempestalame:(x,y,f)=>fxMossa('turbine',x,y,1.4,f,'samurai'),
  terremoto:(x,y)=>{for(let i=0;i<3;i++)later(i*0.35,()=>fxMossa('slam',P.x,P.y,i,0,'berserker'));},
  drago:(x,y,f)=>fxMossa('drago_su',x,y,f,0,'lanciere'),
  ascesa:(x,y,f)=>fxMossa('drago_su',x,y,f,0,'monaco'),
  nova:(x,y)=>fxMossa('nova',x,y,0,0,'criomante'),
  bufera:(x,y,f)=>fxMossa('bufera',x,y,3,f,'criomante'),
  spine:(x,y)=>{nearest(3,x,14).forEach((e,i)=>later(0.12*i,()=>fxMossa('rovi',e.x,0,1.1,0,'druido')));},
  rigenera:(x,y)=>fxMossa('linfa',x,y,6,0,'druido'),
  orso:(x,y,f)=>fxMossa('orso',x,y,f,0,'druido'),
  gravita:(x,y,f)=>fxMossa('buconero',clamp(x+f*4,G.bounds.left+0.5,rightBound(P)-0.5),0,2.4,0,'astromante'),
  supernova:(x,y)=>fxMossa('supernova',x,y,0,0,'astromante'),
  raccolto:(x,y)=>{for(const e of foes()){const dx=e.x-x,dy=(e.y+e.h/2)-(y+1);if(Math.hypot(dx,dy*0.8)<5+e.w/2)fxMossa('anima',e.x,e.y+e.h/2,x,y+1.1,'negromante');}},
  nube:(x,y,f)=>fxMossa('miasma',clamp(x+f*3,G.bounds.left+0.5,rightBound(P)-0.5),0,5,0,'negromante'),
  lucesacra:(x,y)=>fxMossa('aurora',x,y,0,0,'paladino'),
  scudodivino:(x,y,f)=>fxMossa('egida',x,y,4,f,'paladino'),
  pioggiafrecce:(x,y,f)=>{const t=nearest(1,x,14)[0];fxMossa('bersaglio',t?t.x:x+f*6,0,1.3,2.4,'arciere');},
  palmo:(x,y,f)=>fxMossa('palmo',x,y,f,0,'monaco'),
  centopugni:(x,y,f)=>fxMossa('pugni',x,y,f,1.1,'monaco'),
  fumogeno:(x,y)=>fxMossa('fumo',x,y,0,0,'ninja'),
};
// prima della mossa: alcune hanno bisogno di sapere da dove si parte
const _daMs=doAbility;
doAbility=function(id){const x=P.x,y=P.y,f=P.face||1;
  if(id==='iaido'){const r=_daMs.apply(this,arguments);later(0.29,()=>fxMossa('iaido',x,y,P.x,0,'samurai'));return r;}
  if(id==='pioggiafrecce'||id==='spine'||id==='raccolto'){const h=MS_AB[id];if(h&&msTutto())h(x,y,f);return _daMs.apply(this,arguments);}
  const r=_daMs.apply(this,arguments);const h=MS_AB[id];if(h&&msTutto())try{h(x,y,f);}catch(e){console.warn('mossa',id,e);}return r;};
// passo d'ombra (assassino): effetto da dove parte a dove arriva
const _ssMs=shadowStep;shadowStep=function(t,nc){const x=P.x,y=P.y,r=_ssMs.apply(this,arguments);fxMossa('ombra',x,y,P.x,P.y,'assassino');return r;};
// atterraggio del drago (lanciere e monaco)
const _diMs=dragonImpact;dragonImpact=function(){const r=_diMs.apply(this,arguments);fxMossa('drago_giu',P.x,P.y,P.face||1,0,G.cls&&G.cls.id==='monaco'?'monaco':'lanciere');return r;};
// fulmini: un nastro spesso sopra la riga di sempre (anche da chi guarda)
const _ltMs=lightning;lightning=function(x1,y1,x2,y2,z){const r=_ltMs.apply(this,arguments);if(msTutto())msSaetta(x1,y1,x2,y2,z);return r;};
if(typeof FXF!=='undefined'&&FXF.l){const l0=FXF.l;FXF.l=function(x1,y1,x2,y2,z){const r=l0.apply(this,arguments);if(msTutto())msSaetta(x1,y1,x2,y2,z);return r;};}
// carte: raccogli-anime (le anime volano verso di te) e lame rotanti modellate
const _keMs=killEnemy;killEnemy=function(e){const was=e&&e.dead,r=_keMs.apply(this,arguments);
  if(e&&!was&&e.dead&&!e.net&&e.pvp==null&&lvC('anime')&&cardOn()&&!P.dead)fxMossa('anima',e.x,e.y+e.h/2,P.x,P.y+1.1,'negromante');return r;};
function msLameNuove(){if(!BLADES.g||BLADES.nuove||!msTutto())return;BLADES.nuove=true;
  BLADES.list.forEach(b=>{for(const c of [...b.children])b.remove(c);const s=mkS('lama','acciaio',{glow:1.2,rim:.9}),gl=mkF('lama',MS_PAL.cavaliere,{cal:.9,int:.9});if(s){s.rotation.z=-Math.PI/2;b.add(s);}if(gl){gl.rotation.z=-Math.PI/2;gl.scale.setScalar(1.15);b.add(gl);}});}

if(typeof FXF!=='undefined'&&typeof fxWrap==='function'){FXF.M=fxMossa;fxMossa=fxWrap('M',fxMossa);}
// le forme si scaricano appena si sceglie un eroe (una volta sola: poi restano sul telefono)
const msPrepara=()=>{try{msCarica('fuoco');msCarica('eroi');msCarica('finali');}catch(e){}};
const _scMs=setClass;setClass=function(i){const r=_scMs.apply(this,arguments);msPrepara();return r;};
const _srMs=startRun;startRun=function(){msPrepara();return _srMs.apply(this,arguments);};
const _ufMs=updFloor;updFloor=function(dt){_ufMs(dt);if(!MS.pronti.has('eroi')||!MS.pronti.has('fuoco'))msPrepara();else msLameNuove();};
if(window.__T)Object.assign(window.__T,{msCarica,fxMossa:(...a)=>fxMossa(...a),MS,doAbility:id=>doAbility(id),colpisci:(...a)=>hitEnemy(...a),uccidi:e=>killEnemy(e),eroe:()=>hero,ren:()=>renderer});
