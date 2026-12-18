/* =========================================================
   INTERFACCIA: avvisi che non coprono più l'interfaccia, tasti del telefono leggibili,
   targhette che non si sovrappongono, opzione "Riduci lampi", miniature senza scatti
   ========================================================= */
{const st=document.createElement('style');st.textContent=`
/* avvisi "Novità": sotto la barra in alto, più larghi e bassi, su fondo pieno */
body.ntip-on #tutBox{top:calc(72px + env(safe-area-inset-top,0px));width:min(460px,calc(100vw - 300px));background:rgba(10,8,14,.9);padding:6px 14px 8px}
body.ntip-on #evHud{top:calc(58px + env(safe-area-inset-top,0px));left:auto;right:calc(16px + env(safe-area-inset-right,0px));transform:none}
@media (max-width:640px){body.ntip-on #tutBox{width:calc(100vw - 32px)}}
/* telefono: scritta Schivata intera, mosse non ancora sbloccate ridotte all'icona con il livello */
#bDash{font-size:8.5px;letter-spacing:0}
body.is-touch #abilBar .ab.lock{min-width:0;padding:0 8px;gap:4px}
body.is-touch #abilBar .ab.lock .nm b{display:none}
body.is-touch #abilBar .ab.lock .ico,body.is-touch #abilBar .ab.lock .ico svg{width:20px;height:20px}
#newsBox .nb{box-sizing:border-box;padding-bottom:0}#newsBox button{position:sticky;bottom:0;margin:10px 0 12px}
@media (max-height:480px){#newsBox li{font-size:12px}#newsBox ul{gap:4px}#newsBox h2{font-size:18px;margin-bottom:6px}}
/* frecce ai bordi */
.edge-warn{position:fixed;right:calc(8px + env(safe-area-inset-right,0px));z-index:5;width:26px;height:26px;margin-top:-13px;pointer-events:none;color:#f3ead7;opacity:.6}
.edge-warn[hidden]{display:none}
.edge-warn svg{width:100%;height:100%;fill:currentColor;stroke:#0a0810;stroke-width:1.6;stroke-linejoin:round}
.edge-warn.l{right:auto;left:calc(8px + env(safe-area-inset-left,0px));transform:scaleX(-1)}
.edge-warn.hot{color:#ff5a3c;opacity:1;width:34px;height:34px;margin-top:-17px}
/* vita bassa */
#lowHp{position:fixed;inset:0;pointer-events:none;z-index:3;opacity:0;transition:opacity .4s;box-shadow:inset 0 0 90px 18px rgba(200,16,28,.6)}
#lowHp.on{opacity:.75;animation:lowhp .9s ease-in-out infinite}
@keyframes lowhp{50%{opacity:.4}}
/* riduci lampi */
body.calm #lowHp.on{animation:none;opacity:.5}
body.calm #abilFlash,body.calm #pdFx,body.calm #cfFlash{display:none}
body.calm #hurt{background:radial-gradient(ellipse at center,transparent 60%,rgba(200,20,30,.28))}
@media (prefers-reduced-motion:reduce){#lowHp.on{animation:none}}
button:focus-visible,.card:focus-visible{outline:3px solid #7ff0e4;outline-offset:2px}
`;document.head.appendChild(st);}
document.body.classList.toggle('is-touch',isTouch);

/* ---------- opzione Riduci lampi ---------- */
{const l=document.createElement('label');l.className='check';l.innerHTML='<input type="checkbox" id="optCalm"><span>Riduci lampi e movimenti della telecamera</span>';$('optShake').closest('label').after(l);
  const on=()=>{document.body.classList.toggle('calm',!!SETTINGS.calm);$('optCalm').checked=!!SETTINGS.calm;};
  $('optCalm').addEventListener('change',()=>{SETTINGS.calm=$('optCalm').checked;store.set('settings',SETTINGS);on();});const _osC=openSettings;openSettings=function(){const r=_osC.apply(this,arguments);on();return r;};on();}

/* ---------- gli avvisi aspettano che sparisca il titolo del piano ---------- */
const _sfTip=startFloor;startFloor=function(){const r=_sfTip.apply(this,arguments);if(!NT.cur)NT.gap=Math.max(NT.gap,3.2);return r;};

/* ---------- targhette dei nemici d'élite: se si toccano si impilano ---------- */
const _etUi=updEliteTags;
updEliteTags=function(){_etUi();if(!elTags.size)return;const L=[];
  for(const [e,el] of elTags){if(e.dead)continue;let [x,y]=toScreen(e.x,e.y+e.h*(e.sc||1)+0.9,0);y=Math.max(y,92);if(!el._w)el._w=el.offsetWidth||90;L.push({el,x,y,w:el._w});}
  L.sort((a,b)=>b.y-a.y);const put=[];
  for(const t of L){for(let k=0;k<6;k++){const h=put.find(q=>Math.abs(q.x-t.x)<(q.w+t.w)/2+4&&Math.abs(q.y-t.y)<20);if(!h)break;t.y=h.y-20;}put.push(t);t.el.style.transform=`translate(${t.x}px,${t.y}px) translate(-50%,-100%)`;}};

/* ---------- miniature: mai disegnate nel mezzo della lotta ----------
   Raccogliere un oggetto ricostruiva un eroe intero solo per disegnarne l'icona: uno scatto ben visibile.
   Durante la lotta si usa il simbolo, la miniatura si prepara quando il piano è libero. */
const THQ={done:new Set(),q:[]};
const thKey=o=>[o.slot||o.type,o.rarity,o.effect||'',o.v||0,o.slot?G.cls.id+skinOf(G.cls.id):''].join('|');
const _thQ=thumb;
thumb=function(o){if(!o)return _thQ(o);const k=thKey(o),busy=G.scene==='tower'&&(G.state==='play'||G.state==='enter')&&!G.safe;
  if(busy&&!THQ.done.has(k)){if(!THQ.q.some(x=>x.k===k))THQ.q.push({k,o});return '';}THQ.done.add(k);return _thQ(o);};
setInterval(()=>{if(!THQ.q.length)return;if(G.scene==='tower'&&!(G.state==='climb'||G.state==='upgrade'||G.state==='pause'||G.safe))return;
  const x=THQ.q.shift();try{if(x.k===thKey(x.o)){THQ.done.add(x.k);_thQ(x.o);}}catch(e){}},200);
