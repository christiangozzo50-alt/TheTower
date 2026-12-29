
/* =========================================================
   POTENZIAMENTI: LE RUNE CHE SI ACCENDONO
   Tre lastre di pietra spente cadono una dopo l'altra; la luce incide una runa in ognuna (dalla meno alla più rara)
   e la pietra diventa quella della sua rarità. Un tocco durante l'animazione la finisce subito e non sceglie niente.
   Le rarità dei potenziamenti (UPR) e le probabilità (RUP) sono in 10-piani-premi.js, le lastre in 98p-tavole.js.
   ========================================================= */
const TV={run:false,t0:0,okT:0,card:[],raf:0,W:164,H:200,CX:82,CY:74.6,R:30,D:[260,300,380,600,900,1000]};
const TV_NOMI=['Comune','Non comune','Raro','Epico','Leggendario','Evoluzione'],TV_COL=['#e9dfc8','#8df09a','#74c0ff','#cf8dff','#ffc04d','#ff5f6e'];
const tvFermo=()=>!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
{const st=document.createElement('style');st.textContent=`
#upgrade{overflow:hidden;background:radial-gradient(ellipse at 50% 46%,rgba(16,13,22,.72),rgba(6,6,10,.95))}
#upgrade .panel{--tw:min(27vw,276px,calc((100vh - 150px)*.80));gap:8px;width:auto;max-width:100%}
#upgrade h2{font-size:clamp(20px,3.4vw,34px)}#upgrade .lead{font-size:13px;color:var(--ink-2)}
#cards{display:flex;justify-content:center;gap:calc(var(--tw)*.24);width:auto;margin:calc(var(--tw)*.15) 0 calc(var(--tw)*.03);container-type:normal}
#cards .card,#upVia .card{position:relative;box-sizing:border-box;width:var(--tw);height:calc(var(--tw)/.82);flex:none;padding:0;border:0;background:none;clip-path:none;overflow:visible;box-shadow:none;display:block;color:var(--ink);transition:transform .16s;font-size:calc(var(--tw)*.055)}
#cards .card:hover,#cards .card:focus-visible{background:none;transform:none;outline:0}
#cards .card.tv-on:hover,#cards .card.tv-on:focus-visible,#cards .card.tv-on.padsel{transform:translateY(-6px) scale(1.035);box-shadow:none}
.tv-l,.tv-c{position:absolute;left:-21%;top:-25.5%;width:142%;height:142%;pointer-events:none;image-rendering:pixelated}
.tv-l{background:var(--ti0) center/100% 100% no-repeat;filter:brightness(.34) saturate(.5);transition:filter .3s}
.tv-on .tv-l{background-image:var(--ti);filter:none}
#cards .card.tv-on:hover .tv-l,#cards .card.tv-on:focus-visible .tv-l,#cards .card.tv-on.padsel .tv-l{filter:brightness(1.1) drop-shadow(0 0 4px var(--rc))}
.tv .card-icon{position:absolute;left:50%;top:27.5%;width:36%;height:auto;aspect-ratio:1;transform:translate(-50%,-50%);background:none;border:0;color:var(--rc);filter:drop-shadow(0 0 5px var(--rc))}
.tv .card-icon svg{width:74%;height:74%}
.tv .rar{position:absolute;left:50%;top:51.4%;transform:translate(-50%,-50%);padding:1px 8px;background:#100d14;border:1px solid var(--rc);color:var(--rc);font-size:max(8.5px,.8em);letter-spacing:.13em;white-space:nowrap}
.tv .tv-tx{position:absolute;left:7.5%;right:7.5%;top:55%;bottom:6.5%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.28em;padding:.3em .4em 0;background:rgba(9,8,12,.52)}
.tv .card-name{font-size:max(12px,1.22em);line-height:1.05;color:var(--rc)}
.tv .card-desc{font-size:max(10.5px,1em);line-height:1.24;color:#efe6d3;font-weight:600}
.tv .card-lv{margin:0;font-size:max(8.5px,.76em);letter-spacing:.1em;color:#b9ab93}
.tv .card-key{top:auto;bottom:-1.5em;left:0;right:0;text-align:center;font-size:12px}
body:has(#touch:not([hidden])) .tv .card-key,.tv-tocco .card-key{display:none}
.tv .card-icon,.tv .rar,.tv .tv-tx,.tv .card-key{opacity:0}
.tv-on .card-icon{opacity:1;transition:opacity .2s .05s}.tv-on .rar{opacity:1;animation:tv-timbro .26s .10s both}
.tv-on .tv-tx{opacity:1;animation:tv-testo .32s .16s both}.tv-on .card-key{opacity:1}
#cards .tv-giu{animation:tv-cade .42s cubic-bezier(.5,0,.9,.6) both;animation-delay:var(--cd)}
#cards .tv-giu.tv-on{animation:tv-lampo .34s ease-out}
#cards .tv-trema{animation:tv-trema .09s linear infinite!important}
.tv-on.tv-r4 .tv-l::after,.tv-on.tv-r5 .tv-l::after{content:'';position:absolute;inset:17% 14% 11%;background:linear-gradient(110deg,transparent 38%,rgba(255,236,190,.30) 50%,transparent 62%) 130% 0/260% 100%;animation:shine 2.8s linear infinite}
@keyframes tv-cade{0%{transform:translateY(-75vh) rotate(var(--cr));animation-timing-function:cubic-bezier(.5,0,.9,.6)}72%{transform:translateY(0) scale(1.05,.94);animation-timing-function:ease-out}86%{transform:translateY(-7px)}100%{transform:none}}
@keyframes tv-lampo{0%{transform:scale(.95);filter:brightness(3.4)}45%{transform:scale(1.06)}100%{transform:none;filter:none}}
@keyframes tv-trema{0%{transform:translate(-1.6px,1px)}50%{transform:translate(1.6px,-1px)}100%{transform:translate(-1px,-1.4px)}}
@keyframes tv-timbro{0%{opacity:0;transform:translate(-50%,-50%) scale(2.1)}100%{opacity:1;transform:translate(-50%,-50%)}}
@keyframes tv-testo{0%{opacity:0;transform:translateY(7px)}100%{opacity:1;transform:none}}
#upgrade.tv-corre #upNext{opacity:0}#upNext{transition:opacity .3s}
#upVia{position:fixed;inset:0;z-index:59;pointer-events:none;overflow:hidden}
#upVia .card{position:absolute;margin:0}
#upVia .tv-presa{animation:tv-presa .52s both}#upVia .tv-presa .tv-tx,#upVia .tv-presa .rar{opacity:0;animation:none;transition:opacity .1s}
@keyframes tv-presa{0%{transform:none;filter:none}26%{transform:scale(1.14);filter:brightness(2.1)}100%{transform:translate(var(--px),var(--py)) scale(.05) rotate(14deg);filter:brightness(3.2);opacity:.85}}
#upVia .tv-pz{position:absolute;image-rendering:pixelated;background-repeat:no-repeat;animation:tv-rotto .56s cubic-bezier(.35,0,.8,.55) both}
@keyframes tv-rotto{0%{transform:none;filter:brightness(1)}100%{transform:translate(var(--px),var(--py)) rotate(var(--cr));filter:brightness(.25);opacity:0}}
@media (max-height:460px){#upgrade .panel{--tw:min(25vw,calc((100vh - 104px)*.80));gap:4px}#upgrade .eyebrow{display:none}#upgrade h2{font-size:20px}#upgrade .lead{font-size:11px}#upgrade{padding-top:max(8px,env(safe-area-inset-top,0px));padding-bottom:max(8px,env(safe-area-inset-bottom,0px))}}
@media (prefers-reduced-motion:reduce){#cards .card,#cards .card *,#upVia *{animation:none!important}}`+`.tv{--ti0:url(${TV_IMG[0]})}`+TV_IMG.map((u,r)=>`.tv-r${r}{--ti:url(${u})}`).join('');document.head.appendChild(st);}
// la carta: lastra, tela della runa e testi nel riquadro
const _chTv=cardHTML;
cardHTML=function(o,i){const h=_chTv.apply(this,arguments);if(!o||o.weapon)return h;const r=upRar(o);let q=h.replace(/^<button class="card[^"]*"/,`<button class="card tv tv-r${r}" style="--rc:${TV_COL[r]}"`).replace(/<span class="rar">[^<]*<\/span>/,'');
  q=q.replace('>','><i class="tv-l"></i><canvas class="tv-c" width="164" height="200" aria-hidden="true"></canvas><span class="rar">'+TV_NOMI[r]+'</span>');
  return q.replace('<span class="card-name">','<span class="tv-tx"><span class="card-name">').replace('</button>','</span></button>');};
