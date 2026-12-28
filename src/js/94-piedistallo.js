/* =========================================================
   IL PIEDISTALLO DELLE DUE TORRI
   - Torre dei Re: si vedono e si scelgono solo i suoi eroi. Torre di Ferro: solo i suoi dieci.
   - Finché nella Torre di Ferro non è libero nessuno, resta anche l'eroe con cui si è vinta la prima torre: si sale con lui.
   - Passando da una torre all'altra si ritrova l'ultimo eroe usato lì.
   - Gli eroi non ancora giocabili (FEP_E) si guardano già: figura vera, arma, mosse e da chi si liberano. Non stanno in CLASSES,
     quindi nel resto del gioco non esistono. Quando uno è pronto si toglie da qui e si aggiunge nel file 03b.
   Forme: eroi/<nome>0 (programma: modelli/ferro_eroi/nove.py); le pose vengono da modelli/ferro_eroi/pose_nove.json
   ========================================================= */
const FEP_E=[
 {id:'pistolero',p:130,g:'il Capostazione',name:'Il Pistolero',wname:'Due rivoltelle',fx:0x7fd8c8,ic:'star',stile:'Spara da lontano, ma ogni dodici colpi deve ricaricare.',fam:'Corvo con la bandana',
  m:[['sun','Mezzogiorno di fuoco','Un colpo per ogni nemico in vista, mai a vuoto.'],['wind','Rotolata','Rotola, ricarica e spara due colpi critici.'],['orbit','Tamburo infinito','Per cinque secondi spara senza mai ricaricare.']]},
 {id:'minatrice',p:140,g:'la Grande Trivella',name:'La Dinamitarda',wname:'Piccone e dinamite',fx:0xff9a3a,ic:'axe',stile:'Il piccone rompe le difese, la dinamite fa il resto.',fam:'Talpa col caschetto',
  m:[['meteor','Candelotto','Un candelotto che rimbalza ed esplode.'],['leap','Galleria','Si tuffa sottoterra e riemerge sotto il nemico.'],['hammer','Crollo','Fa saltare il soffitto: piovono massi su tutta la stanza.']]},
 {id:'palombaro',p:150,g:'l\'Ammiraglio',name:'Il Palombaro',wname:'Arpione a catena',fx:0x4ab8d8,ic:'javelin',stile:'Il più resistente: arpiona, tira e non si sposta di un passo.',fam:'Pesce lanterna',
  m:[['spear','Arpionata','Infilza fino a tre nemici in fila e li tira a sé.'],['shield','Scafandro','Per quattro secondi nessun colpo lo fa arretrare e subisce metà danno.'],['wave','Alta marea','Un\'onda attraversa la stanza e travolge tutti.']]},
 {id:'speziale',p:160,g:'l\'Idra di vetro',name:'La Speziale',wname:'Fiale alchemiche',fx:0x8ae05a,ic:'drop',stile:'Lancia fiale: veleno per i nemici, cure per sé.',fam:'Germoglio in vaso',
  m:[['skull','Nube tossica','Una pozza di veleno che resta a terra.'],['heart','Tonico','Beve e recupera vita: in co-op cura anche i compagni.'],['leaf','Giardino carnivoro','Spuntano tre piante che mordono chi passa.']]},
 {id:'galvanista',p:170,g:'la Dinamo',name:'Il Galvanista',wname:'Bobina',fx:0x6ab8ff,ic:'bolt',stile:'Piazza pali elettrici e combatte fra uno e l\'altro.',fam:'Lampadina volante',
  m:[['bolt','Palo conduttore','Pianta un palo: fra lui e il palo passa una scarica continua.'],['wind','Scambio','Si scambia di posto col palo, fulminando chi sta in mezzo.'],['star','Cortocircuito','Tutti i pali esplodono insieme.']]},
 {id:'orologiaia',p:180,g:'Mastro Tempo',name:'L\'Orologiaia',wname:'Le due lancette',fx:0xe8c860,ic:'clock',stile:'Una lancetta lunga e una corta: velocissima, gioca col tempo.',fam:'Gufo meccanico',
  m:[['daggers','Lancetta dei secondi','Cinque affondi nello stesso istante.'],['orbit','Riavvolgi','Torna dov\'era tre secondi prima, con la vita che aveva allora.'],['clock','Tempo fermo','I nemici si bloccano per tre secondi: i colpi arrivano tutti alla fine.']]},
 {id:'illusionista',p:190,g:'il Burattinaio',name:'L\'Illusionista',wname:'Carte e bastone',fx:0xe0506a,ic:'fan',stile:'Lancia carte taglienti e confonde tutti con i sosia.',fam:'Coniglio nel cilindro',
  m:[['fan','Mazzo volante','Un ventaglio di carte che torna indietro.'],['ghost','Il sosia','Lascia una copia che attira i nemici e poi scoppia.'],['star','Gran finale','Sparisce, e dal cappello esce una pioggia di carte e colombe.']]},
 {id:'corazziera',p:200,g:'il Magnate',name:'La Corazziera',wname:'Pugni a vapore',fx:0xff6a2a,ic:'fist',stile:'Due pugni enormi: lenta, ma ogni colpo spedisce via i nemici.',fam:'Piccolo robot a vapore',
  m:[['fist','Pugno a razzo','Il guanto parte, colpisce e torna.'],['wind','Sfiato','Vapore bollente tutto intorno: respinge e brucia.'],['hammer','Maglio doppio','Salta e schiaccia a terra con tutti e due i pugni.']]}];
