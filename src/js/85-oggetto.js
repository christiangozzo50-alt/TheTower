/* =========================================================
   OGGETTO MIGLIORE: lo indossi subito, senza tornare nel seminterrato
   Una sola schermata per tutto: forzieri, guardiani, campioni, barili, mercante. L'eroe si vede da vicino coi pezzi già addosso
   e di fianco c'è il confronto. Mentre combatti non compare niente: a piano libero arriva il riepilogo «Su questo piano hai trovato»
   (un pezzo solo: confronto completo; più pezzi: elenco, si tolgono e si mettono toccandoli).
   Quello che non è meglio va nell'armadio come prima.
   ========================================================= */
const OGG={q:[],on:null,sel:new Set(),vecchi:{},src:'',t:0,da:new WeakMap(),fl:new WeakMap(),luce:null,altri:0};
const oggLotta=()=>G.scene==='tower'&&!G.tutorial&&!G.pvp&&!(G.cleared||G.safe);
const oggSlot=o=>o.slot||'weapon',oggN={weapon:'Arma',elmo:'Elmo',corazza:'Corazza',guanti:'Guanti'};
const oggOra=s=>s==='weapon'?G.weapon:G.gear[s];
const oggId=o=>{const i=INV.items.find(i=>i.w===o||i.g===o);return i&&i.id;};
// quanti colpi di una Guardia scheletro reggi a un certo piano: l'armatura detta in modo che si capisca
const colpoDi=(f,arm)=>TYPES.guard.dmg*dmgMul(f)*.85*(PD(f)<5?.7:1)*(1+(Math.max(1,crowdK(f))-1)*.5)*(1-Math.min(.8,Math.max(0,arm)));
const reggi=(hp,arm,f)=>Math.max(1,hp/Math.max(1,colpoDi(f,arm)));
const reggiN=v=>v>=20?String(Math.round(v)):v.toFixed(1).replace('.',',');
const blocca=a=>Math.round(Math.min(.8,Math.max(0,a))*100)+'%';
// le statistiche come sarebbero con quel pezzo addosso (set compresi), lasciando com'è tutto quello che hai preso in questa scalata
function oggCon(x){const L=[].concat(x),cur=Object.assign({},S),w=G.weapon,g=Object.assign({},G.gear);resetStats();const a=Object.assign({},S);for(const o of L)if(oggSlot(o)==='weapon')G.weapon=o;else G.gear[o.slot]=o;resetStats();const b=Object.assign({},S);
  G.weapon=w;for(const o of L)if(o.slot)G.gear[o.slot]=g[o.slot];Object.assign(S,cur);const r=Object.assign({},cur);for(const k in cur)if(typeof cur[k]==='number')r[k]=k==='cdMul'?cur[k]*b[k]/(a[k]||1):cur[k]+(b[k]-a[k]);return r;}
function oggMeglio(o){if(!o||G.pvp||G.tutorial||!G.cls)return false;const s=oggSlot(o);
  if(s==='weapon'){if(o.type!==G.cls.weapon)return false;const c=G.weapon,sp=w=>(w.effect?1:0)+(w.perk?1:0);return Math.round(o.dmg)>Math.round(c.dmg)&&o.dmg>c.dmg*(sp(c)>sp(o)?1.08:1);}
  const g=Object.assign({},G.gear),p=megForza(g);g[s]=o;return megForza(g)>p*1.004;}
function oggMetti(o,zitto){const s=oggSlot(o),r=oggCon(o),id=oggId(o),dh=r.maxHp-S.maxHp;if(id){eqOf(G.cls.id)[s]=id;saveInv();}
  Object.assign(S,r);P.hp=clamp(P.hp+dh,1,S.maxHp);if(s==='weapon'){G.weapon=o;attachWeapon();}else{G.gear[s]=o;refreshGearVisual();renderGear();}
  if(!zitto){const R=RARITY[o.rarity];sfx(o.rarity>=4?'legend':'equip');burst(P.x,P.y+1.2,R.hex,30,6,4,.3);fxRing(P.x,P.y+.1,0,R.hex,2.2,.5);popNum(P.x,P.y+2.6,s==='weapon'?'Arma nuova!':oggN[s]+' indoss'+(s==='guanti'?'ati':s==='corazza'?'ata':'ato')+'!','heal');}}
