/* =========================================================
   L'ORSO DEL DRUIDO, IL MERCANTE, IL FABBRO E L'ARREDO
   Forme scolpite: eroi/c_orso, eroi/c_arredo, eroi/n_mercante, eroi/n_fabbro (programma: modelli/eroi/arredo.py).
   ========================================================= */
/* ---------- pezzi d'arredo: si montano appena arrivano ---------- */
const ARR_MT={acciaio:.35,acciaio2:.28,oro:.5};
function arrP(n,col){const c=n.split('.')[0],P_=Object.assign({},CV_PAL[c],col||{});P_.mt=Object.assign({},ARR_MT,col&&col.mt);return P_;}
// o: {p posizione, r giri [x,y,z], k scala (numero o [x,y,z]), col colori, poi funzione quando c'è}
function arr(par,nome,o){o=o||{};const g=new THREE.Group();if(o.p)g.position.set(...o.p);if(o.r)g.rotation.set(...o.r);if(o.k)typeof o.k==='number'?g.scale.setScalar(o.k):g.scale.set(...o.k);par.add(g);
  const metti=()=>{const D=avPezzo(nome);if(!D||g.userData.ok)return;g.userData.ok=true;avMesh(D,arrP(nome,o.col),'a'+(o.col?JSON.stringify(o.col):''),g,o.mat);if(o.poi)o.poi(g);};
  if(AV.dati.has(nome))metti();else if(EV.on)cvCarica(nome.split('.')[0]).then(metti);return g;}

/* ---------- l'orso ---------- */
const ORSO={L1:[.50,.50,.46,.46],L2:[.50,.50,.50,.50]};
if(EV.on){const pre=()=>{if(G.cls&&(G.cls.id==='druido'||G.cls.base==='druido'))cvCarica('orso');};pre();const _scO=setClass;setClass=function(){const r=_scO.apply(this,arguments);pre();return r;};setTimeout(()=>cvCarica('orso'),9000);}
function orsoCrea(){const g=new THREE.Group();g.visible=false;scene.add(g);const gr=(p,x,y,z)=>evG(p,x,y,z),P_=arrP('orso.testa'),mat=bmMat();mat.emissive.setHex(0xaebfe0);mat.emissiveIntensity=.07;
  const m=(p,n,sx)=>{const D=avPezzo('orso.'+n),q=new THREE.Group();if(sx<0)q.scale.x=-1;p.add(q);avMesh(D,P_,'orso',q,mat);};
  const corpo=gr(g,0,1.12,-.50),tor=gr(corpo,0,.04,.60),testa=gr(tor,0,.30,.62),masc=gr(testa,0,-.06,.34);m(corpo,'dietro');m(tor,'torace');m(testa,'testa');m(masc,'mascella');const Z=[];
  for(const [i,sx] of [[0,-1],[1,1]]){const s=gr(tor,sx*.36,-.08,.42),b=gr(s,0,-.50,0),p=gr(b,0,-.50,0);m(s,'zampaAs',sx);m(b,'zampaAg',sx);m(p,'zampaAp',sx);Z[i]={s,b,p,x:sx*.34,z:.54,pg:-1,par:tor};}
  for(const [i,sx] of [[2,-1],[3,1]]){const s=gr(corpo,sx*.32,-.10,-.16),b=gr(s,0,-.46,0),p=gr(b,0,-.50,0);m(s,'zampaDs',sx);m(b,'zampaDg',sx);m(p,'zampaDp',sx);Z[i]={s,b,p,x:sx*.31,z:-.62,pg:1,par:corpo};}
  g.userData={vero:{},orso:true,corpo,tor,testa,masc,Z,mat,cyc:0,lato:1,A0:null,S:{},atk:0};return g;}
