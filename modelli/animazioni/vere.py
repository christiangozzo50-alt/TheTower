"""Movimenti catturati da attori (Mixamo) portati sullo scheletro del gioco.
python3 vere.py <cartella npz> [eroe...]  -> eroi/anim_<eroe>-4.bin
I file npz vengono da estrai.py (fuori dal repository: gli originali di Mixamo NON vanno mai pubblicati, solo i .bin cotti).
Ogni colpo e' (movimento, fotogramma dell'impatto): carica, colpo e ritorno finiscono esattamente nei tempi del gioco, quindi portata e danni non cambiano.
Dove manca il movimento per un'arma (lancia, pugnali, pugni, arco) il corpo e' vero e le braccia restano quelle disegnate per quell'arma ('mani')."""
import sys,os,importlib,numpy as np,math
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
import motore as m,speciali
from motore import Rx,Ry,Rz,N,arto,quat,POS,PADRE
from scipy.spatial.transform import Rotation as Ro,Slerp
NOMI=['Hips','Spine','Spine1','Spine2','Neck','Head','RightShoulder','RightArm','RightForeArm','RightHand','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightUpLeg','RightLeg','RightFoot','RightToeBase','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase']
I={n:i for i,n in enumerate(NOMI)};D={}
DIR=None
# da braccio in giu' (gioco) a braccio aperto (attore)
AD,AS=Rz(-math.pi/2),Rz(math.pi/2)
LAMA=np.stack([[0,-1.,0],[0,0,-1.],[1.,0,0]],1)            # la lama esce dalla parte del pollice, il filo dalla parte delle nocche
ARCO=np.stack([[0,-1.,0],[0,0,1.],[-1.,0,0]],1)            # l'arco: i flettenti lungo il pollice, la freccia dove punta il braccio
OS=[('Hips',None),('Spine1',None),('Spine2',None),('Head',None),('RightArm',AD),('RightForeArm',AD),('RightHand',LAMA),('LeftArm',AS),('LeftForeArm',AS),('LeftHand',AS),('RightUpLeg',None),('RightLeg',None),('RightFoot',None),('LeftUpLeg',None),('LeftLeg',None),('LeftFoot',None)]
class Mov:
    """un movimento: orientamento nel mondo delle 16 ossa, bacino e caviglie, gia' in misura per l'eroe"""
    def __init__(s,k):
        sp=k.startswith('<');z=np.load('%s/%s.npz'%(DIR,k.lstrip('<')));M,R=z['M'],z['R']
        if sp:   # allo specchio: l'attore tira con l'arco nella sinistra, l'eroe lo tiene nella destra
            X=np.diag([-1.,1,1,1]);c=[I[n.replace('Right','@').replace('Left','Right').replace('@','Left')] for n in NOMI];M=(X@M@X)[:,c];R=(X@R@X)[c]
        s.fps=float(z['fps']);s.n=len(M);un=lambda A:A/np.linalg.norm(A,axis=-2,keepdims=True)
        s.W=[]
        for n,A in OS:
            i=I[n];d=un(M[:,i,:3,:3])@np.linalg.inv(un(R[i,:3,:3]));s.W.append(d@(np.eye(3) if A is None else A))
        if sp:s.W[6]=s.W[6]@LAMA.T@ARCO
        s.W=np.array(s.W);hr=R[0,1,3];s.sc=.95/hr;s.h=M[:,0,:3,3]*s.sc;s.p=[M[:,I[f],:3,3]*s.sc for f in('RightFoot','LeftFoot')];s.alt=[R[I[f],1,3]*s.sc for f in('RightFoot','LeftFoot')]
        s.pun=[M[:,I[f],1,3]*s.sc-R[I[f],1,3]*s.sc for f in('RightToeBase','LeftToeBase')];s.sl=[Slerp(np.arange(s.n),Ro.from_matrix(w)) for w in s.W]
        for i in(0,1):s.p[i][:,1]+=.05-s.alt[i]
    def a(s,t):
        t=float(np.clip(t,0,s.n-1));i=min(int(t),s.n-2);k=t-i;L=lambda v:v[i]*(1-k)+v[i+1]*k
        return dict(W=[q(t).as_matrix() for q in s.sl],h=L(s.h).copy(),p=[L(s.p[0]).copy(),L(s.p[1]).copy()])
def mov(k):
    if k not in D:D[k]=Mov(k)
    return D[k]
