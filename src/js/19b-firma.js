/* =========================================================
   FIRMA DELLE SCRITTURE ONLINE
   Tutto quello che si scrive nel database porta la firma dell'account (il token di Firebase).
   own/<nome> dice di chi è un nome: {u: account, p: vecchio codice del giocatore}. Le regole del database
   (strumenti/firebase/regole.json) lasciano scrivere punteggi, statistiche, regali e inviti solo al padrone del nome.
   ========================================================= */
const FIRMA={k:'',ok:false,busy:null,riprova:0};
// chi legge la propria casella o chi scrive si deve firmare; classifica e profili si leggono liberamente
const fbServeFirma=(path,method)=>method!=='GET'||/^(invites|own)\//.test(path);
const fbNome=path=>{const m=/^names\/([^/]+)/.exec(path);return m?decodeURIComponent(m[1]):nameKey(MP.name());};
async function fbReq(path,method,body,q){const L=q?[q]:[],firma=fbServeFirma(path,method);
  if(firma){const tk=await token();if(!tk)throw new Error('serve l\'account');if(method!=='GET'&&!/^own\//.test(path))await nomeMio(fbNome(path));L.push('auth='+encodeURIComponent(tk));}
  // chi manda qualcosa a un altro giocatore dice di chi è il nome con cui si presenta
  if(body&&/^invites\//.test(path)&&body.n)body=Object.assign({},body,{s:nameKey(body.n)});
  const o={method};if(body!==undefined){o.headers={'Content-Type':'application/json'};o.body=JSON.stringify(body);}
  return fetch(`${FB_URL.replace(/\/$/,'')}/${path}.json${L.length?'?'+L.join('&'):''}`,o);}
/* Il nome diventa di questo account. Torna true se è suo, false se è di un altro, null se non si può sapere (rete assente). */
async function nomeMio(k){while(FIRMA.busy)await FIRMA.busy;if(FIRMA.k===k&&(FIRMA.ok||Date.now()<FIRMA.riprova))return FIRMA.ok||null;
  const lavoro=(async()=>{FIRMA.k=k;FIRMA.ok=false;FIRMA.riprova=Date.now()+60000;const p='own/'+encodeURIComponent(k);
    let r=await fbReq(p,'GET');if(!r.ok)return null;let v=await r.json();
    if(!v){r=await fbReq(p,'PUT',{u:AUTH.uid,p:PID});if(r.ok)v={u:AUTH.uid};else if(r.status===401||r.status===403)v={u:''};else return null;}
    if(v.u===AUTH.uid){FIRMA.ok=true;return true;}
    if(k===nameKey(MP.name())&&store.get('nameok',false))FIRMA.altri=k;   // il nome è di un altro account: se ne sceglie uno nuovo
    return false;})();
  FIRMA.busy=lavoro.catch(()=>null);const x=await FIRMA.busy;FIRMA.busy=null;return x;}
/* ---------- account obbligatorio ---------- */
function authPersa(){for(const k in AUTH)delete AUTH[k];store.set('auth',{});}
function accountServe(){if(!authOn()||logged()||!$('nameGate').hidden||!$('account').hidden)return;
  if(store.get('mpname','')&&store.get('nameok',false))openAccountAsk();else openNameGate(false);}
setTimeout(accountServe,700);
// se si esce dall'account o la sessione scade a metà scalata, lo si chiede appena si torna in cantina
setInterval(()=>{if(G.state!=='cellar'||document.hidden)return;accountServe();
  if(FIRMA.altri&&logged()&&$('nameGate').hidden){const n=MP.name();FIRMA.altri='';store.set('nameok',false);openNameGate(false);NG.mode='name';ngModeUi();$('ngIn').value=n;$('ngMsg').textContent=`«${n}» è già di un altro giocatore: scegline uno nuovo.`;}},1500);
// finché l'account manca, i tasti non arrivano al gioco che sta sotto
addEventListener('keydown',e=>{if(logged()||!authOn()||$('nameGate').hidden||e.target.closest&&e.target.closest('#nameGate,#account'))return;e.stopImmediatePropagation();if(e.key!=='Tab')e.preventDefault();},true);