/* ---------- chi trova cosa ---------- */
const _spOg=showPick;showPick=function(o){if(!OGG.da.has(o))OGG.da.set(o,OGG.src||'Trovato');if(!OGG.fl.has(o))OGG.fl.set(o,G.floor);if(G.scene==='tower'&&!P.dead&&oggMeglio(o)){oggMettiInCoda(o);return;}if(oggLotta()){OGG.altri++;return;}return _spOg.apply(this,arguments);};
// per ogni posto resta in coda solo il migliore
function oggMettiInCoda(o){const s=oggSlot(o),i=OGG.q.findIndex(q=>oggSlot(q)===s);if(i>=0){const q=OGG.q[i],su=s==='weapon'?o.dmg>q.dmg:megForza(Object.assign({},G.gear,{[s]:o}))>megForza(Object.assign({},G.gear,{[s]:q}));OGG.altri++;if(!su)return;OGG.q.splice(i,1);}OGG.q.push(o);OGG.t=0;}
const oggFonte=(f,n)=>function(){const p=OGG.src;OGG.src=typeof n==='function'?n.apply(null,arguments):n;try{return f.apply(this,arguments);}finally{OGG.src=p;}};
openChest=oggFonte(openChest,c=>c&&c.boss?'Forziere del guardiano':'Forziere');killEnemy=oggFonte(killEnemy,e=>e&&e.type==='boss'?'Guardiano sconfitto':'Lasciato da un nemico');
const _diOg=dropItem;dropItem=function(o){if(o&&!OGG.da.has(o))OGG.da.set(o,OGG.src||'Trovato');return _diOg.apply(this,arguments);};
// gli oggetti rimasti a terra quando sali si raccolgono da soli: se sono meglio te lo si dice al piano dopo
const _caOg=collectAllItems;collectAllItems=function(){const L=(G.items||[]).filter(i=>!i.done).map(i=>i.o),r=_caOg.apply(this,arguments);for(const o of L)if(oggMeglio(o)){OGG.fl.set(o,G.floor);oggMettiInCoda(o);}return r;};
// il barile che dà un oggetto passa dalla stessa strada
openLoot=function(it){const o=it&&(it.weapon||it.gear);if(!o)return;if(!oggId(o)){invAdd(o);if(!o.slot)STATS.weapons++;}if(!OGG.da.has(o))OGG.da.set(o,OGG.src||'Barile');showPick(o);};
const _sfOg=startFloor;startFloor=function(){oggChiudi();return _sfOg.apply(this,arguments);};
const _srOg=startRun;startRun=function(){oggChiudi();OGG.q=[];OGG.altri=0;return _srOg.apply(this,arguments);};
/* ---------- la schermata ---------- */
const oggBox=document.createElement('section');oggBox.className='screen';oggBox.id='oggBox';oggBox.hidden=true;document.body.appendChild(oggBox);
const oggPic=o=>`<span class="thumb" style="--rc:${RARITY[o.rarity].css};--rcg:${RARITY[o.rarity].glow}">${itemPic(o,SLOT_ICON(oggSlot(o)))}</span>`;
function oggRiga(l,a,b,f,mx){const d=b-a,su=d>1e-6,giu=d<-1e-6;return `<div class="og-r ${su?'su':giu?'giu':''}"><i>${l}</i><span class="og-bar"><u style="width:${clamp(Math.min(a,b)/mx*100,0,100)}%"></u><s style="left:${clamp(Math.min(a,b)/mx*100,0,100)}%;width:${clamp(Math.abs(d)/mx*100,0,100-clamp(Math.min(a,b)/mx*100,0,100))}%"></s></span><em>${f(a)}</em><b>${su?'▲':giu?'▼':'='}</b><strong>${f(b)}</strong></div>`;}
function oggHTML(o){const s=oggSlot(o),c=oggOra(s),R=RARITY[o.rarity],n=oggCon(o),r=[],I=v=>String(Math.round(v));
  if(s==='weapon')r.push(oggRiga('Danno',c?c.dmg:0,o.dmg,I,Math.max(o.dmg,c?c.dmg:0)*1.12));
  else{const mh=Math.max(S.maxHp,n.maxHp)*1.08;if(Math.round(n.maxHp)!==Math.round(S.maxHp))r.push(oggRiga('Vita',S.maxHp,n.maxHp,I,mh));
    if(Math.abs(n.armor-S.armor)>.0004)r.push(oggRiga('Danno bloccato',S.armor*100,n.armor*100,v=>(Math.round(Math.min(80,v)*10)/10).toString().replace('.',',')+'%',80));
    if(Math.abs(n.atkSpd-S.atkSpd)>.0004)r.push(oggRiga('Velocità d\'attacco',S.atkSpd*100,n.atkSpd*100,v=>Math.round(v)+'%',Math.max(S.atkSpd,n.atkSpd)*112));
    if(Math.abs(n.crit-S.crit)>.0004)r.push(oggRiga('Critico',S.crit*100,n.crit*100,v=>(Math.round(v*10)/10).toString().replace('.',',')+'%',100));}
  const a=reggi(S.maxHp,S.armor,G.floor),b=reggi(n.maxHp,n.armor,G.floor),
    pw=[o.effect?cap(EFFECTS[o.effect].desc):'',o.perk?`<b>${PERKS[o.perk].name}</b>: ${PERKS[o.perk].desc}`:'',o.set&&SETS[o.set]?`Set <b>${SETS[o.set].n}</b>: 2 pezzi ${SETS[o.set].b2}, 3 pezzi ${SETS[o.set].b3}`:''].filter(Boolean).join('<br>');
  return `<div class="sh-frame og-frame" role="dialog" aria-labelledby="ogT" style="--rc:${R.css};--rcg:${R.glow}">
    <div class="og-top"><small>${oggTit([o])}</small><small>${esc((OGG.da.get(o)||'').replace(/^Trovato$/,''))}</small></div>
    <div class="og-h">${oggPic(o)}<div><small class="og-rar">${R.name} · ${oggN[s]}</small><h2 id="ogT">${esc(o.name)}${o.up?' +'+o.up:''}</h2><p class="og-al">${c?`Al posto di <b style="color:${RARITY[c.rarity].css}">${esc(c.name)}${c.up?' +'+c.up:''}</b>`:'Non indossavi niente qui'}</p></div></div>
    <div class="og-l">${r.join('')}</div>
    ${s!=='weapon'&&Math.abs(b-a)>.04?`<p class="og-c">${svg('shield')}<span>Reggi <b>${reggiN(a)}</b> → <strong>${reggiN(b)} colpi</strong><small>di una guardia a questo piano</small></span></p>`:''}
    ${pw?`<p class="og-pw">${pw}</p>`:''}
    <div class="og-b"><button class="sh-buy" data-og="si">Indossa ora</button><button class="ghost" data-og="no">Nell'armadio</button></div>${oggAltri()}</div>`;}
