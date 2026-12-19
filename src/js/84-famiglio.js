/* =========================================================
   FAMIGLIO: la creaturina della carta "Famiglio", una diversa per ogni eroe
   Primo livello cucciolo, secondo più grande e ornato, con l'evoluzione "Famiglio di ghiaccio" cambia colore e mette i cristalli.
   Vola vicino a te, si gira verso il nemico e prende la mira prima di sparare, fa festa quando cade un guardiano,
   nel santuario si addormenta sulla tua spalla. Danno e ritmo dei colpi sono quelli di sempre.
   Forme: eroi/c_famigli (programma: modelli/oggetti/famigli.py).
   ========================================================= */
// t tipo · c/h/w/k dove si attaccano corpo, testa, ali, coda · e occhi [x,y,z,raggio,stile] · b bocca (da lì parte il colpo) · sp colore del colpo · col colori
const FA_Q={h:[0,.23,.20],k:[0,.06,-.30],w:[.12,.12,0]},FA_U={h:[0,.23,.06],k:[0,-.10,-.20],w:[.16,.06,-.02]};
const FAMI={
 cavaliere:{n:'Leoncino alato',un:'Un leoncino alato',p:'leo',t:'quad',...FA_Q,e:[.100,.092,.208,.050,'n'],sp:0xffd27a,col:{pelo:0xf0bc50,lana:0xfff4dc,capelli:0xb4602a,stoffa:0xdc9238}},
 berserker:{n:'Lupetto',un:'Un lupetto',p:'lup',t:'quad',...FA_Q,e:[.095,.095,.160,.044,'g'],sp:0xff8a6a,col:{pelo:0x8587a0,lana:0xe6e2ea,capelli:0x454258,stoffa:0xe03a34}},
 lanciere:{n:'Puledro alato',un:'Un puledro alato',p:'peg',t:'quad',...FA_Q,h:[0,.30,.22],e:[.115,.115,.128,.040,'n'],sp:0x9fd0ff,col:{pelo:0xf2f4ff,lana:0xd4dcf4,capelli:0x3f78d8,stoffa:0x78b8f8}},
 assassino:{n:'Pipistrello',un:'Un pipistrello',p:'pip',t:'uccello',h:[0,.14,.02],w:[.11,.05,-.04],e:[.092,.105,.168,.046,'g'],sp:0xd78aff,col:{pelo:0x7a569c,lana:0xc4a8da,capelli:0x35264a,stoffa:0xb0406c}},
 mago:{n:'Draghetto di fuoco',un:'Un draghetto di fuoco',p:'dra',t:'drago',h:[0,.20,.07],w:[.12,.09,-.12],k:[0,-.12,-.18],e:[.112,.115,.152,.044,'b'],sp:0xff8a3a,col:{pelo:0xec5230,lana:0xffdca0,stoffa:0xffa040,stoffa3:0xffb840,gemma:0xffc040}},
 criomante:{n:'Volpe di neve',un:'Una volpe di neve',p:'vol',t:'quad',...FA_Q,e:[.098,.07,.152,.042,'n'],sp:0x9fe4ff,col:{pelo:0xe4f2fc,lana:0xffffff,capelli:0x70b8e8,stoffa:0x4a82d0,gemma:0x8fe4ff}},
 tempesta:{n:'Nuvoletta brontolona',un:'Una nuvoletta brontolona',p:'nuv',t:'nuvola',h:[0,0,0],k:[0,-.14,0],e:[.092,.055,.178,.046,'b'],sp:0xfff27a,col:{pelo:0x98a4cc,capelli:0x3e4668,gemma:0xffe84a,stoffa:0xc83a3a}},
 druido:{n:'Gufo del bosco',un:'Un gufo del bosco',p:'guf',t:'uccello',...FA_U,e:[.105,.065,.178,.072,'y'],sp:0xa8f07a,col:{pelo:0x96683e,lana:0xf4e2b8,capelli:0x573a26,stoffa2:0x62b44c,gemma:0x9af06a}},
 astromante:{n:'Medusa stellare',un:'Una medusa stellare',p:'med',t:'medusa',h:[0,0,0],e:[.092,.045,.262,.042,'n'],sp:0xc7a8ff,col:{pelo:0x8e6ee6,lana:0xdcc8ff,gemma:0xfff0a0,stoffa3:0xffc05a}},
 negromante:{n:'Teschietto fiammante',un:'Un teschietto fiammante',p:'tes',t:'teschio',h:[0,0,0],k:[0,.16,-.06],e:[.098,.075,.212,.038,'f'],sp:0xa47aff,col:{osso:0xeadfc8,capelli:0x32283e,gemma:0x9a62ff}},
 paladino:{n:'Colomba di luce',un:'Una colomba di luce',p:'col',t:'uccello',...FA_U,e:[.098,.085,.142,.034,'n'],sp:0xffe9a0,col:{pelo:0xffffff,lana:0xffecb4,bocca:0xf09aa0,gemma:0xffe070}},
 arciere:{n:'Falchetto',un:'Un falchetto',p:'fal',t:'uccello',...FA_U,e:[.098,.085,.142,.044,'y'],sp:0xe4f0a0,col:{pelo:0xb27c42,lana:0xfaeccc,capelli:0x644028,stoffa:0xd84a3a}},
 samurai:{n:'Drago di seta',un:'Un drago di seta',p:'ser',t:'serpe',h:[0,.10,.16],e:[.105,.095,.118,.040,'b'],sp:0xff7a8a,col:{pelo:0xdc2c42,lana:0xffdc94,capelli:0xffb640,stoffa3:0xffe494,gemma:0xffd8e4}},
 monaco:{n:'Scimmietta sulla nuvola',un:'Una scimmietta sulla nuvola',p:'sci',t:'scimmia',h:[0,.18,0],w:[.12,.07,.03],k:[0,-.09,-.12],e:[.075,.11,.202,.030,'n'],sp:0xffc46a,col:{pelo:0xa06434,lana:0xf8d6a8,stoffa:0xec7430,stoffa3:0xffd860,gemma:0xffa040}}};
