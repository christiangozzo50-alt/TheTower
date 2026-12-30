# The Tower

Gioco online: https://christiangozzo50-alt.github.io/TheTower/

## Come è organizzato

Il file che va online è `index.html`, ma **non va modificato a mano**: è generato unendo i pezzi in `src/`.

```
src/pagina.html          la pagina (HTML)
src/stile.css            lo stile
src/js/00-flames-games.js   la sigla "Flames Games" (uguale per tutti i giochi)
src/js/01-base-salvataggi.js ... 22-carte.js   il codice del gioco, un file per argomento
src/js/43-... 49-...     fluidità, comandi, interfaccia, atmosfera, impatti, suoni, peso dei movimenti
src/js/50-audio-vero.js  suoni registrati e musica a strati (file in audio/)
src/js/51-... 57-...     modelli compatti e livelli di dettaglio, corpi, armi e creature scolpiti (forme in eroi/), andature
src/js/58-... 61-...     armeria, altare, seminterrato, bottega
src/js/62-tutorial.js    il tutorial
src/js/70-oggetti-nuovi.js  elmi, corazze, guanti e armi nuove, Zannadrago ed Eclissi
src/js/53b-anatomia.js   risagoma i corpi scolpiti (petto, vita, polpacci, polsi) quando si aprono
src/js/74-corpo-sciolto.js  movimento continuo: presa delle armi (tabella PORTA), corpo che segue, nemici, peso delle armi pesanti
src/js/75-volo-drago.js  il volo del drago
src/js/99-avvio.js       fa partire il gioco
build.py                 unisce tutto in index.html
```

I file in `src/js/` vengono uniti in ordine di nome dentro un'unica funzione,
quindi vedono tutti le stesse variabili, come prima quando era un file solo.

## Fare una modifica

1. Modifica il file giusto in `src/` (per esempio le carte potenziamento sono in `src/js/22-carte.js` e `src/js/03-dati-gioco.js`).
2. Lancia `python3 build.py --rilascio` (rigenera `index.html` e cambia il numero di versione, così le app installate si aggiornano da sole).
3. Carica `index.html` (e i file cambiati in `src/`) sul repository.

## Filmato introduttivo

Il filmato è in `src/js/26-filmato.js` (stile in fondo a `src/stile.css`). Ha tre regie sullo stesso racconto:
`A` L'assedio, `B` Senza stacchi, `C` Il ricordo. Quella usata dal gioco è il valore salvato `intro-var` (se manca: `A`).

- per provarne una: aggiungi `#intro=B` (o `A`, `C`) all'indirizzo;
- per il menu di anteprima con tutte e tre: aggiungi `#anteprima-intro` all'indirizzo.

## Sigla Flames Games

All'apertura, prima della schermata del titolo, parte la sigla dello studio: `src/js/00-flames-games.js`.
È un file autonomo (non usa niente del gioco): per un altro gioco basta copiarlo e chiamare
`FlamesGames.play().then(() => { /* fai partire il gioco */ })`. Si salta con un tocco o un tasto.

## Modelli

I modelli 3D sono in `eroi/` (`<nome>-4.bin`) e si scaricano solo quando servono. Il numero finale è la versione: deve essere uguale a `EV.ver` in `54-eroi-veri.js` (e se cambia, va alzato anche `torre-fissi-…` in `sw.js`).
Gli script di Blender esportano `<nome>-3.json`; `strumenti/comprimi-modelli.mjs` li trasforma nei `.bin` (stesse forme, un quarto del peso, più i livelli ridotti per quando sono piccoli a schermo):
`npm i meshoptimizer@1.3.0 && node strumenti/comprimi-modelli.mjs <cartella json> eroi [filtro]`

Se un modello già pubblicato cambia, gli si dà un numero nuovo nella tabella `EV_NUOVI` di `54-eroi-veri.js` (es. `cavaliere0-5.bin`): i telefoni tengono i file vecchi per sempre. L'elmo del Cavaliere base (B, barbuta reale) nasce da `modelli/eroi/elmi_cavaliere_dal_vivo.py`, che contiene anche le versioni A e C.

