"""DIVA DELLA BRACE: skin del Lanciere riservata (eroi/lanciere3-4.bin). Personaggio originale di Flames Games, eroina adulta.
Si costruisce dentro Blender (basta numpy, che Blender ha già):
  - tutta insieme:  python3 diva.py <cartella json> <corpo di riferimento .npz>
  - dal vivo, un pezzo alla volta, nella finestra aperta:  exec del file con DIVA_VIVO=True, USC e RIF già definiti
Poi: node strumenti/comprimi-modelli.mjs <cartella json> eroi lanciere3
Il corpo di riferimento (assassino1 aperto: punti P, materiali S, ossa B, pesi W, triangoli I) dà solo i pesi delle ossa e le mani.
Le proporzioni sono già quelle finali: src/js/53b-anatomia.js non la risagoma.
"""
import sys,os
VIVO=bool(globals().get('DIVA_VIVO'))
if not VIVO:
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','oggetti')); USC,RIF=sys.argv[1:3]
import importlib,lib; importlib.reload(lib); from lib import *
from mathutils.kdtree import KDTree
PAL={'pelle':0xd89a72,'capelli':0xf2460e,'stoffa':0x211a24,'stoffa2':0xc9200f,'stoffa3':0xff7a16,'cuoio':0x1b141c,'cuoio2':0x8f120e,'acciaio':0xd8dbe6,'acciaio2':0x8a8ea0,
     'oro':0xffbe32,'scuro':0x1a0c10,'bianco':0xfff6ec,'iride':0xf08a12,'bocca':0xc21f32,'pelo':0xff8f1c,'gemma':0xffd23c,'lana':0xa81a0a,'osso':0xff2f78}
BUONE=set(); _fu=lib.fuori; lib.fuori=lambda W,F: F if id(F) in BUONE else _fu(W,F); TIENI=[]
def gia(p): F=p[1]; BUONE.add(id(F)); TIENI.append(F); return p
# ---------------------------------------------------------------- pesi delle ossa presi dal corpo che c'è già
R=np.load(RIF); rP,rB,rW,rI=R['P'],R['B'],R['W']/255.,R['I']; W17=np.zeros((len(rP),17))
for k in range(4): np.add.at(W17,(np.arange(len(rP)),rB[:,k]),rW[:,k])
ok=(W17[:,14:].sum(1)<.01)&~((W17[:,3]>.5)&(rP[:,2]<-.16)); KP=rP[ok]; KW=W17[ok]; KD=KDTree(len(KP))
for i,p in enumerate(KP): KD.insert(p,i)
KD.balance()
def pesi(W,k=10):
    B=np.zeros((len(W),17))
    for j,p in enumerate(W):
        t=0
        for _,i,d in KD.find_n(p,k): w=1/(d+.006)**2; B[j]+=KW[i]*w; t+=w
        B[j]/=t
    t=W[:,1]>1.70; B[t]=0; B[t,3]=1
    # collo: passaggio dolce tra petto e testa
    a=sm(W[:,1],1.60,1.70); c=(np.hypot(W[:,0],W[:,2])<.09)&(W[:,1]>1.58)&~t; B[c]=0; B[c,3]=a[c]; B[c,2]=1-a[c]
    return B/B.sum(1)[:,None]
def ossa_chioma(W):
    """la coda parte dalla testa e poi scende lungo le ossa del mantello: così ondeggia da sola"""
    B=np.zeros((len(W),17)); y=W[:,1]; t=sm(y,1.74,1.52)*sm(W[:,2],-.10,-.17); a=sm(y,1.40,1.22); b=sm(y,1.08,.92)
    B[:,3]=1-t; B[:,14]=t*(1-a); B[:,15]=t*a*(1-b); B[:,16]=t*a*b; return B
# ---------------------------------------------------------------- volumi fusi insieme
def cap(P,a,b,ra,rb,sx=1,sz=1):
    a,b=np.array(a,float),np.array(b,float); d=b-a; s=np.array([sx,1,sz]); h=np.clip(((P-a)@d)/(d@d),0,1); q=(P-a-h[...,None]*d)/s; return np.linalg.norm(q,axis=-1)-(ra+(rb-ra)*h)
