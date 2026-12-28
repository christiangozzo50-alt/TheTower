/* =========================================================
   CASSE CHE SI APRONO SUL PIEDISTALLO
   Nella bottega la cassa scelta si apre lì dov'è: trema, il coperchio salta, l'oggetto sale nella luce della sua rarità.
   Nessun'altra schermata. Le casse in regalo (bonus giornaliero, benvenuto), che arrivano fuori dal negozio, usano ancora la loro.
   ========================================================= */
const BA={on:false,cr:null,o:null,t:0,bt:0,fase:'',W:1,tier:0,ang:0,vel:0,rat:0,og:null,raggio:null,fondo:null,pronto:false,g:null};
function baPulisci(){if(BA.og&&BA.og.parent)BA.og.parent.remove(BA.og);if(BA.raggio&&BA.raggio.parent)BA.raggio.parent.remove(BA.raggio);if(BA.fondo&&BA.fondo.parent)BA.fondo.parent.remove(BA.fondo);Object.assign(BA,{on:false,o:null,og:null,raggio:null,fondo:null,g:null,fase:'',pronto:false});$('shop').classList.remove('apre','mostra');$('boTag').classList.remove('botto');}
// chiude la rivelazione e rimette sul piedistallo la cassa chiusa
function baFine(){if(!BA.on)return;baPulisci();BO.k=null;renderShop();}
const _crBA=crateShow;crateShow=function(cr,o){if(SALA.on!=='bottega'||G.state!=='shop'||shTab!=='casse'||!CV_PAL.merce)return _crBA.apply(this,arguments);
  baPulisci();const it=boTutto().find(x=>x.id==='c:'+cr.id);BO.sel.casse='c:'+cr.id;if(BO.k!=='c:'+cr.id||!BO.m){BO.k=null;boMostra(it);}else{BO.t=1;}const g=BO.m;if(!g)return _crBA.apply(this,arguments);g.userData.parts.lid.rotation.x=0;
  const tier=o.rarity>=5?3:o.rarity>=4?2:o.rarity>=3?1:0;Object.assign(BA,{on:true,cr,o,t:0,bt:0,fase:'trema',W:.95+Math.max(0,o.rarity-2)*.30,tier,ang:0,vel:0,rat:0,g,ry0:g.rotation.y%TAU});SALA.rot=0;SALA.vr=0;$('shop').classList.add('apre');
  const arma=!o.slot;Promise.race([arma?avCarica(o.type):evCarica(o.slot+Math.min(6,o.rarity|0)),new Promise(r=>setTimeout(r,4000))]).catch(()=>{}).then(()=>{if(BA.o===o)BA.pronto=true;});sfx('slam');shake(.12);};
// il modello dell'oggetto trovato, centrato e grande uguale per tutti
function baOggetto(o){const piv=new THREE.Group(),in_=new THREE.Group(),arma=!o.slot,g=arma?applyVariant(buildWeaponMesh(o.type,o.rarity,o.effect),o).g:gearModel(o);in_.add(g);if(arma){g.rotation.y=Math.PI/2;in_.rotation.z=2.60;}g.traverse(c=>{if(c.isPoints)c.visible=false;});in_.updateMatrixWorld(true);
  const b=new THREE.Box3().setFromObject(in_),c=b.getCenter(new THREE.Vector3()),s=b.getSize(new THREE.Vector3());in_.position.sub(c);piv.add(in_);piv.userData.k=1.50/Math.max(s.x,s.y,.01);return piv;}