const oggTit=L=>L.every(o=>OGG.fl.get(o)===G.floor)?'Su questo piano hai trovato':'Hai trovato';
const oggAltri=()=>OGG.altri?`<p class="og-alt">${OGG.altri===1?'Un altro oggetto è':`Altri ${OGG.altri} oggetti sono`} nell'armadio</p>`:'';
// il riepilogo: una riga per posto, con quello che cambia
function oggDiff(o){const s=oggSlot(o),c=oggOra(s);if(s==='weapon')return `<em class="su">Danno ${c?Math.round(c.dmg)+' → ':''}${Math.round(o.dmg)}</em>`;
  const n=oggCon(o),d=[],q=(l,v,u)=>{const x=Math.round(v*10)/10;if(x)d.push(`<em class="${x>0?'su':'giu'}">${l} ${x>0?'+':'−'}${String(Math.abs(x)).replace('.',',')}${u}</em>`);};
  q('Vita',Math.round(n.maxHp)-Math.round(S.maxHp),'');q('Blocco',(n.armor-S.armor)*100,'%');q('Velocità',(n.atkSpd-S.atkSpd)*100,'%');q('Critico',(n.crit-S.crit)*100,'%');return d.join('');}
function oggLista(L){return `<div class="sh-frame og-frame og-multi" role="dialog" aria-labelledby="ogT"><div class="og-top"><small>Piano ${G.floor}</small></div><h2 id="ogT">${oggTit(L)}</h2>
    <div class="og-righe">${L.map((o,i)=>{const R=RARITY[o.rarity];return `<button class="og-it" data-ogi="${i}" aria-pressed="true" style="--rc:${R.css};--rcg:${R.glow}">${oggPic(o)}<span><small>${R.name} · ${oggN[oggSlot(o)]}</small><b>${esc(o.name)}${o.up?' +'+o.up:''}</b><span class="og-d">${oggDiff(o)}</span></span><i class="og-v" aria-hidden="true"></i></button>`;}).join('')}</div>
    <p class="og-c" id="ogTot"></p><div class="og-b"><button class="sh-buy" data-og="si">Indossa tutto</button><button class="ghost" data-og="no">Nell'armadio</button></div>${oggAltri()}</div>`;}