def ell(P,c,r): r=np.array(r,float); q=(P-np.array(c))/r; k=np.linalg.norm(q,axis=-1); g=np.linalg.norm(q/r,axis=-1)+1e-9; return k*(k-1)/g
def un(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def via(a,b,k): return -un(-a,b,k)
def specX(P): X=P.copy(); X[...,0]=np.abs(X[...,0]); return X
s6,c6=math.sin(.6),math.cos(.6); DB=V3(s6,-c6,0); SP=V3(.2,1.505,-.005); GO=SP+DB*.34; PO=GO+DB*.32
def reticolo(f,lo,hi,h):
    """pelle di un volume: un punto per cella attraversata, un quadrato per spigolo attraversato, poi i punti si appoggiano sulla superficie"""
    A=[np.arange(lo[i],hi[i]+h,h) for i in range(3)]; G=np.stack(np.meshgrid(*A,indexing='ij'),-1); D=f(G); N=D.shape; neg=D<0
    S=np.zeros((N[0]-1,N[1]-1,N[2]-1,3)); C=np.zeros(S.shape[:3]); ang=[(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)]
    sl=lambda a:tuple(slice(a[q],N[q]-1+a[q]) for q in range(3))
    for a in ang:
        for q in range(3):
            if a[q]: continue
            b=list(a); b[q]=1; da,db=D[sl(a)],D[sl(b)]; m=(da<0)!=(db<0); t=np.where(m,da/np.where(m,da-db,1),0)
            for e in range(3): S[...,e]+=m*(a[e]+(t if e==q else 0))
            C+=m
    att=C>0; idx=-np.ones(C.shape,int); idx[att]=np.arange(att.sum()); ijk=np.argwhere(att); W=np.array(lo)+h*(ijk+S[att]/C[att][:,None]); F=[]
    for q in range(3):
        u,v=(q+1)%3,(q+2)%3; a=[slice(1,-1)]*3; a[q]=slice(0,N[q]-1); b=list(a); b[q]=slice(1,N[q]); m=neg[tuple(a)]!=neg[tuple(b)]; P=np.argwhere(m); o=np.ones(3,int); o[q]=0; P=P+o
        if not len(P): continue
        def I(du,dv): z=P.copy(); z[:,u]-=du; z[:,v]-=dv; return idx[z[:,0],z[:,1],z[:,2]]
        Q=np.stack([I(1,1),I(0,1),I(0,0),I(1,0)],1); g=neg[P[:,0],P[:,1],P[:,2]]; Q[~g]=Q[~g][:,::-1]; F.append(Q)
    F=np.vstack(F); e=h*.35
    for _ in range(3):
        d=f(W); g=np.stack([f(W+np.eye(3)[i]*e)-f(W-np.eye(3)[i]*e) for i in range(3)],1)/(2*e); W=W-g*(d/np.maximum((g*g).sum(1),.2))[:,None].clip(-h,h)
    return W,F
def alleggerisci(W,F,tri,liscio=1,simm=True):
    me=bpy.data.meshes.new('t'); me.from_pydata(W.tolist(),[],[tuple(int(i) for i in f) for f in F]); ob=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(ob)
    if liscio: m=ob.modifiers.new('l','SMOOTH'); m.factor=.5; m.iterations=liscio
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=min(1,tri/(sum(len(f)-2 for f in F))); m.use_collapse_triangulate=True; m.use_symmetry=simm
    W2,F2=lib._val(ob); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); T=[]
    for f in F2:
        for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1]))
    return W2,np.array(T)
def taglia(W,F,L,f,nuovo,solo=None):
    """divide i triangoli lungo f=0; dove f<0 la faccia prende l'etichetta nuova"""
    v=f(W); v=np.where(np.abs(v)<1e-6,1e-6,v); W=list(map(np.array,W)); oF=[];oL=[];E={}
    def me(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: t=v[a]/(v[a]-v[b]); E[k]=len(W); W.append(W[a]+(W[b]-W[a])*t)
        return E[k]
    for q,l in zip(F,L):
        if solo is not None and l not in solo: oF.append(tuple(q)); oL.append(l); continue
        n=[v[i]<0 for i in q]
        if all(n) or not any(n): oF.append(tuple(q)); oL.append(nuovo if n[0] else l); continue
        j=next(i for i in range(3) if n[i]!=n[(i+1)%3] and n[i]!=n[(i+2)%3]); a,b,c=q[j],q[(j+1)%3],q[(j+2)%3]; p,r=me(a,b),me(a,c); sa=nuovo if n[j] else l; sb=l if n[j] else nuovo
        oF+=[(a,p,r),(p,b,c),(p,c,r)]; oL+=[sa,sb,sb]
    return np.array(W),np.array(oF),np.array(oL,dtype=object)
def dist_poli(P2,Q):
    """distanza con segno da una sagoma chiusa (negativa dentro)"""
    Q=np.array(Q); A=Q; B=np.roll(Q,-1,0); d=np.full(len(P2),9.); dentro=np.zeros(len(P2),bool)
    for a,b in zip(A,B):
        e=b-a; w=P2-a; h=np.clip((w@e)/(e@e+1e-12),0,1); d=np.minimum(d,np.linalg.norm(w-h[:,None]*e,axis=1)); c=(a[1]>P2[:,1])!=(b[1]>P2[:,1]); x=a[0]+(P2[:,1]-a[1])/(b[1]-a[1]+1e-12)*(b[0]-a[0]); dentro^=c&(P2[:,0]<x)
    return np.where(dentro,-d,d)
def etich(F,s): return np.array([s]*len(F),dtype=object)
def aggiungi(W,F,L,osso,ol=True):
    for s in sorted(set(L)):
        f=F[L==s]; u,i=np.unique(f,return_inverse=True); i=i.reshape(f.shape); P_.add(gia((W[u],[tuple(int(x) for x in q) for q in i])),str(s),ol=ol,osso=osso)
def albero(W,F): return BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F])
def guscio(f,W,F,tieni,sp,tri_=None):
    """una stoffa: la superficie di f dove 'tieni'<0, con il suo rovescio e il bordo chiuso"""
    L=etich(F,'x'); W,F,L=taglia(W,F,L,tieni,'s'); F=F[L=='s']; u,i=np.unique(F,return_inverse=True); W=W[u]; F=i.reshape(-1,3)
    e=.002; n=np.stack([f(W+np.eye(3)[k]*e)-f(W-np.eye(3)[k]*e) for k in range(3)],1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; return W,F,n
def chiudi(W,F,n,sp,osso,fuori_,dentro_,orlo=None,r=.005):
    """aggiunge faccia esterna, rovescio e cordoncino sul bordo"""
    aggiungi(W,F,etich(F,fuori_) if isinstance(fuori_,str) else fuori_,osso); Wi=W-n*sp; aggiungi(Wi,F[:,::-1],etich(F,dentro_),osso,ol=False)
    E={}
    for t in F:
        for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
            if (b,a) in E: del E[(b,a)]
            else: E[(a,b)]=1
    nx={a:b for a,b in E}; giri=[]
    while nx:
        a=next(iter(nx)); g=[a]
        while g[-1] in nx: g.append(nx.pop(g[-1]))
        giri.append(g)
    for g in giri:
        if len(g)<8: continue
        P=(W-n*sp*.5)[g[:-1] if g[0]==g[-1] else g]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([P,P[:1]]),axis=0),axis=1))]; m=max(8,int(l[-1]/.020)); Q=np.vstack([P,P[:1]]); t=np.linspace(0,l[-1],m,endpoint=False); Q=np.stack([np.interp(t,l,Q[:,k]) for k in range(3)],1)
        for _ in range(2): Q=(np.roll(Q,1,0)+2*Q+np.roll(Q,-1,0))/4
        P_.add(tubo(Q,[r],5,chiuso=True,k=len(Q)),orlo or fuori_,osso=osso)
