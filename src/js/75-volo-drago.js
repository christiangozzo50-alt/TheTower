/* =========================================================
   IL DRAGO VOLA DAVVERO: battiti lenti e potenti
   L'ala ha tre segmenti che si piegano uno dopo l'altro, il corpo sale a ogni colpo d'ala e ricade quando l'ala risale,
   il collo tiene la testa ferma sul bersaglio, coda e zampe seguono con il loro peso.
   ========================================================= */
// snodi dentro un pezzo scolpito: ossa in più, con il passaggio morbido da un segmento all'altro
const DR_SN={
  ala:{p:[[1.05,0,.10],[2.10,0,.10]],peso:(x)=>{const s=(a,b)=>{const k=clamp((x-a)/(b-a),0,1);return k*k*(3-2*k);};return x<1.6?[0,1,s(.65,1.5)]:[1,2,s(1.65,2.6)];}},
  collo:{p:[[0,.12,.05],[0,.62,.45]],peso:(x,y,z)=>{const u=y*.8+z*.6,s=(a,b)=>{const k=clamp((u-a)/(b-a),0,1);return k*k*(3-2*k);};return u<.42?[0,1,s(-.18,.40)]:[1,2,s(.45,1.0)];}},
  zampa:{p:[[0,-.42,-.02]],peso:(x,y)=>{const k=clamp((-.22-y)/.40,0,1);return [0,1,k*k*(3-2*k)];}}};
function dragoSnodi(s,G_,tipo){if(!G_)return;const D=DR_SN[tipo],pz=s.cvPz[s.cvPz.length-1],ossa=[],perni=[];let par=G_;for(const q of D.p){const a=new THREE.Group(),b=new THREE.Group();a.position.set(...q);b.position.set(-q[0],-q[1],-q[2]);par.add(a);a.add(b);perni.push(a);ossa.push(b);par=b;}
  pz.pie={ossa,peso:D.peso};(s.snodi||(s.snodi={}))[tipo]=(s.snodi[tipo]||[]).concat([perni]);if(tipo==='collo'&&s.head)par.add(s.head);}      // la testa segue l'ultimo segmento del collo
