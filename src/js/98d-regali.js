
/* =========================================================
   REGALI TRA GIOCATORI
   Nella bottega ogni merce in vendita ha anche il tasto «Regala»: si sceglie un amico (o si cerca un giocatore per nome), si paga e parte un pacco.
   Chi lo riceve lo trova nel seminterrato, davanti alle botti, e lo scarta.
   - Il pacco viaggia nella casella che c'è già (invites/<giocatore>/<chi>_<ora>__r, col campo g): niente regole Firebase nuove, e le versioni vecchie del gioco non lo toccano.
   - Al massimo REG_MAX regali al giorno per giocatore (l'account si porta dietro il conto).
   - Per non regalare doppioni ogni giocatore pubblica cosa ha già (players/<nome>.rg). Se un doppione arriva lo stesso, diventa rubini.
   - Venom, i colori dei premi, Falena e Diva della brace non si possono regalare: regValida li rifiuta anche in arrivo.
   Il giro che legge la casella è in 16-pvp-negozio-mercante.js e chiama regArrivo().
   ========================================================= */
const REG_MAX=3,REG_X=-3.85,REG_Z=-.95;
const REG=Object.assign({d:0,n:0,visti:[]},store.get('regali',{}));const saveReg=()=>store.set('regali',REG);
const regRestano=()=>rubGratis()?Infinity:Math.max(0,REG_MAX-(REG.d===dayNo()?REG.n:0));   // zero non ha limite
const regRun=id=>RUN_ITEMS.find(o=>o.id===id);

/* ---------- che cosa si può regalare ----------
   chiavi: c:<cassa> · s:<skin> · k:<cosmetico> · q:<santuario> · r:<oggetto|pack> · o:stone · o:frag:<eroe> */
function regValida(k){k=String(k||'');const v=k.slice(2);
  if(k.startsWith('c:'))return CRATES.some(c=>c.id===v);
  if(k.startsWith('s:')){const o=sParse(v),V=VARS[o.v];return !!(clsOf(o.cid)&&V&&!V.premio&&o.v!=='venom'&&SKINS[o.cid]&&SKINS[o.cid][o.sk]&&o.sk>=0&&o.sk<3&&v===sKey(o.cid,o.sk,o.v));}
  if(k.startsWith('k:'))return Object.prototype.hasOwnProperty.call(COS_BY,v);
  if(k.startsWith('q:'))return Object.prototype.hasOwnProperty.call(SANT_BY,v)&&SANT_BY[v].p>0;
  if(k.startsWith('r:'))return v==='pack'||!!regRun(v);
  if(k==='o:stone')return true;
  if(k.startsWith('o:frag:')){const c=clsOf(k.slice(7));return !!(c&&UNLOCK[c.id]&&(c.tier||0)<3);}
  return false;}
// in vendita oggi: le skin e i cosmetici si regalano solo quando il mercante li ha
function regInVendita(k){if(!regValida(k))return false;if(k.startsWith('s:'))return dailySkins().includes(k.slice(2));if(k.startsWith('k:'))return cosToday().includes(COS_BY[k.slice(2)]);return true;}
function regPrezzo(k){return k.startsWith('q:')?SANT_BY[k.slice(2)].p:k.startsWith('k:')?COS_BY[k.slice(2)].p:k==='r:pack'?RUN_PACK_P:k.startsWith('r:')?regRun(k.slice(2)).p:priceOf(k);}
function regNome(k){const v=k.slice(2);if(k.startsWith('c:'))return CRATES.find(c=>c.id===v).n;if(k.startsWith('s:'))return skinName(v);if(k.startsWith('k:'))return COS_BY[v].n;if(k.startsWith('q:'))return 'Santuario: '+SANT_BY[v].n;
  if(k==='r:pack')return 'Pacchetto della scalata';if(k.startsWith('r:'))return regRun(v).n;if(k==='o:stone')return 'Pietra della rinascita';return 'Frammento: '+clsOf(k.slice(7)).name;}
function regColore(k){const v=k.slice(2);if(k.startsWith('c:'))return {viandante:0xc9a06a,eroe:0x5fb0ff,leggenda:0xc27bff,mitica:0xff5470}[v]||0xffd27a;if(k.startsWith('s:'))return parseInt(VARS[sParse(v).v].c.slice(1),16);
  if(k.startsWith('q:'))return SANT_BY[v].hex;if(k.startsWith('k:'))return parseInt(COS_R[COS_BY[v].r].css.slice(1),16);if(k==='r:pack')return 0xffd27a;if(k.startsWith('r:'))return parseInt(regRun(v).col.slice(1),16);if(k==='o:stone')return 0xff4a64;return clsOf(k.slice(7)).fx||0x7fd0ff;}

/* ---------- che cosa ha già l'altro ---------- */
let regPub=null;
function regMio(){const f={},r={};for(const c of CLASSES)if(!isUnlocked(c)&&UNL.frag[c.id]>0)f[c.id]=UNL.frag[c.id];for(const o of RUN_ITEMS)if(riN(o.id))r[o.id]=riN(o.id);
  return JSON.stringify({s:OWNS,k:COS.own,q:SAM.own,u:CLASSES.filter(isUnlocked).map(c=>c.id),f,r,o:STONES.n});}
async function regPubblica(){if(!fbOn()||!store.get('nameok',false))return;const k=nameKey(MP.name()),rg=regMio();if(regPub===k+rg)return;
  try{await fbPatch('players/'+encodeURIComponent(k),{n:MP.name(),pid:PID,t:Date.now(),rg});regPub=k+rg;}catch(e){}}