const orV=new THREE.Vector3(),orM=new THREE.Matrix4(),orQ=new THREE.Quaternion(),orF=[0,.10,.52,.62],orW=[.25,.75,0,.5];
function orsoPosa(B,g,dt,v,A){const S=B.S,tm=G.time,terra=P.onGround||G.state!=='play',a=clamp((v-2.2)/4,0,1),corre=terra&&v>.5&&!A,len=lerp(1.5,3.3,a),d=Math.min(lerp(.64,.34,a),1.30/len);if(corre)B.cyc=(B.cyc+dt*v/len)%1;
  const c=B.cyc,k=corre?Math.min(1,v/2.2):0,on=2*Math.PI*c,m=(n,t,f)=>vvS(S,n,t,dt,f||5,.75);
  // colpo: si alza sulle zampe dietro, spazza con una zampa e ricade
  let su=0,sw=0,ap=.10+Math.sin(tm*1.3)*.03,giu=0;if(A){if(B.A0!==A){B.A0=A;B.lato=-B.lato;}const w=A.wind,ac=A.act,t=A.t,u=t<w?easeOutCubic(t/w):t<w+ac?1:1-easeInOutCubic(clamp((t-w-ac)/Math.max(.01,A.rec),0,1));su=u;sw=t<w?-u:t<w+ac?lerp(-1,1,easeOutCubic((t-w)/ac)):u;ap=.75*u;}else B.A0=null;
  const aria=!terra;if(aria)ap=.35;if(P.vy>2&&aria)su=.35;if(G.state==='select'&&!A)ap=.25+.45*Math.max(0,Math.sin(tm*.9));
  const galp=Math.sin(on+1.2)*a*k,bp=m('bp',-su*.62+galp*.10+(aria?clamp(-P.vy*.025,-.25,.3):0),A?9:5);
  B.corpo.position.y=1.12-.07-m('cr',(corre?.05*a:0)-su*.10,6)+Math.abs(Math.sin(on))*.07*a*k+Math.sin(tm*1.7)*.008;B.corpo.rotation.x=bp;B.corpo.rotation.z=Math.sin(on)*.045*(1-a)*k;B.corpo.rotation.y=Math.sin(on)*.06*(1-a)*k;
  B.tor.rotation.x=m('tx',-su*.30-galp*.22+Math.sin(tm*1.7)*.012,A?10:6);B.tor.rotation.y=m('ty',sw*.34*B.lato-Math.sin(on)*.07*(1-a)*k,A?12:5);B.tor.rotation.z=m('tz',sw*.16*B.lato,A?11:5);
  B.testa.rotation.x=m('hx',-bp*.75+su*.22+(corre?.10+galp*.16:.06+Math.sin(tm*.8)*.05)-(G.state==='select'?.12:0),6);B.testa.rotation.y=m('hy',sw*-.25*B.lato+(corre?0:Math.sin(tm*.47)*.26),4);B.masc.rotation.x=m('j',ap*.62,9);
  g.updateMatrixWorld(true);const D2=d*len;
  B.Z.forEach((q,i)=>{const dav=i<2,L1=ORSO.L1[i],L2=ORSO.L2[i];let y=.085,z=q.z,an=0,libera=0;
    if(corre){const ph=((c+lerp(orW[i],orF[(i+2)%4],a))%1+1)%1,zA=q.z+D2*.46;if(ph<d){const u=ph/d,h=Math.max(0,(u-.62)/.38);z=zA-D2*u;an=h*h*.8;y+=.16*Math.sin(an);}else{const u=(ph-d)/(1-d),e=u*u*(3-2*u);z=zA-D2*(1-e);y+=lerp(.16,.34,a)*Math.pow(Math.sin(Math.PI*Math.pow(u,.8)),1.2);an=lerp(.9,-.15,Math.min(1,u*1.3));}}
    if(aria){y=dav?.55:.34;z=q.z+(dav?.22:-.38)*(P.vy>0?1:.6);an=.7;}
    orV.set(q.x,y,z).applyMatrix4(g.matrixWorld).applyMatrix4(orM.copy(q.par.matrixWorld).invert()).sub(q.s.position);catena2(q.s,q.b,orV,L1,L2,q.pg,1);
    if(dav&&su>.01){const mia=(i?1:-1)===B.lato,w=su;orQ.setFromEuler(mvE.set(mia?lerp(-2.15,-.55,(sw+1)/2):-.75,0,(i?1:-1)*(mia?lerp(.75,-.55,(sw+1)/2):.18),'YXZ'));q.s.quaternion.slerp(orQ,w);orQ.setFromEuler(mvE.set(mia?-.45:-1.05,0,0));q.b.quaternion.slerp(orQ,w);libera=w;}
    orQ.copy(q.s.quaternion).premultiply(q.par===B.tor?mvQ.copy(B.corpo.quaternion).multiply(B.tor.quaternion):B.corpo.quaternion).multiply(q.b.quaternion).invert();mvQ2.setFromEuler(mvE.set(an,0,0));orQ.multiply(mvQ2);if(libera){mvQ2.setFromEuler(mvE.set(.25,0,0));orQ.slerp(mvQ2,libera);}q.p.quaternion.copy(orQ);});}
