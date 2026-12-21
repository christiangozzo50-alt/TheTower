/* =========================================================
   CONSIGLI PRIMA DI SALIRE
   Alla prima scalata dopo un aggiornamento il gioco si ferma e spiega le novità che servono in torre, una scheda alla volta.
   Non si può saltare: ogni scheda resta almeno 3 secondi, poi si va avanti col tasto. Ogni scheda si vede una volta sola.
   Le vecchie spiegazioni sparse (ntip, 23-novita.js) coperte da una scheda non compaiono più durante la scalata.
   Per un aggiornamento nuovo: aggiungi in CN_S una scheda con un id mai usato. Chi ha già visto le altre vedrà solo quella.
   In co-op non compare (gli altri non si possono fermare): resta per la prima scalata da soli.
   ========================================================= */
const CN_ATT=3;      // secondi prima di poter andare avanti
const CN_I={
 stella:'<path d="M12 1.5 14 10l8.5 2-8.5 2-2 8.5-2-8.5L1.5 12 10 10z" fill="#ffe14a"/>',
 escl:'<path d="M9.5 2h5l-1.2 12h-2.6z" fill="#ff4a30"/><circle cx="12" cy="19" r="2.3" fill="#ff4a30"/>',
 barra:'<rect x="1.5" y="8.5" width="21" height="7" fill="none" stroke="#f3ead7" stroke-width="1.5"/><rect x="3.5" y="10.5" width="10" height="3" fill="#ffe14a"/>',
 cambia:'<path d="M4 9h12l-3.5-3.5M20 15H8l3.5 3.5" fill="none" stroke="#7fe08a" stroke-width="2.2"/>',
 barile:'<path d="M6 3h12c2 5 2 13 0 18H6C4 16 4 8 6 3z" fill="#b8322a"/><path d="M4.7 8h14.6M4.7 16h14.6" stroke="#3c3c44" stroke-width="1.8"/><path d="M12 8.8c2.6 2.4 2.6 5.6 0 6.4-2.6-.8-2.6-4 0-6.4z" fill="#ffc35a"/>',
 lampad:'<path d="M12 1v8M12 9 4 14M12 9l8 5" stroke="#9aa0aa" stroke-width="1.6" fill="none"/><path d="M3 15h18" stroke="#9aa0aa" stroke-width="2.6"/><path d="M5 13c-1.5-2 0-3.5 0-4.5 1 1.2 1.5 3 0 4.5zM19 13c-1.5-2 0-3.5 0-4.5 1 1.2 1.5 3 0 4.5zM12 14c-1.5-1.6 0-3 0-4 1 1 1.5 2.7 0 4z" fill="#ffc35a"/>',
 spunt:'<path d="m2 19 3.3-13L8.6 19zM8.7 19 12 6l3.3 13zM15.4 19 18.7 6 22 19z" fill="#c4ccd8"/><path d="M1 20.5h22" stroke="#c2301e" stroke-width="2.6"/>',
 muro:'<path d="M2 4h20v16H2z" fill="#6a6474"/><path d="M2 9.3h20M2 14.7h20M8 4v5.3M15 9.3v5.4M7 14.7V20" stroke="#2a2632" stroke-width="1.3"/><path d="m11 4 2.5 4.5-3.5 3.5 3.5 3.5L11.5 20" stroke="#ffc45a" stroke-width="2" fill="none"/>',
 carta:'<rect x="5" y="2" width="14" height="20" fill="#1c1826" stroke="#8fd0ff" stroke-width="1.6"/><path d="M13 5.5 8.5 13H12l-1 5.5 4.5-7.5H12z" fill="#8fd0ff"/>',
 evo:'<rect x="5" y="2" width="14" height="20" fill="#2a2010" stroke="#ffd27a" stroke-width="1.8"/><path d="m12 6 1.7 4.3 4.3 1.7-4.3 1.7L12 18l-1.7-4.3L6 12l4.3-1.7z" fill="#ffd27a"/>',
 voto:'<circle cx="12" cy="12" r="10" fill="none" stroke="#ffd27a" stroke-width="1.6"/><path d="M15.5 8.3c-1.2-1.9-6.3-1.9-6.3.9 0 2.9 6.4 1.9 6.4 5 0 3-5.6 3-7.2.6" fill="none" stroke="#ffd27a" stroke-width="2.4"/>',
 benda:'<rect x="3" y="7" width="18" height="10" fill="#f3ead7"/><path d="M12 8.8v6.4M8.8 12h6.4" stroke="#d94b3a" stroke-width="2.4"/>',
 sigillo:'<circle cx="12" cy="13" r="8.500" fill="#c4d6ea" stroke="#ffd27a" stroke-width="2"/><path d="m12 7.500 1.500 4 4 1.500-4 1.500-1.500 4-1.500-4-4-1.500 4-1.500z" fill="#2f6fd0"/><circle cx="12" cy="2.800" r="1.600" fill="none" stroke="#ffd27a" stroke-width="1.400"/>',
 picchia:'<path d="M2 17h20v3.500H2z" fill="#8a6a4a"/><path d="M12 2v10M7.500 8 12 13l4.500-5" fill="none" stroke="#ffd27a" stroke-width="2.600"/><path d="M3 14.500h4M17 14.500h4" stroke="#ff8a3a" stroke-width="2"/>',
 pacco:'<path d="M4 11h16v10H4z" fill="#b3263a"/><path d="M2.500 7h19v4.500h-19z" fill="#d8374d"/><path d="M10.300 7h3.400v14h-3.400z" fill="#ffd27a"/><path d="M12 7C8.500 7 6 6 6.500 3.800 7.200 1.500 11 2.500 12 7zM12 7c3.500 0 6-1 5.500-3.200C16.800 1.500 13 2.500 12 7z" fill="none" stroke="#ffd27a" stroke-width="1.800"/>',
 invia:'<path d="M4 9h16l-1.500 12h-13z" fill="#8a5a30"/><path d="M8 9c0-7 8-7 8 0" fill="none" stroke="#c9a06a" stroke-width="2"/><path d="M8.500 15h7m-2.800-2.800 2.800 2.800-2.800 2.800" fill="none" stroke="#ffd27a" stroke-width="2"/>',
 letto:'<path d="M2 5v15M2 16h20v4M22 16v-3c0-2-1.5-3-3.5-3H9v6" fill="none" stroke="#c7a8ff" stroke-width="2.2"/><circle cx="5.5" cy="12.5" r="2" fill="#c7a8ff"/>'};