// segni antichi: linee spezzate in un riquadro 0-1 (larghezza, altezza)
const TV_RUNE=[[[.3,1,.3,0],[.3,.05,.8,.3],[.3,.35,.8,.6]],[[.25,1,.25,0,.8,.35,.8,1]],[[.35,1,.35,0],[.35,.25,.8,.5,.35,.75]],[[.3,1,.3,0],[.3,.0,.75,.28],[.3,.28,.75,.56]],[[.25,1,.25,0,.75,.25,.25,.5,.8,1]],[[.75,.05,.25,.5,.75,.95]],[[.2,0,.8,1],[.8,0,.2,1]],[[.25,1,.25,0],[.75,1,.75,0],[.25,.35,.75,.65]],
  [[.5,1,.5,0],[.2,.35,.8,.65]],[[.5,1,.5,0],[.15,.3,.5,0,.85,.3]],[[.3,1,.3,0,.75,.22,.3,.45,.75,.7,.3,1]],[[.2,1,.2,0,.5,.35,.8,0,.8,1]],[[.35,1,.35,0,.8,.3]],[[.5,0,.85,.35,.2,1],[.5,0,.15,.35,.8,1]],[[.15,.1,.15,.9,.85,.1,.85,.9,.15,.1]],[[.5,1,.5,0],[.15,.0,.5,.4,.85,.0]]];
