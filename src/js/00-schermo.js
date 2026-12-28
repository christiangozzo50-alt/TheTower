/* =========================================================
   SCHERMO INTERO
   Su iPhone, dall'icona sulla Home, dopo aver girato il telefono il sistema a volte dichiara uno schermo più basso di quello vero:
   sotto resta una striscia nera. Se succede, la pagina prende l'altezza vera e la TIENE finché il telefono resta in orizzontale:
   la prima versione la toglieva appena il telefono si correggeva, e ricominciava da capo sfarfallando.
   Se la misura cambiasse di continuo, la correzione si spegne da sola. Nel gioco si usa schermoH(), mai innerHeight.
   ========================================================= */
const SCH={h:0,manca:0,cambi:[],spenta:false,iph:/iPhone|iPod/.test(navigator.userAgent)};
function schermoH(){return SCH.h||window.innerHeight;}
function schMetti(h){if(h===SCH.h)return;const t=Date.now();SCH.cambi=SCH.cambi.filter(x=>t-x<15000).concat(t);if(SCH.cambi.length>6){SCH.spenta=true;h=0;}
  SCH.h=h;const R=document.documentElement;R.classList.toggle('sch-alto',!!h);if(h)R.style.setProperty('--schH',h+'px');else R.style.removeProperty('--schH');window.dispatchEvent(new Event('resize'));}
function schMisura(){if(SCH.spenta)return;const w=window.innerWidth,a=Math.max(screen.width,screen.height),b=Math.min(screen.width,screen.height);
  if(Math.abs(w-a)>2){SCH.manca=0;schMetti(0);return;}              // in verticale non serve
  if(SCH.h)return;                                                  // già corretta: resta così
  const m=b-window.innerHeight;if(m>2&&m<120){if(++SCH.manca>=2)schMetti(b);}else SCH.manca=0;}   // due misure uguali di fila, mai un valore di passaggio
if(SCH.iph&&(navigator.standalone===true||matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches))setInterval(schMisura,250);