setInterval(regPubblica,45000);setTimeout(regPubblica,6000);
const regHa=p=>{try{const o=JSON.parse(p&&p.rg||'null');return o&&typeof o==='object'?o:null;}catch(e){return null;}};
// perché non glielo si può regalare ('' = si può)
function regNo(k,p){const h=regHa(p);if(!h)return '';const v=k.slice(2),A=x=>Array.isArray(x)?x:[],r=h.r||{},f=h.f||{};
  if(/^[skq]:/.test(k))return A(h[k[0]]).includes(v)?'Ce l\'ha già':'';
  if(k==='r:pack')return RUN_ITEMS.some(o=>(r[o.id]||0)>=RI_MAX)?'Ne ha già il massimo':'';if(k.startsWith('r:'))return (r[v]||0)>=RI_MAX?'Ne ha già il massimo':'';
  if(k==='o:stone')return h.o>=STONE_MAX?'Ne ha già il massimo':'';
  if(k.startsWith('o:frag:')){const c=clsOf(k.slice(7));return A(h.u).includes(c.id)?'Ha già questo eroe':(f[c.id]||0)>=fragNeed(c)?'Li ha già tutti':'';}
  return '';}
function regNota(k,p){const h=regHa(p);if(!h||!k.startsWith('s:'))return '';const c=clsOf(sParse(k.slice(2)).cid);return Array.isArray(h.u)&&!h.u.includes(c.id)?`Non ha ancora sbloccato ${c.name}: potrà indossarla dopo.`:'';}

/* ---------- invio ----------
   Il pacco pagato resta su questo dispositivo finché non è partito davvero: se la rete cade a metà, riparte da solo con lo stesso nome (così non arriva due volte). */
let REGP=store.get('regpend',[]),regBusy=false;if(!Array.isArray(REGP))REGP=[];
async function regSpedisci(){if(regBusy||!REGP.length||!fbOn())return !REGP.length;regBusy=true;
  try{while(REGP.length){const q=REGP[0];await fbPut(`invites/${encodeURIComponent(q.a)}/${encodeURIComponent(q.id)}`,q.v);REGP=REGP.filter(x=>x!==q);store.set('regpend',REGP);}return true;}
  catch(e){return false;}finally{regBusy=false;}}
setInterval(regSpedisci,30000);setTimeout(regSpedisci,5000);
async function regInvia(k,a){
  let p;try{p=await fbGet('players/'+encodeURIComponent(a));}catch(e){return 'Controlla la connessione e riprova.';}
  if(!p)return 'Questo giocatore non c\'è più.';const no=regNo(k,p);if(no)return no+'.';
  if(!regInVendita(k))return 'Il mercante non ce l\'ha più.';if(!regRestano())return `Oggi hai già mandato ${REG_MAX} regali.`;
  const pr=regPrezzo(k);if(!shPay(pr))return 'Non hai abbastanza rubini.';
  if(REG.d!==dayNo()){REG.d=dayNo();REG.n=0;}REG.n++;saveReg();
  const t=Date.now();REGP.push({a,id:`${nameKey(MP.name())}_${t}${Math.random().toString(36).slice(2,6)}__r`,v:{n:MP.name(),g:k,t}});store.set('regpend',REGP);
  const ok=await regSpedisci(),n=p.n||a;sfx('lvl');toast(ok?'Regalo spedito!':'Regalo in partenza',ok?`${n} troverà il pacco nel seminterrato`:'Parte da solo appena torna la connessione');return '';}

