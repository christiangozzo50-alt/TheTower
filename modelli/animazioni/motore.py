"""Motore delle animazioni: dalle pose chiave (mani, piedi, bacino, lama) alle rotazioni delle ossa del gioco.

Spazio del modello: x = lato (la mano dell'arma e' a -x, verso chi guarda), y = alto, z = avanti. Gradi ovunque.
Una posa e' un dizionario di canali; ogni canale ha i suoi momenti chiave e in mezzo passa una curva morbida che non supera le chiavi.
  px py pz          bacino (scarto da .95 m di altezza)
  bx by bz          bacino: piega avanti, giro, inclinazione        (giro + = spalla dell'arma in avanti)
  tx ty tz          busto rispetto al bacino     cx cy cz  petto rispetto al busto
  hx hy hz          testa, nello spazio del modello: guarda dove dico io anche se il busto gira
  rx ry rz          mano dell'arma, scarto dalla spalla (braccio disteso = .65)
  wa wb wr          arma: angolo di profilo (0 giu', 90 avanti, 180 su, 270 dietro), verso chi guarda, rollio
  re le             gomiti: + = in fuori
  lx ly lz ln       l'altra mano, e dove guarda lo scudo (0 avanti, 90 di lato, via da chi guarda)
  du dg             seconda mano sull'arma: quanto (0..1) e dove (metri dalla prima, + verso la punta)
  co                corda dell'arco: 0 mano libera, .01 sulla corda, 1 tesa
  R* L*             piedi: x z posizione, y altezza della caviglia, p tallone su (+) o punta su (-), t punta in fuori; k ginocchio in fuori
"""
import numpy as np, math
from math import sin,cos,pi
D2R=pi/180
CAN=['px','py','pz','bx','by','bz','tx','ty','tz','cx','cy','cz','hx','hy','hz','rx','ry','rz','wa','wb','wr','re','lx','ly','lz','ln','le','du','dg','co',
     'Rx','Ry','Rz','Rp','Rt','Rk','Lx','Ly','Lz','Lp','Lt','Lk']
IX={c:i for i,c in enumerate(CAN)}
OSSA=['bacino','busto','petto','testa','spallaA','gomitoA','polsoA','spallaB','gomitoB','polsoB','ancaA','ginocchioA','piedeA','ancaB','ginocchioB','piedeB']
PADRE=[-1,0,1,2,2,4,5,2,7,8,0,10,11,0,13,14]
POS=[(0,.95,0),(0,0,0),(0,.6,0),(0,.225,0),(-.2,-.045,-.005),(0,-.34,0),(0,-.32,0),(.2,-.045,-.005),(0,-.34,0),(0,-.32,0),(-.098,0,0),(0,-.48,0),(0,-.43,0),(.098,0,0),(0,-.48,0),(0,-.43,0)]
def Rx(a):c,s=cos(a),sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a):c,s=cos(a),sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a):c,s=cos(a),sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def YXZ(x,y,z):return Ry(y*D2R)@Rx(x*D2R)@Rz(z*D2R)
def N(v):return v/(np.linalg.norm(v)+1e-12)
def quat(m):
    t=np.trace(m)
    if t>0:s=math.sqrt(t+1)*2;q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,.25*s]
    else:
        i=int(np.argmax(np.diag(m)));j=(i+1)%3;k=(i+2)%3;s=math.sqrt(max(1e-12,1+m[i,i]-m[j,j]-m[k,k]))*2;q=[0]*4
        q[i]=.25*s;q[j]=(m[j,i]+m[i,j])/s;q[k]=(m[k,i]+m[i,k])/s;q[3]=(m[k,j]-m[j,k])/s
    q=np.array(q);return q/np.linalg.norm(q)