const famDi=c=>FAMI[c.id]||FAMI[c.base]||FAMI.mago;
if(EV.on)setTimeout(()=>cvCarica('famigli'),7000);
/* ---------- costruzione ---------- */
const famGelo=col=>{const a=new THREE.Color(),o={},G_={pelo:0x62b4ee,lana:0xd8f2ff,capelli:0x2a6cb8,stoffa:0x3a94dc,stoffa2:0x8ce0ff,stoffa3:0xc4f0ff,osso:0xa8dcf8,bocca:0x8fc8f0,oro:0xe4f8ff,cuoio:0x3a78b0,cuoio2:0x5a9cd0};for(const k in G_)o[k]=a.setHex(col[k]!=null?col[k]:G_[k]).lerp(new THREE.Color(G_[k]),.86).getHex();o.gemma=0x8fe8ff;return o;};
function famUnisci(L){let n=0;const A=L.map(g=>{const q=g.index?g.toNonIndexed():g;n+=q.attributes.position.count;return q;}),p=new Float32Array(n*3),m=new Float32Array(n*3);let o=0;for(const q of A){p.set(q.attributes.position.array,o);m.set(q.attributes.normal.array,o);o+=q.attributes.position.count*3;}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(m,3));return g;}
const FAM_M={b:new THREE.MeshBasicMaterial({color:0xfffaf0}),s:new THREE.MeshBasicMaterial({color:0x1a1220}),y:new THREE.MeshBasicMaterial({color:0xffd23a})};for(const k in FAM_M)FAM_M[k].userData.keep=true;
// occhi aperti e chiusi: grandi, con la luce, perché si leggano anche piccoli
function famOcchi(te,e,ice){const [x,y,z,r,st]=e,pa=(k,dx,dy,dz,fl)=>famUnisci([-1,1].map(s=>{const g=new THREE.SphereGeometry(r*k,10,7);g.scale(1,1.12,fl||.5);g.rotateY(s*Math.atan2(x,z)*.75);g.translate(s*x+(dx||0)*r,y+(dy||0)*r,z+(dz||0)*r);return g;})),ap=new THREE.Group(),ch=new THREE.Group(),M=(g,m,p)=>{const q=new THREE.Mesh(g,m);q.userData.skipOl=true;p.add(q);return q;};
  if(st==='f'){M(pa(1),new THREE.MeshBasicMaterial({color:ice?0x9ff0ff:0xc79aff}),ap);M(pa(.45,0,.1,.5),FAM_M.b,ap);}
  else if(st==='n'){M(pa(1),FAM_M.s,ap);M(pa(.42,.28,.40,.42),FAM_M.b,ap);}
  else{M(pa(1),st==='b'?FAM_M.b:st==='y'?FAM_M.y:new THREE.MeshBasicMaterial({color:ice?0xbff4ff:0xffe04a}),ap);M(pa(st==='g'?.42:.62,0,0,.36),FAM_M.s,ap);M(pa(.24,.22,.34,.66),FAM_M.b,ap);}
  const arc=famUnisci([-1,1].map(s=>{const g=new THREE.TorusGeometry(r*.95,r*.22,5,9,Math.PI);g.rotateZ(Math.PI);g.rotateY(s*Math.atan2(x,z)*.75);g.translate(s*x,y+r*.25,z+r*.35);return g;}));M(arc,st==='f'?new THREE.MeshBasicMaterial({color:ice?0x9ff0ff:0xc79aff}):FAM_M.s,ch);ch.visible=false;te.add(ap,ch);return {ap,ch};}
