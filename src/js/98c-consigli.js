/* =========================================================
   CONSIGLI UN PO' ALLA VOLTA
   Ogni cosa si spiega quando la incontri: un riquadro breve in alto, al massimo uno per piano, senza fermare il gioco e mai mentre combatti.
   - A inizio piano (da soli): i nemici aspettano finché il riquadro è aperto. Se attacchi subito il combattimento parte e, se non hai
     avuto il tempo di leggere, il consiglio torna una volta in un piano dopo.
   - In co-op i nemici non possono aspettare: il consiglio arriva a stanza libera.
   - Le carte si spiegano nella loro schermata, l'armadio e il piedistallo tornando nel seminterrato (62-tutorial.js).
   - Se non usi mai una mossa il gioco te la ricorda, una volta sola. Quando muori il consiglio riguarda chi ti ha sconfitto.
   Per una novità futura: una riga in GU_T con una chiave mai usata, e ntip('chiave') nel punto in cui compare.
   ========================================================= */
const CN_I={
 stella:'<path d="M12 1.5 14 10l8.5 2-8.5 2-2 8.5-2-8.5L1.5 12 10 10z" fill="#ffe14a"/>',
 escl:'<path d="M9.5 2h5l-1.2 12h-2.6z" fill="#ff4a30"/><circle cx="12" cy="19" r="2.3" fill="#ff4a30"/>',
 barra:'<rect x="1.5" y="8.5" width="21" height="7" fill="none" stroke="#f3ead7" stroke-width="1.5"/><rect x="3.5" y="10.5" width="10" height="3" fill="#ffe14a"/>',
 cambia:'<path d="M4 9h12l-3.5-3.5M20 15H8l3.5 3.5" fill="none" stroke="#7fe08a" stroke-width="2.2"/>',
 barile:'<path d="M6 3h12c2 5 2 13 0 18H6C4 16 4 8 6 3z" fill="#b8322a"/><path d="M4.7 8h14.6M4.7 16h14.6" stroke="#3c3c44" stroke-width="1.8"/><path d="M12 8.8c2.6 2.4 2.6 5.6 0 6.4-2.6-.8-2.6-4 0-6.4z" fill="#ffc35a"/>',
 lampad:'<path d="M12 1v8M12 9 4 14M12 9l8 5" stroke="#9aa0aa" stroke-width="1.6" fill="none"/><path d="M3 15h18" stroke="#9aa0aa" stroke-width="2.6"/><path d="M5 13c-1.5-2 0-3.5 0-4.5 1 1.2 1.5 3 0 4.5zM19 13c-1.5-2 0-3.5 0-4.5 1 1.2 1.5 3 0 4.5zM12 14c-1.5-1.6 0-3 0-4 1 1 1.5 2.7 0 4z" fill="#ffc35a"/>',
 spunt:'<path d="m2 19 3.3-13L8.6 19zM8.7 19 12 6l3.3 13zM15.4 19 18.7 6 22 19z" fill="#c4ccd8"/><path d="M1 20.5h22" stroke="#c2301e" stroke-width="2.6"/>',
 colata:'<path d="M5 2h14l-3 7H8z" fill="#7a6a62"/><path d="M10 9h4v9h-4z" fill="#ff8a2a"/><path d="M3 18.500h18v2.500H3z" fill="#ffc85a"/>',
 muro:'<path d="M2 4h20v16H2z" fill="#6a6474"/><path d="M2 9.3h20M2 14.7h20M8 4v5.3M15 9.3v5.4M7 14.7V20" stroke="#2a2632" stroke-width="1.3"/><path d="m11 4 2.5 4.5-3.5 3.5 3.5 3.5L11.5 20" stroke="#ffc45a" stroke-width="2" fill="none"/>',
 carta:'<rect x="5" y="2" width="14" height="20" fill="#1c1826" stroke="#8fd0ff" stroke-width="1.6"/><path d="M13 5.5 8.5 13H12l-1 5.5 4.5-7.5H12z" fill="#8fd0ff"/>',
 voto:'<circle cx="12" cy="12" r="10" fill="none" stroke="#ffd27a" stroke-width="1.6"/><path d="M15.5 8.3c-1.2-1.9-6.3-1.9-6.3.9 0 2.9 6.4 1.9 6.4 5 0 3-5.6 3-7.2.6" fill="none" stroke="#ffd27a" stroke-width="2.4"/>',
 benda:'<rect x="3" y="7" width="18" height="10" fill="#f3ead7"/><path d="M12 8.8v6.4M8.8 12h6.4" stroke="#d94b3a" stroke-width="2.4"/>',
 picchia:'<path d="M2 17h20v3.500H2z" fill="#8a6a4a"/><path d="M12 2v10M7.500 8 12 13l4.500-5" fill="none" stroke="#ffd27a" stroke-width="2.600"/><path d="M3 14.500h4M17 14.500h4" stroke="#ff8a3a" stroke-width="2"/>',
 pacco:'<path d="M4 11h16v10H4z" fill="#b3263a"/><path d="M2.500 7h19v4.500h-19z" fill="#d8374d"/><path d="M10.300 7h3.400v14h-3.400z" fill="#ffd27a"/><path d="M12 7C8.500 7 6 6 6.500 3.800 7.200 1.500 11 2.500 12 7zM12 7c3.500 0 6-1 5.500-3.200C16.800 1.500 13 2.500 12 7z" fill="none" stroke="#ffd27a" stroke-width="1.800"/>',
 letto:'<path d="M2 5v15M2 16h20v4M22 16v-3c0-2-1.5-3-3.5-3H9v6" fill="none" stroke="#c7a8ff" stroke-width="2.2"/><circle cx="5.5" cy="12.5" r="2" fill="#c7a8ff"/>'};