def fiamma(C,w,tappe,osso,ap=.34,n=8,k=22,su=None,ol=True):
    """ciocca o lingua di fuoco: una forma appuntita lungo una curva, con i colori che cambiano verso la punta"""
    P=cr(C,k); R_=cr(w,k)[:,0]; W,F=tubo(P,np.maximum(R_,.0012),n,k=k,flat=ap,su=su,tappi=False); F=[list(q) for q in F]; L=[]
    for q in F:
        r=min(q)//n; u=(r+.5)/(k-1)+(.032 if min(x%n for x in q if x//n==r)%2 else -.032); L.append(next(s for f,s in tappe if min(u,1)<=f))
    c0=len(W); W=np.vstack([W,P[:1],P[-1:]]); F+=[[(j+1)%n,j,c0] for j in range(n)]; L+=[tappe[0][1]]*n; F+=[[(k-1)*n+j,(k-1)*n+(j+1)%n,c0+1] for j in range(n)]; L+=[tappe[-1][1]]*n
    T=[];TL=[]
    for q,l in zip(F,L):
        for i in range(1,len(q)-1): T.append((q[0],q[i],q[i+1])); TL.append(l)
    T=np.array(T); v=W[T]; vol=np.einsum('ij,ij->i',v[:,0],np.cross(v[:,1],v[:,2])).sum()
    if vol<0: T=T[:,::-1]
    aggiungi(W,T,np.array(TL,dtype=object),osso,ol=ol)
FUOCO=[(.40,'capelli'),(.74,'pelo'),(1,'gemma')]; FUOCO2=[(.26,'lana'),(.62,'capelli'),(.86,'pelo'),(1,'gemma')]
P_=Pezzo('diva')
# ================================================================ forme
Y_=[.84,.90,.95,1.02,1.09,1.15,1.22,1.32,1.42,1.50,1.555,1.60,1.66]
def busto(X,g=0.):
    y=X[...,1]; f=lambda v:np.interp(y,Y_,v)
    rx=f([.148,.176,.178,.157,.130,.119,.125,.144,.158,.152,.108,.062,.048])+g; rz=f([.108,.116,.114,.100,.087,.081,.086,.098,.100,.086,.066,.052,.047])+g; cz=f([-.010,-.008,-.004,.004,.010,.013,.012,.004,-.004,-.012,-.014,-.010,-.004])
    k=np.sqrt((X[...,0]/rx)**2+((X[...,2]-cz)/rz)**2); d=(k-1)*np.minimum(rx,rz); d=np.maximum(d,np.maximum(y-1.67,.86-y))
    d=un(d,ell(X,(.068,1.372,.062),(.067+g,.064+g,.056+g)),.035); d=un(d,ell(X,(.078,.915,-.062),(.092+g,.090+g,.078+g)),.05)
    return un(d,cap(X,(.045,1.585,-.018),(.165,1.530,-.012),.030+g,.044+g),.05)
def braccia(X,g=0.):
    b=un(cap(X,SP+DB*.0,GO,.054+g,.041+g),ell(X,SP+V3(.004,-.010,0),(.062+g,.066+g,.062+g)),.03); b=un(b,cap(X,GO,PO,.041+g,.0285+g),.02); return un(b,ell(X,GO+DB*.085,(.043+g,.072+g,.043+g)),.03)
def corpo(P):
    X=specX(P); d=un(busto(X),braccia(X),.035)
    l=cap(X,(.092,.93,.0),(.098,.47,.008),.094,.052); l=un(l,cap(X,(.098,.47,.006),(.098,.12,-.012),.051,.034),.02); l=un(l,ell(X,(.098,.345,-.018),(.051,.105,.052)),.04); l=un(l,ell(X,(.098,.487,.024),(.040,.045,.036)),.03); d=un(d,l,.022)
    # stivale con la zeppa: il tallone sta in alto, la punta a terra
    p=cap(X,(.098,.112,-.034),(.101,.066,.060),.040,.036); p=un(p,cap(X,(.101,.066,.060),(.104,.052,.128),.038,.033),.02); return un(d,p,.03)
def testa(P):
    X=specX(P); d=ell(X,(0,1.830,-.016),(.103,.112,.120)); d=un(d,ell(X,(0,1.752,.030),(.074,.072,.076)),.05)      # cranio, viso
    d=un(d,ell(X,(0,1.699,.062),(.024,.020,.026)),.034); d=un(d,ell(X,(.052,1.772,.062),(.030,.024,.028)),.03)        # mento, zigomi
    d=via(d,ell(X,(.046,1.806,.122),(.034,.020,.026)),.022)                                                        # orbite
    d=un(d,cap(X,(0,1.806,.099),(0,1.768,.117),.0095,.0115),.018); d=un(d,ell(X,(.0095,1.765,.109),(.009,.0075,.010)),.008)   # naso
    d=un(d,ell(X,(0,1.7360,.0985),(.024,.0075,.0135)),.008); d=un(d,ell(X,(0,1.7265,.0975),(.020,.0075,.0130)),.008)   # labbra
    d=un(d,cap(X,(0,1.58,-.010),(0,1.74,-.014),.047,.046),.018); return np.maximum(d,1.625-X[...,1])
