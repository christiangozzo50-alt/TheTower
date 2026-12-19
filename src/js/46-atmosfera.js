/* =========================================================
   ATMOSFERA
   Tutto avviene PRIMA della riduzione a pixel e colori: la grana che rende riconoscibile il gioco resta identica,
   ma sotto ci sono bagliori, luce di contorno, raggi dalle finestre, fiamme vere, nebbia e pulviscolo.
   Ogni zona ha la sua ricetta in ATM_ZONE.
   ========================================================= */
const hexV=h=>new THREE.Color(h);
// sh/hi = tinta di ombre e luci · bl = forza dei bagliori · fog = nebbia bassa · ray = raggi · p = pulviscolo [tipo, colore, quantità]
const ATM_ZONE=[
 {sh:[.95,.94,1.06],hi:[1.07,1.01,.92],bl:1.0,fog:.08,ray:.60,p:['polvere',0xffcf8a,70]},   // Cantine
 {sh:[1.02,.92,1.02],hi:[1.08,1.0,.92],bl:1.0,fog:.06,ray:.45,p:['scintille',0xffa050,36]}, // Armeria
 {sh:[.90,.96,1.10],hi:[1.07,1.02,.90],bl:1.0,fog:.05,ray:.60,p:['polvere',0xffe6b0,110]},  // Biblioteca
 {sh:[.88,1.04,.98],hi:[1.04,1.06,.88],bl:.9,fog:.12,ray:.65,p:['foglie',0xb8e070,60]},     // Serra
 {sh:[.94,.91,1.09],hi:[1.02,1.0,1.04],bl:1.1,fog:.16,ray:.40,p:['fuochi',0xa98bff,40]},     // Cripta
 {sh:[1.10,.86,.82],hi:[1.10,.98,.84],bl:1.35,fog:.10,ray:.20,p:['braci',0xff7a2a,90]},     // Fucina
 {sh:[.82,.96,1.16],hi:[.96,1.02,1.08],bl:1.0,fog:.24,ray:.55,p:['neve',0xeaf6ff,100]},     // Ghiacciaia
 {sh:[.86,.88,1.18],hi:[1.0,1.0,1.08],bl:1.2,fog:.08,ray:.55,p:['stelle',0xcfdcff,80]},     // Osservatorio
 {sh:[1.02,.88,1.04],hi:[1.10,1.02,.86],bl:1.1,fog:.06,ray:.55,p:['polvere',0xffd27a,90]},  // Sala del trono
 {sh:[.86,.92,1.14],hi:[1.0,1.02,1.06],bl:1.0,fog:.30,ray:.45,p:['vento',0xf2f8ff,120]},    // Vetta
];
const ATM_CELLAR={sh:[1.04,.90,.90],hi:[1.10,1.0,.86],bl:1.15};
const ATM={t:{value:0},on:()=>QL.lv>0,z:null};

