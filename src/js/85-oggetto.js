/* =========================================================
   OGGETTO MIGLIORE: lo indossi subito, senza tornare nel seminterrato
   Un riquadro piccolo in alto a sinistra per tutto: forzieri, guardiani, campioni, barili, mercante. Il gioco non si ferma.
   Mentre combatti non compare niente: a piano libero dice cosa cambia; si tocca (o si preme «usa») per indossare, se no sparisce da solo.
   Quello che non è meglio va nell'armadio come prima.
   ========================================================= */
const OGG={q:[],on:null,src:'',t:0,da:new WeakMap(),fl:new WeakMap(),altri:0};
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
/* ---------- il riquadro: piccolo, in alto a sinistra, e il gioco non si ferma ---------- */
const oggBox=document.createElement('aside');oggBox.id='oggBox';oggBox.hidden=true;oggBox.setAttribute('aria-label','Equipaggiamento trovato');document.body.appendChild(oggBox);
const oggPic=o=>`<span class="thumb" style="--rc:${RARITY[o.rarity].css};--rcg:${RARITY[o.rarity].glow}">${itemPic(o,SLOT_ICON(oggSlot(o)))}</span>`;
// quello che cambia, in due parole
function oggDiff(o){const s=oggSlot(o),c=oggOra(s);if(s==='weapon')return `<em class="su">Danno ${c?Math.round(c.dmg)+' → ':''}${Math.round(o.dmg)}</em>`;
  const n=oggCon(o),d=[],q=(l,v,u)=>{const x=Math.round(v*10)/10;if(x)d.push(`<em class="${x>0?'su':'giu'}">${l} ${x>0?'+':'−'}${String(Math.abs(x)).replace('.',',')}${u}</em>`);};
  q('Vita',Math.round(n.maxHp)-Math.round(S.maxHp),'');q('Blocco',(n.armor-S.armor)*100,'%');q('Velocità',(n.atkSpd-S.atkSpd)*100,'%');q('Critico',(n.crit-S.crit)*100,'%');return d.join('');}
function oggDisegna(){const L=OGG.on,tasto=touchUI()?'':`<kbd>${inputLabel('use')}</kbd>`;oggBox.classList.toggle('og-n',L.length>1);oggBox.innerHTML=L.map((o,i)=>{const R=RARITY[o.rarity];return `<div class="og-it" style="--rc:${R.css};--rcg:${R.glow}">${oggPic(o)}<span class="og-tx"><small>${R.name} · ${oggN[oggSlot(o)]}</small><b>${esc(o.name)}${o.up?' +'+o.up:''}</b><span class="og-d">${oggDiff(o)}</span></span><button data-ogi="${i}" aria-label="Indossa ${esc(o.name)}">Indossa${L.length===1?tasto:''}</button></div>`;}).join('')
    +(L.length>1?`<button class="og-tutto" data-og="si">Indossa tutto${tasto}</button>`:'')+'<button class="og-x" data-og="no" aria-label="Lascia nell\'armadio">×</button><i class="og-t"></i>';}
function oggApri(L){OGG.on=L;OGG.d=OGG.v=L.length>1?14:10;OGG.altri=0;oggDisegna();oggBox.hidden=false;$('pickMsg').classList.remove('show');sfx(L.some(o=>o.rarity>=4)?'legend':'pick');
  clearInterval(OGG.iv);let k=0;OGG.iv=setInterval(()=>{const Q=OGG.on===L?[...oggBox.querySelectorAll('.thumb')]:[];if(!Q.length||++k>14){clearInterval(OGG.iv);return;}Q.forEach((q,i)=>{if(L[i]&&(!q.querySelector('img')||k<4))q.innerHTML=itemPic(L[i],SLOT_ICON(oggSlot(L[i])));});},400);}
function oggChiudi(){if(!OGG.on)return;OGG.on=null;oggBox.hidden=true;}
function oggPrendi(L){if(!OGG.on||P.dead||G.state!=='play')return;const M=OGG.on.filter(o=>!L.includes(o));L.forEach((o,i)=>oggMetti(o,i<L.length-1));if(M.length){OGG.on=M;OGG.v=OGG.d;oggDisegna();}else oggChiudi();}
oggBox.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();});oggBox.addEventListener('mousedown',e=>e.preventDefault());
oggBox.addEventListener('click',e=>{if(!OGG.on)return;const i=e.target.closest('[data-ogi]'),b=e.target.closest('[data-og]');if(i)oggPrendi([OGG.on[+i.dataset.ogi]]);else if(b){if(b.dataset.og==='si')oggPrendi(OGG.on);else{oggChiudi();sfx('ui');}}canvas.focus();});
// il tasto «usa» indossa tutto, se non c'è altro da usare lì vicino; allo scadere il riquadro se ne va e i pezzi restano nell'armadio
function oggVivo(dt,usa){if(!OGG.on)return;if(G.scene!=='tower'||P.dead){oggChiudi();return;}oggBox.classList.toggle('og-via',G.state!=='play');if(G.state!=='play')return;if(usa&&!nearChest&&$('prompt').hidden){oggPrendi(OGG.on);return;}
  OGG.v-=dt;const t=oggBox.querySelector('.og-t');if(t)t.style.transform=`scaleX(${clamp(OGG.v/OGG.d,0,1)})`;if(OGG.v<=0)oggChiudi();}
/* ---------- a ogni fotogramma: il riquadro compare solo a piano libero, quando hai finito di raccogliere ---------- */
const _upOg=update;update=function(dt){const u=input.usePressed,r=_upOg.apply(this,arguments);oggVivo(dt,u);oggTick(dt);return r;};
function oggTick(dt){if(G.scene!=='tower'||P.dead){if(OGG.q.length)OGG.q=[];OGG.altri=0;return;}
  if(!OGG.q.length&&!OGG.altri||G.state!=='play'||OGG.on)return;OGG.t+=dt;OGG.q=OGG.q.filter(oggMeglio);
  const calmo=(G.cleared||G.safe)&&!aliveCount()&&!G.queue.length&&P.onGround&&!(G.finT>0)&&!G.killcam&&!(G.camFocus&&G.camFocus.t>0)&&!(G.items||[]).some(i=>!i.done&&i.t<2.2);
  if(!calmo){OGG.t=Math.min(OGG.t,.1);return;}if(OGG.t<.65)return;
  if(OGG.q.length){const L=OGG.q.splice(0);oggApri(['weapon','elmo','corazza','guanti'].map(s=>L.find(o=>oggSlot(o)===s)).filter(Boolean));}
  else{const n=OGG.altri;OGG.altri=0;toast(n>1?`Su questo piano hai trovato ${n} oggetti`:'Su questo piano hai trovato un oggetto','Niente di meglio di quello che indossi: sono nell\'armadio'.replace('sono',n>1?'sono':'è'));}}
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{OGG,oggMeglio,showPick1:o=>showPick(o),makeGear,makeWeapon,invAdd});