S={}
# ================================================================ passi: ognuno aggiunge i suoi pezzi
PASSI=[]
def passo(nome,vista):
    def w(f): PASSI.append((nome,vista,f)); return f
    return w
@passo('Corpo e stivali','corpo')
def _corpo():
    W,F=reticolo(corpo,(-.62,-.02,-.24),(.62,1.69,.24),.0100); W,F=alleggerisci(W,F,5400); S['BV']=albero(W,F); L=etich(F,'pelle'); ax=specX
    tb=lambda w:(ax(w)-SP)@DB
    # calzoni neri a vita alta; fiamme che salgono dagli stivali
    W,F,L=taglia(W,F,L,lambda w:np.maximum(w[:,1]-1.085-.020*np.cos(np.clip(w[:,0]/.14,-1,1)*PI)*(w[:,2]>0),ax(w)[:,0]-.24),'stoffa')
    def lingue(w,b,h,n,fa):
        a=np.arctan2(w[:,2],np.abs(w[:,0])-.098); u=(a/TAU*n+fa)%1; z=(np.floor(a/TAU*n+fa)%n); alt=h*(.62+.38*np.sin(z*2.4+1)); return w[:,1]-b-alt*(1-np.abs(2*u-1))**1.5
    gamba=lambda w:np.maximum(0,ax(w)[:,0]-.22)*9
    W,F,L=taglia(W,F,L,lambda w:lingue(w,.615,.215,7,.10)+gamba(w),'cuoio2',['stoffa']); W,F,L=taglia(W,F,L,lambda w:lingue(w,.595,.150,7,.10)+gamba(w),'stoffa3',['cuoio2']); W,F,L=taglia(W,F,L,lambda w:lingue(w,.575,.085,7,.10)+gamba(w),'gemma',['stoffa3'])
    W,F,L=taglia(W,F,L,lambda w:w[:,1]-.585,'stoffa2',['gemma','stoffa3','cuoio2','stoffa']); W,F,L=taglia(W,F,L,lambda w:np.maximum(np.maximum(w[:,1]-.12,.092-w[:,2]-.016*np.cos((ax(w)[:,0]-.103)*60)),ax(w)[:,0]-.3),'oro',['stoffa2']); W,F,L=taglia(W,F,L,lambda w:np.maximum(np.abs(w[:,2]-.002)-.010-.010*sm(w[:,1],.2,.45),np.maximum(.10-ax(w)[:,0],np.maximum(w[:,1]-.585,.12-w[:,1]))),'stoffa3',['stoffa2'])
    aggiungi(W,F,L,pesi); S['W']=W; S['F']=F
    # bordo dello stivale, suola, tacco d'oro, fibbie
    P_.due(anello(giro((.098,.588,.004),(0,1,0),.105)),'oro',osso=pesi)
    so=cr([(.000,-.074),(.026,-.062),(.031,-.02),(.033,.045),(.038,.100),(.030,.146),(.0,.160),(-.030,.146),(-.037,.100),(-.030,.045),(-.029,-.02),(-.025,-.062)],30)
    def zeppa(q): p,f=piastra([(x,z) for x,z in so],.022,.005,'xy'); W=np.c_[p[:,0]+.103,-p[:,2],p[:,1]]; W[:,1]+=.013+.052*sm(W[:,2],.055,-.03); return W,[g[::-1] for g in f]
    P_.due(zeppa(0),'oro',osso={13:1},osso2={10:1}); P_.due(tubo([(.101,.072,-.046),(.101,.038,-.052),(.101,.003,-.056)],[.023,.0135,.0155],10,k=5),'oro',osso={13:1},osso2={10:1})
    for y in (.150,.205): P_.due(anello(giro((.098,y,-.008),(0,1,0),.075,onda=lambda d:.010*d[0])),'cuoio2',osso=pesi); P_.due(muovi(scatola((0,0,0),(.010,.020,.022),.003),None,(.141,y+.008,-.006)),'oro',osso=pesi)
    # ginocchiera a goccia di brace
    P_.due(muovi(piastra(cr([(0,.052),(.030,.018),(.026,-.022),(0,-.052),(-.026,-.022),(-.030,.018),(0,.052)],26)[:-1],.010,.003,'xy',bomb=.010),euler(-.04),(.098,.492,.060)),'oro',osso=pesi); P_.due(sfera((.098,.490,.070),(.013,.018,.008),12,8),'gemma',osso=pesi)
def giro(c,asse,r0,n=26,su=.004,onda=None,T=None):
    """anello aderente al corpo: raggi dall'esterno verso l'asse"""
    asse=np.array(asse,float); B=base(asse); O=[]
    for i in range(n):
        a=TAU*i/n; d=B[:,0]*math.cos(a)+B[:,1]*math.sin(a); o=np.array(c)+asse*(onda(d) if onda else 0); h=(T or S['BV']).ray_cast(Vector(o+d*r0),Vector(-d)); O.append(np.array(h[0])+d*su if h[0] else o+d*r0*.5)
    return np.array(O)