const CN_S=[
 {id:'avvisi1',t:'Quando ti attaccano',k:['avviso','avviso-r'],r:[['stella','Stella gialla','Schiva quando l\'anello si chiude: è una schivata perfetta e il colpo dopo è un contrattacco.'],['escl','Punto esclamativo rosso','Il colpo prende tutta la zona: allontanati o salta via.']]},
 {id:'equilibrio1',t:'Colpisci con astuzia',k:['equilibrio','vario'],r:[['barra','Barra gialla','Guardiani e nemici grossi hanno un equilibrio: svuotalo e crollano a terra.'],['cambia','Cambia colpo','Ripetere sempre la stessa mossa rende meno. Alternale.']]},
 {id:'stanza1',t:'Usa la stanza',k:['barile3','lampadario','spuntoni','segreto','segreto2'],r:[['barile','Barili rossi','Colpiscili e scappa: esplodono dopo un secondo, anche su di te.'],['lampad','Lampadari','Salta e colpiscili: cadono sui nemici.'],['spunt','Spuntoni','Feriscono chi ci sta sopra. Scaraventaci i nemici.'],['muro','Muri crepati','Rompili a colpi: dietro c\'è una stanza segreta.']]},
 {id:'carte1',t:'Le carte',k:['carte','evo'],r:[['carta','Carte speciali','Cambiano il modo di combattere. Ognuna si prende al massimo 2 volte.'],['evo','Carta dorata','Porta al massimo due carte che vanno d\'accordo e si evolvono in una molto più forte.']]},
 {id:'salita1',t:'Salendo',k:['voto','bende','santuari13'],r:[['voto','Voto di stile','Veloce, pochi danni e combo lunghe: con A e S guadagni rubini.'],['benda','Bende dai guardiani','Cadono quando il guardiano scende al 75%, 50% e 25% di vita.'],['letto','Santuari ogni 13 piani','Riposati e salva la scalata nel letto.']]},
 {id:'regali1',t:'Fai un regalo',k:[],r:[['invia','Dal mercante','Scegli la merce, tocca «Regala» e cerca il giocatore. Puoi mandare 3 regali al giorno.'],['pacco','Pacchi in arrivo','Quando qualcuno ti fa un regalo, lo trovi nel seminterrato vicino alle scale: avvicinati e scartalo.']]},
 {id:'sigillo1',t:'Colpo in basso e sigillo',k:[],r:[['picchia','Salto e colpo in basso','Su una piattaforma colpisce solo chi è lì sopra. Per piombare a terra scendi con giù e salto, poi attacca.'],['sigillo','Sigillo del Santuario','Un guardiano, molto di rado, lo lascia cadere: raccoglilo e la prossima scalata può partire dal piano 13.']]}];
