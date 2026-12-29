
/* =========================================================
   LE COMPARSE DEGLI ALTRI DODICI EROI (motore, primi tre e come si scrive una voce: 98v-comparse.js)
   ========================================================= */
const cmGr=c=>({map:cmTex(),color:c,transparent:true,depthWrite:false,fog:false});let cmTx=null;
function cmTex(){if(!cmTx){cmTx=slTex(64,64,(g,w,h)=>{const q=g.createRadialGradient(w/2,h/2,2,w/2,h/2,w/2);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.5,'rgba(255,255,255,.62)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);});cmTx.userData.tieni=true;}return cmTx;}
// nuvola di fumo: sbuffi morbidi che si allargano e svaniscono
function cmFumo(x,y,z,c,n,r,dur){for(let i=0;i<n;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({...cmGr(c),opacity:.9})),a=i/n*TAU+rand(-.3,.3),d=rand(.3,1)*r,h=rand(.1,1)*r*1.3;s.layers.enable(0);fxAdd(s,(dur||.9)*rand(.7,1.1),(m,k)=>{const e=1-Math.pow(1-k,3);m.position.set(x+Math.cos(a)*d*e,y+h*e+k*.35,z+Math.sin(a)*d*.6*e+.2);m.scale.setScalar(r*(.5+1.1*e));m.material.opacity=.85*(1-k*k);},true);}}
const cmAtterra=(c,f,p)=>{sfx(f>.5?'slam':'land');cmScuote(f);fxRing(cmX,cmY+.05,cmZ,c,1.4+f*2,.55);burst(cmX,cmY+.1,p||0xb9ad98,Math.round(6+f*30),2+f*6,1.4,.7,cmZ);};
const cmPalla=(g,r,c,luce)=>{const m=mesh(sph(r,14,10),luce?new THREE.MeshBasicMaterial({color:c,fog:false}):mat(c,{roughness:.7}),0,0,0,g,true);return m;};
const cmMano=(i,v)=>{const a=hero.arms[i];a.wr.getWorldPosition(v||vtmp);return v||vtmp;};
// lampo bianco breve sullo schermo: uno solo, e mai con gli effetti calmi
const cmLampo=k=>{if(SETTINGS.calm||reduced)return;const d=document.createElement('div');d.style.cssText=`position:fixed;inset:0;background:#e8f0ff;opacity:${k||.5};pointer-events:none;z-index:30;transition:opacity .28s`;document.body.appendChild(d);requestAnimationFrame(()=>requestAnimationFrame(()=>{d.style.opacity=0;}));setTimeout(()=>d.remove(),400);};

// corre fuori dalla casa lunga, salta e spacca la pedana
CMPD.berserker={taglio:1.05,fasi:[.28,.12,.75,.80],passo:1.05,clip:'corsa',ritmo:.40,
  via:t=>t<1.05?[cmV(t,[[0,.5,'dritto'],[1.05,0]]),-.36,-6.4+4.3*t,-.06]:[0,cmV(t,[[1.05,1.25],[1.13,1.45],[1.33,0]]),cmV(t,[[1.05,-1.3,'dritto'],[1.33,0]]),cmV(t,[[1.4,.10],[2.2,.36]])],
  cam:t=>[-.7+.2*t,.50,2.3-.1*t,.05,1.55+.25*t,-3.2],
  sempre(t){const h=hero.root.position;if(t<1.05&&Math.random()<.18)burst(h.x+rand(-.3,.3),h.y+.6,0xe4ecff,1,1.6,1.6,.4,h.z);},
  fatti:[[.05,()=>sfx('roar')],[.22,()=>sfx('land')],[.42,()=>{sfx('land');cmScuote(.2);}],[.62,()=>{sfx('land');cmScuote(.24);}],[.82,()=>{sfx('land');cmScuote(.28);}],[1.08,()=>sfx('heavy')],[1.34,()=>{cmAtterra(0xff7a4a,.8,0xc8d4ea);sfx('boom');fxSpikes(cmX,cmY,cmZ+.35,0x9ab0d0,9,1.15,.9,1.1);}],[2.02,()=>{sfx('roar');cmScuote(.35);fxRing(cmX,cmY+1.5,cmZ,0xff6a3a,2.6,.6,true,0);}]]};
// capriola altissima contro il cielo
CMPD.lanciere={taglio:1.15,fasi:[1.15,.14,.66,1.05],
  via:t=>t<1.15?[cmV(t,[[0,-1.3,'dritto'],[1.15,.2]]),cmV(t,[[0,1.6],[.62,4.5],[1.15,2.6]]),cmV(t,[[0,-2.6,'dritto'],[1.15,.0]]),.35,cmV(t,[[.10,0],[1.02,TAU]])]:[0,cmV(t,[[1.15,2.8,'cade'],[1.29,0]]),0,.38],
  cam:t=>[1.5-.3*t,.35,5.2,-.4+.5*t,cmV(t,[[0,3.0],[.62,4.9],[1.15,3.9]]),-1.2,34],cielo:5,
  fatti:[[.03,()=>sfx('jump')],[.45,()=>sfx('swing')],[.85,()=>sfx('swing')],[1.29,()=>cmAtterra(0xffd27a,.55,0xe0c890)],[2.05,()=>sfx('swing')],[2.3,()=>sfx('swing')],[2.88,()=>{sfx('block');cmScuote(.2);burst(cmX-.35,cmY+.05,0xffe2b0,10,3,1,.6,cmZ+.2);}]]};
// salta fra gli alberi scoccando tre frecce verso terra
const cmFreccia=(x,z)=>{sfx('arrow');const h=hero.root.position;fxShot([h.x+.1,h.y+1.0,h.z+.5],[cmX+x,cmY-.1,cmZ+z],0xd8ff9a,.16,.32,()=>{sfx('stab');burst(cmX+x,cmY,0xc8f08a,8,3,1.2,.5,cmZ+z);});};
CMPD.arciere={taglio:1.15,fasi:[1.15,.18,.62,1.05],
  via:t=>t<1.15?[cmV(t,[[0,-1.7,'dritto'],[1.15,1.1]]),cmV(t,[[0,3.0],[.55,3.6],[1.15,2.4]]),-.6,.55]:[cmV(t,[[1.15,.7],[1.33,0]]),cmV(t,[[1.15,2.0,'cade'],[1.33,0]]),0,cmV(t,[[1.15,.55-TAU*.5],[1.75,.10]])],
  cam:t=>[.4,.30,4.6,cmV(t,[[0,-1.1],[1.15,.6]]),cmV(t,[[0,3.6],[.55,4.0],[1.15,3.2]]),-.8,36],cielo:3,
  sempre(t){if(t<1.3&&Math.random()<.14){const h=hero.root.position;burst(h.x+rand(-.4,.4),h.y+rand(.4,1.8),Math.random()<.5?0x8fd060:0x5ca044,1,.8,.6,.15,h.z);}},
  fatti:[[.02,()=>sfx('jump')],[.29,()=>cmFreccia(-1.0,1.0)],[.53,()=>cmFreccia(.1,1.3)],[.75,()=>cmFreccia(1.0,.9)],[1.33,()=>{cmAtterra(0x9ae060,.32,0x9ac070);burst(cmX,cmY+.3,0x7cc050,16,4,2,.25,cmZ);}],[2.1,()=>sfx('equip')],[2.52,()=>{cmMano(0);fxRing(vtmp.x,vtmp.y,vtmp.z+.1,0xe8ffb0,.6,.35,true,0);}]]};
// un cristallo che cresce, poi va in pezzi
CMPD.criomante={taglio:1.15,fasi:[1.15,.35,.65,.85],via:t=>[0,0,0,cmV(t,[[0,.1],[3,.34]])],nascosto:t=>t<.45,
  cam:t=>[cmV(t,[[0,-1.5],[1.15,1.0]]),.10,2.9,0,1.45,0],
  cose(g){const M=new THREE.MeshStandardMaterial({color:0xa8e0ff,emissive:0x3a86c8,emissiveIntensity:.25,transparent:true,opacity:.34,roughness:.2,flatShading:true,depthWrite:false}),L=[[0,0,2.75,.62,0,0],[-.52,.12,1.5,.26,.22,.0],[.56,.05,1.75,.30,-.24,.05],[.12,.50,1.05,.22,-.05,.3],[-.30,-.38,1.9,.30,.12,-.15],[.38,-.40,1.5,.26,-.15,-.2]].map(([x,z,h,r,rz,rx],i)=>{const q=new THREE.CylinderGeometry(r*.55,r,h*.78,6);q.translate(0,h*.39,0);const c=new THREE.ConeGeometry(r*.55,h*.22,6);c.translate(0,h*.89,0);const o=new THREE.Group();for(const w of [q,c])mesh(w,M,0,0,0,o,true);o.position.set(x,-.05,z);o.rotation.set(rx,i,rz);g.add(o);return o;});
    return t=>L.forEach((o,i)=>{const k=clamp((t-.05-i*.07)/.5,0,1);o.visible=t<1.5&&k>0;o.scale.set(.4+.6*k,easeOutBack(k),.4+.6*k);if(t>1.2)o.position.x+=Math.sin(t*90+i)*.006;});},
  sempre(t){if(Math.random()<.10)burst(cmX+rand(-1.2,1.2),cmY+rand(1.6,3),0xe8f6ff,1,.4,0,-.05,cmZ+rand(-.5,.6));},
  fatti:[[.05,()=>{sfx('ability');fxRing(cmX,cmY+.05,cmZ,0x9adfff,2.4,.7);fxSpikes(cmX,cmY,cmZ,0x9adfff,9,1.5,.7,1.4);}],[.35,()=>sfx('block')],[1.3,()=>sfx('block')],[1.5,()=>{sfx('boom');sfx('crit');cmScuote(.45);fxRing(cmX,cmY+1.4,cmZ,0xd8f4ff,2.8,.5,true,0);fxRing(cmX,cmY+.05,cmZ,0x9adfff,3,.6);burst(cmX,cmY+1.4,0xbfeaff,30,7,2,.6,cmZ-.3);burst(cmX,cmY+1.4,0xffffff,8,5,2,.5,cmZ-.2);}]]};
// un fulmine lo deposita sulla pedana
const cmFulmine=(...a)=>{const b=burst;burst=()=>{};try{lightning(...a);}finally{burst=b;}};   // senza le scintille gialle
const cmSaetta=(x,k)=>{cmFulmine(cmX+x+rand(-1.2,1.2),cmY+7,cmX+x,cmY,cmZ);cmFulmine(cmX+x+rand(-.8,.8),cmY+7,cmX+x,cmY,cmZ+.1);sfx('zap');cmScuote(k);burst(cmX+x,cmY+.1,0xd8ecff,10,5,2,.5,cmZ);};
const cmArchi=(p,d)=>{if(Math.random()<p){const a=cmMano(0,new THREE.Vector3()),b=cmMano(1,new THREE.Vector3());cmFulmine(a.x,a.y,b.x,b.y,(a.z+b.z)/2+.05);}};
CMPD.tempesta={taglio:1.15,fasi:[.12,.62,.48,.63],passo:1.15,via:t=>[0,0,0,cmV(t,[[1.15,.05],[2.6,.32]])],nascosto:t=>t<1.13,
  cam:t=>[-1.4+.25*t,.10,3.6-.3*t,.05,2.6-.5*t,-.6,42],
  cose(g){const l=mesh(new THREE.CylinderGeometry(.10,.34,8,10,1,true),new THREE.MeshBasicMaterial({color:0xe4f0ff,transparent:true,opacity:0,depthWrite:false,fog:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}),0,4,0,g,true);return t=>{const k=t>1.08&&t<1.45?1-(t-1.08)/.37:0;l.material.opacity=k*.9;l.scale.set(.4+k*1.2,1,.4+k*1.2);};},
  sempre(t){if(t>1.2&&t<2.9)cmArchi(t<2.2?.05:.16);if(t>1.15&&t<2&&Math.random()<.12)burst(cmX+rand(-.6,.6),cmY+rand(0,1),0xbfe0ff,1,2,.6,.2,cmZ+.2);},
  fatti:[[.18,()=>cmSaetta(-1.5,.2)],[.55,()=>cmSaetta(1.4,.25)],[.85,()=>cmSaetta(-.5,.3)],[1.10,()=>{cmLampo(.5);cmSaetta(0,.7);sfx('boom');fxRing(cmX,cmY+.05,cmZ,0xbfe0ff,3,.6);}],[2.35,()=>sfx('zap')],[2.62,()=>{sfx('orb');cmScuote(.15);}]]};
// arriva da orso e torna uomo
CMPD.druido={taglio:1.15,fasi:[.75,.35,.30,.45],passo:1.15,orso:1.2,
  via:t=>t<1.15?[cmV(t,[[0,-.4,'dritto'],[1.15,0]]),-.42,-4.9+2.0*t,.0]:[0,0,cmV(t,[[1.15,-.3],[1.6,0]]),cmV(t,[[1.15,.05],[2.4,.34]])],
  cam:t=>[.8-.3*t,.42,2.4-.1*t,0,1.10+.1*t,-3.0],
  serve:()=>{cvCarica('orso');return !!CV_PAL.orso;},
  cose(){if(bearM&&!bearM.userData.orso){scene.remove(bearM);bearM=null;}if(!bearM)bearM=orsoCrea();bearM.userData.pt=1;CMP.orsoV=1.75;CMP.orsoA=null;CMP.fine=()=>{CMP.orsoV=null;if(bearM){bearM.userData.pt=0;bearM.visible=false;}if(hero)hero.root.scale.setScalar(1);};return t=>{if(t>1.15){CMP.orsoV=0;const A=CMP.orsoA||(CMP.orsoA={wind:.30,act:3,rec:.3,t:0});A.t=t-1.15;}};},
  sempre(t){if(!bearM)return;bearM.position.copy(hero.root.position);if(t>1.3&&t<2.2&&Math.random()<.35){const a=Math.random()*TAU;burst(cmX+Math.cos(a)*.9,cmY+rand(.2,1.8),Math.random()<.5?0x7fe08a:0x5fae4a,1,1,1.4,-.1,cmZ+Math.sin(a)*.5);}},
  fatti:[[.33,()=>{sfx('land');cmScuote(.25);}],[.66,()=>{sfx('land');cmScuote(.28);}],[.99,()=>{sfx('land');cmScuote(.3);}],[1.28,()=>{sfx('roar');cmScuote(.4);}],[1.85,()=>{sfx('ability');fxRing(cmX,cmY+.05,cmZ,0x7fe08a,2.8,.7);burst(cmX,cmY+1,0x7fe08a,30,5,2,.15,cmZ);}]]};
// medita sospeso fra sfere di luce, poi scende
CMPD.monaco={taglio:1.15,fasi:[1.15,.50,.45,.90],
  via:t=>[0,cmV(t,[[0,1.15],[1.15,1.35],[1.65,0]]),0,cmV(t,[[0,-.35],[1.15,.15],[2.2,.34]])],
  cam:t=>[-.9+.7*t,-.25,3.0,0,cmV(t,[[0,1.95],[1.15,2.15]]),0,44],
  cose(g){const L=[];for(let i=0;i<9;i++){const m=cmPalla(g,.055,0xffd27a,true),s=new THREE.Sprite(new THREE.SpriteMaterial({...cmGr(0xffa840),opacity:.7,blending:THREE.AdditiveBlending}));s.scale.setScalar(.38);m.add(s);L.push(m);}return t=>L.forEach((m,i)=>{const a=t*2.4+i/9*TAU,k=t<1.5?1:Math.max(0,1-(t-1.5)/1.2),r=1.05*(t<1.5?Math.min(1,.3+t*1.2):.1+.9*k);m.position.set(Math.cos(a)*r,2.0-(t>1.15?Math.min(.75,(t-1.15)*1.2):0)+Math.sin(a*2+i)*.12,Math.sin(a)*r);m.visible=k>.02;m.scale.setScalar(.3+.7*k);});},
  fatti:[[.05,()=>sfx('runa')],[1.2,()=>sfx('jump')],[1.65,()=>cmAtterra(0xffc060,.32,0xe8dcc0)],[2.1,()=>{sfx('thrust');fxRing(cmX,cmY+1.3,cmZ+.2,0xffd27a,1.5,.4,true,0);}],[2.72,()=>sfx('runa')]]};
// tre salti davanti alla luna rossa, poi una nuvola di fumo
CMPD.ninja={taglio:1.15,fasi:[1.15,.15,.70,1.0],
  via(t){if(t<1.15){const n=Math.min(2,Math.floor(t/.38)),k=(t-n*.38)/.38,d=n%2?-1:1;return [d*(-2.6+5.2*k),[3.9,3.0,3.5][n]+Math.sin(k*Math.PI)*.55,0,d*1.35];}return [0,0,0,cmV(t,[[1.15,.1],[2.6,.38]])];},nascosto:t=>t>1.13&&t<1.26,
  cam:t=>[-2.23,-.12,6,0,4.35,0,25],cielo:9,
  sempre(t,dt){if(t<1.15&&(CMP.gh=(CMP.gh||0)+dt)>.045){CMP.gh=0;spawnGhost(0xff4a4a);}},
  fatti:[[.02,()=>sfx('dash')],[.38,()=>sfx('dash')],[.76,()=>sfx('dash')],[1.15,()=>{sfx('dash');sfx('land');cmFumo(cmX,cmY,cmZ,0x9a96a8,14,1.15,1.1);cmFumo(cmX,cmY,cmZ+.2,0x5c5870,8,.8,.8);cmScuote(.25);}],[2.35,()=>sfx('equip')],[2.9,()=>{fxRing(cmX,cmY+1.4,cmZ+.4,0xff5a4a,.7,.35,true,0);sfx('stab');}]]};
// in ginocchio fra i petali; un taglio solo
CMPD.samurai={taglio:1.15,fasi:[1.15,.13,.72,1.0],via:t=>[0,0,cmV(t,[[1.15,-.25],[1.28,0]]),cmV(t,[[0,.55],[1.15,.45],[1.28,.12],[2.3,.34]])],
  cam:t=>[.95-.25*t,.25,1.9-.35*t,.0,.62+.10*t,0],
  cose(g){const m=mesh(new THREE.PlaneGeometry(5.6,.16),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0,depthWrite:false,fog:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}),0,1.25,1.0,g,true);m.rotation.z=.36;return t=>{const k=t>1.2&&t<1.62?(t-1.2)/.42:-1;m.visible=k>=0;if(k>=0){m.material.opacity=1-k;m.scale.set(Math.min(1,k*6),1-k*.85,1);}};},
  sempre(t){if(Math.random()<(t<1.15?.3:.10))burst(cmX+rand(-1.4,1.4),cmY+rand(1.4,2.6),Math.random()<.6?0xffc2d6:0xf490b4,1,.4,-.1,.06,cmZ+rand(-.6,.8));},
  fatti:[[.1,()=>sfx('runa')],[.98,()=>sfx('equip')],[1.2,()=>{sfx('slash');sfx('crit');cmScuote(.4);}],[1.30,()=>{burst(cmX,cmY+1.3,0xffc2d6,34,6,1.4,.15,cmZ+.4);burst(cmX,cmY+1.3,0xffffff,10,7,1,.1,cmZ+.5);}],[2.55,()=>{sfx('swing');}]]};
// scende dalla luce con le ali aperte
CMPD.paladino={taglio:1.15,fasi:[1.15,.60,.55,.70],
  via:t=>[0,t<1.15?cmV(t,[[0,4.3,'dritto'],[1.15,2.5]]):cmV(t,[[1.15,1.5],[1.80,0]]),0,cmV(t,[[0,-.2],[1.15,.1],[2.6,.34]])],
  cam:t=>[-.8+.4*t,-.10,3.7,0,cmV(t,[[0,4.5,'dritto'],[1.15,3.2]]),0,42],cielo:4,
  cose(g){const tx=slTex(256,256,(c,w,h)=>{for(let f=0;f<3;f++){const n=[11,9,7][f];for(let i=0;i<n;i++){const a=-1.25+i/(n-1)*(1.75-f*.25),l=w*(.92-f*.24)*(.72+.28*Math.sin(i/(n-1)*Math.PI*.9+.35));c.save();c.translate(8,h*.62);c.rotate(a);c.fillStyle=['#d8983a','#ecc678','#fbeccc'][f];c.strokeStyle='rgba(190,120,30,.55)';c.lineWidth=2;c.beginPath();c.moveTo(0,-5);c.quadraticCurveTo(l*.6,-15+f*2,l,0);c.quadraticCurveTo(l*.6,13-f*2,0,6);c.fill();c.stroke();c.restore();}}});
    const W=[-1,1].map(s=>{const q=new THREE.PlaneGeometry(2.7,2.7);q.translate(1.35,.55,0);const p=new THREE.Group(),m=mesh(q,new THREE.MeshBasicMaterial({color:0xa8a4a0,map:s<0?tx:tx.clone(),transparent:true,opacity:.95,alphaTest:.05,side:THREE.DoubleSide,depthWrite:false,fog:false}),0,0,0,p,true);m.material.map.needsUpdate=true;p.scale.x=s;g.add(p);return [p,s];}),
      r=mesh(new THREE.CylinderGeometry(.5,1.5,9,20,1,true),new THREE.MeshBasicMaterial({color:0xffe0a0,transparent:true,opacity:.05,depthWrite:false,fog:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}),0,4.4,0,g,true);
    return t=>{const h=hero.root.position,k=t<1.7?1:Math.max(0,1-(t-1.7)/.5);r.material.opacity=.05*(t<1.8?1:Math.max(0,1-(t-1.8)));for(const [p,s] of W){p.position.set(h.x-cmX+s*.06,h.y-cmY+1.42-(t>1.6?Math.min(.45,(t-1.6)*1.0):0),h.z-cmZ-.24);p.rotation.y=(t<1.75?.15+.30*Math.sin(t*7):.15+(t-1.75)*1.6)*-s*-1;p.scale.set(s*(.35+.65*k),.6+.4*k,1);p.children[0].material.opacity=.95*k;p.visible=k>0;}};},
  sempre(t){const h=hero.root.position;if(t<2.4&&Math.random()<.14)burst(h.x+rand(-1.3,1.3),h.y+rand(.8,2),Math.random()<.5?0xffe9b0:0xffffff,1,.4,-.2,.05,h.z+rand(-.3,.3));},
  fatti:[[.03,()=>sfx('lvl')],[.7,()=>sfx('swing')],[1.80,()=>{cmAtterra(0xffd27a,.42,0xd8c8a8);}],[2.7,()=>{sfx('block');cmScuote(.22);}]]};
// esce da un portale di stelle; i pianeti gli tornano in mano
CMPD.astromante={taglio:1.15,fasi:[1.15,.55,.55,.75],
  via:t=>[0,t<1.15?cmV(t,[[0,4.6],[1.15,2.3]]):cmV(t,[[1.15,1.35],[2.25,0]]),0,t<1.15?cmV(t,[[0,-2.6],[1.15,-.2]]):cmV(t,[[1.15,-.2],[2.4,.32]])],nascosto:t=>t<.12,
  cam:t=>[.9-.5*t,-.05,3.8,0,cmV(t,[[0,4.3],[1.15,3.1]]),0,44],cielo:4,
  cose(g){const tx=slTex(256,256,(c,w,h)=>{const q=w/2,R=luRnd(5);c.translate(q,q);const G_=c.createRadialGradient(0,0,4,0,0,q);G_.addColorStop(0,'#05030f');G_.addColorStop(.42,'#241052');G_.addColorStop(.72,'#a05ad8');G_.addColorStop(.88,'#ffe0ff');G_.addColorStop(1,'rgba(160,120,255,0)');c.fillStyle=G_;c.beginPath();c.arc(0,0,q,0,TAU);c.fill();c.strokeStyle='rgba(255,230,255,.55)';c.lineWidth=3;for(let k=0;k<5;k++){c.beginPath();for(let i=0;i<40;i++){const a=k/5*TAU+i*.10,r=q*(.12+i*.02);c.lineTo(Math.cos(a)*r,Math.sin(a)*r);}c.stroke();}c.fillStyle='#fff';for(let i=0;i<60;i++){const a=R()*TAU,r=q*R()*.8;c.fillRect(Math.cos(a)*r,Math.sin(a)*r,2,2);}}),
      p=mesh(new THREE.CircleGeometry(1.7,40),new THREE.MeshBasicMaterial({map:tx,transparent:true,depthWrite:false,fog:false,side:THREE.DoubleSide}),0,6.1,-.1,g,true);p.rotation.x=Math.PI/2+.25;
    const L=[[.13,0xe08ab0],[.18,0x6aa8e8],[.10,0xd4cce8],[.15,0xe0ae52],[.12,0xa85a9a]].map(([r,c],i)=>{const m=cmPalla(g,r,c);if(i===3){const a=mesh(new THREE.TorusGeometry(r*1.75,.018,5,24),new THREE.MeshBasicMaterial({color:0xffe9a0,fog:false}),0,0,0,m,true);a.rotation.x=1.2;}m.material.emissive&&(m.material.emissive.setHex(c),m.material.emissiveIntensity=.35);return m;});
    return (t,dt)=>{p.rotation.z+=dt*2.4;const k=t<.3?t/.3:t<1.0?1:Math.max(0,1-(t-1.0)/.4);p.scale.setScalar(Math.max(.001,k));p.visible=k>0;const h=hero.root.position,m0=cmMano(0,new THREE.Vector3());L.forEach((m,i)=>{const a=t*3+i/5*TAU,q=clamp((t-2.2-i*.05)/.5,0,1),e=q*q*(3-2*q),r=(1.0+.12*i)*Math.min(1,Math.max(0,t-.25)*2);m.visible=t>.3&&q<1;m.position.set(lerp(h.x-cmX+Math.cos(a)*r,m0.x-cmX,e),lerp(h.y-cmY+1.15+Math.sin(a+i)*.30,m0.y-cmY+.1,e),lerp(h.z-cmZ+Math.sin(a)*r,m0.z-cmZ,e));m.scale.setScalar(1-e*.7);});};},
  sempre(t){if(Math.random()<.09){const h=hero.root.position;burst(h.x+rand(-1,1),h.y+rand(0,2),[0xffe9a0,0xc8b8ff,0xffc0e4][Math.random()*3|0],1,.3,.2,-.02,h.z);}},
  fatti:[[.03,()=>{sfx('runa');sfx('orb');}],[2.25,()=>{sfx('land');fxRing(cmX,cmY+.05,cmZ,0xc8a8ff,2.2,.6);}],[2.86,()=>{sfx('lvl');cmMano(0);fxRing(vtmp.x,vtmp.y+.1,vtmp.z+.1,0xffe9a0,1.1,.45,true,0);burst(vtmp.x,vtmp.y+.1,0xffe9a0,12,3,1,0,vtmp.z);}]]};
// esce dalla pedana come da una tomba
CMPD.negromante={taglio:1.15,fasi:[1.15,.40,.60,.85],
  via:t=>[0,cmV(t,[[0,-2.35],[.22,-1.75],[.42,-1.75],[.68,-1.25],[.86,-1.25],[1.15,-.72],[1.34,-.72],[1.62,0]]),0,cmV(t,[[0,-.25],[1.15,.05],[2.4,.32]])],
  cam:t=>[-.75+.3*t,.12,2.7-.1*t,0,.75+.55*t,0],
  cose(g){const l=mesh(new THREE.CircleGeometry(.95,36),new THREE.MeshBasicMaterial({...cmGr(0x8dff6e),opacity:0,blending:THREE.AdditiveBlending}),0,.05,0,g,true);l.rotation.x=-Math.PI/2;const L=[];for(let i=0;i<6;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({...cmGr(i%2?0x8dff6e:0xc8ffb0),opacity:.9,blending:THREE.AdditiveBlending}));s.scale.set(.22,.34,1);g.add(s);L.push(s);}
    return t=>{l.material.opacity=t<1.7?Math.min(1,t*2)*(.75+.2*Math.sin(t*22)):Math.max(0,.9-(t-1.7)*1.4);L.forEach((s,i)=>{const k=clamp((t-.3-i*.1)/.4,0,1)*(t>2.4?Math.max(0,1-(t-2.4)/.6):1),a=t*2.2+i/6*TAU;s.position.set(Math.cos(a)*(1.0+.15*Math.sin(t*3+i)),.5+i*.25+Math.sin(t*2.5+i)*.18,Math.sin(a)*.9);s.material.opacity=.9*k;});};},
  sempre(t){if(t<1.8&&Math.random()<.2)burst(cmX+rand(-.7,.7),cmY+.1,Math.random()<.5?0x8dff6e:0x6a7060,1,1.2,2,.3,cmZ+rand(-.3,.6));},
  fatti:[[.03,()=>{sfx('bones');cmScuote(.3);fxSpikes(cmX,cmY,cmZ,0x5a6a58,10,1.1,.5,1.3);}],[.45,()=>{sfx('bones');cmScuote(.25);}],[.88,()=>{sfx('bones');cmScuote(.25);}],[1.36,()=>sfx('gate')],[1.62,()=>{sfx('land');fxRing(cmX,cmY+.05,cmZ,0x8dff6e,2.6,.7);}],[2.05,()=>sfx('swing')],[2.35,()=>sfx('swing')],[2.8,()=>{sfx('roar');}]]};
// durante il filmato l'orso cammina e si alza coi tempi della scena
const _opCm=orsoPosa;orsoPosa=function(B,g,dt,v,A){return CMP.film&&CMP.orsoV!=null?_opCm(B,g,dt,CMP.orsoV,CMP.orsoA):_opCm.apply(this,arguments);};