# ---- curve
def pchip(T,V,t,ciclo=None):
    T=np.asarray(T,float);V=np.asarray(V,float)
    if len(T)==1:return V[0]
    if ciclo:   # chiude il giro
        T=np.concatenate([T[-3:]-ciclo if len(T)>=3 else T-ciclo,T,(T[:3] if len(T)>=3 else T)+ciclo]);V=np.concatenate([V[-3:] if len(V)>=3 else V,V,V[:3] if len(V)>=3 else V])
        o=np.unique(np.round(T,6),return_index=True)[1];T=T[o];V=V[o]
    else:
        if t<=T[0]:return V[0]
        if t>=T[-1]:return V[-1]
    h=np.diff(T);d=np.diff(V)/h;n=len(T);m=np.zeros(n)
    for i in range(1,n-1):
        if d[i-1]*d[i]>0:
            w1=2*h[i]+h[i-1];w2=h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    i=int(np.clip(np.searchsorted(T,t)-1,0,n-2));x=(t-T[i])/h[i];a=x*x*x;b=x*x
    return (2*a-3*b+1)*V[i]+(a-2*b+x)*h[i]*m[i]+(3*b-2*a)*V[i+1]+(a-b)*h[i]*m[i+1]
FILTRO=[None]      # stile di un personaggio: cambia le pose chiave prima di farne curve
ZERO=dict(du=0,dg=0,co=0)
class Clip:
    """chiavi: [(momento, {canali})]; la prima deve dare tutti i canali (o partire da una base). ritardo: canale -> secondi di ritardo (peso)."""
    def __init__(s,nome,chiavi,tempi,n,base=None,ciclo=False,ritardo=None,terra=True,lama=1.5):
        s.terra=terra;s.lama=lama;s.nome=nome;s.n=n;s.ciclo=ciclo;s.tempi=tempi;s.K=chiavi
        k0=dict(ZERO);k0.update(base or {});k0.update(chiavi[0][1]);chiavi=[(chiavi[0][0],k0)]+[(t,dict(p)) for t,p in chiavi[1:]];s.ch={}
        if FILTRO[0]:chiavi=[(t,FILTRO[0](nome,dict(p))) for t,p in chiavi]
        if terra and not ciclo:   # un piede appoggiato resta appoggiato: si alza solo quando la posa lo dice
            for t,p in chiavi:
                for f in 'RL':
                    if f+'z' in p:p.setdefault(f+'y',0)
        for c in CAN:
            T=[];V=[]
            for t,p in chiavi:
                if c in p:T.append(s.sec(t));V.append(p[c])
            assert T,(nome,c);s.ch[c]=(T,V)
        if terra and not ciclo:   # e non parte prima del dovuto: il passo dura poco, fino a un attimo prima il piede regge
            for f in 'RL':
                T,Y=s.ch[f+'y'];ins=[(T[i],T[i-1]) for i in range(1,len(T)) if Y[i]>0 and Y[i-1]<=.001 and T[i]-T[i-1]>.16]
                for t1,t0 in ins:
                    for c in 'xzyp':
                        T2,V2=s.ch[f+c];h=t1-.10
                        if any(t0<x<t1 for x in T2):h=max(h,max(x for x in T2 if x<t1)+.02)
                        k=[x for x in T2 if x<=h];v=V2[len(k)-1] if k else V2[0]
                        if h<t1-.02:T2.insert(len(k),h);V2.insert(len(k),v)
        s.rit=ritardo or {};s.dur=s.sec(len(tempi) if not ciclo else 1)
        s.u=np.linspace(0,len(tempi),n) if not ciclo else np.arange(n)/n
    def sec(s,u):   # da fase (0 1 2 3 4) a secondi
        t=0
        for i,d in enumerate(s.tempi):
            t+=d*min(1,max(0,u-i))
        if u>len(s.tempi):t+=u-len(s.tempi)
        return t
    def posa(s,u):
        t=s.sec(u);o={}
        for c in CAN:
            T,V=s.ch[c];o[c]=float(pchip(T,V,t-s.rit.get(c,0),s.dur if s.ciclo else None))
        o['_terra']=s.terra;o['_lama']=s.lama;return o
    def cuoci(s):
        st={};F=[]
        if s.ciclo:
            for u in s.u:st['dt']=s.dur/s.n;risolvi(s.posa(u),st)
        pr=None
        for u in s.u:
            t=s.sec(u) if not s.ciclo else u*s.dur;st['dt']=(t-pr if pr is not None else s.dur/s.n if s.ciclo else 0);pr=t;F.append(risolvi(s.posa(u),st,s.nome+' %.2f'%u))
        Q=np.array([f[0] for f in F]);P=np.array([f[1] for f in F])
        for i in range(1,len(Q)):
            for b in range(Q.shape[1]):
                if np.dot(Q[i,b],Q[i-1,b])<0:Q[i,b]*=-1
        return Q,P
