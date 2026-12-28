/* =========================================================
   LE STANZE DELLA TORRE DEI RE (piani 1-100): ogni zona ha i suoi muri, le sue lesene, i suoi arredi,
   e al centro del muro il numero del piano scritto ogni volta con qualcosa di diverso.
   Cantine (1-10): dieci stanze disposte a mano (CNT_STANZE). Le altre zone: CNT_Z dice cosa c'è, cntPiano lo dispone piano per piano.
   Forme: eroi/c_cantine e eroi/c_z_* (programmi: modelli/oggetti/cantine.py, zone_a.py, zone_b.py, zone_c.py).
   ========================================================= */
const CNT={on:false,LES:[-29,-18,-8.2,3.6,10.75,20.4],NX:-2.3,NY:8.05,muri:{},cv:null,vale:f=>EV.on&&!G.tutorial&&!G.pvp&&f>=1&&f<=100&&!(FERRO&&T2.on)&&!isSafeFloor(f)};
if(EV.on)cvCarica('cantine');
/* ---------- le zone ----------
   pie: colori della pietra di lesene e archi [chiara, scura] · muri: tre facce [tipo, colore] · a: arredi a terra [pezzo, larghezza, t contro il muro / c staccato, scala]
   m: appesi al muro [pezzo, scala] · s: dal soffitto · fr: fregio [altezza, scala] · num: come si scrive il numero ai dieci piani della zona */
const CNT_Z=[
 {f:'cantine',num:['d cantine.n_fondo .64 .8 g','c calce 208,200,180','s cantine.n_salsiccia .52 1 1.12','d cantine.n_bottiglia .47 1.3 q','c inciso','assi','c vino 122,22,44','candele','d cantine.n_tronco .49 1.5 g','ossa'],
  col:{'cantine.n_fondo':[{cuoio2:0xb98048,cuoio:0x7a5230,acciaio2:0x6a6e7a}],'cantine.n_bottiglia':[null,null,{stoffa2:0x8a2c3a},null],'cantine.n_tronco':[{stoffa3:0xf2c668,cuoio2:0xb07a34}]}},
 {f:'z_armeria',pie:[0x9a8474,0x6e5a4c],muri:[['conci'],['mattoni',0x8a4a34],['intonaco',0xa8886a]],fr:[9.7,.72],
  a:[['lance',2.8,'t'],['armatura',1.3,'c'],['manichino',1.7,'c'],['bersaglio',1.8,'c'],['mola',2.7,'c'],['bombarda',2.9,'c'],['bancoarmi',2.7,'t'],['frecce',1.3,'c'],['cantine.cassetta',2,'c']],m:[['scudi',.62]],s:['cantine.lampada'],
  num:['d n_scudo .62 .72','s n_spada .86 1.05 1.2','calce','d n_freccia .44 2.1','c inciso #8a7462','d n_elmo .66 .80','c calce 70,110,190','assi','d n_scudo .62 .72','s n_spada .86 1.05 1.2'],
  col:{n_scudo:[null,{stoffa:0x3a62a8},null,{stoffa:0xd9a441}],n_elmo:[null,{stoffa:0x3a62a8}]}},
 {f:'z_biblioteca',pie:[0x8a6a4a,0x5c4230],muri:[['legno',0x5a3c28],['conci'],['intonaco',0x6a7a80]],fr:[9.55,.95],
  a:[['scaffalone',3.3,'t'],['scaffale',2.6,'t'],['scalone',.9,'t'],['leggio',1.2,'c'],['pila',2.5,'c'],['globo',1.6,'c'],['scrivania',2.5,'c'],['pergamene',2.2,'t'],['trespolo',1,'c'],['scaffalone',3.3,'t']],m:[['mappa',1.15]],s:['cantine.lampada'],
  num:['s n_libro .74 .95 1.15','c pergamena 60,34,20','d n_aperto .68 .92','candele','c inciso #66727a','','d n_gufo .74 .95','c gesso 236,240,232','s n_libro .74 .95 1.15','c ricamo #5a2a6a'],
  col:{n_libro:[null,{stoffa:0x3f6cae},{stoffa:0x4a7c50},{stoffa:0xd08a30},{stoffa:0x8a4a8c}]}},
 {f:'z_serra',pie:[0xb4a08e,0x7a685a],muri:[['muschio'],['mattoni',0x7a5a40],['intonaco',0x8a9a6e]],fr:[7.35,.95],
  a:[['aiuola',2.9,'c'],['vasone',2,'c'],['rampicante',2.8,'t'],['fungoni',2.9,'c'],['carnivora',1.7,'c'],['serretta',2,'t'],['attrezzi',2.5,'c'],['zucche',2.8,'c'],['fontanella',1.9,'t']],m:[],s:['cesto','cesto','cantine.lampada'],
  num:['d n_fiore .60 .88','s n_edera .80 .85 1','d n_zucca .62 .98','c calce 120,190,80','d n_fungo .62 .98','d n_fungo .62 .98','d n_fiore .60 .88','assi','','s n_edera .80 .85 1'],
  col:{n_fiore:[null,{bocca:0xf0c040},{bocca:0x7aa0f0},{bocca:0xf4f0f0}],n_fungo:[null,{stoffa:0xe87aa8},{stoffa:0xf0b83c}]}},
 {f:'z_cripta',pie:[0x8a86a0,0x5a566e],muri:[['conci'],['intonaco',0x5a5270],['mattoni',0x4a3a5a]],fr:[9.6,.78],
  a:[['sarcofago',3,'c'],['tombe',3,'c'],['loculi',3.1,'t'],['bara',2.6,'t'],['statua',1.3,'c'],['candelabro',1.3,'c'],['cantine.nicchia',3,'m'],['cantine.cella',4.2,'m']],m:[],ang:'tela',s:['cantine.lampada','cantine.gabbia'],
  num:['d n_cranio .60 .95','s n_tibia .92 1 1.1','d n_lapide .62 1','candele','c inciso #5e5a74','d n_occhi .74 1.62','c vino 128,60,190','ossa','d n_cranio .60 .95','ossa'],viola:1,col:{n_occhi:[{gemma:0xffe84a}]}},
 {f:'z_fucina',pie:[0x96705e,0x5e4438],muri:[['crepe'],['mattoni',0x8a4430],['conci']],fr:[9.6,.80],
  a:[['fornacione',3.2,'t'],['incudinona',2.4,'c'],['colata',3,'t'],['mantice',2.7,'c'],['stampi',2.6,'c'],['attrezzi',2.8,'t'],['tinozza',1.6,'c'],['cantine.carbone',3.1,'t'],['cantine.carriola',2.3,'c']],m:[],s:['crogiolo','cantine.lampada'],alone:{fornacione:[0xff6a1e,1.0,2.3],colata:[0xff6a1e,1.5,2.4]},
  num:['s n_barra .96 1 1','','d n_ferro .62 1.32','d n_ruota .60 .92','c lava 255,130,30','s n_lingotto .62 .95 1.1','c lava 255,130,30','s z_armeria.n_spada .86 1.05 1.2','d n_ferro .62 1.32','s n_barra .96 1 1'],
  col:{n_ferro:[{acciaio:0xc8ccd8}],n_ruota:[null,{acciaio:0xc88a3a},{acciaio:0x5a5c68}],n_lingotto:[null,null,{oro:0xa8b0bc,cuoio2:0x6a727e}]}},
 {f:'z_ghiaccio',pie:[0xb4cade,0x7c98b2],muri:[['ghiaccio'],['conci'],['ghiaccio']],fr:[7.35,1.05],
  a:[['blocco',2.3,'t'],['cristalli',2.7,'c'],['cascata',3.2,'t'],['pupazzo',1.9,'c'],['pinguini',2.2,'c'],['slitta',2.8,'c'],['pesci',2.4,'c'],['neve',3,'c']],m:[],s:['stalattiti','stalattiti','cantine.lampada'],
  num:['d n_cubo .47 1.12','s n_ghiaccio .92 .98 1.2','d n_fiocco .60 .98','c neve 240,248,255','c inciso #86b4d4','','s n_pesce .80 1 1.05','c calce 26,62,128','d n_cubo .47 1.12','s n_ghiaccio .92 .98 1.2'],
  col:{n_pesce:[null,{pelle:0x5ab0d8},null,{pelle:0xe05a5a}]}},
 {f:'z_osserva',pie:[0x8a88b8,0x565484],muri:[['stelle'],['conci'],['intonaco',0x3a3a78]],fr:[9.65,.95],
  a:[['telescopio',2,'c'],['armillare',1.8,'c'],['strumenti',2.5,'c'],['meteorite',1.5,'c'],['z_biblioteca.scaffale',2.6,'t'],['z_biblioteca.globo',1.6,'c'],['z_biblioteca.pila',2.5,'c'],['cantine.alambicco',2.2,'c']],m:[['orologione',1],['mappastelle',.9]],s:['planetario','cantine.lampada'],
  num:['d n_stella .54 .92','stelle','c gesso 220,228,255','d n_luna .56 1.02','stelle','d n_pianeta .66 1.1','c calce 230,180,90','','candele','d n_stella .54 .92'],
  col:{n_pianeta:[null,{stoffa:0x3a7ad8},{stoffa:0x52a878},{stoffa:0xb060c0}]}},
 {f:'z_trono',pie:[0xd8c4b0,0xa07c4a],muri:[['damasco',0x7a2236],['conci'],['damasco',0x4a3468]],fr:[9.6,1.0],
  a:[['trono',2.4,'c'],['colonnona',1.3,'c'],['vetrata',2.6,'t'],['tesoro',2.9,'c'],['banchetto',2.8,'c'],['drappo',3.4,'t'],['z_armeria.armatura',1.3,'c'],['z_biblioteca.scrivania',2.5,'c']],m:[],s:['lampadarione'],tappeto:1,
  num:['d n_moneta .56 1','c ricamo #8a1a2a','s n_scettro .92 1 1.75','d n_corona .76 1.08','d n_gemma .52 .92','d n_gemma .52 .92','c inciso #b8944a','s z_armeria.n_spada .86 1.05 1.75','candele','d n_corona .76 1.08'],
  col:{n_gemma:[null,{stoffa:0x3a6ae0},{stoffa:0x3aa85a},{stoffa:0xe0a830}],'z_armeria.n_spada':[{acciaio:0xe8b040,oro:0xb02038}]}},
 {f:'z_vetta',pie:[0xb0b6cc,0x7a8098],muri:[['neve'],['conci'],['neve']],fr:[9.65,.88],
  a:[['merli',3.4,'t'],['guglia',1.4,'c'],['campana',2.6,'c'],['nido',2.5,'c'],['parafulmine',1.6,'c'],['binocolo',1.2,'c'],['nuvola',3,'c'],['z_ghiaccio.neve',3,'c'],['z_osserva.telescopio',2,'c']],m:[],s:['nuvoletta','cantine.lampada'],nuvole:1,
  num:['','d n_nuvola .62 1.1','s n_fulmine .90 1.05 1.9','d n_sasso .50 1','s n_fulmine .90 1.05 1.9','s n_piuma .88 .92 1.4','c neve 236,242,255','d z_osserva.n_stella .54 .92','c inciso #7c829a','d z_osserva.n_stella .54 .92'],
  col:{n_piuma:[null,{iride:0xe8e4f4},{iride:0xb83a48,stoffa:0xf2c04a}]}}];
