
/* =========================================================
   EROI NUOVI (dati). Ogni eroe nuovo ha una "base": un eroe esistente da cui prende
   pose, stile delle armature e animazioni di presentazione. Mosse, aspetto e colori sono suoi.
   ========================================================= */
// finché non sono approvati si vedono solo in prova (indirizzo con #coop-debug o #eroi-nuovi)
const NEW_HEROES_ON=/coop-debug|eroi-nuovi/.test(location.hash);
if(NEW_HEROES_ON)CLASSES.push(
  {id:'ninja',base:'assassino',name:'Ninja',weapon:'pugnali',wname:'Kunai',hp:88,speed:9.8,armor:0,crit:0.15,jumps:1,fx:0xff4a4a,
   colors:{limb:0x1a1a22,trim:0x8a1a1f,accent:0xff4a4a,cape:0x15151c,main:0x22222c},
   ability:{id:'shuriken',name:'Pioggia di shuriken',short:'Shuriken',icon:'star',cd:5,desc:'Lanci tre shuriken che trapassano tutti i nemici sulla loro strada.'},
   ability2:{id:'fumogeno',name:'Bomba fumogena',short:'Fumo',icon:'ghost',cd:9,desc:'Una nube di fumo ti rende intoccabile per un attimo e stordisce i nemici vicini. Per 3 secondi i tuoi colpi sono tutti critici.'},
   ability3:{id:'sostituzione',name:'Tecnica della sostituzione',short:'Sostituzione',icon:'daggers',cd:15,desc:'Lasci al tuo posto un tronco che esplode e attraversi la fila di nemici davanti a te, colpendoli tutti con un critico.'}}
);
/* ---------- eroi della Torre di Ferro (ferro:1): li liberano i suoi guardiani ---------- */
if(FERRO_OK){CLASSES.push(
  {id:'filatrice',base:'assassino',ferro:1,tier:3,name:'La Filatrice',weapon:'frusta',wname:'Frusta d\'acciaio',hp:94,speed:9.1,armor:.04,crit:.12,jumps:1,fx:0xff4a5a,
   colors:{limb:0x2a2036,trim:0xb4bcc8,accent:0xff4a5a,cape:0x1f1828,main:0x3a2648},
   ability:{id:'laccio',name:'Laccio',short:'Laccio',icon:'whip',cd:5,desc:'Schiocchi la frusta lontanissimo, prendi il nemico più distante davanti a te e lo tiri a te stordito. Se è un guardiano, sei tu che voli addosso a lui.'},
   ability2:{id:'ragnatela',name:'Ragnatela di cavi',short:'Ragnatela',icon:'orbit',cd:11,desc:'Tendi una ragnatela di cavi d\'acciaio: per quattro secondi chi ci finisce dentro resta impigliato e si taglia.'},
   ability3:{id:'telaio',name:'Telaio impazzito',short:'Telaio',icon:'spin',cd:18,desc:'Le zampe meccaniche si aprono e tessono da sole: per due secondi afferrano, tagliano e trascinano a te tutti i nemici vicini, poi i cavi scattano insieme.'}});
 CLASSES.push(
  {id:'fuochista',base:'paladino',ferro:1,tier:3,name:'Il Fuochista',weapon:'pala',wname:'Pala rovente',hp:138,speed:8.1,armor:.09,crit:.05,jumps:0,fx:0xff7a2e,
   colors:{limb:0x3a3430,trim:0x454a54,accent:0xff7a2e,cape:0x2a2422,main:0x454a54},
   ability:{id:'palata',name:'Palata di brace',short:'Palata',icon:'pala',cd:6,desc:'Lanci una palata di carbone acceso a ventaglio: brucia chi colpisce e lascia braci dove cade.'},
   ability2:{id:'bocca',name:'Bocca di forno',short:'Bocca',icon:'fire',cd:11,desc:'Pianti la pala nel pavimento: davanti a te si apre una bocca di forno e una fiammata lancia in aria chi ci sta sopra.'},
   ability3:{id:'pressione',name:'Alta pressione',short:'Pressione',icon:'orbit',cd:20,desc:'Per sei secondi la caldaia va al massimo e ogni tuo colpo esplode, ma la stamina cala più in fretta.'}});
 Object.assign(UNLOCK,{filatrice:{t:'cage',n:110},fuochista:{t:'cage',n:120}});}
for(const c of CLASSES)if(c.base&&c.tier==null)c.tier=2;
Object.assign(UNLOCK,{ninja:{t:'floor',n:40}});
