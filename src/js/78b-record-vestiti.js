
/* =========================================================
   CLASSIFICA: OGNUNO VESTITO COME NEL MOMENTO DEL RECORD
   Insieme al record si salva com'era l'eroe: arma, elmo, corazza, guanti e skin.
   Sta in players/<nome>/rk/<solo|coop|orda>, accanto alle statistiche pubbliche: la voce in scores/ accetta solo n, c, f, t.
     {f: piano, c: eroe, sk: skin, sv: tema della skin, w: 'tipo,rarità,modello,effetto', elmo|corazza|guanti: 'rarità,tema', a: 1 se salvato dopo}
   I record fatti prima di questo aggiornamento non lo avevano: alla prima apertura si salva quello che l'eroe indossa adesso (a: 1).
   ========================================================= */
const RC={m:['solo','coop','orda'],c:new Map(),pf:null,ver:0,fatto:'',prove:0};
const rcPezzo=g=>g?`${g.rarity|0},${g.mod||''}`:'';
function rcFoto(f,c,w,gear){const o={f,c:c.id,sk:skinOf(c.id)||0,sv:varOf(c.id)||'',w:[w&&w.type||c.weapon,w&&w.rarity||0,w&&w.v||0,w&&w.effect||''].join(','),t:Date.now()};
  for(const k of OGS){const s=rcPezzo(gear&&gear[k]);if(s)o[k]=s;}return o;}
const rcAbito=f=>rcFoto(f,G.cls,G.weapon,G.gear);
// una copia resta sul dispositivo: se la rete cade tra il record e il vestito, si rimanda alla prossima apertura
const rcTieni=(m,ab)=>store.set('rk-'+m,{k:nameKey(MP.name()),ab});
function rcManda(m,ab){RC.c.delete(nameKey(MP.name())+'|'+m);return fbPatch('players/'+encodeURIComponent(nameKey(MP.name()))+'/rk',{[m]:ab});}
/* ---------- record di prima dell'aggiornamento ---------- */
function rcAdesso(m,r){const c=CLASSES.find(c=>c.name===r.c);if(!c)return null;const n=c.ferro||m!=='orda'&&r.f>100?2:1,I=n===TORRE?INV:TOR.inv[n],e=I&&I.eq&&I.eq[c.id]||{},di=id=>id!=null&&I.items.find(i=>i.id===id)||{},w=di(e.weapon).w,g={};
  for(const k of OGS)g[k]=di(e[k]).g||null;return Object.assign(rcFoto(r.f,c,w&&w.type===c.weapon?w:null,g),{a:1});}
async function rcRecupera(){const k=nameKey(MP.name());if(!fbOn()||!logged()||!store.get('nameok',false)||G.state!=='cellar'||RC.fatto===k||RC.prove>=5)return;RC.prove++;const ek=encodeURIComponent(k);RC.fatto=k;
  try{const [rk,...L]=await Promise.all([fbGet(`players/${ek}/rk`),...RC.m.map(m=>fbGet(`scores/${m}/${ek}`))]),via={};
    RC.m.forEach((m,i)=>{const r=L[i],q=rk&&rk[m];if(!r||!(r.f>=2)||q&&q.f>=r.f)return;const s=store.get('rk-'+m,null),ab=s&&s.k===k&&s.ab&&s.ab.f===r.f?s.ab:rcAdesso(m,r);if(ab)via[m]=ab;});
    if(Object.keys(via).length&&k===nameKey(MP.name())){await fbPatch(`players/${ek}/rk`,via);RC.c.clear();}}
  catch(e){RC.fatto='';}}
setInterval(rcRecupera,20000);setTimeout(rcRecupera,6000);
/* ---------- lettura: arriva da altri giocatori, quindi si controlla ogni voce ---------- */
const rcSua=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
function rcLeggi(d){if(!d||typeof d!=='object')return null;const c=CLASSES.find(c=>c.id===d.c);if(!c)return null;const S_=s=>typeof s==='string'?s.slice(0,60).split(','):null,num=(x,b)=>clamp(Math.floor(+x)||0,0,b),w=S_(d.w)||[],g={};
  for(const k of OGS){const p=S_(d[k]);if(p)g[k]=Object.assign({slot:k,rarity:num(p[0],6)},p[1]&&rcSua(OG.T,p[1])?{mod:p[1]}:{});}
  const sk=num(d.sk,99);return {cls:c,f:+d.f||0,a:!!d.a,sk:SKINS[c.id]&&SKINS[c.id][sk]?sk:SKINPICK[c.id]||0,sv:typeof d.sv==='string'&&rcSua(VARS,d.sv)?d.sv:'',gear:g,
    w:{type:c.weapon,rarity:num(w[1],6),v:num(w[2],6),effect:w[3]&&rcSua(EFFECTS,w[3])?w[3]:null}};}