const tvSeme=id=>{let h=7;for(const c of String(id))h=(h*31+c.charCodeAt(0))>>>0;return h;};
Object.assign(SFX,{
  lastra(){note(92,{dur:.16,vol:.2,f2:46});hiss({dur:.12,vol:.13,f:420,f2:160,q:.7,type:'lowpass'});},
  runaIncide(){hiss({dur:.32,vol:.05,f:2600,f2:6200,q:5});note(300,{type:'triangle',dur:.32,vol:.035,f2:620});},
  runaCarica(){hiss({dur:.8,vol:.09,f:500,f2:5200,q:1.4});note(70,{type:'sawtooth',dur:.8,vol:.07,f2:180,lp:700});},
  runa0(){arp([0,7],67,.05,{type:'triangle',dur:.3,vol:.07});},runa1(){arp([0,4,7],70,.05,{type:'triangle',dur:.32,vol:.07});},runa2(){arp([0,5,9,12],72,.05,{type:'triangle',dur:.4,vol:.075});},
  runa3(){note(66,{dur:.4,vol:.2,f2:40});arp([0,3,7,10,15],74,.05,{type:'triangle',dur:.55,vol:.08});hiss({dur:.4,vol:.1,f:5200,q:4});},
  runa4(){note(58,{dur:.6,vol:.28,f2:34});SFX.legend();hiss({dur:.7,vol:.14,f:900,f2:6400,q:.8});},runa5(){SFX.runa4();note(110,{type:'sawtooth',dur:.8,vol:.07,f2:55,lp:600});}});