def _rv(x,y,me,i):   # sfumatura che non cambia verso a meta' strada
    v=Ro.from_matrix(y@x.T).as_rotvec();l=np.linalg.norm(v)
    if me is not None:
        if i in me and l>1.6 and np.dot(v,me[i])<0:v=v*(1-2*math.pi/l)
        me[i]=v
    return v
def mischia(a,b,k,me=None):
    if me is not None and 0<k<1:
        W=[Ro.from_rotvec(_rv(x,y,me,i)*k).as_matrix()@x for i,(x,y) in enumerate(zip(a['W'],b['W']))];return dict(W=W,h=a['h']*(1-k)+b['h']*k,p=[a['p'][i]*(1-k)+b['p'][i]*k for i in(0,1)])
    if k<=0:return dict(a)
    if k>=1:return {**b,'mani':None,'corda':0}
    W=[Slerp([0,1],Ro.from_matrix([x,y]))(k).as_matrix() for x,y in zip(a['W'],b['W'])];return dict(W=W,h=a['h']*(1-k)+b['h']*k,p=[a['p'][i]*(1-k)+b['p'][i]*k for i in(0,1)])
def dolce(x):x=min(1,max(0,x));return x*x*(3-2*x)
def verso(st,k,v,t=.35):
    v=N(v)
    if st is not None:
        if k in st:v=N(st[k]*(1-t)+v*t)
        st[k]=v
    return v
def rollio(st,k,W2,z,lim=1.5):
    """giro dell'avambraccio: segue quello voluto ma senza mai saltare dall'altra parte"""
    d=W2.T@z;l=math.hypot(d[0],d[2]);w=math.atan2(d[0],d[2]);o=st.get(k,0) if st is not None else 0
    if st is not None and k in st:e=(w-o+math.pi)%(2*math.pi)-math.pi;g=o+max(-.30,min(.30,e*min(1,l*1.4)*.5))
    else:g=w
    g=max(-lim,min(lim,g))
    if st is not None:st[k]=g
    return g
