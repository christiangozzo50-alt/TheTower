# banco delle proposte: corpi veri degli eroi + pezzi nuovi, in posa, salvati per la pagina di scelta
import sys,os,pickle,json,struct,math
sys.path.insert(0,'/home/claude/repo/TheTower/modelli/oggetti')
from lib import *
CORPI=pickle.load(open('/home/claude/cl/corpi.pkl','rb'))
OSSI=['bacino','busto','petto','testa','braccio_dx','avambraccio_dx','braccio_sx','avambraccio_sx','coscia_dx','gamba_dx','piede_dx','coscia_sx','gamba_sx','piede_sx','mantello_1','mantello_2','mantello_3']
OI={k:i for i,k in enumerate(OSSI)}; PADRE=[-1,0,1,2,2,4,2,6,0,8,9,0,11,12,2,14,15]
def T4(x,y,z): M=np.eye(4); M[:3,3]=(x,y,z); return M
def R4(x=0,y=0,z=0): M=np.eye(4); M[:3,:3]=euler(x,y,z); return M
A_=.60
LOC=[T4(0,.95,0),T4(0,0,0),T4(0,.6,0),T4(0,.225,0)]+[None]*13
for s,i in ((-1,4),(1,6)): LOC[i]=T4(s*.2,-.045,-.005); LOC[i+1]=T4(0,-.34,0)
for s,i in ((-1,8),(1,11)): LOC[i]=T4(s*.098,0,0); LOC[i+1]=T4(0,-.48,0); LOC[i+2]=T4(0,-.43,0)
LOC[14]=T4(0,.07,-.118); LOC[15]=LOC[16]=T4(0,-.32,0)
def mondo(rot):
    G=[None]*17
    for i in range(17): G[i]=(G[PADRE[i]] if PADRE[i]>=0 else np.eye(4))@LOC[i]@rot.get(i,np.eye(4))
    return G
RIP=mondo({4:R4(0,0,-A_),6:R4(0,0,A_)}); RINV=[np.linalg.inv(M) for M in RIP]
def posa_(**k):
    """k: osso=(x,y,z) in radianti. braccia: x negativo = avanti, z = apertura"""
    rot={4:R4(0,0,-.22),6:R4(0,0,.22)}
    for n,v in k.items():
        if n=='giu': continue
        rot[OI[n]]=R4(*v)
    G=mondo(rot); d=k.get('giu',0)
    if d:
        for M in G: M[1,3]-=d
    return G
def corpo(P,n,via=(),cambia=None,testa=None,solo=None,tri=1.,parte=None,gonna=True):
    """aggiunge il corpo dell'eroe n; via = materiali da togliere; testa = prende la testa di un altro eroe"""
    def metti(n,f):
        c=CORPI[n]; v=c['v']; b=c['b']['bacino'][0]; W=np.c_[v[:,0]-b[0],v[:,2],-(v[:,1]-b[1])]; w=np.zeros((len(W),17)); 
        for i,g in enumerate(c['g']): w[:,OI[g]]=c['w'][:,i]
        w/=w.sum(1)[:,None]+1e-9; dom=w.argmax(1); t=c['t'][:,[0,1,2]]
        for mi,(mn,_) in enumerate(c['mats']):
            q=t[c['m']==mi]; q=q[f(mn,dom[q].min(1),dom[q].max(1),W[q].mean(1))] if len(q) else q
            if not len(q): continue
            u,inv=np.unique(q.ravel(),return_inverse=True); P.p.append((W[u],inv.reshape(-1,3),SI[(cambia or {}).get(mn,mn)],True,w[u],-1))
    def ok(mn,a,b,c):
        m=np.full(len(a),mn not in via and (solo is None or mn in solo))&((a!=3) if testa else np.ones(len(a),bool)); g=np.isin(a,(0,8,9,10,11,12,13))
        if parte=='su': m&=~(g&(c[:,1]<1.03))
        if parte=='giu': m&=g&(c[:,1]<1.10)
        if not gonna and mn in('stoffa','stoffa3','cuoio2'): m&=~((c[:,1]<1.0)&g)
        return m
    metti(n,ok)
    if testa: metti(testa,lambda mn,a,b,c:(a==3)&np.full(len(a),mn not in via))
def O(k): return OI[k] if isinstance(k,str) else k
def pelle_vesti(W,gonna=True):
    """pesi per un vestito: spina dorsale in alto, gambe sotto la vita"""
    b=np.zeros((len(W),17)); y=W[:,1]; s=sm(y,1.15,1.42); b[:,2]=s; b[:,1]=1-s; g=sm(-y,-.98,-.80)*(.75 if gonna else 1); L=sm(-W[:,0],-.05,.05)
    for i in range(17): b[:,i]*=1-g
    b[:,8]+=g*L; b[:,11]+=g*(1-L); return b
