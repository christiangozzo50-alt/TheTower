/* =========================================================
   DISEGNI DOPPI TOLTI: meno lavoro per fotogramma, stessa identica immagine
   ========================================================= */
/* Le lastre trasparenti visibili da due lati (raggi, nebbia, anelli, fiamme) three.js le disegna due volte, prima il retro e poi il davanti,
   cambiando programma grafico ogni volta. Una forma piatta però si vede sempre da un lato solo: basta un disegno. Le forme curve restano come prima. */
const DDP=new WeakMap();
function ddPiatta(g){const p=g&&g.attributes.position;if(!p||p.count>400||p.version>3||g.morphAttributes.position)return false;const c=DDP.get(g);if(c&&c.v===p.version&&c.p===p)return c.s;let s=false;
  if(!p.isInterleavedBufferAttribute)for(const k of ['getZ','getY','getX']){const a=p[k](0);let i=1;for(;i<p.count;i++)if(Math.abs(p[k](i)-a)>1e-6)break;if(i>=p.count){s=true;break;}}
  DDP.set(g,{v:p.version,p,s});return s;}
THREE.MeshBasicMaterial.prototype.onBeforeRender=function(r,s,c,g,o){if(this.transparent&&this.side===THREE.DoubleSide)this.forceSinglePass=!o.isSkinnedMesh&&(!o.isInstancedMesh||this.blending===THREE.AdditiveBlending)&&ddPiatta(g);};
for(const m of [flmM,rayM,fogM])m.forceSinglePass=true;
/* Il contorno scuro è un materiale solo per tutto: passando da un personaggio (con le ossa) a un oggetto (senza) il programma si ricercava ogni volta.
   Un gemello per ciascun tipo e non si cambia più. */
{const gem=()=>{const m=OUT.clone();m.userData.keep=true;return m;},sk=gem(),is=gem(),f=renderer.renderBufferDirect;
  renderer.renderBufferDirect=function(c,s,g,m,o,gr){f.call(renderer,c,s,g,m===OUT?(o.isSkinnedMesh?sk:o.isInstancedMesh?is:m):m,o,gr);};}
/* La sala dell'armadio e quella delle classi si costruivano al primo tocco, e il telefono restava fermo un attimo con la schermata a metà.
   Ora si costruiscono nel buio tra il titolo e la cantina. */
const _diSale=dismissIntro;dismissIntro=function(){
  if(store.get('intro-seen',false))for(const [k,f] of [['armeria',slArmeria],['altare',slAltare]])if(!SALA.set[k])try{SALA.set[k]=f();}catch(e){console.warn('sala',e);}
  return _diSale.apply(this,arguments);};
