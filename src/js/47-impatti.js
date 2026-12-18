/* =========================================================
   IMPATTI: ogni colpo a segno ha una forma
   Una stella disegnata a scatti (come nei giochi di lotta 2D) orientata nella direzione del colpo, schegge di metallo
   sulle corazze, polvere che corre a terra sotto i colpi pesanti, schizzo del pavimento all'atterraggio.
   ========================================================= */
const IMP_N=10,IMP=[];
const impGeo=new THREE.PlaneGeometry(1,1);
for(let i=0;i<IMP_N;i++){const m=new THREE.Mesh(impGeo,new THREE.ShaderMaterial({uniforms:{k:{value:0},c:{value:new THREE.Color()},s:{value:0},cr:{value:0}},transparent:true,depthWrite:false,depthTest:false,blending:THREE.AdditiveBlending,
    vertexShader:'varying vec2 vUv;void main(){vUv=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`uniform float k,s,cr;uniform vec3 c;varying vec2 vUv;void main(){vec2 p=vUv;p.x*=mix(.62,1.,step(0.,p.x));float r=length(p),a=atan(p.y,p.x);
      float n=cr>.5?6.:4.;float sp=pow(abs(cos(a*n*.5+s)),cr>.5?7.:10.);float L=mix(.22,1.,sp)*(1.-.25*k);float o=step(r,L*(1.-k*.15))*step(L*k*k*1.15,r+.02);
      float core=step(r,.30*(1.-k*1.6));float ring=step(abs(r-k*.95),.05*(1.-k))*cr;float v=max(max(o*step(.0,1.-k),core),ring);if(v<.5)discard;
      vec3 q=core>.5||k<.1?vec3(1.,.98,.9):c;gl_FragColor=vec4(q,1.-k*.35);}`}));m.visible=false;m.renderOrder=9;m.frustumCulled=false;scene.add(m);IMP.push({m,t:0,d:.16});}
let impI=0;
function impact(x,y,dir,col,size,crit){const q=IMP[impI++%IMP_N],u=q.m.material.uniforms;q.t=0;q.d=crit?.22:.15;u.k.value=0;u.c.value.set(col);u.s.value=Math.random()*3;u.cr.value=crit?1:0;q.m.visible=true;q.m.position.set(x,y,0.7);q.m.scale.setScalar(size);q.m.rotation.z=(dir<0?Math.PI:0)+rand(-.35,.35);}
function impTick(dt){for(const q of IMP){if(!q.m.visible)continue;q.t+=dt;const k=Math.floor(q.t/q.d*5)/5;if(q.t>=q.d){q.m.visible=false;continue;}q.m.material.uniforms.k.value=k;}}   // 5 pose: scatti netti, niente sfumature
const METAL=new Set(['knight','golem','bknight','skelKing','guard','gargoyle','scorpion']);
// scintille: righe sottili che partono nella direzione del colpo
const SPK_N=40,spkI=new THREE.InstancedMesh(new THREE.BoxGeometry(1,0.045,0.045),new THREE.MeshBasicMaterial({color:0xffffff,blending:THREE.AdditiveBlending,transparent:true,depthWrite:false}),SPK_N),SPK=[];spkI.frustumCulled=false;spkI.count=0;spkI.setColorAt(0,new THREE.Color());scene.add(spkI);
const spkO=new THREE.Object3D(),spkC=new THREE.Color();
function sparks(x,y,dir,n,col,v){for(let i=0;i<n;i++){if(SPK.length>=SPK_N)SPK.shift();const a=rand(-.9,.9)+(dir<0?Math.PI:0),s=rand(.5,1)*v;SPK.push({x,y,z:rand(.1,.7),vx:Math.cos(a)*s,vy:Math.sin(a)*s+2.5,t:0,d:rand(.16,.38),c:col});}}
function spkTick(dt){let n=0;for(const s of SPK){s.t+=dt;if(s.t>=s.d)continue;s.vy-=30*dt;s.x+=s.vx*dt;s.y+=s.vy*dt;if(s.y<.04){s.y=.04;s.vy*=-.4;s.vx*=.6;}const k=1-s.t/s.d,sp=Math.hypot(s.vx,s.vy);
    spkO.position.set(s.x,s.y,s.z);spkO.rotation.z=Math.atan2(s.vy,s.vx);spkO.scale.set(Math.max(.08,sp*.045*k),.6+k,1);spkO.updateMatrix();spkI.setMatrixAt(n,spkO.matrix);spkC.set(s.c).lerp(_lumC.setHex(0xffffff),k*.5);spkI.setColorAt(n,spkC);n++;}
  for(let i=SPK.length-1;i>=0;i--)if(SPK[i].t>=SPK[i].d)SPK.splice(i,1);spkI.count=n;if(n){spkI.instanceMatrix.needsUpdate=true;spkI.instanceColor.needsUpdate=true;}}
const wpCol=()=>{const w=G.weapon;return w&&w.effect?EFFECTS[w.effect].color:w&&w.rarity?RARITY[w.rarity].hex:0xffc870;};
const _heImp=hitEnemy;
hitEnemy=function(e,base,dir,o){o=o||{};const h0=e?e.hp:0,was=e&&e.dead,b0=e?e.blockN:0;AU.px=e?e.x:null;let r;try{r=_heImp.apply(this,arguments);}finally{AU.px=null;}
  if(!r||was||G.scene!=='tower'||MP.ghost)return r;const d=h0-e.hp;if(!(d>0)||o.card||o.env&&!o.melee)return r;
  const par=e.type==='knight'&&e.blockN!==b0,heavy=(o.hs||0)>=0.4||o.kb>=9,crit=d>=base*1.7,y=e.y+Math.min(e.h*.6,1.9),x=e.x-dir*e.w*.22;
  if(o.melee||d>e.maxHp*.12){impact(x,y,dir,par?0xdfe5ec:wpCol(),(crit?2.9:heavy?2.3:1.45)*(e.type==='boss'?1.25:1),crit);
    if(par||METAL.has(e.type==='boss'?e.arch:e.type))sparks(x,y,par?-dir:dir,par?9:crit?10:5,0xffc65a,13);else if(crit)sparks(x,y,dir,6,wpCol(),12);
    if(crit||heavy)flashLight(x,y,wpCol(),crit?1.5:.9,.16);
    if(heavy&&e.y<.3)for(const s of [-1,1])for(let i=0;i<3;i++)_buAtm(e.x+s*(.4+i*.35),.06,0xb9ad98,2,2.2,.9,.5);}
  return r;};
// schivata: striscia d'aria; atterraggio pesante: anello di polvere a terra
let impAir=0;
function moveFx(dt){if(G.scene!=='tower'||G.state!=='play')return;
  if(!P.onGround)impAir=Math.max(impAir,-P.vy);else if(impAir>0){if(impAir>15){const k=Math.min(1,impAir/30);for(let i=0;i<8;i++){const a=i/8*TAU;_buAtm(P.x+Math.cos(a)*.3,P.y+.05,0xb9ad98,1,3+k*3,.25,.35);}}impAir=0;}
  if(P.dashT>0&&P.dashN!==moveFx.n){moveFx.n=P.dashN;for(let i=0;i<6;i++)SPK.push({x:P.x-P.face*rand(.2,1.6),y:P.y+rand(.2,1.9),z:rand(-.4,.5),vx:P.face*rand(9,16),vy:0,t:0,d:rand(.12,.24),c:0x9ff5ec});}}
const _upImp=update;update=function(dt){_upImp(dt);moveFx(dt);};
const _ucImp=updCamera;updCamera=function(dt){_ucImp(dt);impTick(dt);spkTick(dt);};