const _ubOr=updBear;
updBear=function(on,R,dt,run,speed){if(!EV.on||!CV_PAL.orso){if(on&&EV.on)cvCarica('orso');return _ubOr.apply(this,arguments);}
  if(!on&&!(bearM&&bearM.userData.orso))return _ubOr.apply(this,arguments);if(bearM&&!bearM.userData.orso){scene.remove(bearM);bearM=null;}if(!bearM)bearM=orsoCrea();const B=bearM.userData;
  B.pt=approach(B.pt||0,on?1:0,dt/.80);const p=B.pt;if(p<=0){bearM.visible=false;return;}
  // l'eroe si incurva e si gonfia di luce verde, poi l'orso si apre dal suo corpo
  const k1=easeInOutCubic(clamp(p/.5,0,1)),k2=clamp((p-.34)/.66,0,1),hs=p<.5?1+.28*k1:1.28*(1-easeInOutCubic(clamp((p-.5)/.22,0,1)));R.root.scale.setScalar(Math.max(.001,hs));if(hs<.03)R.model.visible=false;for(const mm of R.mats){mm.emissive.setHex(0x4e9a3a);mm.emissiveIntensity=1.1*k1;}
  const rp=R.root.position;if(p<1)for(let i=0;i<3;i++){const a=Math.random()*TAU,r=.5+.9*p;burst(rp.x+Math.cos(a)*r,rp.y+rand(.1,1.9),i===0?0x8dff7a:i===1?0x6f9a44:0x5a3c26,1,1.4,1.8,-.2,rp.z+Math.sin(a)*r*.5);}
  bearM.visible=k2>0;bearM.position.copy(rp);bearM.rotation.y=R.model.rotation.y;bearM.scale.setScalar(Math.max(.02,lerp(.35,1,easeOutBack(k2))));
  for(const c of [B.mat]){if(P.hurtT>0){c.emissive.setHex(0xff5a4a);c.emissiveIntensity=.7*clamp(P.hurtT/.25,0,1);}else if(p<1){c.emissive.setHex(0x7fe08a);c.emissiveIntensity=1.2*(1-p);}else{c.emissive.setHex(0xaebfe0);c.emissiveIntensity=.07;}}
  orsoPosa(B,bearM,dt,G.state==='play'||G.state==='cellar'?Math.abs(P.vx):0,P.atk);
  // passi pesanti e foglie che si staccano
  if(p>=1&&G.state==='play'){const st=Math.floor(B.cyc*2);if(st!==B.st&&P.onGround&&Math.abs(P.vx)>2){B.st=st;puffAt(P.x-P.face*.5,P.y,P.face,4,4);}if(Math.random()<dt*5)burst(P.x+rand(-.7,.7),P.y+rand(1.2,2),0x6f9a44,1,.5,.2,.25,(P.z||0)+rand(-.2,.3));}};