/* ---------- i muri: disegnati una volta, uguali per tutti (il caso ha un seme suo, così in co-op non sposta nient'altro) ---------- */
// facce particolari: legno a riquadri, pietra col muschio, crepe di lava, blocchi di ghiaccio, volta stellata, damasco, conci innevati
const cntNella=(g,f)=>{for(const ox of [0,512,-512])for(const oy of [0,512,-512]){g.save();g.translate(ox,oy);f();g.restore();}};
const CNT_FACCE={
 legno(g,z,c){g.fillStyle=shade(c,.45);g.fillRect(0,0,512,512);for(let i=0;i<4;i++)for(let j=0;j<2;j++){const x=i*128,y=j*256;g.fillStyle=shade(c,rand(.92,1.06));g.fillRect(x+3,y+3,122,250);g.fillStyle=shade(c,.66);rrect(g,x+20,y+22,88,210,5);g.fillStyle=shade(c,rand(.98,1.12));rrect(g,x+26,y+28,76,198,4);g.fillStyle='rgba(255,220,170,.10)';g.fillRect(x+26,y+28,76,4);g.fillStyle='rgba(0,0,0,.25)';g.fillRect(x+26,y+222,76,4);for(let k=0;k<9;k++){g.strokeStyle=`rgba(20,8,4,${rand(.08,.22)})`;g.lineWidth=1.5;g.beginPath();const a=x+rand(30,98);g.moveTo(a,y+30);g.quadraticCurveTo(a+rand(-7,7),y+120,a,y+224);g.stroke();}}},
 muschio(g,z,c,pietre){pietre(0,0,512,512,64,82,136,z.wall,.82,1.16,7);for(let i=0;i<34;i++){const x=rand(0,512),y=Math.floor(rand(0,8))*64+rand(-8,10),n=5+Math.floor(rand(0,10)),P_=[];for(let k=0;k<n;k++)P_.push([x+rand(-34,34),y+rand(-9,12),rand(6,17),rand(4,9),`rgba(${rand(70,110)|0},${rand(130,175)|0},${rand(50,80)|0},${rand(.45,.8)})`]);cntNella(g,()=>{for(const q of P_){g.fillStyle=q[4];g.beginPath();g.ellipse(q[0],q[1],q[2],q[3],0,0,TAU);g.fill();}});}},
 crepe(g,z,c,pietre){pietre(0,0,512,512,64,82,136,z.wall,.72,1.08,7);for(let i=0;i<5;i++){let x=rand(60,450),y=rand(0,400);const P_=[[x,y]];for(let k=0;k<9;k++){x+=rand(-26,26);y+=rand(8,30);P_.push([x,y]);}cntNella(g,()=>{for(const [w,s] of [[13,'rgba(255,90,20,.22)'],[6,'#d8461a'],[2.6,'#ffc85a']]){g.strokeStyle=s;g.lineWidth=w;g.lineJoin='round';g.beginPath();P_.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();}});}},
 ghiaccio(g,z,c,pietre){g.fillStyle='#3e5c78';g.fillRect(0,0,512,512);for(let r=0;r<4;r++)for(let i=-1;i<4;i++){const x=i*170.67+(r%2?85:0),y=r*128,a=rand(.86,1.12),gr=g.createLinearGradient(x,y,x+90,y+128);gr.addColorStop(0,shade('#a4d0ea',a));gr.addColorStop(1,shade('#6c9cc0',a));g.fillStyle=gr;if(i===3||i===-1)g.fillStyle='#86b4d4';rrect(g,x+3,y+3,164.6,122,14);g.fillStyle='rgba(255,255,255,.34)';rrect(g,x+14,y+11,62,7,3);rrect(g,x+14,y+24,7,34,3);g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=2;g.beginPath();let a1=x+rand(60,110),b1=y+rand(30,60);g.moveTo(a1,b1);for(let k=0;k<3;k++)g.lineTo(a1+=rand(-16,24),b1+=rand(8,20));g.stroke();}},
 stelle(g,z,c){const gr=g.createLinearGradient(0,0,0,512);gr.addColorStop(0,'#2a2c66');gr.addColorStop(.5,'#34377c');gr.addColorStop(1,'#2a2c66');g.fillStyle=gr;g.fillRect(0,0,512,512);for(let i=0;i<120;i++){g.fillStyle=`rgba(255,244,200,${rand(.25,.9)})`;const s=rand(1,3.4);g.fillRect(rand(4,506),rand(4,506),s,s);}
  for(let i=0;i<4;i++){const x=80+(i%2)*250+rand(-20,20),y=90+Math.floor(i/2)*250+rand(-20,20),n=5,P_=[];for(let k=0;k<n;k++)P_.push([x+k*30-50+rand(-8,8),y+rand(-46,46)]);g.strokeStyle='rgba(216,168,90,.5)';g.lineWidth=2;g.beginPath();P_.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();for(const q of P_){g.fillStyle='#e8c878';g.beginPath();for(let k=0;k<10;k++){const a=k*TAU/10,r=k%2?3:8;g.lineTo(q[0]+Math.sin(a)*r,q[1]-Math.cos(a)*r);}g.fill();}}},
 damasco(g,z,c){g.fillStyle=shade(c,.92);g.fillRect(0,0,512,512);for(let i=0;i<8;i++){g.fillStyle=i%2?'rgba(0,0,0,.10)':'rgba(255,255,255,.03)';g.fillRect(i*64,0,64,512);}for(let r=0;r<4;r++)for(let i=0;i<4;i++){const P_=[i*128+(r%2?96:32),r*128+64];cntNella(g,()=>{g.save();g.translate(P_[0],P_[1]);g.fillStyle='rgba(232,184,88,.52)';for(const s of [-1,1]){g.beginPath();g.ellipse(s*13,4,7,17,s*.5,0,TAU);g.fill();g.beginPath();g.ellipse(s*18,24,5,10,-s*.8,0,TAU);g.fill();}g.beginPath();g.moveTo(0,-34);g.quadraticCurveTo(13,-10,0,10);g.quadraticCurveTo(-13,-10,0,-34);g.fill();g.fillRect(-2,10,4,26);g.beginPath();g.arc(0,39,4,0,TAU);g.fill();g.restore();});}},
 neve(g,z,c,pietre){pietre(0,0,512,512,64,82,136,z.wall,.84,1.18,7);for(let r=0;r<8;r++)for(let i=0;i<7;i++){if(Math.random()<.45)continue;const x=rand(0,512),w=rand(20,58),y=r*64+3;cntNella(g,()=>{g.fillStyle='rgba(238,244,255,.88)';g.beginPath();g.ellipse(x,y+3,w,6,0,0,TAU);g.fill();g.beginPath();g.ellipse(x+w*.3,y+8,w*.35,6,0,0,TAU);g.fill();});}}};
