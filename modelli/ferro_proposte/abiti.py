# sartoria: cappelli, cappotti, attrezzi, prese
from cf import *
t=tubo; to=tornio; sf=sfera; sc=scatola; pi=piastra; tr=toro; mv=muovi; eu=euler
Q=lambda n='q':Pezzo(n)
def giroton(n,r,y=0,f=0,c=(0,0,0)): return [(c[0]+math.sin(TAU*(i+f)/n)*r,c[1]+y,c[2]+math.cos(TAU*(i+f)/n)*r) for i in range(n)]
def cer(r,n=20,y=0,x=0): return [(x+math.cos(TAU*i/n)*r,y+math.sin(TAU*i/n)*r) for i in range(n)]
def ingr(n,r,sp,buco=.35,raggi=0):
    pts=[]
    for i in range(n):
        for d,q in ((-.30,.84),(-.18,1.),(.18,1.),(.30,.84)): a=TAU*(i+d)/n; pts.append((math.cos(a)*q*r,math.sin(a)*q*r))
    bu=[cer(r*buco,14)]
    if raggi: bu=[cer(r*.13,10)]+[[(math.cos(TAU*k/raggi+d)*q*r,math.sin(TAU*k/raggi+d)*q*r) for d,q in ((-.45*PI/raggi*1.5,.68),(0,.71),(.45*PI/raggi*1.5,.68),(.3*PI/raggi*1.5,.30),(-.3*PI/raggi*1.5,.30))] for k in range(raggi)]
    return pi(pts,sp,sp*.12,'xy',buchi=bu)
def bull(P,pts,r=.008,s='oro',osso=None): [P.add(sf(p,r,6,4),s,ol=False,osso=osso) for p in pts]
def oblo(P,c,r,osso=None,R=None,vet='gemma',b='oro',sb=True):
    q=Q(); q.add(to([(r*.98,-r*.25),(r*1.18,-r*.1),(r*1.18,r*.25),(r*.9,r*.32),(r*.86,r*.1)],20,asse='z',tappi=False),b); q.add(to([(r*.92,r*.12),(r*.6,r*.26),(.004,r*.32)],18,asse='z',tappi=False),vet,ol=False)
    if sb: bull(q,[(math.cos(TAU*i/8)*r*1.05,math.sin(TAU*i/8)*r*1.05,r*.30) for i in range(8)],r*.09)
    agg(P,q,R,c,1,osso)
def mano_metro(P,c,r,osso=None,R=None,a=.7):
    q=Q(); q.add(to([(r,0),(r*1.05,r*.3),(r*.88,r*.42),(r*.86,r*.2)],16,asse='z',tappi=False),'oro'); q.add(to([(r*.88,r*.30),(.004,r*.34)],16,asse='z',tappi=False),'lana',ol=False); q.add(t([(0,0,r*.40),(math.sin(a)*r*.7,math.cos(a)*r*.7,r*.40)],[r*.1,.003],5),'stoffa',ol=False); agg(P,q,R,c,1,osso)
def agg(P,q,R=None,c=(0,0,0),s=1.,osso='='): P.copia(q,lambda p:mv(p,R,c,s),osso)
# ---- superficie del busto, per vestirlo
_P=Pezzo('m'); corpo(_P,'druido2'); _v=[];_f=[];_o=0
for W,F,sl,ol,w,an in _P.p:
    d=w.argmax(1); F=F[(d[F]<=1).all(1)|((d[F]==2)|(d[F]<=1)).all(1)]; _v+=[Vector(p) for p in W]; _f+=[tuple(map(int,q+_o)) for q in F]; _o+=len(W)
_B=BVHTree.FromPolygons(_v,_f); _C={}
def rag(a,y):
    k=(round(a%TAU,3),round(y,3))
    if k not in _C:
        yy=min(max(y,.99),1.52); d=Vector((math.sin(a),0,math.cos(a))); h=_B.ray_cast(Vector((0,yy,0))+d*.8,-d,.8); _C[k]=(h[0].xz.length if h[0] else .13)
    r=_C[k]; return min(r,.205)*(1 if y<1.5 else max(.42,1-(y-1.5)*5.5))
