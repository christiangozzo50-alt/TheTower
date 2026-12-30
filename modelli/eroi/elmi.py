"""Tre elmi nuovi per il Cavaliere base (skin 0). Coordinate del gioco: x destra, y alto, z avanti.
elmo('A'|'B'|'C') restituisce il Pezzo pronto. Ogni pezzo segue l'osso della testa (3)."""
import math,numpy as np
import lib; from lib import *
BUONE=set();TIENI=[];_fu=lib.fuori
def _fuori(W,F): return F if id(F) in BUONE else _fu(W,F)
lib.fuori=_fuori
def gia(p): BUONE.add(id(p[1]));TIENI.append(p[1]);return p
T3={3:1}
def f1(pts): X=[p[0] for p in pts];Y=cr([[p[1]] for p in pts],len(pts)*12)[:,0];XX=cr([[p[0]] for p in pts],len(pts)*12)[:,0];o=np.argsort(XX);return lambda y:np.interp(y,XX[o],Y[o])
# ---- superficie di rotazione deformata: per ogni altezza larghezza, avanti, dietro, quanto il davanti e' a punta
def guscio(rx,zf,zb,k,ys,na=56,cz=-.012,off=0.):
    rx,zf,zb,k=[f1(q) if not callable(q) else q for q in(rx,zf,zb,k)];G=[]
    for y in ys:
        r=[]
        for i in range(na):
            a=TAU*i/na;s,c=math.sin(a),math.cos(a);X=rx(y)+off
            if c>=0: q=float(k(y));z=(zf(y)+off*(1+.45*q))*((1-q)*c+q*(1-abs(s))**.92)
            else: z=(zb(y)+off)*c
            r.append((s*X,y,z+cz))
        G.append(r)
    W,F=griglia(np.array(G,float),True);T=[]
    for a,b,c,d in F:
        xm=(W[a,0]+W[b,0]+W[c,0]+W[d,0]);T+=[(a,b,c),(a,c,d)] if xm>0 else [(a,b,d),(b,c,d)]
    # chiudi in cima
    n=na;top=(len(ys)-1)*n;W=np.vstack([W,W[top:top+n].mean(0)]);T+=[(top+i,top+(i+1)%n,len(W)-1) for i in range(n)]
    T=np.array(T);T=T[np.linalg.norm(np.cross(W[T[:,1]]-W[T[:,0]],W[T[:,2]]-W[T[:,0]]),axis=1)>1e-9]
    c=W.mean(0);v=W[T];nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);
    if np.median((nn*(v.mean(1)-c)).sum(1))<0:T=T[:,::-1]
    return W,T
def taglia(W,F,f):
    """divide i triangoli lungo f=0: ritorna punti, triangoli e quali stanno dentro (f<0)"""
    W=[np.array(w) for w in W];v=np.array(f(np.array(W)),float);v[abs(v)<2e-4]=-2e-4;v=list(v);C={};oF=[];oI=[]
    def me(a,b):
        k=(min(a,b),max(a,b))
        if k not in C:
            t=v[a]/(v[a]-v[b]);C[k]=len(W);W.append(W[a]+(W[b]-W[a])*t);v.append(0.)
        return C[k]
    for q in F:
        n=[v[i]<0 for i in q]
        if all(n) or not any(n):oF.append(tuple(q));oI.append(n[0]);continue
        j=next(i for i in range(3) if n[i]!=n[(i+1)%3] and n[i]!=n[(i+2)%3]);a,b,c=q[j],q[(j+1)%3],q[(j+2)%3];p,r=me(a,b),me(a,c)
        oF+=[(a,p,r),(p,b,c),(p,c,r)];oI+=[n[j],not n[j],not n[j]]
    return np.array(W),np.array(oF),np.array(oI)
def pulisci_(W,F):
    F=np.array(F);u,i=np.unique(F,return_inverse=True);return W[u],i.reshape(-1,3)