const drLis=(a,b,x)=>{const k=clamp((x-a)/(b-a),0,1);return k*k*(3-2*k);};
// posizione dell'ala nel ciclo: giù veloce (il colpo), su più lenta
const drAla=u=>{u=((u%1)+1)%1;return u<.40?Math.cos(Math.PI*drLis(0,.40,u)):-Math.cos(Math.PI*drLis(.40,1,u));};
function dragoVola(p,e,dt,air,st,w,breath){const N=p.dr||(p.dr={u:0,N:{},gy:0,gx:0}),m=N.N,tm=G.time,sn=p.snodi||{};if(N.gy){p.g.position.y-=N.gy;N.gy=0;}
  const pic=st==='swoop',su=air&&!pic&&(e.vy>1||st==='trans'&&e.phase===3),t=Math.max(dt,1e-4);if(dt>0){N.vx=scN(m,'vx',((e.x-(N.ex==null?e.x:N.ex))/t)*e.face,6,dt);N.ex=e.x;N.vy=scN(m,'vy',(e.y-(N.ey==null?e.y:N.ey))/t,6,dt);N.ey=e.y;}
  const vx=clamp(N.vx||0,-12,12),vy=clamp(N.vy||0,-10,10),fr=scN(m,'fr',!air?.28:pic?.35:su?1.35:st==='fireWind'?1.05:.82,4,dt||0.0001);if(dt>0)N.u+=dt*fr;const u=N.u;
  // quanto batte: pieno in volo, quasi niente in picchiata (ali tese) e a terra (ali raccolte)
  const A=scN(m,'A',!air?.06:pic?.10:1,5,dt||1e-4),terra=scN(m,'te',air?0:1,5,dt||1e-4),pq=scN(m,'pq',pic?1:0,7,dt||1e-4);
  const s0=drAla(u),s1=drAla(u-.10),s2=drAla(u-.19),v1=(drAla(u-.06)-drAla(u-.14))/.08;      // i segmenti arrivano in ritardo
  const b0=lerp(lerp(.66,.50,pq),1.20,terra);p.wings.forEach((g,i)=>{g.rotation.x=b0+s0*.92*A+Math.sin(tm*9+i)*.02*pq;g.rotation.z=(i%2?1:-1)*(.10*s1*A-.05*terra);g.rotation.y=(i%2?1:-1)*(.10*Math.max(0,-v1*.1)*A);});
  for(const [a,b] of sn.ala||[]){const l1=(s1-s0)*.62*A,l2=(s2-s1)*.95*A,risale=Math.max(0,v1*.16)*A;      // in discesa la punta resta su, in salita l'ala si raccoglie
    a.rotation.y=-(l1-risale*.34)+.10*pq+terra*.95;b.rotation.y=-(l2-risale*.28)+.12*pq+terra*.85;const cv=(-v1*.045)*A;a.rotation.z=cv;b.rotation.z=cv*1.5;a.rotation.x=.10*A*Math.sin(6.283*(u-.2));b.rotation.x=.16*A*Math.sin(6.283*(u-.3));}
  // il corpo: spinto in su dal colpo d'ala, ricade quando l'ala risale
  const boby=Math.sin(6.283*(u-.18)),gy=boby*.30*A,pit=scN(m,'pi',air?clamp(vx*.028,-.10,.30)+(pic?clamp(-vy*.05,-.35,.45):-.10):0,5,dt||1e-4);N.gy=gy;p.g.position.y+=gy;
  p.g.rotation.x=pit+Math.sin(6.283*(u-.02))*.065*A+(air?0:Math.sin(tm*1.3)*.012);p.g.rotation.z=Math.sin(tm*.7)*.035*(1-terra);
  // collo a esse: si allunga e si raccoglie con il battito, la testa resta puntata
  const att=st==='breathWind'?-.5*w:breath?.28:st==='roarWind'?-.55:st==='fireWind'?-.45*w:0,ca=scN(m,'ca',att,9,dt||1e-4),on=Math.sin(6.283*(u-.30)),on2=Math.sin(tm*1.15),rn=p.neck.rotation.x;
  const c1=ca*.45-.10*on*A+.07*on2,c2=ca*.40+.14*on*A-.09*Math.sin(tm*1.15-.9)+.05*terra;for(const [a,b] of sn.collo||[]){a.rotation.x=c1;b.rotation.x=c2;a.rotation.y=Math.sin(tm*.8)*.06;b.rotation.y=Math.sin(tm*.8-.8)*.08;}
  if(p.head)p.head.rotation.x=scN(m,'te2',clamp(-(p.g.rotation.x+(sn.collo?c1+c2:0)+rn)*.80+(breath?.10:0)+(st==='fireWind'?.25*w:0),-.6,.6),9,dt||1e-4);
  // coda: un'onda che parte dal bacino e arriva in punta, con il contraccolpo del battito
  const col=e.tailT>0?.5:0;p.tail.forEach((q,i)=>{const r=i+1;q.rotation.x=-.05+Math.sin(6.283*(u-.12-.13*r))*(.07+.035*i)*A+Math.sin(tm*1.4-i*.85)*(.05+.03*i)-vy*.012+col-pit*.18;q.rotation.y=Math.sin(tm*1.05-i*.9)*(.06+.05*i);});
  // zampe: in volo pendono morbide e si raccolgono in picchiata
  if(air)p.legs.forEach((l,i)=>{const av=i<2,r=.55+(av?.10:-.05)+.10*Math.sin(6.283*(u-.36-i*.04))*A+vx*.025+pq*.35;l.rotation.x=scN(m,'l'+i,r,8,dt||1e-4);});else p.legs.forEach((l,i)=>{l.rotation.x=scN(m,'l'+i,l.rotation.x,14,dt||1e-4);});
  (sn.zampa||[]).forEach(([a],i)=>{a.rotation.x=scN(m,'g'+i,air?.50+.16*Math.sin(6.283*(u-.46-i*.04))*A+pq*.4:Math.max(0,-p.legs[i].rotation.x)*.8,7,dt||1e-4);});}