def posa(s,due=0,dg=0,terra=True,piedi=True,st=None):
    """da orientamenti nel mondo a rotazioni locali; gambe e seconda mano con IK"""
    W=[w.copy() for w in s['W']];O=s['h'].copy();q=[None]*16
    P=[p.copy() for p in s['p']]
    if piedi:
        if terra:   # i colpi a terra restano a terra, anche se l'attore salta
            g=max(0,min(P[0][1],P[1][1])-.06);O[1]-=g
            for i in(0,1):P[i][1]=max(P[i][1]-g,.05)
        for _ in range(3):
            for i,g in enumerate((-1,1)):
                hp=O+W[0]@np.array([g*.098,0,0]);o=P[i]-hp;r=math.hypot(o[0],o[2]);v=math.sqrt(max(.02,.906**2-min(r,.88)**2));e=-o[1]-v
                if e>0 and terra and P[i][1]<.10:O[1]-=e
    q[0]=W[0];q[1]=W[0].T@W[1];q[2]=W[1].T@W[2];q[3]=W[2].T@W[3];C=W[2];CH=O+W[1]@np.array([0,.6,0])
    q[4]=C.T@W[4];q[5]=W[4].T@W[5];q[6]=W[5].T@W[6]
    SA=CH+C@np.array(POS[4]);HA=SA+W[4]@np.array([0,-.34,0])+W[5]@np.array([0,-.32,0])
    if s.get('mani'):   # l'arma va dove andava prima, qualunque cosa faccia il busto: stessa mano e stessa direzione nel mondo, gomiti con IK
        L=s['mani'];A0=L[0];A1=A0@L[1];A2=A1@L[2];ch=A1@np.array([0,.6,0]);R=[]
        for i,g in((4,-1),(7,1)):
            sh=ch+A2@np.array(POS[i]);u=A2@L[i];f=u@L[i+1];R.append((sh,sh+u@np.array([0,-.34,0])+f@np.array([0,-.32,0]),f@L[i+2],u))
        vA,vB=R[0][1]-R[0][0],R[1][1]-R[0][1];HA=SA+vA;SB=CH+C@np.array(POS[7]);HB=HA+vB if np.linalg.norm(HA+vB-SB)<.72 else SB+(R[1][1]-R[1][0])
        for i,S,H,r in((4,SA,HA,R[0]),(7,SB,HB,R[1])):
            a,b,W2,f=arto(C,S,H,.34,.32,verso(st,('p',i),r[3]@np.array([0,-1.,0])*.6+C@np.array([.25 if i==7 else -.25,-.6,-.5])),-1)
            gg=rollio(st,('g',i),W2,(r[2]@(L[i+2].T))[:,2]);q[i]=a;q[i+1]=b@Ry(gg);q[i+2]=(W2@Ry(gg)).T@r[2]
    elif s.get('corda',0)>.01:   # la mano della corda sta davvero sulla corda
        S=CH+C@np.array(POS[7]);co=s['corda'];T=HA+W[6]@np.array([0,0,-.40-.24*co]);H0=S+W[7]@np.array([0,-.34,0])+W[8]@np.array([0,-.32,0]);T=H0+(T-H0)*min(1,co*3)
        polo=verso(st,'pb',W[7]@np.array([0,-1.,0]));a,b,W2,f=arto(C,S,T,.34,.32,polo,-1);q[7]=a;q[8]=b;q[9]=np.eye(3)
    elif due>.01:
        S=CH+C@np.array(POS[7]);v=W[6]@np.array([0,-1.,0]);T=None
        for x in np.linspace(1,min(1,.13/max(abs(dg),1e-3)),16):
            T=HA+v*dg*x
            if np.linalg.norm(T-S)<.652:break
        polo=(W[7]@np.array([0,-.34,0]));fin=polo+W[8]@np.array([0,-.32,0]);polo=verso(st,'pb',polo-fin*np.dot(polo,fin)/max(1e-6,np.dot(fin,fin))+C@np.array([.12,-.22,-.16]))
        a,b,W2,f=arto(C,S,T,.34,.32,polo,-1);q[7]=a;q[8]=b;q[9]=np.eye(3)
    else:q[7]=C.T@W[7];q[8]=W[7].T@W[8];q[9]=np.eye(3)
    for i,(g,b) in enumerate(((-1,10),(1,13))):
        if piedi:
            S=O+W[0]@np.array([g*.098,0,0]);polo=W[b][:,2]*.5+W[b+1][:,2]*.5;a,k,W2,f=arto(W[0],S,P[i],.48,.43,polo,1);q[b]=a;q[b+1]=k;q[b+2]=W2.T@W[b+2]
        else:q[b]=W[0].T@W[b];q[b+1]=W[b].T@W[b+1];q[b+2]=W[b+1].T@W[b+2]
    return np.array([quat(x) for x in q]),O-np.array([0,.95,0])
class Vera:
    def __init__(s,nome,tempi,Q,P,ciclo=False):s.nome=nome;s.tempi=list(tempi);s.ciclo=ciclo;s.Q=np.array(Q);s.P=np.array(P);s.dur=sum(tempi) if not ciclo else tempi[0]
    def cuoci(s):
        Q=s.Q.copy()
        for i in range(1,len(Q)):
            for b in range(16):
                if np.dot(Q[i,b],Q[i-1,b])<0:Q[i,b]*=-1
        return Q,s.P
def spalma(Q,lim=62,giri=40):
    """uno scatto di spalla, gomito o polso si distribuisce sui fotogrammi vicini; mano e arma restano orientate dove devono"""
    Q=np.array(Q);n=len(Q)
    def mo(Q):
        W=[None]*16
        for i in range(10):r=Ro.from_quat(Q[:,i]);W[i]=r if PADRE[i]<0 else W[PADRE[i]]*r
        return W
    W0=mo(Q)
    def filtra(b):
        for _ in range(giri):
            for i in range(1,n):
                if np.dot(Q[i,b],Q[i-1,b])<0:Q[i,b]*=-1
            d=2*np.degrees(np.arccos(np.clip((Q[1:,b]*Q[:-1,b]).sum(-1),-1,1)))
            if d.max()<=lim:break
            j=int(d.argmax());p=Q[:,b].copy()
            for i in range(max(1,j-2),min(n-1,j+4)):
                v=p[i-1]*.3+p[i]*.4+p[i+1]*.3;Q[i,b]=v/np.linalg.norm(v)
    for b in(4,5,7,8):filtra(b)
    W=mo(Q)
    for p,b in((5,6),(8,9)):Q[:,b]=(W[p].inv()*W0[b]).as_quat()
    filtra(6);filtra(9);return Q
