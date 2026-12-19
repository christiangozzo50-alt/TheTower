
/* =========================================================
   PRIMA DI SALIRE: se nell'armadio c'è qualcosa di meglio di quello che indossi, il gioco te lo dice
   Conta le statistiche (potenziamenti e bonus dei set compresi), solo tra gli oggetti che l'eroe può usare e che nessun altro eroe indossa.
   «Equipaggia il meglio» porta all'armadio, con i pezzi migliori segnati: li scegli tu. Chiudendolo ti ritrovi davanti alla scala.
   ========================================================= */
const MEG={guida:false,ok:false,dopo:null};
const MEG_SLOT=['weapon','elmo','corazza','guanti'],MEG_N={weapon:'Arma',elmo:'Elmo',corazza:'Corazza',guanti:'Guanti'};
// quanto vale un'armatura intera: quanto fai male per quanto resisti, con i bonus dei set
function megForza(g){let hp=0,ar=0,sp=0,cr=0,dm=1;const c={};for(const k in g){const o=g[k];if(!o)continue;hp+=o.hp||0;ar+=o.armor||0;sp+=o.atkSpd||0;cr+=o.crit||0;if(o.set)c[o.set]=(c[o.set]||0)+1;}
  for(const k in c){const n=c[k];if(n<2)continue;const t=n>=3;if(k==='drago'){dm+=t?.2:.1;if(t)hp+=30;}else if(k==='ombra')cr+=t?.12:.05;else if(k==='arcano')dm+=t?.12:.05;else if(k==='sangue'){dm+=t?.1:0;hp+=t?30:10;}}
  return (110+hp)/(1-Math.min(.8,ar))*dm*(1+sp)*(1+cr);}
// {weapon:oggetto, elmo:oggetto...}: solo i posti dove c'è di meglio
function megTrova(){const c=G.cls,eq=eqOf(c.id),libero=i=>!eqOwner(i.id,c.id),out={},cw=loadoutWeapon(c);
  let bw=null;const spec=o=>(o.effect?1:0)+(o.perk?1:0)+(ogEx(o)?1:0);for(const i of INV.items)if(i.w&&i.w.type===c.weapon&&i.id!==eq.weapon&&libero(i)&&i.w.dmg>cw.dmg*(spec(cw)>spec(i.w)?1.08:1)&&Math.round(i.w.dmg)>Math.round(cw.dmg)&&(!bw||i.w.dmg>bw.w.dmg||i.w.dmg===bw.w.dmg&&spec(i.w)>spec(bw.w)))bw=i;if(bw)out.weapon=bw;
  const g=loadoutGear(c),ora=megForza(g),L={};for(const k of ['elmo','corazza','guanti'])L[k]=INV.items.filter(i=>i.g&&i.g.slot===k&&libero(i));
  const sc={};for(let giro=0;giro<3;giro++){let mosso=false;for(const k in L)for(const i of L[k]){if(g[k]===i.g)continue;const v=g[k],p=megForza(g);g[k]=i.g;if(megForza(g)>p*1.004){sc[k]=i;mosso=true;}else g[k]=v;}if(!mosso)break;}
  if(megForza(g)>ora*1.01)for(const k in sc)if(sc[k].id!==eq[k])out[k]=sc[k];return out;}
/* ---------- la finestra ---------- */
const megBox=document.createElement('section');megBox.className='screen';megBox.id='meglio';megBox.hidden=true;document.body.appendChild(megBox);
function megRiga(k,i){const n=i.w||i.g,c=G.cls,v=k==='weapon'?loadoutWeapon(c):loadoutGear(c)[k],R=RARITY[n.rarity],V=v&&RARITY[v.rarity],pic=(o,R)=>`<span class="thumb" style="--rc:${R?R.css:'#4a4658'};--rcg:${R?R.glow:'transparent'}">${o?itemPic(o,SLOT_ICON(k)):svg(SLOT_ICON(k))}</span>`;
  return `<div class="mg-r"><small>${MEG_N[k]}</small>${pic(v,V)}<i class="mg-f" aria-hidden="true">➜</i>${pic(n,R)}<div class="mg-t"><b style="color:${R.css}">${esc(n.name)}${n.up?' +'+n.up:''}</b><div class="wr-st">${wrStats(n,v)}</div></div></div>`;}
