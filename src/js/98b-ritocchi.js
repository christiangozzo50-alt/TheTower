/* =========================================================
   RITOCCHI CHIESTI DOPO LA PROVA
   1) Potenzia e Premi: riquadro largo, si vede tutto insieme senza scorrere (anche al piedistallo del santuario)
   2) mercante dei piani: ogni oggetto è a confronto con quello che indossi adesso
   3) uscire dalla scalata chiede conferma
   4) guardiani volanti: ogni tanto atterrano, così li raggiunge anche chi combatte da vicino
   ========================================================= */
/* ---------- 1 · riquadro largo ---------- */
const LARGO=new Set(['pt','pr']);
const _rsLa=renderSelect;renderSelect=function(){const r=_rsLa.apply(this,arguments),on=LARGO.has(G.selTab)&&isUnlocked(G.cls)&&!!$('cstats').querySelector('.cs-tabs');$('classes').classList.toggle('largo',on);
  // le skin da vincere si vedono davvero, addosso all'eroe
  if(on&&G.selTab==='pr')for(const el of $('cstats').querySelectorAll('[data-pv]')){const u=thumbOf(prcKey(G.cls,el.dataset.pv));if(u)el.innerHTML=`<img src="${u}" alt="">`;}
  return r;};
{const st=document.createElement('style');st.textContent=`
@media (min-aspect-ratio:5/4){
#classes.largo{grid-template-columns:auto minmax(110px,1fr) minmax(0,min(66vw,780px));gap:10px}
#classes.largo .sel-list{display:grid;align-content:center;gap:0}#classes.largo .sel-list .eyebrow{display:none}#classes.largo #clist{display:grid!important;grid-template-columns:repeat(2,42px);gap:5px}
#classes.largo .cl{grid-template-columns:1fr;place-items:center;padding:3px;min-height:40px;border-left-width:3px}#classes.largo .cl>span:last-child{display:none}#classes.largo .cl .ico{width:30px;height:30px}
#classes.largo .sel-stats{align-self:center;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:6px 10px;padding:8px 10px;overflow:visible;background:rgba(14,16,22,.86)}
#classes.largo .sel-stats>*{grid-column:1/-1}#classes.largo .sel-stats>div:first-child{grid-column:1;display:flex;flex-wrap:wrap;align-items:baseline;gap:0 10px;min-width:0}#classes.largo .sel-stats>.cs-tabs{grid-column:2;grid-row:1}#classes.largo .cs-tabs button{padding:6px 8px!important;min-height:30px}
#classes.largo #selNome,#classes.largo .role-desc,#classes.largo .sel-stats>.cs-grow,#classes.largo .pts-help{display:none}
:is(#classes.largo,#safePed) .pts-box{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:5px 10px}:is(#classes.largo,#safePed) .pts-box>*{grid-column:1/-1;margin:0}
:is(#classes.largo,#safePed) .pts-box>.pts-head{grid-column:1;display:flex;align-items:center;gap:10px}:is(#classes.largo,#safePed) .pts-box>.rg{grid-column:2;margin:0;padding:3px 8px}:is(#classes.largo,#safePed) .pts-sec small{display:none}
:is(#classes.largo,#safePed) .pts-box{width:100%;max-width:none;box-sizing:border-box}:is(#classes.largo,#safePed) .pts-sec{display:none}
:is(#classes.largo,#safePed) .pts2{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}:is(#classes.largo,#safePed) .pts-sec+.pts2~.pts2{grid-template-columns:repeat(3,minmax(0,1fr));padding-top:6px;border-top:1px solid var(--edge)}
:is(#classes.largo,#safePed) .pt-row{grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"n b" "e b" "p p";gap:1px 6px;padding:5px 7px}:is(#classes.largo,#safePed) .pt-row em{text-align:left;min-width:0}:is(#classes.largo,#safePed) .pt-row .pt-n b{font-size:12.5px;line-height:1.05;overflow-wrap:anywhere;hyphens:auto}:is(#classes.largo,#safePed) .pt-row.ab{column-gap:4px}:is(#classes.largo,#safePed) .pt-row.ab .ico{display:none}:is(#classes.largo,#safePed) .pt-row.ab .pt-n b{grid-column:1/-1}
:is(#classes.largo,#safePed) .pt-row button{min-height:32px;min-width:34px}:is(#classes.largo,#safePed) .pt-row .pt-n small{display:none}
#classes.largo .prc{grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}#classes.largo .prc-r{grid-template-columns:auto minmax(0,1fr);grid-template-rows:1fr auto;gap:4px 8px;padding:6px;min-height:0;align-items:center}
#classes.largo .prc-r>i{position:absolute;top:3px;left:6px;font-size:15px;text-align:left;text-shadow:1px 1px 0 #000;z-index:1}#classes.largo .prc-r{position:relative}#classes.largo .prc-i{width:54px;height:72px}#classes.largo .prc-i img{height:72px;image-rendering:pixelated}#classes.largo .prc-i svg{width:36px;height:36px}
#classes.largo .prc-r>button,#classes.largo .prc-r>em{grid-column:1/-1;width:100%;text-align:center;min-height:30px;line-height:30px;padding:0}#classes.largo .prc-r:not(.pronto):not(.fatto) .prc-i{filter:grayscale(.7) brightness(.6)}
#safePed .panel{width:min(900px,100%);max-height:100%;gap:8px}}
@media (min-aspect-ratio:5/4) and (max-height:470px){#classes.largo .cs-sub{font-size:11px}#classes.largo .prc-i{width:46px;height:60px}#classes.largo .prc-i img{height:60px}#classes.largo .pt-row .pt-n small,#safePed .pt-row .pt-n small{display:none}#safePed .eyebrow{display:none}#safePed h2{font-size:22px;margin:0}#safePed .panel{padding-block:8px}:is(#classes.largo,#safePed) .rg small{display:none}}
#classes.largo .cs-sub{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
@media (min-aspect-ratio:5/4) and (max-height:400px){#safePed .pts-help{display:none}#safePed .panel{padding-block:0}}
@media (min-aspect-ratio:5/4) and (max-width:720px){#classes.largo{grid-template-columns:auto minmax(60px,1fr) minmax(0,71vw);gap:8px}#classes.largo .sel-stats{padding:8px}#classes.largo .pts-box{padding:7px}:is(#classes.largo,#safePed) .pt-row{padding:4px 5px}:is(#classes.largo,#safePed) .pt-row .pt-n b{font-size:11px}#classes.largo .pt-row button{min-width:28px;width:28px}#classes.largo .pt-row button.ab-buy{width:auto;padding:0 4px}#classes.largo .prc-r{padding:5px;gap:3px 5px}#classes.largo .prc-i{width:30px}#classes.largo .prc-i svg{width:26px;height:26px}#classes.largo .prc-r b{font-size:11px;letter-spacing:-.02em}#classes.largo .prc-r small{font-size:10px}#classes.largo .rg{font-size:11px;line-height:1.15}#classes.largo .cs-tabs button{padding:6px 5px!important}}
/* il tetto dei 70 punti occupa l'ottava casella, vuota: in un riquadro suo spingeva le mosse speciali sotto «Conferma», dove non si potevano toccare */
.pt-row.tot{display:none}
@media (min-aspect-ratio:5/4){:is(#classes.largo,#safePed) .pts-tot{display:none}:is(#classes.largo,#safePed) .pt-row.tot{display:grid;grid-template-columns:minmax(0,1fr);grid-template-areas:"n" "e" "p";background:rgba(255,210,122,.09);box-shadow:inset 2px 0 0 #ffd27a}:is(#classes.largo,#safePed) .pt-row.tot .pts-bar{grid-area:p;height:5px}
#classes.largo .sel-stats:has(.pts-box){max-height:100%;overflow:hidden auto;scrollbar-width:thin}}
/* scheda Abilità: il pulsante sta sotto la barra, intero (prima usciva dal bordo) */
/* il + acceso è oro, quello che non si può premere è spento */
.pt-row button[data-pt]{border:1px solid #ffd27a;background:#ffb347;color:#201204}.pt-row button[data-pt]:hover{background:#ffd27a}.pt-row button[data-pt]:disabled{border-color:var(--edge);background:rgba(255,255,255,.05);color:var(--ink-2);opacity:.55;cursor:default}
#classes:not(.largo) .cs-tabs:has(.prc-tab){flex-wrap:wrap}#classes:not(.largo) .cs-tabs:has(.prc-tab) button{min-width:max-content;padding-inline:6px}
#cstats .ab-pow{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:5px 8px}#cstats .ab-pow .pips{grid-column:1/-1;display:flex;width:100%}#cstats .ab-pow .pips i{flex:1;height:6px}#cstats .ab-pow .mini{white-space:nowrap;font-size:12px;letter-spacing:.02em;padding:4px 10px;color:#ffd27a;border-color:#ffd27a}#cstats .ab-pow .mini:disabled{color:var(--ink-2);border-color:var(--edge)}
@media (min-aspect-ratio:5/4) and (max-width:790px){:is(#classes.largo,#safePed) .pt-row .pt-n b{font-size:11px}}
body:has(#safePed:not([hidden])) #abilBar{visibility:hidden}
@media (min-aspect-ratio:5/4) and (max-height:470px){#classes.largo .cl{min-height:36px;padding:1px}#classes.largo .cl .ico{width:28px;height:28px}}
@media (min-aspect-ratio:5/4) and (max-height:380px){#classes.largo{padding-block:6px;gap:6px}#classes.largo .sel-actions .big,#classes.largo .sel-actions .ghost{min-height:34px;padding-block:4px}#classes.largo .prc-i{width:36px;height:46px}#classes.largo .prc-i img{height:46px}#classes.largo .prc-r>button,#classes.largo .prc-r>em{min-height:26px;line-height:26px}#classes.largo .cl{min-height:34px;padding:1px}#classes.largo .cl .ico{width:26px;height:26px}}
.mbx-cf{flex:1;align-content:start;display:grid;gap:2px;width:100%;margin-top:2px}.mbx-cf>em{display:block;font-style:normal;font-weight:700;font-size:12px;line-height:1.25;padding:2px 4px;color:#14100a;background:#b9a988}.mbx-cf>em.su{background:#7fe08a}.mbx-cf>em.giu{background:#ff8a7a}.mbx-cf .wr-st{gap:1px;font-size:12px;text-align:left}.mbx-cf>small{letter-spacing:0!important;text-transform:none!important;font-size:11px!important;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
`;document.head.appendChild(st);}
/* ---------- 2 · mercante: a confronto con quello che indossi ---------- */
const mbAdesso=o=>o.slot?G.gear[o.slot]:G.weapon;
// quanto cambia in meglio o in peggio, in percentuale: danno per le armi, resistenza e forza insieme per l'armatura
function mbCambio(o){const v=mbAdesso(o);if(!o.slot)return v&&v.dmg?Math.round((o.dmg/v.dmg-1)*100):100;const a=megForza(G.gear),b=megForza(Object.assign({},G.gear,{[o.slot]:o}));return Math.round((b/a-1)*100);}
const _mcRi=merchCard;merchCard=function(of,i){const h=_mcRi.apply(this,arguments);if(of.kind==='u')return h;const o=of.o,v=mbAdesso(o),k=mbCambio(o),arma=!o.slot,
  t=!v?`Non hai ancora ${o.slot==='guanti'?'guanti':o.slot==='elmo'?'un elmo':'una corazza'}`:k>0?`Più ${o.slot==='guanti'?'forti di quelli':'forte di '+(o.slot==='elmo'?'quello':'quella')} che hai: +${k}%`:k<0?`Più ${o.slot==='guanti'?'deboli di quelli':'debole di '+(o.slot==='elmo'?'quello':'quella')} che hai: −${-k}%`:'Forza uguale a quella che hai';
  return h.replace(/<p>[\s\S]*?<\/p>/,()=>`<div class="mbx-cf"><em class="${!v||k>0?'su':k<0?'giu':''}">${t}</em><div class="wr-st">${wrStats(o,v)}</div>${arma&&o.effect?`<small>${cap(EFFECTS[o.effect].desc)}</small>`:''}<small>${v?'Adesso: '+esc(v.name)+(v.up?' +'+v.up:''):'Adesso: niente'}</small></div>`);};