/* ---------- finestra «A chi lo regali?» ---------- */
{const st=document.createElement('style');st.textContent=`
#regala{z-index:55;background:rgba(6,5,10,.88)}
#regala .panel{width:min(640px,100%);gap:10px}
.rg-cosa{box-sizing:border-box;display:grid;grid-template-columns:64px minmax(0,1fr) auto;gap:14px;align-items:center;width:100%;padding:8px 14px 8px 8px;text-align:left;background:rgba(20,17,27,.95);border:2px solid var(--rc,#ffd27a)}
.rg-cosa .bo-im{height:60px;aspect-ratio:auto}.rg-cosa b{display:block;font-family:var(--f-display);font-weight:400;font-size:22px;line-height:1.1;color:#ffd27a}.rg-cosa small{font-size:13px;color:var(--ink-2)}
.rg-cosa .bo-p{border:0;padding:0;font-size:18px}
#rgL{width:100%;max-height:min(44vh,360px);overflow-y:auto;display:grid;gap:7px;text-align:left;align-content:start;touch-action:pan-y}
#rgL .fr-r{grid-template-columns:12px minmax(0,1fr) auto}#rgL .fr-r b{font-size:16px}#rgL .fr-r small{font-size:12px}#rgL .fr-r button{min-height:38px;min-width:92px;color:#ffd27a;border-color:rgba(255,210,122,.6)}#rgL .fr-r button:disabled{color:var(--ink-2);border-color:var(--edge);opacity:.7}
.rg-h{font-weight:700;font-size:13px;color:#ffd27a}
#rgQ{font:inherit;font-size:16px;padding:10px 14px;background:var(--panel-2);border:2px solid var(--edge);color:var(--ink);width:min(280px,60vw);-webkit-user-select:text;user-select:text}#rgQ:focus{border-color:var(--ember);outline:none}
.rg-ok{display:grid;gap:8px;justify-items:center;width:100%;padding:10px 0;text-align:center}.rg-ok h3{margin:0;font-family:var(--f-display);font-weight:400;font-size:clamp(20px,3.6vw,30px);line-height:1.2;color:var(--ink);overflow-wrap:anywhere}.rg-ok h3 em{font-style:normal;color:#ffd27a}.rg-ok p{margin:0;font-size:15px;color:var(--ink)}.rg-ok .bo-no{min-height:20px}
.bo-regala svg{width:18px;height:18px;flex:none}
#shop:not(.mostra) .wr-act.con-regala{display:grid;grid-template-columns:minmax(0,1fr) auto}#shop .wr-act.con-regala .bo-regala.solo{grid-column:1/-1}
@media (min-height:501px) and (max-aspect-ratio:4/3),(min-height:501px) and (max-width:1020px){#shop:not(.mostra) .wr-act.con-regala{grid-template-columns:minmax(0,1fr)}}
@media (max-height:500px){#shop:not(.mostra) .wr-act.con-regala{width:min(100%,340px)}}
/* il pacco che si apre */
#regApri{z-index:50;place-items:end center;background:linear-gradient(180deg,rgba(6,5,10,.5),rgba(6,5,10,0) 24%,rgba(6,5,10,0) 58%,rgba(6,5,10,.8))}
#regApri .rg-card{display:grid;justify-items:center;gap:6px;width:min(520px,100%);padding:12px 20px 14px;text-align:center;background:rgba(14,11,18,.94);border:2px solid var(--rc,#ffd27a);box-shadow:0 0 34px color-mix(in srgb,var(--rc,#ffd27a) 40%,transparent)}
#regApri .rg-card>small{font-weight:700;font-size:14px;color:var(--ink)}#regApri .rg-card>small b{color:#ffd27a}
#regApri .rg-card h2{margin:0;font-size:clamp(24px,4.4vw,36px);line-height:1.1;color:var(--rc,#ffd27a)}#regApri .rg-card p{margin:0;font-size:15px;line-height:1.35;color:var(--ink)}
#regApri .rg-pic{width:96px;height:84px;display:grid;place-items:center}#regApri .rg-pic .cos-pic{width:84px;height:84px}
#regApri .row{margin-top:4px}
body.in-regalo :is(#cellarHud,#prompt,#touch,#interLabels,#hint,#tutBox){visibility:hidden}
@media (max-height:500px){#regala{padding-top:calc(6px + env(safe-area-inset-top,0px));padding-bottom:calc(6px + env(safe-area-inset-bottom,0px))}#regala .panel{width:min(820px,100%);gap:6px}#regala .eyebrow{display:none}.rg-cosa{grid-template-columns:46px minmax(0,1fr) auto;padding:3px 12px 3px 4px}.rg-cosa .bo-im{height:42px}.rg-cosa b{font-size:18px}#rgL{max-height:44vh}#rgQ{padding:6px 12px}
 #regApri{padding-bottom:calc(6px + env(safe-area-inset-bottom,0px))}#regApri .rg-card{padding:7px 16px 9px;gap:3px;width:min(560px,100%)}#regApri .rg-card h2{font-size:22px}#regApri .rg-card p{font-size:13.5px}#regApri .rg-pic{height:56px}#regApri .rg-pic .cos-pic{width:56px;height:56px}}`;document.head.appendChild(st);}
const rgBox=document.createElement('section');rgBox.className='screen';rgBox.id='regala';rgBox.hidden=true;rgBox.setAttribute('role','dialog');rgBox.setAttribute('aria-label','Fai un regalo');
rgBox.innerHTML='<div class="panel"><div class="eyebrow">Fai un regalo</div><div class="rg-cosa" id="rgCosa"></div><div class="fr-search" id="rgS"><input id="rgQ" placeholder="Cerca un giocatore" aria-label="Cerca un giocatore per nome" maxlength="14" autocomplete="off" spellcheck="false" autocapitalize="off" enterkeyhint="search"><button class="ghost" id="rgGo">Cerca</button></div><div id="rgL"></div><div class="row"><button class="ghost" id="rgClose">Indietro</button></div></div>';document.body.appendChild(rgBox);
const RG={k:null,L:null,giro:0,chi:null,busy:false};
const regI='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h18v4H3zM5 12v9h14v-9M12 8v13M12 8C9 8 6.500 7 7 4.500 7.600 2 11 3 12 8zM12 8c3 0 5.500-1 5-3.500C16.400 2 13 3 12 8z"/></svg>';
function regApriScelta(k){if(!regInVendita(k))return;if(!store.get('nameok',false)){toast('Prima scegli il tuo nome','Serve per firmare i regali');return;}if(!fbOn()){toast('Serve la connessione','I regali viaggiano online');return;}
  const it=boTutto().find(x=>x.id===k)||{};RG.k=k;RG.chi=null;RG.busy=false;$('rgCosa').style.setProperty('--rc',it.css||'#ffd27a');
  $('rgCosa').innerHTML=`<span class="bo-im" style="--rc:${it.css||'#ffd27a'}">${it.img?`<img src="${it.img}" alt="">`:it.svg||''}</span><span><b>${esc(regNome(k))}</b><small id="rgQuanti"></small></span><span class="bo-p">${coinI}${fmtC(regPrezzo(k))}</span>`;
  const n=regRestano();$('rgQuanti').textContent=n===Infinity?'Puoi mandare tutti i regali che vuoi':n===1?'Oggi puoi mandare ancora 1 regalo':`Oggi puoi mandare ancora ${n} regali`;$('rgQ').value='';rgBox.hidden=false;sfx('ui');regAmici();if(!isTouch&&!PAD.on)setTimeout(()=>$('rgQ').focus(),50);}