def normali(W,T,ang):
    fn=np.cross(W[T[:,1]]-W[T[:,0]],W[T[:,2]]-W[T[:,0]]); l=np.linalg.norm(fn,axis=1); ok=l>1e-12; T=T[ok]; fn=fn[ok]; fu=fn/l[ok][:,None]
    if ang<0:
        # corpo: normali lisce anche attraverso i tagli tra un materiale e l'altro
        vn=np.zeros_like(W); 
        for k in range(3): np.add.at(vn,T[:,k],fn)
        return W,T,vn/(np.linalg.norm(vn,axis=1)[:,None]+1e-12)
    cs=math.cos(math.radians(ang)); adj=[[] for _ in W]
    for i,t in enumerate(T):
        for v in t: adj[v].append(i)
    VP=[];VN=[];key={};out=np.zeros_like(T)
    for i,t in enumerate(T):
        for k in range(3):
            v=t[k]; a=adj[v]; n=fn[a][(fu[a]@fu[i])>cs].sum(0); n/=np.linalg.norm(n)+1e-12; q=(v,*np.round(n*12).astype(int)); j=key.get(q)
            if j is None: j=key[q]=len(VP); VP.append(W[v]); VN.append(n)
            out[i,k]=j
    return np.array(VP),out,np.array(VN)
DR=[]
for i in range(12): y=(i+.5)/12; a=i*2.39996; r=math.sqrt(1-y*y); DR.append((math.cos(a)*r,math.sin(a)*r,y))
PAL0=dict(pelle=0xe0a988,capelli=0x3a2a20,stoffa=0x7a3a30,stoffa2=0x3a4a5a,stoffa3=0xb87a4a,cuoio=0x5a3a28,cuoio2=0x3a2820,acciaio=0x9aa2ae,acciaio2=0x4a505c,oro=0xd9a544,scuro=0x1c1c24,bianco=0xf0ece0,iride=0x4a7ab0,bocca=0x8a3a34,pelo=0x8a6a4a,gemma=0xffb45a,lana=0xe4dcc8,osso=0xe0d4b4)
MET=dict(acciaio=.8,acciaio2=.6,oro=.8); EM=dict(gemma=.85)
def salva(nome,P,pal=None,posa=None,met=None,em=None,scala=1.,cart=None):
    VP=[];VN=[];VS=[];I=[];o=0; G=posa if posa is not None else RIP; M=np.array([G[i]@RINV[i] for i in range(17)]); corpi=[]
    for W,F,sl,ol,os_,an in P.p:
        W=np.array(W,float)
        T=np.array([(f[0],f[k],f[k+1]) for f in (F if an<0 else fuori(W,F)) for k in range(1,len(f)-1)],int) if not (isinstance(F,np.ndarray)) else F
        if os_ is not None:
            b=os_(W) if callable(os_) else os_ if isinstance(os_,np.ndarray) else None
            if b is None:
                b=np.zeros((len(W),17))
                for k,w in (os_.items() if isinstance(os_,dict) else [(os_,1.)]): b[:,O(k)]=w
            H=np.c_[W,np.ones(len(W))]; W=np.einsum('vb,bij,vj->vi',b,M,H)[:,:3]
        W2,T2,N2=normali(W,T,an); VP.append(W2);VN.append(N2);VS.append(np.full(len(W2),sl));I.append(T2+o);
        if an<0: corpi.append((o,len(W2)))
        o+=len(W2)
    V=np.vstack(VP)*scala;N=np.vstack(VN);S=np.concatenate(VS);T=np.vstack(I)
    if corpi:   # i tagli tra materiali del corpo: stessa normale nei punti coincidenti
        ix=np.concatenate([np.arange(a,a+n) for a,n in corpi]); k=np.round(V[ix]*4000).astype(int); u,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); s=np.zeros((len(u),3)); np.add.at(s,inv,N[ix]); s/=np.linalg.norm(s,axis=1)[:,None]+1e-12; N[ix]=s[inv]
    bv=BVHTree.FromPolygons([Vector(p) for p in V],[tuple(map(int,t)) for t in T]); H=max(np.ptp(V[:,1]),1.); R=.13*H/1.9
    AO=np.zeros(len(V))
    for i in range(len(V)):
        if not N[i].any(): continue
        B=base(N[i],(0,1,0) if abs(N[i][1])<.9 else (1,0,0)); p=Vector(V[i]+N[i]*.004*H); h=0
        for d in DR:
            q=bv.ray_cast(p,Vector(B@np.array(d)),R)
            if q[0] is not None: h+=1-.5*q[3]/R
        AO[i]=1-h/len(DR)
    pl=dict(PAL0,**(pal or {})); m=dict(MET,**(met or {})); e=dict(EM,**(em or {})); s=np.abs(V).max()/32000; n=len(V)
    J=json.dumps(dict(n=n,t=len(T),s=float(s),i32=n>65535,pal=[pl[k] for k in SLOT],met=[m.get(k,0) for k in SLOT],em=[e.get(k,0) for k in SLOT])).encode()
    b=struct.pack('<I',len(J))+J; al=lambda b,k:b+b'\0'*(-len(b)%k)
    b=al(b,4)+np.round(V/s).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+S.astype('u1').tobytes()+np.clip(AO*255,0,255).astype('u1').tobytes(); b=al(b,4)+T.astype('<u4' if n>65535 else '<u2').tobytes()
    os.makedirs('/home/claude/cl/m',exist_ok=True); open(f'/home/claude/cl/m/{nome}.bin','wb').write(b); return n,len(T),len(b)
