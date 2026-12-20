/* =========================================================
   L'ICONA DELLA TORRE DI FERRO
   Aperta la seconda torre, il gioco passa da solo all'icona di ferro: scheda del browser, schermata di installazione e icona che il telefono
   prende quando si aggiunge il gioco alla Home. L'icona già sulla Home la disegna il telefono, il gioco non può cambiarla:
   una scheda (una volta sola, poi la si ritrova nelle impostazioni) spiega come rimetterla.
   Su iPhone il browser non vede i progressi dell'app installata: per questo l'indirizzo da aprire porta con sé ?icona=ferro.
   Disegno: strumenti/icone/icone_ferro.py
   ========================================================= */
const ICF={chiesta:/[?&]icona=ferro/.test(location.search),ora:'',ios:/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),
  android:/Android/i.test(navigator.userAgent),app:()=>!!(window.matchMedia&&(matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches||matchMedia('(display-mode: minimal-ui)').matches)||navigator.standalone===true)};
const icfSi=()=>FERRO_OK&&(ICF.chiesta||t2Aperta());
function icfMetti(){const n=icfSi()?'ferro':'re';if(n===ICF.ora)return;ICF.ora=n;const f=n==='ferro'?'icon-ferro-':'icon-';
  for(const [r,h] of [['manifest',n==='ferro'?'manifest-ferro.webmanifest':'manifest.webmanifest'],['apple-touch-icon',f+'180.png'],['icon',f+'192.png']]){const v=document.querySelector(`link[rel="${r}"]`);if(!v||v.getAttribute('href')===h)continue;const l=v.cloneNode();l.setAttribute('href',h);v.replaceWith(l);}
  for(const i of document.querySelectorAll('img.ig-ico'))i.src=f+'192.png';}
/* ---------- la scheda ---------- */
const icfBox=document.createElement('section');icfBox.className='screen';icfBox.id='icona';icfBox.hidden=true;icfBox.setAttribute('role','dialog');icfBox.setAttribute('aria-labelledby','icfT');document.body.appendChild(icfBox);
const icfLink=()=>location.origin+location.pathname+'?icona=ferro';
function icfTesto(){const tel=ICF.ios||ICF.android;
  if(!tel)return '<p>Da adesso il gioco porta l\'icona della Torre di Ferro.</p>';
  const sal=logged()?`I tuoi progressi sono al sicuro nell'account <b>${esc(AUTH.user||'')}</b>: quando riapri il gioco, accedi con quello.`:'<b>Prima crea un account</b> (schermata Amici): se togli il gioco dalla Home senza account, su alcuni telefoni perdi i progressi.';
  const passi=ICF.ios?['Tocca <b>Copia il link</b> qui sotto e aprilo in <b>Safari</b>.','Tocca <b>Condividi</b>, poi <b>Aggiungi alla schermata Home</b>.','Apri il gioco dalla nuova icona e accedi. Solo dopo togli quella vecchia.']
    :['Togli The Tower dalla schermata Home (disinstalla l\'app).','Tocca <b>Copia il link</b> qui sotto prima di farlo, poi aprilo in <b>Chrome</b>.','Tocca il menu <b>⋮</b>, poi <b>Installa app</b>.'];
  if(!ICF.ios)[passi[0],passi[1]]=['Tocca <b>Copia il link</b> qui sotto.','Togli The Tower dalla Home (disinstalla l\'app) e apri il link in <b>Chrome</b>.'];
  return `<p>L'icona che hai già sulla Home la tiene il telefono e non cambia da sola. Per avere quella nuova:</p><ol>${passi.map(p=>`<li>${p}</li>`).join('')}</ol><p class="icf-n">${sal}</p>`;}