function tvStart(){cancelAnimationFrame(TV.raf);const L=[...document.querySelectorAll('#cards .card.tv')];if(!L.length){TV.run=false;return;}
  $('upVia')&&($('upVia').innerHTML='');const h2=document.querySelector('#upgrade h2');if(h2)h2.textContent='Scegli un potenziamento';
  TV.card=L.map((el,i)=>{const o=offered[i],r=upRar(o),s=tvSeme(o.id);el.classList.toggle('tv-tocco',isTouch);el.classList.add('tv-giu');el.style.setProperty('--cd',i*110+'ms');el.style.setProperty('--cr',(i-1)*7+'deg');return {el,o,r,g:el.querySelector('.tv-c').getContext('2d'),runa:TV_RUNE[s%TV_RUNE.length],s,a:0,b:0,st:0,p:[],giu:i*110+300};});
  let t=110*(L.length-1)+430;for(const c of TV.card.slice().sort((a,b)=>a.r-b.r)){c.a=t;c.b=t+TV.D[c.r];t=c.b+(c.r>2?120:50);}
  TV.fine=t;TV.run=true;TV.t0=performance.now();TV.okT=1e15;TV.pt=0;$('upgrade').classList.add('tv-corre');if(tvFermo())tvFinisci();tvGiro();}
function tvAccendi(c,zitto){if(c.st>=3)return;c.st=3;c.on=performance.now()-TV.t0;c.el.classList.remove('tv-trema');c.el.classList.add('tv-on');if(!zitto){sfx('runa'+c.r);
    const n=[10,14,22,40,60,64][c.r];for(let i=0;i<n;i++){const a=Math.random()*6.283,v=rand(18,46+c.r*12);c.p.push({x:TV.CX+Math.cos(a)*TV.R*.6,y:TV.CY+Math.sin(a)*TV.R*.6,vx:Math.cos(a)*v,vy:Math.sin(a)*v-12,t:rand(.35,.8+c.r*.1),k:0});}}}
function tvPronte(){$('upgrade').classList.remove('tv-corre');const c=$('card0');if(c&&!isTouch&&!PAD.on)c.focus({preventScroll:true});}
function tvFinisci(){if(!TV.run)return;TV.run=false;let m=0;for(const c of TV.card)if(c.st<3){m=Math.max(m,c.r);tvAccendi(c,true);}if(!tvFermo())sfx('runa'+m);TV.okT=performance.now()+260;tvPronte();}
// linea spezzata disegnata fino alla frazione u della lunghezza totale; dà la punta
function tvLinee(g,S,u,x0,y0,w,h){let tot=0;for(const l of S)for(let i=2;i<l.length;i+=2)tot+=Math.hypot((l[i]-l[i-2])*w,(l[i+1]-l[i-1])*h);let k=tot*u,p=null;g.beginPath();
  for(const l of S){if(k<=0)break;g.moveTo(x0+l[0]*w,y0+l[1]*h);for(let i=2;i<l.length&&k>0;i+=2){const d=Math.hypot((l[i]-l[i-2])*w,(l[i+1]-l[i-1])*h),f=Math.min(1,k/d);p=[x0+(l[i-2]+(l[i]-l[i-2])*f)*w,y0+(l[i-1]+(l[i+1]-l[i-1])*f)*h];g.lineTo(p[0],p[1]);k-=d;}}g.stroke();return p;}