def veste(P,slot,y0,y1,off=.014,da=0,a=TAU,svaso=.35,n=44,k=14,sp=.012,onda=0,orlo=None,osso=None,ol=True,strappi=0,seme=1):
    """stoffa attorno al corpo fra y0 e y1; da..a angoli coperti (0 = davanti); svaso = quanto si apre sotto la vita"""
    rr=random.Random(seme); chiuso=a-da>=TAU-1e-6; A=np.linspace(da,a,n+1)[:n if chiuso else n+1]; ys=np.linspace(y0,y1,k); dy=[rr.random()*strappi for _ in A]
    def anello(o):
        G=np.zeros((k,len(A),3))
        for i,y in enumerate(ys):
            for j,q in enumerate(A):
                yy=y+dy[j]*(1-i/(k-1)); g=max(0,1.02-yy); r=rag(q,yy)+off+o+g*svaso+onda*g*math.cos(q*9); G[i,j]=(math.sin(q)*r,yy,math.cos(q)*r*(1 if g==0 else 1))
        return G
    E=anello(0); I=anello(-sp)
    if chiuso: W1,F1=griglia(E,True); W2,F2=griglia(I,True); m=len(W1); F=F1+[tuple(i+m for i in f[::-1]) for f in F2]+[(j,(j+1)%len(A),m+(j+1)%len(A),m+j) for j in range(len(A))]; W=np.vstack([W1,W2])
    else: W,F=griglia(np.concatenate([E,I[:,::-1]],1),True); m=2*len(A); F=F+[tuple(range(m-1,-1,-1)),tuple((k-1)*m+j for j in range(m))] if False else F
    P.add((W,F),slot,osso=osso or pelle_vesti,ol=ol,ang=60)
    if orlo: R=.008; pts=E[0]+[0,0,0]; P.add(t(pts,[R],6,len(pts),chiuso=chiuso),orlo,osso=osso or pelle_vesti,ol=False)
    return E
def cintura(P,slot='cuoio2',y=1.02,h=.055,fib='oro',off=.022):
    veste(P,slot,y-h/2,y+h/2,off,k=3,svaso=0,n=36); z=rag(0,y)+off; P.add(sc((0,y,z),(.065,h*1.1,.016),.006),fib,osso='busto'); P.add(sc((0,y,z+.006),(.036,h*.55,.012),.003),'scuro',osso='busto',ol=False)
def striscia(P,slot,pts,w=.022,off=.02,osso=pelle_vesti):
    q=[]
    for a,y in cr(pts,18): r=rag(a,y)+off; q.append((math.sin(a)*r,y,math.cos(a)*r))
    P.add(t(q,[w],8,18,flat=.35,su=(0,0,1)) if 0 else t(q,[w],6,18),slot,osso=osso)
def bretelle(P,slot='cuoio2'):
    for s in (-1,1): striscia(P,slot,[(s*.5,1.03),(s*.62,1.25),(s*.8,1.43),(s*1.25,1.545)],.013); striscia(P,slot,[(s*1.25,1.545),(s*2.3,1.43),(s*2.75,1.2),(s*2.9,1.03)],.013)
def bandoliera(P,slot='cuoio2',s=1,cart='oro'):
    L=[(s*1.25,1.54),(s*.7,1.40),(0,1.25),(-s*.8,1.09)]; striscia(P,slot,L,.020)
    if cart:
        for a,y in cr(L,12)[2:11]: r=rag(a,y)+.042; P.add(t([(math.sin(a)*r,y-.022,math.cos(a)*r),(math.sin(a)*r,y+.024,math.cos(a)*r)],[.010,.007],6),cart,osso='petto' if y>1.3 else 'busto',ol=False)
def grembiule(P,slot='cuoio',y0=.50,y1=1.42,svaso=.18):
    veste(P,slot,y0,1.04,.030,-.95,.95,svaso,n=18,k=10); veste(P,slot,1.02,y1,.030,-.62,.62,0,n=14,k=7); bretelle(P,slot)
def colletto(P,slot,h=.085,r=.085,apre=.45,ap=.03,y=1.565):
    A=np.linspace(apre,TAU-apre,24); G=np.array([[(math.sin(q)*(r+ap*u+(0 if b else -.010)),y+h*u-.02*(1-abs(q-PI)/PI)*(1-u),math.cos(q)*(r+ap*u+(0 if b else -.010))-.012) for q in (A if b else A[::-1])] for u in (0,.5,1) for b in (1,)]); H=np.array([[(math.sin(q)*(r+ap*u-.012),y+h*u,math.cos(q)*(r+ap*u-.012)-.012) for q in A[::-1]] for u in (0,.5,1)]); W,F=griglia(np.concatenate([G,H],1),True); m=2*len(A); F.append(tuple(2*m+j for j in range(m))); P.add((W,F),slot,osso='petto')