function icfApri(da){if(da!=='imp')store.set('icona-ferro',true);ICF.da=da;ICF.st=G.state;if(da!=='imp'){G.state='menu';clearInput();$('touch').hidden=true;$('prompt').hidden=true;}const tel=ICF.ios||ICF.android;
  icfBox.innerHTML=`<div class="icf"><img src="icon-ferro-192.png" alt="Icona con la torre di mattoni e ferro, le ciminiere e un ingranaggio"><div><div class="eyebrow">${da==='imp'?'Torre di Ferro':'Sbloccata con la Torre di Ferro'}</div><h2 id="icfT">Nuova icona del gioco</h2>${icfTesto()}<div class="row"><button class="big" id="icfOk">Ho capito</button>${tel?'<button class="ghost" id="icfCopia">Copia il link</button>':''}</div></div></div>`;
  icfBox.hidden=false;sfx('lvl');$('icfOk').onclick=()=>{sfx('ui');icfChiudi();};const c=$('icfCopia');if(c)c.onclick=()=>{sfx('ui');const ok=()=>{c.textContent='Link copiato';},no=()=>{let i=$('icfL');if(!i){i=document.createElement('input');i.id='icfL';i.readOnly=true;i.value=icfLink();i.setAttribute('aria-label','Link da copiare');c.parentNode.after(i);}i.select();};try{navigator.clipboard.writeText(icfLink()).then(ok,no);}catch(e){no();}};
  setTimeout(()=>{if(PAD.on||!isTouch)$('icfOk').focus();},60);}
function icfChiudi(){icfBox.hidden=true;if(ICF.da==='imp')return;G.state='cellar';$('touch').hidden=!isTouch;canvas.focus();}
addEventListener('keydown',e=>{if(icfBox.hidden||e.code!=='Escape')return;e.preventDefault();e.stopImmediatePropagation();icfChiudi();},true);
// si mostra nel seminterrato, quando non c'è altro davanti
setInterval(()=>{if(!FERRO_OK)return;icfMetti();if(!t2Aperta()||store.get('icona-ferro',false)||G.state!=='cellar'||G.scene!=='cellar'||G.fadeTarget>0||G.tutorial||document.querySelector('.screen:not([hidden])')||!$('nameGate').hidden||!$('installGate').hidden||!$('account').hidden)return;icfApri('gioco');},1500);
/* ---------- dalle impostazioni, sul telefono, la si ritrova ---------- */
if(FERRO_OK&&(ICF.ios||ICF.android)){const b=document.createElement('button');b.className='ghost';b.id='icfImp';b.textContent='Icona della Torre di Ferro';b.hidden=true;b.style.marginTop='10px';b.onclick=()=>{sfx('ui');icfApri('imp');};$('pane-gfx').appendChild(b);
  const _osIc=openSettings;openSettings=function(){const r=_osIc.apply(this,arguments);b.hidden=!t2Aperta();return r;};}
{const st=document.createElement('style');st.textContent=`#icona{z-index:120;background:rgba(8,7,12,.9)}#icona .icf{display:grid;grid-template-columns:auto minmax(0,1fr);gap:22px;align-items:start;max-width:640px;width:calc(100% - 32px);box-sizing:border-box;padding:18px 20px;background:#17131c;border:2px solid #4a3a30;text-align:left}#icona .icf img{width:148px;height:148px;border-radius:32px;image-rendering:pixelated;box-shadow:0 0 0 3px #000,0 10px 40px rgba(255,150,60,.35)}#icona .icf h2{margin:2px 0 8px}#icona .icf p{margin:0 0 8px;line-height:1.45}#icona .icf ol{margin:0 0 10px;padding-left:20px;display:grid;gap:5px;line-height:1.4}#icona .icf .icf-n{font-size:13px;color:var(--ink-2)}#icona .icf .eyebrow{text-align:left}#icona .icf .row{display:flex;gap:10px;justify-content:flex-start;margin-top:6px}#icfL{width:100%;margin-top:8px;font:inherit;font-size:13px;padding:8px;background:#14121a;color:var(--ink);border:1px solid var(--edge);user-select:all}
@media (max-height:460px){#icona .icf{gap:14px;padding:10px 14px}#icona .icf img{width:84px;height:84px;border-radius:20px}#icona .icf h2{font-size:22px;margin:0 0 4px}#icona .icf p,#icona .icf ol{font-size:12.5px;margin-bottom:5px;line-height:1.3;gap:2px}#icona .icf .icf-n{font-size:12px}}`;document.head.appendChild(st);}
icfMetti();