function cntMuro(k){if(CNT.muri[k])return CNT.muri[k];return CNT.muri[k]=withSeed(811+k*97,()=>{const zi=Math.floor(k/3),z=ZONES[zi],[tp,tc]=zi?CNT_Z[zi].muri[k%3]:[['conci'],['mattoni',0x7a4636],['intonaco',0xb09a7c]][k],[c,g]=cv(512,512);
  const pietre=(x0,y0,x1,y1,h,w0,w1,base,lo,hi,r)=>{for(let y=y0,q=0;y<y1-2;y+=h,q++){let x=x0-(q%2?rand(w0*.3,w0*.6):0);while(x<x1-2){let w=rand(w0,w1);if(x1-(x+w)<w0*.6)w=x1-x;g.fillStyle=shade(base,rand(lo,hi));rrect(g,x+2,y+2,w-4,h-4,r);g.fillStyle='rgba(255,255,255,.06)';g.fillRect(x+7,y+3,w-14,3);g.fillStyle='rgba(0,0,0,.18)';g.fillRect(x+7,y+h-7,w-14,4);
    if(Math.random()<.16){g.strokeStyle='rgba(0,0,0,.28)';g.lineWidth=2;g.beginPath();let a=x+rand(8,w-8),b=y+4;g.moveTo(a,b);for(let i=0;i<3;i++)g.lineTo(a+=rand(-9,9),b+=h/4);g.stroke();}x+=w;}}};
  g.fillStyle=z.mortar;g.fillRect(0,0,512,512);
  if(CNT_FACCE[tp])CNT_FACCE[tp](g,z,tc,pietre);else if(tp==='conci')pietre(0,0,512,512,64,82,136,z.wall,.80,1.16,7);
  else{const cotto=new THREE.Color(z.wall).lerp(new THREE.Color(tp==='mattoni'?tc:0x7a4636),tp==='mattoni'?.52:.44).getHex();pietre(0,0,512,512,25.6,46,58,cotto,.74,1.14,3);
    if(tp==='intonaco'){const in_=new THREE.Color(z.wall).lerp(new THREE.Color(tc),.36).getHex(),m=cv(512,512),h=m[1];h.fillStyle=shade(in_,.92);h.fillRect(0,0,512,512);
      for(let i=0;i<70;i++){h.fillStyle=`rgba(${Math.random()<.5?'255,235,200':'20,14,20'},${rand(.02,.06)})`;h.beginPath();h.ellipse(rand(0,512),rand(0,512),rand(20,80),rand(10,40),rand(0,3),0,TAU);h.fill();}
      h.globalCompositeOperation='destination-out';for(const [x,y,r] of [[92,120,70],[150,170,44],[384,60,54],[330,330,82],[404,372,56],[60,430,62],[232,470,40]]){for(const ox of [0,512,-512])for(const oy of [0,512,-512]){h.beginPath();for(let i=0;i<=15;i++){const a=i/15*TAU,q=r*(.78+.22*Math.sin(a*3+x)+.12*Math.sin(a*7+y));h.lineTo(x+ox+Math.cos(a)*q*1.25,y+oy+Math.sin(a)*q*.8);}h.fill();}}
      g.save();g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=7;g.shadowOffsetY=4;g.drawImage(m[0],0,0);g.restore();}}
  for(let i=0;i<7;i++){const x=rand(0,490),L=rand(120,360),gr=g.createLinearGradient(0,0,0,L);gr.addColorStop(0,'rgba(0,0,0,.22)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x,0,rand(6,20),L);}
  grime(g,512,512,1800,.15);return tex(c,.12,.125);});}
/* ---------- il numero ---------- */
// ogni cifra è una linea spezzata in un riquadro largo 2 e alto 3,6: sopra ci si mettono botti, bottiglie, salsicce…
const CNT_CIFRE=[[[.1,.5,.1,3.1,.6,3.6,1.4,3.6,1.9,3.1,1.9,.5,1.4,0,.6,0,.1,.5]],[[.35,2.85,1.1,3.6,1.1,0],[.35,0,1.85,0]],[[.05,3.0,.55,3.6,1.45,3.6,1.9,3.1,1.9,2.4,.05,0,1.95,0]],[[.05,3.6,1.9,3.6,.95,2.15,1.6,1.95,1.95,1.45,1.95,.5,1.45,0,.5,0,.0,.45]],[[1.5,0,1.5,3.6,0,1.15,2.05,1.15]],[[1.85,3.6,.2,3.6,.1,2.1,1.3,2.2,1.9,1.65,1.9,.55,1.4,0,.05,0]],[[1.7,3.6,.75,3.05,.1,1.8,.1,.5,.6,0,1.4,0,1.9,.5,1.9,1.4,1.4,1.95,.25,1.8]],[[.05,3.6,1.95,3.6,.75,0]],[[1,1.95,.25,2.35,.25,3.2,.7,3.6,1.3,3.6,1.75,3.2,1.75,2.35,1,1.95,1.9,1.45,1.9,.45,1.4,0,.6,0,.1,.45,.1,1.45,1,1.95]],[[.3,0,1.25,.55,1.9,1.8,1.9,3.1,1.4,3.6,.6,3.6,.1,3.1,.1,2.2,.6,1.65,1.75,1.8]]];
function cntLinee(t){const L=[],W=t.length*2.5-.5,K=Math.min(1,4.7/W);[...t].forEach((c,i)=>{for(const q of CNT_CIFRE[+c]||[]){const p=[];for(let k=0;k<q.length;k+=2)p.push([(q[k]+i*2.5-W/2)*K,(q[k+1]-1.8)*K]);L.push(p);}});return L;}
// punti a passo costante lungo le linee (con l'angolo), senza sovrapporre dove una linea torna su se stessa
function cntPunti(t,passo){const R=[];for(const p of cntLinee(t)){let tot=0;const S=[];for(let i=1;i<p.length;i++){const l=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);S.push(l);tot+=l;}
  const n=Math.max(1,Math.round(tot/passo)),d=tot/n;for(let k=0;k<=n;k++){let u=k*d,i=0;while(i<S.length-1&&u>S[i]){u-=S[i];i++;}const v=Math.min(1,u/S[i]),x=lerp(p[i][0],p[i+1][0],v),y=lerp(p[i][1],p[i+1][1],v);if(R.some(r=>Math.hypot(r[0]-x,r[1]-y)<passo*.72))continue;R.push([x,y,Math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0])]);}}return R;}