def sciarpa(P,slot='stoffa',coda=1):
    P.add(t([(math.sin(q)*.092,1.585+.018*math.sin(q*2),math.cos(q)*.092+.004) for q in np.linspace(0,TAU,20)[:-1]],[.040],8,19,chiuso=True,bugna=lambda u,a:1+.12*math.sin(a*3+u*9)),slot,osso='petto')
    if coda: P.add(t([(.03,1.56,.11),(.07,1.45,.155),(.05,1.30,.165),(.08,1.16,.175)],[.03,.04,.042,.036],8,12,flat=.4,su=(0,0,1)),slot,osso='petto')
def arti(P,slot,quale,r0,r1,da=.0,a=1.,off=0,lati=(-1,1),orlo=None,n=14):
    """manicotti su braccia e gambe. quale: braccio avamb coscia gamba"""
    N={'braccio':((4,6),-.34),'avamb':((5,7),-.32),'coscia':((8,11),-.48),'gamba':((9,12),-.43)}[quale]
    for s in lati:
        b=N[0][0 if s<0 else 1]; M=RIP[b]; q=t([(0,N[1]*da,0),(0,N[1]*(da+a)/2,0),(0,N[1]*a,0)],[r0,(r0+r1)/2,r1],n,6); P.add((q[0]@M[:3,:3].T+M[:3,3],q[1]),slot,osso=b)
        if orlo: q=to([(r1,-.012),(r1+.010,-.008),(r1+.010,.008),(r1,.012)],n,c=(0,N[1]*a,0),tappi=False); P.add((q[0]@M[:3,:3].T+M[:3,3],q[1]),orlo,osso=b,ol=False)
def su(P,b,q,R=None,c=(0,0,0),s=1.):
    """appoggia un pezzo su un osso, in coordinate dell'osso"""
    M=RIP[O(b)]; agg(P,q,R,c,s,O(b)); k=len(q.p)
    for i in range(len(P.p)-k,len(P.p)): W,F,*r=P.p[i]; P.p[i]=(W@M[:3,:3].T+M[:3,3],F,*r)
def U(p,slot,ol=True): q=Q(); q.add(p,slot,ol=ol); return q
def guanti(P,slot='cuoio',r=.052,orlo='cuoio2',svaso=.018,lati=(-1,1)):
    for s in lati: arti(P,slot,'avamb',r+svaso,r-.002,.55,1.02,lati=(s,),orlo=None); su(P,5 if s<0 else 7,U(sf((0,-.385,.008),(.046,.066,.052),10,7),slot)); 
def stivali(P,slot='cuoio2',alt=.75,orlo=None):
    arti(P,slot,'gamba',.083,.062,1-alt,1.,orlo=None)
    for b in (10,13): su(P,b,U(sf((0,-.0,.055),(.062,.048,.135),12,8),slot)); su(P,b,U(sc((0,-.030,.05),(.105,.022,.25),.008),'scuro',False))
# ---- teste
TY=1.775
def H(P,p,slot,ol=True,**k): P.add(p,slot,osso='testa',ol=ol,**k)
def cilindro(P,slot='scuro',nastro='stoffa',h=.21,r=.108,tesa=.175,y=1.885,inc=-.06):
    q=Q(); q.add(to([(r*.96,0),(tesa,.004),(tesa+.006,.014),(r*1.02,.020),(r*.98,.06),(r*.98,h*.7),(r*1.10,h),(r*1.06,h+.008),(.005,h+.006)],26,sz=1.1),slot); q.add(to([(r*1.0,.022),(r*1.03,.026),(r*1.02,.062),(r*.99,.066)],24,sz=1.1,tappi=False),nastro,ol=False); agg(P,q,eu(inc,0,.04),(0,y,-.012),1,'testa')
def bombetta(P,slot='scuro',nastro='stoffa',y=1.885,r=.112):
    q=Q(); q.add(to([(r*.95,0),(.155,.004),(.165,.020),(.152,.022),(r,.020),(r*1.0,.06),(r*.88,.11),(r*.5,.14),(.004,.146)],26,sz=1.12),slot); q.add(to([(r*1.0,.022),(r*1.03,.026),(r*1.02,.050),(r*.99,.054)],24,sz=1.12,tappi=False),nastro,ol=False); agg(P,q,eu(-.07),(0,y,-.010),1,'testa')
