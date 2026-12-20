"""FALENA: skin dell'Assassino riservata (eroi/assassino3-4.bin). Personaggio originale di Flames Games.
Uso: python3 falena.py <cartella json> <corpo di riferimento .npz>   poi   node strumenti/comprimi-modelli.mjs <cartella json> eroi assassino3
Il corpo di riferimento (assassino1 aperto: punti P, materiali S, ossa B, pesi W, triangoli I) dà solo i pesi delle ossa e le mani.
"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','oggetti'))
import lib; from lib import *
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
USC,RIF=sys.argv[1:3]
PAL={'pelle':0xd8b090,'capelli':0x1a1a20,'stoffa':0x25252d,'stoffa2':0x3a3a45,'stoffa3':0xb0141e,'cuoio':0x17171d,'cuoio2':0x5e0f16,'acciaio':0xc0c6d4,'acciaio2':0x7a8094,
     'oro':0x8e1620,'scuro':0x0b0b0f,'bianco':0xffd6d2,'iride':0xff1c26,'bocca':0xc09178,'pelo':0x3a3a45,'gemma':0xff1c26,'lana':0x2d2d36,'osso':0xe6dcc6}
# le facce già orientate non si toccano
BUONE=set(); _fu=lib.fuori; lib.fuori=lambda W,F: F if id(F) in BUONE else _fu(W,F); TIENI=[]
def gia(p): F=p[1]; BUONE.add(id(F)); TIENI.append(F); return p
# ---------------------------------------------------------------- pesi delle ossa presi dal corpo che c'è già
R=np.load(RIF); rP,rB,rW,rS,rI=R['P'],R['B'],R['W']/255.,R['S'],R['I']; W17=np.zeros((len(rP),17))
for k in range(4): np.add.at(W17,(np.arange(len(rP)),rB[:,k]),rW[:,k])
ok=(W17[:,14:].sum(1)<.01)&~((W17[:,3]>.5)&(rP[:,2]<-.16)); KD=cKDTree(rP[ok]); KW=W17[ok]
def pesi(W,k=10):
    d,i=KD.query(W,k=k); w=1/(d+.006)**2; w/=w.sum(1)[:,None]; B=(KW[i]*w[:,:,None]).sum(1)
    # braccio e gamba di un lato non prendono mai l'altro; la testa è rigida
    B[W[:,0]>.03][:, [4,5]]=0
    t=W[:,1]>1.70; B[t]=0; B[t,3]=1
    return B/B.sum(1)[:,None]
def ossa_mantello(W):
    B=np.zeros((len(W),17)); y=W[:,1]; a=sm(y,1.40,1.18); b=sm(y,1.08,.90); c=sm(y,1.50,1.60)
    B[:,2]=c; B[:,14]=(1-c)*(1-a); B[:,15]=(1-c)*a*(1-b); B[:,16]=(1-c)*a*b; return B
# ---------------------------------------------------------------- corpo: volumi fusi insieme
def cap(P,a,b,ra,rb,sx=1,sz=1):
    a,b=np.array(a),np.array(b); d=b-a; s=np.array([sx,1,sz]); h=np.clip(((P-a)@d)/(d@d),0,1); q=(P-a-h[...,None]*d)/s; return np.linalg.norm(q,axis=-1)-(ra+(rb-ra)*h)
def ell(P,c,r): r=np.array(r); q=(P-np.array(c))/r; k=np.linalg.norm(q,axis=-1); return (k-1)*r.min()
def un(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
s6,c6=math.sin(.6),math.cos(.6)
SP=V3(.2,1.505,-.005); GO=SP+V3(s6,-c6,0)*.34; PO=GO+V3(s6,-c6,0)*.32; DB=V3(s6,-c6,0)
def braccio(t): return SP+DB*.34*t if t<=1 else GO+DB*.32*(t-1)
def corpo(P):
    X=P.copy(); X[...,0]=np.abs(X[...,0])
    # busto: sezioni a ellisse lungo l'altezza
    y=X[...,1]; f=lambda pts:np.interp(y,[p[0] for p in pts],[p[1] for p in pts])
    rx=f([(.84,.150),(.93,.176),(1.02,.176),(1.12,.158),(1.22,.164),(1.34,.180),(1.45,.182),(1.53,.150),(1.60,.085),(1.66,.060)])
    rz=f([(.84,.105),(.93,.128),(1.02,.126),(1.12,.112),(1.22,.118),(1.34,.134),(1.45,.130),(1.53,.104),(1.60,.070),(1.66,.058)])
    cz=f([(.84,-.004),(1.0,.0),(1.34,.004),(1.50,-.010),(1.66,-.004)])
    k=np.sqrt((X[...,0]/rx)**2+((X[...,2]-cz)/rz)**2); d=(k-1)*np.minimum(rx,rz); d=np.maximum(d,np.maximum(y-1.67,.86-y))
    d=un(d,ell(X,(.078,1.405,.076),(.095,.072,.062)),.045)            # pettorali
    d=un(d,ell(X,(.075,.90,-.050),(.092,.095,.085)),.05)              # glutei
    d=un(d,cap(X,(.0,1.60,-.004),(0,1.72,.0),.060,.056),.03)          # collo
    d=un(d,cap(X,(.05,1.60,-.03),(.17,1.535,-.02),.040,.050),.05)     # trapezio
    # braccia
    d=un(d,ell(X,SP+V3(.004,-.004,0),(.082,.082,.080)),.04)
    b=cap(X,SP+DB*.02,GO,.070,.056); b=un(b,ell(X,SP+DB*.17+V3(0,0,.018),(.058,.085,.058)),.04); b=un(b,cap(X,GO,PO+DB*.0,.056,.041),.02); b=un(b,ell(X,GO+DB*.09,(.060,.080,.060)),.03)
    d=un(d,b,.035)
    # gambe
    l=cap(X,(.094,.93,.002),(.098,.47,.004),.098,.066); l=un(l,cap(X,(.098,.47,.0),(.098,.08,-.008),.066,.048),.02); l=un(l,ell(X,(.098,.34,-.030),(.062,.110,.062)),.04); l=un(l,ell(X,(.098,.485,.026),(.050,.050,.046)),.03)
    d=un(d,l,.022)
    # piede
    p=cap(X,(.098,.052,-.045),(.106,.042,.115),.050,.044); p=un(p,ell(X,(.107,.036,.128),(.050,.040,.056)),.02); p=np.maximum(p,-X[...,1]-.003); d=un(d,p,.03)
    return d
def testa(P):
    X=P.copy(); X[...,0]=np.abs(X[...,0]); d=ell(X,(0,1.822,-.012),(.108,.116,.124)); d=un(d,ell(X,(0,1.738,.034),(.078,.082,.078)),.05); d=un(d,cap(X,(0,1.60,-.004),(0,1.74,-.006),.058,.058),.02)
    d=un(d,ell(X,(0,1.765,.108),(.016,.030,.022)),.03)                 # accenno di naso sotto la maschera
    return np.maximum(d,1.655-X[...,1])
def reticolo(f,lo,hi,h):
    A=[np.arange(lo[i],hi[i]+h,h) for i in range(3)]; G=np.stack(np.meshgrid(*A,indexing='ij'),-1); D=f(G); W,F,_,_=marching_cubes(D,0,spacing=(h,)*3); W=W+np.array(lo)
    v=W[F]; n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); c=v.mean(1); e=.004; g=f((c+n/np.linalg.norm(n,axis=1)[:,None].clip(1e-9)*e))-f(c); 
    if np.median(g)<0: F=F[:,::-1]
    return W,F
def alleggerisci(W,F,tri):
    me=bpy.data.meshes.new('t'); me.from_pydata(W.tolist(),[],[tuple(int(i) for i in f) for f in F]); ob=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(ob)
    m=ob.modifiers.new('l','SMOOTH'); m.factor=.5; m.iterations=2; m=ob.modifiers.new('d','DECIMATE'); m.ratio=min(1,tri/len(F)); m.use_collapse_triangulate=True; m.use_symmetry=True
    W2,F2=lib._val(ob); bpy.data.objects.remove(ob); return W2,np.array([f for f in F2 if len(f)==3])
def taglia(W,F,L,f,nuovo,solo=None):
    """divide i triangoli lungo f=0; dove f<0 la faccia prende l'etichetta nuova"""
    v=f(W); W=list(map(np.array,W)); oF=[];oL=[];E={}
    v=np.where(np.abs(v)<1e-6,1e-6,v)
    def me(a,b):
        k=(min(a,b),max(a,b)); 
        if k not in E: t=v[a]/(v[a]-v[b]); E[k]=len(W); W.append(W[a]+(W[b]-W[a])*t)
        return E[k]
    for q,l in zip(F,L):
        if solo is not None and l not in solo: oF.append(tuple(q)); oL.append(l); continue
        n=[v[i]<0 for i in q]
        if all(n) or not any(n): oF.append(tuple(q)); oL.append(nuovo if n[0] else l); continue
        j=next(i for i in range(3) if n[i]!=n[(i+1)%3] and n[i]!=n[(i+2)%3]); a,b,c=q[j],q[(j+1)%3],q[(j+2)%3]; p,r=me(a,b),me(a,c); sa=nuovo if n[j] else l; sb=l if n[j] else nuovo
        oF+=[(a,p,r),(p,b,c),(p,c,r)]; oL+=[sa,sb,sb]
    return np.array(W),np.array(oF),np.array(oL)