// «Indietro»: dalla conferma alla lista, dalla lista alla bottega
function regIndietro(){if(RG.busy)return;sfx('ui');if(RG.chi){RG.chi=null;$('rgS').hidden=false;regLista();return;}regChiudi();}
function regChiudi(){RG.giro++;RG.chi=null;$('rgS').hidden=false;rgBox.hidden=true;canvas.focus();}
const regNiente=t=>{RG.L=null;$('rgL').innerHTML=`<p class="note">${t}</p>`;};
async function regAmici(){const g=++RG.giro;if(!FRIENDS.length){regNiente('Scrivi il nome del giocatore a cui vuoi fare il regalo.');return;}regNiente('Carico i tuoi amici…');
  const L=await Promise.all(FRIENDS.map(async f=>{try{return {k:f.k,p:await fbGet('players/'+encodeURIComponent(f.k)),n:f.n};}catch(e){return {k:f.k,p:null,n:f.n,giu:true};}}));if(g!==RG.giro||RG.chi)return;
  if(L.every(x=>x.giu)){regNiente('Non riesco a caricare gli amici. Controlla la connessione.');return;}
  RG.L={h:'I tuoi amici',l:L.filter(x=>x.p).sort((a,b)=>(isOnline(b.p)?1:0)-(isOnline(a.p)?1:0))};regLista();}
async function regCerca(){const q=nameKey($('rgQ').value);if(!q){regAmici();return;}if(q.length<2){regNiente('Scrivi almeno 2 lettere.');return;}const g=++RG.giro;regNiente('Cerco…');
  try{const d=await fbGet('players',`orderBy=${encodeURIComponent('"$key"')}&startAt=${encodeURIComponent(JSON.stringify(q))}&endAt=${encodeURIComponent(JSON.stringify(q+'\uf8ff'))}&limitToFirst=15`)||{};if(g!==RG.giro||RG.chi)return;
    const me=nameKey(MP.name());RG.L={h:'Giocatori trovati',l:Object.entries(d).filter(([k,p])=>k!==me&&p&&p.n).map(([k,p])=>({k,p,n:p.n}))};if(!RG.L.l.length){regNiente('Nessun giocatore con questo nome.');return;}regLista();}
  catch(e){if(g===RG.giro)regNiente('Ricerca non riuscita. Controlla la connessione.');}}
function regLista(){if(!RG.L){regAmici();return;}
  $('rgL').innerHTML=`<div class="rg-h">${RG.L.h}</div>`+RG.L.l.map((x,i)=>{const no=regNo(RG.k,x.p),am=FRIENDS.some(f=>f.k===x.k);
    return `<div class="fr-r"><span class="dot${isOnline(x.p)?' on':''}"></span><div><b>${esc(x.p.n||x.n)}</b><small>${no||`Piano max ${+x.p.best||0}${am?' · amico':''}`}</small></div><button class="mini" data-rgchi="${i}" ${no?'disabled':''}>Regala</button></div>`;}).join('');}
function regConferma(x){RG.chi=x;$('rgS').hidden=true;const p=regPrezzo(RG.k),n=regNota(RG.k,x.p);
  $('rgL').innerHTML=`<div class="rg-ok"><h3>Lo regali a <em>${esc(x.p.n||x.n)}</em>?</h3><p>Ti restano ${fmtC(Math.max(0,COINS.n-rubSpesa(p)))} rubini. Un regalo spedito non torna indietro.</p>${n?`<p>${esc(n)}</p>`:''}<span class="bo-no" id="rgErr" role="alert"></span><button class="big" id="rgOk">Regala</button></div>`;
  const b=$('rgOk');b.onclick=async()=>{if(RG.busy)return;RG.busy=true;b.disabled=true;b.textContent='Preparo il pacco…';const e=await regInvia(RG.k,x.k);RG.busy=false;
    if(e){$('rgErr').textContent=e;b.disabled=false;b.textContent='Riprova';sfx('ui');return;}
    regChiudi();SALA.lampo=1;if(G.state==='shop')renderShop();};if(PAD.on||!isTouch)b.focus();}
rgBox.addEventListener('click',e=>{const b=e.target.closest('[data-rgchi]');if(b&&!b.disabled&&RG.L){sfx('ui');regConferma(RG.L.l[+b.dataset.rgchi]);}});
$('rgClose').onclick=regIndietro;$('rgGo').onclick=regCerca;$('rgQ').addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter')regCerca();});
// Esc e «indietro» del controller chiudono prima questa finestra, poi la bottega
const _clRegalo=closeShop;closeShop=function(){if(!rgBox.hidden){regIndietro();return;}return _clRegalo.apply(this,arguments);};
const _pbRegalo=padBack;padBack=function(){if(!rgBox.hidden){regIndietro();return true;}if(!$('regApri').hidden)return true;return _pbRegalo();};

/* ---------- il tasto nella bottega ---------- */
// frammenti: anche gli eroi che hai già, ma solo da regalare
const _btRegalo=boTutto;boTutto=function(){const L=_btRegalo.apply(this,arguments);if(shTab!=='anime')return L;
  for(const c of CLASSES.filter(c=>isUnlocked(c)&&UNLOCK[c.id]&&(c.tier||0)<3).sort((a,b)=>a.tier-b.tier)){const k='o:frag:'+c.id,hx=c.fx||0x7fd0ff;
    L.push({id:k,img:heroThumb(c),n:c.name,css:boCol(hx),hex:hx,r:`${clsRar(c).name} · ${c.wname}`,p:priceOf(k),gr:'Da regalare',d:`${esc(c.name)} è già tuo, ma puoi regalarne un frammento a chi non l'ha ancora. Ne servono ${fragNeed(c)}.`,x:rubDisp()<priceOf(k)?`<span class="bo-no">Ti mancano ${fmtC(priceOf(k)-COINS.n)} rubini</span>`:'',act:'',mod:()=>boEroe(c,hx),ev:evNome(c.id,SKINPICK[c.id]||0),h:1.0,k:1.18,sk:1});}
  return L;};
