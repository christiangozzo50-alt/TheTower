
/* =========================================================
   PORTE SEMPRE LIBERE
   La porta da cui entri (nel muro di fondo) si apre dove non c'è niente davanti: né piattaforme, né arredi, né colonne.
   Se il piano è troppo pieno si prende il punto migliore e si tolgono gli arredi che lo coprono. Anche davanti al cancello non resta niente.
   In co-op il posto è uguale per tutti: si sceglie con lo stesso numero (startFloor, file 10).
   ========================================================= */
// tutto quello che sta davanti al muro fino all'altezza della porta: {a,b} da dove a dove, o l'oggetto, p quanto pesa
function ingombri(){const L=[],B=new THREE.Box3(),bar=new Set((G.barrels||[]).map(b=>b.g)),E=G.entry&&G.entry.g;
  for(const q of G.solids||[])L.push({a:q.x1-.35,b:q.x2+.35,p:12});
  for(const c of levelGroup.children){if(c===E||c===(merchant&&merchant.g)||!c.visible)continue;B.setFromObject(c);if(B.isEmpty()||B.max.z<-2.93||B.min.y>4.0||B.max.y<.14||B.max.y-B.min.y<.12)continue;
    const w=B.max.x-B.min.x;if(w>12||B.min.y>2.2&&(G.solids||[]).some(q=>B.max.x>q.x1-.4&&B.min.x<q.x2+.4&&B.min.y>=q.y2-.8))continue;      // piattaforme e catene sono già contate
    L.push({a:Math.round(B.min.x*4)/4,b:Math.round(B.max.x*4)/4,o:c,bar:bar.has(c),p:bar.has(c)?.4:1+w*.3});}
  return L;}
function postoLibero(lo,hi,hw,vicino,altri){const I=ingombri().concat(altri||[]),C=[];let m=1e9;
  for(let x=lo;x<=hi+.01;x+=.5){let c=0;for(const i of I){const s=Math.min(i.b,x+hw)-Math.max(i.a,x-hw);if(s>0)c+=i.p*(.3+Math.min(1,s/hw));}for(const t of towerTorches)if(Math.abs(t.flame.position.x-x)<1.1)c+=.25;C.push([x,c]);if(c<m)m=c;}
  // quasi libero va bene lo stesso (un arredo piccolo si toglie): così la porta cambia posto a ogni piano. Mai però sotto o dietro una piattaforma
  const B=C.filter(q=>q[1]<=(vicino!=null?m+.01:Math.max(m+.01,2.4)));if(vicino!=null)return B.sort((a,b)=>Math.abs(a[0]-vicino)-Math.abs(b[0]-vicino))[0][0];
  return B[Math.floor(Math.random()*B.length)][0];}
// toglie gli arredi rimasti davanti, a gruppi interi (mai mezza libreria): i barili si spostano da soli (keepDoorClear)
function sgombra(x,hw){const I=ingombri().filter(i=>i.o&&!i.bar),via=new Set(I.filter(i=>i.b>x-hw&&i.a<x+hw));if(!via.size)return;
  for(let g=true,k=0;g&&k<6;k++){g=false;for(const i of I){if(via.has(i))continue;for(const v of via)if(i.b-v.a>.3&&v.b-i.a>.3&&i.b-i.a<4){via.add(i);g=true;break;}}}
  for(const i of via){levelGroup.remove(i.o);const s=new Set();i.o.traverse(o=>s.add(o));G.props=(G.props||[]).filter(p=>!s.has(p.o));disposeObj(i.o);}}
// il mercante errante: vicino all'uscita, ma a lato, mai davanti al cancello
function postoMercante(){const x=postoLibero(GATE_X-16,GATE_X-5.2,2.3,GATE_X-6.2,G.entry?[{a:G.entry.x-1.7,b:G.entry.x+1.7,p:20}]:[]);sgombra(x,2.0);return x;}