def norm_(W,F):
    N=np.zeros_like(W);n=np.cross(W[F[:,1]]-W[F[:,0]],W[F[:,2]]-W[F[:,0]])
    for k in range(3):np.add.at(N,F[:,k],n)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def orli(F):
    """bordi ordinati di una superficie aperta"""
    E={}
    S=set()
    for a,b,c in F:
        for e in((a,b),(b,c),(c,a)):S.add((int(e[0]),int(e[1])))
    for a,b in S:
        if (b,a) not in S:E.setdefault(a,[]).append(b)
    out=[]
    while E:
        s=next(iter(E));L=[s];c=s
        while c in E:
            n=E[c].pop()
            if not E[c]:del E[c]
            if n==s:break
            L.append(n);c=n
        if len(L)>5:out.append(L)
    return out
def lastra(W,F,sp):
    """bordo con spessore verso l'interno"""
    W,F=pulisci_(W,F);N=norm_(W,F);V=list(W);T=[tuple(int(x) for x in f) for f in F]
    for L in orli(F):
        o=len(V);V+=[W[i]-N[i]*sp for i in L];m=len(L)
        for i in range(m):a,b=L[i],L[(i+1)%m];T+=[(b,a,o+i),(b,o+i,o+(i+1)%m)]
    return np.array(V),T
def semplifica(L,W,passo):
    P=W[L];d=np.linalg.norm(np.roll(P,-1,0)-P,axis=1);s=np.r_[0,np.cumsum(d)];n=max(8,int(s[-1]/passo));t=np.linspace(0,s[-1],n,endpoint=False);Q=np.vstack([P,P[:1]]);Q=np.c_[[np.interp(t,s,Q[:,k]) for k in range(3)]].T
    return Q
class Elmo(Pezzo):
    def lam(s,W,F,slot,sp=.007,ol=True):s.add(gia(lastra(W,F,sp)),slot,ol=ol,osso=T3)
    def filo(s,P,r,slot='oro',n=6,flat=1.,chiuso=True,ol=False,su=(0,1,0)):s.add(tubo(np.array(P),np.atleast_1d(r),n,chiuso=chiuso,k=len(P),flat=flat,su=su),slot,ol=ol,osso=T3)
    def vuoto(s,W,F,f,prof=.018,slot='scuro'):
        """apre un buco (f<0) e ci mette dietro un fondo scuro; ritorna il guscio forato e l'orlo del buco"""
        W,F,I=taglia(W,F,f)
        Wd,Fd=pulisci_(W,F[I]);N=norm_(Wd,Fd)
        L=orli(Fd);V=Wd-N*prof;s.add(gia((V,[tuple(int(x) for x in q) for q in Fd])),slot,ol=False,osso=T3)
        return W,F[~I],[Wd[l] for l in L]
    def occhi(s,W,F,x,y,su=.0,r=(.0125,.0055,.004),inc=.22):
        B=BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F]);h=B.ray_cast(Vector((x,y,.5)),Vector((0,0,-1)))
        p=np.array(h[0])-V3(0,0,.013)+V3(0,0,su);s.due(muovi(sfera((0,0,0),r,12,6),euler(0,.35,inc),p),'gemma',osso=T3,ol=False)
def su_guscio(W,F):
    B=BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F])
    def g(a,y,su=.0,cz=-.012):
        d=V3(math.sin(a),0,math.cos(a));h=B.ray_cast(Vector(V3(0,y,cz)+d*.5),Vector(-d))
        return None if h[0] is None else np.array(h[0])+np.array(h[1])*su
    g.B=B;return g
def anello(E,g,y,r,slot='oro',su=.002,n=44,da=-PI,a=PI,flat=1.,ol=False):
    ch=abs(a-da)>TAU-.01;A=np.linspace(da,a,n,endpoint=not ch);P=[g(t,y(t) if callable(y) else y,su) for t in A];P=[p for p in P if p is not None];E.filo(P,r,slot,flat=flat,chiuso=ch,ol=ol)
def rivetti(E,g,L,r=.0042,slot='oro',su=.0005):
    for a,y in L:
        p=g(a,y,su)
        if p is None:continue
        n=p-V3(0,y,-.012);n[1]=0;n/=np.linalg.norm(n);E.add(muovi(sfera((0,0,0),(r,r,r*.6),8,5),base(n),p),slot,ol=False,osso=T3)