/* ---------- 1 · luce di contorno sui personaggi ---------- */
const RIM={c:{value:new THREE.Color(0xffb060)},k:{value:0.5}};
// solo ciò che è davvero una luce (fiamme, occhi, magie, parti luminose) fa alone: durante il disegno della stanza le superfici
// normali lo dichiarano nel canale alfa. Fuori da lì (miniature, anteprime) uGlow vale 0 e non cambia nulla.
const GLOWU={value:0},GLOW_F='#include <output_fragment>\nif(uGlow>.5&&gl_FragColor.a>.99)gl_FragColor.a=clamp(max(max(totalEmissiveRadiance.r,totalEmissiveRadiance.g),totalEmissiveRadiance.b)*1.3-.25,0.,1.);';
THREE.MeshStandardMaterial.prototype.onBeforeCompile=function(s){s.uniforms.uGlow=GLOWU;s.fragmentShader='uniform float uGlow;\n'+s.fragmentShader.replace('#include <output_fragment>',GLOW_F);};
// metallo dei modelli scolpiti: l'alfa del colore dice quanto riflette. Cielo chiaro sopra, terra scura sotto e un colpo di luce netto
// luce che segue i personaggi (non gli arredi): nelle stanze buie dei guardiani restano leggibili
const FILLU={value:.05};
const METAL_F=`{float mt=uMt;
#ifdef USE_COLOR_ALPHA
mt=vColor.a;outgoingLight+=diffuseColor.rgb*uFill;
#else
#define NOVC
#endif
if(mt>.97){outgoingLight+=diffuseColor.rgb*.55;totalEmissiveRadiance+=diffuseColor.rgb*.75;}else if(mt>.02){vec3 vd=normalize(vViewPosition),rr=reflect(-vd,normal);
 float sk=smoothstep(.12,.34,rr.y)*.34-smoothstep(-.05,-.42,rr.y)*.30-smoothstep(.62,.80,rr.y)*.16;outgoingLight*=1.+sk*mt;
 float sp=smoothstep(.90,.935,dot(rr,normalize(vec3(.42,.62,.66))))+.55*smoothstep(.93,.96,dot(rr,normalize(vec3(-.55,.35,.75))));outgoingLight+=(vec3(.55)+.45*diffuseColor.rgb)*sp*mt*.75;}}
`;
THREE.MeshToonMaterial.prototype.onBeforeCompile=function(s){s.uniforms.uRimC=RIM.c;s.uniforms.uRimK=RIM.k;s.uniforms.uGlow=GLOWU;s.uniforms.uMt={value:this.userData.mt||0};s.uniforms.uFill=FILLU;
  s.fragmentShader='uniform vec3 uRimC;uniform float uRimK,uGlow,uMt,uFill;\n'+s.fragmentShader.replace('#include <output_fragment>',
   '{float rf=1.-max(dot(normalize(vViewPosition),normal),0.);rf=smoothstep(.58,.92,rf)*clamp(normal.y*.75+.5,0.,1.);outgoingLight+=uRimC*(.25+diffuseColor.rgb)*rf*uRimK;}\n'+METAL_F+GLOW_F);};
decorM.onBeforeCompile=function(s){s.uniforms.uGlow=GLOWU;s.fragmentShader='uniform float uGlow;\n'+s.fragmentShader.replace('#include <output_fragment>',GLOW_F);};   // gli arredi no: deve staccarsi chi combatte

/* ---------- 2 · bagliori e colore: passaggi sull'immagine piccola ---------- */
const BLM={w:0,h:0,a:null,b:null,c:null,d:null,quad:null,sc:new THREE.Scene()};
const fsV='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fsM=(u,f)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:fsV,fragmentShader:f,depthTest:false,depthWrite:false});
BLM.pre=fsM({t:{value:null},px:{value:new THREE.Vector2()}},`uniform sampler2D t;uniform vec2 px;varying vec2 vUv;
  vec3 g(vec2 o){vec4 q=texture2D(t,vUv+o*px);vec3 c=q.rgb;float m=max(c.r,max(c.g,c.b)),n=min(c.r,min(c.g,c.b)),s=m>0.?(m-n)/m:0.;return c*smoothstep(.45,.9,m)*(.35+.65*s)*q.a;}
  void main(){gl_FragColor=vec4((g(vec2(-1.,-1.))+g(vec2(1.,-1.))+g(vec2(-1.,1.))+g(vec2(1.,1.)))*.25,1.);}`);
BLM.blur=fsM({t:{value:null},d:{value:new THREE.Vector2()}},`uniform sampler2D t;uniform vec2 d;varying vec2 vUv;
  void main(){vec3 c=texture2D(t,vUv).rgb*.227;c+=(texture2D(t,vUv+d*1.385).rgb+texture2D(t,vUv-d*1.385).rgb)*.316;c+=(texture2D(t,vUv+d*3.231).rgb+texture2D(t,vUv-d*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}`);
