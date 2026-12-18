
/* =========================================================
   ENTRATA IN SCENA DEI GUARDIANI
   Prima, durante la presentazione il guardiano era fermo e il gioco lo credeva a mezz'aria: restava nella posa del salto, con una
   gamba alzata. Ora ognuno ha la sua entrata (u = secondi da quando appare): arriva, si prepara, al ruggito (u=1.10) apre la posa
   e poi resta in guardia finché non si combatte. Le pose sono quote fra due istanti; quelle non scritte valgono ENB.
   Alla fine il peso scende a zero e il combattimento riparte dalla sua posa normale.
   ========================================================= */
// p/ty/tz busto (avanti, giro, fianco) · cx/cy petto · hx/hy testa · as az ae braccio con l'arma (alza, apre, gomito) · aw dove guarda l'arma (0 giù, -1.57 avanti, -3.14 su)
// bs bz be braccio libero · h0 k0 h1 k1 gambe · sp piedi larghi · gi quanto si gira verso chi guarda · ox oy spostamento · mn mantello che si gonfia · tr tremito
const ENB={p:0,ty:0,tz:0,cx:0,cy:0,hx:0,hy:0,as:-.2,az:.12,ae:-.4,aw:-.6,bs:-.2,bz:.14,be:-.4,h0:-.12,k0:.16,h1:.14,k1:.16,sp:.10,gi:.55,ox:0,oy:0,mn:0,tr:0};
const ENK=Object.keys(ENB),eI=x=>x*x,eO=x=>1-(1-x)*(1-x),eS=x=>x*x*(3-2*x),eB=x=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
// gambe pronte: piantate larghe, in ginocchio, affondo
const G_LARGO={h0:-.42,k0:.34,h1:.42,k1:.22,sp:.26},G_GINOCCHIO={h0:-1.42,k0:1.46,h1:.34,k1:1.72,sp:.12},G_MOLLA={h0:-.95,k0:1.25,h1:.10,k1:1.05,sp:.28},G_CORSA=(a)=>({h0:-.9*a,k0:a>0?1.1:.3,h1:.9*a,k1:a>0?.3:1.1,sp:.08});
const ENT={
  // Capitano Scheletro: in ginocchio sulla spada piantata, poi si alza e la punta al cielo
  skelKing:{f:[[0,{...G_GINOCCHIO,p:.42,hx:.55,as:-1.0,ae:-.55,aw:-.05,bs:-1.0,be:-.62,bz:-.10,az:-.05,gi:.75}],[.50,{...G_GINOCCHIO,p:.40,hx:.50,as:-1.0,ae:-.55,aw:-.05,bs:-1.0,be:-.62,bz:-.10,az:-.05,gi:.75},eS],
    [.95,{...G_MOLLA,p:.30,hx:.15,as:-.5,ae:-.8,aw:-.7,bs:-.3,be:-.9,gi:.75},eS],[1.14,{...G_LARGO,p:-.16,cx:-.20,hx:-.20,as:-2.75,az:.18,ae:-.10,aw:-3.05,bs:-.35,bz:.95,be:-.55,mn:1,gi:.80},eB],[2.15,{...G_LARGO,p:-.14,cx:-.18,hx:-.18,as:-2.75,az:.18,ae:-.12,aw:-3.05,bs:-.35,bz:.92,be:-.60,mn:.8,gi:.80,tr:.5},eS],
    [2.75,{...G_LARGO,p:.10,cx:0,hx:-.06,hy:.12,as:-1.42,az:.05,ae:-.05,aw:-1.62,bs:.30,bz:.42,be:-.70,mn:.35,gi:.42},eS]],ev:[[.02,'polvere'],[.02,'ossa']]},
  // Maestro d'Armi / Cavaliere della Forgia: piomba dall'alto in ginocchio, si alza e sfida con la spada, poi la pianta a terra davanti a sé
  bknight:{f:[[0,{oy:7,h0:-.8,k0:1.3,h1:-.2,k1:1.1,p:.2,as:-2.4,ae:-.2,aw:-2.9,bs:-2.2,bz:.5,mn:1.4,gi:.75}],[.26,{...G_GINOCCHIO,oy:0,p:.62,hx:.20,as:.75,az:.75,ae:-.15,aw:.95,bs:-1.05,bz:.02,be:-.05,mn:1.5,gi:.75},eI],[.72,{...G_GINOCCHIO,p:.55,hx:-.18,as:.75,az:.75,ae:-.15,aw:.95,bs:-1.0,bz:.02,be:-.10,mn:.2,gi:.75},eS],
    [.98,{...G_MOLLA,p:.25,hx:-.1,as:.2,az:.55,ae:-.6,aw:-.2,bs:-.4,be:-.8,gi:.75},eS],[1.14,{...G_LARGO,p:-.06,cx:-.18,hx:-.16,ty:-.25,hy:.22,as:-1.55,az:.04,ae:-.02,aw:-1.62,bs:.45,bz:.55,be:-1.25,mn:1.1,gi:.62},eB],[2.10,{...G_LARGO,p:-.05,cx:-.18,hx:-.16,ty:-.25,hy:.22,as:-1.55,az:.04,ae:-.02,aw:-1.62,bs:.45,bz:.55,be:-1.25,mn:.7,gi:.62,tr:.3},eS],
    [2.75,{h0:-.16,k0:.12,h1:.16,k1:.12,sp:.30,p:-.04,cx:-.06,hx:.10,as:-.85,az:-.06,ae:-.62,aw:-.04,bs:-.85,bz:-.12,be:-.70,mn:.35,gi:.85},eS]],ev:[[.26,'schianto']]},
  // Mietitore d'Ombra: sale da una pozza buia, curvo, e spalanca la falce
  shadeLord:{presa:.62,f:[[0,{oy:-4,p:.55,hx:.5,as:-.5,ae:-.9,aw:-2.8,bs:-.9,be:-1.1,gi:.75,h0:0,k0:.1,h1:.05,k1:.1}],[.80,{oy:.30,p:.50,hx:.45,as:-.5,ae:-.9,aw:-2.8,bs:-.9,be:-1.1,gi:.75,h0:0,k0:.1,h1:.05,k1:.1},eO],[.98,{oy:.20,p:.62,hx:.30,as:-.7,ae:-1.1,aw:-2.4,bs:-.8,be:-1.3,gi:.75,h0:0,k0:.1,h1:.1,k1:.2},eS],
    [1.16,{oy:.42,p:-.14,cx:-.22,hx:-.28,as:-.35,az:.95,ae:-.95,aw:-2.90,bs:-1.30,bz:1.10,be:-.25,h0:.05,k0:.2,h1:.28,k1:.45,mn:1.2,gi:.85},eB],[2.2,{oy:.40,p:-.12,cx:-.20,hx:-.22,as:-.35,az:.95,ae:-.95,aw:-2.90,bs:-1.30,bz:1.05,be:-.30,h0:.05,k0:.2,h1:.28,k1:.45,mn:.8,gi:.85,tr:.4},eS],
    [2.85,{oy:.16,p:.26,hx:-.12,hy:.15,as:-1.10,az:.20,ae:-.50,aw:-1.36,bs:-1.15,bz:.30,be:-.55,h0:0,k0:.1,h1:.12,k1:.2,mn:.4,gi:.60},eS]],ev:[[.02,'pozza'],[.45,'pozza']]},
  // Capotribù: arriva a passi pesanti, alza il totem e lo pianta a terra
  ogreKing:{passi:1,f:[[0,{ox:4.2,p:.16,as:-.7,ae:-.6,aw:0,bs:-.2,be:-.5,gi:.35}],[.74,{...G_LARGO,ox:0,p:.10,as:-.7,ae:-.6,aw:0,bs:-.2,be:-.5,gi:.70},x=>x],[.98,{...G_LARGO,p:-.24,cx:-.15,hx:-.25,as:-2.35,az:.20,ae:-.35,aw:.05,bs:-.5,bz:.4,be:-1.0,gi:.75},eO],
    [1.12,{...G_MOLLA,p:.16,hx:-.20,as:-1.02,az:.28,ae:-.42,aw:0,bs:-.3,bz:.7,be:-1.0,gi:.75,mn:.8},eI],[1.36,{...G_LARGO,p:-.10,cx:-.24,hx:-.22,as:-1.02,az:.42,ae:-.36,aw:0,bs:-2.60,bz:.50,be:-.70,gi:.80,mn:.8},eB],[2.2,{...G_LARGO,p:-.10,cx:-.22,hx:-.20,as:-1.02,az:.42,ae:-.36,aw:0,bs:-2.60,bz:.50,be:-.80,gi:.80,tr:.8,mn:.4},eS],
    [2.8,{...G_LARGO,p:.16,hx:-.12,as:-.95,az:.36,ae:-.50,aw:0,bs:-.45,bz:.60,be:-.85,gi:.60},eS]],ev:[[1.12,'onda']]},
  // Negromante / Astronomo: scende sospeso a braccia conserte, poi le spalanca e tutto gli gira intorno
  archmage:{vola:1,f:[[0,{oy:3.0,p:.10,hx:.42,as:-.95,az:-.18,ae:-1.35,aw:-.10,bs:-.95,bz:-.20,be:-1.45,h0:.05,k0:.25,h1:.16,k1:.40,sp:.02,gi:.80}],[.85,{oy:-.15,p:.12,hx:.42,as:-.95,az:-.18,ae:-1.35,aw:-.10,bs:-.95,bz:-.20,be:-1.45,h0:.05,k0:.25,h1:.16,k1:.40,sp:.02,gi:.80},eO],
    [1.16,{oy:.18,p:-.20,cx:-.22,hx:.02,as:-2.35,az:.45,ae:-.15,aw:0,bs:-1.65,bz:1.05,be:-.20,h0:.12,k0:.35,h1:.36,k1:.55,sp:.03,mn:1,gi:.95},eB],[2.25,{oy:.25,p:-.18,cx:-.20,hx:.04,as:-2.35,az:.45,ae:-.20,aw:0,bs:-1.65,bz:1.00,be:-.28,h0:.12,k0:.35,h1:.36,k1:.55,sp:.03,mn:.7,gi:.95,tr:.3},eS],
    [2.85,{oy:0,p:.06,hx:.04,as:-1.15,az:.30,ae:-.45,aw:0,bs:-1.35,bz:.30,be:-.25,h0:.05,k0:.25,h1:.22,k1:.45,sp:.02,mn:.3,gi:.65},eS]],ev:[[.02,'luce']]},
  // Re dei Minotauri: carica a testa bassa, frena, e alza l'ascia bipenne sopra le corna
  minoKing:{passi:2,f:[[0,{ox:8,p:.85,hx:.35,as:.3,az:.45,ae:-.7,aw:.4,bs:.3,bz:.35,be:-1.0,gi:.10}],[.52,{ox:.9,p:.80,hx:.35,as:.3,az:.45,ae:-.7,aw:.4,bs:.3,bz:.35,be:-1.0,gi:.20},x=>x],[.72,{...G_LARGO,h0:-.75,k0:.35,h1:.20,k1:.75,ox:0,p:-.10,hx:.10,as:-.2,az:.5,ae:-.6,aw:-.1,bs:-.3,bz:.6,be:-.7,gi:.60},eO],
    [.96,{...G_MOLLA,p:.48,hx:.10,as:.15,az:.45,ae:-.7,aw:-.1,bs:.15,bz:.45,be:-1.1,gi:.75},eS],[1.15,{...G_LARGO,p:-.22,cx:-.26,hx:-.22,as:-2.80,az:.22,ae:-.12,aw:-3.10,bs:-2.35,bz:.55,be:-.75,mn:1,gi:.85},eB],[2.2,{...G_LARGO,p:-.20,cx:-.24,hx:-.20,as:-2.80,az:.22,ae:-.15,aw:-3.10,bs:-2.35,bz:.55,be:-.80,mn:.6,gi:.85,tr:.8},eS],
    [2.8,{...G_MOLLA,h0:-.70,k0:.80,h1:.35,k1:.55,p:.40,hx:-.10,as:-.45,az:.55,ae:-.45,aw:-.95,bs:-.25,bz:.65,be:-.85,mn:.3,gi:.55},eS]],ev:[[.66,'frenata']]}};