function famFai(cls,lv,ice){const D=famDi(cls),col=ice?famGelo(D.col):D.col,n=k=>'famigli.'+D.p+'_'+k,root=new THREE.Group(),g=evG(root,0,0,0),te=evG(g,...D.h),O={D,root,g,te,ali:[],seg:[],ten:[],k:null,sc:(lv>1?1.22:.94)*(ice?1.05:1)},A=(p,k,o)=>arr(p,n(k),Object.assign({col},o));
  A(te,'t');if(!/nuvola|medusa|teschio|serpe/.test(D.t))A(g,'c');
  if(D.w&&!/nuvola/.test(D.t))for(const s of [1,-1]){const q=evG(g,D.w[0]*s,D.w[1],D.w[2]),i=evG(q,0,0,0);i.scale.x=s;if(D.p==='lup'||D.p==='vol')continue;A(i,'a');O.ali.push({q,s});}
  if(D.k&&D.t!=='medusa'){O.k=evG(g,...D.k);if(D.p!=='pip')A(O.k,'k');}
  if(D.t==='medusa')for(let i=0;i<5;i++){const a=i/5*TAU+.3,q=evG(g,Math.sin(a)*.16,-.02,Math.cos(a)*.16);q.rotation.y=a;A(q,'k');O.ten.push(q);}
  if(D.t==='teschio'){O.m=evG(te,0,-.13,.04);A(O.m,'m');}
  if(D.t==='serpe'){for(let i=0;i<6;i++){const q=evG(root,0,0,0);A(q,'s',{k:1.02-i*.09});O.seg.push(q);}O.k=evG(root,0,0,0);A(O.k,'k',{k:.62});}
  if(D.t==='scimmia'){O.nu=evG(root,0,-.27,0);A(O.nu,'n');if(lv>1){O.ba=evG(O.ali[0].q,.112,-.21,.10);arr(O.ba,'famigli.bastone',{col,r:[0,0,.5]});}}
  if(lv>1)O.or=A(te,'o');if(O.or&&D.t==='medusa'){O.or.rotation.x=.32;}
  if(ice)arr(D.t==='serpe'?te:g,'famigli.gelo',{col,p:/quad/.test(D.t)?[0,.14,-.06]:D.t==='medusa'?[0,.24,-.06]:/nuvola|teschio/.test(D.t)?[0,.20,-.16]:D.t==='serpe'?[0,.12,-.12]:[0,.06,-.18],k:D.t==='quad'?1:.85});
  Object.assign(O,famOcchi(te,D.e,ice));root.scale.setScalar(O.sc);return O;}