BLM.out=fsM({tCol:{value:null},tDep:{value:null},b1:{value:null},b2:{value:null},res:{value:new THREE.Vector2(1,1)},cn:{value:.1},cf:{value:200},bl:{value:1},sh:{value:new THREE.Vector3(1,1,1)},hi:{value:new THREE.Vector3(1,1,1)},vg:{value:.3},
    dm:{value:0},fl:{value:new THREE.Vector4(0,0,0,0)}},
  `uniform sampler2D tCol,tDep,b1,b2;uniform vec2 res;uniform float cn,cf,bl,vg;uniform vec3 sh,hi;uniform vec4 fl;varying vec2 vUv;
  float ld(vec2 u){float z=texture2D(tDep,u).x*2.-1.;return 2.*cn*cf/(cf+cn-z*(cf-cn));}
  float B2(vec2 p){return mod(2.*p.x+3.*p.y,4.);}
  float B4(vec2 p){p=floor(mod(p,4.));return (4.*B2(mod(p,2.))+B2(floor(p/2.)))/16.;}
  void main(){vec2 px=1./res;vec3 c=texture2D(tCol,vUv).rgb;
    float d=ld(vUv),n=min(min(ld(vUv+vec2(px.x,0.)),ld(vUv-vec2(px.x,0.))),min(ld(vUv+vec2(0.,px.y)),ld(vUv-vec2(0.,px.y))));
    float edge=step(0.45+d*0.03,d-n);
    vec3 g=texture2D(b1,vUv).rgb*.85+texture2D(b2,vUv).rgb*1.25;
    c=mix(c,vec3(.05,.04,.08),edge*.85);          // i contorni prima dei bagliori: la luce li scavalca
    c+=g*bl*(1.-c*.6);
    float l=dot(c,vec3(.3,.59,.11));c*=mix(sh,hi,smoothstep(.05,.6,l));
    c=mix(vec3(l),c,1.06);                          // un filo di colore in più
    vec2 q=vUv-.5;c*=1.-vg*smoothstep(.12,.62,dot(q,q)*1.9);
    c+=fl.rgb*fl.a;
    float L=7.;c=sqrt(clamp(c,0.,1.));c=floor(c*(L-1.)+B4(gl_FragCoord.xy))/(L-1.);c=c*c;
    c=mix(c,vec3(.05,.04,.08),edge*.42);
    gl_FragColor=vec4(c,1.);}`);
{const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),BLM.out);q.frustumCulled=false;BLM.quad=q;BLM.sc.add(q);}
function blmSize(w,h){if(BLM.w===w&&BLM.h===h)return;BLM.w=w;BLM.h=h;for(const k of ['a','b','c','d'])if(BLM[k])BLM[k].dispose();
  const mk=s=>new THREE.WebGLRenderTarget(Math.max(2,Math.ceil(w/s)),Math.max(2,Math.ceil(h/s)),{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false});BLM.a=mk(3);BLM.b=mk(3);BLM.c=mk(10);BLM.d=mk(10);}
function blmPass(m,to){BLM.quad.material=m;renderer.setRenderTarget(to);renderer.render(BLM.sc,PIX.cam);}
const _pixAtm=pixRender;
pixRender=function(){if(!ATM.on()||!PIX.ok||!PIX.rt)return _pixAtm();
  try{const w=PIX.rt.width,h=PIX.rt.height;blmSize(w,h);
    renderer.setRenderTarget(PIX.rt);GLOWU.value=1;try{renderer.render(scene,camera);}finally{GLOWU.value=0;}
    const sa=renderer.shadowMap.needsUpdate;BLM.pre.uniforms.t.value=PIX.rt.texture;BLM.pre.uniforms.px.value.set(.8/w,.8/h);blmPass(BLM.pre,BLM.a);
    const B=BLM.blur.uniforms,go=(s,t,dx,dy)=>{B.t.value=s.texture;B.d.value.set(dx,dy);blmPass(BLM.blur,t);};
    go(BLM.a,BLM.b,1/BLM.a.width,0);go(BLM.b,BLM.a,0,1/BLM.a.height);go(BLM.a,BLM.c,1/BLM.c.width,0);go(BLM.c,BLM.d,0,1/BLM.c.height);
    const U=BLM.out.uniforms;U.tCol.value=PIX.rt.texture;U.tDep.value=PIX.rt.depthTexture;U.b1.value=BLM.a.texture;U.b2.value=BLM.d.texture;U.res.value.set(w,h);U.cn.value=camera.near;U.cf.value=camera.far;
    blmPass(BLM.out,null);renderer.shadowMap.needsUpdate=sa;}
  catch(e){console.warn('atmosfera',e);renderer.setRenderTarget(null);pixRender=_pixAtm;_pixAtm();}};