// d: 'inizio' = a inizio piano, 'fine' = a stanza libera (o al santuario), 'cantina' = nel seminterrato. L'ordine è la precedenza.
const GU_T={
 abil:{d:'inizio',i:'abil',t:'La tua abilità',x:()=>tkT(`Tocca <b>${esc(G.cls.ability.name)}</b>. Si ricarica da sola: usala spesso.`,`${kl('ability')} ${esc(G.cls.ability.name)}. Si ricarica da sola: usala spesso.`),se:()=>G.floor===1&&STATS.runs<2&&!GU.uso.abil,tasto:'abil'},
 equilibrio:{d:'inizio',i:'barra',t:'Barra gialla: equilibrio',x:()=>'Svuotala con colpi diversi e schivate perfette: crolla a terra.'},
 bende:{d:'inizio',i:'benda',t:'Bende dal guardiano',x:()=>'Ne lascia cadere quando scende al 75%, 50% e 25% di vita.'},
 avviso:{d:'inizio',i:'stella',t:'Stella gialla: schiva!',x:()=>'Schiva quando l\'anello si chiude: il colpo dopo è un contrattacco.',tasto:'dash'},
 'avviso-r':{d:'inizio',i:'escl',t:'Punto rosso: via di lì!',x:()=>'Il colpo prende tutta la zona. Allontanati o salta.'},
 colate:{d:'inizio',i:'colata',t:'Colate di metallo',x:()=>'Quando una bocca sul soffitto <b>gocciola</b>, sta per versare. Il metallo brucia te ma anche i nemici: attirali lì sotto.'},
 spuntoni:{d:'inizio',i:'spunt',t:'Spuntoni',x:()=>'Feriscono chi ci sta sopra. Scaraventaci i nemici.'},
 barile3:{d:'inizio',i:'barile',t:'Barile rosso',x:()=>'Colpiscilo e scappa: esplode dopo un secondo, anche su di te.'},
 lampadario:{d:'inizio',i:'lampad',t:'Lampadario',x:()=>'Salta e colpiscilo: cade sui nemici che ci sono sotto.'},
 segreto:{d:'inizio',i:'muro',t:'Muro crepato',x:()=>'Rompilo a colpi: dietro c\'è una stanza segreta.'},
 'mem-dash':{d:'inizio',i:'dash',t:'Prova a schivare',x:()=>tkT('Tocca <b>Schivata</b>: per un attimo sei intoccabile.',`${kl('dash')} per un attimo sei intoccabile.`),se:()=>GU.novizio(3)&&!GU.uso.dash,tasto:'dash'},
 'mem-abil':{d:'inizio',i:'abil',t:'Hai un\'abilità pronta',x:()=>tkT(`Tocca <b>${esc(G.cls.ability.name)}</b>: non tenerla da parte.`,`${kl('ability')} ${esc(G.cls.ability.name)}: non tenerla da parte.`),se:()=>GU.novizio(4)&&!GU.uso.abil,tasto:'abil'},
 'mem-giu':{d:'inizio',i:'picchia',t:'Colpo in basso',x:()=>tkT('Salta e trascina l\'attacco verso il basso: colpisci tutti intorno a te.','Salta, tieni premuto giù e attacca: colpisci tutti intorno a te.'),se:()=>GU.novizio(6)&&!GU.uso.giu},
 vario:{d:'inizio',i:'cambia',t:'Cambia colpo',x:()=>'Ripetere sempre la stessa mossa rende meno. Alternale.'},
 santuari13:{d:'fine',i:'letto',t:'Il santuario',x:()=>'Ne trovi uno ogni 13 piani. Se cadi riparti da qui, coi potenziamenti che avevi arrivando.'},
 salvi:{d:'fine',i:'letto',t:'Da qui non si torna più indietro',x:()=>'Ora ogni santuario salva da solo: se cadi riparti dall\'ultimo, coi potenziamenti che avevi arrivando.',se:()=>GU.visto('santuari13')},
 sigillo2:{d:'fine',i:'stella',t:'L\'altare del Sigillo',x:()=>`Hai ${WARP.n===1?'un Sigillo':WARP.n+' Sigilli'}: all'altare diventa una benedizione che dura fino al santuario dopo.`,se:()=>WARP.n>0},
 segreto2:{d:'fine',i:'muro',t:'Stanza segreta',x:()=>'Può nascondere un tesoro, un santuario o un custode da battere.'},
 mercante:{d:'fine',i:'pacco',t:'Il mercante',x:()=>'Puoi pagare anche con la vita: più l\'oggetto è raro, più costa.'},
 coopxp:{d:'fine',i:'stella',t:'Esperienza in co-op',x:()=>'Va a chi dà il colpo finale.'},
 voto:{d:'fine',i:'voto',t:'Voto di stile',x:()=>'Veloce, pochi danni e combo lunghe: con A e S guadagni rubini.'},
 regali1:{d:'cantina',i:'pacco',t:'Puoi fare un regalo',x:()=>'Dal mercante scegli la merce e tocca «Regala»: 3 al giorno.'}};