const cntQ=(i,k)=>((Math.sin(i*127.1+k*311.7)*43758.5453)%1+1)%1;   // piccolo caso fisso: non consuma quello del gioco
// tante copie dello stesso pezzo: un disegno solo (più il contorno). L: {p,r,k,c indice del colore}
const cntO=new THREE.Object3D();
function cntCopie(g,nome,L,col,ombra){const metti=()=>{const D=avPezzo(nome);if(!D||g.userData.via)return;(col||[null]).forEach((c,ci)=>{const Q=L.filter(q=>(q.c||0)===ci);if(!Q.length)return;const ge=avGeo(D,arrP(nome,c),'a'+(c?JSON.stringify(c):'')),m=new THREE.InstancedMesh(ge,avMat(),Q.length),h=new THREE.InstancedMesh(D.hg,OUT,Q.length);
    Q.forEach((q,i)=>{cntO.position.set(...q.p);cntO.rotation.set(...(q.r||[0,0,0]));typeof q.k==='number'?cntO.scale.setScalar(q.k):cntO.scale.set(...(q.k||[1,1,1]));cntO.updateMatrix();m.setMatrixAt(i,cntO.matrix);h.setMatrixAt(i,cntO.matrix);});
    for(const o of [m,h]){o.frustumCulled=false;o.userData.skipOl=true;g.add(o);}m.castShadow=ombra!==false;m.receiveShadow=true;m.userData.vera=1;});};
  if(AV.dati.has(nome))metti();else cvCarica(nome.split('.')[0]).then(metti);return g;}
const cntIntero=n=>n.includes('.')?n:CNT.Z.f+'.'+n,cntTinte=n=>CNT.Z.col&&CNT.Z.col[n]||null;
// strade dritte da un angolo all'altro delle cifre, divise in pezzi lunghi circa l: [x,y,giro,lunghezza]
function cntTratti(t,l){const R=[];for(const p of cntLinee(t))for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i],d=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.round(d/l));for(let k=0;k<n;k++)R.push([lerp(a[0],b[0],(k+.5)/n),lerp(a[1],b[1],(k+.5)/n),Math.atan2(b[1]-a[1],b[0]-a[0]),d/n]);}return R;}
const CNT_NUM={
  // d: un pezzo ogni tanto, dritto (g girato a caso, q appena storto)
  d(g,t,[n,passo,k,giro]){const C=cntTinte(n);cntCopie(g,cntIntero(n),cntPunti(t,+passo).map(([x,y],i)=>({p:[x,y,.01*(i%2)],k:+k*(.96+cntQ(i,6)*.08),r:[0,0,giro==='g'?cntQ(i,1)*6.28:(cntQ(i,1)-.5)*(giro==='q'?1:.28)],c:C?i%C.length:0})),C);if(n==='cantine.n_bottiglia')cntCornice(g,t);},
  // s: pezzi lunghi messi in fila lungo la cifra
  s(g,t,[n,l,kx,ky]){const C=cntTinte(n);cntCopie(g,cntIntero(n),cntTratti(t,+l).map(([x,y,a,d],i)=>({p:[x,y,.03*(i%2)],k:[d/+l*+kx,+ky,+ky],r:[0,0,(a>1.75||a<-1.4?a+Math.PI:a)+(cntQ(i,2)-.5)*.10],c:C?i%C.length:0})),C);},
  assi(g,t){cntCopie(g,'cantine.n_asse',cntTratti(t,9).map(([x,y,a,d],i)=>({p:[x,y,(i%3)*.05],k:[d+.26,1.15,1],r:[0,0,a+(cntQ(i,4)-.5)*.10]})));},
  ossa(g,t){cntCopie(g,'cantine.n_osso',cntTratti(t,.95).map(([x,y,a,d],i)=>({p:[x,y,0],k:[d/.98,1.25,1.1],r:[0,0,a+(cntQ(i,3)-.5)*.12]})));const v=[];for(const p of cntLinee(t))for(const q of p)if(!v.some(r=>Math.hypot(r[0]-q[0],r[1]-q[1])<.8))v.push(q);cntCopie(g,'cantine.n_teschio',v.map((q,i)=>({p:[q[0],q[1],.12],k:.95,r:[0,(cntQ(i,8)-.5)*.7,(cntQ(i,9)-.5)*.5]})));},
  stelle(g,t){cntCopie(g,'z_osserva.n_filo',cntTratti(t,9).map(([x,y,a,d])=>({p:[x,y,0],k:[d,1.5,1],r:[0,0,a]})),null,false);const v=[];for(const p of cntLinee(t))for(const q of p)if(!v.some(r=>Math.hypot(r[0]-q[0],r[1]-q[1])<.4))v.push(q);cntCopie(g,'z_osserva.n_stella',v.map((q,i)=>({p:[q[0],q[1],.05],k:.95+cntQ(i,3)*.45,r:[0,0,(cntQ(i,4)-.5)*.6]})),null,false);avvAlone(g,2.6,0xffe0a0,0,0,.3,.06);},
  candele(g,t){const Q=cntPunti(t,.44),n=Q.length,vi=CNT.Z.viola,kk=i=>.85+cntQ(i,5)*.3;cntCopie(g,'cantine.n_candela',Q.map(([x,y],i)=>({p:[x*1.06,y-.12,0],k:[1.45,kk(i),1.45]})));
    for(const [c,k,z] of [[vi?0xb46aff:0xffc04a,.125,.25],[vi?0xf0dcff:0xfff4cc,.065,.36]]){const m=new THREE.InstancedMesh(new THREE.SphereGeometry(k,8,6),new THREE.MeshBasicMaterial({color:c}),n);Q.forEach(([x,y],i)=>{cntO.position.set(x*1.06,y-.12+kk(i)*.12+.18,z);cntO.rotation.set(0,0,0);cntO.scale.set(1,1.75,1);cntO.updateMatrix();m.setMatrixAt(i,cntO.matrix);});m.frustumCulled=false;m.userData.skipOl=true;g.add(m);}avvAlone(g,3.4,vi?0x9a5aff:0xff9a3c,0,0,.3,.16);}};