/* creature senza scheletro umano: gli stessi istanti, ma ogni quota è di un pezzo loro.
   sq/st schiaccia e allunga · inc beccheggio · a apertura (ali, chele, braccia, cappello) · t coda o tentacoli · b bocca · n collo e teste */
const ENB2={ox:0,oy:0,gi:0,sq:0,inc:0,a:0,t:0,b:0,n:0,tr:0,k:1},ENK2=Object.keys(ENB2);
const ENT2={
  slimeKing:{f:[[0,{oy:9,sq:-.18}],[.30,{oy:0,sq:-.10},eI],[.37,{sq:.55},x=>x],[.60,{sq:-.16,oy:.35},eO],[.78,{sq:.22},eI],[.98,{sq:.34},eS],[1.14,{sq:-.36,tr:1,gi:.2},eB],[2.0,{sq:-.28,tr:1,gi:.2},eS],[2.6,{sq:.04},eS]],ev:[[.32,'splash']]},
  fungusKing:{f:[[0,{oy:-3.6,a:-1,k:.9}],[.62,{oy:0,a:-1,k:1},eO],[.98,{a:-1.15,sq:.20},eS],[1.15,{a:1,sq:-.16,tr:.6},eB],[2.1,{a:.85,sq:-.12,tr:.6},eS],[2.8,{a:.15},eS]],ev:[[.05,'terra'],[.35,'terra'],[1.14,'spore']]},
  gargoyleLord:{f:[[0,{oy:1.6,inc:.62,a:-1,gi:.10,n:.4}],[.85,{oy:-.2,inc:.66,a:-1,gi:.15,n:.4},eS],[.98,{oy:-.3,inc:.74,a:-1.1,n:.5,tr:1,gi:.2},eS],[1.15,{oy:.35,inc:-.34,a:1,n:-.3,gi:.35},eB],[2.1,{oy:.3,inc:-.28,a:.9,n:-.25,gi:.35,tr:.4},eS],[2.8,{inc:-.05,a:.35,gi:.2},eS]],ev:[[1.12,'schegge']]},
  eyeLord:{f:[[0,{oy:2.2,n:-.85,t:-.6,k:.75}],[.85,{oy:0,n:-.85,t:-.6,k:1},eS],[1.0,{n:-.95,t:-.8,k:.92},eS],[1.14,{n:.9,t:1,k:1.10,tr:.8,inc:-.15},eB],[2.1,{n:.7,t:.9,k:1.08,tr:.8,inc:-.12},eS],[2.8,{n:.15,t:.2},eS]],ev:[[.02,'luce']]},
  scorpionKing:{f:[[0,{oy:-2.8,a:-.5,gi:.35}],[.60,{oy:0,a:-.5,gi:.35},eO],[.98,{oy:-.15,a:-.8,t:-.3,inc:.10,gi:.4},eS],[1.15,{oy:.55,inc:-.50,a:1,t:.55,gi:.45},eB],[2.1,{oy:.50,inc:-.46,a:.9,t:.5,gi:.45,tr:.5},eS],[2.8,{oy:.32,inc:-.30,a:.62,t:.40,gi:.45},eS]],ev:[[.04,'terra'],[.35,'terra']]},
  salamanderKing:{f:[[0,{oy:-2.8,n:-.3,gi:.30}],[.60,{oy:0,n:-.3,gi:.30},eO],[.98,{n:-.5,inc:.10,gi:.35},eS],[1.15,{oy:.22,inc:-.24,n:.62,b:1,t:.5,gi:.40},eB],[2.1,{oy:.20,inc:-.22,n:.55,b:.9,t:.5,gi:.40,tr:.5},eS],[2.8,{n:.3,b:.15,gi:.25},eS]],ev:[[.04,'fuoco'],[.35,'terra'],[1.14,'fuoco']]},
  golem:{f:[[0,{oy:9,a:.5,gi:.55}],[.30,{oy:0,a:.2,gi:.55},eI],[.36,{sq:.30,inc:.40,a:.1,n:.3,gi:.55},x=>x],[.66,{sq:.12,inc:.34,a:.15,n:.2,gi:.6},eS],[.96,{inc:.10,a:-.2,gi:.6},eS],[1.15,{inc:-.26,a:-1,n:-.35,sq:-.04,gi:.65},eB],[2.1,{inc:-.22,a:-.95,n:-.3,gi:.65,tr:.9},eS],[2.8,{inc:.10,a:-.12,gi:.5},eS]],ev:[[.30,'schianto']]},
  dragon:{f:[[0,{ox:9,oy:4.5,inc:.35,a:-.5,gi:.10}],[.70,{ox:.6,oy:.3,inc:.12,a:-.4,gi:.25},eO],[.98,{oy:-.2,inc:.05,a:-.9,n:.6,gi:.40},eS],[1.15,{oy:.45,inc:-.34,a:1,n:-.75,b:1,gi:.50},eB],[1.5,{oy:.45,inc:-.28,a:.8,n:.25,b:1,gi:.50,tr:.5},eS],[2.2,{oy:.40,inc:-.24,a:.8,n:.15,b:.9,gi:.50,tr:.6},eS],[2.9,{n:0,a:.2,b:.1,gi:.30},eS]],ev:[[.55,'vento']],soffio:[1.32,2.15]}};