/* ---------- gente vera: corpo scolpito con le ossa, si muove da sé ---------- */
const GENTE=[];
function persona(nome,par,fn,o){o=o||{};const R=evOssa({});R.root.visible=false;par.add(R.root);const g={R,fn,t:Math.random()*9,S:{}};R.root.userData.vero=R;
  const monta=()=>{const D=EV.dati.get(nome);if(!D||R.evD)return;const m=bmMat();m.emissive.setHex(0xaebfe0);m.emissiveIntensity=.07;R.mats.push(m);R.evD=D;R.pelle=evPelle(R,D,Object.assign({},D.pal,{mt:Object.assign({},ARR_MT,{gemma:1})}),'base',R.model);R.root.visible=true;if(o.poi)o.poi(R,g);fn(R,0,g);if(SALA.on&&par===cellarG)R.root.traverse(q=>{if(q.isMesh&&q.visible){q.visible=false;SALA.via.push(q);}});};
  if(EV.dati.get(nome))monta();else if(EV.on)evCarica(nome).then(monta);g.monta=monta;GENTE.push(g);return g;}
// si aggiornano solo quelli che si vedono davvero; quelli smontati si tolgono dalla lista
const _ucGe=updCamera;updCamera=function(dt){_ucGe(dt);for(let i=GENTE.length-1;i>=0;i--){const g=GENTE[i];let v=g.R.root.visible,o=g.R.root;for(;o.parent;o=o.parent)if(!o.visible)v=false;if(o!==scene){if(g.sc)GENTE.splice(i,1);continue;}g.sc=true;if(v&&dt>0){g.t+=dt;g.R.root.getWorldPosition(orV);if(Math.abs(orV.x-camPos.x)<16)g.fn(g.R,dt,g);}}};
const ge=(k,x,y,z)=>{k.rotation.order='YXZ';k.rotation.set(x||0,y||0,z||0);};
function geSguardo(R,g,dt,max){R.root.getWorldPosition(orV);const d=P.x-orV.x,vic=Math.abs(d)<6&&(G.state==='cellar'||G.state==='play');return vvS(g.S,'sg',vic?clamp(Math.atan2(d,2.4)-(g.ry||0),-max,max):Math.sin(g.t*.35)*.25,dt||.016,1.6,.9);}
// mercante: una mano sul bastone con la lanterna, l'altra che invita a guardare la merce
function gesti_mercante(R,dt,g){const t=g.t,b=Math.sin(t*1.5),y=geSguardo(R,g,dt,.8),inv=Math.pow(Math.max(0,Math.sin(t*.55)),3);ge(R.pelvis,0,0,Math.sin(t*.7)*.02);ge(R.torso,.06+b*.012,y*.25,-Math.sin(t*.7)*.03);ge(R.chest,b*.015,y*.15);ge(R.head,.06-inv*.08+b*.01,y*.55,Math.sin(t*.6)*.05);
  ge(R.arms[0].sh,-.55-inv*.45+b*.02,-.15-inv*.35,-.30-inv*.35);ge(R.arms[0].el,-.95+inv*.45,0,0);ge(R.arms[1].sh,-.62,.25,.42);ge(R.arms[1].el,-1.02);ge(R.legs[0].hip,0,0,-.05);ge(R.legs[1].hip,0,0,.05);
  if(g.bast)g.bast.rotation.z=Math.sin(t*.8)*.012;if(g.lan){g.lan.rotation.z=Math.sin(t*1.7)*.10;g.lan.rotation.x=Math.sin(t*1.3+1)*.06;}}