// cornice di assi col fondo scuro (scaffale delle bottiglie)
function cntCornice(g,t){const w=t.length*2.5+.5,h=4.5;arr(g,'cantine.n_asse',{p:[0,0,-.06],k:[w*1.02,h/.31,.3],col:{cuoio2:0x1c1420,cuoio:0x1c1420,acciaio2:0x1c1420}});const L=[];for(const s of [-1,1])L.push({p:[s*w/2,0,0],k:[h+.2,.9,3],r:[0,0,Math.PI/2]},{p:[0,s*h/2,0],k:[w+.35,.9,3.2]});cntCopie(g,'cantine.n_asse',L);}
// lo stile del piano: ['d','n_scudo','.62','.72'] · ['c','calce','r,g,b'] · ['assi']
const cntStile=f=>{const q=(CNT_Z[zoneIndex(f)].num[(f-1)%10]||'assi').split(' ');return q[0]==='calce'?['c','calce','208,200,180']:q;};
// i numeri dipinti: calce, vino, gesso, neve, lava, inchiostro su pergamena, ricamo sullo stendardo, incisione nella pietra
function cntDipingi(f){const [,st,arg]=cntStile(f);if(!CNT.cv){const [c,g]=cv(640,512);CNT.cv=c;CNT.tx=new THREE.CanvasTexture(c);CNT.tx.anisotropy=4;CNT.tx.userData.keep=true;const m=mat(0xffffff,{roughness:.95,map:CNT.tx,alphaTest:.42,emissive:0xffffff,emissiveMap:CNT.tx,emissiveIntensity:0}),ge=new THREE.PlaneGeometry(6.25,5);m.userData.keep=ge.userData.keep=true;CNT.pl=new THREE.Mesh(ge,m);CNT.pl.receiveShadow=true;CNT.pl.userData.skipOl=true;}
  CNT.pl.material.emissiveIntensity=st==='lava'?.85:st==='neve'||st==='gesso'?.12:0;
  const g=CNT.cv.getContext('2d'),t=String(f);withSeed(4001+f,()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetX=g.shadowOffsetY=0;g.clearRect(0,0,640,512);g.textAlign='center';g.textBaseline='middle';g.lineCap=g.lineJoin='round';
    const larga=t.length>1,lin=(k,dy)=>cntLinee(t).map(p=>p.map(([x,y])=>[320+x*102*k,256+(dy||0)-y*102*k])),L=lin(1),
      segui=(P_,o)=>{g.beginPath();P_.forEach(([x,y],i)=>{const a=x+(o||0),b=y+(o||0);i?g.lineTo(a,b):g.moveTo(a,b);});g.stroke();},
      setole=(LL,col,largh,n,a0,a1)=>{for(const p of LL)for(let s=0;s<n;s++){const o=(s/(n-1)-.5)*largh,q=rand(-6,6);g.strokeStyle=`rgba(${col},${rand(a0,a1)})`;g.lineWidth=rand(3,7);g.beginPath();p.forEach(([x,y],i)=>{const a=x+o*.72+rand(-2,2)+(i?0:q),b=y+o*.72+rand(-2,2)+(i?0:q);i?g.lineTo(a,b):g.moveTo(a,b);});g.stroke();}},
      macchie=(w,h,n,a)=>{for(let i=0;i<n;i++){g.fillStyle=`rgba(${Math.random()<.5?'0,0,0':'255,255,255'},${rand(.02,a)})`;g.beginPath();g.ellipse(rand(320-w/2+20,320+w/2-20),rand(40,470),rand(14,60),rand(8,26),rand(0,3),0,TAU);g.fill();}};
    if(st==='inciso'){// lastra di pietra con la cifra scavata
      const c=arg||'#949cb2',w=larga?560:340,x0=320-w/2;g.fillStyle=shade(c,.62);rrect(g,x0,14,w,484,16);g.fillStyle=c;rrect(g,x0+8,18,w-16,470,12);macchie(w,470,larga?40:26,.06);
      g.strokeStyle=shade(c,.30);g.lineWidth=5;g.strokeRect(x0+28,38,w-56,430);g.font=(larga?272:330)+'px Bungee, Impact, sans-serif';for(const [x,y,q] of [[5,7,shade(c,1.7)],[-5,-6,shade(c,.02)],[0,0,shade(c,.07)]]){g.fillStyle=q;g.fillText(t,320+x,272+y,w-90);}
      const cx=x0+w-20;g.strokeStyle=shade(c,.12);g.lineWidth=4;g.beginPath();g.moveTo(cx,60);for(const [x,y] of [[-30,96],[-22,130],[-56,168],[-50,196]])g.lineTo(cx+x,y);g.stroke();if(CNT.Z===CNT_Z[0]){g.fillStyle='rgba(86,120,62,.75)';for(let i=0;i<26;i++){g.beginPath();g.ellipse(rand(160,300),rand(446,490),rand(6,22),rand(4,9),0,0,TAU);g.fill();}}}
    else if(st==='pergamena'){g.fillStyle='#c9ad74';g.beginPath();g.moveTo(74,48);for(let i=0;i<=12;i++)g.lineTo(74+i*41,48+rand(-4,4));for(let i=0;i<=10;i++)g.lineTo(566+rand(-9,5),60+i*40);for(let i=12;i>=0;i--)g.lineTo(74+i*41,464+rand(-6,6));for(let i=10;i>=0;i--)g.lineTo(74+rand(-5,9),60+i*40);g.fill();macchie(470,400,34,.05);g.strokeStyle='rgba(110,70,30,.55)';g.lineWidth=3;g.strokeRect(100,76,440,362);
      g.fillStyle='#6a4326';rrect(g,48,30,544,30,12);rrect(g,48,452,544,30,12);g.fillStyle='#d9a848';for(const x of [40,582])for(const y of [26,448])rrect(g,x,y,20,38,7);const Q=lin(.80,0);for(const p of Q){g.strokeStyle=`rgb(${arg})`;g.lineWidth=30;segui(p);g.lineWidth=12;segui(p,9);}g.fillStyle=`rgb(${arg})`;for(const [x,y,r] of [[138,398,11],[158,410,5],[500,112,7]]){g.beginPath();g.arc(x,y,r,0,TAU);g.fill();}g.fillStyle='#a8343a';g.beginPath();g.arc(498,404,24,0,TAU);g.fill();g.fillStyle='#7e2228';g.font='28px Bungee, Impact';g.fillText('T',498,406);}
    else if(st==='gesso'){g.fillStyle='#6a4326';rrect(g,40,14,560,484,10);g.fillStyle='#22382f';if(CNT.Z===CNT_Z[7])g.fillStyle='#20264e';g.fillRect(60,34,520,444);for(let i=0;i<14;i++){g.fillStyle=`rgba(${arg},${rand(.02,.06)})`;g.beginPath();g.ellipse(rand(90,550),rand(60,450),rand(30,90),rand(10,30),rand(-.4,.4),0,TAU);g.fill();}
      setole(lin(.84,-6),arg,34,18,.35,.9);g.strokeStyle=`rgba(${arg},.75)`;g.fillStyle=`rgba(${arg},.8)`;g.lineWidth=3;g.font='22px "Chakra Petch", sans-serif';g.fillText('piano',104,62);g.fillText(CNT.Z===CNT_Z[7]?'E = mc²':'2 + 2 = 5',508,456);segui([[92,452],[200,452]]);g.beginPath();g.arc(112,424,15,0,TAU);g.stroke();for(const x of [107,117]){g.beginPath();g.arc(x,420,2,0,TAU);g.fill();}g.beginPath();g.arc(112,425,7,.3,2.8);g.stroke();}
    else if(st==='ricamo'){const c=arg;g.fillStyle='#6a4326';rrect(g,56,8,528,22,10);g.fillStyle='#e8b040';for(const x of [44,572]){g.beginPath();g.arc(x+12,19,16,0,TAU);g.fill();}
      g.fillStyle=c;g.beginPath();g.moveTo(84,26);g.lineTo(556,26);g.lineTo(556,420);g.lineTo(438,498);g.lineTo(320,430);g.lineTo(202,498);g.lineTo(84,420);g.fill();for(let i=0;i<8;i++){g.fillStyle=i%2?'rgba(0,0,0,.12)':'rgba(255,255,255,.04)';g.fillRect(84+i*59,26,59,392);}g.strokeStyle='#e8b040';g.lineWidth=9;g.beginPath();g.moveTo(98,34);g.lineTo(98,414);g.lineTo(202,480);g.lineTo(320,412);g.lineTo(438,480);g.lineTo(542,414);g.lineTo(542,34);g.stroke();
      const Q=lin(.76,-34);for(const p of Q){g.strokeStyle='rgba(0,0,0,.45)';g.lineWidth=50;segui(p,5);g.strokeStyle='#b8862c';g.lineWidth=46;segui(p);g.strokeStyle='#f2cc6a';g.lineWidth=36;segui(p);g.strokeStyle='#c8963a';g.lineWidth=3;g.setLineDash([9,9]);segui(p);g.setLineDash([]);}}
    else if(st==='lava'){for(const [w,q,j] of [[62,'#1a0a06',9],[46,'#7a2410',7],[32,'#e05a1a',5],[15,'#ffc25a',3]])for(const p of L){g.strokeStyle=q;g.lineWidth=w;g.beginPath();p.forEach(([x,y],i)=>{if(!i)return g.moveTo(x,y);const [a,b]=p[i-1],n=Math.max(1,Math.round(Math.hypot(x-a,y-b)/34));for(let k=1;k<=n;k++)g.lineTo(lerp(a,x,k/n)+(k<n?(cntQ(i*9+k,f)-.5)*j*3.2:0),lerp(b,y,k/n)+(k<n?(cntQ(i*9+k,f+3)-.5)*j*3.2:0));});g.stroke();}
      for(let i=0;i<13;i++){const p=L[i%L.length],k=Math.floor(rand(0,p.length));let [x,y]=p[k];const a=rand(0,TAU),P_=[[x,y]];for(let j=0;j<4;j++){x+=Math.cos(a)*rand(12,26)+rand(-10,10);y+=Math.sin(a)*rand(12,26)+rand(-10,10);P_.push([x,y]);}g.strokeStyle='#7a2410';g.lineWidth=9;segui(P_);g.strokeStyle='#ff9a3a';g.lineWidth=4;segui(P_);}}
    else if(st==='neve'){for(const [n,rr,q] of [[1,1.25,'#9ab8d8'],[1,1,`rgb(${arg})`]])for(const p of L)for(let i=1;i<p.length;i++){const [a,b]=p[i-1],[x,y]=p[i],m=Math.ceil(Math.hypot(x-a,y-b)/13);for(let k=0;k<=m;k++){const r=(24+cntQ(i*31+k,f)*11)*rr;g.fillStyle=q;g.beginPath();g.arc(lerp(a,x,k/m)+(cntQ(k,i)-.5)*9,lerp(b,y,k/m)+(cntQ(i,k)-.5)*9+(rr>1?5:0),r,0,TAU);g.fill();}}
      for(let i=0;i<46;i++){g.fillStyle=`rgba(${arg},${rand(.6,1)})`;g.beginPath();g.arc(rand(40,600),rand(20,496),rand(2,5),0,TAU);g.fill();}}
    else{const vino=st==='vino',col=arg;
      // pennellate: tante setole affiancate lungo la cifra
      setole(L,col,vino?58:62,vino?16:26,.35,.85);
      // colature
      for(const p of L)for(let i=0;i<(vino?13:9);i++){const k=Math.floor(rand(1,p.length)),u=Math.random(),x=lerp(p[k-1][0],p[k][0],u)+rand(-14,14),y=lerp(p[k-1][1],p[k][1],u),l=rand(40,vino?170:120),w=rand(3,7);const gr=g.createLinearGradient(0,y,0,y+l);gr.addColorStop(0,`rgba(${col},.85)`);gr.addColorStop(1,`rgba(${col},.55)`);g.fillStyle=gr;rrect(g,x-w/2,y,w,l,w/2);g.beginPath();g.arc(x,y+l,w*.85,0,TAU);g.fill();}
      for(let i=0;i<(vino?60:34);i++){const p=L[0][Math.floor(rand(0,L[0].length))],a=rand(0,TAU),r=rand(30,vino?180:120);g.fillStyle=`rgba(${col},${rand(.4,.9)})`;g.beginPath();g.arc(p[0]+Math.cos(a)*r,p[1]+Math.sin(a)*r*.8,rand(1.5,vino?9:5),0,TAU);g.fill();}
      if(vino){g.strokeStyle=`rgba(${col},.5)`;g.lineWidth=7;for(const [x,y,r] of [[120,410,38],[532,120,34]]){g.beginPath();g.arc(x,y,r,.4,5.9);g.stroke();}}}
    CNT.fatto=f;});CNT.tx.needsUpdate=true;}