const FEP_POSE={"pistolero":{"giu":0.035,"q":[[0,0,0,1.0],[0,0.06,0,0.9982],[0,0,0,1.0],[0.015,-0.02,0.0003,0.9997],[-0.0883,0.0453,-0.4545,0.8852],[-0.7694,0,0,0.6388],[0.0431,0.0301,0.0985,0.9937],[-0.6611,0,0,0.7503],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"minatrice":{"giu":0.035,"q":[[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[0.01,0.05,-0.0005,0.9987],[0.4123,-0.0772,-0.2893,0.8604],[-0.9483,0,0,0.3175],[0.0541,0.0101,0.2858,0.9567],[-0.7799,0,0,0.6259],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"palombaro":{"giu":0.035,"q":[[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[0,0.03,0,0.9995],[0.1607,0.0375,-0.3029,0.9386],[-0.8064,0,0,0.5914],[0.182,0.226,0.0995,0.9518],[-0.6616,0,0,0.7498],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"speziale":{"giu":0.035,"q":[[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[0.01,0.04,-0.0004,0.9992],[0.0752,-0.1088,-0.5113,0.8492],[-0.9029,0,0,0.4299],[0.1157,0.0037,0.15,0.9819],[-0.7567,0,0,0.6537],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"galvanista":{"giu":0.035,"q":[[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[0.01,0.05,-0.0005,0.9987],[0.1806,-0.0168,-0.297,0.9375],[-0.8258,0,0,0.564],[-0.0007,0.192,0.2846,0.9392],[-0.8431,0,0,0.5378],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"orologiaia":{"giu":0.035,"q":[[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[0.01,0.03,-0.0003,0.9995],[0.0532,-0.0882,-0.3338,0.937],[-0.8641,0,0,0.5033],[0.1239,0.0573,0.143,0.9803],[-0.6581,0,0,0.7529],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"illusionista":{"giu":0.005,"q":[[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[-0.0006,0.03,0.02,0.9994],[-0.0305,-0.2119,-0.203,0.9555],[-0.8549,0,0,0.5188],[0.0837,-0.0277,0.152,0.9844],[-0.4647,0,0,0.8855],[-0.02,0.0009,-0.045,0.9988],[0.025,0,0,0.9997],[0,0,0,1.0],[-0.0499,-0.0027,0.0549,0.9972],[0.06,0,0,0.9982],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]},"corazziera":{"giu":0.035,"q":[[0,0,0,1.0],[0.03,0,0,0.9995],[0,0,0,1.0],[-0.01,0.03,0.0003,0.9995],[0.1089,-0.0134,-0.2957,0.9489],[-0.6802,0,0,0.733],[-0.0531,0.2066,0.2425,0.9464],[-0.7809,0,0,0.6247],[0.1096,-0.0055,-0.0497,0.9927],[0.0899,0,0,0.996],[-0.01,0,0,0.9999],[-0.1493,-0.0075,0.0494,0.9875],[0.1395,0,0,0.9902],[0.01,0,0,0.9999],[0,0,0,1.0],[0,0,0,1.0],[0,0,0,1.0]]}};
for(const e of FEP_E){e.tier=3;if(!SKINS[e.id])SKINS[e.id]=[{n:e.name,body:{}}];}
/* ---------- chi si può scegliere in questa torre ---------- */
const FEP={e:null,R:null},fepIx=id=>CLASSES.findIndex(c=>c.id===id);
const fepLiberi=()=>CLASSES.filter(c=>c.ferro&&isUnlocked(c));
// l'eroe che ha vinto la prima torre (chi l'ha vinta prima di questo aggiornamento: quello arrivato al piano 100)
function fepCampione(){const ok=id=>{const i=fepIx(id);return i>=0&&!CLASSES[i].ferro&&isUnlocked(CLASSES[i])?i:-1;};let i=ok(store.get('fe-campione',''));if(i<0)for(const c of CLASSES)if((STATS.byClass[c.id]||0)>=100&&ok(c.id)>=0){i=ok(c.id);break;}
  if(i<0)i=ok(store.get('eroe-t1',''));if(i<0)i=ok(G.cls.id);return i<0?starterIdx():i;}
function fepLista(){if(!T2.pronta)return CLASSES.map((c,i)=>i);if(TORRE!==2)return CLASSES.map((c,i)=>i).filter(i=>!CLASSES[i].ferro);
  const L=CLASSES.map((c,i)=>i).filter(i=>CLASSES[i].ferro);if(!fepLiberi().length)L.unshift(fepCampione());return L;}
// anche chi vince di nuovo la prima torre con un altro eroe parte vestito
function fepVeste(c){if(TORRE!==2||c.ferro||Object.keys(INV.eq[c.id]||{}).length||store.get('fe-kit-'+c.id,false))return false;store.set('fe-kit-'+c.id,true);_fkFp(c);return true;}
// l'eroe in uso deve essere di questa torre: altrimenti si prende l'ultimo usato qui
function fepGiusto(){if(!T2.pronta||!G.cls)return;const L=fepLista();if(L.includes(G.clsIdx)&&isUnlocked(G.cls)){if(fepVeste(G.cls)&&hero)setClass(G.clsIdx);store.set('eroe-t'+TORRE,G.cls.id);return;}
  let i=fepIx(store.get('eroe-t'+TORRE,''));if(!L.includes(i)||!isUnlocked(CLASSES[i]))i=TORRE===2?L.find(k=>isUnlocked(CLASSES[k])):starterIdx();if(i==null||i<0)return;
  fepVeste(CLASSES[i]);if(hero)setClass(i);else{G.clsIdx=i;G.cls=CLASSES[i];}store.set('class',i);store.set('eroe-t'+TORRE,CLASSES[i].id);try{renderClassChip();}catch(e){}}
// il completo di benvenuto va all'eroe che salirà davvero, non a quello in uso nell'altra torre
const _fkFp=feKit;feKit=function(c){if(TORRE===2){const L=fepLista();if(!L.includes(CLASSES.indexOf(c))){const i=L.find(k=>isUnlocked(CLASSES[k]));if(i!=null)c=CLASSES[i];}}return _fkFp.call(this,c);};
const _tvFp=torreVai;torreVai=function(n,zitto){const r=_tvFp.apply(this,arguments);if(!zitto)fepGiusto();return r;};
const _ecFp=enterCellar;enterCellar=function(){const r=_ecFp.apply(this,arguments);if(!G.tutorial)fepGiusto();return r;};
const _swFp=showWin;showWin=function(){if(TORRE===1&&G.state==='play'&&!G.cls.ferro)store.set('fe-campione',G.cls.id);return _swFp.apply(this,arguments);};
// gli eroi di ferro si vedono a colori anche da bloccati, non come ombre
const _scFp=setClass;setClass=function(i){const c=CLASSES[i],n=c&&c.ferro&&T2.pronta&&!isUnlocked(c);if(!n)return _scFp.apply(this,arguments);UNL.u[c.id]=true;try{return _scFp.apply(this,arguments);}finally{delete UNL.u[c.id];}};
/* ---------- la figura da guardare ---------- */
const fepQ=new THREE.Quaternion(),fepE=new THREE.Euler(),fepY=new THREE.Vector3(0,1,0);
function fepVia(){if(FEP.R){scene.remove(FEP.R.root);disposeObj(FEP.R.root);}FEP.R=null;if(hero)hero.root.visible=true;}
function fepGuarda(e){fepVia();FEP.e=e;if(!e)return;salaLampo(e.fx,true);slColosso(e);
  evCarica(evNome(e.id,0)).then(D=>{if(!D||FEP.e!==e||G.state!=='select')return;fepVia();const R=evCrea(e,0,D);FEP.R=R;scene.add(R.root);fepPosa(R,e);R.root.visible=false;});}
function fepPosa(R,e){const p=FEP_POSE[e.id],t=G.time,b=Math.sin(t*1.9);R.ossa.forEach((o,i)=>{const q=p.q[i];o.quaternion.set(q[0],q[1],q[2],q[3]);});R.pelvis.position.y=.95-p.giu;
  const gira=(o,x,y,z)=>o.quaternion.multiply(fepQ.setFromEuler(fepE.set(x,y,z)));gira(R.torso,b*.012,Math.sin(t*.7)*.022,0);gira(R.chest,b*.016,0,Math.sin(t*.95)*.008);gira(R.head,-b*.018,Math.sin(t*.53)*.10,Math.sin(t*.7)*.02);
  R.ossa.slice(14).forEach((o,i)=>gira(o,.03+Math.sin(t*1.5-i*.8)*.035,0,0));}
// mentre si guarda un eroe in arrivo, quello vero sta fermo e nascosto
const _prFp=pixRender;pixRender=function(){const R=FEP.R;if(FEP.e&&G.state!=='select'){FEP.e=null;fepVia();return _prFp.apply(this,arguments);}if(!FEP.e||!hero)return _prFp.apply(this,arguments);
  const v=hero.root.visible;hero.root.visible=false;if(R){const h=hero.root;R.root.visible=true;R.root.position.copy(h.position);R.root.rotation.set(0,.32+Math.sin(G.time*.5)*.22+(SALA.rot||0),0);fepPosa(R,FEP.e);}try{return _prFp.apply(this,arguments);}finally{hero.root.visible=v;}};
const _shFp=selShow;selShow=function(){if(FEP.e)return {ox:0,oy:0,rot:null,spin:0,sc:1};return _shFp.apply(this,arguments);};
/* ---------- il pannello ---------- */
const _rsFp=renderSelect;renderSelect=function(){const r=_rsFp.apply(this,arguments);if(!T2.pronta)return r;const q=$('clist'),L=new Set(fepLista()),cs=$('cstats'),oc=document.querySelector('.sel-list .eyebrow');
  for(const b of [...q.querySelectorAll('[data-i]')])if(!L.has(+b.dataset.i))b.remove();if(oc)oc.textContent=TORRE===2?'Torre di Ferro':'Torre dei Re';
  if(TORRE===2){const RC=clsRar({tier:3});q.insertAdjacentHTML('beforeend',FEP_E.map(e=>`<button class="cl lock att" data-att="${e.id}" aria-pressed="${FEP.e===e}" style="--rc:#${e.fx.toString(16).padStart(6,'0')}"><span class="ico">${svg(e.ic)}</span><span><b>${e.name}</b><small>In arrivo · ${PN(e.p)}</small></span></button>`).join(''));}
  q.classList.toggle('ferro',TORRE===2);if(TORRE===2)for(const b of q.querySelectorAll('.lock[data-i]')){const u=UNLOCK[CLASSES[+b.dataset.i].id];if(u&&u.n)b.querySelector('small').textContent='Si libera · '+PN(u.n);}if(TORRE===2&&!FEP.e&&G.cls.ferro&&!isUnlocked(G.cls)){const u=cs.querySelectorAll('.unl-box');if(u[1])u[1].remove();const o=cs.querySelector('.unl-or'),h=cs.querySelector('.unl-head b'),m=cs.querySelector('.unl-box b');if(o)o.remove();if(h)h.textContent='Come si libera';if(m)m.remove();}   // niente frammenti: si liberano solo battendo il guardiano
  const e=FEP.e;if(!e)return r;for(const b of q.querySelectorAll('[data-i]'))b.setAttribute('aria-pressed','false');
  const c='#'+e.fx.toString(16).padStart(6,'0');$('cstats').innerHTML=`<div><div class="cs-name">${e.name}</div><div class="cs-sub">${e.wname}</div></div><p class="att-st">${e.stile}</p>
    <div class="unl-box"><b>Come si libera</b><p>Sconfiggi ${e.g}, guardiano del piano ${PN(e.p)}.</p><small>In costruzione: si potrà giocare quando sarà pronta la sua zona.</small></div>
    ${e.m.map(([i,n,d])=>`<div class="cs-abil"><span class="ico">${svg(i)}</span><div><b>${n}</b><p>${d}</p></div></div>`).join('')}<div class="cs-grow">Famiglio: ${e.fam}</div>`;
  $('selOk').disabled=true;$('selOk').textContent='In arrivo';const n=$('selNome');if(n){n.style.setProperty('--rc',c);n.innerHTML=`<b>${e.name}</b><span>${e.wname}</span>`;}return r;};
$('classes').addEventListener('click',ev=>{const b=ev.target.closest('.cl');if(!b)return;const a=b.dataset.att;if(a){ev.stopPropagation();if(FEP.e&&FEP.e.id===a)return;sfx('ui');fepGuarda(FEP_E.find(e=>e.id===a));fepFuoco(`[data-att="${a}"]`);return;}
  if(!FEP.e)return;FEP.e=null;fepVia();if(+b.dataset.i===G.clsIdx){ev.stopPropagation();sfx('ui');resetShow();salaLampo(colCls(G.cls),true);slColosso(G.cls);fepFuoco(`[data-i="${G.clsIdx}"]`);}},true);
// la lista si ridisegna: chi la scorre col controller o con la tastiera non deve perdere il posto
function fepFuoco(s){const y=document.querySelector('.sel-list').scrollTop;renderSelect();document.querySelector('.sel-list').scrollTop=y;const b=$('clist').querySelector(s);if(b)b.focus({preventScroll:true});}
const _clFp=closeSelect;closeSelect=function(ok){if(ok&&FEP.e)return;if(FEP.e){FEP.e=null;fepVia();}const r=_clFp.apply(this,arguments);if(G.state!=='select'&&T2.pronta)fepGiusto();return r;};
{const st=document.createElement('style');st.textContent='#clist.ferro small{white-space:nowrap}#clist.ferro .xpbar{display:none}.cl.lock.att{opacity:.86}.cl.lock.att b{color:var(--ink)}.cl.att[aria-pressed=true]{opacity:1}.att-st{margin:0;font-size:13.5px;line-height:1.4;color:var(--ink)}';document.head.appendChild(st);}
fepGiusto();