def liscia(v,k):
    r=int(3*k);w=np.exp(-.5*(np.arange(-r,r+1)/k)**2);w/=w.sum();p=np.pad(v,((r,r),(0,0)),'edge');return np.stack([np.convolve(p[:,i],w,'valid') for i in range(v.shape[1])],1)
def sulposto(M):
    """toglie il viaggio: nel gioco avanza il personaggio, non l'animazione"""
    if not hasattr(M,'via'):v=(M.p[0]+M.p[1])/2;v=v*.5+M.h*.5;v[:,1]=0;M.via=liscia(v,M.fps*.16)
    return M.via
def preso(M,t,gira=0):
    a=M.a(t);v=sulposto(M);t=float(np.clip(t,0,M.n-1));i=min(int(t),M.n-2);d=v[i]*(1-t+i)+v[i+1]*(t-i);a['h']-=d;a['p']=[p-d for p in a['p']];a['h'][0]=np.clip(a['h'][0],-.12,.12)
    if gira:
        R=Ry(math.radians(gira));a['W']=[R@w for w in a['W']];a['h']=R@a['h'];a['p']=[R@p for p in a['p']]
    return a
def punte(M,t0,mano='W',L=.9):
    w=M.W[6]@np.array([0,-L,0]);i=[0,-.32,0];p=M.W[4]@np.array([0,-.34,0])+M.W[5]@np.array(i)+w;v=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1)]*M.fps;v=np.convolve(v,[.25,.5,.25],'same');pk=v[t0]
    a=t0
    while a>1 and v[a-1]>.28*pk and t0-a<.30*M.fps:a-=1
    b=t0
    while b<M.n-2 and v[b+1]>.30*pk and b-t0<.30*M.fps:b+=1
    return a,b
