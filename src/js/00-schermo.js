/* =========================================================
   SCHERMO INTERO
   Su iPhone, dall'icona sulla Home, dopo aver girato il telefono il sistema a volte dice uno schermo più basso di quello vero
   (toglie la barra dell'orologio anche se in orizzontale non c'è): sotto restava una striscia nera.
   Qui si prende l'altezza vera e la pagina si allunga fin lì. Nel resto del gioco si usa schermoH(), mai innerHeight.
   ========================================================= */
const SCH={h:0,w0:0,i0:0,iph:/iPhone|iPod/.test(navigator.userAgent),spinte:0};
function schermoH(){return SCH.h||window.innerHeight;}
function schMisura(daResize){const w=window.innerWidth,i=window.innerHeight,a=Math.max(screen.width,screen.height),b=Math.min(screen.width,screen.height);let h=0;
  const app=SCH.iph&&(navigator.standalone===true||!!window.matchMedia&&(matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches));
  // quanto dovrebbe essere alto: si corregge solo se manca poco (una barra), non se è aperta la tastiera
  if(app){const vera=Math.abs(w-a)<=2?b:Math.abs(w-b)<=2?a:0,manca=vera-i;if(vera&&manca>2&&manca<120)h=vera;}
  const cambia=h!==SCH.h||w!==SCH.w0||i!==SCH.i0,nuova=h&&!SCH.h;SCH.w0=w;SCH.i0=i;
  if(h!==SCH.h){SCH.h=h;const R=document.documentElement;R.classList.toggle('sch-alto',!!h);if(h)R.style.setProperty('--schH',h+'px');else R.style.removeProperty('--schH');}
  if(h&&(window.scrollX||window.scrollY))window.scrollTo(0,0);
  // chiede al telefono di rifare i conti: se lo fa, la correzione si toglie da sola
  if(nuova&&SCH.spinte<2){SCH.spinte++;const m=document.querySelector('meta[name=viewport]');if(m){const c=m.getAttribute('content');if(!/minimum-scale/.test(c)){m.setAttribute('content',c+',minimum-scale=1');setTimeout(()=>m.setAttribute('content',c),80);}}}
  if(cambia&&!daResize)window.dispatchEvent(new Event('resize'));}
addEventListener('resize',()=>schMisura(true));
// il telefono girato o riaperto può dare la misura giusta con un attimo di ritardo, e senza avvisare
const schRicontrolla=()=>{SCH.spinte=0;for(const t of [0,60,160,320,600,1000,1600])setTimeout(schMisura,t);};
for(const e of ['orientationchange','pageshow','focusout'])addEventListener(e,schRicontrolla);document.addEventListener('visibilitychange',()=>{if(!document.hidden)schRicontrolla();});
if(window.visualViewport)visualViewport.addEventListener('resize',()=>schMisura());setInterval(schMisura,500);schMisura(true);