const _rsRegalo=renderShop;renderShop=function(){const r=_rsRegalo.apply(this,arguments),a=$('boAct');a.classList.remove('con-regala');if(BA.on)return r;const k=BO.sel[shTab];if(!k||!regInVendita(k)||a.querySelector('.bo-regala'))return r;
  const p=regPrezzo(k),n=regRestano(),b=document.createElement('button'),solo=!a.children.length;b.className='bo-altra bo-regala'+(solo?' solo':'');b.dataset.regala=k;b.disabled=!n||rubDisp()<p;
  b.innerHTML=n?`${regI}Regala${solo?` ${coinI}${fmtC(p)}`:''}`:`${regI}Domani`;b.title=n?`Regala a un altro giocatore · ${fmtC(p)} rubini`:`Oggi hai già mandato ${REG_MAX} regali`;a.appendChild(b);a.classList.add('con-regala');return r;};
$('shop').addEventListener('click',e=>{const b=e.target.closest('[data-regala]');if(b&&!b.disabled)regApriScelta(b.dataset.regala);});

/* =========================================================
   IL PACCO NEL SEMINTERRATO
   ========================================================= */
/* ---------- il modello: carta, nastro, fiocco e coperchio che si alza ---------- */
const REG_CARTA=[[0xb3263a,0xffd27a],[0x2c5fae,0xf3ead7],[0x2f8a57,0xffd27a],[0x7a3fb8,0x8ff0e4]];
function regNastro(pt,w,m,par){const n=pt.length,P_=[],I=[];for(const [x,y,z] of pt)P_.push(x,y,(z||0)-w/2,x,y,(z||0)+w/2);for(let i=0;i<n-1;i++){const q=i*2;I.push(q,q+1,q+2,q+2,q+1,q+3);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P_,3));g.setIndex(I);g.computeVertexNormals();const o=new THREE.Mesh(g,m);par.add(o);return o;}
function regPacco(i){const [a,b]=REG_CARTA[i%REG_CARTA.length],g=new THREE.Group(),ca=mat(a,{roughness:.62}),cs=mat(new THREE.Color(a).multiplyScalar(.80).getHex(),{roughness:.66}),na=mat(b,{roughness:.42}),nd=mat(b,{roughness:.42,side:THREE.DoubleSide});
  mesh(rbox(1.0,.74,1.0,.035),cs,0,.37,0,g);mesh(rbox(.20,.75,1.02,.012),na,0,.375,0,g);mesh(rbox(1.02,.75,.20,.012),na,0,.375,0,g);
  {const d=mesh(new THREE.PlaneGeometry(.88,.88),new THREE.MeshBasicMaterial({color:0x1c0d12}),0,.757,0,g,true);d.rotation.x=-Math.PI/2;}      // l'interno, che si vede quando il coperchio vola via
  const lid=new THREE.Group();lid.position.y=.74;g.add(lid);mesh(rbox(1.12,.22,1.12,.035),ca,0,.09,0,lid);mesh(rbox(.21,.235,1.14,.012),na,0,.09,0,lid);mesh(rbox(1.14,.235,.21,.012),na,0,.09,0,lid);
  const f=new THREE.Group();f.position.y=.21;lid.add(f);
  for(const s of [-1,1]){const L=[];for(let k=0;k<=18;k++){const t=k/18*TAU,r=Math.sin(t/2);L.push([s*r*r*.46+s*Math.sin(t)*.02,.03+Math.sin(t)*-.17*r+r*.16,0]);}regNastro(L,.19,nd,f);
    regNastro([[s*.04,.05],[s*.20,.075],[s*.36,.02],[s*.47,-.03],[s*.555,-.05]].map(([x,y])=>[x,y,.16]),.13,nd,f).rotation.y=s*.42;}
  mesh(rbox(.17,.16,.22,.05),na,0,.07,0,f);
  g.userData={lid,f};return g;}

/* ---------- arrivo ---------- */
let REGIN=[];                       // pacchi ancora da scartare: {id,n,g,t}
const REGA={g:new THREE.Group(),L:[],it:null,firma:'',fase:'',t:0,z:0,q:null,og:null,dopo:null,salto:3,detti:new Set()};
REGA.g.position.set(REG_X,0,REG_Z);REGA.g.visible=false;cellarG.add(REGA.g);SEM.mob.add(REGA.g);
{const ri=mesh(new THREE.TorusGeometry(1.0,.035,8,48),new THREE.MeshBasicMaterial({color:0xffd27a,transparent:true,opacity:0,depthWrite:false}),REG_X,.03,REG_Z,cellarG,true);ri.rotation.x=Math.PI/2;ri.scale.set(1,.55,1);ri.visible=false;
  REGA.it={id:'regalo',x:REG_X,y:2.0,name:'Un regalo per te',sub:()=>{const q=REGIN[0];return q?`Da ${q.n}${REGIN.length>1?` · altri ${REGIN.length-1} dopo`:''}`:'';},ring:ri,act:()=>regScarta()};}
const regCancella=id=>fbDel(`invites/${encodeURIComponent(nameKey(MP.name()))}/${encodeURIComponent(id)}`).catch(()=>false);
function regArrivo(d){const L=[];for(const [id,v] of Object.entries(d||{})){if(!id.endsWith('__r')||!v||!v.g)continue;
    if(REG.visti.includes(id)||!regValida(v.g)){regCancella(id);continue;}
    L.push({id,n:String(v.n||'un giocatore').slice(0,14),g:v.g,t:+v.t||0});}
  REGIN=L.sort((a,b)=>a.t-b.t);if(REGIN[0])regModelli(REGIN[0].g);regMostra();}