# ---- collo a lamelle, uguale per tutti: copre lo snodo
def collo(E,y0=1.600,y1=1.705,lar=1.):
    for i,(a,b,r0,r1) in enumerate(((y0,y0+.046,.100,.095),(y0+.034,y0+.078,.096,.092),(y0+.068,y1+.02,.092,.090))):
        r0*=lar;r1*=lar;W,T=guscio([(a,r0),(b,r1)],[(a,r0*1.06),(b,r1*1.05)],[(a,r0*1.06),(b,r1*1.05)],lambda y:.12,np.linspace(a,b,3),40,-.012)
        W,T,I=taglia(W,T,lambda w:w[:,1]-(b-.0005));E.lam(W,T[I],'acciaio2' if i%2 else 'acciaio',.005)
# ---- piume
def ciuffo(E,rad,asse,larg,slot,n=9,k=12,osso=T3,flat=.42,ol=True):
    P=cr(asse,k)+np.array(rad);E.add(tubo(P,larg,n,k=k,flat=flat,su=(1,0,0)),slot,osso=osso,ol=ol)
def pennacchio(E,base_,strati):
    for ang,asse,larg,slot in strati:
        Q=np.array(asse,float);R=np.c_[Q[:,2]*math.sin(ang)*-1,Q[:,1],Q[:,2]*math.cos(ang)];ciuffo(E,base_,R,larg,slot)
Y=lambda a,b,n,p=1.:a+(b-a)*(1-(1-np.linspace(0,1,n))**p)
def calotta(y0,y1,yt,n1,n2):
    """altezze: dritte sotto, fitte verso la cima"""
    return np.r_[np.linspace(y0,y1,n1,endpoint=False),y1+(yt-y1)*np.sin(np.linspace(0,PI/2,n2))]
def cupola(r,y1,yt,p=2.):
    return lambda y:r*max(0,1-max(0,(y-y1)/(yt-y1))**p)**(1/p)+1e-4
def unisci(sotto,y1,yt,p=2.):
    g=f1(sotto);r=float(g(y1));c=cupola(r,y1,yt,p);return lambda y:g(y) if y<y1 else c(y)