/* ---------- 3 · fiamme ---------- */
const FLM_N=48,flmGeo=new THREE.PlaneGeometry(1,1.5);flmGeo.translate(0,0.5,0);
const flmM=new THREE.ShaderMaterial({uniforms:{t:ATM.t},transparent:true,depthWrite:false,side:THREE.DoubleSide,
  vertexShader:'attribute vec3 aC;attribute float aS;varying vec2 vUv;varying vec3 vC;varying float vS;void main(){vUv=uv;vC=aC;vS=aS;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',
  fragmentShader:`uniform float t;varying vec2 vUv;varying vec3 vC;varying float vS;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
  void main(){vec2 p=vUv;float y=p.y;float w=(n(vec2(p.x*3.+vS,y*2.5-t*2.6+vS))-.5)*(.15+y*.75);float x=abs(p.x-.5+w)*2.;
    float body=1.-smoothstep(0.,1.,x/(.95*pow(max(0.,1.-y),.65)*smoothstep(-.08,.22,y)+.001));
    float f=body*(1.1-y*.45)+(n(vec2(p.x*6.+vS,y*5.-t*4.2))-.5)*.55*y;
    if(f<.30)discard;float cold=step(vC.r,vC.b);vec3 c=f>.80?mix(vC,vec3(1.,.98,.9),.85):f>.55?mix(vC,mix(vec3(1.,.9,.5),vec3(1.),cold),.5):f>.40?vC:vC*mix(vec3(.9,.5,.4),vec3(.5,.45,.8),cold);gl_FragColor=vec4(c,1.);}`});
const flmC=new THREE.InstancedBufferAttribute(new Float32Array(FLM_N*3),3),flmS=new THREE.InstancedBufferAttribute(new Float32Array(FLM_N),1);flmGeo.setAttribute('aC',flmC);flmGeo.setAttribute('aS',flmS);
const flmI=new THREE.InstancedMesh(flmGeo,flmM,FLM_N);flmI.frustumCulled=false;flmI.count=0;scene.add(flmI);
const FLMS=[];
// ogni fiamma segue la vecchia pallina luminosa (che resta, invisibile, a fare da perno)
function flmCollect(){for(const F of FLMS)F.o.layers.enable(0);FLMS.length=0;const add=(o,s,up)=>{if(FLMS.length<FLM_N&&o&&o.material&&o.material.color)FLMS.push({o,s,up:up||0});};
  if(G.scene==='tower'||G.scene==='cine'){for(const t of towerTorches)add(t.flame,1.0,-0.3);
    for(const p of G.props||[])if(p.flick&&p.o&&p.o.isMesh){const r=(p.o.geometry.parameters&&p.o.geometry.parameters.radius)||0.1;add(p.o,r>0.3?1.9:r>=0.1?0.72:0.36,r>0.3?-0.5:r>=0.1?-0.2:-0.07);}}
  else for(const c of cellarLights)if(c.flame)add(c.flame,0.95,-0.28);
  for(const F of FLMS)F.o.layers.disable(0);}
const flmO=new THREE.Object3D(),flmV=new THREE.Vector3();
function flmTick(){let n=0;for(const F of FLMS){if(n>=FLM_N)break;let vis=true;let top=F.o;for(let p=F.o;p;p=p.parent){top=p;if(!p.visible){vis=false;break;}}if(!vis||top!==scene)continue;F.o.getWorldPosition(flmV);
    flmO.position.set(flmV.x,flmV.y+F.up,flmV.z+0.06);flmO.scale.setScalar(F.s);flmO.updateMatrix();flmI.setMatrixAt(n,flmO.matrix);const c=F.o.material.color;flmC.setXYZ(n,c.r,c.g,c.b);flmS.setX(n,(flmV.x*7.3+flmV.y*3.1)%17);n++;}
  flmI.count=n;if(n){flmI.instanceMatrix.needsUpdate=true;flmC.needsUpdate=true;flmS.needsUpdate=true;}}

