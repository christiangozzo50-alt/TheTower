
/* =========================================================
   MODELLI COMPATTI E LIVELLI DI DETTAGLIO
   I file in eroi/ contengono le stesse forme di sempre, identiche vertice per vertice, ma scritte in circa un quarto dello spazio.
   Li scrive strumenti/comprimi-modelli.mjs partendo dai modelli usciti da Blender.
   Ogni forma porta anche due elenchi di triangoli ridotti. Il gioco disegna a circa 300 righe, quindi in partita un eroe è alto
   una cinquantina di punti: lì si usa l'elenco ridotto (la differenza è meno di un punto). Da vicino (armeria, altare, bottega,
   filmati, presentazione dei guardiani, colpo finale) si torna da soli alla forma piena. Per le ombre basta l'elenco più corto.
   #dettaglio-pieno nell'indirizzo usa sempre la forma piena.
   ========================================================= */
/* ---------- decompressione (deflate): la fa il browser; se è troppo vecchio, o serve subito, la fa questa funzione ---------- */
const INF_LB=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258],INF_LE=[0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0],
  INF_DB=[1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577],INF_DE=[0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13],INF_CO=[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];
function infTab(L){let mx=0;const c=new Uint16Array(17),nx=new Uint16Array(17);for(const l of L){c[l]++;if(l>mx)mx=l;}c[0]=0;for(let i=1;i<=16;i++)nx[i]=(nx[i-1]+c[i-1])<<1;
  const T=new Uint16Array(1<<mx);for(let s=0;s<L.length;s++){const l=L[s];if(!l)continue;let k=nx[l]++,r=0;for(let i=0;i<l;i++){r=r<<1|k&1;k>>=1;}for(let i=r;i<1<<mx;i+=1<<l)T[i]=s<<4|l;}return {T,m:(1<<mx)-1};}
function gonfia(u){let o=new Uint8Array(u.length*4+256),n=0,p=0,b=0,k=0,fine=0;
  const chiedi=c=>{while(k<c){b|=(p<u.length?u[p]:0)<<k;p++;k+=8;}},bit=c=>{if(!c)return 0;chiedi(c);const v=b&(1<<c)-1;b>>>=c;k-=c;return v;},sim=t=>{chiedi(15);const e=t.T[b&t.m],l=e&15;b>>>=l;k-=l;return e>>4;},posto=c=>{if(n+c>o.length){const q=new Uint8Array(Math.max(o.length*2,n+c));q.set(o);o=q;}};
  while(!fine){fine=bit(1);const t=bit(2);if(t===0){const g=k&7;b>>>=g;k-=g;while(k>0){p--;k-=8;}b=0;k=0;const l=u[p]|u[p+1]<<8;p+=4;posto(l);o.set(u.subarray(p,p+l),n);n+=l;p+=l;continue;}if(t===3)throw new Error('dati rovinati');
    let A,B;if(t===1){const L=new Uint8Array(288);L.fill(8,0,144);L.fill(9,144,256);L.fill(7,256,280);L.fill(8,280);A=infTab(L);B=infTab(new Uint8Array(30).fill(5));}
    else{const hl=bit(5)+257,hd=bit(5)+1,hc=bit(4)+4,C=new Uint8Array(19);for(let i=0;i<hc;i++)C[INF_CO[i]]=bit(3);const ct=infTab(C),L=new Uint8Array(hl+hd);for(let i=0;i<hl+hd;){const s=sim(ct);if(s<16)L[i++]=s;else{const v=s===16?L[i-1]:0;let r=s===16?3+bit(2):s===17?3+bit(3):11+bit(7);while(r--)L[i++]=v;}}A=infTab(L.subarray(0,hl));B=infTab(L.subarray(hl));}
    for(;;){if(p>u.length+8)throw new Error('dati troncati');let s=sim(A);if(s<256){if(n>=o.length)posto(1);o[n++]=s;continue;}if(s===256)break;s-=257;const l=INF_LB[s]+bit(INF_LE[s]),ds=sim(B),d=INF_DB[ds]+bit(INF_DE[ds]);posto(l);for(let i=0;i<l;i++,n++)o[n]=o[n-d];}}
  return o.slice(0,n);}