// i modelli che servono a far vedere il regalo (skin e santuari si scaricano a parte)
function regModelli(k){if(!EV.on)return null;const v=k.slice(2);if(k.startsWith('s:')){const o=sParse(v);return evCarica(evNome(o.cid,o.sk));}if(k.startsWith('q:'))return Promise.all(SANT_BY[v].file.concat('arredo').map(f=>cvCarica(f)));return null;}
// da 1 a 3 pacchi a terra, il primo davanti
function regMostra(){if(REGA.fase)return;const f=REGIN.slice(0,3).map(q=>q.id).join();if(f===REGA.firma)return;REGA.firma=f;for(const m of REGA.L){REGA.g.remove(m);disposeObj(m);}REGA.L=[];
  REGIN.slice(0,3).forEach((q,i)=>{const m=regPacco(q.t%REG_CARTA.length);m.position.set([0,-.98,.92][i],0,[0,-.62,-.72][i]);m.rotation.y=[-.42,.35,.9][i];m.scale.setScalar([1,.74,.62][i]);REGA.g.add(m);REGA.L.push(m);});
  const on=REGIN.length>0,i=INTER.indexOf(REGA.it);REGA.g.visible=REGA.it.ring.visible=on;if(on&&i<0)INTER.push(REGA.it);else if(!on&&i>=0)INTER.splice(i,1);else return;$('interLabels').textContent='';}
// l'avviso si dà solo in cantina e a mani libere, mai mentre si combatte
setInterval(()=>{if(G.state!=='cellar'||G.fadeTarget>0||G.ctut||REGA.fase||document.querySelector('.screen:not([hidden]),#newsBox:not([hidden])'))return;const N=REGIN.filter(q=>!REGA.detti.has(q.id));if(!N.length)return;for(const q of N)REGA.detti.add(q.id);
  sfx('lvl');toast(N.length>1?`Hai ricevuto ${N.length} regali!`:'Hai ricevuto un regalo!',N.length>1?'I pacchi sono accanto al Mercante':`Da ${N[0].n}: il pacco è accanto al Mercante`);fxRing(REG_X,.05,REG_Z,0xffd27a,2.4,.8);burst(REG_X,1.1,0xffd27a,26,4,4,.4,REG_Z);},1200);
// chi cambia nome si porta dietro i pacchi non ancora aperti
const _cnRegalo=confirmName;confirmName=async function(){const a=nameKey(MP.name()),L=REGIN.slice(),r=await _cnRegalo.apply(this,arguments),b=nameKey(MP.name());
  if(a!==b&&store.get('nameok',false))for(const q of L){try{await fbPut(`invites/${encodeURIComponent(b)}/${encodeURIComponent(q.id)}`,{n:q.n,g:q.g,t:q.t});await fbDel(`invites/${encodeURIComponent(a)}/${encodeURIComponent(q.id)}`);}catch(e){}}return r;};

/* ---------- mettere via il regalo ----------
   Se ce l'hai già (o hai già il massimo) diventa rubini. Torna cosa dire sulla scheda. */
function regPrendi(k){const v=k.slice(2),D={k,n:regNome(k),d:'',css:'#'+regColore(k).toString(16).padStart(6,'0'),b:[]};
  const rub=(p,perche)=>{addCoins(p);D.d=`${perche} Al suo posto ricevi ${fmtC(p)} rubini.`;return D;};
  if(k.startsWith('c:')){const cr=CRATES.find(c=>c.id===v);D.cr=cr;D.o=crateRoll(cr);D.d='È ancora chiusa: scopri che cosa c\'è dentro.';D.b=[['cassa','Apri la cassa']];return D;}
  if(k.startsWith('s:')){if(ownsS(v))return rub(regPrezzo(k),'Questa skin ce l\'hai già.');const c=clsOf(sParse(v).cid);OWNS.push(v);store.set('shopskins',OWNS);const u=isUnlocked(c);D.d=`Skin per ${c.name}.${u?'':' Potrai indossarla quando avrai sbloccato questo eroe.'}`;if(u)D.b=[['skin','Indossa']];return D;}
  if(k.startsWith('k:')){if(cosOwn(v))return rub(regPrezzo(k),'Questo cosmetico ce l\'hai già.');COS.own.push(v);saveCos();D.d=COS_CAT1[COS_BY[v].cat]+': '+COS_BY[v].d.charAt(0).toLowerCase()+COS_BY[v].d.slice(1)+'.';D.b=[['cos','Usa subito']];return D;}
  if(k.startsWith('q:')){if(samOwn(v))return rub(regPrezzo(k),'Questa ambientazione ce l\'hai già.');SAM.own.push(v);saveSam();D.d=SANT_BY[v].d+'. La vedi ogni volta che arrivi in un santuario.';D.b=[['sant','Usa subito']];return D;}
  if(k.startsWith('r:')){let p=0;for(const o of v==='pack'?RUN_ITEMS:[regRun(v)])if(riN(o.id)<RI_MAX)RI.n[o.id]=riN(o.id)+1;else p+=o.p;saveRI();if(p&&v!=='pack')return rub(p,'Ne hai già il massimo.');
    D.d=(v==='pack'?RUN_ITEMS.map(o=>o.n).join(', '):regRun(v).d)+'. Si prepara dal mercante, in «Per la scalata».';if(p){addCoins(p);D.d+=` Per quelli che avevi al massimo ricevi ${fmtC(p)} rubini.`;}return D;}
  if(k==='o:stone'){if(STONES.n>=STONE_MAX)return rub(regPrezzo(k),'Ne hai già il massimo.');STONES.n++;saveStones();D.d=`Quando muori puoi rinascere sul posto. Ne hai ${STONES.n} su ${STONE_MAX}.`;return D;}
  const c=clsOf(k.slice(7)),need=fragNeed(c);if(isUnlocked(c)||(UNL.frag[c.id]||0)>=need)return rub(regPrezzo(k),isUnlocked(c)?'Questo eroe ce l\'hai già.':'Hai già tutti i frammenti di questo eroe.');
  UNL.frag[c.id]=(UNL.frag[c.id]||0)+1;saveUnl();D.d=UNL.frag[c.id]>=need?`Frammenti completi! Sblocca ${c.name} al piedistallo.`:`Ne hai ${UNL.frag[c.id]} su ${need} per sbloccare questo eroe.`;return D;}