// il nano: gambe corte, spalle larghe; tiene il ferro con le tenaglie e il martello alzato sulla spalla, senza colpire
function gesti_fabbro(R,dt,g){const t=g.t,b=Math.sin(t*1.9),y=geSguardo(R,g,dt,.7),g1=Math.pow(Math.max(0,Math.sin(t*.42)),4);ge(R.pelvis,0,-.10,0);ge(R.torso,.16+b*.015,y*.15+.05,0);ge(R.chest,b*.02,y*.15);ge(R.head,.10-.14*g1,y*.6,Math.sin(t*.5)*.04);
  ge(R.arms[0].sh,-1.05-g1*.16+b*.015,-.10,-.42);ge(R.arms[0].el,-1.95+g1*.10);ge(R.arms[0].wr,-.25);ge(R.arms[1].sh,-.72+b*.01,-.28,.30);ge(R.arms[1].el,-.62);ge(R.arms[1].wr,.2);ge(R.legs[0].hip,-.10,-.15,-.13);ge(R.legs[1].hip,.06,.15,.13);ge(R.legs[0].knee,.12);ge(R.legs[1].knee,.05);}

/* ---------- bancarella: la stessa nel seminterrato e sui piani della torre ---------- */
const POZIONI=[0xff4a5e,0x5ac8ff,0x7fe08a,0xd79bff];
function bancarella(){const g=new THREE.Group();g.userData.gente=[];arr(g,'arredo.tappeto',{p:[-.45,0,.35]});arr(g,'arredo.banco',{p:[-1.18,0,.10],k:[.86,.94,.95]});
  const T=.86;POZIONI.forEach((c,i)=>arr(g,'merce.pozione',{p:[-1.86+i*.20,T,.02+(i%2)*.20],k:.92-(i%3)*.12,col:{gemma:c,bianco:0xbfd4e0,mt:{gemma:0}}}));
  arr(g,'merce.scrigno1',{p:[-.72,T,.10],r:[0,-.45,0],k:.27,col:{stoffa:0x6a4426,acciaio:0xd9a441,gemma:0xff5470}});arr(g,'merce.coperchio1',{p:[-.72+.05,T+.19,-.005],r:[-.95,-.45,0],k:.27,col:{stoffa:0x6a4426,acciaio:0xd9a441,gemma:0xff5470}});
  const cr=arr(g,'merce.frammento',{p:[-1.08,T+.10,.02],k:.36,col:{gemma:0x9a5ae0}});arr(g,'merce.pacco',{p:[.95,0,-.62],k:.75});arr(g,'arredo.cassa',{p:[1.45,0,-.85],r:[0,.25,0],k:.85});arr(g,'merce.amuleto',{p:[-.34,1.30,.50],k:.30,col:{gemma:0xff4d6a}});
  const bast=new THREE.Group();bast.position.set(.74,0,.34);g.add(bast);arr(bast,'arredo.bastone',{p:[0,0,0],r:[0,0,0]});const lan=new THREE.Group();lan.position.set(.33,2.20,0);bast.add(lan);arr(lan,'arredo.lanterna',{p:[0,-.17,0],k:.95,col:{gemma:0xffd27a}});
  const pr=persona('n_mercante',g,(R,dt,q)=>{gesti_mercante(R,dt,q);cr.rotation.y+=dt*.8;cr.position.y=T+.10+Math.sin(q.t*1.6)*.04;},{poi:R=>{R.root.position.set(.26,0,.05);R.root.rotation.y=-.05;}});pr.bast=bast;pr.lan=lan;pr.ry=-.25;const lamp=mesh(sph(.05,6,5),new THREE.MeshBasicMaterial({color:0xffc56b}),0,-.36,0,lan,true);g.userData.parts={lamp,gem:cr};return g;}
if(EV.on)travelMerchantModel=function(){return bancarella();};
// ritratto del mercante per le finestre del negozio
function ritrattoMercante(){const D=EV.dati.get('n_mercante');if(!D){evCarica('n_mercante').then(()=>{PORTRAIT.v=null;travelPortrait.v=null;if(G.state==='shop')renderShop();});return '';}
  const R=evOssa({});R.mats.push(avMat());evPelle(R,D,Object.assign({},D.pal,{mt:Object.assign({},ARR_MT,{gemma:1})}),'base',R.model);const g={t:1.2,S:{}};gesti_mercante(R,0,g);R.root.rotation.y=.30;R.root.updateMatrixWorld(true);const u=psURL(psShot(R.root,96,96,{cx:.03,cy:1.78,h:.98,dist:9,oy:.02},false));R.sk.dispose();return u;}