// addosso si vedono i pezzi scelti: le statistiche cambiano solo se li tieni
function oggVesti(){oggRipristina();const L=OGG.on.filter(o=>OGG.sel.has(o)),t=$('ogTot');
  if(t){const n=oggCon(L),a=reggi(S.maxHp,S.armor,G.floor),b=reggi(n.maxHp,n.armor,G.floor);t.hidden=Math.abs(b-a)<.04;t.innerHTML=`${svg('shield')}<span>Reggi <b>${reggiN(a)}</b> → <strong>${reggiN(b)} colpi</strong><small>di una guardia a questo piano</small></span>`;
    const k=oggBox.querySelector('[data-og=si]');k.disabled=!L.length;k.textContent=L.length===OGG.on.length?'Indossa tutto':L.length?`Indossa ${L.length===1?'questo':'questi '+L.length}`:'Scegli cosa indossare';}
  let g=false;for(const o of L)if(o.slot){G.gear[o.slot]=o;g=true;}else{G.weapon=o;attachWeapon();}if(g)refreshGearVisual();}
function oggApri(L){const o=L.reduce((a,b)=>b.rarity>a.rarity?b:a),s=oggSlot(o);OGG.on=L;OGG.sel=new Set(L);OGG.vecchi={};for(const q of L)OGG.vecchi[oggSlot(q)]=oggOra(oggSlot(q));G.loot={ogg:o};G.state='loot';clearInput();$('touch').hidden=true;showMeds(false);$('prompt').hidden=true;$('bUse').hidden=true;$('pickMsg').classList.remove('show');
  document.body.classList.add('in-ogg');oggBox.innerHTML=L.length>1?oggLista(L):oggHTML(o);oggBox.hidden=false;sfx(o.rarity>=4?'legend':'ui');OGG.altri=0;oggVesti();
  P.face=1;P.vx=0;P.atk=null;SALA.gesto={k:s,t:0,d:1.35};SALA.rot=0;oggLuce(RARITY[o.rarity].hex);burst(P.x,P.y+1.2,RARITY[o.rarity].hex,26,5,4,.2);
  clearInterval(OGG.iv);let k=0;OGG.iv=setInterval(()=>{const Q=[...oggBox.querySelectorAll('.og-h .thumb,.og-it .thumb')];if(!OGG.on||!Q.length||++k>14){clearInterval(OGG.iv);return;}Q.forEach((q,i)=>{if(!q.querySelector('img')||k<4)q.innerHTML=itemPic(L[i],SLOT_ICON(oggSlot(L[i])));});},400);
  setTimeout(()=>{const b=oggBox.querySelector('[data-og=si]');if(b&&(PAD.on||!isTouch))b.focus();},80);}
function oggRipristina(){if(!OGG.on)return;let g=false;for(const s in OGG.vecchi){const v=OGG.vecchi[s]||null;if(oggOra(s)===v)continue;if(s==='weapon'){G.weapon=v;attachWeapon();}else{G.gear[s]=v;g=true;}}if(g)refreshGearVisual();}
function oggChiudi(){if(!OGG.on)return;oggRipristina();OGG.on=null;G.loot=null;SALA.gesto=null;oggBox.hidden=true;document.body.classList.remove('in-ogg');if(OGG.luce)OGG.luce.visible=false;}
closeLoot=function(si){if(G.state!=='loot'||!OGG.on)return;const L=OGG.on.filter(o=>OGG.sel.has(o));if(si&&!L.length)return;oggChiudi();G.state='play';
  if(si)L.forEach((o,i)=>oggMetti(o,i<L.length-1));else{sfx('pick');popNum(P.x,P.y+2.4,'Nell\'armadio','info');}
  P.invul=Math.max(P.invul,.6);OGG.t=0;showMeds(true);if(isTouch)$('touch').hidden=false;canvas.focus();};