CNT.PIATTI=new Set(['arcata','finestra','nicchia','cella','grata','ceppi','mensola','trave','legnaia','cantinetta','formaggi','loculi','scaffalone','scaffale','pergamene','mappa','scudi','rampicante','vetrata','orologione','mappastelle','tela','fregio','cascata']);const cntSenzaOmbra=g=>g.traverse(o=>{o.castShadow=false;});
const _dfCn=drawFloorNumber;drawFloorNumber=function(f){if(!CNT.vale(f))return _dfCn.apply(this,arguments);numCanvas.getContext('2d').clearRect(0,0,512,256);numTex.needsUpdate=true;CNT.Z=CNT_Z[zoneIndex(f)];if(cntStile(f)[0]==='c')cntDipingi(f);};
/* ---------- cosa c'è in ogni stanza: [pezzo, x, …] nel verso di chi guarda ---------- */
// m muro · t a terra contro il muro · c a terra, col centro nel mezzo · s dal soffitto · b barile vero
const CNT_STANZE=[null,
  {m:0,l:'t bottegigante -23.2|t bottegigante -13.2 .94|c scaletta -10.4|t cantinetta -5.6|c tavolaccio -1.6|t bottegigante 7.2 .9|t bottegigante 15.4|m grata 22.9|c cassetta 1.6',b:[-19.4,-16.6,11.9,18.6],s:'lampada -20.6|lampada 5.2|lampada 17.6'},
  {m:2,l:'t formaggi -26|c farina -21.4|m trave -13.2 5.0|t formaggi -14.8|c tavolaccio -11.2|m mensola -5.6 3.2|c cassetta -5.4|c farina .6|m mensola 7.2 3.5|t cantinetta 7.2|m trave 15.6 4.6|c tino 13.2|t formaggi 17.2|m grata 23',b:[-23.8,-2.6,4.9],s:'lampada -9.4|lampada 9.2|lampada 19'},
  {m:1,l:'c torchio -24|c tino -21|c cassetta -15.6|m nicchia -12.4|c alambicco -5.2|c tino .4|c torchio 7.2|c cassetta 13|t cantinetta 16.6|m grata 23',b:[-26.8,-9.9,-2.4,18.9],s:'trave -24.4 4.1|lampada -14.6|lampada 11.9|lampada 22.4'},
  {m:0,l:'t cantinetta -26|t cantinetta -22.8|c scaletta -20.8|t cantinetta -15.6|m nicchia -12|c tavolaccio -5|t cantinetta .9|t bottegigante 7.2 .9|m nicchia 13.6|t cantinetta 17|c cassetta 22.8',b:[-12,13.6,-2.6],s:'lampada -24.4|lampada -8.9|lampada 9.6|lampada 18.8'},
  {m:0,l:'m cella -23.4|m ceppi -15.6|m cella -12 .9|c palla -5.6|m ceppi 1.2|m cella 7.2 .86|c palla 13.4|m ceppi 17|m grata 23.2',b:[-19.6,4.6],s:'gabbia -20 1.25|gabbia 13 1.15|lampada 18.8'},
  {m:1,l:'t legnaia -26|t legnaia -22.6|c ceppo -15.4|t carbone -12|c carriola -5.4|t legnaia .6|t carbone 7.2|c scaletta 5.2|t legnaia 14|c ceppo 17.6|m grata 23',b:[-19.6,-9.9,11.9],s:'lampada -17|lampada 5.6|lampada 21.6'},
  {m:2,l:'c alambicco -25.6|c torchio -22|t bottegigante -13.2 .94|c scaletta -10.3|c tavolaccio -5.4|c alambicco .8|c tino 7.2|t cantinetta 13.2|c alambicco 17|c cassetta 23',b:[-19.5,-16.5,4.8,9.4],s:'lampada -15.8|lampada 1.2|lampada 12'},
  {m:0,l:'m nicchia -26|t cantinetta -22.4|m nicchia -15.6|m nicchia -12|c tavolaccio -5.4|m ceppi 1.2|m nicchia 7.2|t formaggi 13.2|c farina 17|m grata 23',b:[-26,-15.4,7.2],s:'gabbia -19.6 1.1|lampada 4.9|gabbia 18.8 1.1'},
  {m:1,l:'t carbone -25.4|c carriola -21.6|t legnaia -15.4|c ceppo -11.8|t legnaia -5.4|c carriola .4|t legnaia 7.2|t carbone 13.6|t legnaia 17.4|c ceppo 23',b:[-18.6,-2.4,10.9],s:'trave -13.4 4.2|lampada -21|lampada 6.2|lampada 20.8'},
  {m:0,l:'m cella -23.4|t bottegigante -13.2 .94|m ceppi -5.8|m ceppi .6|m cella 7.2 .86|c palla -9.8|m cella 15.6',b:[-18.9,11.6],s:'gabbia -18.8 1.3|gabbia 4 1.2|gabbia 21.4 1.1'}];