def larga(P,slot='cuoio',nastro='cuoio2',y=1.875,tesa=.25,h=.13,piega=.06):
    q=Q(); W,F=to([(.10,0),(.17,-.004),(tesa,0),(tesa+.004,.008),(.17,.008),(.112,.018),(.108,.07),(.094,h),(.05,h+.006),(.004,h-.018)],32,sz=1.06); W=W.copy(); rr=np.hypot(W[:,0],W[:,2]); g=np.clip((rr-.11)/.14,0,1); W[:,1]+=g*piega*np.abs(np.sin(np.arctan2(W[:,0],W[:,2])))**1.5-g*.02; q.add((W,F),slot); q.add(to([(.112,.022),(.117,.026),(.115,.05),(.110,.054)],24,sz=1.06,tappi=False),nastro,ol=False); agg(P,q,eu(.05),(0,y,-.008),1,'testa')
def coppola(P,slot='stoffa2',y=1.875,gonf=1.):
    q=Q(); W,F=to([(.108,0),(.135*gonf,.020),(.145*gonf,.05),(.11*gonf,.085),(.004,.095)],22,sz=1.12); q.add((W,F),slot); q.add(mv(sf((0,0,0),(.095,.012,.075),14,6),eu(.28),(0,.0,.125)),slot); q.add(sf((0,.097,0),.014,7,5),slot,ol=False); agg(P,q,eu(-.10,0,.05),(0,y,-.01),1,'testa')
def visiera(P,slot='stoffa2',fregio='oro',y=1.875):
    q=Q(); q.add(to([(.112,0),(.114,.045),(.150,.085),(.146,.10),(.004,.108)],24,sz=1.1),slot); q.add(to([(.115,.004),(.119,.008),(.118,.036),(.114,.040)],24,sz=1.1,tappi=False),fregio,ol=False); q.add(mv(sf((0,0,0),(.095,.010,.065),14,6),eu(.35),(0,-.004,.135)),'scuro'); q.add(to([(.022,0),(.02,.012),(.004,.016)],8,asse='z',c=(0,.066,.142)),fregio,ol=False); agg(P,q,eu(-.06),(0,y,-.008),1,'testa')
def casco(P,slot='acciaio2',lampada=True,y=1.87,cresta=True):
    q=Q(); q.add(to([(.118,-.01),(.160,-.006),(.162,.006),(.124,.014),(.120,.06),(.092,.115),(.04,.140),(.004,.144)],26,sz=1.12),slot)
    if cresta: q.add(t([(0,.03,.135),(0,.11,.105),(0,.148,0),(0,.11,-.105),(0,.03,-.135)],[.012],6,14),'oro',ol=False)
    if lampada: q.add(to([(.030,0),(.046,.02),(.046,.05),(.038,.054)],14,asse='z',c=(0,.06,.115)),'oro'); q.add(to([(.037,.045),(.004,.060)],12,asse='z',c=(0,.06,.115),tappi=False),'gemma',ol=False)
    agg(P,q,eu(-.08),(0,y,-.008),1,'testa')
def occhiali(P,y=1.765,z=.098,vet='gemma',su_=False,r=.032):
    if su_: y,z=1.905,.094
    for s in (-1,1): oblo(P,(s*.041,y,z),r,'testa',eu(0 if not su_ else -.35,s*.22,0),vet,sb=False)
    H(P,tr((0,y,-.008),.116,.011,'y',26,6,sz=1.08,flat=1),'cuoio2',ol=False)
def baffi(P,slot='capelli',l=.085,su_=.03,r=.014):
    for s in (-1,1): H(P,t([(0,1.712,.122),(s*l*.5,1.702,.118),(s*l,1.712+su_*.6,.095),(s*l*1.1,1.712+su_*1.6,.088)],[r*.8,r,r*.6,.002],7,10),slot)
def maschera_gas(P,slot='cuoio2',vet='gemma',tubo_=True):
    H(P,sf((0,1.735,.02),(.112,.135,.118),18,12),slot); 
    for s in (-1,1): oblo(P,(s*.046,1.775,.118),.034,'testa',eu(0,s*.30,0),vet,sb=False)
    H(P,to([(.040,0),(.050,.02),(.050,.07),(.036,.078)],16,asse='z',c=(0,1.69,.105)),'oro'); H(P,to([(.036,.074),(.004,.08)],12,asse='z',c=(0,1.69,.105),tappi=False),'scuro',ol=False)
    if tubo_: P.add(t([(0,1.685,.17),(.04,1.60,.20),(.10,1.48,.20),(.13,1.36,.15)],[.022],9,30,bugna=lambda u,a:1+.16*math.sin(u*80)),'cuoio',osso='petto')