/* ---------- 3 · uscire dalla scalata ---------- */
{const b=$('pauseQuit'),via=b.onclick;b.onclick=function(ev){if(G.state!=='pause'||G.scene!=='tower'||G.tutorial)return via.call(b,ev);const f=G.floor,osp=MP.live(),sv=getSave();
  const d=G.pvp?'La sfida finisce qui e la perdi.':G.horde?'L\'Orda finisce qui: il tuo risultato viene salvato.':`La scalata finisce al piano ${PN(f)}. ${sv?`Potrai riprendere dal santuario del piano ${PN(sv.f)}, dove hai riposato.`:'La prossima volta riparti dall\'inizio.'} Livelli, rubini e oggetti trovati restano tuoi.${osp?MP.host?' Anche i tuoi compagni torneranno indietro.':' I tuoi compagni continuano senza di te.':''}`;
  $('pause').hidden=true;G.state='ask';askOpen({ey:'In pausa',t:'Vuoi davvero uscire?',d,yes:'Esci dalla scalata',no:'Resta nella torre',onYes(){G.state='pause';quitToCellar();},onNo(){G.state='pause';$('pause').hidden=false;$('resumeBtn').focus();}});$('askNo').focus();};}
/* ---------- 4 · i guardiani volanti atterrano ---------- */
const POSA_B={gargoyleLord:{ogni:1,t:3.4}},posaDi=e=>POSA_B[e.arch]||{ogni:2,t:3};
const _bkPo=bKit;bKit=function(e,dt,dir,dist,rage,sp){
  if(e.state==='posaB'){if(!(e.brk>0)){e.warn=0;e.face=dir;e.vx*=.86;e.vy=(.3-e.y)*8;if(!e.giu&&e.y<.8){e.giu=true;e.landT=.25;shake(.4);sfx('slam');burst(e.x,.2,0xb9ad98,24,7,2);popNum(e.x,e.y+e.h+.9,'Riprende fiato!','crit');}
      e.x=bkX(e.x+e.vx*dt);e.y=clamp(e.y+e.vy*dt,.3,CEIL-e.h-.2);}if(e.t>posaDi(e).t){e.state='move';e.t=0;e.nMv=0;}return true;}
  const era=e.state,r=_bkPo.apply(this,arguments);if(!e.fly||e.arch==='dragon')return r;
  if(e.mv&&e.state==='rest'&&era!=='rest')e.nMv=(e.nMv||0)+1;
  // dopo una o due mosse scende; la pausa parte quando la mossa è finita davvero
  if(e.state==='move'&&era==='rest'&&e.nMv>=posaDi(e).ogni&&!e.vanish&&!e.act){e.state='posaB';e.t=0;e.giu=false;}
  return r;};