"""guardia e riposo di ogni famiglia; colpi: (movimento, impatto, quanti gradi girare)"""
F={
 'scudo':dict(guardia='ss__sword and shield idle (4)',riposo='ss__sword and shield idle (2)',corsa='ss__sword and shield run',camminata='ss__sword and shield walk',aria='ss__sword and shield jump (2)',balzo='ss__sword and shield jump',colpito='ss__sword and shield impact (3)',dietro='ss__sword and shield impact (2)',
   nl1=('ss__sword and shield slash',17),nl2=('ss__sword and shield slash (2)',36),nl3=('ss__sword and shield slash (4)',41),sl=('ss__sword and shield attack (3)',22),dl=('ss__sword and shield slash (5)',17),ul=('ss__sword and shield slash (3)',24),na=('ss__sword and shield attack (2)',17),sa=('ss__sword and shield attack',33),ua=('ss__sword and shield slash (3)',24),da=('ss__sword and shield casting',51)),
 'spadone':dict(guardia='gs__great sword idle',riposo='gs__great sword idle (4)',corsa='gs__great sword run (2)',camminata='gs__great sword walk',aria='gs__great sword jump (2)',balzo='gs__great sword jump',colpito='gs__great sword impact (3)',dietro='gs__great sword impact (2)',
   nl1=('gs__great sword slash',19),nl2=('gs__great sword slash (3)',24),nl3=('gs__great sword slash (2)',51),sl=('gs__great sword high spin attack',32),dl=('gs__great sword slash (5)',15),ul=('gs__great sword slash (2)',77),na=('gs__great sword slash (3)',28),sa=('gs__great sword slash (2)',23),ua=('gs__great sword slash (2)',77),da=('gs__great sword casting',69)),
 'ascia':dict(guardia='ax__standing idle',riposo='ax__standing idle looking ver. 2',corsa='ax__standing run forward',camminata='ax__standing walk forward',aria='ax__standing jump',balzo='ax__unarmed jump running',colpito='ax__standing react large gut',dietro='ax__standing react large from right',
   nl1=('ax__standing melee attack downward',25),nl2=('ax__standing melee attack horizontal',29),nl3=('ax__standing melee attack 360 high',32),sl=('ax__standing melee combo attack ver. 3',29),dl=('ax__standing melee attack 360 low',28),ul=('ax__standing melee attack backhand',30),na=('ax__standing melee attack horizontal',29),sa=('ax__standing melee combo attack ver. 1',88),ua=('ax__standing melee attack backhand',30),da=('ax__standing melee run jump attack',51)),
 'magia':dict(guardia='mg__standing idle',riposo='mg__Standing Idle 04',corsa='mg__Standing Run Forward',camminata='mg__Standing Walk Forward',aria='mg__Standing Jump',balzo='mg__Standing Jump Running',colpito='mg__Standing React Small From Front',dietro='mg__Standing React Small From Back',
   nl1=('mg__Standing 1H Magic Attack 01',23),nl2=('mg__Standing 1H Magic Attack 02',13),nl3=('mg__Standing 2H Magic Attack 05',19),sl=('mg__Standing 2H Magic Attack 04',27),dl=('mg__Standing 2H Magic Area Attack 01',37),ul=('mg__Standing 2H Magic Attack 05',60),na=('mg__Standing 1H Magic Attack 01',23),sa=('mg__Standing 2H Magic Attack 03',29),ua=('mg__Standing 1H Magic Attack 02',13),da=('mg__Standing 2H Magic Area Attack 01',37)),
 'arco':dict(guardia='lb__standing idle 01',riposo='lb__standing idle 02 looking',corsa='lb__standing run forward',camminata='lb__standing walk forward',aria='ax__unarmed jump',balzo='ax__unarmed jump running',colpito='lb__standing react small from front',dietro='lb__standing react small from headshot',
   nl1=('lb__standing aim recoil',5),nl2=('lb__standing aim recoil',5),nl3=('lb__standing aim recoil',5),sl=('lb__standing aim recoil',5),dl=('ss__sword and shield slash (5)',17),ul=('ss__sword and shield slash (3)',24),na=('lb__standing aim recoil',5),sa=('lb__standing aim recoil',5),ua=('ss__sword and shield slash (3)',24),da=('ss__sword and shield casting',51)),
}
F['arco']={k:(('<'+v[0],v[1]) if isinstance(v,tuple) else '<'+v) for k,v in F['arco'].items()};F['arco']['corsa']='<ax__unarmed run forward';F['arco'].update(dl=('ss__sword and shield slash (5)',17),ul=('ss__sword and shield slash (3)',24),ua=('ss__sword and shield slash (3)',24),da=('ss__sword and shield casting',51))
F['falce']={**F['ascia'],'corsa':'gs__great sword run (2)','nl3':F['ascia']['sl'],'sl':F['ascia']['nl3']}
F['affondo']={**F['spadone'],'corsa':'ax__unarmed run forward','camminata':'ax__unarmed walk forward','nl1':('ss__sword and shield slash (2)',19),'ul':('ss__sword and shield slash (3)',24),'ua':('ss__sword and shield slash (3)',24),'sa':('ss__sword and shield slash',17),'dl':('ss__sword and shield slash (5)',17),'da':('ss__sword and shield casting',51),'nl2':('ss__sword and shield slash (2)',36),'nl3':('ss__sword and shield attack (3)',22),'sl':('ss__sword and shield attack (3)',22)}
F['leggero']={**F['affondo'],'corsa':'mg__Standing Sprint Forward','nl2':('ss__sword and shield slash (2)',26),'nl1':('ss__sword and shield slash (2)',19)}
CHI={'cavaliere':('scudo',0),'paladino':('scudo',0),'samurai':('spadone',0),'berserker':('ascia',0),'negromante':('falce',0),'lanciere':('affondo',1),'assassino':('leggero',1),'monaco':('leggero',1),'arciere':('arco',1),'mago':('magia',0),'criomante':('magia',0),'tempesta':('magia',0),'druido':('magia',0),'astromante':('magia',0)}
def vecchia(c):
    """le braccia di prima, fase per fase"""
    Q,P=c.cuoci();n=len(Q);S=[Slerp(np.arange(n),Ro.from_quat(Q[:,i])) for i in range(16)]
    return (lambda u:[s(min(n-1,max(0,u))).as_matrix() for s in S]),n