AVVISI=[]
def arto(C,S,H,L1,L2,polo,segno):
    """C orientamento del padre, S radice, H bersaglio. Ritorna (R1,R2) locali e la rotazione mondiale del secondo osso. segno -1 gomito, +1 ginocchio"""
    v=H-S;l=np.linalg.norm(v);lm=L1+L2-.004;fuori=max(0,l-lm)
    if l>lm:v=v*lm/l;l=lm
    l=max(l,abs(L1-L2)+.03);a=N(v);p=polo-a*np.dot(polo,a);p=N(p);ca=(L1*L1+l*l-L2*L2)/(2*L1*l);an=math.acos(max(-1,min(1,ca)));E=S+(a*cos(an)+p*sin(an))*L1
    u=N(E-S);f=N(S+a*l-E);zz=f-u*np.dot(f,u)
    zz=N(zz) if np.linalg.norm(zz)>1e-4 else N(-p)
    z=zz if segno<0 else -zz                      # il gomito porta l'avambraccio avanti, il ginocchio lo stinco indietro
    y=-u;x=np.cross(y,z);W1=np.stack([x,y,z],1);th=math.acos(max(-1,min(1,float(np.dot(u,f)))));W2=W1@Rx(segno*th);return C.T@W1,Rx(segno*th),W2,fuori
def arma(p):
    a,b=p['wa']*D2R,p['wb']*D2R;d=np.array([-sin(b),-cos(a)*cos(b),sin(a)*cos(b)]);y=-d;x0=np.array([cos(b),-cos(a)*sin(b),sin(a)*sin(b)]);x=N(x0-y*np.dot(x0,y));z=np.cross(x,y);return np.stack([x,y,z],1)@Ry(p['wr']*D2R)
def segue(st,k,v,tau):
    # il gomito non salta da una parte all'altra: gira con un attimo di ritardo
    if k in st and st.get('dt'):a=1-math.exp(-st['dt']/tau);v=st[k]*(1-a)+N(v)*a
    st[k]=N(v);return st[k]
def giro(st,k,W2,v,modulo,tau,forza=1.):
    # avambraccio: porta con se' il giro di prima (trasporto parallelo) e si avvicina con dolcezza a quello che serve alla mano
    """v: direzione (nel mondo) che l'asse voluto deve guardare. modulo: pi per un'impugnatura, 2pi per uno scudo. Ritorna l'angolo g attorno all'avambraccio"""
    d=W2.T@v;l=math.hypot(d[0],d[2]);w=math.atan2(d[0],d[2]);peso=min(1,max(0,(l-.12)*3))*forza
    if k in st and st['dt']:
        old=st[k];f0=-old[:,1];f1=-W2[:,1];ax=np.cross(f0,f1);sn=np.linalg.norm(ax);z=old[:,2]
        if sn>1e-6:z=ruota(z,ax/sn,math.atan2(sn,float(np.dot(f0,f1))))
        dz=W2.T@z;g0=math.atan2(dz[0],dz[2]);e=w-g0;e-=modulo*round(e/modulo);g=g0+e*peso*(1-math.exp(-st['dt']/tau))
        g-=2*pi*round(g/(2*pi))
        if abs(g)>2.3:g+=(math.copysign(2.3,g)-g)*(1-math.exp(-st['dt']/.05))
    else:g=(w-modulo*round(w/modulo))*peso
    st[k]=W2@Ry(g);return g