// la cosa che esce dal pacco
function regOggetto(k){const v=k.slice(2),g=new THREE.Group();let m=null,h=1;try{
    if(k.startsWith('c:')){m=crateModel(v);h=.95;}else if(k.startsWith('s:')){m=skinModel(v);m.rotation.y=m.userData.ry||.5;h=2.1;}else if(k.startsWith('q:')){m=saPlastico(v);m.rotation.set(.22,0,0);h=1.35;}
    else if(k.startsWith('k:')){if(COS_BY[v].cat==='pet'){m=petModel(v);h=.8;}}
    else if(CV_PAL.merce){const M=k==='r:pack'?BO_M.pack:k==='o:stone'?BO_M.stone:k.startsWith('r:')?BO_M[v]:['merce.frammento',{gemma:regColore(k)}];m=boModello(M[0],M[1]);h=.95;}}catch(e){console.warn('regalo',e);m=null;}
  if(m){m.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(m),s=b.getSize(new THREE.Vector3()),c=b.getCenter(new THREE.Vector3()),q=h/Math.max(s.y,s.x*.8,.01);m.scale.multiplyScalar(q);m.position.sub(c.multiplyScalar(q));g.add(m);}
  g.userData.vuoto=!m;return g;}

/* ---------- scartare: trema, il coperchio vola via, l'oggetto sale nella luce ---------- */
const rgA=document.createElement('section');rgA.className='screen';rgA.id='regApri';rgA.hidden=true;rgA.setAttribute('role','dialog');rgA.setAttribute('aria-live','polite');rgA.innerHTML='<div class="rg-card" id="rgCard" hidden></div>';document.body.appendChild(rgA);
async function regScarta(){const q=REGIN[0];if(!q||REGA.fase||G.state!=='cellar'||!$('crateFx').hidden)return;REGA.fase='attesa';REGA.t=0;REGA.q=q;G.state='regalo';clearInput();['prompt','bUse','touch'].forEach(id=>$(id).hidden=true);document.body.classList.add('in-regalo');P.vx=0;P.face=-1;REGA.x0=P.x;sfx('ui');
  // prima si toglie dalla casella (così un pacco si apre una volta sola), poi si riceve
  let ok=false;try{ok=await fbDel(`invites/${encodeURIComponent(nameKey(MP.name()))}/${encodeURIComponent(q.id)}`);}catch(e){}
  if(!ok){regFine();toast('Il pacco non si apre','Serve la connessione: riprova tra poco');return;}
  REG.visti=REG.visti.concat(q.id).slice(-80);saveReg();REGIN=REGIN.filter(x=>x!==q);let D;try{D=regPrendi(q.g);}catch(e){console.warn('regalo',e);D={k:q.g,n:regNome(q.g),d:'',css:'#ffd27a',b:[]};}
  REGA.D=D;regPubblica();REGA.col=regColore(q.g);REGA.fase='trema';REGA.t=0;REGA.rat=0;
  REGA.pronto=false;Promise.race([regModelli(q.g),new Promise(r=>setTimeout(r,3500))]).catch(()=>0).then(()=>{REGA.pronto=true;});}
function regBotto(){const m=REGA.L[0];REGA.fase='aperto';REGA.t=0;m.position.x=0;m.rotation.z=0;m.scale.setScalar(1);const x=REG_X,z=REG_Z;shake(.2);sfx('chestBurst');sfx('chest');padRumble(.6);fxRing(x,.06,z,REGA.col,3.0,.8);
  for(const [c,n] of [[0xffd27a,22],[REGA.col,22],[0xff6a8a,12],[0x7ff0e4,12],[0xf3ead7,12]])burst(x,1.0,c,n,5,6,.5,z);
  REGA.og=regOggetto(REGA.q.g);REGA.og.position.set(0,.5,0);REGA.og.scale.setScalar(.01);REGA.g.add(REGA.og);}
function regScheda(){const D=REGA.D,c=$('rgCard'),cos=D.k.startsWith('k:')&&REGA.og.userData.vuoto?`<div class="rg-pic">${cosPic(COS_BY[D.k.slice(2)])}</div>`:'';REGA.fase='scheda';c.style.setProperty('--rc',D.css);
  c.innerHTML=`<small>Regalo da <b>${esc(REGA.q.n)}</b></small>${cos}<h2>${esc(D.n)}</h2><p>${esc(D.d)}</p><div class="row">${D.b.map(([a,t])=>`<button class="big" data-rga="${a}">${t}</button>`).join('')}${D.cr?'':`<button class="${D.b.length?'ghost':'big'}" data-rga="via">${D.b.length?'Dopo':'Continua'}</button>`}</div>`;
  c.hidden=false;rgA.hidden=false;sfx('legend');if(PAD.on||!isTouch)setTimeout(()=>{const b=c.querySelector('button');if(b)b.focus();},40);}