function baBotto(){const o=BA.o,R=RARITY[o.rarity],S=SALA.set.bottega,p=S.g.position,g=BA.g;BA.fase='aperta';BA.bt=0;BA.ang=-.15;BA.vel=-22;g.position.x=0;g.rotation.z=0;salaTinta(R.hex);SALA.lampo=1.1+BA.tier*.25;shake(.22+BA.tier*.10);
  fxRing(p.x,.40,p.z,R.hex,3.2+BA.tier*.6,.8);fxRing(p.x,1.2,p.z+.3,0xffffff,1.8,.4,true,0);burst(p.x,1.1,R.hex,60+o.rarity*16,7,4,.2,p.z+.2);burst(p.x,1.1,0xffd27a,26,6,4,.2,p.z+.2);sfx('chestBurst');sfx('chest');if(o.rarity>=3)sfx('chestEpic');padRumble(.5+o.rarity*.12);
  const add=(op,c)=>new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:op,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.BackSide});   // solo la metà dietro: l'oggetto resta davanti alla luce
  BA.fondo=mesh(new THREE.PlaneGeometry(1.12,.70),new THREE.MeshBasicMaterial({color:R.hex}),0,.66,0,g,true);BA.fondo.rotation.x=-Math.PI/2;
  BA.raggio=new THREE.Group();BA.raggio.position.y=.62;S.posto.add(BA.raggio);for(const [a,b,h,k] of [[1.15,.42,4.6,.20],[.62,.24,4.6,.30]])mesh(new THREE.CylinderGeometry(a,b,h,20,1,true),add(k,R.hex),0,h/2,0,BA.raggio,true);}
function baRivela(){const o=BA.o,R=RARITY[o.rarity],S=SALA.set.bottega;BA.fase='oggetto';BA.ot=0;try{BA.og=baOggetto(o);BA.og.scale.setScalar(.01);BA.og.position.y=.75;S.posto.add(BA.og);}catch(e){console.warn('oggetto della cassa',e);}
  sfx(o.rarity>=4?'legend':'pick');if(BA.tier>=2){const p=S.g.position;shake(.35);SALA.lampo=1.3;fxRing(p.x,1.9,p.z+.3,R.hex,3.0,.7,true,0);burst(p.x,1.9,R.hex,70,7,4,.1,p.z+.3);}$('shop').classList.add('mostra');baPannelli();}
// scheda e tasti durante l'apertura: prima «Salta», poi l'oggetto trovato
function baPannelli(){if(!BA.on)return;const o=BA.o,R=RARITY[o.rarity],tag=$('boTag');if(BA.fase!=='oggetto'){tag.hidden=true;$('boDet').innerHTML=`<b class="n">${esc(BA.cr.n)}</b><span class="bo-d">Si sta aprendo…</span>`;$('boAct').innerHTML='<button class="wr-go on" data-ba="salta"><b>Salta</b></button>';return;}
  tag.hidden=false;tag.style.setProperty('--rc',R.css);tag.innerHTML=`<small>${R.name}</small><b>${esc(o.name)}</b>`;tag.classList.remove('botto');void tag.offsetWidth;tag.classList.add('botto');
  let st='';try{const it=itemById(eqOf(G.cls.id)[o.slot||'weapon']),cur=it?(it.w||it.g):(o.slot?null:loadoutWeapon(G.cls));st=`<div class="wr-st">${wrStats(o,cur)}</div>`;if(!o.slot&&(o.effect||o.perk))st+=`<span class="wr-pw">${o.effect?cap(EFFECTS[o.effect].desc):''}${o.effect&&o.perk?'<br>':''}${o.perk?'<b style="color:var(--teal)">'+PERKS[o.perk].name+'</b>: '+PERKS[o.perk].desc:''}</span>`;}catch(e){}
  const k='c:'+BA.cr.id,p=priceOf(k);$('boDet').innerHTML=`<b class="n" style="--rc:${R.css}">${esc(o.name)}</b><span class="rr" style="color:${R.css}">${R.name}</span>${st}<span class="bo-d">Lo trovi nell'armadio.</span>`;
  $('boAct').innerHTML=`<button class="wr-go" data-ba="ok"><b>Continua</b></button><button class="mini bo-altra" data-buy="${k}" ${rubDisp()<p?'disabled':''}>Aprine un'altra ${coinI}${fmtC(p)}</button>`;}