oggBox.addEventListener('click',e=>{const i=e.target.closest('[data-ogi]');if(i&&OGG.on){const o=OGG.on[+i.dataset.ogi],v=!OGG.sel.has(o);OGG.sel[v?'add':'delete'](o);i.setAttribute('aria-pressed',v);sfx('ui');oggVesti();return;}
  const b=e.target.closest('[data-og]');if(b)closeLoot(b.dataset.og==='si');});
const _pbOg=padBack;padBack=function(){if(OGG.on){closeLoot(false);return true;}return _pbOg.apply(this,arguments);};
// un raggio del colore della rarità dietro l'eroe (niente luci vere: il loro numero non deve cambiare)
function oggLuce(hex){if(!OGG.luce){const g=new THREE.Group(),mt=o=>{const m=new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:o,depthWrite:false,blending:THREE.AdditiveBlending});m.userData.keep=true;return m;},ag=(q,m,x,y,z)=>{q.userData.keep=true;const k=new THREE.Mesh(q,m);k.position.set(x,y,z);k.userData.keep=true;g.add(k);return k;};
    ag(new THREE.CylinderGeometry(.95,1.25,7,24,1,true),mt(.13),0,3.4,-.5);ag(new THREE.CylinderGeometry(.5,.7,7,20,1,true),mt(.14),0,3.4,-.5);const d=ag(new THREE.CircleGeometry(1.5,28),mt(.2),0,.03,-.1);d.rotation.x=-Math.PI/2;OGG.luce=g;scene.add(g);}
  for(const m of OGG.luce.children)m.material.color.setHex(hex);OGG.luce.position.set(P.x,P.y,0);OGG.luce.visible=true;if(!OGG.luce.parent)scene.add(OGG.luce);}
/* ---------- l'inquadratura: l'eroe grande nella metà libera ---------- */
const _ucOg=updCamera;updCamera=function(dt){if(!OGG.on||G.state!=='loot')return _ucOg.apply(this,arguments);
  const tg=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),alto=3.5,d=alto/(2*tg),lar=alto*camera.aspect,x=P.x+lar*.23,y=P.y+1.28;
  dPos.set(x,y+.12,d);dLook.set(x,y,0);const k=damp(Math.min(dt||1/60,.05),5);camPos.lerp(dPos,k);camLook.lerp(dLook,k);camera.position.copy(camPos);camera.lookAt(camLook);};
/* ---------- a ogni fotogramma: il riepilogo si apre solo a piano libero, quando hai finito di raccogliere ---------- */
const _upOg=update;update=function(dt){const r=_upOg.apply(this,arguments);oggTick(dt);return r;};
function oggTick(dt){if(G.scene!=='tower'||P.dead){if(OGG.q.length)OGG.q=[];OGG.altri=0;return;}
  if(!OGG.q.length&&!OGG.altri||G.state!=='play')return;OGG.t+=dt;OGG.q=OGG.q.filter(oggMeglio);
  const calmo=(G.cleared||G.safe)&&!aliveCount()&&!G.queue.length&&P.onGround&&!(G.finT>0)&&!G.killcam&&!(G.camFocus&&G.camFocus.t>0)&&!(G.items||[]).some(i=>!i.done&&i.t<2.2);
  if(!calmo){OGG.t=Math.min(OGG.t,.1);return;}if(OGG.t<.65)return;
  if(OGG.q.length){const L=OGG.q.splice(0);oggApri(['weapon','elmo','corazza','guanti'].map(s=>L.find(o=>oggSlot(o)===s)).filter(Boolean));}
  else{const n=OGG.altri;OGG.altri=0;toast(n>1?`Su questo piano hai trovato ${n} oggetti`:'Su questo piano hai trovato un oggetto','Niente di meglio di quello che indossi: sono nell\'armadio'.replace('sono',n>1?'sono':'è'));}}
// durante la schermata il tempo è fermo, ma l'eroe respira e fa il gesto
const _evOg=eroeVivo;eroeVivo=function(dt){if(OGG.on&&SALA.gesto){const q=SALA.gesto;q.t+=dt||0;if(q.t>q.d)SALA.gesto=null;if(OGG.luce){OGG.luce.children[0].rotation.y+=(dt||0)*.4;OGG.luce.children[0].material.opacity=.11+.03*Math.sin(performance.now()*.002);}}return _evOg.apply(this,arguments);};
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{OGG,oggMeglio,showPick1:o=>showPick(o),makeGear,makeWeapon,invAdd});