function megChiudi(){megBox.hidden=true;}
function megApri(m,vai){MEG.dopo=vai;const L=MEG_SLOT.filter(k=>m[k]),n=L.length;$('climbAsk').hidden=true;G.state='ask';clearInput();
  megBox.innerHTML=`<div class="sh-frame mg-frame" role="dialog" aria-labelledby="mgT"><div class="eyebrow">Prima di salire</div><h2 id="mgT">${n===1?'Hai un pezzo migliore':`Hai ${n} pezzi migliori`}</h2><p class="mb-q">Nell'armadio c'è di meglio di quello che indossi.</p><div class="mg-l">${L.map(k=>megRiga(k,m[k])).join('')}</div>
    <div class="mg-b"><button class="sh-buy" data-mg="armadio">Equipaggia il meglio</button><button class="ghost" data-mg="vai">Inizia comunque</button><button class="mg-no" data-mg="no">Non ancora</button></div></div>`;megBox.hidden=false;sfx('ui');
  // le miniature non ancora pronte si ridisegnano appena arrivano le forme
  clearInterval(MEG.iv);let n2=0;MEG.iv=setInterval(()=>{const q=megBox.querySelector('.mg-l');if(megBox.hidden||!q||++n2>12||n2>1&&!q.querySelector('.mg-f+.thumb svg')){clearInterval(MEG.iv);return;}q.innerHTML=L.map(k=>megRiga(k,m[k])).join('');},450);
  setTimeout(()=>{if(PAD.on||!isTouch)megBox.querySelector('[data-mg=armadio]').focus();},60);}
megBox.addEventListener('click',e=>{const b=e.target.closest('[data-mg]');if(!b)return;sfx('ui');megScegli(b.dataset.mg);});
function megScegli(a){if(megBox.hidden)return;const f=MEG.dopo;megChiudi();MEG.dopo=null;
  if(a==='vai'){G.state='climbask';MEG.ok=true;try{f();}finally{MEG.ok=false;}return;}
  if(a==='no'){G.state='climbask';closeClimbAsk();return;}
  // teletrasporto nell'armadio
  const x=P.x;burst(x,1,0x7ff0e4,34,6,4,.2);fxRing(x,.1,0,0x7ff0e4,2,.5);G.state='menu';sfx('gate');fadeThen(()=>{G.state='cellar';P.x=WD_X;P.vx=0;G.snapCam=true;MEG.guida=true;const m=megTrova();wrSlot=MEG_SLOT.find(k=>m[k])||'weapon';openWardrobe();wrSel=m[wrSlot]?m[wrSlot].id:null;renderWardrobe();G.fadeTarget=0;});}
addEventListener('keydown',e=>{if(e.key==='Escape'&&!megBox.hidden){e.preventDefault();e.stopImmediatePropagation();megScegli('no');}},true);
const _pbMg=padBack;padBack=function(){if(!megBox.hidden){megScegli('no');return true;}return _pbMg.apply(this,arguments);};
// il controllo si fa quando parti davvero (scalata nuova o Orda); riprendere un salvataggio non chiede niente
for(const id of ['caNew','caHorde']){const b=$(id),f=b.onclick;b.onclick=function(ev){if(!MEG.ok){let m={};try{m=megTrova();}catch(e){console.warn('meglio',e);}if(Object.keys(m).length){megApri(m,()=>f.call(b,ev));return;}}return f.call(b,ev);};}
/* ---------- nell'armadio: i pezzi migliori sono segnati ---------- */
const _rwMg=renderWardrobe;renderWardrobe=function(){_rwMg.apply(this,arguments);const q=$('wardrobe');q.classList.toggle('guida',MEG.guida);if(!MEG.guida)return;const m=megTrova();
  for(const b of q.querySelectorAll('.wslot'))if(m[b.dataset.slot])b.insertAdjacentHTML('beforeend','<em class="mg-su">Di meglio</em>');
  const i=m[wrSlot];if(i){const t=q.querySelector(`#wrList .wtile[data-id="${i.id}"]`);if(t){t.classList.add('mg-top');t.insertAdjacentHTML('beforeend','<em class="mg-su">Migliore</em>');if(MEG.vista!==i.id){MEG.vista=i.id;t.scrollIntoView({block:'nearest',inline:'center'});}}}
  const n=Object.keys(m).length;$('wrNote').textContent=n?(i?'':`C'è di meglio per: ${MEG_SLOT.filter(k=>m[k]).map(k=>MEG_N[k].toLowerCase()).join(', ')}.`):'Indossi già il meglio: chiudi e sali la scala.';};
// appena indossi il pezzo segnato si passa al prossimo posto dove c'è di meglio
$('wardrobe').addEventListener('click',e=>{if(!MEG.guida||!e.target.closest('[data-eq]'))return;const m=megTrova();if(m[wrSlot])return;const k=MEG_SLOT.find(k=>m[k]);if(!k)return;clearTimeout(MEG.tm);MEG.tm=setTimeout(()=>{if(G.state!=='wardrobe'||!MEG.guida)return;wrTogli();wrSlot=k;wrSel=m[k].id;SALA.parte=k==='weapon'?null:k;renderWardrobe();},900);});
const _cwMg=closeWardrobe;closeWardrobe=function(){const g=MEG.guida;MEG.guida=false;MEG.vista=null;clearTimeout(MEG.tm);const r=_cwMg.apply(this,arguments);$('wardrobe').classList.remove('guida');if(g&&G.scene==='cellar'){const s=INTER.find(i=>i.id==='stairs');P.x=s.x-.4;P.vx=0;P.face=1;G.snapCam=true;}return r;};