const GU={cur:null,t:0,letto:0,att:0,fatto:null,fermo:false,riprova:{},uso:{},piani:0,morte:null,ultimaMorte:'',
  visti:()=>store.get('consigli',{})||{},
  visto:k=>!!NT.seen[k]||!!GU.visti()[k],
  segna(k){const v=GU.visti();v[k]=1;store.set('consigli',v);NT.seen[k]=1;store.set('nt-seen',NT.seen);NT.q=NT.q.filter(x=>x.k!==k);},
  novizio:n=>GU.piani>n&&STATS.best<20};
// chi aveva già letto le vecchie schede (o le legge da un altro dispositivo) non rivede le stesse cose
const GU_VECCHI={avvisi1:['avviso','avviso-r'],equilibrio1:['equilibrio','vario'],stanza1:['barile3','lampadario','spuntoni','segreto','segreto2'],carte1:['carte0','carte','evo'],salita1:['voto','bende','santuari13'],regali1:['regali1'],sigillo1:['mem-giu']};
function guEredita(){const v=GU.visti();let n=0;for(const o in GU_VECCHI)if(v[o])for(const k of GU_VECCHI[o])if(!v[k]){v[k]=1;n++;}if(n)store.set('consigli',v);}
{const st=document.createElement('style');st.textContent=`#tutBox .tb-ic.dis{background:#1c1826;box-shadow:inset 0 0 0 1.5px rgba(255,210,122,.55)}body.ntip-on #tutBox p b{display:inline;font:inherit;font-weight:700;color:#ffd27a}
#upNext.gu{color:#ffe2a0;border:1px solid rgba(255,210,122,.55);border-radius:12px;background:rgba(12,10,16,.9);padding:8px 16px}`;document.head.appendChild(st);}
const guTorre=()=>G.scene==='tower'&&!G.tutorial&&!G.pvp&&!G.horde&&!SPEC.on&&!MP.ghost;
const guLibera=()=>G.safe||G.cleared&&!G.queue.length&&!aliveCount();
/* ---------- quale consiglio tocca adesso ---------- */
function guScegli(d){const s=d==='cantina'?['cantina']:d==='inizio'?['inizio']:MP.live()?['fine','inizio']:['fine'];
  for(const k in GU_T){const T=GU_T[k];if(!s.includes(T.d)||GU.visto(k))continue;if(T.se?d!=='fine'&&T.se():NT.q.some(x=>x.k===k&&guValido(k)))return k;}return null;}
