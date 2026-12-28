/* =========================================================
   LE DUE ARMI ESCLUSIVE DELLA TORRE DI FERRO
   - Colata (solo Mitica): ogni 6 colpi il metallo fuso si rovescia addosso al nemico e resta a terra a bruciare.
   - Arco Voltaico (solo Divina): ogni 6 colpi una scarica salta da un nemico all'altro, fino a sei, e li stordisce.
   Come Zannadrago ed Eclissi della prima torre: modelli 5 e 6 del tipo d'arma, colori propri, non si fondono e non si potenziano.
   Ogni eroe nuovo avrà la sua versione: si aggiunge il tipo d'arma a FEX e i modelli 5 e 6 al suo WMODELS.
   ========================================================= */
const FEX={tipi:{frusta:5,pala:5},5:{n:'Colata',r:5,q:.12,fx:'fuoco',pk:'colata'},6:{n:'Arco Voltaico',r:6,q:.15,fx:'fulmine',pk:'arcovolt'},n:0,t:-1,busy:false};   // tipi: quanti modelli normali ha
PERKS.colata={name:'Metallo fuso',from:1e6,minR:99,desc:'ogni 6 colpi il metallo fuso si rovescia sul nemico e per tre secondi brucia chi ci passa sopra'};
PERKS.arcovolt={name:'Scarica a catena',from:1e6,minR:99,desc:'ogni 6 colpi una scarica salta da un nemico all\'altro, fino a sei, e li stordisce'};
const _mwEx=makeWeapon;makeWeapon=function(type,r,f,v){const N=FEX.tipi[type];if(!N)return _mwEx.apply(this,arguments);
  if(v==null){v=Math.floor(Math.random()*N);for(const x of [5,6])if(FEX[x].r===r&&Math.random()<FEX[x].q)v=x;}else if(FEX[v]&&v>=N&&FEX[v].r!==r)v=Math.floor(Math.random()*N);
  const w=_mwEx.call(this,type,r,f,v),x=v>=N&&FEX[v];if(x){w.name=x.n;w.effect=x.fx;w.perk=x.pk;}return w;};
/* ---------- poteri ---------- */
const fexColpo=(e,m,o)=>{FEX.busy=true;try{hitEnemy(e,Math.max(1,weaponDamage()*m),e.x>=P.x?1:-1,Object.assign({noCombo:true,card:true,unblockable:true},o));}finally{FEX.busy=false;}};
const _heEx=hitEnemy;hitEnemy=function(e,base,dir,o){const h0=e&&!e.dead?e.hp:null,r=_heEx.apply(this,arguments),pk=G.weapon&&G.weapon.perk;
  if(h0!=null&&(pk==='colata'||pk==='arcovolt')&&(r||e.hp<h0)&&!FEX.busy&&!G.pvp&&!MP.ghost&&!(o&&(o.noCombo||o.env||o.card||o.chained))&&G.scene==='tower'&&G.time!==FEX.t){FEX.t=G.time;if(++FEX.n>=6){FEX.n=0;try{pk==='colata'?fexColata(e):fexArco(e);}catch(x){console.warn('potere',x);}}}return r;};
const fexG=new THREE.CircleGeometry(1,28);fexG.userData.keep=true;
function fexColata(b){const x=b.x,y=b.y,f=G.floor;sfx('boom');shake(.14);
  for(let i=0;i<9;i++)later(.028*i,()=>{const h=b.h+1.9-i*.28;burst(x+rand(-.2,.2),y+Math.max(.2,h),i%2?0xff6a1e:0xffc04a,5,2,-3,.1);});
  later(.22,()=>{if(G.floor!==f)return;sfx('slam');burst(x,y+.3,0xff8a2e,26,6,4,.4);burst(x,y+.3,0xffe08a,10,4,5,.3);fxRing(x,y+.06,0,0xff6a1e,2.4,.4);for(const e of foes())if(Math.abs(e.x-x)<1.7+e.w/2&&Math.abs(e.y-y)<2.2)fexColpo(e,1.0,{kb:3,ky:4,hs:.4,effect:'fuoco'});
    const g=new THREE.Group(),a=new THREE.Mesh(fexG,new THREE.MeshBasicMaterial({color:0x3a1410,transparent:true})),c=new THREE.Mesh(fexG,new THREE.MeshBasicMaterial({color:0xff6a1e,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false})),d=new THREE.Mesh(fexG,new THREE.MeshBasicMaterial({color:0xffd070,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));
    a.position.y=.018;c.position.y=.030;d.position.y=.038;for(const m of [a,c,d]){m.rotation.x=-Math.PI/2;g.add(m);}g.position.set(x,y,0);let tk=0;
    fxAdd(g,3.0,(m,k)=>{const n=Math.min(1,k*9)*(k>.82?1-(k-.82)/.18*.4:1),o=k>.75?(1-k)/.25:1,p=1+.05*Math.sin(G.time*7);a.scale.set(1.75*n,.80*n,1);c.scale.set(1.60*n*p,.70*n*p,1);d.scale.set(1.0*n/p,.40*n/p,1);a.material.opacity=.8*o;c.material.opacity=.85*o;d.material.opacity=.7*o;
      if(Math.random()<.35)burst(x+rand(-1.3,1.3),y+.1,Math.random()<.5?0xff8a2e:0xffd070,1,1,3,.1);if(G.floor!==f)return;const q=Math.floor(k*3/.5);if(q>tk){tk=q;for(const e of foes())if(Math.abs(e.x-x)<1.55+e.w/2&&e.y<y+1)fexColpo(e,.12,{kb:0,ky:0,hs:.1,effect:'fuoco'});}},true);});}
function fexArco(b){let p={x:b.x,y:b.y+b.h/2},L=foes().filter(e=>e!==b),n=0;const salta=(e,q)=>{lightning(q.x,q.y,e.x,e.y+e.h/2);later(.05,()=>lightning(q.x,q.y,e.x,e.y+e.h/2));fxRing(e.x,e.y+e.h/2,0,0x7af2ff,1.3,.3,true);burst(e.x,e.y+e.h/2,0x7af2ff,12,5,2);burst(e.x,e.y+e.h/2,0xffffff,5,3,2);fexColpo(e,e===b?.9:1.15,{kb:2,ky:3,hs:.4,stun:e.type==='boss'?0:.8});};
  sfx('zap');shake(.12);lightning(b.x,b.y+7,b.x,b.y+b.h/2);salta(b,{x:b.x+rand(-.4,.4),y:b.y+6});
  while(n<5&&L.length){L.sort((u,v)=>Math.hypot(u.x-p.x,u.y+u.h/2-p.y)-Math.hypot(v.x-p.x,v.y+v.h/2-p.y));const e=L.shift();if(Math.hypot(e.x-p.x,e.y+e.h/2-p.y)>8)break;const q=p;n++;later(.07*n,()=>{if(!e.dead){sfx('zap');salta(e,q);}});p={x:e.x,y:e.y+e.h/2};}}