ENT2.batQueen=ENT2.gargoyleLord;
function enQuota(F,u,K,B,o){let i=0;while(i<F.length-1&&u>=F[i+1][0])i++;const a=F[i],b=F[i+1]||a,d=b[0]-a[0],x=d>0?clamp((u-a[0])/d,0,1):1,e=(b[2]||eS)(x);for(const k of K){const p=a[1][k]==null?B[k]:a[1][k],q=b[1][k]==null?B[k]:b[1][k];o[k]=p+(q-p)*e;}return o;}
// spostamenti che si tolgono al fotogramma dopo, come vvAdd ma per qualunque terna (posizione, scala, rotazione)
const enPiu=(L,v,ax,d)=>{if(!v||!d)return;v[ax]+=d;L.push(v,ax,d);},enVia=L=>{for(let i=L.length-3;i>=0;i-=3)L[i][L[i+1]]-=L[i+2];L.length=0;};
function enCorpo(e,o,w,u,E){const R=e.parts.rig,L=e.enL,T=(n,ax,v)=>{if(n)enPiu(L,n.rotation,ax,(v-n.rotation[ax])*w);},A=R.arms,G_=R.legs,t=G.time;
  if(E.passi&&u<(E.passi===1?.74:.52)){const f=E.passi===1?8.4:21,s=Math.sin(u*f),c=Math.cos(u*f),m=E.passi===1?.55:1;o.h0=-s*m-.1;o.k0=.15+Math.max(0,c)*1.1*m;o.h1=s*m-.1;o.k1=.15+Math.max(0,-c)*1.1*m;o.tz=s*.07;}
  const tr=o.tr*Math.sin(t*46)*.022,re=Math.sin(t*2.1)*.02;enPiu(L,R.model.rotation,'y',o.gi*w);
  T(R.torso,'x',o.p+tr+re);T(R.torso,'y',o.ty);T(R.torso,'z',o.tz);if(R.chest!==R.torso){T(R.chest,'x',o.cx+re);T(R.chest,'y',o.cy);}T(R.head,'x',o.hx+tr*2);T(R.head,'y',o.hy);T(R.head,'z',0);
  T(A[0].sh,'x',o.as+tr);T(A[0].sh,'z',-o.az);T(A[0].el,'x',o.ae);T(A[0].wr,'x',o.aw-(o.p+o.cx+o.as+o.ae));T(A[1].sh,'x',o.bs+tr);T(A[1].sh,'z',o.bz);T(A[1].el,'x',o.be);
  T(G_[0].hip,'x',o.h0);T(G_[0].knee,'x',o.k0);T(G_[1].hip,'x',o.h1);T(G_[1].knee,'x',o.k1);T(G_[0].hip,'z',-o.sp);T(G_[1].hip,'z',o.sp);
  // pianta di piatto e bacino all'altezza giusta: la gamba che arriva più in basso tocca terra
  if(!E.vola){const c=Math.cos(o.sp);let m=0;for(const [l,h,k] of [[G_[0],o.h0,o.k0],[G_[1],o.h1,o.k1]]){const g=.48*Math.cos(h)*c;m=Math.max(m,g+.43*Math.cos(h+k)*c,g-.02);T(l.foot,'x',clamp(-(h+k),-1.1,.9));}enPiu(L,R.pelvis.position,'y',(m+.04-R.pelvis.position.y)*w);}
  if(E.presa)for(const q of A[0].wr.children)enPiu(L,q.position,'y',E.presa*w);   // arma lunga impugnata più su, così la lama resta in vista
  const S=e.parts.segs;if(S&&o.mn)S.forEach((s,i)=>enPiu(L,s.rotation,'x',w*o.mn*((i?.22:.55)+Math.sin(t*9-i*1.1)*.16)));}