def eroe(nome):
    m.FILTRO[0]=None;mod=importlib.import_module(nome if os.path.exists(QUI+'/'+nome+'.py') else 'e_'+nome);st=m.FILTRO[0];m.FILTRO[0]=None;V={c.nome:c for c in mod.CLIPS};fam,mani=CHI[nome];T=F[fam];GU=V['guardia'].ch;g0=lambda c:GU[c][1][0];due=0 if mani else g0('du');dg=g0('dg');C=[]
    def fai(nm,tempi,S,ciclo=False,arti=None,**k):
        Q=[];P=[];br=vecchia(V[nm]) if (mani or arti) and nm in V and not (nome=='arciere' and nm not in('dl','ul','ua','da')) else None;n=len(S);st={}
        if ciclo:   # un giro a vuoto, cosi' l'inizio e la fine combaciano
            for i,s in enumerate(S):
                if br:s['mani']=br[0](i/n*br[1])
                posa(s,due=due,dg=dg,st=st,**k)
        for i,s in enumerate(S):
            if br:s['mani']=br[0]((i/n*br[1]) if ciclo else i/(n-1)*(br[1]-1))
            a,b=posa(s,due=due,dg=dg,st=st,**k);Q.append(a);P.append(b)
        if br and nome=='arciere':   # il colpo d'arco finisce nella guardia vera
            g=C[0].Q[0]
            for i in range(n):
                k3=dolce((i/(n-1)*4-2.6)/1.3)
                for b in range(4,10):Q[i][b]=Slerp([0,1],Ro.from_quat([Q[i][b],g[b]]))(k3).as_quat()
        C.append(Vera(nm,tempi,spalma(Q),P,ciclo))
    def giro(nm,k,tempo,n,passo=None):
        M=mov(k);N1=M.n-1;off=0;d=(M.h[-1]-M.h[0]);f=1
        if passo:
            r=(M.p[0]-M.h)[:N1,2];off=int(np.argmax(r));f=min(1.15,passo/max(.1,abs(d[2])))
        S=[]
        for i in range(n):
            t=(off+i/n*N1)%N1;a=M.a(t)
            if passo:
                e=M.h[0]+d*(t/N1);e[1]=0;a['h']-=e;a['p']=[p-e for p in a['p']];a['h'][2]*=.6
                for p in a['p']:p[2]*=f
            else:
                k2=t/N1;e=d*k2;a['h']-=e;c=(M.p[0][0]+M.p[1][0])/2;c=np.array([c[0],0,c[2]]);a['h']-=c;a['p']=[p-c for p in a['p']]
            if nome=='arciere' and nm=='corsa':   # il braccio dell'arco non sventola
                g=mov(T['guardia']).a(0);z=mischia(a,g,.62);a['W']=[z['W'][j] if 4<=j<7 else a['W'][j] for j in range(16)]
            S.append(a)
        fai(nm,[tempo],S,True)
    giro('guardia',T['guardia'],(mov(T['guardia']).n-1)/30,min(80,mov(T['guardia']).n));Mr=mov(T['riposo']);giro('riposo',T['riposo'],(Mr.n-1)/30,min(150,Mr.n//2+1))
    giro('corsa',T['corsa'],.324,36,2.72);giro('camminata',T['camminata'],.72,36,1.2)
    Mg=mov(T['guardia']);c=(Mg.p[0][0]+Mg.p[1][0])/2;c=np.array([c[0],0,c[2]]);G0=Mg.a(0);G0['h']=G0['h']-c;G0['p']=[p-c for p in G0['p']]
    # aria: stacco, salita, cima, discesa, prima di toccare
    def volo(k):
        M=mov(k);y=np.minimum(M.p[0][:,1],M.p[1][:,1]);su=[t for t in range(M.n) if y[t]>.05+.18*(y.max()-.05)]
        if y.max()<.12 or len(su)<5:su=list(range(int(M.n*.3),int(M.n*.75)))
        a,b=su[0],su[-1];t2=int(np.argmax(M.h[:,1])) if a<np.argmax(M.h[:,1])<b else (a+b)//2;return M,np.interp(np.linspace(0,4,33),[0,2,4],[max(0,a-2),t2,min(M.n-1,b+1)]),b
    vo={}
    for nm in('aria','balzo'):
        M,ts,b=volo(T[nm]);S=[]
        for t in ts:
            a=preso(M,t);a['h'][1]=.95;a['h'][2]=0;S.append(a)
        vo[nm]=S;fai(nm,[1,1,1,1],S,terra=False,piedi=False)
    M,ts,b=volo(T['aria'])
    fin=[preso(M,t) for t in np.linspace(min(b+1,M.n-2),M.n-1,16)];fai('atterra',V['atterra'].tempi,[mischia(a,G0,dolce((i/15-.55)/.45)) for i,a in enumerate(fin)])
    C.append(V['capriola'])
    # colpi
    for nm in('nl1','nl2','nl3','sl','dl','ul','na','sa','ua','da'):
        if nome=='arciere' and nm in('nl1','nl2','nl3','sl','na','sa'):   # incocca e tende, scocca, il braccio della corda va indietro
            A,B2=mov('<lb__standing draw arrow'),mov('<lb__standing aim recoil');v=V[nm];n=len(v.cuoci()[0]);S=[];m1={}
            for i in range(n):
                u=i/(n-1)*4
                if u<1:s=preso(A,np.interp(u,[0,1],[17,30]));s['corda']=float(np.interp(u,[0,.35,1],[0,.35,1]))
                else:s=preso(B2,np.interp(u,[1,2,3,4],[0,4,12,20]));s['corda']=float(max(0,1-(u-1)*5))
                co=s['corda']
                if nm in('na','sa'):
                    L=vo['aria'][int(np.clip(8+u*4,0,32))];s=mischia(dict(W=s['W'][:10]+list(L['W'][10:]),h=np.array([0,.95,0]),p=L['p']),L,dolce(u-2.8),m1)
                else:s=mischia(s,G0,dolce((u-2.6)/1.3),m1)
                s['corda']=co;S.append(s)
            fai(nm,v.tempi,S,terra=nm not in('na','sa'),piedi=nm not in('na','sa'));continue
        k,t0=T[nm];M=mov(k);a,b=punte(M,t0);v=V[nm];n=len(v.cuoci()[0]);pre=min(a,int(.30*M.fps));post=min(M.n-1-b,int(.24*M.fps));coda=min(M.n-1-b-post,int(.16*M.fps));S=[];m1={};m2={};inar=nm in('na','sa','ua','da')
        for i in range(n):
            u=i/(n-1)*4;t=np.interp(u,[0,.85,1,2,3,4],[a-pre,a-1,a,b,b+post,b+post+coda]);s=preso(M,t)
            if inar:
                L=vo['aria'][int(np.clip(8+u*4,0,32))];s=dict(W=s['W'][:10]+[x for x in L['W'][10:]],h=np.array([0,.95,0]),p=L['p']);s=mischia(s,L,dolce(u-2.8),m1)
            else:s=mischia(s,G0,dolce((u-2.6)/1.3),m2)
            S.append(s)
        fai(nm,v.tempi,S,terra=not inar,piedi=not inar)
    # scatto, colpito, frenata
    M=mov('lb__standing dodge forward');S=[]
    B=lambda s,g,k:dict(s,W=[mischia(s,g,k)['W'][i] if 4<=i<10 else s['W'][i] for i in range(16)])
    for i in range(26):u=i/25*2;s=preso(M,np.interp(u,[0,1,2],[5,15,29]));S.append(mischia(B(s,G0,1),G0,dolce((u-1.1)/.9)))
    fai('scatto',V['scatto'].tempi,S)
    S=[]
    for i in range(20):u=i/19*2;s=preso(M,np.interp(u,[0,1,2],[7,14,20]));s['h']=np.array([0,.95,0]);S.append(mischia(B(s,G0,1),vo['aria'][18],dolce(u-1)))
    fai('scattoaria',V['scattoaria'].tempi,S,terra=False,piedi=False)
    for nm,k in(('colpito',T['colpito']),('colpitodietro',T['dietro'])):
        M=mov(k);S=[mischia(preso(M,np.interp(i/17,[0,.3,1],[1,M.n*.22,M.n*.75])),G0,dolce((i/17-.6)/.4)) for i in range(18)];fai(nm,V[nm].tempi,S)
    M=mov('lb__standing run forward stop');S=[mischia(B(preso(M,2+i/17*(M.n-4)),G0,1),G0,dolce((i/17-.5)/.5)) for i in range(18)];fai('frenata',V['frenata'].tempi,S);fai('sbanda',V['sbanda'].tempi,[dict(S[4]) for _ in range(3)])
    m.FILTRO[0]=None;return C+speciali.di(nome,mod.CLIPS,st)
if __name__=='__main__':
    DIR=sys.argv[1];FIG=os.environ.get('FIGURE','');import contatti
    for n in sys.argv[2:] or CHI:
        L=eroe(n)
        if FIG:L=contatti.pulisci(n,L,FIG,Vera,lambda Q:spalma(Q,62))      # niente armi e braccia dentro il corpo
        b=m.scrivi(L,os.path.join(QUI,'..','..','eroi','anim_%s-4.bin'%n));print(n,len(L),'movimenti',b,'byte',flush=True)
