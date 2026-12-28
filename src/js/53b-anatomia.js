/* =========================================================
   ANATOMIA: corpi asciutti, non imbottiti
   Le figure scolpite avevano un busto profondo quanto largo e braccia e gambe dello stesso spessore da cima a fondo.
   Qui, quando una forma si apre, la si risagoma attorno alle sue ossa: petto largo e vita stretta, schiena con la sua curva,
   spalle e polpacci pieni, gomiti, ginocchia, polsi e caviglie sottili, mani e piedi un po' più grandi.
   Vale per eroi, nemici, guardiani e per i pezzi d'armatura (stessa regola, quindi restano aderenti). Vestiti larghi e oggetti appesi si spostano e basta.
   #corpi-prima nell'indirizzo lo spegne.
   ========================================================= */
const ANA={on:!/corpi-prima/.test(location.hash)};
const anC=P=>{const n=P.length;return x=>{if(x<=P[0][0])return P[0][1];for(let i=1;i<n;i++)if(x<P[i][0]){const k=(x-P[i-1][0])/(P[i][0]-P[i-1][0]),s=k*k*(3-2*k);return P[i-1][1]+(P[i][1]-P[i-1][1])*s;}return P[n-1][1];};};
const ANT={
  bx:anC([[.80,1],[.90,.95],[1.00,.92],[1.13,.77],[1.21,.82],[1.33,1.06],[1.44,1.16],[1.52,1.11],[1.60,.92],[1.68,.92]]),      // busto, larghezza
  bz:anC([[.80,1],[.90,.88],[1.00,.82],[1.13,.70],[1.21,.74],[1.33,.88],[1.44,.89],[1.52,.84],[1.60,.88],[1.68,.92]]),          // busto, profondità
  bs:anC([[.90,-.006],[1.02,.004],[1.14,.016],[1.28,.010],[1.40,.002],[1.52,-.012],[1.64,0]]),                                  // curva della schiena
  co:anC([[-.1,.97],[.12,1.0],[.42,.92],[.80,.79],[1,.82],[1.1,.85]]),co2:anC([[0,0],[.35,.010],[.8,0]]),                         // coscia
  po:anC([[-.1,.84],[0,.84],[.22,1.04],[.48,.90],[.78,.74],[.95,.82],[1.05,.95]]),po2:anC([[0,0],[.26,-.020],[.60,0]]),          // polpaccio
  br:anC([[-.2,1.04],[.04,1.10],[.20,1.08],[.36,.89],[.55,.95],[.82,.75],[1,.78],[1.1,.82]]),                                    // deltoide, bicipite, gomito
  av:anC([[-.1,.82],[0,.84],[.24,1.02],[.50,.86],[.78,.72],[.90,.82],[1.0,1.10],[1.4,1.12]])};                                  // avambraccio, polso, mano
const anO=(()=>{const s=Math.sin(.6),c=Math.cos(.6);return {7:0,sp:[.2,1.505,-.005],go:[.2+.34*s,1.505-.34*c,-.005],d:[s,-c,0]};})();
const anT=new Float64Array(3);
// sposta un punto secondo l'osso b: T forza {t torace, v vita, a braccia}
function anOsso(b,x,y,z,F){
  if(b<=2){const r=Math.hypot(x,z)||1e-6,m=r>.26?.26/r:1,sx=(ANT.bx(y)-1),sz=(ANT.bz(y)-1),pe=y>1.25&&y<1.56?F.t*Math.sin(Math.PI*(y-1.25)/.31):0;anT[0]=x+x*m*(sx+pe);anT[1]=y;anT[2]=z+z*m*(sz*F.v+pe*.7)+ANT.bs(y);return;}
  if(b===3){if(y<1.70){const k=clamp((1.70-y)/.08,0,1)*.07;anT[0]=x*(1-k);anT[1]=y;anT[2]=z*(1-k);}else{anT[0]=x;anT[1]=y;anT[2]=z;}return;}
  if(b>=14){anT[0]=x;anT[1]=y;anT[2]=z;return;}
  const g=b>=8,s=(g?b<11:b<6)?-1:1,i=g?(b-8)%3:(b-4)%2;
  if(g){const ax=s*.098;if(i===2){anT[0]=ax+(x-ax)*1.02;anT[1]=y;anT[2]=z>0?z*1.09:z*1.04;return;}
    const t=i===0?(.95-y)/.48:(.47-y)/.43,dx=x-ax,r=Math.hypot(dx,z),la=(1-clamp((r-.15)/.08,0,1))*F.g,k=((i?ANT.po:ANT.co)(t)-1)*la;anT[0]=x+dx*k;anT[1]=y;anT[2]=z+z*k+(i?ANT.po2(t)*(z<.02?1:.3):ANT.co2(t))*la;return;}
  const O=i?anO.go:anO.sp,d=anO.d,px=x*s-O[0],py=y-O[1],pz=z-O[2],l=px*d[0]+py*d[1],t=l/(i?.32:.34),qx=px-d[0]*l,qy=py-d[1]*l,r=Math.hypot(qx,qy,pz),la=F.s&&i&&s>0?1-clamp((r-.062)/.022,0,1):1-clamp((r-.13)/.07,0,1);let k=((i?ANT.av:ANT.br)(t)-1);if(t<.9||!i)k+=F.a*(t>0&&t<1?Math.sin(Math.PI*t):0);k*=la;
  const al=i&&t>.98?(t-.98)*.32*.08*la:0;anT[0]=s*(O[0]+d[0]*(l+al)+qx*(1+k));anT[1]=O[1]+d[1]*(l+al)+qy*(1+k);anT[2]=O[2]+pz*(1+k);}