function enBestia(e,o,w,u){const s=e.parts,L=e.enL,r=(n,ax,v)=>{if(n)enPiu(L,n.rotation,ax,v*w);},sc=(n,ax,k)=>{if(n)enPiu(L,n.scale,ax,n.scale[ax]*(k-1)*w);},t=G.time,tr=o.tr*Math.sin(t*44),k=e.arch,g=s.g||s.blobG;
  r(s.body,'y',o.gi);if(o.k!==1)for(const ax of 'xyz')sc(g,ax,o.k);
  if(o.sq)for(const ax of 'xyz')sc(g,ax,ax==='y'?1-o.sq:1+o.sq*.55);
  if(k==='slimeKing'){r(g,'z',tr*.03);return;}
  if(k==='fungusKing'){const a=o.a;sc(s.cap,'x',a<0?1+a*.42:1+a*.20);sc(s.cap,'z',a<0?1+a*.42:1+a*.20);sc(s.cap,'y',a<0?1-a*.35:1-a*.14);r(g,'z',tr*.03);r(g,'x',-Math.max(0,a)*.10);return;}
  if(k==='gargoyleLord'||k==='batQueen'){r(s.body,'x',o.inc);if(s.wings){const f=s.wings[1].rotation.z,v=o.a<0?1.35:-.55,q=Math.min(1,Math.abs(o.a));enPiu(L,s.wings[1].rotation,'z',(v-f)*q*w);enPiu(L,s.wings[0].rotation,'z',(-v-s.wings[0].rotation.z)*q*w);}r(s.head,'x',o.n+tr*.04);return;}
  if(k==='eyeLord'){r(g,'x',o.inc);for(const ax of 'xyz')sc(s.iris,ax,Math.max(.08,1+o.n*.75));(s.tent||[]).forEach((q,i)=>{const a=i/s.tent.length*TAU;r(q,'z',Math.cos(a)*o.t*.75+tr*.05);r(q,'x',-Math.sin(a)*o.t*.75);});(s.rings||[]).forEach((q,i)=>r(q,i%2?'y':'x',u*(i%2?3.4:-2.6)*(1+i*.3)));return;}
  if(k==='scorpionKing'){r(g,'x',o.inc);(s.claws||[]).forEach((c,i)=>{const d=i?1:-1;r(c,'y',d*o.a*.55);r(c,'x',-Math.max(0,o.a)*.45+tr*.03*d);});r(s.tail,'x',o.t+tr*.03);(s.legs||[]).forEach((l,i)=>{if(u<.6)r(l,'x',Math.sin(u*34+i*1.7)*.4);});return;}
  if(k==='salamanderKing'){r(g,'x',o.inc);(s.heads||[]).forEach((h,i)=>{const d=[0,-1,1][i]||0,f=Math.sin(t*3+i*2)*.06;r(h,'x',-o.n*(i?.42:.55)+tr*.04+f);r(h,'y',d*o.n*.22+f);const j=i===0?s.jaw:h.children.find(c=>c.isGroup&&Math.abs(c.position.y+.08)<.01);r(j,'x',o.b*.75);});r(s.tail,'x',o.t);return;}
  if(k==='golem'){const up=o.a<0?o.a*2.55:o.a*.6;s.arms.forEach((a,i)=>{const petto=u>.70&&u<1.0?Math.max(0,Math.sin((u-.70)*21+i*Math.PI))*1.1:0;r(a,'x',up-petto+tr*.04);r(a,'z',(i?1:-1)*Math.max(0,-o.a)*.28);});r(s.torso,'x',o.inc);r(s.head,'x',o.n+tr*.03);return;}
  if(k==='dragon'){r(g,'x',o.inc);for(const q of s.wings)r(q,'x',o.a*.55);r(s.neck,'x',o.n+tr*.03);r(s.jaw,'x',o.b*.6);s.tail.forEach((q,i)=>r(q,'x',-o.inc*.35));}}
