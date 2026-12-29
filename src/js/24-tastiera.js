
/* =========================================================
   TASTIERA DEL TELEFONO nei moduli (nome, account, amici, chat)
   - toccando un campo la tastiera si apre sempre (focus dentro il tocco, come vuole iPhone)
   - mentre scrivi i tasti non arrivano al gioco
   - con la tastiera aperta il modulo si stringe nella parte visibile dello schermo, così vedi cosa scrivi
   ========================================================= */
const isTextEl=el=>!!el&&(el.tagName==='TEXTAREA'||(el.tagName==='INPUT'&&!/^(range|checkbox|radio|button|submit)$/.test(el.type)));
const KB={on:false,x:0,y:0,t:0,ios:/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)};
addEventListener('touchstart',e=>{const q=e.changedTouches[0];if(q){KB.x=q.clientX;KB.y=q.clientY;}},{passive:true,capture:true});
addEventListener('touchend',e=>{const t=e.target,q=e.changedTouches[0];if(!isTextEl(t)||t.readOnly||t.disabled||(q&&Math.hypot(q.clientX-KB.x,q.clientY-KB.y)>12))return;
  if(document.activeElement===t){   // iPhone: campo già attivo ma tastiera chiusa → si toglie e si rimette il focus dentro il tocco, così si apre
    const vv=window.visualViewport;if(!KB.ios||!vv||vv.height<schermoH()-80||performance.now()-KB.t<700)return;t.blur();}
  KB.t=performance.now();try{t.focus({preventScroll:true});}catch(_){t.focus();}},{passive:true,capture:true});
/* occhio nei campi password: un tocco la mostra, un altro la nasconde; la tastiera resta aperta e il cursore dov'era */
function pwMostra(b,on){const i=b.previousElementSibling;if((i.type==='text')===on)return;const a=i.selectionStart,z=i.selectionEnd,f=document.activeElement===i;i.type=on?'text':'password';
  b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',on?'Nascondi la password':'Mostra la password');if(f)try{i.setSelectionRange(a,z);}catch(_){}}
function pwNascondi(){for(const b of document.querySelectorAll('.pw-eye'))pwMostra(b,false);}
for(const b of document.querySelectorAll('.pw-eye')){b.addEventListener('mousedown',e=>e.preventDefault());b.addEventListener('click',()=>pwMostra(b,b.previousElementSibling.type==='password'));}
function kbFit(){const vv=window.visualViewport,f=document.activeElement,on=isTextEl(f)&&!!vv&&vv.height<schermoH()-80;
  const ov=[...document.querySelectorAll('#account,#nameGate,#friends,#coop,#regala')].filter(o=>!o.hidden);
  document.body.classList.toggle('kb-open',on);
  for(const o of ov){if(on){o.style.top=vv.offsetTop+'px';o.style.height=vv.height+'px';o.style.bottom='auto';}else{o.style.top='';o.style.height='';o.style.bottom='';}}
  if(on&&!KB.on)setTimeout(()=>{try{f.scrollIntoView({block:'center'});}catch(_){}} ,60);
  KB.on=on;}
if(window.visualViewport){visualViewport.addEventListener('resize',kbFit);visualViewport.addEventListener('scroll',kbFit);}
addEventListener('focusin',()=>setTimeout(kbFit,350));addEventListener('focusout',()=>setTimeout(kbFit,120));
{const st=document.createElement('style');st.textContent=`
body.kb-open #account .ig-lead,body.kb-open #nameGate .ig-lead,body.kb-open #nameGate .ig-ico{display:none}
body.kb-open #account,body.kb-open #nameGate{padding:8px 16px;align-items:start}
body.kb-open #account .ig-box,body.kb-open #nameGate .ig-box{gap:6px}
#ngIn,#ngPass,#acUser,#acPass,#acNewPass,#frQ,#coopName,#coopCode,#scIn{-webkit-user-select:text!important;user-select:text!important;touch-action:manipulation}`;document.head.appendChild(st);}