const AN_F={monaco2:{t:0,v:1,a:0,g:.15},n_brute:{t:.09,v:.7,a:.12},b_ogreKing:{t:.09,v:.7,a:.12},n_minotaur:{t:.10,v:.8,a:.12},b_minoKing:{t:.10,v:.8,a:.12},berserker0:{t:.05,v:.95,a:.06},berserker1:{t:.05,v:.95,a:.06},berserker2:{t:.05,v:.95,a:.06}},AN_0={t:0,v:1,a:0},AN_NO=/^(lanciere3|n_guard|n_archer|b_skelKing|elmo|n_fabbro|n_mercante)/;
function anatomia(r,nome,s,scudo){if(!ANA.on||!r.bi||AN_NO.test(nome||''))return;const F=Object.assign({s:!!scudo,g:1},AN_F[nome]||AN_0),K=1/12000*(s||1),n=r.n,q=r.q,N=r.nr,B=r.bi,W=r.bw,o=[0,0,0],u=[0,0,0],v=[0,0,0];
  const tutto=(i,x,y,z,out)=>{let a=0,b=0,c=0,w=0;for(let k=0;k<4;k++){const p=W[i*4+k];if(!p)continue;anOsso(B[i*4+k],x,y,z,F);a+=anT[0]*p;b+=anT[1]*p;c+=anT[2]*p;w+=p;}out[0]=a/w;out[1]=b/w;out[2]=c/w;};
  for(let i=0;i<n;i++){const b0=B[i*4];if((b0===3&&W[i*4]>250&&q[i*3+1]*K>1.71)||b0>=14&&W[i*4]>250)continue;const x=q[i*3]*K,y=q[i*3+1]*K,z=q[i*3+2]*K;tutto(i,x,y,z,o);
    // normale: si seguono due tangenti
    const nx=N[i*4]/127,ny=N[i*4+1]/127,nz=N[i*4+2]/127,e=.002;let ax,ay,az;if(Math.abs(ny)<.8){ax=-nz;ay=0;az=nx;}else{ax=0;ay=nz;az=-ny;}const l=Math.hypot(ax,ay,az)||1;ax/=l;ay/=l;az/=l;const bx=ny*az-nz*ay,by=nz*ax-nx*az,bz=nx*ay-ny*ax;
    tutto(i,x+ax*e,y+ay*e,z+az*e,u);tutto(i,x+bx*e,y+by*e,z+bz*e,v);const p0=u[0]-o[0],p1=u[1]-o[1],p2=u[2]-o[2],t0=v[0]-o[0],t1=v[1]-o[1],t2=v[2]-o[2];let mx=p1*t2-p2*t1,my=p2*t0-p0*t2,mz=p0*t1-p1*t0;const m=Math.hypot(mx,my,mz);
    if(m>1e-12){const g=(mx*nx+my*ny+mz*nz<0?-127:127)/m;N[i*4]=Math.round(mx*g);N[i*4+1]=Math.round(my*g);N[i*4+2]=Math.round(mz*g);}
    // le rientranze prendono un filo d'ombra: la sagoma si legge anche da lontano
    const str=Math.hypot(o[0]-x,o[2]-z),dentro=(x*(o[0]-x)+z*(o[2]-z))<0;if(dentro&&b0<=2)r.sh[i]=Math.round(r.sh[i]*(1-Math.min(.16,str*3.2)));
    q[i*3]=Math.round(o[0]/K);q[i*3+1]=Math.round(o[1]/K);q[i*3+2]=Math.round(o[2]/K);}}
