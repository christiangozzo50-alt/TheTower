
/* =========================================================
   MINIATURE DELL'EQUIPAGGIAMENTO: elmo, guanti e corazza si vedono come sono davvero,
   nello stile del tuo eroe attuale (con la sua skin), da soli e inquadrati al centro.
   Una miniatura per eroe+skin+pezzo+rarità, poi resta in memoria.
   ========================================================= */
const GTH={};
const gearKey=o=>{const c=G.cls;return `${c.id}|${skinOf(c.id)}|${typeof varOf==='function'?varOf(c.id)||'':''}|${o.slot}|${o.rarity|0}`;};
function gearThumbReal(o){const c=G.cls;if(!c||!o||!o.slot)return '';
  const key=gearKey(o);if(GTH[key]!=null)return GTH[key];
  if(EV.on&&o.slot==='guanti')return '';      // il guanto da solo si vede meglio: lo disegna gearModel
  let url='';
  try{const R=buildHero(c);poseShop(R,c);gearBuild(R,c,{[o.slot]:{rarity:o.rarity|0,slot:o.slot}});
    if(R.vero&&o.slot==='corazza')R.arms.forEach((a,i)=>{a.sh.rotation.set(.05,0,(i?1:-1)*.30);a.el.rotation.set(0,0,0);});if(R.vero){R.torso.rotation.set(0,0,0);R.chest.rotation.set(0,0,0);R.head.rotation.set(0,0,0);}
    R.root.rotation.y=o.slot==='guanti'?0.9:o.slot==='corazza'?.38:.5;if(R.vero&&o.slot==='elmo')R.root.rotation.x=.42;R.root.updateMatrixWorld(true);
    const parts=(R.gearObjs||[]).filter(g=>g.parent),show=o.slot==='guanti'?parts.slice(0,1):parts;
    // si vede solo il pezzo: il corpo dell'eroe (e il secondo guanto) si nascondono
    R.root.traverse(m=>{if(!m.isMesh&&!m.isPoints)return;let keep=false;for(let p=m;p;p=p.parent)if(show.includes(p)){keep=true;break;}m.visible=keep;});
    const box=new THREE.Box3(),v=new THREE.Vector3();for(const g of show)g.traverse(m=>{if(!m.isMesh||m.material===OUT)return;
      if(m.isSkinnedMesh){m.skeleton.update();const q=m.geometry.attributes.position;for(let i=0;i<q.count;i+=5){v.fromBufferAttribute(q,i);m.boneTransform(i,v);box.expandByPoint(v.applyMatrix4(m.matrixWorld));}}else box.expandByObject(m);});      // la pelle segue le ossa: si misura dov'è davvero
    if(box.isEmpty())box.setFromObject(R.root);
    const ctr=box.getCenter(new THREE.Vector3()),sz=box.getSize(new THREE.Vector3());
    const h=Math.max(sz.y,sz.x)*1.18;
    url=psURL(psShot(R.root,80,80,{cx:ctr.x,cy:ctr.y,h:Math.max(0.45,h),dist:7,oy:0.05},false));disposeObj(R.root);}
  catch(e){console.warn('miniatura armatura',e);url='';}
  return GTH[key]=url;}
const _thumbGear=thumb;
thumb=function(o){if(o&&o.slot){const u=gearThumbReal(o);if(u)return u;}return _thumbGear(o);};
// nell'armadio le icone nuove si disegnano una alla volta, così aprire una lista non blocca il gioco
const pigreQ=[];let pigreT=0;
function picPigra(o,ic,id){if(!o.slot||GTH[gearKey(o)]!=null)return itemPic(o,ic);if(!pigreQ.some(q=>q.id===id))pigreQ.push({id,o,ic});if(!pigreT)pigreT=setTimeout(pigreGo,40);return svg(ic);}
function pigreGo(){pigreT=0;const q=pigreQ.shift();if(!q)return;if(G.state==='wardrobe'||G.state==='forge'){const h=itemPic(q.o,q.ic),b=document.querySelector(`${G.state==='forge'?'#fgList .bo-c':'#wrList .wtile'}[data-id="${q.id}"]`),s=b&&b.querySelector('svg');if(s)s.outerHTML=h;}if(pigreQ.length)pigreT=setTimeout(pigreGo,40);}
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{openWardrobe,gearThumbReal});
