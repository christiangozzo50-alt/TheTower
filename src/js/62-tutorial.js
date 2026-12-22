/* =========================================================
   TUTORIAL: una cosa alla volta, poche parole, e si illumina il tasto giusto
   Prigioni: muoviti, salta, colpisci, schiva, sali. L'abilità si impara al piano 1 (98c-consigli.js).
   Seminterrato: la prima volta solo la scala; armadio e piedistallo dopo la prima scalata, quando servono. Una freccia porta sempre al punto da raggiungere.
   ========================================================= */
const TUT_IC={info:'<path d="M12 3l2.4 5.6 6.1.5-4.6 4 1.4 6L12 16l-5.3 3.1 1.4-6-4.6-4 6.1-.5z"/>',
  move:'<circle cx="12" cy="12" r="8.5"/><path class="tb-osc" d="M7.5 12h9M9.8 9.2L7 12l2.8 2.8M14.2 9.2L17 12l-2.8 2.8"/>',jump:'<path class="tb-su" d="M5.5 14.5L12 8l6.5 6.5M5.5 9L12 2.5 18.5 9"/><path d="M5 20.5h14"/>',
  atk:'<path class="tb-ruo" d="M19.5 3.5l-10 10M19.5 3.5h-4M19.5 3.5v4M9.5 13.5l-2 2M5.5 12l6.5 6.5M4.5 19.5l2.5-2.5"/>',dash:'<path class="tb-osc" d="M3 8h8M2 12h10M3 16h8M14.5 6.5L20 12l-5.5 5.5"/>',abil:'<path class="tb-pul" d="M13 2L5 13.5h6L10 22l9-12.5h-6.5z"/>',
  foe:'<path d="M12 3a7.5 7.5 0 0 0-7.5 7.5c0 2.8 1.4 4.6 3 5.6V20h9v-3.900c1.600-1 3-2.800 3-5.600A7.500 7.500 0 0 0 12 3z"/><path class="tb-pul" d="M9.200 11h.1M14.800 11h.1"/><path d="M10.500 20v-2M13.500 20v-2"/>',
  up:'<path d="M4 20h4v-4h4v-4h4V8h4"/><path class="tb-su" d="M12.500 5.500L16 2l3.500 3.500"/>',gear:'<path d="M8 3L3.500 6l1.700 4L7.500 9.300V20h9V9.300l2.300.7 1.700-4L16 3c-.8 1.500-2.300 2.300-4 2.300S8.800 4.500 8 3z"/>',hero:'<circle cx="12" cy="7" r="4"/><path d="M4.500 21c0-5 3-8 7.500-8s7.500 3 7.500 8z"/>'};