function tvGiro(){if($('upgrade').hidden){TV.run=false;return;}const now=performance.now()-TV.t0,dt=Math.min(.05,Math.max(0,(now-TV.pt)/1000));TV.pt=now;
  for(const c of TV.card){const g=c.g,col=TV_COL[c.r];if(c.st<1&&now>=c.giu){c.st=1;if(TV.run)sfx('lastra');}
    if(TV.run&&c.st<2&&now>=c.a){c.st=2;sfx(c.r>2?'runaCarica':'runaIncide');}if(TV.run&&c.st===2&&now>=c.b)tvAccendi(c);
    g.clearRect(0,0,TV.W,TV.H);const u=c.st<2?0:c.st===2?clamp((now-c.a)/(c.b-c.a),0,1):1,su=c.st>=3?clamp((now-c.on)/320,0,1):0;if(!u)continue;
    // prima la luce è bianca e calda; verso la fine, se è rara, prende il suo colore e la pietra trema
    const ui=Math.min(1,u*(c.r>2?1.7:1.08)),ca=c.st>=3?1:c.r>2?clamp((u-.58)/.42,0,1):0,cc=ca>.25?col:'#fff0c8';if(c.st===2&&c.r>2)c.el.classList.toggle('tv-trema',u>.58);
    g.save();g.lineCap='round';g.lineJoin='round';g.globalCompositeOperation='lighter';
    if(ca>0||su<1&&c.st>=3){const R=TV.R*(1.1+.9*ca+su*1.5),k=(c.st>=3?(1-su)*.85:.5*ca)*(.85+.15*Math.sin(now*.05)),q=g.createRadialGradient(TV.CX,TV.CY,2,TV.CX,TV.CY,R);q.addColorStop(0,col);q.addColorStop(1,'transparent');g.globalAlpha=Math.max(0,k);g.fillStyle=q;g.fillRect(0,0,TV.W,TV.H);g.globalAlpha=1;}
    // giro di tacche
    const n=12;for(let i=0;i<n;i++){if(i/n>ui)break;const a=-Math.PI/2+i/n*Math.PI*2+(c.st>=3?now*.00012:0),b=(i+c.s)%3,r1=TV.R-3.5,r2=TV.R-(b?7:9.5),x=Math.cos(a),y=Math.sin(a);g.strokeStyle=cc;g.globalAlpha=c.st>=3?.55+.25*Math.sin(now*.003+i):.95;g.lineWidth=1.4;g.beginPath();g.moveTo(TV.CX+x*r1,TV.CY+y*r1);g.lineTo(TV.CX+x*r2,TV.CY+y*r2);if(b===1)g.lineTo(TV.CX+Math.cos(a+.13)*r1,TV.CY+Math.sin(a+.13)*r1);g.stroke();}
    // la runa, che poi lascia il posto al simbolo
    const al=c.st>=3?1-su:1;if(al>0){const s=19+su*16,x0=TV.CX-s*.5,y0=TV.CY-s*.62;let p;for(const [w,a,cl] of [[6,.22,cc],[3,.6,cc],[1.4,1,'#fffbe8']]){g.lineWidth=w;g.globalAlpha=a*al;g.strokeStyle=cl;p=tvLinee(g,c.runa,ui,x0,y0,s,s*1.24);}
      if(p&&c.st===2&&ui<1){g.globalAlpha=1;g.fillStyle='#fff';g.fillRect(Math.round(p[0])-1,Math.round(p[1])-1,3,3);if(c.p.length<70&&Math.random()<.75)c.p.push({x:p[0],y:p[1],vx:rand(-22,22),vy:rand(-34,4),t:rand(.2,.5),k:0});}}
    // scariche dal bordo per epico e oltre, prima che scoppi
    if(c.st===2&&ca>.1&&Math.random()<.75){const a=Math.random()*6.283;let x=TV.CX+Math.cos(a)*TV.R,y=TV.CY+Math.sin(a)*TV.R;g.globalAlpha=.9;g.lineWidth=1.2;g.strokeStyle=col;g.beginPath();g.moveTo(x,y);for(let i=0;i<4;i++){x+=Math.cos(a)*7+rand(-5,5);y+=Math.sin(a)*7+rand(-5,5);g.lineTo(x,y);}g.stroke();if(c.p.length<90)c.p.push({x,y,vx:(TV.CX-x)*2.2,vy:(TV.CY-y)*2.2,t:.4,k:0});}
    // braci che salgono dalle pietre rare già accese
    if(c.st>=3&&c.r>=2&&c.p.length<26&&Math.random()<dt*(c.r*3))c.p.push({x:TV.CX+rand(-54,54),y:rand(60,170),vx:rand(-4,4),vy:rand(-20,-9),t:rand(.7,1.5),k:1});
    g.globalAlpha=1;for(const q of c.p){q.a=(q.a||0)+dt;q.x+=q.vx*dt;q.y+=q.vy*dt;if(!q.k)q.vy+=60*dt;const f=1-q.a/q.t;if(f<=0)continue;g.globalAlpha=Math.min(1,f*1.6);g.fillStyle=f>.6&&!q.k?'#fff6d8':cc;const z=f>.5&&!q.k?2:1;g.fillRect(Math.round(q.x),Math.round(q.y),z,z);}
    c.p=c.p.filter(q=>q.a<q.t);g.restore();}
  if(TV.run&&now>=TV.fine){TV.run=false;TV.okT=performance.now()+120;tvPronte();}
  TV.raf=requestAnimationFrame(tvGiro);}