`versione.txt` lo scrive `build.py`: il gioco aperto lo controlla ogni minuto per sapere se c'è un aggiornamento. Va sempre pubblicato insieme a `index.html`.
Gli oggetti nuovi si generano con Blender 5.2 (`pip install bpy==5.2.2`): `modelli/oggetti/cuoci_equip.py`, `cuoci_armi.py`, e `vetrina.py` per il file .blend con tutta la collezione (i percorsi in cima ai programmi vanno adattati).

Altri 35 completi (temi 5-9 di ogni rarità) e 50 armi (modelli 7-11): `modelli/oggetti/equip2.py` con `cuoci_equip2.py <cartella>` (vuole in `MANI` i `guanti0…6` aperti con `apri-modello.mjs`) e `armi2.py <cartella>`, poi `comprimi-modelli.mjs`; `vetrina2.py` fa il file .blend. Nomi, colori e carattere stanno in `70-oggetti-nuovi.js`. I modelli 5 e 6 delle armi restano le esclusive.

Fusione: `fuseN` (quanti oggetti) e `fuseC` (quanti frammenti) in `10-piani-premi.js`. Armi e armature si fondono per tipo e rarità, qualunque sia il modello.

Stanze e santuario: gli arredi si modellano in `modelli/oggetti/ambienti.py` e si cuociono con `cuoci_ambienti.py` (file `eroi/c_sale`, `c_rifugio`, `c_giardino`, `c_taverna`, `c_campo`). Il codice sta in `76-fucina.js`, `77-officina.js`, `78-trofei.js`, `79-santuario.js`. Per aggiungere un'ambientazione basta una voce in `SANT`, la sua funzione in `SA_FA` e il plastico in `SA_PLA`. La musica del santuario nasce da `modelli/musica/santuario.py`.