if(EV.on){portraitImg=function(){return PORTRAIT.v||(PORTRAIT.v=ritrattoMercante()||null)||'';};travelPortrait=function(){return portraitImg();};}

/* ---------- seminterrato: al posto dell'arredo di prima ---------- */
function armaAppesa(par,t,r,v,o){const g=new THREE.Group();g.position.set(...o.p);if(o.r)g.rotation.set(...o.r);par.add(g);const m=()=>{try{const b=applyVariant(buildWeaponMesh(t,r,null),{type:t,rarity:r,v}).g;b.traverse(q=>{if(q.isPoints||q.isSprite)q.visible=false;});if(o.k)b.scale.multiplyScalar(o.k);g.add(b);if(SALA.on)b.traverse(q=>{if(q.isMesh&&q.visible){q.visible=false;SALA.via.push(q);}});}catch(e){}};avCarica(t).then(m);return g;}
if(EV.on)(function(){const C=cellarG;
  cvCarica('arredo').then(ok=>{if(!ok)return;for(const k of ['forno','altare','rastrelliera','armadio','bacheca','casse'])for(const o of ARRV[k]||[])o.traverse(q=>{if((q.isMesh||q.isPoints||q.isSprite)&&!q.userData.nuovo)q.visible=false;});
    const prima=new Set(C.children),wd=cellarWD;
    // fucina: forno di pietra con la cappa, incudine grande, mantice che respira, botte per la tempra
    const fx=FORGE_X-.45;arr(C,'arredo.forno',{p:[fx,0,-2.42]});mesh(new THREE.CylinderGeometry(.40,.46,CELLAR_CEIL-2.5,10),toon(0x5c5862),fx,2.5+(CELLAR_CEIL-2.5)/2,-2.45,cellarFe);mesh(new THREE.CylinderGeometry(.50,.50,.16,10),toon(0xc9963a),fx,2.72,-2.45,cellarFe);
    for(const dx of [-.28,.02,.30])CFX.flame(C,fx+dx,.98,-1.98,0xff7a20,1.7);
    const mz=arr(C,'arredo.mantice',{p:[fx-1.55,.62,-2.25],k:1.05});mesh(rbox(.10,.60,.10,.02),toon(0x432c1a),fx-1.80,.30,-2.35,C);mesh(rbox(.10,.60,.10,.02),toon(0x432c1a),fx-1.35,.30,-2.15,C);cellarAnims.push((dt,t)=>{mz.scale.y=1.05*(.86+.20*Math.sin(t*1.5));});
    arr(C,'arredo.botte',{p:[fx+1.48,0,-2.55],k:.86});
    const ix=fx+.55,iz=-1.02;arr(C,'arredo.incudine',{p:[ix,0,iz],k:1.22,r:[0,-.10,0]});
    const fb=persona('n_fabbro',C,gesti_fabbro,{poi:(R,io)=>{R.root.position.set(ix-1.02,0,iz-.10);R.root.rotation.y=.42;R.root.scale.set(1.26,.92,1.26);R.pelvis.position.y=.95*.72;for(const l of R.legs)l.hip.scale.y=.72;R.head.scale.multiplyScalar(1.10);
        arr(R.arms[0].wr,'arredo.martello',{p:[0,-.03,0],k:1.35});const te=arr(R.arms[1].wr,'arredo.tenaglie',{p:[0,-.02,0],k:1.15});const fe=arr(te,'arredo.ferro',{p:[0,-.44,.02],r:[0,Math.PI/2,0],k:.80});io.fe=fe;}});fb.ry=.42;
    for(const c of cellarLights){if(c.seed===4&&c.base===2)c.base=1.05;if(c.seed===7&&c.base===1.3)c.base=.62;}
    // bacheca, altare, rastrelliera
    arr(C,'arredo.bacheca',{p:[BOARD_X,2.15,-2.98],k:1.02});
    arr(C,'arredo.altare',{p:[PED_X,0,PED_Z],k:[1,1,1],col:{gemma:0x7ff0e4,bianco:0x77727f,pelo:0x56525f}});pedRunes.visible=false;
    arr(C,'arredo.rastrelliera',{p:[PED_X,0,-2.90],k:.98});[['spada',2,1],['ascia',2,1],['katana',2,2],['martello',2,1],['falce',2,0]].forEach(([t,r,v],i)=>armaAppesa(C,t,r,v,{p:[PED_X+(-.96+i*.48)*.98,2.05,-2.72],r:[0,i%2?Math.PI/2:Math.PI/2,0],k:t==='falce'?.86:1}));
    // armadio di quercia con le ante: si apre quando lo usi
    const ar=arr(wd,'arredo.armadio',{p:[0,0,0],k:.97});ar.traverse(q=>q.userData.nuovo=1);for(const d of wdDoors){d.g.position.set(d.s*.79,0,.385);arr(d.g,'arredo.anta',{k:[d.s>0?-.97:.97,.97,.97]});}
    // qua e là: botti, casse, lanterne appese
    arr(cellarFe,'arredo.cassa',{p:[10.95,0,-2.5],k:.95,r:[0,.2,0]});arr(cellarFe,'arredo.cassa',{p:[10.85,.76,-2.5],k:.62,r:[0,-.4,0]});arr(cellarFe,'arredo.botte',{p:[5.15,0,-2.5],k:.95});arr(cellarFe,'arredo.botte',{p:[-8.75,0,-2.45],k:.80});arr(C,'arredo.botte',{p:[-14.6,0,-2.45],k:.95});arr(C,'arredo.cassa',{p:[-13.75,0,-2.6],k:.80,r:[0,-.25,0]});arr(cellarFe,'arredo.botte',{p:[17.3,0,-2.5],k:1.0});arr(cellarFe,'arredo.botte',{p:[16.5,0,-2.65],k:.85});arr(cellarFe,'arredo.cassa',{p:[17.9,0,-1.75],k:.7,r:[0,.4,0]});
    for(const [x,y,s] of [[-14.2,3.6,1.5],[-8.6,3.75,1.5],[.35,3.65,1.5],[5.0,3.55,1.5],[10.0,3.75,1.5]]){const p=new THREE.Group();p.position.set(x,CELLAR_CEIL,-2.0);cellarFe.add(p);mesh(new THREE.CylinderGeometry(.014,.014,CELLAR_CEIL-y-.2,5),toon(0x3a3a44),0,-(CELLAR_CEIL-y-.2)/2,0,p,true);arr(p,'arredo.lanterna',{p:[0,y-CELLAR_CEIL-.1,0],k:s,col:{gemma:0xffc46a}});const sd=x;cellarAnims.push((dt,t)=>{p.rotation.z=Math.sin(t*.8+sd)*.025;});}
    if(SALA.on)for(const o of C.children)if(!prima.has(o))o.traverse(q=>{if(q.isMesh){q.visible=false;SALA.via.push(q);}});});
  Promise.all([cvCarica('arredo'),cvCarica('merce'),evCarica('n_mercante')]).then(()=>{if(!CV_PAL.arredo||!EV.dati.get('n_mercante'))return;for(const o of ARRV.mercante)C.remove(o);const g=bancarella();g.position.set(SHOP_X+.35,0,-2.0);g.rotation.y=-.18;C.add(g);if(SALA.on)g.traverse(q=>{if(q.isMesh){q.visible=false;SALA.via.push(q);}});});
  evCarica('n_fabbro');})();