const ENFX={
  polvere(e){burst(e.x,e.y+.2,0xb9ad98,26,6,1.2);},ossa(e){for(let i=0;i<3;i++)burst(e.x+rand(-.8,.8),e.y+.3,0xefe7d4,10,4,6,1);},
  schianto(e,c){shake(.75);sfx('slam');sfx('boom');G.camPunch=.5;burst(e.x,e.y+.2,0xb9ad98,46,11,2.2);burst(e.x,e.y+.2,c,22,9,4);fxRing(e.x,e.y+.06,0,0xe8d8c0,4.6,.55);fxRing(e.x,e.y+.06,0,c,3,.8);},
  splash(e,c){shake(.6);sfx('slam');burst(e.x,e.y+.3,c,70,11,7,1);fxRing(e.x,e.y+.06,0,c,4.4,.6);},
  onda(e,c){shake(.8);sfx('slam');G.camPunch=.4;burst(e.x-1,e.y+.2,0xb9ad98,34,10,2);for(let i=0;i<3;i++)later(.1*i,()=>fxRing(e.x-.8,.06,0,c,3+i*1.6,.6));},
  frenata(e){shake(.5);sfx('slam');burst(e.x-.8,e.y+.2,0xb9ad98,44,9,1.6);},
  pozza(e,c){fxRing(e.x,.05,0,c,2.8,.9);burst(e.x,.3,0x1a1030,34,4,5,-.2);burst(e.x,.3,c,14,3,5,-.2);},
  terra(e){shake(.45);sfx('boom');burst(e.x,.2,0x8a7458,40,7,7,1.1);burst(e.x,.2,0x4a3a2a,22,6,8,1.2);},
  spore(e,c){burst(e.x,e.y+e.h*.9,c,60,7,3,.05);burst(e.x,e.y+e.h*.9,0x9a6aff,30,5,2,.05);},
  schegge(e,c){burst(e.x,e.y+e.h*.5,0x2a2436,60,11,4,1);burst(e.x,e.y+e.h*.5,c,30,9,3,.5);fxRing(e.x,e.y+e.h*.5,.2,c,3,.5,true,0);},
  fuoco(e){burst(e.x,e.y+.5,0xff6a1a,46,7,7,.3);burst(e.x,e.y+.5,0xffc24a,26,5,8,.2);},
  luce(e,c){burst(e.x,e.y+e.h*.6,c,50,6,1,0);fxRing(e.x,e.y+e.h*.5,.1,c,3,.8,true,0);},
  vento(e){burst(e.x,e.y+1,0xd8d0c8,30,10,1,.1);sfx('heavy');shake(.3);}};