/* ---------- pose: e = quanto è in volo svelto, so = sonno (0-1), mi = mira, fe = festa ---------- */
function famPosa(O,t,S){const {so=0,mi=0,rec=0,fe=0,v=0,vy=0}=S,w=1-so,D=O.D,b=Math.sin(t*(1.6+w*1.6)),resp=so*Math.sin(t*1.7)*.035,f=t*(10+v*1.4+fe*8+mi*4);
  O.g.position.set(0,w*Math.sin(t*2.6)*.03,-rec*.16);O.g.rotation.set(w*(clamp(v*.045,0,.35)-mi*.16+rec*.35-clamp(vy*.04,-.3,.3))+so*.10,0,w*b*.04);const gk=1+mi*.10*(1+Math.sin(t*40)*.25);O.g.scale.set(gk*(1+resp),(1-mi*.06+rec*.10)*(1+resp),gk);
  O.te.rotation.set(so*.42-w*.05*b+mi*.05-rec*.45,w*Math.sin(t*.9)*.16*(1-mi),so*.28+w*Math.sin(t*1.3)*.05+fe*Math.sin(t*13)*.25);O.te.position.set(D.h[0],D.h[1]-so*.05,D.h[2]);
  const ch=so>.5||t%3.7<.11;O.ap.visible=!ch;O.ch.visible=ch;const fz=mi>.4?.82:1;O.ap.scale.y=fz;
  for(const {q,s} of O.ali){if(D.t==='scimmia'){const su=fe?2.7+Math.sin(t*14)*.3:mi>.3&&s>0?1.5:.1+.12*Math.sin(t*2.3+s);q.rotation.set(-su*w-so*.5,0,s*(.1+fe*.2));}
    else{const batte=Math.sin(f)*.72+.18;q.rotation.set(0,s*(w*(.22+Math.cos(f)*.18)+so*1.15),s*(w*batte-so*.95));}}
  if(O.k){if(D.t==='nuvola'){const l=Math.sin(t*19)*Math.sin(t*7)>.2-mi||mi>.6;O.k.visible=so<.5&&l;O.k.scale.y=.8+mi*.5+.2*Math.sin(t*31);}
    else if(D.t==='teschio'){O.k.scale.set(1,(.75+.22*Math.sin(t*17)+.12*Math.sin(t*29))*(1+mi*.4-so*.6),1);O.k.rotation.x=-.2-clamp(v*.05,0,.6);}
    else if(D.t==='serpe'){}else O.k.rotation.set(w*(.12+Math.sin(t*3.1)*.16)-so*.25,w*Math.sin(t*(4+fe*9))*(.35+fe*.4)+so*1.1,0);}
  if(O.m){const ap=mi*.55+rec*.8+fe*.3*(1+Math.sin(t*16))+so*(.10+.08*Math.sin(t*1.7));O.m.rotation.x=ap;O.m.position.y=-.13-ap*.05;}
  if(D.t==='medusa'){const p=Math.sin(t*(3.2+v*.3+fe*4))*w;O.te.scale.set(1+p*.07,1-p*.09,1+p*.07);O.ten.forEach((q,i)=>{q.rotation.x=.12+p*.16+Math.sin(t*2.2+i*1.3)*.16+w*clamp(v*.06,0,.7);q.rotation.z=Math.sin(t*1.8+i)*.14;});if(O.or)O.or.rotation.y=t*.9;}
  // corpo del drago: un'onda che segue la testa; quando dorme si arrotola
  if(D.t==='serpe'){const N=O.seg.length+1,P_=i=>{const u=i*.175,on=Math.sin(t*4.2-i*.95),a=i*.98+.5,r=.23+i*.006;return [lerp(Math.cos(t*2.1-i*.6)*.05,Math.sin(a)*r,so),lerp(.02+on*.085*(1+i*.12),-.06-i*.004,so),lerp(.02-u,Math.cos(a)*r-.02,so)];};const L=[];for(let i=0;i<=N;i++)L.push(P_(i));for(let i=0;i<N;i++){const q=i<O.seg.length?O.seg[i]:O.k,a=L[i],c=L[i+1],dx=a[0]-c[0],dy=a[1]-c[1],dz=a[2]-c[2];q.position.set(...a);q.rotation.order='YXZ';q.rotation.y=Math.atan2(dx,dz);q.rotation.x=-Math.atan2(dy,Math.hypot(dx,dz));}}
  if(O.nu){O.nu.position.y=-.27+w*Math.sin(t*2.6)*.03;O.nu.scale.set(1+Math.sin(t*2)*.03,1,1+Math.cos(t*2)*.03);}if(O.ba)O.ba.rotation.z=fe?t*14:mi>.3?t*10:.3;}