# ================================================================ A: bacinetto a visiera appuntita
def elmo_A(piume=True,occhi=False):
    E=Elmo('elmo_A');collo(E)
    y1,yt=1.845,1.985
    rx=unisci([(1.62,.094),(1.67,.092),(1.72,.100),(1.78,.113),(1.845,.116)],y1,yt,1.75);zb=unisci([(1.62,.096),(1.67,.098),(1.72,.112),(1.78,.130),(1.845,.134)],y1,yt,1.8);zf=unisci([(1.62,.094),(1.72,.108),(1.845,.120)],y1,yt,1.75)
    ys=calotta(1.655,y1,yt,8,10);W,F=guscio(rx,zf,zb,lambda y:.18,ys);g=su_guscio(W,F)
    apri=lambda w:np.maximum(np.abs(w[:,0])-.096,np.maximum(w[:,1]-1.838,-w[:,2]+.01))
    Wc,Fc,I=taglia(W,F,apri);E.lam(Wc,Fc[~I],'acciaio')
    # visiera: guscio piu' largo, col muso a punta
    vrx=[(1.655,.088),(1.70,.104),(1.76,.121),(1.81,.1255),(1.868,.1235)];vzf=[(1.655,.112),(1.695,.152),(1.735,.196),(1.765,.200),(1.800,.170),(1.835,.150),(1.868,.136)]
    vk=[(1.655,.45),(1.70,.80),(1.76,.95),(1.80,.80),(1.84,.50),(1.868,.30)]
    Wv,Fv=guscio(vrx,vzf,[(1.65,.10),(1.87,.12)],vk,np.linspace(1.655,1.868,17),72)
    lato=lambda w:-(w[:,2]-(-.004+.030*np.clip((1.80-w[:,1])/.14,0,1)**1.5))
    Wv,Fv,I=taglia(Wv,Fv,lambda w:np.maximum(lato(w),w[:,1]-(1.858-.030*np.clip((np.abs(w[:,0])-.03)/.10,0,1)**2)));Fv=Fv[I]
    # fessura inclinata, cattiva
    x_=lambda w:np.abs(w[:,0]);oc=lambda w:np.maximum(np.abs(w[:,1]-(1.7985+.17*x_(w)))-(.0088*np.clip((.104-x_(w))/.05,0,1)**.5+.0002),np.maximum(.007-x_(w),x_(w)-.104))
    Wv,Fv,I=taglia(Wv,Fv,oc);Wd,Fd=pulisci_(Wv,Fv[I]);N=norm_(Wd,Fd);E.add(gia((Wd-N*.016,[tuple(int(q) for q in t) for t in Fd])),'scuro',ol=False,osso=T3)
    fess=[Wd[l] for l in orli(Fd)];Fv=Fv[~I]
    # fori per il respiro, solo sotto
    gv=su_guscio(Wv,Fv);E.lam(Wv,Fv,'acciaio',.008)
    for L in fess:E.filo(semplifica(list(range(len(L))),L,.010),.0030,'acciaio2',5,ol=False)
    for s in(1,-1):
        for x,y in((.030,1.752),(.045,1.746),(.060,1.742),(.030,1.732),(.044,1.727),(.057,1.724),(.030,1.712),(.042,1.709)):
            h=gv.B.ray_cast(Vector((s*x,y,.5)),Vector((0,0,-1)))
            if h[0] is not None:E.add(muovi(sfera((0,0,0),(.0042,.0052,.0022),7,4),base(np.array(h[1])),np.array(h[0])),'scuro',ol=False,osso=T3)
    # spigolo dorato sul muso, orlo superiore, perni
    sp=[gv.B.ray_cast(Vector((0,y,.5)),Vector((0,0,-1)))[0] for y in np.linspace(1.856,1.672,20)];E.filo([np.array(p)+V3(0,0,.0012) for p in sp if p],[.0035,.0050,.0062,.0045],'oro',6,chiuso=False)
    orl=[gv(a,1.858-.030*min(1,max(0,(abs(math.sin(a))*.1235-.03)/.10))**2-.003,.002) for a in np.linspace(-1.50,1.50,30)];E.filo([p for p in orl if p is not None],.0050,'oro',6,chiuso=False)
    E.due(muovi(tornio([(.0,-.004),(.0175,-.004),(.0175,.004),(.012,.009),(.0,.011)],14,asse='x'),None,(.1235,1.815,-.004)),'oro',osso=T3)
    # cresta sulla calotta
    cre=[g.B.ray_cast(Vector(V3(0,1.845,-.012)+V3(0,math.sin(t),math.cos(t))*.5),Vector(-V3(0,math.sin(t),math.cos(t))))[0] for t in np.linspace(.15,2.75,24)];E.filo([np.array(p) for p in cre if p],[.0055,.0085,.0095,.0085,.005],'acciaio',6,chiuso=False,su=(1,0,0),flat=.7)
    anello(E,g,1.668,.0050,'oro',.002)
    if occhi:   # braci dietro la fessura
        E.due(muovi(sfera((0,0,0),(.022,.0045,.004),12,6),euler(0,.45,.17),(.052,1.8073,.1255)),'gemma',osso=T3,ol=False)
    if not piume: return E
    # pennacchio che parte da dietro e scende morbido
    b=V3(0,1.968,-.055);E.add(muovi(tornio([(.0165,-.014),(.0165,.006),(.0125,.016),(.0155,.024)],12),euler(-.55,0,0),b),'oro',osso=T3)
    A=[(0,.018,-.010),(0,.075,-.038),(0,.098,-.098),(0,.058,-.170),(0,-.030,-.212),(0,-.125,-.226)]
    pennacchio(E,b,[(0,A,[.012,.034,.044,.040,.028,.003],'stoffa'),(.30,[(x,y*.92,z*.96) for x,y,z in A],[.010,.028,.036,.032,.021,.003],'stoffa2'),(-.30,[(x,y*.92,z*.96) for x,y,z in A],[.010,.028,.036,.032,.021,.003],'stoffa2')])
    return E