const _ouTv=openUpgrade;openUpgrade=function(){const r=_ouTv.apply(this,arguments);try{tvStart();}catch(e){console.warn('rune',e);TV.run=false;TV.okT=0;document.querySelectorAll('#cards .card').forEach(c=>c.classList.add('tv-on'));$('upgrade').classList.remove('tv-corre');}return r;};
/* ---------- la scelta: la runa presa vola nell'eroe, le altre si sgretolano (il gioco riparte subito) ---------- */
const _pcTv=pickCard;pickCard=function(i){if(G.state!=='upgrade')return _pcTv(i);if(TV.run){tvFinisci();return;}if(performance.now()<TV.okT)return;
  const L=[...document.querySelectorAll('#cards .card.tv')],Q=L.map(e=>{const t=e.style.transform;return e.getBoundingClientRect();}),tw=L[0]&&L[0].offsetWidth,r=_pcTv(i);
  if(G.state==='upgrade'||!$('upgrade').hidden||tvFermo()||!L[i])return r;
  try{let V=$('upVia');if(!V){V=document.createElement('div');V.id='upVia';V.setAttribute('aria-hidden','true');document.body.appendChild(V);}V.innerHTML='';const [hx,hy]=toScreen(P.x,P.y+1.2,P.z||0);
    L.forEach((e,k)=>{const q=Q[k],R=upRar(offered[k]);if(k===i){const c=e.cloneNode(true);c.removeAttribute('id');c.className=`card tv tv-r${R} tv-on tv-presa`;c.style.cssText+=`;left:${q.left}px;top:${q.top}px;--tw:${tw}px;--px:${hx-q.left-q.width/2}px;--py:${hy-q.top-q.height/2}px`;V.appendChild(c);return;}
      const X=q.left-q.width*.21,Y=q.top-q.height*.255,W=q.width*1.42,H=q.height*1.42;for(let a=0;a<3;a++)for(let b=0;b<4;b++){const p=document.createElement('i');p.className='tv-pz tv-r'+R;p.style.cssText=`left:${X+W*a/3}px;top:${Y+H*b/4}px;width:${W/3}px;height:${H/4}px;background-image:var(--ti);background-size:${W}px ${H}px;background-position:${-W*a/3}px ${-H*b/4}px;--px:${(a-1)*34+rand(-14,14)}px;--py:${rand(70,170)}px;--cr:${rand(-50,50)}deg;animation-delay:${(3-b)*28}ms`;V.appendChild(p);}});
    sfx('bones');clearTimeout(TV.via);TV.via=setTimeout(()=>{V.innerHTML='';},720);}catch(e){console.warn('scelta',e);}
  return r;};
$('upgrade').addEventListener('click',e=>{if(TV.run&&!e.target.closest('.card'))tvFinisci();});
if(/debug/.test(location.search+location.hash))window.__TV={TV,UPR,upRar,rollUpgrades:n=>rollUpgrades(n),apri:ids=>{const o=rollUpgrades;if(ids)rollUpgrades=()=>ids.map(id=>UPG.find(u=>u.id===id)||EVOS.find(u=>u.id===id));try{openUpgrade();}finally{rollUpgrades=o;}},pick:i=>pickCard(i)};