function tutIcona(k){$('tutIc').innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${TUT_IC[k]||TUT_IC.info}</svg>`;}
/* ---------- passi ---------- */
const tkT=(tocco,tasti)=>touchUI()?tocco:tasti,tutBody=k=>{const b=document.body;if(k)b.dataset.tut=k;else delete b.dataset.tut;};
{const V=TUT.slice(),sali0=V[6].init,m=(i,o)=>Object.assign(V[i],o);TUT.length=0;TUT.push(
  m(0,{k:'move',ic:'move',t:'Muoviti',x:()=>tkT('Trascina il joystick',`${kl('left')} ${kl('right')}`)}),
  m(1,{k:'jump',ic:'jump',t:'Salta',x:()=>tkT('Due tocchi: doppio salto',`${kl('jump')} due volte: doppio salto`)}),
  m(2,{k:'atk',ic:'atk',t:'Colpisci',x:()=>tkT('Tieni premuto per la combo',`${kl('atk')} tieni premuto per la combo`),at:()=>tutVicino()}),
  m(3,{k:'dash',ic:'dash',t:'Schiva',x:()=>tkT('Un attimo intoccabile. Consuma la barra gialla',`${kl('dash')} un attimo intoccabile. Consuma la barra gialla`),init(){tutSpawn('guard',P.x+(P.x>GATE_X-9?-7:7));},at:()=>tutVicino()}),   // una guardia da schivare davvero
  m(6,{k:'',ic:'up',t:'Sali',x:tutSali,init(){G.tut.final=true;sali0();},at:()=>G.cleared?STAIR_X0:tutVicino()}));}
// la guardia rimasta tiene chiuso il cancello: il testo cambia quando cade
function tutSali(){return tutAlive()?'Sconfiggi la guardia e il cancello si apre':'Oltre il cancello c\'è la scala';}
const CT_TUTTI=[
  {k:'armadio',ic:'gear',t:'Equipaggiati',nome:'Armadio',at:()=>WD_X,x:()=>'Nell\'armadio trovi armi e armature dei forzieri',done:T=>tutVisto(T,WD_X,'wardrobe')},
  {k:'piedistallo',ic:'hero',t:'Scegli il tuo eroe',nome:'Piedistallo',at:()=>PED_X,x:()=>'Qui cambi classe e spendi i punti di livello',done:T=>tutVisto(T,PED_X,'select')},
  {k:'scala',ic:'up',t:'Parti!',nome:'Scala',at:()=>CSCALA+1.3,x:()=>'Ogni 5 piani un guardiano. Più sali, più trovi',done:()=>Math.abs(P.x-CSCALA-1.3)<1.6}];
CTUT.length=0;CTUT.push(CT_TUTTI[2]);
// il passo vale se apri la postazione e torni, o se ci resti davanti un attimo: non obbliga ad aprirla
function tutVisto(T,x,st){if(G.state===st)T.seen=1;if(G.state!=='cellar')return false;if(T.seen)return true;T.vic=Math.abs(P.x-x)<1.5?(T.vic||0)+1/60:0;return T.vic>2.2;}
function tutVicino(){let b=null,d=1e9;for(const e of G.enemies)if(!e.dead){const q=Math.abs(e.x-P.x);if(q<d){d=q;b=e;}}return b?b.x:null;}
/* ---------- scheda ---------- */
tutShow=function(i,n,title,text){const b=$('tutBox'),s=G.ctut?CTUT[i-1]:TUT[i-1]||{};b.hidden=false;b.classList.remove('done');$('tutStep').textContent='';$('tutTitle').textContent=title;$('tutText').innerHTML=text;tutIcona(s.ic);
  $('tutDots').innerHTML=Array.from({length:n},(_,j)=>`<i class="${j<i-1?'ok':j===i-1?'ora':''}"></i>`).join('');b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');document.body.classList.add('tut-on');tutBody(s.k);};
function tutFine(){document.body.classList.remove('tut-on');tutBody('');$('tutGo').hidden=true;}
// freccia verso il punto: sopra al bersaglio se si vede, al bordo dello schermo se è fuori
function tutFreccia(x,y,nome){const g=$('tutGo');if(x==null){g.hidden=true;return;}const [sx,sy]=toScreen(x,y,-.4),m=54,W=innerWidth,l=sx<m,r=sx>W-m;g.hidden=false;g.className=l?'l':r?'r':'d';const t=nome||'';if(g.lastElementChild.textContent!==t)g.lastElementChild.textContent=t;
  g.style.transform=`translate(${clamp(sx,m,W-m)}px,${l||r?innerHeight*.46:clamp(sy,$('tutBox').getBoundingClientRect().bottom+62,innerHeight-60)}px) translate(-50%,-100%)`;}
const _utTut=updTut;updTut=function(dt){_utTut(dt);const T=G.tut;if(!T)return tutFine();const s=TUT[T.step],vivo=s&&G.state==='play'&&!(T.wait>0);tutBody(vivo?s.k:'');tutFreccia(vivo&&s.at?s.at():null,s&&(s.k==='atk'||s.k==='dash'||s.x===tutSali&&!G.cleared)?2.7:4.2);
  if(s&&s.x===tutSali&&vivo){if(!tutAlive()&&!G.cleared){G.cleared=true;sfx('clear');sfx('gate');lockM.emissive.setHex(0x7fe08a);}   // guardia già sconfitta prima di arrivare a questo passo
    const t=tutSali();if($('tutText').textContent!==t)$('tutText').textContent=t;}};
const _ucTut=updCTut;updCTut=function(dt){_ucTut(dt);if(tutArrow)tutArrow.visible=false;const T=G.ctut;if(!T)return tutFine();const s=CTUT[T.step],on=s&&G.scene==='cellar'&&G.state==='cellar';document.body.classList.toggle('tut-on',!!on);tutFreccia(on&&!(T.wait>0)&&Math.abs(P.x-s.at())>1.5?s.at():null,3.9,s&&s.nome);
  for(const el of $('interLabels').children)el.classList.toggle('meta',!!on&&el.textContent.startsWith(s.nome));};
// se parti per la torre prima di finire, il tutorial è finito lo stesso
const _srTut=startRun;startRun=function(){if(G.ctut){G.ctut=null;store.set('tut-done',true);}tutFine();$('tutBox').hidden=true;return _srTut.apply(this,arguments);};
const _ecTut=enterCellar;enterCellar=function(){tutFine();return _ecTut.apply(this,arguments);};