/* ---------- in gioco ---------- */
const PET={O:null,key:'',x:0,y:0,z:.35,vx:0,vy:0,yaw:0,cd:1,mi:0,rec:0,so:0,joy:0,nato:0,zz:[]};
const famOn=()=>lvC('famiglio')>0&&cardOn()&&!P.dead;
function famVia(){if(PET.O){scene.remove(PET.O.root);disposeObj(PET.O.root);PET.O=null;PET.key='';}for(const z of PET.zz)z.visible=false;}
function famPronto(){const lv=Math.min(2,lvC('famiglio')),ice=!!lvC('evo_gelo'),key=G.cls.id+lv+ice;if(PET.key===key)return true;if(!CV_PAL.famigli){cvCarica('famigli');return false;}
  const prima=PET.O,nuovo=!prima;famVia();PET.O=famFai(G.cls,lv,ice);PET.key=key;scene.add(PET.O.root);if(nuovo){PET.x=P.x-P.face*1.1;PET.y=P.y+2.4;PET.z=(P.z||0)+.35;PET.yaw=P.face;}PET.nato=1;burst(PET.x,PET.y,PET.O.D.sp,24,4,2,.1);fxRing(PET.x,PET.y,.2,PET.O.D.sp,1.3,.4,true);
  if(G.state==='play'&&!G.safe&&P.y>=0&&PET.avv!==key){PET.avv=key;toast(PET.O.D.n,ice?'È diventato di ghiaccio':lv>1?'È cresciuto!':'Ti segue e combatte con te');sfx('pick');}return true;}
const famBersaglio=()=>{let b=null,d=12;for(const e of foes()){const q=Math.abs(e.x-PET.x);if(q<d&&!(typeof isThief==='function'&&isThief(e)&&e.beffa>0)){d=q;b=e;}}return b;};
// spara: stesso danno e stesso ritmo di prima, ma negli ultimi istanti si avvicina e prende la mira
function famSpara(dt){const lf=lvC('famiglio'),eg=lvC('evo_gelo');PET.cd-=dt;const t=PET.cd<.5?famBersaglio():null;PET.tg=t;if(PET.cd>0)return;if(!t){PET.cd=.3;return;}PET.cd=eg?.6:lf>1?.9:1.4;const x=PET.x+Math.sign(t.x-PET.x)*.3,y=PET.y+.1,ax=t.x-x,ay=(t.y+t.h/2)-y,l=Math.hypot(ax,ay)||1,c=eg?0xbfeaff:PET.O?PET.O.D.sp:0x9ef0ff;PET.rec=1;PET.mi=0;
  pProj({x,y,vx:ax/l*15,vy:ay/l*15,kind:'bolt',col:c,sz:eg?.65:.5,dmg:weaponDamage()*(lf>1?.5:.35),homing:8,life:1.6,kb:2,effect:eg?'gelo':G.weapon.effect,pierce:!!eg});burst(x,y,c,7,3,0,0);}