# ================================================================ B: barbuta reale con la T e gli occhi accesi
def elmo_B(corona=True,cresta=True):
    E=Elmo('elmo_B');collo(E,lar=.98)
    y1,yt=1.850,1.975
    rx=unisci([(1.645,.108),(1.69,.101),(1.74,.105),(1.80,.117),(1.850,.119)],y1,yt,2.1);zf=unisci([(1.645,.142),(1.69,.136),(1.74,.134),(1.80,.134),(1.850,.130)],y1,yt,2.1);zb=unisci([(1.645,.130),(1.69,.116),(1.74,.117),(1.80,.132),(1.850,.135)],y1,yt,2.1)
    k=f1([(1.645,.60),(1.72,.50),(1.80,.32),(1.86,.22),(1.98,.05)])
    W,F=guscio(rx,zf,zb,k,calotta(1.645,y1,yt,14,11),72)
    # orlo basso: scende a punta davanti, si alza ai lati
    W,F,I=taglia(W,F,lambda w:(1.652+.030*np.clip(np.abs(w[:,0])/.10,0,1)**1.5*np.clip((w[:,2]+.07)/.09,0,1)**2)-w[:,1]);F=F[I]
    def T_(w):
        x=np.abs(w[:,0]);y=w[:,1]
        occhi=np.maximum(np.maximum(y-(1.822+.10*x),(1.790+.23*x*np.clip(x/.05,0,1))-y),x-.092)
        fend=np.maximum(np.maximum(y-1.800,1.640-y),x-(.0085+.16*np.clip(1.795-y,0,1)*.62*np.clip((1.80-y)/.10,0,1)))
        return np.maximum(np.minimum(occhi,fend),-w[:,2])
    Wo,Fo=W.copy(),F.copy()
    W,F,L=E.vuoto(W,F,T_,.026);g=su_guscio(Wo,Fo);E.lam(W,F,'acciaio',.011)
    for l in L:E.filo(semplifica(list(range(len(l))),l,.011),.0048,'oro',6)
    E.occhi(Wo,Fo,.044,1.8125,r=(.0165,.0062,.004),inc=.20,su=.0)
    # corona bassa: fascia e punte
    anello(E,g,1.846,.0068,'oro',.0035,56,flat=1.);anello(E,g,1.871,.0045,'oro',.0035,56)
    for a,pf in() if not corona else ((0,1.35),(.34,.92),(-.34,.92),(.66,.62),(-.66,.62)):
        p=g(a,1.872,.003);q=g(a,1.852,.004)
        n=p-V3(0,p[1],-.012);n/=np.linalg.norm(n);Bn=base(n);h=.040*pf
        E.add(muovi(piastra([(-.0115,-.012),(.0115,-.012),(.0135,.008),(.0055,h*.55),(0,h),(-.0055,h*.55),(-.0135,.008)],.006,.0015,'xy'),Bn,p+n*.002),'oro',osso=T3)
    p=g(0,1.862,.008);E.add(muovi(gemma_((0,0,0),(.0125,.0155,.008),6),None,p),'gemma',osso=T3)
    for a in(.90,-.90,2.2,-2.2):p=g(a,1.859,.005);n=p-V3(0,p[1],-.012);n/=np.linalg.norm(n);E.add(muovi(gemma_((0,0,0),(.0075,.0085,.005),6),base(n),p),'gemma',ol=False,osso=T3)
    # orlo basso
    def yb(t):
        p=g(t,1.70);x=abs(p[0]);return 1.655+.030*min(1,x/.10)**1.5*min(1,max(0,(p[2]+.07)/.09))**2
    P=[g(t,yb(t),.001) for t in np.linspace(.16,TAU-.16,56)];E.filo([p for p in P if p is not None],.0050,'oro',6,chiuso=False)
    if not cresta: return E
    # cresta a spazzola, dalla fronte alla nuca
    c=V3(0,1.850,-.014);n=26;G=[];S=[]
    for t in np.linspace(.55,3.02,n):
        d=V3(0,math.sin(t),math.cos(t));h=g.B.ray_cast(Vector(c+d*.5),Vector(-d));p=np.array(h[0]);u=(t-.55)/2.47;S.append(p+d*.002);alt=.018+.066*math.sin(PI*min(1,u*.86+.13))**.75;w=.0155*(.45+.55*min(1,u*5));alt*=.55+.45*min(1,u*5)
        G.append([p+V3(-w*.75,0,0),p+d*alt*.55+V3(-w*1.25,0,0),p+d*alt*.92+V3(-w*.75,0,0),p+d*alt*1.02,p+d*alt*.92+V3(w*.75,0,0),p+d*alt*.55+V3(w*1.25,0,0),p+V3(w*.75,0,0)])
    G=np.array(G);
    for i in range(n):G[i,1:6]+=((i%2)*-.0045)*(G[i,3]-G[i,0])/np.linalg.norm(G[i,3]-G[i,0])
    Wq,Fq=griglia(G,True);m=7;Fq+=[tuple(range(m)),tuple((n-1)*m+q for q in range(m))];E.add((Wq,Fq),'stoffa',osso=T3)
    E.filo(S,[.012,.0145,.0145,.012],'oro',6,chiuso=False,su=(1,0,0),ol=True)
    # coda della cresta sulla schiena
    b=S[-1];ciuffo(E,b,[(0,.012,-.006),(0,-.008,-.052),(0,-.075,-.078),(0,-.165,-.080)],[.014,.028,.026,.003],'stoffa',flat=.6);ciuffo(E,b,[(0,.018,-.004),(0,.006,-.040),(0,-.050,-.064),(0,-.120,-.068)],[.010,.022,.020,.003],'stoffa2',flat=1.05)
    return E