def dist_poli(P2,Q):
    """distanza con segno da una sagoma chiusa (negativa dentro)"""
    Q=np.array(Q); A=Q; B=np.roll(Q,-1,0); d=np.full(len(P2),9.); dentro=np.zeros(len(P2),bool)
    for a,b in zip(A,B):
        e=b-a; w=P2-a; h=np.clip((w@e)/(e@e+1e-12),0,1); d=np.minimum(d,np.linalg.norm(w-h[:,None]*e,axis=1)); c=(a[1]>P2[:,1])!=(b[1]>P2[:,1]); x=a[0]+(P2[:,1]-a[1])/(b[1]-a[1]+1e-12)*(b[0]-a[0]); dentro^=c&(P2[:,0]<x)
    return np.where(dentro,-d,d)
def aggiungi(P_,W,F,L,osso,ol=True):
    for s in sorted(set(L)):
        f=F[L==s]; u,i=np.unique(f,return_inverse=True); i=i.reshape(f.shape); P_.add(gia((W[u],[tuple(int(x) for x in q) for q in i])),str(s),ol=ol,osso=osso)
P_=Pezzo('falena')
# ---------------------------------------------------------------- tuta
W,F=reticolo(corpo,(-.64,-.02,-.26),(.64,1.74,.26),.0085); W,F=alleggerisci(W,F,7600); L=np.array(['stoffa']*len(F),dtype=object)
def ax(W): s=np.abs(W[:,0]); return np.c_[s,W[:,1],W[:,2]]
# il disegno sul petto: una falena ad ali aperte
mezza=cr([(0,1.60),(.060,1.585),(.125,1.545),(.152,1.485),(.146,1.425),(.094,1.370),(.108,1.325),(.112,1.265),(.076,1.205),(.044,1.205),(.026,1.13),(0,1.075)],60)
PETTO=np.vstack([mezza,(mezza*[-1,1])[::-1][1:-1]])
W,F,L=taglia(W,F,L,lambda w:np.maximum(dist_poli(w[:,:2],PETTO),-w[:,2]+.01),'stoffa2')
tb=lambda w:(ax(w)-SP)@DB; rb=lambda w:np.linalg.norm(ax(w)-SP-tb(w)[:,None]*DB,axis=1)
W,F,L=taglia(W,F,L,lambda w:np.maximum(rb(w)-.12,.445-tb(w)-.035*np.cos(np.arctan2(w[:,2],.001+np.abs((ax(w)-SP)@V3(c6,s6,0))))),'cuoio',['stoffa'])      # guanti lunghi, orlo a punta
W,F,L=taglia(W,F,L,lambda w:w[:,1]-.395-.045*sm(w[:,2],.0,.06)*(1-sm(np.abs(ax(w)[:,0]-.098),.0,.06)),'cuoio',['stoffa'])                                     # stivali
W,F,L=taglia(W,F,L,lambda w:np.maximum(np.abs(w[:,2]+.004)-.020-.016*sm(w[:,1],.55,.95),np.maximum(-ax(w)[:,0]+.12,np.maximum(w[:,1]-.97,.47-w[:,1]))),'stoffa2',['stoffa'])   # striscia sui fianchi
tuta=(W,F); aggiungi(P_,W,F,L,pesi)
BV=BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F])
def davanti(x,y,su=.0,verso=1):
    h=BV.ray_cast(Vector((x,y,.5*verso)),Vector((0,0,-verso))); return np.array(h[0])+np.array(h[1])*su if h[0] else None