const enIn=e=>G.state==='bossintro'&&G.bi&&G.bi.e===e&&!e.dead;
const enO={};
const _syEn=syncEnemy;
syncEnemy=function(e,dt){if(e.enL&&e.enL.length)enVia(e.enL);if(e.type!=='boss')return _syEn.apply(this,arguments);
  const dentro=enIn(e),E=ENT[e.arch]||ENT2[e.arch];if(!dentro&&!(e.enW>0)||!E)return _syEn.apply(this,arguments);let u,w;
  if(dentro){u=Math.max(0,G.bi.t-1.35);w=1-eS(clamp((u-3.75)/.7,0,1));e.enW=w;e.enU=u;
    const g0=e.onGround;e.onGround=true;e.spawnMax=1;e.spawnT=1e-6;e.flinch=0;try{_syEn.apply(this,arguments);}finally{e.onGround=g0;e.spawnT=0;}}
  else{u=e.enU;e.enW=w=Math.max(0,e.enW-(dt||0)*4);_syEn.apply(this,arguments);if(!w)return;}
  if(!e.parts||!e.parts.root)return;const umano=!!(E===ENT[e.arch]&&e.parts.rig&&e.parts.rig.legs&&e.parts.rig.legs[0].foot&&e.parts.rig.chest),L=e.enL||(e.enL=[]);
  if(E===ENT[e.arch]&&!umano)return;const o=enQuota(E.f,u,umano?ENK:ENK2,umano?ENB:ENB2,enO);e.parts.root.position.x+=o.ox*w;e.parts.root.position.y+=o.oy*w;if(umano)enCorpo(e,o,w,u,E);else enBestia(e,o,w,u);
  if(dentro){const B=G.bi,c=B.d.color;B.ev=B.ev||0;while(E.ev&&B.ev<E.ev.length&&u>=E.ev[B.ev][0]){try{ENFX[E.ev[B.ev][1]](e,c);}catch(x){}B.ev++;}
    if(E.passi&&u<(E.passi===1?.74:.5)){const n=Math.floor(u*(E.passi===1?8.4:21)/Math.PI);if(n!==B.np){B.np=n;shake(E.passi===1?.4:.22);sfx('land');burst(e.x+o.ox,e.y+.15,0xb9ad98,12,4,1.5);}}
    if(E.soffio&&u>E.soffio[0]&&u<E.soffio[1])for(let i=0;i<3;i++)burst(e.x-2.2-Math.random()*2.2,e.y+3.0-Math.random()*.8,[0xff5a1a,0xff9a2e,0xffe08a][i],2,5,1,.1);
    if(e.arch==='ogreKing'||e.arch==='archmage'||e.arch==='eyeLord')if(u>1.1&&u<2.2&&Math.random()<.5)burst(e.x+rand(-1.4,1.4),e.y+rand(.5,3),c,2,1.5,3,-.1);}};