// un oggetto si spiega solo se è davvero in questa stanza, la barra e le bende solo davanti a chi le ha
const GU_HZ={barile3:'barile',lampadario:'lampadario',spuntoni:'spuntoni',segreto:'muro',colate:'colata'};
function guValido(k){if(GU_HZ[k])return(G.haz||[]).some(h=>h.k===GU_HZ[k]&&(k==='spuntoni'||k==='colate'||h.state===0));if(k==='bende')return isBossFloor(G.floor);if(k==='equilibrio')return G.enemies.some(e=>!e.dead&&eqTipo(e));if(k==='santuari13')return!!G.safe;return true;}
function guApri(k,fermo){const T=GU_T[k],b=$('tutBox'),x=T.x();GU.cur=k;GU.fermo=fermo;GU.letto=0;GU.t=3.4+x.replace(/<[^>]+>/g,'').length/24;GU.fatto=G.floor;
  b.hidden=false;b.classList.remove('done');$('tutStep').textContent='';$('tutDots').innerHTML='';$('tutTitle').textContent=T.t;$('tutText').innerHTML=x;
  const dis=CN_I[T.i];$('tutIc').classList.toggle('dis',!!dis);if(dis)$('tutIc').innerHTML=`<svg viewBox="0 0 24 24" aria-hidden="true">${dis}</svg>`;else tutIcona(T.i);
  b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');document.body.classList.add('ntip-on');if(T.tasto)tutBody(T.tasto);sfx('ui');}
function guChiudi(){const k=GU.cur;if(!k)return;GU.cur=null;GU.fermo=false;$('tutIc').classList.remove('dis');if(!G.tutorial&&!G.ctut)$('tutBox').hidden=true;document.body.classList.remove('ntip-on');tutBody('');
  // letto abbastanza (o già riproposto una volta): non torna più
  if(GU.letto>=2.2||GU.riprova[k])GU.segna(k);else GU.riprova[k]=1;}
/* ---------- il giro ---------- */
const _tsGu=tutShow;tutShow=function(){$('tutIc').classList.remove('dis');return _tsGu.apply(this,arguments);};
const _sfGu=startFloor;startFloor=function(f){guChiudi();NT.q=NT.q.filter(x=>!GU_HZ[x.k]);const r=_sfGu.apply(this,arguments);GU.att=0;GU.inizio=true;GU.fatto=null;if(guTorre())GU.piani++;return r;};
const _srGu=startRun;startRun=function(){GU.uso={};GU.piani=0;GU.morte=null;return _srGu.apply(this,arguments);};
function guGiro(dt){
  if(GU.cur){if(G.state!=='play'&&G.state!=='cellar'){if(G.state!=='pause')guChiudi();return;}
    GU.letto+=dt;GU.t-=dt;if(GU.fermo){SCF.fine=Math.max(SCF.fine,G.time+.35);if(G.stT0!=null)G.stT0+=dt;}   // i nemici aspettano, e il tempo del voto con loro
    const lotta=G.scene==='tower'&&!guLibera();if(GU.t<=0||lotta&&(!GU.fermo||P.atk||G.enemies.some(e=>!e.dead&&e.hp<e.maxHp)||GU.colpo))guChiudi();return;}
  GU.colpo=false;
  if(G.scene==='cellar'){if(G.state==='cellar'&&!G.ctut&&newsBox.hidden&&(GU.att+=dt)>1.2){GU.att=0;const k=guScegli('cantina');if(k)guApri(k,false);}return;}
  if(!guTorre()||G.state!=='play'||P.dead||GU.fatto!=null||G.finT>0||scenaOra())return;
  if(guLibera()){GU.inizio=false;if((GU.att+=dt)<2.6)return;GU.att=1.6;const k=guScegli('fine');if(k)guApri(k,false);return;}
  if(!GU.inizio||MP.live())return;
  // inizio piano: un attimo per guardarsi intorno, coi nemici già fermi. Dove c'è un avvenimento parla già il suo cartello
  GU.att+=dt;if(P.atk||GU.att>1.5){GU.inizio=false;return;}if(G.event)return;
  if(GU.att>.45&&(G.enemies.length||!G.queue.length)){GU.inizio=false;const k=guScegli('inizio');if(k)guApri(k,true);}}
const _upGu=update;update=function(dt){const r=_upGu.apply(this,arguments);try{if(dt>0)guGiro(dt);}catch(e){console.warn('consigli',e);}return r;};
/* ---------- mosse usate in questa scalata ---------- */
{let n=0;const _sa=startAttack;startAttack=function(){const r=_sa.apply(this,arguments);if(P.atk&&P.atk.mv==='da')GU.uso.giu=1;return r;};
 const _us=useSlot;useSlot=function(i){const k=SLOT[i]&&SLOT[i].cd,c=k?P[k]:0,r=_us.apply(this,arguments);if(k&&P[k]>0&&!(c>0)){GU.uso.abil=1;GU.colpo=true;}return r;};
 const _up=update;update=function(){const r=_up.apply(this,arguments);if(P.dashN!==n){n=P.dashN;if(n)GU.uso.dash=(GU.uso.dash||0)+1;}return r;};}
/* ---------- le carte: spiegate sotto le carte stesse ---------- */
const GU_C={evo:'<b>Carta dorata:</b> unisce due carte al massimo in una molto più forte.',carte0:'<b>Scegline una:</b> resta con te fino alla fine della scalata.',carte:'<b>Carte speciali:</b> cambiano il modo di combattere. Ognuna si prende al massimo 2 volte.'};
const _ouGu=openUpgrade;openUpgrade=function(){guChiudi();const r=_ouGu.apply(this,arguments),n=$('upNext'),k=['evo','carte0','carte'].find(k=>!GU.visto(k)&&(k==='carte0'||NT.q.some(x=>x.k===k)));n.classList.toggle('gu',!!k);if(k){n.innerHTML=GU_C[k];GU.segna(k);}return r;};
/* ---------- regali: dopo la prima visita alla bottega ---------- */
const _osGu=openShop;openShop=function(){const r=_osGu.apply(this,arguments);ntip('regali1');return r;};
/* ---------- seminterrato: armadio e piedistallo dopo la prima scalata, solo se c'è qualcosa da farci ---------- */
const _scGu=startCellarTut;startCellarTut=function(){store.set('news-v',NEWS_V);CTUT.length=0;CTUT.push(CT_TUTTI[2]);return _scGu.apply(this,arguments);};   // a chi inizia non si mostra l'elenco delle novità
const _ecGu=enterCellar;enterCellar=function(){guChiudi();GU.att=0;const r=_ecGu.apply(this,arguments);guEredita();
  if(!G.ctut&&store.get('tut-done',false)&&STATS.runs>0&&STATS.runs<=6&&G.scene==='cellar'){const L=CT_TUTTI.filter(s=>!GU.visto(s.k)&&(s.k==='armadio'?INV.items.length>0:s.k==='piedistallo'&&prog(G.cls.id).pts>0));
    if(L.length){CTUT.length=0;CTUT.push(...L);for(const s of L)GU.segna(s.k);_scGu();}}
  return r;};
/* ---------- quando muori: il consiglio giusto per come è andata ---------- */
const GU_M={colata:'Le <b>bocche sul soffitto</b> gocciolano per un secondo prima di versare: quando vedi le gocce, spostati.',barile:'I <b>barili rossi</b> esplodono un secondo dopo il colpo: allontanati di qualche passo.',lampadario:'Il <b>lampadario</b> cade dritto: colpiscilo e spostati subito.',spuntoni:'Gli <b>spuntoni</b> si arroventano prima di uscire: quando il ferro diventa rosso, spostati.',
  rosso:'Col <b>punto esclamativo rosso</b> il colpo prende tutta la zona: allontanati o salta.',dot:'<b>Veleno e fuoco</b> continuano a ferirti per un po\': tieni una benda per quel momento.',
  dash:'In questa scalata non hai quasi mai <b>schivato</b>. Quando compare la stella gialla, schiva: per un attimo sei intoccabile.',stam:'Eri senza <b>stamina</b>. Lasciane sempre un po\' per una schivata: si ricarica quando smetti di attaccare.'};
const _pdGu=playerDie;playerDie=function(){const e=CB.src||CB.e,env=G.hurtDa,rosso=CB.rosso,dot=!CB.src&&!env&&!!P.dot,stam=P.stam,r=_pdGu.apply(this,arguments);
  if(P.dead&&guTorre()){const L=[];if(env)L.push(env);else if(dot)L.push('dot');else{if(rosso)L.push('rosso');if(GU.piani>1&&(GU.uso.dash||0)<GU.piani)L.push('dash');if(stam<14)L.push('stam');}
    if(!env&&!dot&&e){const k=e.type==='boss'?'boss:'+e.arch:e.type;if(BEST_TIPS[k])L.push('@'+k);}GU.morte=L;}
  return r;};
const _stGu=showTip;showTip=function(){const r=_stGu.apply(this,arguments),L=GU.morte;GU.morte=null;$('tipScreen').querySelector('.tip-lab').textContent='Consiglio';if(!L||!L.length)return r;
  const k=L.find(x=>x!==GU.ultimaMorte)||L[0];GU.ultimaMorte=k;   // due morti uguali di fila: si prova un consiglio diverso
  if(k[0]==='@'){const n=trNome(k.slice(1));$('tipScreen').querySelector('.tip-lab').textContent=n?'Ti ha sconfitto: '+n:'Consiglio';$('tipText').innerHTML=esc(BEST_TIPS[k.slice(1)]);}else $('tipText').innerHTML=GU_M[k];return r;};
guEredita();
if(/debug/.test(location.search+location.hash))window.__GU={GU,GU_T,NT,G,P,MP,guScegli,startFloor:f=>startFloor(f),openUpgrade:()=>openUpgrade(),die:()=>playerDie(),CB,hurt:(...a)=>hurtPlayer(...a),startTutorial,setClass,showScene,buildLevel,spawnEnemy,input,CTUT,TUT,STATS,INV,prog,SCF,enterCellar:()=>enterCellar(),startRun:()=>startRun(),newsBox,showTip:c=>showTip(c),isBossFloor,GATE_X};