# cordoncino rosso scuro lungo il disegno
bordo=[davanti(x,y,.002) for x,y in cr(np.vstack([PETTO,PETTO[:1]]),120)]; bordo=[b for b in bordo if b is not None and b[2]>.0 and b[1]<1.57]
i0=max(range(len(bordo)),key=lambda i:np.linalg.norm(bordo[i]-bordo[i-1])); bordo=bordo[i0:]+bordo[:i0]
P_.add(tubo(np.array(bordo),[.0055],6,k=len(bordo)),'oro',osso=pesi)
def giro(c,asse,r0,n=26,su=.004,onda=None):
    """anello aderente al corpo: raggi dall'esterno verso l'asse"""
    asse=np.array(asse,float); B=base(asse); O=[]
    for i in range(n):
        a=TAU*i/n; d=B[:,0]*math.cos(a)+B[:,1]*math.sin(a); o=np.array(c)+asse*(onda(d) if onda else 0); h=BV.ray_cast(Vector(o+d*r0),Vector(-d)); O.append(np.array(h[0])+d*su if h[0] else o+d*r0*.5)
    return np.array(O)
anello=lambda C,r,fl=1.,su=(0,1,0):tubo(C,[r],8,chiuso=True,k=len(C),flat=fl,su=su)
for q in (giro(SP+DB*.445,DB,.12,onda=lambda d:-.035*d[2]),giro(SP+DB*.600,DB,.12,su=.009)): P_.due(anello(q,.0085,1.3,DB),'oro',osso=pesi)
P_.due(anello(giro((.098,.395,-.006),(0,1,0),.093,onda=lambda d:.045*max(0,d[2])),.0095,1.3),'oro',osso=pesi)
P_.due(anello(giro((.098,.105,-.004),(0,1,0),.085),.007,1.2),'cuoio2',osso=pesi)
# cintura con fibbia rossa e due tasche
ci=giro((0,1.035,0),(0,1,0),.27,40,.006,lambda d:-.014*d[2]); P_.add(anello(ci,.013,1.7),'cuoio2',osso=pesi)
z=ci[:,2].max(); P_.add(muovi(tornio([(.0,-.004),(.030,-.004),(.036,.004),(.030,.012),(.022,.014)],20,asse='z'),t=(0,1.022,z+.004),s=(1.25,1,1)),'oro',osso=pesi); P_.add(sfera((0,1.022,z+.014),(.026,.020,.012),16,8),'gemma',osso=pesi)
for s in (1,-1): P_.add(muovi(scatola((0,0,0),(.052,.062,.030),.009),euler(0,s*.95,0),(s*.150,1.012,.088)),'cuoio',osso=pesi); P_.add(muovi(scatola((0,0,0),(.056,.022,.034),.007),euler(0,s*.95,0),(s*.151,1.036,.089)),'cuoio2',osso=pesi)
# foderi degli stiletti sulle cosce
P_.due(muovi(scatola((0,0,0),(.020,.150,.040),.008),euler(0,0,.06),(.201,.79,.012)),'cuoio',osso={11:1},osso2={8:1})
for y in (.835,.75): P_.due(anello(giro((.098,y,.002),(0,1,0),.0925+.02,su=.005),.0065,1.6),'cuoio2',osso=pesi)
# ---------------------------------------------------------------- mani del corpo di riferimento
def mani():
    s=rP[:,0]>0; q=(rP-SP)@DB/.34-1; q=((rP-GO)@DB)/.32; m=s&(W17[:,7]>.5)&(q>.80); t=rI[m[rI].all(1)]; W=rP; 
    bm=bmesh.new(); u,i=np.unique(t,return_inverse=True); vs=[bm.verts.new(W[k]) for k in u]
    for f in i.reshape(-1,3):
        try: bm.faces.new([vs[k] for k in f])
        except ValueError: pass
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.0004); return da_bm(bm)
P_.due(mani(),'cuoio',osso={7:1},osso2={5:1})
# ---------------------------------------------------------------- testa: maschera intera
W,F=reticolo(testa,(-.15,1.64,-.17),(.15,1.96,.17),.0060); W,F=alleggerisci(W,F,2600); L=np.array(['stoffa']*len(F),dtype=object)
vis=cr([(0,1.868),(.030,1.892),(.066,1.888),(.092,1.850),(.092,1.800),(.066,1.748),(.030,1.700),(0,1.672)],50); VISO=np.vstack([vis,(vis*[-1,1])[::-1][1:-1]])
W,F,L=taglia(W,F,L,lambda w:np.maximum(dist_poli(w[:,:2],VISO),-w[:,2]+.0),'stoffa2')
aggiungi(P_,W,F,L,pesi); BT=BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F])
def viso(x,y,su=0): h=BT.ray_cast(Vector((x,y,.5)),Vector((0,0,-1))); return (np.array(h[0])+np.array(h[1])*su,np.array(h[1])) if h[0] else (None,None)
b=[viso(x,y,.001)[0] for x,y in cr(np.vstack([VISO,VISO[:1]]),80)[:-1]]; P_.add(anello(np.array(b),.0050),'oro',osso={3:1})
# occhi grandi, tondi e un po' inclinati
p,n=viso(.047,1.812); n=n/np.linalg.norm(n); n=n*.6+V3(.25,.02,.75)*.4; Bo=base(n)@euler(0,0,-.35)
P_.due(muovi(sfera((0,0,0),(.031,.039,.016),18,10),Bo,p+n*.001),'gemma',osso={3:1})
P_.due(muovi(toro((0,0,0),.0345,.0062,'z',28,8,sx=1,sz=1.22),Bo,p+n*.002),'scuro',osso={3:1})
P_.due(muovi(sfera((0,0,0),(.0075,.0095,.004),10,6),Bo,p+n*.0155+V3(-.010,.014,0)),'bianco',osso={3:1},ol=False)
# antenne piumate
AN=cr([(.034,1.905,.060),(.052,1.965,.078),(.098,2.035,.082),(.160,2.078,.060),(.215,2.085,.030)],22)
P_.due(tubo(AN,[.0085,.0065,.0035],8,k=22),'oro',osso={3:1}); T=np.gradient(AN,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
mb=[]
for i in range(4,22): u=(i-4)/17; N=np.cross(T[i],(0,0,1)); N/=np.linalg.norm(N); l=(.034*math.sin(PI*min(1,.16+u*.86))**.8+.003); mb.append([AN[i]-N*l+V3(0,0,-.002),AN[i]+V3(0,0,.003),AN[i]+N*l+V3(0,0,-.002),AN[i]+V3(0,0,-.004)])
P_.due(griglia(np.array(mb),True),'pelo',osso={3:1})
for i in range(4,22):
    u=(i-4)/17; l=.050*math.sin(PI*min(1,.16+u*.86))**.8+.006; N=np.cross(T[i],(0,0,1)); N/=np.linalg.norm(N)
    for s in (1,-1):
        d=N*s*.82+T[i]*.57; P_.due(tubo([AN[i],AN[i]+d*l*.55+V3(0,0,.004),AN[i]+d*l],[.0050,.0042,.0012],3,k=2,flat=.75),'lana',osso={3:1},ol=False)
# ---------------------------------------------------------------- collare di peluria
random.seed(4)
def ciuffo(p,d,l,w,su):
    d=d/np.linalg.norm(d); g=V3(0,-1,0); P=[p,p+d*l*.45+g*l*.10,p+d*l*.80+g*l*.45,p+d*l*.95+g*l*.85]; return tubo(P,[w*.75,w,w*.62,.002],6,k=5,flat=1.0,su=su)
for R_,n,l,w,y0,fa in ((.092,15,.115,.026,1.572,0),(.078,13,.100,.025,1.612,.5),(.064,11,.072,.021,1.648,0)):
    for i in range(n):
        a=TAU*(i+fa)/n; r=random.uniform(.88,1.14); dav=max(0,math.cos(a)); p=V3(math.sin(a)*R_*1.15,y0-.020*dav,math.cos(a)*R_-.004)
        P_.add(ciuffo(p,V3(math.sin(a)*1.05,.18,math.cos(a)),l*r*(1+.22*dav),w*r,(math.cos(a),0,-math.sin(a))),'lana',osso={2:1})
# ---------------------------------------------------------------- mantello: due ali
def ala():
    nu,nv=30,34; G=np.zeros((nv,nu,3)); UV=np.zeros((nv,nu,2))
    # bordo esterno e orlo: ala davanti grande, ala dietro più tonda
    est=cr([(.195,1.565),(.265,1.46),(.345,1.33),(.415,1.18),(.432,1.07),(.392,1.00),(.345,.985),(.345,.93),(.318,.845),(.255,.785)],nv); inn=cr([(.012,1.565),(.014,1.46),(.016,1.33),(.020,1.20),(.026,1.08),(.034,.99),(.048,.91),(.075,.85),(.115,.81),(.170,.785)],nv)
    for i in range(nv):
        for j in range(nu):
            u=j/(nu-1); p=inn[i]+(est[i]-inn[i])*u; v=(1.565-p[1])/.78; pie=.016*math.cos(u*TAU*2.5)*v
            G[i,j]=(p[0],p[1],-.128-.085*v+.060*u*u*(1-.2*v)+pie-.018*(1-v)*math.sin(PI*u)); UV[i,j]=(u,v)
    return G,UV
G,UV=ala(); W,F=griglia(G); F=np.array([t for a,b,c,d in F for t in ((a,b,c),(a,c,d))]); nn=np.cross(W[F[:,1]]-W[F[:,0]],W[F[:,2]]-W[F[:,0]]).mean(0)
if nn[2]>0: F=F[:,::-1]                                   # faccia esterna: guarda indietro
gi=lambda n,k:sorted(set(list(range(0,n,k))+[n-1])); GI=G[gi(34,2)][:,gi(30,4)]; WI,FI=griglia(GI); FI=np.array([t for a,b,c,d in FI for t in ((a,b,c),(a,c,d))])
if nn[2]>0: FI=FI[:,::-1]
bx=np.vstack([G[0],G[1:,-1],G[-1,::-1][1:],G[::-1,0][1:-1]])
q2=lambda w,c,r,k=1.:np.sqrt((w[:,0]-c[0])**2+((w[:,1]-c[1])/k)**2)-r
orlo=lambda w:-dist_poli(w[:,:2],bx[:,:2])                 # quanto si è dentro il bordo
L=np.array(['stoffa3']*len(F),dtype=object)
def onde(w): a=np.arctan2(w[:,1]-1.2,w[:,0]-.1); return .006*np.sin(a*26)
bassa=lambda w:w[:,1]-1.50
W1,F1,L1=taglia(W,F,L,lambda w:np.maximum(np.abs(orlo(w)-.052+onde(w))-.015,bassa(w)),'stoffa2')
W1,F1,L1=taglia(W1,F1,L1,lambda w:np.maximum(orlo(w)-.016,bassa(w)),'oro')
oc=(.285,1.165); ob2=(.205,.925)
for c,r in ((oc,.064),(ob2,.044)):
    for rr,s in ((r,'stoffa2'),(r*.78,'scuro'),(r*.60,'gemma'),(r*.26,'scuro')): W1,F1,L1=taglia(W1,F1,L1,lambda w:q2(w,c,rr,1.12),s)
for s in (1,-1):
    w=W1*[s,1,1]; f=F1 if s>0 else F1[:,::-1]; aggiungi(P_,w,f,L1,ossa_mantello)
    w=(WI+[0,0,.007])*[s,1,1]; f=FI[:,::-1] if s>0 else FI; aggiungi(P_,w,f,np.array(['cuoio2']*len(f),dtype=object),ossa_mantello)
    P_.add(tubo((bx+[0,0,.0035])*[s,1,1],[.0062],5,chiuso=True,k=len(bx)),'oro',osso=ossa_mantello)
# ---------------------------------------------------------------- uscita
ob=P_.oggetto(pal=PAL); bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00008); bm.to_mesh(ob.data); bm.free(); ob.data.set_sharp_from_angle(angle=math.radians(48))
j,nv,nt=esporta(ob,True,.12,{'c':PAL,'disegno':1}); json.dump(j,open(os.path.join(USC,'assassino3-3.json'),'w')); print('punti',nv,'triangoli',nt)
from collections import Counter; print(sorted([(sum(len(f)-2 for f in q[1]),SLOT[q[2]]) for q in P_.p],reverse=True)[:14])