# ================================================================ C: celata da battaglia con barbozza
def elmo_C():
    E=Elmo('elmo_C');collo(E)
    # barbozza: protegge mento e collo, sale a punta sul naso
    Wb,Fb=guscio([(1.625,.104),(1.67,.100),(1.72,.108),(1.80,.112)],[(1.625,.128),(1.67,.134),(1.715,.150),(1.76,.144),(1.80,.132)],[(1.62,.10),(1.80,.11)],[(1.625,.35),(1.70,.62),(1.80,.42)],np.linspace(1.625,1.800,13),64)
    Wb,Fb,I=taglia(Wb,Fb,lambda w:np.maximum(w[:,1]-(1.790-.030*np.clip(np.abs(w[:,0])/.10,0,1)**1.4),-w[:,2]-.03));Fb=Fb[I]
    gb=su_guscio(Wb,Fb);E.lam(Wb,Fb,'acciaio',.008)
    ob=[gb(a,1.788-.030*min(1,abs(math.sin(a))*1.12)**1.4,.001) for a in np.linspace(-1.55,1.55,30)];E.filo([p for p in ob if p is not None],.0050,'oro',6,chiuso=False)
    for y in(1.690,1.722):
        q=[gb(a,y+.012*abs(math.sin(a)),.001) for a in np.linspace(-1.5,1.5,26)];E.filo([p for p in q if p is not None],.0030,'acciaio',5,chiuso=False)
    # fondo scuro nella fessura e occhi
    Wd,Fd=guscio([(1.74,.098),(1.86,.104)],[(1.74,.112),(1.86,.112)],[(1.74,.1),(1.86,.1)],lambda y:.25,np.linspace(1.745,1.86,5),36);Wd,Fd,I=taglia(Wd,Fd,lambda w:-w[:,2]-.01);E.add(gia((Wd,[tuple(int(q) for q in t) for t in Fd[I]])),'scuro',ol=False,osso=T3)
    E.occhi(Wd,Fd,.043,1.803,r=(.0150,.0052,.004),inc=.16,su=.0135)
    # coppo: tondo e basso davanti, coda lunga dietro
    y1,yt=1.862,1.974
    rx=unisci([(1.700,.118),(1.75,.121),(1.80,.126),(1.862,.123)],y1,yt,2.15);zf=unisci([(1.70,.150),(1.80,.150),(1.862,.139)],y1,yt,2.15);zb=unisci([(1.700,.206),(1.725,.186),(1.76,.164),(1.80,.147),(1.862,.139)],y1,yt,2.1)
    k=f1([(1.70,.42),(1.80,.36),(1.88,.18),(1.98,.02)])
    W,F=guscio(rx,zf,zb,k,calotta(1.700,y1,yt,12,11),72)
    def bordo(w): # quota dell'orlo: alto davanti (vista), scende verso la nuca
        t=np.clip((.075-w[:,2])/.17,0,1);t=t*t*(3-2*t);return 1.818-.011*np.clip(1-np.abs(w[:,0])/.07,0,1)-t*.098
    W,F,I=taglia(W,F,lambda w:bordo(w)-w[:,1]);F=F[I];g=su_guscio(W,F);E.lam(W,F,'acciaio',.009)
    lo=[l for l in orli(F) if len(l)>20]
    for l in lo:E.filo(semplifica(l,W,.012),.0058,'acciaio2',6,ol=True)
    # rinforzo della fronte: piastra sagomata a punta
    fr=lambda w:np.maximum(np.maximum(w[:,1]-(1.893-.35*np.abs(w[:,0])+.022*np.clip(1-np.abs(w[:,0])/.03,0,1)),1.828+.06*np.abs(w[:,0])-w[:,1]),-w[:,2]+.02)
    Wf,Ff=guscio(rx,zf,zb,k,calotta(1.700,y1,yt,12,11),72,off=.0065);Wf,Ff,I=taglia(Wf,Ff,fr);E.lam(Wf,Ff[I],'acciaio2',.008)
    gf=su_guscio(Wf,Ff);rivetti(E,gf,[(a,1.840+.006*abs(math.sin(a))) for a in np.linspace(-1.02,1.02,9)],.0044,'oro')
    # costola centrale tagliente
    c=V3(0,1.850,-.012);S=[]
    for t in np.linspace(.50,3.10,24):
        d=V3(0,math.sin(t),math.cos(t));h=g.B.ray_cast(Vector(c+d*.5),Vector(-d))
        if h[0]:S.append(np.array(h[0]))
    E.filo(S,[.005,.010,.0115,.010,.004],'acciaio',4,chiuso=False,su=(1,0,0),flat=.55,ol=True)
    # lamelle sulla coda
    for q in(1.768,1.744):anello(E,g,q,.0030,'acciaio2',.001,26,PI-1.02,PI+1.02)
    E.due(muovi(tornio([(.0,-.004),(.0150,-.004),(.0150,.004),(.010,.008),(.0,.010)],12,asse='x'),None,(.1240,1.822,-.010)),'oro',osso=T3)
    # segni di battaglia
    for p,q in(((.45,1.925),(.80,1.885)),((-.62,1.905),(-.80,1.868)),((-1.05,1.90),(-1.32,1.872))):
        P=[g(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,-.0004) for t in np.linspace(0,1,7)];E.filo([x for x in P if x is not None],[.0004,.0024,.0020,.0004],'acciaio2',4,chiuso=False)
    # piuma bassa, stesa all'indietro
    b=V3(0,1.955,-.062);E.add(muovi(tornio([(.0150,-.014),(.0150,.004),(.0115,.012),(.0145,.020)],12),euler(-.95,0,0),b),'oro',osso=T3)
    A=[(0,.010,-.012),(0,.040,-.055),(0,.036,-.118),(0,-.010,-.180),(0,-.085,-.215)]
    pennacchio(E,b,[(0,A,[.011,.030,.036,.026,.003],'stoffa'),(.26,[(x,y*.85-.004,z*.95) for x,y,z in A],[.009,.025,.029,.020,.003],'stoffa2'),(-.26,[(x,y*.85-.004,z*.95) for x,y,z in A],[.009,.025,.029,.020,.003],'stoffa2')])
    return E
ELMI={'A':elmo_A,'B':elmo_B,'C':elmo_C}