const _ufFam=updFloor;updFloor=function(dt){_ufFam.apply(this,arguments);if(famOn()&&G.state==='play'&&!G.safe)try{famSpara(dt);}catch(e){console.warn('famiglio',e);}};
const famTesta=new THREE.Vector3();let famZt=null;
function famZeta(dt){if(!famZt)famZt=slTex(32,32,g=>{g.clearRect(0,0,32,32);g.fillStyle='#fff';g.fillRect(7,6,18,4);g.fillRect(7,22,18,4);for(let i=0;i<13;i++)g.fillRect(19-i,9+i,6,2);});while(PET.zz.length<3){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:famZt,color:0xdfeaff,transparent:true,depthWrite:false}));s.userData.keep=true;s.visible=false;scene.add(s);PET.zz.push(s);}
  PET.zz.forEach((s,i)=>{const on=PET.so>.9,u=(G.time*.38+i/3)%1;s.visible=on;if(!on)return;s.position.set(PET.x+.18+u*.35+Math.sin(u*9)*.05,PET.y+.28+u*.85,PET.z+.2);s.scale.setScalar(.10+u*.16);s.material.opacity=Math.sin(u*Math.PI)*.9;});}
function famTick(dt){const st=G.state,vede=famOn()&&hero&&hero.root.visible&&!/^(cine|intro|waking|select|wardrobe|menu)$/.test(st);if(!vede){if(PET.O)PET.O.root.visible=false;for(const z of PET.zz)z.visible=false;if(!famOn()&&G.scene!=='tower')famVia();return;}if(!famPronto())return;
  const O=PET.O,t=G.time,dorme=!!G.safe&&st!=='climb'&&st!=='enter';O.root.visible=true;PET.so=approach(PET.so,dorme?1:0,dt*(dorme?.9:2.2));PET.joy=Math.max(0,PET.joy-dt);PET.rec=Math.max(0,PET.rec-dt*4.5);PET.nato=Math.max(0,PET.nato-dt*1.6);
  const tg=!dorme&&PET.joy<=0&&st==='play'?PET.tg&&!PET.tg.dead?PET.tg:null:null;PET.mi=approach(PET.mi,tg&&PET.cd<.45?1:0,dt*5);let tx,ty,tz=(P.z||0)+.35,k=5.5,gi=P.face;const lato=CPET&&CPET.id?1:-1;
  if(dorme){hero.head.getWorldPosition(famTesta);tx=famTesta.x-P.face*.34;ty=famTesta.y+(O.D.t==='scimmia'?.10:-.02);tz=famTesta.z+.10;k=PET.so>.8?22:4;gi=P.face;}
  else if(PET.joy>0){const a=(4.6-PET.joy)*5.2;tx=P.x+Math.sin(a)*1.35;ty=P.y+2.5+Math.sin(a*2)*.35;tz+=Math.cos(a)*.45;k=12;gi=Math.cos(a)>0?1:-1;if(Math.random()<dt*22)burst(PET.x,PET.y,pick([0xffd27a,0xff7a9a,0x7fe0ff,0xa8f07a]),1,1.5,1,.35);}
  else if(tg){const d=tg.x>P.x?1:-1;tx=P.x+d*1.25;ty=P.y+2.15;k=6.5;gi=tg.x>PET.x?1:-1;}
  else{tx=P.x+lato*P.face*1.15;ty=P.y+2.3+Math.sin(t*2)*.14;}
  // sotto una pedana si abbassa, così non ci finisce dentro
  if(!dorme&&G.scene==='tower')for(const b of G.solids||[]){const giu=b.y1;if(tx>b.x1-.7&&tx<b.x2+.7&&P.y<giu-.5&&ty+.75>giu&&ty-.5<b.y2)ty=Math.max(P.y+1.2,giu-.72);}
  ty=Math.max(ty,.55);const q=damp(dt,k),x0=PET.x,y0=PET.y;if(Math.abs(tx-PET.x)>14||Math.abs(ty-PET.y)>9){PET.x=tx;PET.y=ty;PET.z=tz;}else{PET.x+=(tx-PET.x)*q;PET.y+=(ty-PET.y)*q;PET.z+=(tz-PET.z)*q;}
  const vx=dt>0?clamp((PET.x-x0)/dt,-14,14):0,vy=dt>0?clamp((PET.y-y0)/dt,-12,12):0;PET.vx+=(vx-PET.vx)*damp(dt,9);PET.vy+=(vy-PET.vy)*damp(dt,9);if(!dorme&&!tg&&PET.joy<=0&&Math.abs(PET.vx)>1.2)gi=Math.sign(PET.vx);
  PET.yaw+=(gi*(dorme?.55:1.02)-PET.yaw)*damp(dt,tg?14:8);const so=PET.so*PET.so*(3-2*PET.so);O.root.position.set(PET.x,PET.y,PET.z);O.root.rotation.set(0,PET.yaw,0);O.root.scale.setScalar(O.sc*(1-so*.22)*(PET.nato>0?1+Math.sin(PET.nato*Math.PI)*.35:1));
  famPosa(O,t,{so,mi:PET.mi,rec:PET.rec,fe:PET.joy>0?1:0,v:Math.abs(PET.vx),vy:PET.vy});famZeta(dt);
  if(PET.mi>.5&&Math.random()<dt*30)burst(PET.x+gi*.4,PET.y+.1,O.D.sp,1,.8,0,-.1);else if(!dorme&&Math.random()<dt*(1.5+Math.abs(PET.vx)*.5))burst(PET.x-gi*.2,PET.y-.1,lvC('evo_gelo')?0xbfeaff:O.D.sp,1,.4,-.2,.05);}