/* ---------- 4 · raggi dalle finestre e nebbia bassa ---------- */
const rayM=new THREE.ShaderMaterial({uniforms:{t:ATM.t,c:{value:new THREE.Color()},k:{value:0}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,
  vertexShader:'varying vec2 vUv;varying float vX;void main(){vUv=uv;vec4 w=modelMatrix*vec4(position,1.);vX=w.x;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader:`uniform float t,k;uniform vec3 c;varying vec2 vUv;varying float vX;void main(){float e=smoothstep(0.,.18,vUv.x)*smoothstep(1.,.82,vUv.x);float l=pow(vUv.y,1.3);
    float b=.72+.28*sin(vUv.x*23.+sin(t*.17+vX)*2.)*sin(vUv.x*9.-t*.11);gl_FragColor=vec4(c,e*l*b*k);}`});
const rayG=new THREE.Group();towerG.add(rayG);
for(const x of WIN_X){const g=new THREE.BufferGeometry(),d=x<0?3.6:-3.6;   // dalla finestra (larga 2,2) al pavimento, verso chi guarda
  g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([x-1.05,8.7,-3.05, x+1.05,8.7,-3.05, x-1.5+d,0.05,1.3, x+1.5+d,0.05,1.3]),3));g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array([0,1,1,1,0,0,1,0]),2));g.setIndex([0,2,1,1,2,3]);
  const m=new THREE.Mesh(g,rayM);m.frustumCulled=false;m.renderOrder=3;rayG.add(m);}
const fogM=new THREE.ShaderMaterial({uniforms:{t:ATM.t,c:{value:new THREE.Color()},k:{value:0}},transparent:true,depthWrite:false,side:THREE.DoubleSide,
  vertexShader:'varying vec2 vUv;varying vec3 vW;void main(){vUv=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader:`uniform float t,k;uniform vec3 c;varying vec2 vUv;varying vec3 vW;
  float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
  void main(){vec2 p=vec2(vW.x*.28+t*.12+vW.z*3.,vW.y*.9);float f=n(p)*.6+n(p*2.1-t*.08)*.4;float a=smoothstep(.25,.8,f)*pow(1.-vUv.y,1.4)*smoothstep(0.,.04,vUv.y);gl_FragColor=vec4(c,a*k);}`});
for(const [z,h] of [[-2.3,2.0],[1.7,1.1]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(W+6,h),fogM);m.position.set(0,h/2,z);m.frustumCulled=false;m.renderOrder=4;towerG.add(m);}

/* ---------- 5 · pulviscolo: tutto sulla scheda grafica, un disegno solo ---------- */
const MOTE_N=120,moteG=new THREE.BufferGeometry();{const p=new Float32Array(MOTE_N*3),r=new Float32Array(MOTE_N*3);for(let i=0;i<MOTE_N;i++){p.set([Math.random(),Math.random(),Math.random()],i*3);r.set([Math.random(),Math.random(),Math.random()],i*3);}
  moteG.setAttribute('position',new THREE.BufferAttribute(p,3));moteG.setAttribute('r',new THREE.BufferAttribute(r,3));}
const MOTE_K={polvere:[.10,-.05,.5,1.,0],scintille:[.25,.5,.6,1.,1],foglie:[-.55,-.65,1.2,1.7,0],fuochi:[.15,.28,.9,1.5,1],braci:[.35,1.25,.8,1.2,1],neve:[.35,-.95,.6,1.4,0],stelle:[.04,.03,.2,1.1,1],vento:[4.2,-.75,.8,1.3,0]};
const moteM=new THREE.ShaderMaterial({uniforms:{t:ATM.t,c:{value:new THREE.Color()},v:{value:new THREE.Vector4()},g:{value:0},s:{value:1}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
  vertexShader:`uniform float t,s,g;uniform vec4 v;attribute vec3 r;varying float vA;void main(){vec3 b=vec3(${(W-4).toFixed(1)},12.,5.2);
    vec3 p=position*b+vec3(v.x*t*(.5+r.x),v.y*t*(.5+r.y),0.);p.x+=sin(t*(.3+r.z)+r.x*40.)*v.z;p.y+=cos(t*(.4+r.x)+r.y*40.)*v.z*.35;
    p=mod(p,b);float e=smoothstep(0.,.8,p.y)*smoothstep(12.,10.,p.y);vA=e*(.35+.65*abs(sin(t*(.5+r.y*1.6)+r.z*30.)));
    vec4 m=viewMatrix*vec4(p-vec3(b.x*.5,0.,2.7),1.);gl_Position=projectionMatrix*m;gl_PointSize=max(1.,s*v.w*(1.+step(.8,r.x)));}`,
  fragmentShader:'uniform vec3 c;uniform float g;varying float vA;void main(){gl_FragColor=vec4(c*(1.+g*.15),vA*(.40+g*.45));}'});
const motes=new THREE.Points(moteG,moteM);motes.frustumCulled=false;motes.renderOrder=5;towerG.add(motes);

/* ---------- 6 · ombra di contatto: i personaggi poggiano a terra ---------- */
const cshTx=(()=>{const [c,x]=cv(64,64),g=x.createRadialGradient(32,32,3,32,32,31);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.5,'rgba(255,255,255,.75)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return new THREE.CanvasTexture(c);})();
const CSH_N=44,cshI=new THREE.InstancedMesh(new THREE.PlaneGeometry(2,2),new THREE.MeshBasicMaterial({color:0x040206,map:cshTx,transparent:true,opacity:0.62,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3}),CSH_N);cshI.frustumCulled=false;cshI.count=0;scene.add(cshI);
const cshO=new THREE.Object3D();cshO.rotation.x=-Math.PI/2;
function cshTick(){let n=0;const put=(x,y,z,w,q)=>{if(n>=CSH_N)return;const g=q!=null?q:groundAt(x,y+0.1),h=Math.max(0,y-g),k=clamp(1-h/6,0.15,1);cshO.position.set(x,g+0.025+n*0.0004,z);cshO.scale.set(w*k,w*0.42*k,1);cshO.updateMatrix();cshI.setMatrixAt(n++,cshO.matrix);};
  if(hero&&(G.state==='select'||G.state==='wardrobe')){const p=hero.root.position;put(p.x,p.y,p.z,0.78,G.state==='select'?0.52:0);}
  else if(hero&&hero.root.visible&&G.state!=='climb'&&G.state!=='enter'&&(G.scene==='cellar'||G.scene==='tower'))put(P.x,P.y,P.z||0,0.72);
  if(G.scene==='tower'&&G.state!=='climb'){if(typeof MP!=='undefined'&&MP.players)for(const R of MP.players.values())if(R.hero&&R.hero.root.visible){const p=R.hero.root.position;put(p.x,p.y,p.z,0.7);}
    for(const e of G.enemies)if(!e.dead&&!(e.spawnT>0)&&!e.phased&&e.pvp==null)put(e.x,e.y,e.type==='boss'?0:FOE_Z,Math.min(2.6,(e.w||1)*0.72*(e.sc||1)));}
  cshI.count=n;if(n)cshI.instanceMatrix.needsUpdate=true;}

/* ---------- 7 · luci che reagiscono: esplosioni, magie e colpi illuminano davvero la stanza ---------- */
const LFX=[0,1].map(()=>{const l=new THREE.PointLight(0xffffff,0,11,1.6);l.position.set(0,-50,2);scene.add(l);return {l,t:0,d:1,k:0};});
function flashLight(x,y,col,k,d){if(!ATM.on())return;const L=LFX[0];if(L.t>0&&k<L.k*(L.t/L.d))return;L.l.color.set(col);L.l.position.set(x,y+0.6,1.8);L.k=k*(SETTINGS.calm?0.4:1);L.t=L.d=d||0.28;}
function lfxTick(dt){const A=LFX[0];if(A.t>0){A.t-=dt;const q=Math.max(0,A.t/A.d);A.l.intensity=A.k*q*q;}else A.l.intensity=0;
  const B=LFX[1];let best=null,bd=1e9;if(G.scene==='tower')for(const p of G.projs){if(p.dead||!MAGIC_LIGHT[p.kind])continue;const d=Math.abs(p.x-camPos.x);if(d<bd){bd=d;best=p;}}
  if(best&&bd<16){B.l.color.set(MAGIC_LIGHT[best.kind](best));B.l.position.set(best.x,best.y,1.2);B.k+=(1.25-B.k)*Math.min(1,dt*14);}else B.k*=Math.exp(-dt*9);B.l.intensity=ATM.on()?B.k:0;
  // il numero di luci resta lo stesso: se cambiasse, la scheda video rifarebbe tutti i materiali e il gioco si fermerebbe un attimo.
  // quando si accende la lanterna del mercante o il fascio della rinascita, questa si fa da parte
lfxConta();}
function lfxConta(){const [A,B]=LFX,altra=!!rebFx||!!(merchant&&merchant.g.visible&&G.scene==='tower'&&levelGroup.children.includes(merchant.g));B.l.visible=!altra;
  if(altra&&A.t<=0&&B.l.intensity>0){A.l.color.copy(B.l.color);A.l.position.copy(B.l.position);A.l.intensity=B.l.intensity;}}   // nel frattempo il bagliore dei proiettili lo fa l'altra
const _lumC=new THREE.Color();
const _buAtm=burst;burst=function(x,y,color,n,spd,up,g,z0){const r=_buAtm.apply(this,arguments);
  if(n>=14&&G.scene==='tower'&&(spd||6)>=3.5){_lumC.set(color);const l=_lumC.r*.4+_lumC.g*.5+_lumC.b*.3;if(l>0.42&&!(_lumC.r>.6&&_lumC.g>.58&&_lumC.b>.5&&_lumC.r-_lumC.b<.2&&l<.8))flashLight(x,y,color,Math.min(2.6,0.5+n*0.04),0.2+n*0.005);}return r;};
const _liAtm=lightning;lightning=function(x1,y1,x2,y2){const r=_liAtm.apply(this,arguments);flashLight(x2,y2+1,0xcfe2ff,2.2,0.22);return r;};

/* ---------- ricetta della stanza ---------- */
function atmApply(){const tower=G.scene==='tower'||G.scene==='cine',U=BLM.out.uniforms,boss=tower&&isBossFloor(G.floor)&&!G.tutorial&&!G.safe,zi=zoneIndex(G.floor),A=tower?ATM_ZONE[zi]:ATM_CELLAR,Z=ZONES[zi];ATM.z=A;
  U.sh.value.fromArray(A.sh);U.hi.value.fromArray(A.hi);U.bl.value=A.bl*(boss?1.25:1);U.vg.value=tower?(boss?.36:.2):.2;FILLU.value=boss?.20:tower?.06:.04;
  const lc=boss?hexV(bossFor(G.floor).color):hexV(tower?Z.light:0xff9a4a);RIM.c.value.copy(lc).lerp(hexV(0xffffff),0.25);RIM.k.value=tower?(boss?0.85:0.55):0.5;
  if(tower){const sky=hexV(Z.sky[1]);sky.lerp(hexV(0xffffff),0.18);rayM.uniforms.c.value.copy(sky);rayM.uniforms.k.value=boss||G.event==='buio'?0.05:A.ray*0.85;
    fogM.uniforms.c.value.copy(boss?lc.clone().multiplyScalar(.35):hexV(Z.wall).lerp(hexV(Z.light),0.35));fogM.uniforms.k.value=boss?0.32:A.fog*1.5;
    const pk=boss?['braci',bossFor(G.floor).color,80]:A.p,K=MOTE_K[pk[0]];moteM.uniforms.c.value.setHex(pk[1]);moteM.uniforms.v.value.set(K[0],K[1],K[2],K[3]);moteM.uniforms.g.value=K[4];moteG.setDrawRange(0,QL.lv>1?pk[2]:Math.round(pk[2]*.6));}
  flmCollect();}
const _sfAtm=startFloor;startFloor=function(){const r=_sfAtm.apply(this,arguments);try{atmApply();}catch(e){console.warn('atmosfera',e);}return r;};
const _ecAtm=enterCellar;enterCellar=function(){const r=_ecAtm.apply(this,arguments);try{atmApply();}catch(e){}return r;};
let atmKey='';
const _ucAtm=updCamera;updCamera=function(dt){_ucAtm(dt);ATM.t.value=(ATM.t.value+dt)%3600;
  const k=G.scene+(G.floor||0)+QL.lv+(G.safe?1:0)+(G.event||'');if(k!==atmKey){atmKey=k;try{atmApply();}catch(e){}}
  moteM.uniforms.s.value=Math.max(1,renderer.domElement.height/300);rayG.visible=ATM.on();motes.visible=ATM.on();flmTick();cshTick();lfxTick(dt);};
atmApply();

/* ---------- le ombre seguono l'eroe: la stanza è più lunga del riquadro d'ombra (a scatti di 2 metri, così i bordi non tremano) ---------- */
{const _ucSole=updCamera;updCamera=function(dt){const r=_ucSole(dt),x=G.scene==='tower'?Math.round(camPos.x/2)*2:0;if(sun.target.position.x!==x){sun.target.position.x=x;sun.position.x=x-8;sun.target.updateMatrixWorld();}return r;};}