async function gonfiaPresto(ab){if(typeof DecompressionStream==='function')try{return new Uint8Array(await new Response(new Blob([ab]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());}catch(e){}return gonfia(new Uint8Array(ab));}
// file → {c:colori, r:{pezzo:{m:dati}}} oppure {c,m:dati}; i dati restano chiusi finché il pezzo non si disegna davvero
function mdApri(u){const hl=u[0]|u[1]<<8|u[2]<<16,j=JSON.parse(new TextDecoder().decode(u.subarray(4,4+hl))),q=p=>u.slice(4+hl+p.o,4+hl+p.o+p.l);if(j.r)for(const k in j.r)j.r[k].m=q(j.r[k]);else{const p=j.m;j.m=q(p);if(p.s)j.s=p.s;}return j;}

/* ---------- lettura di una forma ---------- */
const mdZ=v=>v>>>1^-(v&1);
function mdLeggi(u){let o=0;const D=new DataView(u.buffer,u.byteOffset,u.byteLength),h=()=>{const v=D.getUint32(o,true);o+=4;return v;};const n=h(),ni=h(),no=h(),l1=h(),c1=h(),l2=h(),pelle=h(),C=[h(),h(),h()],X=[h(),h(),h()],ni2=[ni,l1,l2];
  const tr=ni+l1+l2,idx=n>65535?new Uint32Array(tr):new Uint16Array(tr),ra=new Int32Array(n).fill(-1),rb=new Int32Array(n),rc=new Int32Array(n);let base=0;
  for(let g=0;g<3;g++){const c0=o,xl=o+C[g],xh=xl+X[g],nuovi=g===0;o=xh+X[g];let c=c0,x=0,top=0,ul=0,w=base;const E=new Int32Array(45),V=new Int32Array(13);let ne=0,nv=0,te=0,tv=0;   // anelli: te/tv sono la posizione dell'ultimo scritto
    const lato=(a,b,q)=>{te=te?te-1:14;E[te*3]=a;E[te*3+1]=b;E[te*3+2]=q;if(ne<15)ne++;},usa=v=>{tv=tv?tv-1:12;V[tv]=v;if(nv<13)nv++;};
    const vert=k=>{let v;if(k===0)v=top++;else if(k===15){const z=u[xl+x]|u[xh+x]<<8;x++;v=nuovi?top-z:ul+mdZ(z);ul=v;}else return V[(tv+k-1)%13];usa(v);return v;};
    for(const fine=base+ni2[g];w<fine;w+=3){const b=u[c++],e=b>>4,k=b&15;if(e<15){const q=((te+e)%15)*3,a=E[q],d=E[q+1],r=E[q+2],t=top,z=vert(k);if(k===0){ra[t]=a;rb[t]=d;rc[t]=r;}idx[w]=a;idx[w+1]=d;idx[w+2]=z;lato(z,d,a);lato(a,z,d);}
      else{const a=vert(k),b2=u[c++],d=vert(b2>>4),z=vert(b2&15);idx[w]=a;idx[w+1]=d;idx[w+2]=z;lato(d,a,z);lato(z,d,a);lato(a,z,d);}}base+=ni2[g];}
  // gemelli: stesso punto, altra normale
  const tw=new Uint16Array(n);let U=0;for(let i=0;i<n;i++){tw[i]=u[o+i]|u[o+n+i]<<8;if(!tw[i])U++;}o+=2*n;
  const q=new Int16Array(n*3),S=[o,o+2*U,o+4*U];o+=6*U;for(let i=0,j=0;i<n;i++){const t=tw[i];if(t){q[i*3]=q[(i-t)*3];q[i*3+1]=q[(i-t)*3+1];q[i*3+2]=q[(i-t)*3+2];continue;}const a=ra[i]*3,b=rb[i]*3,c=rc[i]*3;for(let k=0;k<3;k++){const s=S[k];q[i*3+k]=mdZ(u[s+j]|u[s+U+j]<<8)+(a>=0?q[a+k]+q[b+k]-q[c+k]:i?q[(i-1)*3+k]:0);}j++;}
  const nr=mdPrevedi(q,idx,ni,n);for(let k=0;k<3;k++){for(let i=0;i<n;i++)nr[i*4+k]+=mdZ(u[o+i]);o+=n;}
  const slot=new Uint8Array(n),sh=new Uint8Array(n);for(let i=0;i<n;i++)slot[i]=u[o+i]+(ra[i]>=0?slot[ra[i]]:i?slot[i-1]:0);o+=n;
  for(let i=0,j=0;i<n;i++)sh[i]=tw[i]?sh[i-tw[i]]:mdZ(u[o+j++])+(ra[i]>=0?sh[ra[i]]+sh[rb[i]]>>1:i?sh[i-1]:0);o+=U;
  let bi=null,bw=null;if(pelle){bi=new Uint8Array(n*4);bw=new Uint8Array(n*4);for(const [A,z] of [[bi,0],[bw,1]])for(let k=0;k<3;k++){for(let i=0,j=0;i<n;i++){if(tw[i]){A[i*4+k]=A[(i-tw[i])*4+k];continue;}const v=u[o+j++];A[i*4+k]=(z?mdZ(v):v)+(ra[i]>=0?A[ra[i]*4+k]:i?A[(i-1)*4+k]:0);}o+=U;}}
  return {n,ni,no,l1,c1,l2,q,nr,slot,sh,bi,bw,idx};}
// normale prevista dai triangoli attorno: deve dare gli stessi numeri di strumenti/comprimi-modelli.mjs
function mdPrevedi(q,I,ni,n){const N=new Float64Array(n*3);for(let i=0;i<ni;i+=3)for(let k=0;k<3;k++){const a=I[i+k]*3,b=I[i+(k+1)%3]*3,c=I[i+(k+2)%3]*3,x=q[b]-q[a],y=q[b+1]-q[a+1],z=q[b+2]-q[a+2],u=q[c]-q[a],v=q[c+1]-q[a+1],w=q[c+2]-q[a+2],l=(x*x+y*y+z*z)*(u*u+v*v+w*w);if(!l)continue;
    N[a]+=(y*w-z*v)/l;N[a+1]+=(z*u-x*w)/l;N[a+2]+=(x*v-y*u)/l;}
  const R=new Int8Array(n*4);for(let i=0;i<n;i++){const x=N[i*3],y=N[i*3+1],z=N[i*3+2],l=Math.sqrt(x*x+y*y+z*z);if(l){R[i*4]=Math.round(x/l*127);R[i*4+1]=Math.round(y/l*127);R[i*4+2]=Math.round(z/l*127);}}return R;}

/* ---------- forme pronte per la scheda grafica ----------
   Posizioni come prima; normali, ossa, pesi e colori occupano un quarto (stessi valori). Contorno e figura condividono i triangoli. */
const LOD={l:0,tutti:[],vicino:/dettaglio-pieno/.test(location.hash)};
function lodLega(r){const e={start:r[LOD.l][0],count:r[LOD.l][1],r};LOD.tutti.push(e);return e;}
function lodSciogli(e){const i=LOD.tutti.indexOf(e);if(i>=0)LOD.tutti.splice(i,1);}
function lodMetti(l){if(LOD.l===l)return;LOD.l=l;for(const e of LOD.tutti){const r=e.r[l];e.start=r[0];e.count=r[1];}}
function mdForma(j,gonfio,nome){const r=mdLeggi(j.m);if(nome)anatomia(r,nome,j.s,j.c&&j.c.scudo);const n=r.n,k=1/12000*(j.s||1),pos=new Float32Array(n*3),hp=new Float32Array(n*3);for(let i=0;i<n;i++){const t=gonfio(r,i);for(let c=0;c<3;c++){const v=pos[i*3+c]=r.q[i*3+c]/12000*(j.s||1);hp[i*3+c]=v+r.nr[i*4+c]/127*t;}}
  const A={pos:new THREE.BufferAttribute(pos,3),nor:new THREE.BufferAttribute(r.nr,4,true),idx:new THREE.BufferAttribute(r.idx,1)};if(r.bi){A.si=new THREE.BufferAttribute(r.bi,4);A.sw=new THREE.BufferAttribute(r.bw,4,true);}
  // livelli: 0 pieno, 1 in partita, 2 ombra in partita, 3 ombra da vicino
  const drM=lodLega([[0,r.ni],[r.ni,r.l1],[r.ni+r.l1,r.l2],[r.ni,r.l1]]),drH=lodLega([[0,r.no],[r.ni,r.c1],[r.ni,0],[0,0]]),hg=new THREE.BufferGeometry();
  hg.setAttribute('position',new THREE.BufferAttribute(hp,3));if(r.bi){hg.setAttribute('skinIndex',A.si);hg.setAttribute('skinWeight',A.sw);}hg.setIndex(A.idx);hg.drawRange=drH;hg.userData.keep=true;hg.userData.n=r.no;
  return {n,ni:r.ni,l1:r.l1,slot:r.slot,sh:r.sh,A,hg,drM,pal:j.c||{},col:new Map(),pos,si:r.bi};}
// colori: tavolozza × ombre (pochi valori diversi, quindi si calcolano una volta per materiale e ombra)
function mdColori(D,pal){const C=EVS.map(s=>new THREE.Color(pal[s]==null?0xff00ff:pal[s])),M_=EVS.map(s=>pal.mt&&pal.mt[s]!=null?pal.mt[s]:EVM[s]||0),H=THREE.DataUtils.toHalfFloat,T=new Uint16Array(EVS.length*256*3),ok=new Uint8Array(EVS.length*256),Mt=M_.map(m=>H(m)),c=new Uint16Array(D.n*4);
  for(let i=0;i<D.n;i++){const s=D.slot[i],t=s*256+D.sh[i],a=t*3;if(!ok[t]){ok[t]=1;const q=M_[s]===1?1:D.sh[i]/200;T[a]=H(C[s].r*q);T[a+1]=H(C[s].g*q);T[a+2]=H(C[s].b*q);}c[i*4]=T[a];c[i*4+1]=T[a+1];c[i*4+2]=T[a+2];c[i*4+3]=Mt[s];}
  const A=new THREE.Float16BufferAttribute(c,4);return A;}
function mdGeo(D,pal){const g=new THREE.BufferGeometry(),A=D.A;g.setAttribute('position',A.pos);g.setAttribute('normal',A.nor);if(A.si){g.setAttribute('skinIndex',A.si);g.setAttribute('skinWeight',A.sw);}if(pal)g.setAttribute('color',mdColori(D,pal));g.setIndex(A.idx);g.drawRange=D.drM;g.userData.keep=true;g.userData.n=D.ni;return g;}

/* ---------- quale livello serve: lo decide la grandezza a schermo, a ogni fotogramma ---------- */
{const rr=renderer.render,sm=renderer.shadowMap,rs=sm.render;let inGioco=false;
  renderer.render=function(sc,cam){inGioco=!LOD.vicino&&sc===scene&&cam===camera&&renderer.domElement.height/(2*Math.tan(camera.fov*Math.PI/360)*Math.max(1,camera.position.z-(G.state==='cine'?3.5:1)))<=LOD.px;if(sc===scene||sc.children.length>1)lodMetti(inGioco?1:0);return rr.apply(this,arguments);};
  sm.render=function(){if(LOD.vicino||!sm.autoUpdate&&!sm.needsUpdate)return rs.apply(this,arguments);const l=LOD.l;lodMetti(l?2:3);try{return rs.apply(this,arguments);}finally{lodMetti(l);}};}
LOD.px=46;   // punti per metro: sopra questa misura si usa la forma piena