const CN={visti:store.get('consigli',{})||{},pronto:false,L:null,i:0,t:0,iv:0,lab:null};
{const st=document.createElement('style');st.textContent=`
#consigli{z-index:58;background:rgba(6,5,10,.86)}
#consigli .panel{width:min(620px,100%);gap:12px}
#consigli h2{font-size:clamp(24px,4.6vw,38px)}
#consigli ul{list-style:none;margin:0;padding:0;display:grid;gap:9px;width:100%;text-align:left}
#consigli li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;align-items:center;padding:9px 14px;background:rgba(20,17,27,.92);border:1px solid rgba(255,210,122,.28)}
#consigli li svg{width:40px;height:40px;display:block}
#consigli li b{display:block;font-family:var(--f-display);font-weight:400;font-size:18px;line-height:1.15;color:#ffd27a}
#consigli li span{display:block;margin-top:2px;font-size:15px;line-height:1.35;color:#f3ead7}
#consigli .big{position:relative;min-width:210px;min-height:48px}
#consigli .big:disabled{background:#3a3340;color:#d8cdb8;cursor:default;transform:none}
#consigli .big i{position:absolute;left:0;bottom:0;height:4px;width:100%;background:var(--ember);transform-origin:0 50%;transform:scaleX(0)}
#consigli .big:disabled i.via{animation:cnBar ${CN_ATT}s linear forwards}
@keyframes cnBar{to{transform:scaleX(1)}}
body.in-consigli :is(.avv-bub,#avv,#avvFr,#evHud,#tutBox,#toast,#banner,#fightMsg,#hint,.mp-tag,.dmg){visibility:hidden!important}
@media (max-height:460px){#consigli{padding:8px 16px}#consigli .panel{width:min(860px,100%);gap:7px}#consigli h2{font-size:22px}#consigli .eyebrow{font-size:10px}
 #consigli ul{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}#consigli li{grid-template-columns:32px minmax(0,1fr);gap:10px;padding:7px 10px}#consigli li svg{width:30px;height:30px}#consigli li b{font-size:15px}#consigli li span{font-size:13px;line-height:1.3}#consigli .big{min-height:44px;padding:9px 26px}}`;document.head.appendChild(st);}
const cnBox=document.createElement('section');cnBox.className='screen';cnBox.id='consigli';cnBox.hidden=true;cnBox.setAttribute('role','dialog');cnBox.setAttribute('aria-labelledby','cnT');
cnBox.innerHTML='<div class="panel"><div class="eyebrow" id="cnN"></div><h2 id="cnT"></h2><ul id="cnL"></ul><button class="big" id="cnOk" disabled><span></span><i></i></button></div>';document.body.appendChild(cnBox);
function cnScheda(){const s=CN.L[CN.i],b=$('cnOk'),u=CN.i===CN.L.length-1,via=u?'Si sale!':'Avanti';$('cnN').textContent='Prima di salire · '+(CN.i+1)+' di '+CN.L.length;$('cnT').textContent=s.t;
  $('cnL').innerHTML=s.r.map(([i,t,d])=>`<li><svg viewBox="0 0 24 24" aria-hidden="true">${CN_I[i]}</svg><div><b>${t}</b><span>${d}</span></div></li>`).join('');cnBox.scrollTop=0;
  b.disabled=true;const tx=b.firstChild,ba=b.lastChild;ba.className='';void ba.offsetWidth;ba.className='via';const fine=Date.now()+CN_ATT*1000;clearInterval(CN.iv);
  const giro=()=>{const m=fine-Date.now();if(m>0){tx.textContent=(u?'Si sale':via)+' tra '+Math.ceil(m/1000);return;}clearInterval(CN.iv);tx.textContent=via;b.disabled=false;if(PAD.on||!isTouch)b.focus();};giro();CN.iv=setInterval(giro,100);}
function cnApri(){CN.L=CN_S.filter(s=>!CN.visti[s.id]);if(!CN.L.length)return false;CN.i=0;G.state='consigli';clearInput();$('touch').hidden=true;document.body.classList.add('in-consigli');
  CN.lab=window.__LAB;window.__LAB={on:true,pause:true};                     // il tempo del gioco sta fermo davvero: nemici, cronometro, avvenimenti
  cnScheda();cnBox.hidden=false;sfx('ui');return true;}
$('cnOk').onclick=()=>{if($('cnOk').disabled||G.state!=='consigli')return;sfx('ui');const s=CN.L[CN.i];CN.visti[s.id]=1;store.set('consigli',CN.visti);for(const k of s.k)NT.seen[k]=1;store.set('nt-seen',NT.seen);NT.q=NT.q.filter(x=>!s.k.includes(x.k));
  if(++CN.i<CN.L.length)return cnScheda();cnChiudi();};
function cnChiudi(){clearInterval(CN.iv);cnBox.hidden=true;document.body.classList.remove('in-consigli');window.__LAB=CN.lab;CN.lab=null;CN.L=null;clearInput();if(G.state==='consigli'){G.state='play';$('touch').hidden=!isTouch;canvas.focus();}}
// parte al primo istante di gioco del piano, quando l'eroe è entrato
const _sfCn=startFloor;startFloor=function(){const r=_sfCn.apply(this,arguments);CN.pronto=true;return r;};
const _upCn=update;update=function(dt){if(CN.pronto&&G.state==='play'&&G.scene==='tower'){CN.pronto=false;if(!G.tutorial&&!G.pvp&&!G.horde&&!G.safe&&!P.dead&&!MP.live()&&!SPEC.on&&cnApri())return;}return _upCn.apply(this,arguments);};
// se qualcosa porta via dalla scalata (un invito in co-op, per esempio) il tempo riparte subito
setInterval(()=>{if(CN.L&&G.state!=='consigli')cnChiudi();},150);