/* ---------- inquadratura e luce: sagoma scura prima, piena luce al ruggito, più vicino e dal basso ---------- */
// cosa deve stare fra le due fasce nere, in metri da terra: [arrivo, ruggito, in guardia], ognuno [basso, alto]
const ENI={slimeKing:[[0,3.5],[0,4.5],[0,3.9]],skelKing:[[0,3.4],[0,5.1],[0,3.8]],bknight:[[0,3.3],[0,3.9],[0,4.0]],fungusKing:[[0,4.2],[0,4.3],[0,4.2]],gargoyleLord:[[0,4.4],[.1,4],[.1,3.9]],shadeLord:[[0,4.4],[0,5.2],[0,4.5]],ogreKing:[[0,4.3],[0,4.9],[0,4.5]],
  scorpionKing:[[0,3.8],[0,4.8],[0,4.6]],salamanderKing:[[0,3.9],[0,4.6],[0,4.2]],archmage:[[0,4.3],[0,5],[0,4.5]],eyeLord:[[-.6,3.9],[-.6,3.6],[-.5,3.6]],minoKing:[[0,3.5],[0,5.1],[0,3.8]],golem:[[0,4.2],[0,5.3],[0,4.5]],dragon:[[0,5],[0,5.2],[0,5]]};
const _ubEn=updBossIntro;
updBossIntro=function(dt){const B=G.bi,v=G.state;_ubEn(dt);if(!B||G.bi!==B||v!=='bossintro')return;ctrSprite.material.opacity=0;const e=B.e,t=B.t;if(!e)return;if(B.fl==null)B.fl=FILLU.value;
  const u=t-1.35;FILLU.value=u<1.1?lerp(.12,.24,clamp(u/1.1,0,1)):lerp(.62,.46,clamp((u-1.1)/1.2,0,1));RIM.k.value=u<1.1?1.5:1.15;if(u<1.1)roomLight.intensity=Math.max(roomLight.intensity,.30);else if(t<5.3)roomLight.intensity=Math.max(roomLight.intensity,B.rl*1.25);
  if(t<5.3){const I=ENI[e.arch]||ENI.golem,k=eS(clamp((u-2.2)/.6,0,1)),A=u<1.1?I[0]:I[1],lo=lerp(A[0],I[2][0],k),hi=lerp(A[1],I[2][1],k),H=hi-lo,d=H/(2*Math.tan(camera.fov*Math.PI/360)*.67)*(u<1.1?lerp(1.08,.97,eS(u/1.1)):lerp(1.03,.97,clamp((u-1.1)/2.8,0,1))),lar=d*Math.tan(camera.fov*Math.PI/360)*camera.aspect,sx=u>1.1?lar*lerp(.16,.40,eS(clamp((u-1.25)/.9,0,1))):0;   // dopo il ruggito si sposta a sinistra e lascia il posto al titolo
    B.cp.set(e.x-d*.34+sx*.5,Math.max(.35,e.y+lo+H*.14),d*.94);B.cl.set(e.x+sx,e.y+(lo+hi)/2,0);if(u>=0&&u<.05||u>=1.1&&!B.st)G.snapCam=true;if(u>=1.1)B.st=1;}};
const _fbEn=finishBossIntro;
finishBossIntro=function(){const B=G.bi,r=_fbEn.apply(this,arguments);ctrSprite.material.opacity=1;if(B&&B.fl!=null){atmKey='';try{atmApply();}catch(e){FILLU.value=B.fl;}}return r;};
const _ecEn=enterCellar;enterCellar=function(){ctrSprite.material.opacity=1;return _ecEn.apply(this,arguments);};