def risolvi(p,st,dove=''):
    Rp=YXZ(p['bx'],p['by'],p['bz']);Rt=YXZ(p['tx'],p['ty'],p['tz']);Rc=YXZ(p['cx'],p['cy'],p['cz']);O=np.array([p['px'],.95+p['py'],p['pz']]);W=[None]*16;q=[None]*16
    # piedi: se una gamba che appoggia non arriva, il bacino scende
    P=[]
    for s,k in ((-1,'R'),(1,'L')):
        h=p[k+'p']*D2R;y=.05+p[k+'y'];z=p[k+'z']
        if h>0:y+=.135*sin(h);z+=.135*(1-cos(h))
        else:y+=.05*sin(-h)
        P.append(np.array([p[k+'x'],y,z]))
    for _ in range(3):
        for i,s in enumerate((-1,1)):
            hp=O+Rp@np.array([s*.098,0,0]);o=P[i]-hp;r=math.hypot(o[0],o[2]);m=math.sqrt(max(.02,.904**2-r*r));g=-o[1]-m
            if g>0 and p['RL'[i]+'y']<.12:O[1]-=g
    T=Rp@Rt;C=T@Rc;CH=O+T@np.array([0,.6,0]);q[0]=Rp;q[1]=Rt;q[2]=Rc;Hd=YXZ(p['hx'],p['hy'],p['hz']);q[3]=C.T@Hd
    # braccio dell'arma
    S=CH+C@np.array([-.2,-.045,-.005]);H=S+np.array([p['rx'],p['ry'],p['rz']]);polo=C@np.array([-.35-.0*0,-.75,-.55]);ax=N(H-S);e=-p['re']*D2R;polo=segue(st,'pa',ruota(polo,ax,e),.022)
    a,b,W2,f=arto(C,S,H,.34,.32,polo,-1)
    if f>.03:AVVISI.append((dove,'braccio arma corto di %.2f'%f))
    Q=arma(p)
    if p.get('_terra',1):
        hy=(S+(H-S)*min(1,.656/max(1e-6,np.linalg.norm(H-S))))[1]-.0;hy+=0;d0=Q@np.array([0,-1.,0]);L=p.get('_lama',1.5)
        if hy+d0[1]*L<.05:
            s0=max(-1,min(1,d0[1]));s1=max(-1,min(1,(.05-hy)/L));al=math.asin(s1)-math.asin(s0);ax2=np.cross([0,1.,0],d0)
            if np.linalg.norm(ax2)>1e-3:
                v=N(ax2);R=np.stack([ruota(np.eye(3)[:,i],v,-al) for i in range(3)],1);Q=R@Q
    g=giro(st,'ga',W2,Q@np.array([0,-1.,0]),pi,.016)
    q[4]=a;q[5]=b@Ry(g);q[6]=(W2@Ry(g)).T@Q
    # l'altro braccio
    S=CH+C@np.array([.2,-.045,-.005]);H=S+np.array([p['lx'],p['ly'],p['lz']]);HA=(CH+C@np.array([-.2,-.045,-.005]))+np.array([p['rx'],p['ry'],p['rz']]);sA=CH+C@np.array([-.2,-.045,-.005]);lA=np.linalg.norm(HA-sA);HA=sA+(HA-sA)*min(1,.656/max(lA,1e-6));sulla=0
    if p['du']>.001:
        # se il braccio non arriva, la mano scorre lungo l'asta verso l'altra (come si fa davvero)
        ga=np.linspace(1,min(1,.13/max(abs(p['dg']),1e-3)),24);di=[np.linalg.norm(HA+Q@np.array([0,-p['dg']*x,0])-S) for x in ga];k=next((i for i,x in enumerate(di) if x<=.652),int(np.argmin(di)));T2=HA+Q@np.array([0,-p['dg']*ga[k],0]);ol=di[k]-.655;pr=p['du']*min(1,max(0,1-(ol-.03)/.16));H=H+(T2-H)*pr;sulla=pr      # troppo lontana: lascia la presa invece di stirarsi
    if p['co']>.001:H=H+(HA+Q@np.array([0,0,-.40-.26*p['co']])-H)*min(1,p['co']*8);sulla=1
    lB=np.linalg.norm(H-S)
    if sulla>.9 and lB>.72:AVVISI.append((dove,'seconda mano lontana di %.2f'%(lB-.656)))
    polo=segue(st,'pb',ruota(C@np.array([.35,-.75,-.55]),N(H-S),p['le']*D2R),.022);a,b,W2,f=arto(C,S,H,.34,.32,polo,-1);n=np.array([sin(p['ln']*D2R),0,cos(p['ln']*D2R)]);g0=giro(st,'gb',W2,Q@np.array([0,-1.,0]),pi,.016) if sulla>.5 and p['co']<.001 else giro(st,'gb',W2,-np.cross(n,-W2[:,1]),2*pi,.03)
    q[7]=a;q[8]=b@Ry(g0);q[9]=np.eye(3)
    if f>.03:AVVISI.append((dove,'altro braccio corto di %.2f'%f))
    for i,(s,k) in enumerate(((-1,'R'),(1,'L'))):
        S=O+Rp@np.array([s*.098,0,0]);t=p[k+'t']*D2R*s;Fy=Ry(t);kn=(p[k+'t']*.6+p[k+'k'])*D2R*s;polo=N(np.array([sin(kn),.15,cos(kn)]))
        a,b,W2,f=arto(Rp,S,P[i],.48,.43,polo,1)
        if f>.05:AVVISI.append((dove,'gamba %s corta di %.2f'%(k,f)))
        q[10+i*3]=a;q[11+i*3]=b;q[12+i*3]=W2.T@(Fy@Rx(p[k+'p']*D2R))
    return np.array([quat(m) for m in q]),O-np.array([0,.95,0])