const _uhFam=updHeroVisual;updHeroVisual=function(dt){const r=_uhFam.apply(this,arguments);try{famTick(dt);}catch(e){console.warn('famiglio',e);}return r;};
const _keFam=killEnemy;killEnemy=function(e){const viva=e&&!e.dead,r=_keFam.apply(this,arguments);if(viva&&e.dead&&e.type==='boss'&&famOn()&&PET.O){PET.joy=4.6;if(audioOk())[88,91,95,100].forEach((n,i)=>note(440*Math.pow(2,(n-69)/12),{type:'triangle',dur:.12,vol:.05,at:AU.ctx.currentTime+.5+i*.11}));}return r;};
const _ecFam=enterCellar;enterCellar=function(){famVia();PET.avv='';PET.so=PET.joy=0;return _ecFam.apply(this,arguments);};
/* ---------- la carta mostra la creatura del tuo eroe ---------- */
const FAM_PIC={};function famPic(cls,lv,ice){const k=cls.id+lv+(ice?'g':'');if(FAM_PIC[k])return FAM_PIC[k];if(!CV_PAL.famigli){cvCarica('famigli');return '';}try{const O=famFai(cls,lv,ice);famPosa(O,1.234,{});for(const a of O.ali)if(O.D.t!=='scimmia')a.q.rotation.z=a.s*.35;O.root.rotation.set(.06,.55,0);O.root.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(O.root),c=b.getCenter(new THREE.Vector3()),s=b.getSize(new THREE.Vector3());const u=psURL(psShot(O.root,96,96,{cx:c.x,cy:c.y,h:Math.max(s.x,s.y)*1.06,dist:9,oy:.2},false));disposeObj(O.root);return FAM_PIC[k]=u;}catch(e){console.warn('ritratto famiglio',e);return '';}}
{const u=UPG.find(q=>q.id==='famiglio');u.desc=()=>{const D=famDi(G.cls);return nxLv('famiglio')>1?`${D.n}: cresce, spara più spesso e più forte`:`${D.un} ti segue e spara ai nemici`;};
 const st=document.createElement('style');st.textContent='.card-icon.fam{background:none!important;border:0!important;box-shadow:none!important}.card-icon.fam img{width:100%;height:100%;object-fit:contain;image-rendering:pixelated;transform:scale(1.75)}';document.head.appendChild(st);}
const _chFam=cardHTML;cardHTML=function(o,i){const h=_chFam.apply(this,arguments);if(o&&(o.id==='famiglio'||o.id==='evo_gelo')){const u=famPic(G.cls,o.id==='evo_gelo'?2:Math.min(2,nxLv('famiglio')),o.id==='evo_gelo');if(u)return h.replace(/<span class="card-icon">[\s\S]*?<\/span>/,`<span class="card-icon fam"><img src="${u}" alt=""></span>`);}return h;};