// le altre zone: arredi messi in fila fra una lesena e l'altra. Ogni piano pesca cinque arredi diversi dal precedente; il caso ha un seme suo
const CNT_VANI=[[-28.3,-18.7],[-17.3,-8.9],[-7.4,2.9],[4.3,10.1],[11.4,19.7],[21.1,24.7]];
function cntPiano(f){const zi=zoneIndex(f),Z=CNT_Z[zi],q=(f-1)%10,boss=isBossFloor(f);return withSeed(6007+zi*131,()=>{
  const A_=Z.a.slice();for(let i=A_.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[A_[i],A_[j]]=[A_[j],A_[i]];}
  const n=A_.length,rosa=[];for(let i=0;i<Math.min(boss?4:5,n);i++)rosa.push(A_[(q*3+i)%n]);let R=Math.random;for(let i=0;i<q*7;i++)R();
  const S={m:[0,1,2,1,0,2,1,2,0,0][q],l:[],b:[],s:[],w:[]},conta=new Map();let k=Math.floor(R()*rosa.length),prima=null;
  for(const [a,b] of CNT_VANI){const V=[];let x=0;for(let g=0;g<12;g++){const o=rosa[(k+g)%rosa.length],c=conta.get(o)||0;if(o===prima||c>1+(g>rosa.length?1:0)||x+o[1]>b-a||V.length>3||(boss&&V.length>1))continue;V.push(o);x+=o[1]+.35;prima=o;conta.set(o,c+1);}
    k++;const gioco=(b-a-V.reduce((t,o)=>t+o[1],0))/(V.length+1);x=a;for(const o of V){x+=gioco;S.l.push([o[0],x+o[1]/2,o[2],o[3]||1]);if(gioco>1.1&&S.b.length<4&&R()<.75)S.b.push(x-gioco/2);x+=o[1];}}
  // appesi al muro negli spazi senza finestre
  if(Z.m.length){const P_=[[-21.6,6.7],[17.9,6.7],[22.7,6.4]];P_.forEach(([x,y],i)=>{if(R()<.8){const o=Z.m[(q+i)%Z.m.length];S.w.push([o[0],x,y,o[1]*(x>22?.72:1)]);}});}
  const H=[-22.6,-14.6,6.1,12.4,18.6];for(let i=0;i<(boss?2:3);i++){const j=Math.floor(R()*H.length),x=H.splice(j,1)[0];S.s.push([Z.s[(q+i)%Z.s.length],x]);}
  return S;});}
// le stanze scritte a mano delle Cantine, nella stessa forma
function cntCantina(f){const Q=CNT_STANZE[f],S={m:Q.m,l:[],b:Q.b,s:[],w:[]};for(const q of Q.l.split('|')){const [d,n,x,k]=q.split(' ');if(n==='trave'||n==='mensola')S.w.push(['cantine.'+n,+x,+k,1]);else S.l.push(['cantine.'+n,+x,d,+k||1]);}
  for(const q of Q.s.split('|')){const [n,x,k]=q.split(' ');if(n==='trave')S.w.push(['cantine.trave',+x,+k,1]);else S.s.push(['cantine.'+n,+x,+k||1.1]);}return S;}