rgA.addEventListener('click',e=>{const b=e.target.closest('[data-rga]');if(!b||REGA.fase!=='scheda')return;const a=b.dataset.rga,D=REGA.D,v=D.k.slice(2);
  if(a==='cassa'){rgA.hidden=true;REGA.fase='cassa';try{crateShow(D.cr,D.o);}catch(err){console.warn('regalo',err);regFine();}return;}
  if(a==='skin'){const o=sParse(v);SSEL[o.cid]=v;store.set('shopskinsel',SSEL);if(G.cls.id===o.cid)setHero(G.cls);sfx('equip');toast('Skin indossata',regNome(D.k));}
  else if(a==='cos'){COS.sel[COS_BY[v].cat]=v;saveCos();cosApply();sfx('equip');toast('Cosmetico in uso',COS_BY[v].n);}
  else if(a==='sant'){SAM.sel=v;saveSam();sfx('equip');toast('Ambientazione in uso','La vedi dal prossimo santuario');}else sfx('ui');
  regFine();});
function regFine(){rgA.hidden=true;$('rgCard').hidden=true;document.body.classList.remove('in-regalo');if(REGA.og){REGA.g.remove(REGA.og);disposeObj(REGA.og);REGA.og=null;}REGA.fase='';REGA.q=null;REGA.firma='-';regMostra();
  if(G.state==='regalo'){G.state='cellar';clearInput();$('touch').hidden=!isTouch;canvas.focus();}}
addEventListener('keydown',e=>{if(G.state==='regalo'&&e.key==='Escape'){e.preventDefault();e.stopPropagation();const b=rgA.querySelector('[data-rga="via"]');if(REGA.fase==='scheda'&&b)b.click();}},true);
function regTick(dt){const m=REGA.L[0];if(!m)return;const k=REGA.fase,t=REGA.t+=dt,u=m.userData;
  if(k){const x=REG_X+1.75;P.x+=(x-P.x)*damp(dt,6);P.face=-1;hero.root.position.x=P.x;}      // l'eroe si sposta di lato e lascia vedere il pacco
  if(!k){// da fermo: ogni tanto un saltello, e qualche scintilla
    REGA.salto-=dt;const s=REGA.salto;if(s<0){const a=-s/.62;if(a>=1){REGA.salto=rand(2.6,4.6);m.position.y=0;m.scale.set(1,1,1);m.rotation.z=0;}else{const h=Math.abs(Math.sin(a*TAU))*(a<.5?.24:.09);m.position.y=h;m.scale.set(1-h*.25,1+h*.4,1-h*.25);m.rotation.z=Math.sin(a*TAU*2)*.05;}}
    if(Math.random()<dt*2.2)burst(REG_X+rand(-.6,.6),rand(.5,1.4),0xffe2a0,1,.5,1.1,-.1,REG_Z+rand(-.3,.5));return;}
  if(k==='attesa'||k==='trema'){const q=k==='trema'?Math.min(1,t/.9):.15;m.position.y=0;m.position.x=Math.sin(t*58)*.045*q;m.rotation.z=Math.sin(t*41)*.07*q;m.scale.set(1+.06*q,1-.10*q,1+.06*q);u.lid.position.y=.74+Math.abs(Math.sin(t*29))*.07*q;
    if(k==='trema'){REGA.rat-=dt;if(REGA.rat<=0){REGA.rat=lerp(.18,.07,q);sfx('chestRattle');burst(REG_X+rand(-.4,.4),1,0xffd27a,2+Math.round(q*5),2.4,2.6,.2,REG_Z+.3);}if(t>=.9&&REGA.pronto)regBotto();}return;}
  // aperto: il coperchio vola di lato, l'oggetto sale e gira
  const a=Math.min(1,t/.75);if(k==='aperto'||a<1){u.lid.position.set(-1.15*a,.74+Math.sin(a*Math.PI*.86)*1.35-.62*a*a,-.35*a);u.lid.rotation.set(-.5*a,0,2.75*a);}
  const o=REGA.og;if(o){const s=Math.min(1,Math.max(0,t-.12)/.8),e=easeOutCubic(s);o.position.y=lerp(.5,1.95,e)+Math.sin(G.time*1.9)*.04*s;o.scale.setScalar(Math.max(.01,easeOutBack(s)));o.rotation.y=(1-e)*-6+t*.55;
    if(Math.random()<dt*14)burst(REG_X+rand(-.6,.6),rand(1.0,2.4),Math.random()<.6?REGA.col:0xffe8b0,1,.6,1.4,-.15,REG_Z-rand(.1,.5));}
  if(k==='aperto'&&t>1.05)regScheda();
  if(k==='cassa'&&$('crateFx').hidden)regFine();}
// la telecamera si avvicina al pacco mentre lo scarti
const regV=new THREE.Vector3(),regW=new THREE.Vector3();
const _ucRegalo=updCamera;updCamera=function(dt){_ucRegalo(dt);if(G.scene!=='cellar'){if(REGA.fase)regFine();return;}if(cellarG.visible&&!SALA.on)try{regTick(dt);}catch(e){console.warn('regalo',e);if(REGA.fase)regFine();}
  const w=REGA.fase?1:0;REGA.z+=(w-REGA.z)*damp(dt,4.2);if(REGA.z<.002||SALA.on)return;const su=schermoH()<=500?.62:.42;regV.set(REG_X+.1,2.35,REG_Z+7.2);regW.set(REG_X,1.45-su,REG_Z);
  const e=REGA.z;camera.position.lerp(regV,e);regV.copy(camLook).lerp(regW,e);camera.lookAt(regV);};
if(/coop-debug/.test(location.hash))Object.assign(window.__F||(window.__F={}),{apriShop:()=>openShop(),REG,REGA,REGIN:()=>REGIN,regArrivo,regValida,regNo,regMio,regPrendi,regScarta,P,stato:()=>G.state,inp:input,RI,STONES,UNL,OWNS,invN:()=>INV.items.length});