const rcBase=c=>({cls:c,f:0,a:false,base:true,sk:SKINPICK[c.id]||0,sv:'',gear:{},w:{type:c.weapon,rarity:0,v:0,effect:null}});
async function rcPrendi(n,m){if(!RC.m.includes(m)||!fbOn())return null;const k=nameKey(n)+'|'+m,o=RC.c.get(k);if(o&&Date.now()-o.t<60000)return o.ab;
  try{const ab=rcLeggi(await fbGet(`players/${encodeURIComponent(nameKey(n))}/rk/${m}`));RC.c.set(k,{t:Date.now(),ab});return ab;}catch(e){return null;}}
/* ---------- l'eroe vestito ---------- */
function rcCarica(ab){const L=[evCarica(evNome(ab.cls.id,ab.sk)),avCarica(ab.cls.weapon)];for(const k in ab.gear)L.push(ogCarica(ab.gear[k]));if(ab.gear.elmo)L.push(avCarica('fregi'));if(ab.sv)L.push(cvCarica('temi2'));
  return Promise.race([Promise.all(L.map(p=>Promise.resolve(p).catch(()=>0))),new Promise(r=>setTimeout(r,7000))]);}
function rcEroe(ab,dove){const c=ab.cls,R=buildSkin(c,ab.sk);if(ab.sv)recolor(R.root,ab.sv);poseShop(R,c);
  // poseShop mette in mano un'arma d'esempio: qui ci va quella vera
  for(const a of R.arms)for(const o of [...a.wr.children])if(!o.userData.skin){a.wr.remove(o);disposeObj(o);}
  R.arms[0].wr.add(safeWeaponBuild(ab.w).g);if(ab.w.type==='pugnali')R.arms[1].wr.add(safeWeaponBuild(ab.w).g);
  dove.add(R.root);gearBuild(R,c,ab.gear);return R;}
/* ---------- nel profilo: l'eroe a figura intera, si gira trascinando ---------- */
function rcProfVia(){RC.ver++;const q=RC.pf;RC.pf=null;if(q){q.q.remove(q.R.root);disposeObj(q.R.root);}if(profBox.firstElementChild)profBox.firstElementChild.classList.remove('con3d');}
async function rcProfilo(box,k,rk,rec){const v=RC.ver,L=RC.m.filter(m=>rec[m]&&rec[m].f);if(!L.length)return;
  const m=!$('board').hidden&&L.includes(lbMode)?lbMode:L.filter(m=>m!=='orda').sort((a,b)=>rec[b].f-rec[a].f)[0]||L[0],c=CLASSES.find(c=>c.name===rec[m].c);if(!c)return;
  let ab=rcLeggi(rk&&rk[m]);if(!ab||ab.cls!==c)ab=rcBase(c);
  const d=document.createElement('div'),e=document.createElement('div');while(box.firstChild)d.appendChild(box.firstChild);e.className='pf-eroe';
  e.innerHTML=`<canvas width="240" height="320" role="img" aria-label="${esc(c.name)} con l'equipaggiamento del record"></canvas><small><b>${esc(c.name)}</b><br>Record ${{solo:'da solo',coop:'in co-op',orda:'orda'}[m]}: ${m==='orda'?'ondata':'piano'} ${+rec[m].f||0}${ab.base?'<br>Aspetto non ancora salvato':ab.a?'<br>Salvato dopo il record':''}</small>`;
  box.append(e,d);box.classList.add('con3d');await rcCarica(ab);if(v!==RC.ver)return;
  try{const q=new THREE.Group(),R=rcEroe(ab,q),cv=e.querySelector('canvas'),gx=cv.getContext('2d');RC.pf={q,R};let ry=R.root.userData.ry||.5,att=0,x0=null;R.root.rotation.y=ry;R.root.updateMatrixWorld(true);
    const fr=psFrame(R.root,1.1,.75),mx=/lancia|falce|frusta/.test(ab.w.type)?3.9:3.3;if(fr.h>mx){fr.h=mx;fr.cy=mx/2-.2;}   // ali e ombre delle skin non devono rimpicciolire l'eroe
    const dis=()=>{att=0;if(v!==RC.ver)return;R.root.rotation.y=ry;try{gx.putImageData(psShot(q,cv.width,cv.height,fr,true),0,0);}catch(e){console.warn('profilo',e);}};dis();
    cv.onpointerdown=e=>{x0=e.clientX;try{cv.setPointerCapture(e.pointerId);}catch(_){}};cv.onpointerup=cv.onpointercancel=()=>{x0=null;};
    cv.onpointermove=e=>{if(x0==null)return;ry+=(e.clientX-x0)*.012;x0=e.clientX;if(!att)att=requestAnimationFrame(dis);};}
  catch(e){console.warn('profilo',e);}}