const _rsBA=renderShop;renderShop=function(){if(BA.on&&(shTab!=='casse'||BO.sel.casse!=='c:'+BA.cr.id)){baPulisci();BO.k=null;}_rsBA.apply(this,arguments);baPannelli();};
$('shop').addEventListener('click',e=>{const b=e.target.closest('[data-ba]');if(b){if(b.dataset.ba==='ok'){sfx('ui');baFine();}else if(BA.fase==='trema')BA.t=BA.W;return;}
  // toccare la stessa cassa mentre mostra l'oggetto la richiude
  const c=e.target.closest('[data-bo]');if(c&&BA.on&&BA.fase==='oggetto'&&c.dataset.bo==='c:'+BA.cr.id)baFine();});
const _clBA=closeShop;closeShop=function(){baPulisci();return _clBA.apply(this,arguments);};
const _ucBA=updCamera;updCamera=function(dt){_ucBA(dt);if(!BA.on)return;if(SALA.on!=='bottega'||BO.m!==BA.g){baPulisci();return;}
  const g=BA.g,P_=g.userData.parts,k0=BO.it&&BO.it.k||1,p=SALA.set.bottega.g.position,R=RARITY[BA.o.rarity],t=BA.t+=dt;g.position.y=0;
  // si mette di tre quarti, ferma
  const fr=-.35,d=((BA.ry0-fr+Math.PI)%TAU+TAU)%TAU-Math.PI;BA.ry0=fr+d*Math.exp(-dt*9);g.rotation.y=BA.ry0+(BA.fase==='trema'?0:SALA.rot*.4);
  if(BA.fase==='trema'){const k=Math.min(1,t/BA.W),q=k*k;g.position.x=Math.sin(t*63)*.05*q;g.rotation.z=Math.sin(t*43)*.07*q;g.scale.set(k0*(1+.06*q),k0*(1-.10*q),k0*(1+.06*q));P_.lid.rotation.x=-.16*q-Math.abs(Math.sin(t*31))*.10*q;SALA.lampo=Math.max(SALA.lampo,q*.8);if(k>.5)salaTinta(R.hex);
    BA.rat-=dt;if(BA.rat<=0){BA.rat=lerp(.18,.06,k);sfx('chestRattle');burst(p.x+rand(-.5,.5),1.15,k>.5?R.hex:0xffd27a,2+Math.round(q*6),2+q*2,2.4,.1,p.z+.35);}if(t>=BA.W)baBotto();return;}
  BA.bt+=dt;const T=BA.bt,b=Math.exp(-T*7),s=Math.cos(T*18)*b;BA.vel+=(-2.0-BA.ang)*190*dt;BA.vel*=Math.exp(-11*dt);BA.ang+=BA.vel*dt;P_.lid.rotation.x=BA.ang;g.scale.set(k0*(1-.10*s),k0*(1+.18*s),k0*(1-.10*s));
  if(BA.raggio){BA.raggio.children.forEach((m,i)=>{m.material.opacity=(i?.30:.20)*(.75+.25*Math.sin(G.time*3+i*2))*Math.min(1,T*5)*(BA.og?lerp(1,.50,Math.min(1,BA.ot)):1);});BA.raggio.rotation.y+=dt*.4;}if(Math.random()<dt*(BA.og?9:24))burst(p.x+rand(-.5,.5),rand(.9,1.3),Math.random()<.7?R.hex:0xffffff,1,.7,2.0,-.2,p.z-rand(.2,.6));
  if(BA.fase==='aperta'&&T>(BA.tier>=2?.55:.28)&&(BA.pronto||T>3.5))baRivela();
  if(BA.og){BA.ot+=dt;const u=Math.min(1,BA.ot/.75),e=easeOutBack(u);BA.og.position.y=lerp(.75,2.02,easeOutCubic(u))+Math.sin(G.time*1.8)*.04*u;BA.og.scale.setScalar(BA.og.userData.k*Math.max(.01,e));BA.og.rotation.y=(1-easeOutCubic(u))*-5+Math.sin(G.time*.8)*.55+SALA.rot;}};