anello=lambda C,r=.0075,fl=1.2,su=(0,1,0):tubo(C,[r],6,chiuso=True,k=len(C),flat=fl,su=su)
@passo('Top, cintura e gonna di fiamme','busto')
def _top():
    g=.006; f=lambda P:busto(specX(P),g)
    W,F=reticolo(f,(-.24,1.18,-.18),(.24,1.60,.20),.0110); W,F=alleggerisci(W,F,1500)
    scollo=lambda w:np.maximum(w[:,1]-(1.452-.055*np.exp(-(w[:,0]/.050)**2)+.10*np.exp(-((np.abs(w[:,0])-.112)/.026)**2)-.0*w[:,2]),1.268+.020*np.cos(np.clip(w[:,0]/.15,-1,1)*PI)*(w[:,2]>0)-w[:,1])
    W,F,n=guscio(f,W,F,scollo,.006); L=etich(F,'stoffa')
    fi=cr([(0,1.440),(.020,1.405),(.044,1.372),(.034,1.345),(.048,1.318),(.026,1.292),(0,1.284)],30); fi=np.vstack([fi,(fi*[-1,1])[::-1][1:-1]])
    d=lambda k,dy:(lambda w:np.maximum(dist_poli((w[:,:2]-[0,1.345+dy])/k+[0,1.345],fi)*k,-w[:,2]))
    for k,dy,s in ((1.,0,'stoffa2'),(.70,-.012,'stoffa3'),(.40,-.022,'gemma')): W,F,L=taglia(W,F,L,d(k,dy),s)
    e=.002; n=np.stack([f(W+np.eye(3)[k]*e)-f(W-np.eye(3)[k]*e) for k in range(3)],1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
    chiudi(W,F,n,.007,pesi,L,'scuro','oro',.0045)
    # cintura, fibbia a fiamma, catenella
    ci=giro((0,1.052,0),(0,1,0),.27,44,.005,lambda d:-.016*d[2]); P_.add(anello(ci,.0135,1.7),'cuoio2',osso=pesi); z=ci[:,2].max()
    fb=cr([(0,.056),(.018,.026),(.040,.030),(.034,-.010),(.020,-.036),(0,-.044),(-.020,-.036),(-.036,-.008),(-.030,.018),(-.014,.020),(0,.056)],44)[:-1]
    P_.add(muovi(piastra(fb,.012,.003,'xy',bomb=.006),None,(0,1.040,z+.006)),'oro',osso=pesi); P_.add(muovi(piastra(fb*.58,.010,.003,'xy',bomb=.006),None,(0,1.034,z+.015)),'gemma',osso=pesi)
    for s in (1,-1):
        a=giro((0,1.03,0),(0,1,0),.27,44,.010); q=[a[i] for i in range(44) if .05<a[i][0]*s<.17 and a[i][2]>-.02]; q=sorted(q,key=lambda p:p[0]*s); m=len(q); q=[p-V3(0,.050*math.sin(PI*i/(m-1)),-.004) for i,p in enumerate(q)]; P_.add(tubo(np.array(q),[.0045],6,k=14),'oro',osso=pesi)
    # lingue di fuoco dietro e sui fianchi: una gonna corta aperta davanti
    random.seed(7)
    for giro_,(n,l,w,r,tp) in enumerate(((13,.27,.052,.0,[(.34,'lana'),(.70,'stoffa2'),(1,'stoffa3')]),(12,.19,.046,.013,[(.40,'stoffa2'),(.76,'stoffa3'),(1,'gemma')]))):
        for i in range(n):
            a=lerp(-2.22,2.22,(i+.5*giro_+.0)/(n-1+.5*giro_)) ; a=a+PI; d=V3(math.sin(a),0,math.cos(a)); h=S['BV'].ray_cast(Vector(V3(0,1.042,0)+d*.3),Vector(-d)); p=np.array(h[0])+d*(.004+r); k=random.uniform(.84,1.14)*(1-.22*max(0,math.cos(a))); t=np.cross((0,1,0),d)*random.uniform(-.018,.018)
            fiamma([p,p+d*.040+V3(0,-l*k*.34,0),p+d*.056+V3(0,-l*k*.70,0)+t,p+d*.082+V3(0,-l*k,0)+t*2.2],[w*.80,w,w*.66,.002],tp,lambda Q:np.eye(17)[np.zeros(len(Q),int)],ap=.20,n=6,k=10,su=d)
@passo('Mani e bracciali','mani')
def _mani():
    s=rP[:,0]>0; q=((rP-GO)@DB)/.32; m=s&(W17[:,7]>.5)&(q>.84); t=rI[m[rI].all(1)]
    bm=bmesh.new(); u,i=np.unique(t,return_inverse=True); vs=[bm.verts.new(rP[k]) for k in u]
    for f in i.reshape(-1,3):
        try: bm.faces.new([vs[k] for k in f])
        except ValueError: pass
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.0004); W,F=da_bm(bm); c=PO+DB*.02; W=c+(W-c)*.90
    F=np.array([(f[0],f[j],f[j+1]) for f in F for j in range(1,len(f)-1)]); L=etich(F,'pelle'); W,F,L=taglia(W,F,L,lambda w:(w-PO)@DB-.062,'cuoio')
    for s_,o in ((1,7),(-1,5)): aggiungi(W*[s_,1,1],F if s_>0 else F[:,::-1],L,(lambda k:(lambda Q:np.eye(17)[np.full(len(Q),k)]))(o))
    for t,r,s in ((.205,.0052,'oro'),(.222,.0046,'gemma'),(.240,.0052,'oro'),(.292,.0070,'cuoio2')): P_.due(anello(giro(GO+DB*t,DB,.09,22,.0035),r,1.3,DB),s,osso=pesi)