## Sfondi del piedistallo
Ogni eroe può avere un luogo suo dietro al piedistallo: `src/js/98s-luoghi.js` (cielo, terreno, luci, cose nell'aria) e `modelli/oggetti/luoghi.py` (forme → `eroi/c_l_<eroe>-4.bin`, con `cuoci_ambienti.py <cartella> l_<eroe>`). Chi non ha una voce in `LUO` tiene la sala col rosone.

## Stanze private (armadio)
`src/js/98u-stanze.js` (tabella `STZ`) e `modelli/oggetti/stanze.py` → `eroi/c_s_<eroe>-4.bin`. Il manichino e la rastrelliera mostrano i pezzi migliori posseduti e non indossati (`stzMigliori`).

## Avvenimenti dei piani
Circa un piano ogni quattro succede qualcosa (`src/js/82-avvenimenti.js`): corsa contro il tempo, ladro di tesori, prigioniero, piano buio, piano maledetto, mercante, meteore, giganti, furia, campione.
La scaletta (`avvPiano`) dipende solo da un numero, quindi in co-op è uguale per tutti. Testi e premi: `EVENTS` in `15-nuove-funzioni.js`.
Il prigioniero liberato combatte con te fino al guardiano (`src/js/83-compagno.js`): frasi, scuse e modi di andarsene sono in cima al file. In co-op non capita.
Forme: `modelli/oggetti/ambienti.py eventi` → `eroi/c_eventi-4.bin`.

## Famigli
La carta "Famiglio" porta una creatura diversa per ogni eroe: elenco, colori e nomi in `FAMI`, dentro `src/js/84-famiglio.js` (volo, mira, festa, sonno).
Forme: `modelli/oggetti/famigli.py` → `eroi/c_famigli-4.bin`. Danno e ritmo dei colpi stanno in `famSpara`.

## Seminterrato
Ha due abiti con le stesse postazioni: la cantina del castello in pietra (`src/js/89-cantina.js`, gruppo `cellarMe`, forme `modelli/oggetti/cantina.py` → `eroi/c_cantina-4.bin`) e la fucina di ferro di prima (gruppo `cellarFe`), conservata per la Torre di Ferro.
`cantinaStile('pietra'|'ferro')` li scambia. Quale si vede lo decide `CANT.scegli()`: per la seconda torre basta che risponda `'ferro'`. Anche la stanza delle impostazioni segue lo stile.

## Skin esclusiva: Falena
Skin dell'Assassino riservata ai nomi in `FAL.chi`, in cima a `src/js/90-falena.js` (frasi, punti aura, pose, alone e polvere dei colpi sono lì).
Forma: `modelli/eroi/falena.py` → `eroi/assassino3-4.bin`. I punti aura sono solo per scena.

## Combattimento e premi degli eroi

- `src/js/97-equilibrio.js`: avviso prima dei colpi (`altFra` calcola tra quanti secondi arriva), schivata perfetta (`PD_W`, finestra in secondi), barra dell'equilibrio (`eqTipo`) e colpi vari (`VAR_K`). L'interruttore è `SETTINGS.avviso`.
- `src/js/98-percorso-eroe.js`: premi per livello di ogni eroe (`PRC`) e le quattro skin che non si vendono.
- Punti: `PT_MAX`, `ptLiv` e `XP2_LV` in `01-base-salvataggi.js`. Dal piano 40 di ogni torre si ferma tutto ciò che passa da `PF` (`03-dati-gioco.js`).
- Prove: `strumenti/bot.mjs` gioca da solo, `strumenti/avviso.mjs` misura l'anticipo dell'avviso per ogni nemico, `strumenti/coop2.mjs` controlla i dati scambiati in co-op.
## Skin esclusiva: Diva della brace
Skin del Lanciere riservata ai nomi in `DIV.chi`, in cima a `src/js/90b-diva.js` (frasi, pose da ferma, ingresso, bacio ai guardiani, balletto, fiamme e cuori sono lì).
Forma: `modelli/eroi/diva.py` → `eroi/lanciere3-4.bin`. Per costruirla dal vivo nella finestra di Blender: `modelli/eroi/diva_dal_vivo.py`. Ha già le proporzioni finali, quindi `53b-anatomia.js` la salta.

## Consigli prima di salire
Alla prima scalata dopo un aggiornamento il gioco si ferma e mostra le schede di `src/js/98c-consigli.js` (3 secondi minimi l'una, ognuna una volta sola). Per spiegare una novità aggiungi una scheda in `CN_S` con un id mai usato. Le altre spiegazioni (`ntip`) escono solo a piano pulito.

## Mosse speciali

Gli effetti delle mosse speciali e delle carte sono forme modellate in Blender (`modelli/mosse/`: `fuoco.py` per il Mago e le meteore,
`eroi.py` per tutti gli altri, attrezzi in `fx_lib.py`). `python3 modelli/mosse/cuoci.py fuoco eroi/fx_fuoco-1.bin` (e lo stesso con `eroi`)
le scrive nei file che usa il gioco; se si cambiano, alzare il numero nel nome del file e `MS.ver` in `src/js/92-mosse-nuove.js`.
Il codice che le colora e le anima, una tavolozza e un sigillo per classe, è in `src/js/92-mosse-nuove.js`.

I suoni delle mosse sono in `audio/mosse-1.mp3`, costruiti da `modelli/suoni/mosse_suoni.py` (registrazioni CC0 di OpenGameArt e Kenney più strati sintetizzati).
Pose, suoni e aspetto nuovo degli attacchi di nemici e guardiani: `src/js/93-mosse-vive.js`. Niente ricompilazioni a metà combattimento: `src/js/94-senza-scatti.js`.

### Mosse supreme (la terza)
La terza mossa è sempre la più forte: finisce con un colpo tutto suo. Regole e forza nella tavola `SUP` di `98y-supreme.js`, forme in `modelli/mosse/finali.py` → `eroi/fx_finali-1.bin`, gesto dell'eroe in `finale()` di `modelli/animazioni/speciali.py` (clip `s_f_<mossa>`, file `anim_<eroe>-3.bin`, elenco `ANK_V3` in 74b). Il tempo `h` del gesto deve essere uguale all'`h` di `SUP`. Le forme delle mosse degli altri giocatori arrivano col messaggio `mfx`, alla posizione vera.

### Punti dell'eroe
Al massimo 70 per eroe (`PT_TOT` in 01), 20 per voce. Dal livello 41 l'eroe cresce da solo (`CRE_*`), così la scalata resta fattibile. Chi ne aveva spesi di più li riceve indietro una volta (`p70`).

## Sfide tra giocatori
- `98z-arene.js`: 9 arene (tavola `ARN`: 5 per 1 contro 1, 4 per 2 contro 2). Pezzi in `modelli/oggetti/arene.py` → `eroi/c_ar_*-4.bin`.
- `98z2-pvp.js`: armi pari (`PVP_PARI`, `PVK`: livello ed equipaggiamento non contano), colpi decisi da chi li subisce, HUD, presentazione, K.O., schermata finale, rivincita (`pvpst`, `pvpre`), telecamera.
- Da soli si prova con «Sfida il computer» nella prova privata (`strumenti/prova/allenamento.js`): non sta nel gioco vero.

## Rifinire una skin che c'è già
`node strumenti/apri-modello.mjs eroi/<nome>-4.bin <cartella>/src_<nome>.json`, pezzi nuovi in `modelli/eroi/rifiniture.py` (elmi in `elmi.py`), poi `monta_skin.py`, `comprimi-modelli.mjs` e il numero nuovo in `EV_NUOVI` (54-eroi-veri.js). Gli elmi vanno anche in `EV_ELMI`.

## Ruota della fortuna e taglie
- `98z3-ruota.js`: sei giri gratis al giorno (`RUO_T`: subito, 30 min, 1, 2, 5, 10 ore dal primo ingresso nel seminterrato), si azzera a mezzanotte italiana. L'ora è quella del server (`ORA`, intestazione `Date` di `versione.txt`), non quella del telefono. Il premio si salva prima che la ruota giri (`RU.pend`).
- Probabilità: `RUO_SP` e `SPICCHI` in `modelli/oggetti/ruota.py` devono restare uguali, perché gli spicchi sono larghi quanto la probabilità vera. Modello: `eroi/c_ruota-4.bin`.
- Cosmetici solo della ruota: voci con `festa:'ruota'` (non si vendono e non si regalano).
- Il seminterrato va da `-CH` a `CHR`: a destra c'è una campata in più (`CBAY`, file 03) solo per la ruota. Tutto ciò che sta dopo l'armadio si misura da `CSCALA`, `CHR` o `+CBAY`.
- `98z4-taglie.js`: due al giorno e una a settimana, nella prima scheda della bacheca. Tipi in `TG_TESTO`, scelta in `tgGiorno` e `tgSettimana`.
- Ruota e taglie si sbloccano al piano 5 (`RUO_PIANO`).

## Regali tra giocatori
Tutto in `src/js/98d-regali.js`: tasto «Regala» nella bottega, scelta del giocatore, pacco da scartare nel seminterrato. Limite al giorno: `REG_MAX`.
Il pacco viaggia nella casella `invites/<giocatore>/<chi>_<ora>__r` col campo `g` (niente regole Firebase nuove). Cosa si può regalare lo decide `regValida`, usata sia in partenza sia in arrivo.
Ogni giocatore pubblica in `players/<nome>.rg` quello che ha già, così non gli si regalano doppioni; un doppione che arriva lo stesso diventa rubini.

## Santuari: checkpoint, benedizioni, raduno
- `src/js/98o-santuario-checkpoint.js`. Arrivando a un santuario la scalata si salva da sola: `runsave` (da soli) e `runsavec` (co-op). Se muori riparti da lì coi potenziamenti di quando sei arrivato; una scalata nuova lo cancella.
- Benedizioni (`BEN_L`): un Sigillo all'altare, tre a scelta, fino al santuario dopo. L'altare è `modelli/oggetti/sigillo.py` → `eroi/c_sigillo-4.bin`.
- Co-op: chi ha creato la partita raduna tutti ('rad'/'radok', al massimo 7 secondi) e poi si parte insieme.
- Mercante errante: `merchMeglio` (file 16) cerca oggetti un po' migliori dei tuoi (`MERCH_K`); il prezzo segue il miglioramento.

## Potenziamenti: rarità e rune
- Ogni potenziamento ha la sua rarità fissa (`UPR` in `src/js/10-piani-premi.js`, 0 comune … 4 leggendario; le evoluzioni sono 5) e ogni rarità la sua probabilità (`RUP`). `upPeso` aiuta un po' chi ha già il primo livello o la carta compagna di un'evoluzione, e chi non vede carte epiche da più scelte.
- `src/js/98q-rune.js`: le lastre cadono, la luce incide le rune dalla meno alla più rara; il primo tocco durante l'animazione la finisce e basta, quello dopo sceglie. La carta scelta vola nell'eroe mentre il gioco è già ripartito.
- `src/js/98p-tavole.js` è generato: lastre disegnate con `modelli/oggetti/tavole_rune.py` (Blender) e ridotte a 164×200 puntini.
- Oggetto trovato che non migliora quello in uso: solo un'etichetta sotto il numero del piano (`#pickMsg`). Bonus giornaliero: si riscuote premendo sul giorno (`dlyClaim`).

## Sigillo del Santuario e porte
- `src/js/98e-sigillo.js`: il sigillo che cade dal guardiano (probabilità `WARP_DROP`, file 20) e la sua scheda.
- `src/js/98f-porte.js`: `postoLibero` sceglie dove aprire la porta d'ingresso, `sgombra` toglie gli arredi rimasti davanti, `postoMercante` tiene il mercante lontano dal cancello.
- Colpo in basso (file 08): `QPL` è la quota della piattaforma su cui atterri; `inQuota` esclude chi sta sotto.
- `src/js/98g-cancello.js`: il muro con la finestrella davanti alla scala d'uscita.
- `src/js/98h-rarita-skin.js`: la rarità delle skin e l'ordine nell'armadio e nella bottega. L'account «zero» compra e regala senza spendere rubini (`rubDisp`/`rubSpesa`, file 16).
- `src/js/98i-vetrina-skin.js`: 5 skin al giorno in bottega, miniature in piedi e anteprima con le mosse della selezione della classe.

## Account e database
Per giocare serve un account. Ogni scrittura online è firmata (`src/js/19b-firma.js`): `own/<nome>` dice a quale account appartiene un nome.
Le regole del database sono in `strumenti/firebase/regole.json` e vanno incollate a mano nella console di Firebase (Realtime Database → Regole). Se si aggiunge un percorso nuovo nel database, va aggiunto anche lì.

## Temi delle skin della bottega
Ogni colore della bottega è un tema con pezzi propri: `src/js/98l-temi-skin.js` (tavolozze, parti da togliere, particelle; gli eroi e la loro serie di pezzi sono in `TEMA_SERIE`).
Forme: `modelli/oggetti/temi.py` → `cuoci_temi.py <cartella>` → `eroi/c_temi2-4.bin`. I telefoni tengono questi file per sempre: se le forme cambiano va cambiato il nome (temi2 → temi3), qui e nel codice.

## Animazioni a pose chiave
Le pose si scrivono in `modelli/animazioni/<nome>.py` (mani, piedi, bacino, lama, momento per momento) e `python3 modelli/animazioni/cuoci.py <nome>` le cuoce in `eroi/anim_<nome>-1.bin`
(se cambiano dopo la pubblicazione va alzato `ANK.ver`, e il numero nel nome del file). `controlla.py` cerca gli scatti, `in_blender.py` porta personaggi e movimenti in Blender.
Le mosse speciali stanno in `modelli/animazioni/speciali.py` (clip `s_<mossa>`, cotte nel file dell'eroe, che diventa `-2`: elenco `ANK_V2`). Contano solo i movimenti: effetti, tempi e danni restano in `doAbility`. Chi corre o è in aria muove le gambe da sé e fa la mossa col busto (`ankBusto`). `#mosse-prima` le spegne.
`src/js/80c-morte-nemici.js`: la morte dei nemici normali, una per tipo (`MN_U` corpi umani, `MN_C` creature, `MN_F` Torre di Ferro). Scheletri e automi si smontano davvero: `mnTaglia` divide la pelle osso per osso, una volta per tipo. Colpi critici e ultimo colpo al rallentatore non passano di qui. `#morti-prima` le spegne.
Nel gioco le riproduce `src/js/74b-animazioni.js`: la fase segue i tempi veri dei colpi, quindi portata e danni non cambiano. Eroi in `ANK_E`, nemici in `ANK_N`, guardiani in `ANK_G`/`ANK_GN`.
Movimenti comuni a tutti gli eroi in `fam.py`; eroi con le armi in `eroi_arti.py`, maghi in `maghi.py`, mostri in `nemici.py` (i file `e_<nome>.py` li richiamano). `piedi.py` controlla appoggi, incroci ed equilibrio. `#animazioni-prima` le spegne.

### Movimenti veri (dal 30 dic 2026)
Guardia, corsa, salti, scatti, colpi e reazioni dei 14 eroi vengono da attori veri (Mixamo): `modelli/animazioni/vere.py` li porta sullo scheletro e li cuoce in `eroi/anim_<eroe>-4.bin` (elenco `ANK_V4` in 74b). La tabella `F` dice quale movimento usa ogni colpo e il fotogramma dell'impatto; `CHI` a quale famiglia appartiene ogni eroe. Mosse speciali e capriola sono ancora quelle disegnate. `contatti.py` controlla che armi, scudi e braccia non entrino nel corpo e li scosta: si accende con `FIGURE=<cartella coi json delle figure>` prima di `vere.py` e `piedistallo.py`. I file originali di Mixamo NON vanno mai messi nel repository: solo i `.bin`. `#animazioni-disegnate` riporta quelle di prima.

### Comparse al piedistallo
`modelli/animazioni/comparse.py` (clip `entra` e `posa1..3`, cotte in `eroi/anim_p_<eroe>-1.bin`) e `src/js/98v-comparse.js` (percorso, inquadrature, effetti, sagome degli eroi bloccati). I file usati dal gioco sono però i `anim_p_<eroe>-2.bin` di `modelli/animazioni/piedistallo.py`: stesse pose, 60 fotogrammi veri al secondo, senza fermate, col respiro di un attore; l'Arciere è tutto da movimenti veri. Per aggiungere un eroe: una funzione in `comparse.py` col suo nome in `NOMI`, e una voce in `CMPD`. Chi non ce l'ha sta fermo nella sua posa di riposo.

### Animazioni dei mostri piccoli

`src/js/74c-mostri.js` muove melma, pipistrello, folletto, spettro, ragno, fungo, gargoyle, scorpione, salamandra e occhio: una voce per tipo in `MOV_M`, molle con `moM`, passo delle zampe con `moZampe`. Gli snodi in più (ali, ginocchia, code, tentacoli) stanno in `CV_SN` dentro `57-creature-vere.js`; la misura dei pipistrelli è `CV_PIP`. `#mostri-prima` nell'indirizzo riporta i movimenti vecchi.

### Animazioni e morte dei guardiani

- `src/js/72b-guardiani-vivi.js`: Re Melma, Fungo, Gargoyle, Scorpione, Idra, Occhio, Golem e Drago, una voce per guardiano in `MOV_G`. Guarda solo lo stato (`...Wind` = carica, `rest`/`recover` = colpo partito): tempi e danni restano in `BOSS_KITS` e `bDragon`. Sta prima di `73-entrata-guardiani.js`, che somma l'entrata a queste pose.
- `src/js/80b-morte-guardiani.js`: la caduta di ognuno. `MG_B` per le creature, `MG_U` per i guardiani con scheletro umano. Sostituisce solo la parte visiva di `bossBlast`: premi, forziere e gabbia arrivano quando arrivavano prima.

### Animazioni della Torre di Ferro

`src/js/91d-animazioni-ferro.js`: gli abitanti sono macchine. `mcS` è il servo (velocità fissa, scatti, vibrazione all'arrivo), `mcDenti` la carica a cricchetto, `moM` resta per ciò che dondola. `MEC_R` automa e lampista, `MEC_M` corvo, morchia, crogiolo e tizzone, `MEC_G` i due guardiani (chiamati da `72b`, prima dell'entrata), in fondo le loro morti. Filatrice e Fuochista usano lo stesso sistema degli altri eroi (`eroi_arti.py` → `eroi/anim_<nome>-1.bin`). Per provarla nel banco: `FERRO=1`.

## Feste del calendario

`src/js/98n-feste.js`. Si accendono e si spengono da sole con la data (tabella `FESTE`). Prova fuori stagione: `#festa=capodanno`; `#festa=no` le spegne.

- **Capodanno** (29 dicembre - 6 gennaio): addobbi su tutti i piani normali e nel seminterrato, fuochi alle finestre, l'Anno Vecchio (decide chi ospita), razzi dai barili.
- **Lenticchie d'oro**: salvataggio `feste`; un quarto dei nemici ne lascia una, i guardiani 8, l'Anno Vecchio 12. A festa finita diventano rubini, 5 l'una.
- **Premi** (`FST_PREMI`): skin `gala` per l'eroe in uso e quattro cosmetici. Hanno `festa`, quindi restano fuori da bottega e regali.
- **Conto alla rovescia** nel seminterrato (`fstContatore`): mezzanotte del 31 con l'ora del dispositivo, poi «Buon anno» fino al 6.
- Modelli: `modelli/oggetti/feste.py` e `VEGLIONE` in `temi.py`, cotti in `eroi/c_feste-4.bin`. Dopo la pubblicazione, se cambia il file, cambia anche il numero.
- Per una festa nuova: una voce in `FESTE`, i suoi pezzi, i suoi premi.

## Le stanze della Torre dei Re (piani 1-100)
`src/js/98m-stanze.js`: ogni zona ha tre facce di muro (`cntMuro`, `CNT_FACCE`), lesene sotto le fiaccole con le arcate, un fregio suo e i suoi arredi. `CNT_Z` è la tabella: arredi, cose appese, scritta del numero per ciascuno dei dieci piani. Le Cantine sono disposte a mano (`CNT_STANZE`), le altre zone da `cntPiano` (seme fisso per piano: la stanza è sempre quella ed è uguale in co-op).
Il numero sta al centro del muro: `d` pezzi a distanza costante, `s` pezzi in fila lungo la cifra, `c` dipinto (`cntDipingi`: calce, vino, gesso, neve, lava, pergamena, ricamo, inciso), più `assi`, `ossa`, `candele`, `stelle`. Le cifre sono linee spezzate (`CNT_CIFRE`), quindi ogni stile scrive qualsiasi numero.
Pezzi ripetuti in un disegno solo: `cntCopie` (InstancedMesh; `optMerge` li lascia stare). Quello che non va mai spostato ha `userData.fisso`.
Forme: `modelli/oggetti/cantine.py`, `zone_a.py`, `zone_b.py`, `zone_c.py` → `eroi/c_cantine-4.bin`, `eroi/c_z_*-4.bin`; il file della zona dopo si scarica dal settimo piano. Santuari, tutorial, arena e Torre di Ferro restano com'erano.
