/* =========================================================
   SENZA SCATTI
   Sul telefono il momento più pesante non è disegnare ma preparare: la prima volta che un materiale nuovo compare,
   la scheda grafica deve compilarne il programma (anche un decimo di secondo, a metà combattimento).
   - Gli effetti (mosse, anelli, scintille) creano materiali e li buttano via quando finiscono; buttandoli, three.js buttava
     anche il programma già compilato, e la volta dopo lo ricompilava. Ora il programma resta: si compila una volta sola.
     (dispose dei materiali non fa altro che liberare il programma: le texture si liberano per conto loro.)
   - Appena le forme delle mosse sono arrivate, i loro materiali si preparano subito, di nascosto, così la prima mossa è fluida.
   - Il controllo degli errori dei programmi (che ferma la scheda grafica e aspetta) resta solo in prova.
   - I suoni delle mosse si scaricano all'inizio della scalata invece che alla prima mossa.
   La grafica non cambia in nulla.
   ========================================================= */
THREE.Material.prototype.dispose=function(){};
if(!/debug/.test(location.search+location.hash))renderer.debug.checkShaderErrors=false;
const SSC={fatto:false};
function sscPrepara(){if(SSC.fatto||!MS.pronti.has('fuoco')||!MS.pronti.has('eroi'))return;SSC.fatto=true;
  const g=new THREE.Group(),pezzi=[mkF('onda',MS_PAL.fuoco,{dis:9}),msMesh('nube',msFuoco(MS_PAL.fumo,{dis:9,normale:true})),mkS('cristallo','ghiaccio'),msMesh('meteora_roccia',msRoccia())];
  const nn=MS.geo.get('nucleo_nero');if(nn)pezzi.push(new THREE.Mesh(nn,new THREE.MeshBasicMaterial({color:0x000000,transparent:true})));
  for(const m of pezzi){if(!m)continue;m.frustumCulled=false;m.scale.setScalar(.001);if(m.material.uniforms&&m.material.uniforms.uA)m.material.uniforms.uA.value=0;g.add(m);}
  g.position.copy(camLook);scene.add(g);let n=0;const o=new THREE.Object3D();
  fxAdd(o,.25,(o,k)=>{n++;if(k>=1){scene.remove(g);}});}
const _ufSsc=updFloor;updFloor=function(dt){_ufSsc(dt);if(!SSC.fatto)sscPrepara();};
const _srSsc=startRun;startRun=function(){const r=_srSsc.apply(this,arguments);try{if(audioOk())msSuoniCarica();}catch(e){}return r;};