function cntStanza(f){const L=levelGroup,zi=zoneIndex(f),Z=CNT_Z[zi],boss=isBossFloor(f),z=ZONES[zi];CNT.Z=Z;const S=zi?cntPiano(f):cntCantina(f);if(CNT.festa)CNT.festa(S,f);cvCarica(Z.f);if((f-1)%10>5&&CNT_Z[zi+1])cvCarica(CNT_Z[zi+1].f);
  const A=(n,x,y,zz,k,r)=>{n=n.includes('.')?n:Z.f+'.'+n;return arr(L,n,{p:[t2X(x),y,zz],k:k||1,r:r?[0,r,0]:null,poi:CNT.PIATTI.has(n.split('.')[1])?cntSenzaOmbra:null});};
  wallMat.map=cntMuro(zi*3+S.m);wallMat.needsUpdate=true;
  // ossatura: lesene sotto le fiaccole, arcate da una all'altra, finestre e fregi (copie: pochi disegni)
  const O=new THREE.Group();O.position.x=t2X(0);O.userData.fisso=true;L.add(O);const pie=Z.pie?[{pelo:Z.pie[0],capelli:Z.pie[1]}]:[null],V=CNT.LES;
  cntCopie(O,'cantine.pilastro',V.map(x=>({p:[x,0,-3.42],k:[1,1,.8]})),pie);cntCopie(O,'cantine.arcata',V.slice(1).map((b,i)=>({p:[(V[i]+b)/2,7.25,-3.36],k:[(b-V[i])/9.7,1,.8]})),pie,false);cntCopie(O,'cantine.finestra',WIN_X.map(x=>({p:[x,7,-3.22]})),pie,false);
  if(Z.fr)cntCopie(O,Z.f+'.fregio',V.slice(1).map(x=>({p:[x,Z.fr[0],-3.14],k:Z.fr[1]})),null,false);
  if(CNT.addobba)CNT.addobba(f,O);
  if(Z.ang)for(const x of [-17.3,4.1,11.4])A(Z.ang,x,CEIL-.1,-3.1);
  const rr=()=>rand(-.10,.10);
  for(const [n,x,d,k] of S.l){const p=n.split('.').pop();if(d==='m')A(n,x,0,-3.17,k);else if(d==='t')A(n,x+rr(),0,p==='carbone'?-2.95:-3.12,k);else A(n,x+rr(),0,p==='scaletta'?-3.12:p==='tavolaccio'?-2.1:-2.25,k,rr());
    const al=Z.alone&&Z.alone[p];if(al)avvAlone(L,al[2],al[0],t2X(x),al[1],-1.9,.13);}
  for(const [n,x,y,k] of S.w)A(n,x,y,-3.14,k);
  // dal soffitto: dondolano appena
  S.s.forEach(([n,x,k],i)=>{const g=new THREE.Group(),p=n.split('.').pop(),gb=p==='gabbia',kk=k||1.1;g.position.set(t2X(x),CEIL-.2+(p==='stalattiti'?.25:0),gb?-2.2:-1.8);L.add(g);arr(g,n.includes('.')?n:Z.f+'.'+n,{p:[0,gb?-2.4*kk:0,0],k:kk});if(p!=='stalattiti')G.props.push({o:g,swing:.03+i*.012});});
  const wood=toon(zi===6?0x6a7a8a:0x7a5a3a),metal=toon(0x8a8f99);for(const x of S.b)addBarrel(t2X(x+rand(-.25,.25)),-1.75,wood,metal);
  if(zi<5&&zi!==3){for(const x of [-7,2.4,12.2,-17])if(Math.random()<.6)A('cantina.candeliere',x,0,-2.5);A('cantina.topo',rand(-20,18),0,-1.75,1,rand(-1,1));}
  if(Z.tappeto){const c=mesh(new THREE.PlaneGeometry(54,1.7),toon(0x64121f),t2X(-2.5),.012,-1.35,L,true);c.rotation.x=-Math.PI/2;for(const s of [-1,1]){const o=mesh(new THREE.PlaneGeometry(54,.12),toon(0xe0a83c),t2X(-2.5),.016,-1.35+s*.74,L,true);o.rotation.x=-Math.PI/2;}}
  if(Z.nuvole)for(const [x,y,v] of [[-20,11.2,.22],[9,11.6,.30],[17,10.9,.17]]){const g=A('nuvola',x,y,-2.7,.8);g.userData.fisso=true;G.props.push({o:g,drift:v,x0:g.position.x});}
  roomLight.color.setHex(zi===3?0xf0f4c8:z.light);roomLight.intensity=zi===3?.42:.5;
  if(boss){const dm=(geo,m,x,y,zz,par,ol)=>{const o=mesh(geo,m,x,y,zz,par||L,true);if(ol)outline(o,ol);return o;};buildBossRoom(bossFor(f),dm,{wood,woodD:toon(0x4a3220),metal,bone:toon(0xe8e0cc),gold:toon(0xd9b45a)});}
  // il numero: nel mezzo del muro, dentro l'arcata grande; dai guardiani sta dentro il loro sigillo
  const st=cntStile(f),g=new THREE.Group();g.userData.fisso=true;g.position.set(boss?-3:t2X(CNT.NX),boss?7.2:CNT.NY,boss?-2.98:-3.17);if(boss)g.scale.setScalar(f===5?.80:.76);L.add(g);
  if(st[0]==='c'){if(CNT.fatto!==f)cntDipingi(f);g.add(CNT.pl);}else CNT_NUM[st[0]](g,String(f),st.slice(1));CNT.g=g;G.props.push({o:g},{o:O});}
const _bdCn=buildDecor;buildDecor=function(f){CNT.on=CNT.vale(f);CNT.g=null;if(!CNT.on){const zi=G.zoneBuilt;if(zi>=0&&wallMat.map!==zoneTex(zi).brick){wallMat.map=zoneTex(zi).brick;wallMat.needsUpdate=true;}return _bdCn.apply(this,arguments);}return cntStanza(f);};
const _rvCn=riempiVuoti;riempiVuoti=function(){if(CNT.on)return;return _rvCn.apply(this,arguments);};
// il numero non è un arredo da spostare
const _inCn=ingombri;ingombri=function(){const r=_inCn.apply(this,arguments);return CNT.on?r.filter(i=>!i.o||!i.o.userData.fisso):r;};
// la porta non si apre mai in una lesena; davanti a un muro crepato o a un avvenimento non resta nessun arredo
const _plCn=postoLibero;postoLibero=function(lo,hi,hw,v,altri){return _plCn.call(this,lo,hi,hw,v,CNT.on&&G.scene==='tower'?(altri||[]).concat(CNT.LES.map(x=>({a:x-.6,b:x+.6,p:14}))):altri);};
const _bwCn=buildWallHz;buildWallHz=function(x){if(CNT.on)sgombra(x,1.4);return _bwCn.apply(this,arguments);};
// il lampadario non pende davanti al numero
const _bcCn=buildChandHz;buildChandHz=function(x){if(CNT.on&&Math.abs(x-CNT.NX)<3.4)x=CNT.NX+(x<CNT.NX?-4.1:4.1);return _bcCn.call(this,x);};
const _apCn=avvPosto;avvPosto=function(){const x=_apCn.apply(this,arguments);if(CNT.on)sgombra(x,1.5);return x;};