@passo('Giacca corta con il colletto di fuoco','busto')
def _giacca():
    def f(P):
        X=specX(P); g=.017; t=(X-SP)@DB; b=braccia(X,g+.004); so=ell(X,SP+DB*.060+V3(-.004,.006,0),(.072,.096,.075)); b=un(b,so,.03); sb=ell(X,SP+DB*.245,(.058,.075,.060)); b=un(b,sb,.028); return un(busto(X,g),b,.035)
    W,F=reticolo(f,(-.50,1.14,-.22),(.50,1.66,.24),.0120); W,F=alleggerisci(W,F,3400); ax=specX; tb=lambda w:(ax(w)-SP)@DB
    def tieni(w):
        x=ax(w)[:,0]; y=w[:,1]; dav=sm(w[:,2],-.01,.035)
        ap=(.066+.030*sm(y,1.30,1.52)+.020*sm(y,1.27,1.21))*dav-x*1.                   # apertura davanti
        bas=1.232-.030*(1-dav)+.018*np.cos(x*42)*0-y                                    # orlo in vita
        bas=np.where(x>.19,-.1,bas); col=np.where(x<.12,y-1.578+.012*dav,-.1); man=tb(w)-.318
        return np.maximum.reduce([np.where(w[:,2]>-.02,np.where(y<1.60,ap,-.1),-.1),bas,col,man])
    W,F,n=guscio(f,W,F,tieni,.01); L=etich(F,'stoffa2')
    # fiamme arancioni sull'orlo della schiena e sulle maniche
    def fs(w,k):
        a=w[:,0]/.032+.5; u=a%1; z=np.floor(a); al=(.052+.034*np.sin(z*2.2+.8))*k; return np.maximum(w[:,1]-1.208-al*(1-np.abs(2*u-1))**1.35,ax(w)[:,0]-.185)
    def fm(w,k):
        d=ax(w)-SP; t=d@DB; q=d-t[:,None]*DB; a=np.arctan2(q[:,2],q@V3(c6,s6,0))/TAU*8+.3; u=a%1; z=np.floor(a)%8; al=(.060+.030*np.sin(z*2.6))*k; return np.maximum(.312-al*(1-np.abs(2*u-1))**1.35-t,.12-t)
    for q,k,s in ((fs,1.,'stoffa3'),(fm,1.,'stoffa3'),(fs,.5,'gemma'),(fm,.5,'gemma')): W,F,L=taglia(W,F,L,lambda w:q(w,k),s,['stoffa2','stoffa3'])
    e=.002; n=np.stack([f(W+np.eye(3)[k]*e)-f(W-np.eye(3)[k]*e) for k in range(3)],1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
    chiudi(W,F,n,.011,pesi,L,'cuoio2','oro',.0052)
    # colletto alto: lingue di fuoco che si aprono dietro la testa
    for i in range(11):
        a=lerp(-2.15,2.15,i/10)+PI; d=V3(math.sin(a),0,math.cos(a)); p=V3(d[0]*.104,1.556-.018*max(0,d[2]),d[2]*.080-.012); h=.105+.060*max(0,-d[2])+(.016 if i%2 else 0); w=.034
        fiamma([p-V3(0,.016,0),p+d*.022+V3(0,h*.38,0),p+d*.044+V3(0,h*.74,0),p+d*.052+V3(0,h,0)],[w*.8,w,w*.62,.002],[(.46,'stoffa2'),(.78,'stoffa3'),(1,'gemma')],lambda Q:np.eye(17)[np.full(len(Q),2)],ap=.26,n=6,k=9,su=d)
    for s in (1,-1):           # spille d'oro sul petto
        h=albero(W,F).ray_cast(Vector((s*.118,1.452,.5)),Vector((0,0,-1)))
        if h[0]: B=base(np.array(h[1])); P_.add(muovi(gemma_((0,0,0),(.016,.020,.010),6),B,np.array(h[0])+np.array(h[1])*.004),'gemma',osso=pesi); P_.add(muovi(toro((0,0,0),.019,.0045,'z',18,6,sz=1.25),B,np.array(h[0])+np.array(h[1])*.002),'oro',osso=pesi)
T3={3:1}
@passo('Viso','viso')
def _viso():
    W,F=reticolo(testa,(-.13,1.61,-.16),(.13,1.96,.16),.0058); W,F=alleggerisci(W,F,3800,liscio=1); S['BT']=albero(W,F); L=etich(F,'pelle'); ax=specX
    fr=lambda w:-w[:,2]+.03
    # occhi: sagoma a mandorla con l'angolo esterno alzato, trucco scuro, iride d'ambra
    def curva(p): return cr(p,40)
    occ=curva([(.0205,1.7985),(.030,1.8085),(.046,1.8135),(.063,1.8120),(.0735,1.8085),(.066,1.7990),(.049,1.7930),(.032,1.7940),(.0205,1.7985)])[:-1]
    tru=curva([(.0165,1.7975),(.027,1.8110),(.045,1.8180),(.064,1.8190),(.090,1.8240),(.0745,1.8050),(.066,1.7975),(.049,1.7915),(.031,1.7925),(.0165,1.7975)])[:-1]
    omb=curva([(.020,1.805),(.028,1.822),(.047,1.829),(.070,1.829),(.092,1.830),(.078,1.812),(.060,1.812),(.040,1.810),(.020,1.805)])[:-1]
    p2=lambda Q:(lambda w:np.maximum(dist_poli(ax(w)[:,:2],Q),fr(w)))
    W,F,L=taglia(W,F,L,p2(omb),'stoffa3'); W,F,L=taglia(W,F,L,p2(tru),'scuro'); W,F,L=taglia(W,F,L,p2(occ),'bianco')
    for a in np.arange(.022,.074,.0042): W,F,L=taglia(W,F,L,lambda w:ax(w)[:,0]-a,'bianco',['bianco'])
    for a in np.arange(1.7945,1.8135,.0040): W,F,L=taglia(W,F,L,lambda w:w[:,1]-a,'bianco',['bianco'])
    cer=lambda cx,cy,r,k=1.:(lambda w:np.maximum(np.hypot(ax(w)[:,0]-cx,(w[:,1]-cy)/k)-r,fr(w)))
    W,F,L=taglia(W,F,L,cer(.0465,1.8040,.0112,1.08),'lana',['bianco']); W,F,L=taglia(W,F,L,cer(.0465,1.8035,.0092,1.08),'iride',['lana']); W,F,L=taglia(W,F,L,cer(.0465,1.8040,.0047,1.2),'scuro',['iride'])
    W,F,L=taglia(W,F,L,lambda w:np.maximum(np.hypot(w[:,0]-np.sign(w[:,0])*.0465+.0040,w[:,1]-1.8080)-.0030,fr(w)),'bianco',['iride','scuro','lana'])
    # labbra
    su=curva([(0,1.7395),(.007,1.7425),(.016,1.7395),(.0285,1.7345),(.016,1.7318),(0,1.7312)]); lb=np.vstack([su,(su*[-1,1])[::-1][1:-1]]); gi=curva([(0,1.7312),(.014,1.7318),(.0285,1.7345),(.020,1.7245),(.009,1.7200),(0,1.7195)]); lg=np.vstack([gi,(gi*[-1,1])[::-1][1:-1]])
    W,F,L=taglia(W,F,L,lambda w:np.maximum(np.minimum(dist_poli(w[:,:2],lb),dist_poli(w[:,:2],lg)),fr(w)),'bocca',['pelle'])
    for a in np.arange(-.027,.028,.006): W,F,L=taglia(W,F,L,lambda w:w[:,0]-a,'bocca',['bocca'])
    W,F,L=taglia(W,F,L,lambda w:np.maximum(np.maximum(np.abs(w[:,1]-1.7316-.0026*(w[:,0]/.0285)**2-.0012*np.sign(w[:,0])*(np.abs(w[:,0])>.012))-.0009,np.abs(w[:,0])-.0275),fr(w)),'cuoio2',['bocca'])
    aggiungi(W,F,L,pesi)
    def su_viso(x,y,k=0): h=S['BT'].ray_cast(Vector((x,y,.5)),Vector((0,0,-1))); return np.array(h[0])+np.array(h[1])*k
    P_.due(tubo([su_viso(x,y,.0015) for x,y in ((.0195,1.8290),(.036,1.8375),(.056,1.8415),(.080,1.8360))],[.0030,.0044,.0038,.0010],6,k=12,flat=.6,su=(0,0,1)),'lana',osso=T3)
    P_.add(sfera(su_viso(.0335,1.7275,.0006),(.0022,.0022,.0014),8,5),'scuro',osso=T3,ol=False)                    # neo
    # orecchie e cerchi a goccia di fuoco
    P_.due(muovi(scolpisci([sfera((0,0,0),(.011,.028,.018),12,8)],.004,140,1),euler(0,.25,.10),(.103,1.793,-.012)),'pelle',osso=T3)
    P_.due(muovi(toro((0,0,0),.0235,.0036,'x',22,6,sz=1.0),None,(.114,1.742,-.008)),'oro',osso=T3); P_.due(muovi(piastra(cr([(0,.024),(.009,.004),(.007,-.010),(0,-.015),(-.007,-.010),(-.009,.004),(0,.024)],18)[:-1],.006,.002,'xy'),euler(0,PI/2),(.115,1.738,-.008)),'gemma',osso=T3)
    # collarino
    P_.add(anello(giro((0,1.640,-.012),(0,1,0),.09,24,.003,T=S['BT']),.0078,1.5),'cuoio2',osso=pesi); P_.add(muovi(gemma_((0,0,0),(.012,.015,.008),6),None,(0,1.634,.041)),'gemma',osso=pesi)
    # microfono da palco
    g=[S['BT'].ray_cast(Vector((.3,y,z)),Vector((-1,0,0))) for y,z in ((1.792,.004),(1.768,.030),(1.744,.056))]; pt=[np.array(h[0])+np.array(h[1])*.007 for h in g]+[su_viso(.052,1.726,.010),su_viso(.036,1.718,.014)]
    P_.add(tubo(pt,[.0030],6,k=16),'scuro',osso=T3); P_.add(sfera(pt[-1],(.0085,.0075,.0075),10,7),'scuro',osso=T3); P_.add(toro(pt[-1]+V3(.005,0,0),.0075,.0018,'x',14,5),'oro',osso=T3)
@passo('Capelli di fuoco','chioma')
def _capelli():
    # calotta tirata indietro, con le righe del pettine
    f=lambda P:ell(P,(0,1.832,-.020),(.113,.122,.129))-.0022*np.sin(np.arctan2(P[...,0],P[...,1]-1.80)*26)*sm(P[...,2],-.14,-.02)
    W,F=reticolo(f,(-.14,1.69,-.17),(.14,1.97,.14),.0075); W,F=alleggerisci(W,F,2000,liscio=0)
    att=lambda w:np.maximum(w[:,2]-(.088+.0*w[:,1]-(np.abs(w[:,0])/.105)**2*.060)*1.-9*np.maximum(0,w[:,1]-1.868-.018*(np.abs(w[:,0])/.07)),(1.745+.030*sm(w[:,2],-.05,.03)+.030*sm(w[:,2],-.12,-.06)*0)-w[:,1])
    W,F,L=taglia(W,F,etich(F,'x'),att,'capelli'); F=F[L=='capelli']; L=L[L=='capelli']; W,F,L=taglia(W,F,L,lambda w:-(w[:,2]-.026),'lana'); aggiungi(W,F,L,lambda Q:np.eye(17)[np.full(len(Q),3)]); t3=lambda Q:np.eye(17)[np.full(len(Q),3)]
    # ciuffi sulla fronte e ciocche davanti alle orecchie
    CC=V3(0,1.832,-.020); RR=V3(.113,.122,.129)
    def sul(az,al,k): az,al=math.radians(az),math.radians(al); d=V3(math.sin(az)*math.cos(al),math.sin(al),math.cos(az)*math.cos(al)); return CC+d*RR*k        # az: giro, al: altezza, k: distanza
    for C,w in (([sul(14,66,1.02),sul(34,50,1.12),sul(54,34,1.15),sul(68,14,1.12),sul(74,-4,1.10),sul(66,-20,1.16)],[.016,.027,.028,.022,.013,.0015]),
                ([sul(10,62,1.03),sul(-14,50,1.15),sul(-38,38,1.17),sul(-58,20,1.14),sul(-70,0,1.12),sul(-64,-16,1.18)],[.016,.028,.030,.023,.013,.0015]),
                ([sul(6,60,1.05),sul(-2,44,1.17),sul(-20,30,1.20),sul(-36,18,1.24)],[.013,.022,.016,.0015]),([sul(16,60,1.04),sul(24,44,1.16),sul(36,30,1.19),sul(48,20,1.24)],[.012,.019,.014,.0015])): fiamma(C,w,FUOCO2,t3,ap=.42,n=6,k=12,su=np.array(C[1])-CC)
    for s in (1,-1): fiamma([(s*.104,1.858,.034),(s*.120,1.800,.048),(s*.112,1.735,.056),(s*.126,1.680,.060),(s*.118,1.632,.074)],[.013,.018,.015,.010,.0015],FUOCO2,t3,ap=.5,n=6,k=12)
    # elastico d'oro e coda alta: fiamme che salgono e poi ricadono sulla schiena
    N0=V3(0,1.930,-.098); asse=V3(0,.62,-.78); P_.add(muovi(toro((0,0,0),.036,.0105,'z',22,8),base(asse),N0+asse*.016),'oro',osso=T3); P_.add(muovi(gemma_((0,0,0),(.012,.015,.010),6),base(V3(0,.9,.4)),N0+asse*.016+V3(0,.044,.020)),'gemma',osso=T3)
    random.seed(12)
    def ciocca(a,l,w,al,ap_,cur,tp=FUOCO):
        x=math.sin(a); z=math.cos(a); p=N0+V3(x*.016,0,0)
        C=[p,p+V3(x*.030,al*.80,-.070-z*.012),p+V3(x*.085,al*.62,-.150-z*.034),p+V3(x*.125,al*.2-l*.30,-.200-z*.044),p+V3(x*.135+cur*.3,-l*.62,-.185-z*.050),p+V3(x*.110+cur,-l*.88,-.165-z*.044),p+V3(x*.10+cur*1.9,-l,-.205-z*.060)]
        fiamma(C,[w*.45,w*.86,w,w*.98,w*.82,w*.50,.002],tp,ossa_chioma,ap=ap_,n=6,k=17,su=(1,0,0) if abs(x)<.5 else (0,0,1))
    for i,(a,l,w) in enumerate(((-1.35,.62,.046),(-.95,.74,.052),(-.50,.86,.056),(0,.95,.060),(.50,.88,.056),(.95,.76,.052),(1.35,.60,.046),(2.2,.70,.046),(-2.2,.72,.046),(3.14,.80,.050))): ciocca(a,l,w,.085+.012*math.cos(a*2),.62,random.uniform(-.045,.045),FUOCO if i%3 else [(.30,'lana'),(.62,'capelli'),(.86,'pelo'),(1,'gemma')])
    for a,l,w,al in ((-.7,.40,.034,.125),(.7,.43,.034,.120),(0,.52,.036,.140),(-1.5,.36,.030,.10),(1.5,.34,.030,.105)): ciocca(a,l,w,al,.6,random.uniform(-.05,.05),[(.30,'capelli'),(.62,'pelo'),(1,'gemma')])
@passo('Occhiali a cuore','viso')
def _occhiali():
    cu=cr([(0,-.030),(.020,-.010),(.032,.010),(.026,.026),(.012,.027),(0,.015),(-.012,.027),(-.026,.026),(-.032,.010),(-.020,-.010),(0,-.030)],40)[:-1]; t3=T3
    for s in (1,-1):
        n=V3(s*.26,.86,.50); B=base(n)@euler(0,0,-s*.10); c=V3(s*.044,1.968,.036); P_.add(muovi(piastra(cu*.94,.006,.002,'xy',bomb=.004),B,c),'osso',osso=t3); P_.add(muovi(tubo(np.c_[cu,np.zeros(len(cu))],[.0052],6,chiuso=True,k=len(cu)),B,c),'oro',osso=t3)
        P_.add(muovi(piastra(np.array([(-.016,.016),(-.008,.019),(-.016,.002),(-.021,.006)]),.003,.0008,'xy'),B,c+n/np.linalg.norm(n)*.0062),'bianco',osso=t3,ol=False)
        P_.add(tubo([c+B@V3(s*.030,.010,0),(s*.116,1.925,-.004),(s*.122,1.868,-.040)],[.0044,.0040,.0030],6,k=10),'oro',osso=t3)
    P_.add(tubo([(-.014,1.975,.040),(0,1.980,.044),(.014,1.975,.040)],[.0042],6,k=6),'oro',osso=t3)
# ================================================================ uscita
def esci():
    ob=P_.oggetto(pal=PAL); bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00008); bm.to_mesh(ob.data); bm.free(); ob.data.set_sharp_from_angle(angle=math.radians(50))
    j,nv,nt=esporta(ob,True,.12,{'c':PAL,'disegno':1})
    with open(os.path.join(USC,'lanciere3-3.json'),'w') as f: json.dump(j,f)
    return ob,nv,nt
if not VIVO:
    import time
    for n,_,f in PASSI: t=time.time(); k=len(P_.p); f(); print(n,sum(len(q)-2 for p in P_.p[k:] for q in p[1]),'triangoli',round(time.time()-t,1),'s')
    ob,nv,nt=esci(); print('punti',nv,'triangoli',nt)