def barba(P,slot='capelli',l=.13,w=.075): H(P,t([(0,1.70,.082),(0,1.655,.10),(0,1.70-l,.095),(0,1.66-l*1.25,.075)],[w,w*.95,w*.6,.01],10,10,flat=.62,su=(0,0,1),bugna=lambda u,a:1+.09*math.sin(a*6+u*5)),slot)
def capelli(P,slot,pts,r): H(P,t(pts,r,8,max(8,len(pts)*4),bugna=lambda u,a:1+.10*math.sin(a*5)),slot)
# ---- posa con le mani al loro posto
def _min(f,x):
    s=.4; b=f(x)
    while s>.004:
        m=False
        for i in range(len(x)):
            for d in (s,-s):
                y=list(x); y[i]+=d; v=f(y)
                if v<b: x,b,m=y,v,True
        if not m: s*=.55
    return x
def posa(dx=None,sx=None,**k):
    """dx, sx: dove stanno le mani (mondo)"""
    g=k.pop('giu',0); k={a:v for a,v in k.items()}; G=posa_(**k)
    for s,tgt,A,B in ((-1,dx,4,5),(1,sx,6,7)):
        if tgt is None: continue
        T=np.array(tgt,float); T[1]+=g; C=G[2]@LOC[A]
        def mani(x): M=C@R4(x[0],x[1],x[2]); E=M@LOC[B]@R4(x[3]); return M,E,(E@np.array([0,-.385,0,1]))[:3],E[:3,3]
        def costo(x): _,_,h,e=mani(x); return ((h-T)**2).sum()*60+.02*(x[0]**2+x[1]**2)*.3+.03*max(0,s*-(e[0]-C[0,3])+.02)*10+(5*(x[3]-0)**2 if x[3]>0 else 0)+(3*(x[3]+2.5)**2 if x[3]<-2.5 else 0)+.03*max(0,e[1]-1.35)*10
        best=min((_min(costo,x0) for x0 in ([-.4,0,s*.3,-.6],[-1.2,0,s*.2,-.8],[.2,0,s*.6,-1.2])),key=costo); k[OSSI[A]]=tuple(best[:3]); k[OSSI[B]]=(best[3],0,0)
    return posa_(giu=g,**k)
def mano(G,lato): b=5 if lato<0 else 7; return (G[b]@np.array([0,-.385,0,1]))[:3]
def impugna(P,G,q,lato=-1,R=None,off=(0,0,0),s=1.):
    """q in coordinate sue, origine nella mano; R = rotazione nel mondo della scena"""
    b=5 if lato<0 else 7; M=RIP[b]@np.linalg.inv(G[b]); p=mano(G,lato)
    for W,F,sl,ol,_,an in q.p: W=W*s@(np.eye(3) if R is None else R).T+p+np.array(off); P.p.append((W@M[:3,:3].T+M[:3,3],F,sl,ol,b,an))
def appoggia(P,G,q,R=None,c=(0,0,0),s=1.,osso=0):
    """pezzo messo direttamente nella scena, a posa finita"""
    M=RIP[osso]@np.linalg.inv(G[osso])
    for W,F,sl,ol,_,an in q.p: W=W*s@(np.eye(3) if R is None else R).T+np.array(c); P.p.append((W@M[:3,:3].T+M[:3,3],F,sl,ol,osso,an))
PIEDI=dict(coscia_dx=(.22,0,-.10),gamba_dx=(.18,0,0),piede_dx=(-.02,0,0),coscia_sx=(-.30,0,.10),gamba_sx=(.28,0,0),piede_sx=(.02,0,0),giu=.035)
FERMO=dict(coscia_dx=(-.04,0,-.09),gamba_dx=(.05,0,0),coscia_sx=(-.10,0,.11),gamba_sx=(.12,0,0),giu=.005)

def gambe(P,slot,busto=None):
    """pantaloni dritti presi dal corpo semplice"""
    corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3'),cambia={'cuoio':slot},parte='giu')
def nudo_testa(P,slots):
    P.p=[p for p in P.p if not(isinstance(p[4],np.ndarray) and SLOT[p[2]] in slots and (p[4].argmax(1)==3).mean()>.5)]
