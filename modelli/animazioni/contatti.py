"""Compenetrazioni: misura quanto l'arma entra nel corpo, fotogramma per fotogramma, e la scosta il minimo necessario.
Usa le figure vere (cartella di json esportati dal gioco: posizioni, pesi, ossa, arma). Il mantello si muove nel gioco e qui non conta."""
import json,math,os,numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Ro
import motore as m
from motore import POS,PADRE,arto,quat
G=[0,1,2,3,4,5,7,8,10,11,12,13,14,15,2,2,2]
class Figura:
    def __init__(s,f):
        j=json.load(open(f));p=np.array(j['pos']).reshape(-1,3);si=np.array(j['si']).reshape(-1,4).astype(int);sw=np.array(j['sw']).reshape(-1,4);ix=np.array(j['ix']).reshape(-1,3)
        n=np.zeros_like(p);fn=np.cross(p[ix[:,1]]-p[ix[:,0]],p[ix[:,2]]-p[ix[:,0]])
        for k in range(3):np.add.at(n,ix[:,k],fn)
        us=np.unique(ix);l=np.linalg.norm(n,axis=1);us=us[l[us]>1e-9];mant=(sw*(si>=14)).sum(1);us=us[mant[us]<.3]
        # un punto ogni 2 cm e mezzo
        an=n/6.;g=np.round(p[us]/.03).astype(int);_,k,inv=np.unique(g,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();S=np.zeros((len(k),3));np.add.at(S,inv,an[us]);us=us[k];s.an=S;s.p=np.c_[p[us],np.ones(len(us))];s.n=n[us]/l[us][:,None];s.si=si[us];s.sw=sw[us];s.inv=np.array(j['inv']).reshape(-1,4,4).transpose(0,2,1)
        d=(sw[us][:,:,None]*(np.eye(17)[si[us]])).sum(1);s.parte=d.argmax(1)     # osso principale (indice della pelle)
        s.arma={}
        for r in j['rig']:
            if r['sc']==1:
                v=np.array(r['V']).reshape(-1,3);v=v[np.unique(np.round(v/.03).astype(int),axis=0,return_index=True)[1]];s.arma.setdefault(r['arm'],[]).append(v)
        s.arma={k:np.concatenate(v) for k,v in s.arma.items()}
    def mondo(s,Q,P):
        M=m.mondo(Q,P);R=[]
        for k in range(17):
            t=M[G[k]]
            if k==3:t=t@np.diag([.76,.76,.76,1.])
            R.append(t@s.inv[k])
        return M,np.array(R)
    def pelle(s,R,cosa,vol=False):
        s.ar=np.einsum('nk,nkij,nj->ni',s.sw[cosa],R[s.si[cosa]][:,:,:3,:3],s.an[cosa]) if vol else None
        v=np.einsum('nk,nkij,nj->ni',s.sw[cosa],R[s.si[cosa]],s.p[cosa])[:,:3];n=np.einsum('nk,nkij,nj->ni',s.sw[cosa],R[s.si[cosa]][:,:,:3,:3],s.n[cosa]);return v,n/np.maximum(1e-9,np.linalg.norm(n,axis=1,keepdims=True))
def dentro(T,n,v,x,ar=None):
    """quanto un punto sta sotto la pelle; con ar controlla col numero di avvolgimento che sia dentro davvero (non dietro una stoffa sottile)"""
    d,i=T.query(x,k=4);e=((x[:,None]-v[i])*n[i]).sum(-1);ins=(e<0).all(1);o=np.where(ins,np.minimum(-e.max(1),d[:,0]),0)
    if ar is not None:
        k=np.where(o>.012)[0]
        if len(k):q=v[None]-x[k][:,None];l=np.maximum(np.linalg.norm(q,axis=2),.02);w=(q*ar[None]).sum(2)/(4*math.pi*l**3);o[k[w.sum(1)<.45]]=0
    return o
def misura(F,Q,P,arm=0,presa=.17):
    """profondita' massima dell'arma nel corpo (senza il braccio che la tiene) per ogni fotogramma"""
    if arm not in F.arma:return np.zeros(len(Q))
    A=F.arma[arm];w=6 if arm==0 else 9;br=(4,5) if arm==0 else (6,7);al=(6,7) if arm==0 else (4,5);co=~np.isin(F.parte,br+al);A=A[np.linalg.norm(A,axis=1)>presa];o=[]
    for q,p in zip(Q,P):
        M,R=F.mondo(q,p);v,n=F.pelle(R,co,True);ar=F.ar;x=A@M[w][:3,:3].T+M[w][:3,3];o.append(dentro(cKDTree(v),n,v,x,ar).max() if len(x) else 0)
    return np.array(o)
def braccia(F,Q,P):
    """avambracci e mani (e scudo) dentro tronco, testa e gambe"""
    o=[]
    for q,p in zip(Q,P):
        M,R=F.mondo(q,p);r=[]
        for b in(5,7):
            co=~np.isin(F.parte,(4,5,6,7));av=F.parte==b;v,n=F.pelle(R,co,True);ar=F.ar;x,_=F.pelle(R,av);r.append(dentro(cKDTree(v),n,v,x,ar).max() if len(x) else 0)
        o.append(r)
    return np.array(o)
# ------------------------------------------------------------------ correzione
def _liscia(C,k,ciclo):
    r=max(1,int(3*k));w=np.exp(-.5*(np.arange(-r,r+1)/k)**2);w/=w.sum();S=C.shape;X=C.reshape(S[0],-1);p=np.pad(X,((r,r),(0,0)),'wrap' if ciclo and S[0]>r else 'edge');return np.stack([np.convolve(p[:,i],w,'valid') for i in range(X.shape[1])],1).reshape(S)
def _posa(q,p,c,att):
    """c: rotazione dell'arma (3), spostamento delle due mani (3+3), gomiti in fuori (1+1). att: la seconda mano e' sull'arma in questo punto (spazio dell'arma)"""
    if not np.any(np.abs(c)>1e-5):return q
    M=m.mondo(q,p);q=q.copy();C=M[2][:3,:3];H=[M[6][:3,3]+c[3:6],M[9][:3,3]+c[6:9]];W=[M[6][:3,:3],M[9][:3,:3]];W[0]=Ro.from_rotvec(c[:3]).as_matrix()@W[0]
    if att is not None:H[1]=H[0]+W[0]@att
    for k,(i,s) in enumerate(((4,-1),(7,1))):
        S=M[i][:3,3];e=M[i+1][:3,3];d=H[k]-S;l=np.linalg.norm(d);d=d/max(l,1e-6);polo=e-S;polo=polo-d*np.dot(polo,d);polo=polo/max(1e-3,np.linalg.norm(polo))*.2+C@np.array([s*.3,.02,0])*c[9+k]
        if np.linalg.norm(H[k]-M[i+2][:3,3])<1e-4 and abs(c[9+k])<1e-3 and (k or not np.any(np.abs(c[:3])>1e-5)):continue
        A,B,W2,_=arto(C,S,H[k],.34,.32,polo,-1);f0=M[i+1][:3,:3];z=W2.T@f0[:,2];g=math.atan2(z[0],z[2]);q[i]=quat(A);q[i+1]=quat(B@m.Ry(g));q[i+2]=quat((W2@m.Ry(g)).T@W[k])
    return q
def libera(F,Q,P,ciclo=False,terra=False,giri=6):
    Q=np.array(Q);P=np.array(P);n=len(Q);A=F.arma.get(0,np.zeros((0,3)));A=A[np.linalg.norm(A,axis=1)>.17] if len(A) else A;B=F.arma.get(1);B=B[np.linalg.norm(B,axis=1)>.17] if B is not None else None
    tr=~np.isin(F.parte,(4,5,6,7));av=[F.parte==5,F.parte==7];K=np.zeros((n,11));K0=K;att=[]
    for i in range(n):
        M=m.mondo(Q[i],P[i]);l=M[6][:3,:3].T@(M[9][:3,3]-M[6][:3,3]);v=F.arma.get(0);t=None
        if v is not None and (np.linalg.norm(v-l,axis=1).min()<.085):t=l
        att.append(t)
    def cerca(i,c):
        """aggiunge alla correzione quel che serve in questo fotogramma"""
        c=c.copy()
        for it in range(20):
            q=_posa(Q[i],P[i],c,att[i]);M,R=F.mondo(q,P[i]);v,nn=F.pelle(R,tr,True);ar=F.ar;T=cKDTree(v);fatto=True
            def fondo(x):
                d=dentro(T,nn,v,x,ar);k=int(d.argmax());return d[k],x[k],nn[T.query(x[k])[1]]
            for k in(0,1):
                x,_=F.pelle(R,av[k])
                if not len(x):continue
                d,a,no=fondo(x)
                if d>.028:
                    if k==1 and att[i] is not None:c[10]=min(3.5,c[10]+.35);c[3:6]+=no*(d-.010)*.95
                    else:c[3+3*k:6+3*k]+=no*(d-.012)*.9;c[9+k]=min(2.5,c[9+k]+.25)
                    fatto=False
            if len(A):
                g=M[6][:3,3];x=A@M[6][:3,:3].T+g;d,a,no=fondo(x)
                if d>.018:
                    r=a-g;ax=np.cross(r,no);L=np.linalg.norm(ax)
                    if L>.12:ang=min(.30,(d+.008)/L);c[:3]=(Ro.from_rotvec(ax/L*ang)*Ro.from_rotvec(c[:3])).as_rotvec()
                    c[3:6]+=no*(d*.35 if L>.12 else d*.9);fatto=False
                if terra:
                    y=x[:,1].min()
                    if y<.0:
                        a=x[x[:,1].argmin()];ax=np.cross(a-g,[0,1.,0]);L=np.linalg.norm(ax)
                        if L>.1:c[:3]=(Ro.from_rotvec(ax/L*min(.25,(-y+.01)/L))*Ro.from_rotvec(c[:3])).as_rotvec();fatto=False
            if B is not None and len(B):   # pugnale dell'altra mano: basta scostare la mano
                x=B@M[9][:3,:3].T+M[9][:3,3];d,a,no=fondo(x)
                if d>.018:c[6:9]+=no*(d+.005);fatto=False
            if fatto:break
        for s in(slice(0,3),slice(3,6),slice(6,9)):
            l=np.linalg.norm(c[s]);mx=1.15 if s.start==0 else .30
            if l>mx:c[s]*=mx/l
        return c
    for g in range(giri):
        N=np.array([cerca(i,K[i]) for i in range(n)])
        if not np.any(N):return Q,P,K
        for i in range(1,n):   # la rotazione non gira dall'altra parte
            pass
        s=[max(1.4,n*.035),max(1.2,n*.025),1.2,1.,.8,.7][min(g,5)]
        # largo quanto basta a preparare il gesto: il valore smussato non scende sotto quello che serve
        L=_liscia(N,s,ciclo);a=np.linalg.norm(N,axis=1);b=np.linalg.norm(L,axis=1);K=L if g==giri-1 else L*np.clip(a/np.maximum(b,1e-6),1,1.5)[:,None]
        if g and np.abs(N-K0).max()<.004:break
        K0=K
    K=.5*K+.5*np.array([cerca(i,K[i]) for i in range(n)]);return np.array([_posa(Q[i],P[i],K[i],att[i]) for i in range(n)]),P,K
def pulisci(nome,clips,cartella,Vera,spalma=None):
    f=os.path.join(cartella,nome+'.json')
    if not os.path.exists(f):return clips
    F=Figura(f);O=[]
    for c in clips:
        Q,P=c.cuoci();R,P2,K=libera(F,Q,P,c.ciclo,terra=c.nome[:2] in('nl','sl','dl','ul') or c.nome in('guardia','riposo','corsa','camminata','atterra','colpito','colpitodietro','frenata','scatto'))
        if spalma is not None and np.any(np.abs(K)>1e-4):R=spalma(R)
        O.append(Vera(c.nome,c.tempi,R,P2,c.ciclo))
    return O