def ruota(v,a,t):return v*cos(t)+np.cross(a,v)*sin(t)+a*np.dot(a,v)*(1-cos(t))
def mondo(Q,P):
    """matrici mondiali delle ossa (per Blender e per i controlli)"""
    M=[]
    for i in range(16):
        x,y,z,w=Q[i];R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);m=np.eye(4);m[:3,:3]=R;m[:3,3]=np.array(POS[i])+(P if i==0 else 0);M.append(m if PADRE[i]<0 else M[PADRE[i]]@m)
    return M
# ---- corse e camminate: 0 = tocca il piede vicino; il piede a terra scorre indietro alla velocita' vera
def passo(k,z0,z1,d,alza,cont=-14,stacco=52,mezzo=0):
    o=[];n=7
    for i in range(n+1):
        f=i/n;t=(mezzo+d*f)%1;h=max(0,(f-.55)/.45);o.append((t,{k+'z':z0+(z1-z0)*f,k+'y':0,k+'p':cont*max(0,1-f/.18)+stacco*h*h}))
    for f,z,y,p in ((.18,z1-.13,.20*alza,88),(.40,-.30,.44*alza,92),(.60,.10,.40*alza,50),(.80,z0+.02,.20*alza,8),(.93,z0+.06,.06*alza,-12)):
        o.append(((mezzo+d+(1-d)*f)%1,{k+'z':z,k+'y':y,k+'p':p}))
    return o
def ciclo(nome,base,extra,d,z0,z1,alza,dur,n,lama=1.5,**k):
    K={}
    for t,p in passo('R',z0,z1,d,alza,**k)+passo('L',z0,z1,d,alza,mezzo=.5,**k)+extra:K.setdefault(round(t,4),{}).update(p)
    ks=sorted(K);assert ks[0]==0;b=dict(base);b.update(K[0]);
    return Clip(nome,[(t,K[t]) for t in ks],[dur],n,lama=lama,base={c:v for c,v in b.items() if c not in ('Rz','Ry','Rp','Lz','Ly','Lp')},ciclo=True)
def scrivi(clips,file):
    """un file solo: intestazione (nome, fotogrammi, ciclo, tempi) + rotazioni e bacino a 16 bit (differenze, canale per canale), compresso"""
    import json,zlib,struct
    H=[];B=b''
    for c in clips:
        Q,P=c.cuoci();a=np.concatenate([(Q.reshape(len(Q),-1)*32767),(P*8000)],1).round().clip(-32767,32767).astype(np.int32);a=np.diff(a,axis=0,prepend=0).astype(np.int16).T.copy().astype('<i2');H.append({'n':c.nome,'f':len(Q),'o':len(B)//2,'c':int(c.ciclo),'t':c.tempi});B+=a.tobytes()
    h=json.dumps(H,separators=(',',':')).encode();h+=b' '*((-len(h))%4)
    z=zlib.compressobj(9,zlib.DEFLATED,-15);r=z.compress(struct.pack('<I',len(h))+h+B)+z.flush();open(file,'wb').write(r);return len(r)
