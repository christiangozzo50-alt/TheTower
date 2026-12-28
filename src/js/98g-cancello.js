
/* =========================================================
   IL CANCELLO D'USCITA
   La scala non è più a vista: davanti c'è il muro della torre, con una finestrella ad arco e le sbarre.
   Passato il cancello l'eroe sparisce dietro il muro e lo si intravede salire, controluce, alla luce della torcia.
   Il muro usa la stessa pietra della zona (wallMat). Niente luci vere in più: il loro numero non deve cambiare.
   ========================================================= */
(function(){const g=new THREE.Group();towerG.add(g);const Z=1.72,X0=GATE_X+.40,X1=HALF+.2,wx=28.35,r=.82,y0=2.30,ys=4.10;      // centro, mezza larghezza, davanzale, inizio dell'arco
  const s=new THREE.Shape();s.moveTo(X0,-.2);s.lineTo(X1,-.2);s.lineTo(X1,CEIL+1);s.lineTo(X0,CEIL+1);s.lineTo(X0,-.2);
  const h=new THREE.Path();h.moveTo(wx-r,y0);h.lineTo(wx-r,ys);h.absarc(wx,ys,r,Math.PI,0,true);h.lineTo(wx+r,y0);h.lineTo(wx-r,y0);s.holes.push(h);
  const muro=mesh(new THREE.ShapeGeometry(s,18),wallMat,0,0,Z,g,true);muro.receiveShadow=true;
  const [gc,gq]=cv(64,64),gr=gq.createRadialGradient(32,32,2,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.45,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');gq.fillStyle=gr;gq.fillRect(0,0,64,64);const sfuma=new THREE.CanvasTexture(gc);
  const add=(o,c)=>{const m=new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthWrite:false,blending:THREE.AdditiveBlending,map:sfuma,fog:false});m.userData.keep=true;return m;};
  // spessore del muro dentro l'apertura, cornice di conci, davanzale
  const f=new THREE.Group();g.add(f);const dentro=toon(0x241c18);for(const k of [-1,1])mesh(new THREE.BoxGeometry(.10,ys-y0,.55),dentro,wx+k*(r+.04),(y0+ys)/2,Z-.28,f,true);
  for(const k of [-1,1])for(let i=0;i<4;i++)mesh(rbox(i%2?.30:.42,.44,.30,.05),stoneMat,wx+k*(r+(i%2?.13:.19)),y0+.22+i*.45,Z+.06,f);
  for(let i=0;i<7;i++){const a=Math.PI*(i+.5)/7,q=mesh(rbox(.36,i===3?.50:.40,i===3?.38:.30,.05),stoneMat,wx+Math.cos(a)*(r+.18),ys+Math.sin(a)*(r+.18),Z+.06,f);q.rotation.z=a-Math.PI/2;}
  mesh(rbox(r*2+.95,.24,.52,.06),stoneMat,wx,y0-.10,Z+.12,f);
  // sbarre sottili
  for(const x of [-.40,0,.40])mesh(new THREE.CylinderGeometry(.035,.035,ys-y0+Math.sqrt(r*r-x*x),8),iron,wx+x,(y0+ys+Math.sqrt(r*r-x*x))/2,Z-.02,f);mesh(rbox(r*2,.07,.07,.02),iron,wx,3.55,Z-.02,f);
  // zoccolo e marcapiano: il muro continua il cancello
  mesh(rbox(X1-X0,.42,.34,.06),stoneMat,(X0+X1)/2,.20,Z+.08,f);mesh(rbox(X1-X0,.30,.34,.06),stoneMat,(X0+X1)/2,6.25,Z+.06,f);
  // luce di torcia: dietro l'eroe, e un alone tenue sul muro e a terra
  const L=[[mesh(new THREE.PlaneGeometry(8.5,7.5),add(1,0xffa040),wx+.8,3.9,-3.0,g,true),1],[mesh(new THREE.PlaneGeometry(4.6,4.8),add(.30,0xffa850),wx,3.6,Z+.02,g,true),.30],[mesh(new THREE.PlaneGeometry(4.6,2.4),add(.30,0xffa850),wx-.2,.03,2.95,g,true),.30]];L[2][0].rotation.x=-Math.PI/2;
  try{optMerge(f,{});}catch(e){}
  const _upCa=updCamera;updCamera=function(dt){_upCa(dt);if(!towerG.visible||G.scene!=='tower')return;const t=G.time,k=.90+.07*Math.sin(t*9.1)+.05*Math.sin(t*14.3);for(const [m,o] of L)m.material.opacity=o*k;};
})();
