/* =========================================================
   AVVENIMENTI DEI PIANI, regole comuni: quanti nemici, esperienza, scritta in alto, come si riconoscono ladro e campione.
   Tutto il resto (quando capitano, come si presentano, cosa succede, premi) è in 82-avvenimenti.js
   ========================================================= */
function runXpMul(){return G.event==='giganti'&&G.scene==='tower'?2:1;}
const evHud=document.createElement('div');evHud.id='evHud';evHud.hidden=true;document.body.appendChild(evHud);
{const st=document.createElement('style');st.textContent='#evHud{position:fixed;top:calc(58px + env(safe-area-inset-top,0px));left:50%;transform:translateX(-50%);z-index:40;pointer-events:none;font-family:var(--f-display,inherit);font-size:15px;letter-spacing:.04em;color:#ffd27a;background:rgba(12,10,18,.72);border:2px solid rgba(255,210,122,.45);padding:4px 14px;border-radius:10px;white-space:nowrap}#evHud.warn{color:#ff6a5a;border-color:rgba(255,106,90,.6);animation:evPulse .5s ease-in-out infinite alternate}@keyframes evPulse{to{transform:translateX(-50%) scale(1.08)}}';document.head.appendChild(st);}
const evSolo=()=>MP.host||!MP.live();
function evHudSet(t,warn){if(evHud.textContent!==t)evHud.textContent=t;if(evHud.hidden)evHud.hidden=false;evHud.classList.toggle('warn',!!warn);}
setInterval(()=>{if((G.scene!=='tower'||!G.event||G.state==='over')&&!evHud.hidden)evHud.hidden=true;},400);
const _bqEv=buildQueue;
buildQueue=function(f){const q=_bqEv(f);if(!q.length||q[0]==='boss')return q;
  if(G.event==='giganti')return q.slice(0,Math.max(3,Math.ceil(q.length*0.55)));
  if(G.event==='furia'){const n=Math.round(q.length*0.6);for(let i=0;i<n;i++)q.push(q[Math.floor(Math.random()*q.length)]);}
  return q;};
// ladro e campione si riconoscono anche dagli ospiti grazie al nome che arriva con i nemici
const isThief=e=>e.thief||e.ename==='Ladro di tesori',isChamp=e=>e.champ||/ il Campione$/.test(e.ename||'');
function goldTint(e,k){for(const m of e.parts.mats){m.userData.baseE=ELITE_GOLD;m.userData.baseI=k;}}
