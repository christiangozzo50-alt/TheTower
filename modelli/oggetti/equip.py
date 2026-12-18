"""Equipaggiamento nuovo: 28 temi (4 per rarità), ognuno con elmo, fregio (per chi porta già cappello o cappuccio), corazza e guanti."""
from bestie import *
import sys; sys.path.insert(0,'/home/claude/t')
def metti(P,Q,R=None,t=(0,0,0),s=1.,osso='='): P.copia(Q,lambda p:muovi(p,R,t,s),osso)
# ================================================================ TESTA
TC=V3(0,1.8207,-.0205); TR=V3(.136,.156,.152)
def ang(t): return (t+PI)%TAU-PI
def orlo(tipo):
    """altezza del bordo dell'elmo intorno alla testa (0 = davanti)"""
    if tipo=='aperto': return lambda a:lerp(lerp(1.820,1.676,sm(abs(a),.58,1.12)**.8),1.725,sm(abs(a),1.45,2.2))
    if tipo=='chiuso': return lambda a:lerp(lerp(1.812,1.652,sm(abs(a),.36,.78)**.75),1.70,sm(abs(a),1.3,2.3))
    if tipo=='corto': return lambda a:lerp(1.822,1.79,sm(abs(a),.6,1.6))
    if tipo=='celata': return lambda a:lerp(lerp(1.818,1.745,sm(abs(a),.72,.95)),1.665,sm(abs(a),1.5,2.5))
    if tipo=='cuffia': return lambda a:lerp(1.838,1.640,sm(abs(a),.52,.98)**.7)
    if tipo=='cappuccio': return lambda a:lerp(1.880,1.625,sm(abs(a),.50,1.15)**.75)
def calotta(P,tipo,slot,bordo='oro',rilievo=None,off=0,osso=3,ncol=44,nr=11,sp=.009,sv=None,rb=.0075):
    h=orlo(tipo); a=sorted(set([round(x,4) for x in np.linspace(-PI,PI,ncol,endpoint=False)])); A=np.array(a)
    cor={'aperto':.80,'chiuso':.54,'celata':.83,'cuffia':.70,'cappuccio':.76}.get(tipo)
    if cor: 
        for s in (-1,1):
            for d in (-.18,-.09,0,.09,.18): k=np.argmin(abs(A-s*(cor+d))); A[k]=s*(cor+d)
        A=np.unique(A)
    n=len(A); G=np.zeros((nr,n,3)); I=np.zeros((nr,n,3)); orl=[]
    for j,t in enumerate(A):
        yh=h(t); cm=np.clip((yh-TC[1])/TR[1],-1,1); fi=math.acos(cm) if yh>TC[1] else PI/2; giu=max(0,TC[1]-yh); L=fi*.145+giu
        for i in range(nr):
            s=L*(i+.25 if i==0 else i)/(nr-1)
            if s<=fi*.145: f=s/.145; y=TC[1]+TR[1]*math.cos(f); r=math.sin(f); 
            else: y=TC[1]-(s-fi*.145); r=1-.17*((TC[1]-y)/.16)**1.7
            u=i/(nr-1); e=off+(rilievo(t,u,y) if rilievo else 0)
            for M,o in ((G,0),(I,-sp)):
                k=1+(e+o)/.145; M[i,j]=(math.sin(t)*TR[0]*r*k,TC[1]+(y-TC[1])*(k if y>TC[1] else 1),TC[2]+math.cos(t)*TR[2]*r*k)
            if sv: 
                d=sv(t,u); G[i,j]+=d; I[i,j]+=d
        orl.append((G[-1,j]+I[-1,j])/2)
    W,F=griglia(G,True); top=G[0].mean(0)+V3(0,.004,0); W=np.vstack([W,top]); F+=[(j,(len(W)-1),(j+1)%n) for j in range(n)]; F=[f[::-1] for f in F]
    W2,F2=griglia(I[2:],True); m=len(W); W=np.vstack([W,W2]); F+=[tuple(i+m for i in f) for f in F2]; R2=(nr-3)*n
    F+=[((nr-1)*n+j,(nr-1)*n+(j+1)%n,m+R2+(j+1)%n,m+R2+j) for j in range(n)][::1]
    P.add((W,F),slot,osso=osso)
    if bordo: P.add(tubo(np.array(orl),[rb],6,chiuso=True,k=n),bordo,osso=osso)
    return np.array(orl)
def sul(a,y,o=0):
    """punto sull'elmo all'angolo a e all'altezza y, normale verso fuori"""
    f=math.sqrt(max(0,1-((y-TC[1])/TR[1])**2)) if y>TC[1] else 1
    p=V3(math.sin(a)*TR[0]*f,y,TC[2]+math.cos(a)*TR[2]*f); n=V3(math.sin(a)*f/TR[0],(y-TC[1])/TR[1]**2 if y>TC[1] else 0,math.cos(a)*f/TR[2]); n/=np.linalg.norm(n); return p+n*o,n
def costola(P,slot,a0=0,a1=PI,r=.011,y0=1.83,k=18,flat=1):
    """nervatura che passa sopra la calotta da un angolo all'altro"""
    p0,_=sul(a0,y0); p1,_=sul(a1,y0); Q=[]
    for q in np.linspace(0,1,k): d=lerp(p0-TC,p1-TC,q); 
    for q in np.linspace(0,PI,k):
        v=(p0-TC)*math.cos(q)+V3(0,TR[1],0)*math.sin(q) if q<=PI/2 else (p1-TC)*-math.cos(q)+V3(0,TR[1],0)*math.sin(q); Q.append(TC+v*1.01)
    P.add(tubo(Q,[r*.7,r,r*.7],8,k,flat=flat),slot,osso=3)
def borchie(P,A,y,r=.0085,slot='acciaio2'): 
    for a in A: p,n=sul(a,y); P.add(sfera(p,r,8,5),slot,ol=False,osso=3)
class Mod:
    """dove si appoggiano gli ornamenti: sull'elmo o sul fregio"""
    def __init__(s,elmo): s.e=elmo; s.k=.0 ; s.k=1. if elmo else 1.16; s.osso=3 if elmo else None
    def p(s,a,y=0,o=0):
        if s.e: return sul(a,1.845+y,o)[0]
        return V3(math.sin(a)*(.121+o),y*1.18,math.cos(a)*(.121+o))
    def n(s,a): return V3(math.sin(a),0,math.cos(a))
def cerchio(P,slot='acciaio',bordo='oro',h=.020,bugna=None,r=.122):
    """fascia del fregio"""
    P.add(tornio([(r-.006,-h),(r+.004,-h),(r+.009,-h*.5),(r+.009,h*.5),(r+.004,h),(r-.006,h),(r-.006,-h)],40,tappi=False),slot)
    if bordo: P.add(toro((0,h,0),r+.002,.0055,'y',40,6),bordo); P.add(toro((0,-h,0),r+.002,.0055,'y',40,6),bordo)
def gem(P,M,a=0,y=0,r=.020,slot='gemma',b='oro',o=.010):
    p=M.p(a,y,o); B=base(M.n(a)); k=M.k; P.add(muovi(gemma_((0,0,0),(r,r*1.2,r*.7),8),B,p,k),slot,ol=False,osso=M.osso)
    if b: P.add(muovi(toro((0,0,-.002),r*1.12,r*.24,'z',16,6),B,p,(k,k*1.2,k)),b,osso=M.osso)
def testa_bestia(P,M,Q,s,y=.03,o=0,giu=-.30): metti(P,Q,euler(giu),M.p(0,y,o),s*M.k,M.osso)
def ali(P,M,n=6,l=.17,a=1.45,y=.0,apre=1.2,slot='acciaio',slot2='oro',fuori=.35,ind=.25,strati=2,o=.0):
    for s in (-1,1):
        Q=ala(n,1.,apre,slot,slot2,strati); R=euler(0,0,-fuori)@euler(0,0,0); p=M.p(a,y,o); f=lambda q:muovi(q,euler(0,-ind,0)@R,p,l*M.k); g=(lambda q:f(q)) if s>0 else (lambda q:specchia(f(q))); P.copia(Q,g,M.osso)
def corna_(P,M,pts,r,a=1.25,y=.02,slot='osso',anelli=5,base_='oro',k=16):
    p=M.p(a,y,-.008); q=np.array(pts,float)*M.k+p
    for s in (-1,1):
        w=tubo(q,[r*M.k*v for v in (1,.95,.78,.5,.05)],9,k,bugna=lambda t,b:1+.09*max(0,math.sin(t*anelli*TAU))*(1-t)); P.add(w if s>0 else specchia(w),slot,osso=M.osso)
        if base_: d=q[1]-q[0]; d/=np.linalg.norm(d); w=tubo([q[0],q[0]+d*.018*M.k],[r*1.28*M.k,r*1.15*M.k],12,3); P.add(w if s>0 else specchia(w),base_,osso=M.osso)
def punte(P,M,n,h,w,slot='oro',alt=.6,a0=0,arco=TAU,ap=.12,seme=0,sez='lama',y=.0):
    for i in range(n):
        a=a0+arco*i/n if arco>=TAU-.01 else a0-arco/2+arco*i/(n-1); H=h*(1 if i%2==0 else alt)*M.k; d=M.n(a); p=M.p(a,y,.004); B=base(d); up=V3(0,1,0)+d*ap; t=tubo([p-V3(0,.012,0),p+up*H*.45,p+up*H],[w*.8*M.k,w*M.k,.002],6,5,flat=.45,su=d); P.add(t,slot,osso=M.osso)
def sopra(P,M,Q,s,R=None,y=0,z=0,osso=None): metti(P,Q,R,(0,1.97+y,TC[2]+z),s,3)
def cresta(P,M,slot='stoffa',n=15,l=.10,tras=False,base_='oro'):
    """pennacchio: lungo (avanti-dietro) o di traverso"""
    if M.e:
        for i in range(n):
            q=lerp(-.95,1.75,i/(n-1)) if not tras else lerp(-1.25,1.25,i/(n-1)); d=V3(0,math.cos(q),-math.sin(q)) if not tras else V3(math.sin(q),math.cos(q),-.05); c=TC+d*TR*1.02; ciuffo(P,c+d*.012,d+(V3(0,.1,-.45) if not tras else V3(0,0,-.10)),l*(1.1-.25*abs(i/(n-1)-.45)),.019,slot,n=6,k=4,su=(1,0,0) if not tras else (0,0,1)); P.p[-1]=(*P.p[-1][:4],3,40)
        if base_:
            Q=[TC+(V3(0,math.cos(q),-math.sin(q)) if not tras else V3(math.sin(q),math.cos(q),0))*TR*1.02 for q in np.linspace(*((-1.05,1.8) if not tras else (-1.35,1.35)),16)]; P.add(tubo(Q,[.013],8,16),base_,osso=3)
    else:
        for i in range(n):      # intorno al cappello: ventaglio dietro
            a=PI+lerp(-1.1,1.1,i/(n-1)); ciuffo(P,M.p(a,.005,.002),M.n(a)*.55+V3(0,1,0),l*1.25,.021,slot,su=np.cross(M.n(a),(0,1,0)))
# ---------------------------------------------------------------- disegni della testa
def elmo(t,P,M):
    """t: nome del tema. M.e: elmo intero, altrimenti solo il fregio"""
    e=M.e; o=3
    if t=='brigante':
        if e:
            calotta(P,'cappuccio','stoffa','cuoio2',lambda a,u,y:.010+.005*math.sin(a*7+u*4)*u+.016*sm(abs(a),2.2,3.1)*math.sin(u*PI),rb=.006); P.add(tubo([TC+V3(0,.12,-.12),TC+V3(0,.10,-.20),TC+V3(0,.02,-.25)],[.06,.038,.004],9,8),'stoffa',osso=3)
            for k in range(26): 
                pass
            P.add(tubo([sul(q,1.853,.016)[0] for q in np.linspace(-PI,PI,34,endpoint=False)],[.014],8,chiuso=True,k=34,flat=.45,su=(1,0,0)),'cuoio',osso=3); borchie(P,[-.6,-.2,.2,.6,1.1,-1.1],1.853,.0075); P.p[-6:]=[(w+(w.mean(0)-TC)*V3(.13,0,.13),f,*z) for w,f,*z in P.p[-6:]]
        else: cerchio(P,'cuoio','cuoio2',.022); [P.add(sfera(M.p(a,0,.010),.010,8,5),'acciaio2',ol=False) for a in np.linspace(0,TAU,12,endpoint=False)]; P.add(tubo([M.p(PI,0,.0),M.p(PI-.15,-.03,.05),M.p(PI-.2,-.10,.06)],[.018,.022,.004],7,7,flat=.5),'stoffa'); P.add(tubo([M.p(PI,0,.0),M.p(PI+.25,-.02,.05),M.p(PI+.35,-.075,.07)],[.018,.022,.004],7,7,flat=.5),'stoffa')
        metti(P,coltello(),euler(0,0,.9)@euler(0,0,0),M.p(1.0,.0,.022),.085*M.k,M.osso) if not e else None
    elif t=='miliziano':
        if e:
            calotta(P,'corto','acciaio',None,lambda a,u,y:.006); costola(P,'acciaio2',r=.010); costola(P,'acciaio2',PI/2,-PI/2,r=.010)
            R=[]; 
            for i,(r,dy) in enumerate(((1.02,0),(1.22,-.010),(1.50,-.034),(1.53,-.040),(1.50,-.046),(1.2,-.022),(.98,-.014))): R.append([(math.sin(a)*TR[0]*r,1.822+dy,TC[2]+math.cos(a)*TR[2]*r) for a in np.linspace(0,TAU,36,endpoint=False)])
            W,F=griglia(np.array(R),True); P.add((W,[f[::-1] for f in F]),'acciaio',osso=3); borchie(P,np.linspace(0,TAU,12,endpoint=False),1.838,.008); P.add(sfera((0,1.985,TC[2]),.016,10,7),'acciaio2',osso=3)
            for s in (-1,1): P.add(tubo([(s*.130,1.80,-.02),(s*.118,1.72,.01),(s*.075,1.655,.04),(0,1.638,.055)],[.008],6,10,flat=.6),'cuoio',osso=3)
        else:
            cerchio(P,'acciaio','acciaio2',.018); P.add((lambda q:(q[0],[f[::-1] for f in q[1]]))(tornio([(.122,-.022),(.185,-.038),(.190,-.033),(.185,-.028),(.124,-.010)],36,tappi=False)),'acciaio'); [P.add(sfera(M.p(a,.0,.010),.009,8,5),'acciaio2',ol=False) for a in np.linspace(0,TAU,10,endpoint=False)]
    elif t=='cacciatore':
        if e:
            calotta(P,'aperto','cuoio',None,lambda a,u,y:.004)
        else: cerchio(P,'cuoio','cuoio2',.016)
        for q in range(2):
            for i in range(26): a=TAU*(i+.5*q)/26; ciuffo(P,M.p(a,-.006+.022*q,.004),M.n(a)*1.0+V3(.25*math.sin(i*1.7),.55*(1 if q else -.5),.0),.050*M.k,.020*M.k,'pelo' if q else 'capelli',n=5,k=4); P.p[-1]=(*P.p[-1][:4],M.osso,40)
        # coda di volpe dietro
        c=M.p(PI-.35,.0,.02); P.add(tubo([c,c+V3(.03,-.03,-.05)*M.k,c+V3(.05,-.12,-.07)*M.k,c+V3(.045,-.21,-.04)*M.k],[.018,.034,.036,.004],9,12,bugna=lambda q,a:1+.12*math.sin(q*22+a*3)),'pelo',osso=M.osso)
        for s in (-1,1): Q=Pezzo('o'); Q.add(tubo([(0,0,0),(0,.05,-.004),(0,.105,-.018)],[.036,.028,.002],8,6,flat=.4,su=(0,0,1)),'pelo'); Q.add(tubo([(0,.008,.012),(0,.05,.008),(0,.085,-.008)],[.020,.016,.001],7,5,flat=.3,su=(0,0,1)),'cuoio2',ol=False); metti(P,Q,euler(-.1,0,-s*.35),M.p(s*.75,.035,-.006),M.k,M.osso)
    elif t=='maglia':
        if e:
            calotta(P,'cuffia','acciaio','cuoio',lambda a,u,y:.006+.0035*math.sin(a*26+(round(u*10)%2)*PI)*math.sin(u*40*1.2),ncol=78,nr=15); P.add(tornio([(.112,1.672),(.122,1.650),(.126,1.622),(.120,1.598),(.104,1.590)],34,c=(0,0,-.014),sz=.98,tappi=False),'acciaio',osso={3:.6,2:.4})
            P.add(tubo([sul(q,1.868,.012)[0] for q in np.linspace(-PI,PI,34,endpoint=False)],[.012],8,chiuso=True,k=34,flat=.5,su=(1,0,0)),'acciaio2',osso=3); costola(P,'acciaio2',r=.010,y0=1.868)
        else:
            cerchio(P,'acciaio2','acciaio2',.012); 
            for q in range(3):
                for i in range(30): a=.75+(TAU-1.5)*(i+.5*(q%2))/30; P.add(toro(M.p(a,-.026-.020*q,.006+.004*q),.0125,.0038,'z',8,4),'acciaio',ol=False); W,F=P.p[-1][:2]; c=M.p(a,-.026-.020*q,.006+.004*q); P.p[-1]=((W-c)@base(M.n(a)).T+c,F,*P.p[-1][2:])
            P.add(piastra([(0,.045),(-.030,.015),(-.016,-.02),(.016,-.02),(.030,.015)],.012,.003,'xy'),'acciaio2'); W,F=P.p[-1][:2]; P.p[-1]=(W+V3(0,.015,.134),F,*P.p[-1][2:])
    elif t=='nordico':
        if e: 
            calotta(P,'celata','acciaio','acciaio2',lambda a,u,y:.004); costola(P,'oro',r=.011); costola(P,'oro',PI/2,-PI/2,r=.011)
        else: cerchio(P,'acciaio','oro',.018); borchie_f(P,M,10)
        # occhiali da guerra
        for s in (-1,1):
            c=M.p(0,-.052 if e else -.028,.012 if e else .012)+V3(s*.044,0,-.008); P.add(muovi(toro((0,0,0),.036*M.k,.0085*M.k,'z',16,6,sx=1,sz=.78),euler(0,s*.35,0),c),'oro',osso=M.osso)
        P.add(muovi(scatola((0,0,0),(.018*M.k,.075*M.k,.014),.005),euler(-.10),M.p(0,-.055 if e else -.030,.018)),'oro',osso=M.osso)
        corna_(P,M,[(0,0,0),(.055,.006,.005),(.105,.045,.012),(.115,.115,.02),(.088,.180,.028)],.026)
    elif t=='messaggero':
        if e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.004); P.add(tornio([(.135,0),(.150,-.006),(.158,-.016),(.148,-.014),(.134,-.010)],36,c=(0,1.815,TC[2]),sz=1.1,tappi=False),'oro',osso=3); costola(P,'oro',r=.008)
        else: cerchio(P,'acciaio','oro',.016)
        ali(P,M,5,.155,1.35,.005,1.15,'bianco','acciaio',.42,.15); gem(P,M,0,0,.016,'oro',None) if 0 else P.add(muovi(stella((0,0,0),.026,.011,4,.014),None,M.p(0,.002,.012),M.k),'oro',osso=M.osso)
    elif t=='legionario':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.010*sm(abs(a),2.3,3)*sm(u,.75,1)); P.add(tubo([sul(q,1.842,.010)[0] for q in np.linspace(-1.15,1.15,16)],[.006,.013,.006],8,16),'oro',osso=3)
        else: cerchio(P,'acciaio','oro',.018); P.add(tubo([M.p(q,.020,.012) for q in np.linspace(-1.0,1.0,14)],[.005,.011,.005],8,14),'oro')
        cresta(P,M,'stoffa',19 if e else 15,.095,tras=True); gem(P,M,0,.004 if e else 0,.012,'oro',None,.016)
    elif t=='sentinella':
        if e:
            calotta(P,'chiuso','acciaio','acciaio2',lambda a,u,y:.004+.050*(1-u)**3.0*(1)); P.add(tubo([(0,1.985,-.035),(0,2.035,-.048),(0,2.085,-.060)],[.026,.014,.002],8,6),'acciaio2',osso=3)
            # visiera alzata
            V=[]; 
            for v in np.linspace(0,1,6): V.append([(math.sin(a)*TR[0]*1.10*(1-.10*v),1.862+.060*v+.030*math.sin(v*PI)*math.cos(a),TC[2]+math.cos(a)*TR[2]*(1.06+.34*math.sin(v*PI*.8+.35)*math.cos(a)**2)) for a in np.linspace(-1.25,1.25,17)])
            V=np.array(V); W,F=griglia(V); W2=W-V3(0,.004,.010); n=len(W); P.add((np.vstack([W,W2]),F+[tuple(i+n for i in f[::-1]) for f in F]),'acciaio',osso=3)
            for s in (-1,1): P.add(sfera((s*.146,1.865,-.005),(.012,.022,.022),10,7),'oro',osso=3); [P.add(scatola((s*(.022+.020*k),1.893+.003*k,.185-.012*k),(.008,.034,.012),.002,1),'scuro',ol=False,osso=3) for k in range(3)]
        else:
            cerchio(P,'acciaio','acciaio2',.020); 
            for a,h in ((0,.085),(.42,.060),(-.42,.060),(.80,.042),(-.80,.042)): W,F=piastra([(0,h),(-.024,h*.55),(-.024,-.012),(.024,-.012),(.024,h*.55)],.014,.004,'xy'); P.add(muovi((W,F),base(M.n(a)),M.p(a,.0,.012)),'acciaio' if a else 'oro')
            for s in (-1,1): P.add(sfera(M.p(s*1.35,0,.012),(.012,.022,.022),10,7),'oro')
    elif t=='lupo':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.004*math.sin(a*9)*math.sin(u*PI*3)*sm(abs(a),1.2,1.8)); [ciuffo(P,sul(PI+q*.32,y_,.0)[0],sul(PI+q*.32,y_)[1]*.6+V3(0,-.9,0),.075,.026,'acciaio2') or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for y_ in (1.90,1.83,1.76) for q in (-2.5,-1.5,-.5,.5,1.5,2.5)]
        else: cerchio(P,'acciaio','oro',.014)
        testa_bestia(P,M,lupo(tri=750),.23,.055 if e else .030,-.030 if e else -.005,.10 if e else 0.)
    elif t=='corvo':
        if e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.004); 
        else: cerchio(P,'acciaio','oro',.014)
        testa_bestia(P,M,rapace(tri=620,becco='acciaio2'),.27,.045 if e else .025,-.030 if e else -.005,.05)
        for s in (-1,1):
            for i in range(5): a=s*(1.1+i*.28); ciuffo(P,M.p(a,-.005,.004),M.n(a)*.35+V3(0,.55-.06*i,-.95),.115*M.k,.020*M.k,'acciaio2' if i%2 else 'stoffa',su=(s,.3,0)); P.p[-1]=(*P.p[-1][:4],M.osso,40)
    elif t=='cervo':
        if e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.004); costola(P,'oro',r=.009)
        else: cerchio(P,'acciaio','oro',.016)
        for s in (-1,1): Q=palco(); p=M.p(.95,.03,-.004); P.copia(Q,(lambda q:muovi(q,euler(0,-.15,0),p,.235*M.k)) if s>0 else (lambda q:specchia(muovi(q,euler(0,-.15,0),p,.235*M.k))),M.osso)
        for i in range(9): a=lerp(-1.1,1.1,i/8); d=M.n(a); W,F=lama([(0,.010),(0,-.018),(0,-.046)],[.006,.014,0],[.006,.014,0],[.006,.008,.002],6,'rombo'); W=np.c_[W[:,2],-W[:,1],W[:,0]]; P.add(muovi((W,F),base(d)@euler(0,0,(.5 if i%2 else -.5)),M.p(a,.004,.012),M.k),'stoffa2' if i%2 else 'oro',ol=False,osso=M.osso)
        gem(P,M,0,.006,.018)
    elif t=='brina':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.003+.006*abs(math.sin(a*3.5))*math.sin(u*PI))
        else: cerchio(P,'acciaio','oro',.014)
        R=random.Random(4)
        for i in range(13):
            a=lerp(-2.7,2.7,i/12); h=.15*(1-.55*abs(a)/2.7)*(1 if i%2==0 else .68); d=M.n(a); P.add(prisma(M.p(a,-.008,.0),V3(0,1,0)+d*.30+V3(R.random()-.5,0,0)*.2,h*M.k,.017*M.k),'gemma' if i%2==0 else 'acciaio',osso=M.osso)
        for i in range(7): a=lerp(-.7,.7,i/6) if not e else (1 if i%2 else -1)*(1.0+.16*i); P.add(muovi(prisma(V3(0,0,0),V3(0,1,0),.045*M.k,.009*M.k),np.diag([1,-1,-1]),M.p(a,-.010,.006)),'acciaio2',osso=M.osso) if not e else None
    elif t=='ragno':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.014)
        p=M.p(0,.055 if e else .022,.004); k=M.k; P.add(sfera(p,(.045*k,.038*k,.034*k),14,9),'acciaio2',osso=M.osso); P.add(sfera(M.p(0,.115,.008) if e else M.p(0,.085,-.012),(.052*k,.060*k,.046*k),14,9),'acciaio2',osso=M.osso); P.add(muovi(piastra([(0,.028),(-.016,0),(0,-.028),(.016,0)],.008,0,'xy'),euler(-.5) if e else None,(M.p(0,.122,.050) if e else M.p(0,.088,.032)),k),'gemma',ol=False,osso=M.osso)
        for x,y,r in ((.011,.004,.0085),(.028,.010,.0075),(.018,.021,.006),(.034,.024,.005)): 
            for s in (-1,1): P.add(sfera(p+V3(s*x,y,.034-abs(x)*.35)*k,r*k,8,5),'gemma',ol=False,osso=M.osso)
        for i in range(4):
            a=.45+i*.42; n=M.n(a); b=M.p(a*.5,.045 if e else .018,.004); g=M.p(a,.10+.02*(i%2) if e else .085+.02*(i%2),.050); f=M.p(a+.22,-.02 if e else -.030,.058)
            for s in (-1,1): w=tubo([b,lerp(b,g,.55)+V3(0,.030,0),g,lerp(g,f,.6)+n*.012,f],[.011*k,.010*k,.0105*k,.007*k,.0015],7,14); P.add(w if s>0 else specchia(w),'acciaio' if i%2 else 'acciaio2',osso=M.osso)
        for s in (-1,1): P.add(tubo([p+V3(s*.012,-.02,.028)*k,p+V3(s*.018,-.045,.040)*k,p+V3(s*.006,-.066,.030)*k],[.009*k,.007*k,.0015],7,6),'osso',osso=M.osso)
    elif t=='sepolcro':
        if e: calotta(P,'cappuccio','stoffa2','acciaio2',lambda a,u,y:.008+.006*math.sin(a*6)*u)
        else: cerchio(P,'acciaio2','oro',.014)
        testa_bestia(P,M,teschio(tri=800,mand=False),.245 if e else .20,.060 if e else .035,-.028 if e else .0,-.10)
        for i,a in enumerate((.85,1.35,1.85,2.35)):
            for s in (-1,1): w=tubo([M.p(a,-.004,.002),M.p(a,.045,.030),M.p(a,.115-.012*i,.022)],[.013*M.k,.011*M.k,.0015],7,8); P.add(w if s>0 else specchia(w),'osso',osso=M.osso)
    elif t=='rovi':
        if e: calotta(P,'corto','acciaio','acciaio2',lambda a,u,y:.003)
        else: cerchio(P,'acciaio2',None,.010)
        for q in (0,1,2):
            Q=[M.p(a,.006+.016*math.sin(a*4+q*2.1),.010+.010*math.cos(a*4+q*2.1)) for a in np.linspace(0,TAU,60,endpoint=False)]; P.add(tubo(np.array(Q),[.0085*M.k],7,chiuso=True,k=60),'acciaio' if q else 'acciaio2',osso=M.osso)
        R=random.Random(8)
        for i in range(22): a=TAU*i/22; d=M.n(a+R.random()*.5-.25)+V3(0,(R.random()-.35)*1.6,0); d/=np.linalg.norm(d); p=M.p(a,.006+.02*(R.random()-.5),.014); P.add(tubo([p,p+d*.022*M.k,p+d*.050*M.k],[.0085*M.k,.005*M.k,.001],5,4),'osso',ol=False,osso=M.osso)
        for a in (-.9,-.35,.35,.9,2.2,-2.2): metti(P,rosa(),base(M.n(a)+V3(0,.35,0)),M.p(a,.012,.018),.030*M.k,M.osso)
    elif t=='mietitore':
        if e:
            calotta(P,'cappuccio','stoffa2','oro',lambda a,u,y:.014+.007*math.sin(a*5+1)*u+.020*sm(abs(a),2.0,3.1)*math.sin(u*PI),sv=lambda a,u:V3(0,.020*math.exp(-(a/.5)**2)*u,.045*math.exp(-(a/.8)**2)*u)); P.add(tubo([TC+V3(0,.13,-.10),TC+V3(0,.16,-.19),TC+V3(0,.11,-.27)],[.075,.045,.004],10,8),'stoffa2',osso=3)
        else: cerchio(P,'acciaio2','oro',.014); [P.add(tubo([M.p(a,-.008,.0),M.p(a,-.05,.022),M.p(a+.06,-.13-.03*math.sin(a*5),.018)],[.020,.026,.003],7,7,flat=.4,su=np.cross(M.n(a),(0,1,0))),'stoffa2') for a in np.linspace(1.3,TAU-1.3,9)]
        for s in (-1,1):      # due lame di falce ai lati
            b=M.p(1.35,.01,.010); W,F=lama([(0,0),(-.03,-.10),(-.10,-.19),(-.19,-.23)],[.020,.026,.018,0],[.016,.016,.010,0],[.012,.012,.009,.002],16,'mono'); W=np.c_[W[:,0],-W[:,1],W[:,2]]; F=[f[::-1] for f in F]; w=muovi((W,F),euler(0,-.35,-.30),b,M.k); P.add(w if s>0 else specchia(w),'acciaio',osso=M.osso); q=sfera(b,(.018*M.k,.022*M.k,.024*M.k),10,7); P.add(q if s>0 else specchia(q),'oro',osso=M.osso)
        gem(P,M,0,.012 if e else 0,.016,o=.052 if e else .012)
    elif t=='leone':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.014)
        testa_bestia(P,M,leone(tri=650,criniera=False),.235,.055 if e else .030,-.020 if e else .0,-.05)
        for q in range(2):
            for i in range(17): a=lerp(.42+.1*q,TAU-.42-.1*q,(i+.5*q)/17); ciuffo(P,M.p(a,.008+.028*q,.0),M.n(a)*.75+V3(0,.75+.2*q,-.25),(.085+.012*math.sin(i*2.1))*M.k,.026*M.k,'stoffa' if q else 'acciaio2',su=np.cross(M.n(a),(0,1,0))); P.p[-1]=(*P.p[-1][:4],M.osso,40)
    elif t=='fenice':
        if e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.015)
        testa_bestia(P,M,rapace(tri=560,becco='oro',cresta=False),.22,.045 if e else .025,-.018 if e else 0,.0); ali(P,M,6,.215,1.25,.0,1.05,'stoffa','oro',.30,.25)
        for i in range(5): a=lerp(-.55,.55,i/4); f=tubo([M.p(a,.05,-.01),M.p(a,.12,-.015)+V3(0,0,.01),M.p(a*1.1,.20-.10*abs(a),-.035)],[.015*M.k,.014*M.k,.0015],7,8,flat=.5); P.add(f,'gemma' if i%2==0 else 'oro',osso=M.osso)
    elif t=='sole':
        if e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003); costola(P,'oro',r=.008)
        else: cerchio(P,'acciaio','oro',.016)
        metti(P,sole(16),euler(-.10),(0,1.93,-.175) if e else (0,.11,-.135),.205 if e else .215,M.osso); punte(P,M,7,.075,.013,'oro',.65,0,1.9); gem(P,M,0,.0,.020)
    elif t=='grifone':
        if e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.004+.004*math.cos(a*12)*sm(u,.4,1)*sm(abs(a),1,1.4))
        else: cerchio(P,'acciaio','oro',.014)
        testa_bestia(P,M,rapace(tri=620,becco='oro',corpo='bianco'),.26,.050 if e else .028,-.026 if e else -.004,.05); ali(P,M,5,.16,1.45,-.005,1.35,'oro','acciaio',.55,.35)
    elif t=='minotauro':
        if e: calotta(P,'chiuso','acciaio','oro',lambda a,u,y:.005)
        else: cerchio(P,'acciaio2','oro',.018)
        corna_(P,M,[(0,0,0),(.075,-.008,.004),(.155,.018,.018),(.200,.090,.055),(.180,.175,.105)],.036,1.2,.030,k=18); testa_bestia(P,M,toro_muso(),.21,.030 if e else .012,-.012 if e else .0,.12)
    elif t=='drago':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.005*abs(math.sin(a*7+(round(u*8)%2)*PI/2))*math.sin(u*PI))
        else: cerchio(P,'acciaio','oro',.016)
        testa_bestia(P,M,drago(tri=800,fauci=.10,corna=False),.235,.045 if e else .022,-.045 if e else -.015,-.05)
        corna_(P,M,[(0,0,0),(.035,.050,-.045),(.060,.095,-.115),(.050,.165,-.185)],.024,.85,.045,k=14); corna_(P,M,[(0,0,0),(.040,.010,-.040),(.065,.025,-.095)],.017,1.35,.0,k=9,base_=None)
        if e: [P.add(tubo([TC+V3(0,math.cos(q),-math.sin(q))*TR*1.0,TC+V3(0,math.cos(q),-math.sin(q))*TR*1.25+V3(0,.0,-.015),TC+V3(0,math.cos(q),-math.sin(q))*TR*1.42+V3(0,0,-.045)],[.018,.012,.0015],6,5,flat=.5,su=(1,0,0)),'oro',osso=3) for q in (0,.45,.9,1.35)]
    elif t=='vulcano':
        if e: calotta(P,'chiuso','acciaio','acciaio2',lambda a,u,y:.006+.010*noise.noise(Vector((math.sin(a)*3,u*4,math.cos(a)*3))))
        else: cerchio(P,'acciaio2',None,.016)
        R=random.Random(3)
        for i in range(15):
            a=TAU*i/15; h=(.10+.05*R.random())*(1.15 if abs(ang(a))>1 else .75); d=M.n(a); P.add(rumore(muovi(prisma(V3(0,0,0),V3(0,1,0)+d*.35,h*M.k,.026*M.k,5),None,M.p(a,-.018,.0)),.004,30,i),'acciaio' if i%3 else 'acciaio2',osso=M.osso)
            if i%2==0: P.add(tubo([M.p(a+.2,-.014,.006),M.p(a+.2,.045,.018),M.p(a+.24,.105,.020)],[.011*M.k,.010*M.k,.0015],6,6),'gemma',ol=False,osso=M.osso)
        if e: [P.add(tubo([sul(a+q*.10*math.sin(q*9),y_,.007)[0] for q,y_ in zip(np.linspace(0,1,6),np.linspace(1.70,1.80,6))],[.004],5,8),'gemma',ol=False,osso=3) for a in (.95,-.95,1.6,-1.6,2.5,-2.5)]
    elif t=='abisso':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.006*abs(math.sin(a*4))*math.sin(u*PI))
        else: cerchio(P,'acciaio','oro',.015)
        for i in range(7):
            a=lerp(1.0,TAU-1.0,i/6); s=1 if i%2 else -1; n=M.n(a); tg=np.cross((0,1,0),n); b=M.p(a,.0,.0); k=M.k; pts=[b,b+(n*.045+V3(0,.045,0))*k,b+(n*.070+V3(0,.105,0)+tg*.030*s)*k,b+(n*.035+V3(0,.160,0)+tg*.045*s)*k,b+(n*.010+V3(0,.170,0)+tg*.010*s)*k]; P.add(tubo(pts,[.022*k,.019*k,.015*k,.010*k,.002],8,14),'stoffa',osso=M.osso); C=cr(pts,8); [P.add(sfera(C[q]+n*.015*k*(1.15-q*.1),.0055*k,6,4),'gemma',ol=False,osso=M.osso) for q in range(1,6)]
        metti(P,conchiglia(),euler(-.15),M.p(0,.020,.0),.085*M.k,M.osso); gem(P,M,0,.004,.020,o=.030)
    elif t=='serafino':
        if e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'bianco','oro',.014)
        ali(P,M,6,.235,1.20,.02,.85,'bianco','acciaio',.22,.75); ali(P,M,5,.165,1.50,.0,.95,'bianco','acciaio',.70,.95,strati=1); ali(P,M,4,.120,1.75,-.015,.8,'bianco','acciaio',1.15,1.05,strati=1)
        P.add(toro((0,2.115,TC[2]-.01) if e else (0,.235,0),.098*M.k,.0085*M.k,'y',34,8),'gemma',ol=False,osso=M.osso); P.add(toro((0,2.115,TC[2]-.01) if e else (0,.235,0),.118*M.k,.0045*M.k,'y',34,6),'oro',osso=M.osso); gem(P,M,0,.0,.018)
    elif t=='firmamento':
        if e: calotta(P,'corto','acciaio2','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio2','oro',.015)
        for i in range(9): a=lerp(-1.35,1.35,i/8); h=.095-.045*abs(a)/1.35; p=M.p(a,h,.018); P.add(tubo([M.p(a,.0,.006),p],[.0045*M.k,.0035*M.k],6,4),'oro',osso=M.osso); P.add(muovi(stella((0,0,0),.026 if i%2==0 else .018,.010 if i%2==0 else .0075,5,.011),base(M.n(a)),p+V3(0,.012,0),M.k),'gemma' if i%2==0 else 'oro',osso=M.osso)
        c=(0,1.90,TC[2]) if e else (0,.030,0)
        for R_,q in ((.205,(.42,0,.25)),(.225,(-.38,0,-.30))): P.add(muovi(toro((0,0,0),R_*(1 if e else .95),.0055*M.k,'y',44,6),euler(*q),c),'oro',osso=M.osso); [P.add(sfera(euler(*q)@V3(math.sin(a)*R_*(1 if e else .95),0,math.cos(a)*R_*(1 if e else .95))+np.array(c),.013*M.k,9,6),'gemma',ol=False,osso=M.osso) for a in (.8,2.9,4.9)]
    elif t=='luna':
        if e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.015)
        metti_w(P,muovi(luna(.5,.405,.20,.10),euler(0,0,PI/2)),euler(-.06),(M.p(0,.115,.002) if e else M.p(0,.100,.006)),.245*M.k,'acciaio',M.osso); P.add(sfera(M.p(0,.112 if e else .092,.006),.024*M.k,14,9),'gemma',ol=False,osso=M.osso)
        for s in (-1,1):
            for i in range(3): metti_w(P,muovi(luna(.5,.40,.22,.16),euler(0,0,PI/2)),base(M.n(s*(.75+.42*i))),M.p(s*(.75+.42*i),.040-.006*i,.010),(.085-.015*i)*M.k,'oro' if i%2 else 'acciaio',M.osso)
            P.add(tubo([M.p(s*1.5,-.01,.012),M.p(s*1.5,-.05,.016),M.p(s*1.5,-.085,.016)],[.0035],5,5),'oro',osso=M.osso); P.add(prisma(M.p(s*1.5,-.080,.016),(0,-1,0),.038*M.k,.009*M.k),'gemma',ol=False,osso=M.osso)
    elif t=='tempo':
        if e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003); costola(P,'oro',r=.008)
        else: cerchio(P,'acciaio','oro',.016)
        metti_w(P,ingranaggio(.5,16,.06,.74),euler(-.10),(0,1.945,-.170) if e else (0,.125,-.130),.36 if e else .38,'oro',M.osso); c=V3(0,1.945,-.165) if e else V3(0,.125,-.124)
        P.add(muovi(toro((0,0,0),.118*M.k,.005*M.k,'z',34,6),euler(-.10),c),'gemma',ol=False,osso=M.osso)
        for i in range(12): a=TAU*i/12; P.add(muovi(scatola((0,.104*M.k,0),(.007 if i%3 else .012,.020,.008),.002,1),euler(-.10)@euler(0,0,a),c),'acciaio',ol=False,osso=M.osso)
        for a,l,w in ((.62,.095,.010),(-1.0,.065,.013)): P.add(muovi(piastra([(0,l),(-w,l*.6),(-w*.5,-.012),(w*.5,-.012),(w,l*.6)],.008,.002,'xy'),euler(-.10)@euler(0,0,-a),c+V3(0,0,.006),M.k),'oro',osso=M.osso)
        for s in (-1,1): metti_w(P,ingranaggio(.5,10,.16,.40),base(M.n(s*.95)),M.p(s*.95,.018,.012),.075*M.k,'acciaio2',M.osso); metti_w(P,ingranaggio(.5,9,.18,.40),base(M.n(s*1.42)),M.p(s*1.42,.040,.012),.055*M.k,'oro',M.osso)
        gem(P,M,0,.0,.020)
    return P
def metti_w(P,p,R,t,s,slot,osso=None,ol=True): P.add(muovi(p,R,t,s),slot,ol=ol,osso=osso)
def borchie_f(P,M,n): [P.add(sfera(M.p(a,0,.010),.008,8,5),'oro',ol=False) for a in np.linspace(0,TAU,n,endpoint=False)]
@memo
def coltello():
    P=Pezzo('c'); P.add(lama([(0,-.2),(0,-.7),(.05,-1.1)],[.11,.12,0],[.10,.08,0],[.07,.06,.01],8,'mono'),'acciaio'); P.add(tubo([(0,-.2,0),(0,.25,0)],[.075],8,4),'cuoio'); P.add(scatola((0,-.2,0),(.10,.07,.34),.02,1),'acciaio2'); return P
@memo
def rosa():
    P=Pezzo('r')
    for q,(n,r,l) in enumerate(((5,.55,.9),(4,.30,.7),(3,.10,.5))):
        for i in range(n): a=TAU*(i+.4*q)/n; d=V3(math.sin(a),math.cos(a),0); P.add(muovi(sfera((0,0,0),(.34,.42,.16),8,5),base(d*(.8-.2*q)+V3(0,0,.9)),d*r*.8+V3(0,0,.12+.22*q),(l,l,l)),'gemma' if q==2 else 'stoffa',ol=q==0)
    return P
@memo
def conchiglia():
    P=Pezzo('s'); 
    for i in range(9): a=lerp(-1.15,1.15,i/8); l=1.25-.35*abs(a); P.add(tubo([(0,-.15,.05),(math.sin(a)*l*.55,math.cos(a)*l*.55,.22),(math.sin(a)*l,math.cos(a)*l,.02)],[.06,.15,.13],8,7),'oro' if i%2 else 'bianco')
    return P
@memo
def toro_muso():
    """solo il muso del toro, senza corna né orecchie"""
    Q=taurus(tri=700); P=Pezzo('m'); P.p=[p for p in Q.p if p[2] in (SI['acciaio'],SI['gemma'])]+[p for p in Q.p if p[2]==SI['oro']][:1]; return P

# ================================================================ BUSTO
BY=[1.035,1.08,1.12,1.20,1.28,1.36,1.42,1.48,1.52,1.56,1.60]
BF=[.171,.173,.178,.176,.176,.181,.188,.172,.148,.117,.102]; BB=[.172,.167,.162,.158,.166,.173,.170,.160,.154,.138,.108]; BX=[.206,.210,.215,.217,.216,.210,.200,.186,.165,.128,.102]
def campo(a,y):
    f,b,x=np.interp(y,BY,BF),np.interp(y,BY,BB),np.interp(y,BY,BX); s,c=abs(math.sin(a)),abs(math.cos(a)); z=f if math.cos(a)>0 else b; n=2.5 if math.cos(a)>0 else 2.9; return (1/((s/x)**n+(c/z)**n))**(1/n)
def sulb(a,y,o=0): r=campo(a,y)+o; return V3(math.sin(a)*r,y,math.cos(a)*r)
def nb(a,y):
    e=.01; u=sulb(a+e,y)-sulb(a-e,y); v=sulb(a,y+e)-sulb(a,y-e); n=np.cross(v,u)*-1; n=n if n.dot(V3(math.sin(a),0,math.cos(a)))>0 else -n; return n/np.linalg.norm(n)
def osso_busto(W):
    B=np.zeros((len(W),17)); y=W[:,1]; k=.5*sm(y,1.36,1.58); v=.18*(1-sm(y,1.05,1.12)); B[:,2]=k; B[:,0]=v; B[:,1]=1-k-v; return B
def guscio(P,slot,rilievo=None,y0=1.055,scollo=1.50,off=.004,bordo='oro',ncol=52,nr=20,slot2=None,quale=None,coda=0):
    A=np.linspace(0,TAU,ncol,endpoint=False); top=lambda a:lerp(lerp(scollo,1.575,sm(abs(ang(a)),.35,1.15)),1.555,sm(abs(ang(a)),2.0,2.9)); bot=lambda a:y0-coda*math.exp(-(ang(a)/.38)**2); G=np.zeros((nr,ncol,3))
    for j,a in enumerate(A):
        for i in range(nr): u=i/(nr-1); y=lerp(bot(a),top(a),u); G[i,j]=sulb(a,max(y,1.035),off+(rilievo(ang(a),y,u) if rilievo else 0)); G[i,j][1]=y
    W,F=griglia(G,True); In=G[[0,-1]].copy()
    for q in range(2): In[q][:,[0,2]]*=.90
    n=len(W); W=np.vstack([W,In.reshape(-1,3)]); c=ncol; F+=[(n+j,n+(j+1)%c,(j+1)%c,j) for j in range(c)]+[((nr-1)*c+j,(nr-1)*c+(j+1)%c,n+c+(j+1)%c,n+c+j) for j in range(c)]
    if quale is None: P.add((W,F),slot,osso=osso_busto)
    else:
        S=[quale(ang(A[j%c]) if i<len(F)-2*c else 9,0) if 0 else quale(ang(A[j%c]),G[min(i//c,nr-1),j%c,1]) for i,j in [(k,k%c) for k in range(len(F))]]
        for sl in sorted(set(S)): us=[f for f,q in zip(F,S) if q==sl]; P.add((W,us),sl,osso=osso_busto); compatta(P)
    if bordo: P.add(tubo(G[-1],[.0075],6,chiuso=True,k=c),bordo,osso=osso_busto); P.add(tubo(G[0],[.0075],6,chiuso=True,k=c),bordo,osso=osso_busto)
    return G
def compatta(P):
    W,F,*z=P.p[-1]; u=sorted({i for f in F for i in f}); m={k:i for i,k in enumerate(u)}; P.p[-1]=(W[u],[tuple(m[i] for i in f) for f in F],*z)
def cintura(P,slot='cuoio',fib='oro',y=1.085,h=.020,orn=None):
    G=[[sulb(a,y+dy,.010+o) for a in np.linspace(0,TAU,44,endpoint=False)] for dy,o in ((-h,-.012),(-h,.004),(-h*.5,.009),(h*.5,.009),(h,.004),(h,-.012))]; P.add(griglia(np.array(G),True),slot,osso=osso_busto)
    z=campo(0,y)+.022
    if orn: metti(P,orn[0],None,(0,y+orn[2] if len(orn)>2 else y,z),orn[1],osso_busto)
    else: P.add(muovi(piastra([(-.032,-.028),(.032,-.028),(.032,.028),(-.032,.028)],.012,.004,'xy',buchi=([(-.018,-.014),(-.018,.014),(.018,.014),(.018,-.014)],)),None,(0,y,z)),fib,osso=osso_busto)
def emblema(P,Q,s,y=1.40,o=.0,R=None,a=0): p=sulb(a,y,o); n=nb(a,y); metti(P,Q,base(n)@(R if R is not None else np.eye(3)),p,s,osso_busto)
def Q1(p,slot,ol=True): P=Pezzo('q'); P.add(p,slot,ol=ol); return P
def striscia(P,pts,r,slot,o=.008,flat=.45,ol=True,k=None): P.add(tubo([sulb(a,y,o) for a,y in pts],[r],8,k or len(pts)*4,flat=flat,su=(0,0,1) if 0 else None) if 0 else tubo([sulb(a,y,o) for a,y in pts],[r],8,k or max(12,len(pts)*4)),slot,ol=ol,osso=osso_busto)
def colletto(P,slot='acciaio',bordo='oro',h=.060,r=.094,apre=.016,dav=.45):
    """gorgiera intorno al collo, aperta davanti di 'dav'"""
    A=np.linspace(dav,TAU-dav,30) if dav else np.linspace(0,TAU,30,endpoint=False); L=[]
    for v,o in ((0,0),(.5,.004),(1,apre),(1,apre-.008),(.5,-.006),(0,-.008)): L.append([(math.sin(a)*(r+o),1.565+h*v*(1 if not dav else sm(abs(ang(a)),dav,dav+.5)*.6+.4),-.010+math.cos(a)*(r+o)*.98) for a in A])
    P.add(griglia(np.array(L),not dav),slot,osso={2:.9,1:.1})
    if bordo: P.add(tubo(np.array(L[2]),[.0065],6,chiuso=not dav,k=len(A)),bordo,osso={2:.9,1:.1})
# spalle: nello spazio del braccio (origine nella spalla, -y lungo il braccio), poi in posa
BR=euler(0,0,.6); SP0=V3(.2,1.505,-.005)
def braccio(p): return muovi(p,BR,SP0)
OS={6:.9,2:.1}; OS2={4:.9,2:.1}
def spalla(P,p,slot,ol=True,mondo=False): w=p if mondo else braccio(p); P.due(w,slot,ol=ol,osso=OS,osso2=OS2)
def spalla_q(P,Q,R=None,t=(0,0,0),s=1.,mondo=True):
    f=lambda p:muovi(p,R,t,s); g=f if mondo else (lambda p:braccio(f(p))); P.copia(Q,g,OS); P.copia(Q,lambda p:specchia(g(p)),OS2)
def cupola(P,slot='acciaio',bordo='oro',strati=3,r=.131,slot2=None,rilievo=None,n=22,lung=.052):
    pr=[(.030,.094),(.072,.080),(.100,.056),(.122,.024),(.130,-.010),(.130,-.045),(.134,-.062)]
    k=r/.131; f=rilievo or (lambda a,y:0); G=np.array([[(math.sin(a)*(q*k+f(a,y)),y,math.cos(a)*(q*k+f(a,y))) for a in np.linspace(0,TAU,n,endpoint=False)] for q,y in pr]); G2=G[-1:]*V3(.90,1,.90); W,F=griglia(np.vstack([G,G2]),True); W=np.vstack([W,[(0,.100,0)]]); F+=[(j,len(W)-1,(j+1)%n) for j in range(n)]; F=[q[::-1] for q in F]
    if strati>1:
        for i in range(strati-1,0,-1): y=-.050-lung*(i-1); ri=r*(.99-.035*i); spalla(P,tornio([(ri*.86,y-lung*1.18),(ri*1.03,y-lung*1.18),(ri*1.02,y-lung*.8),(ri*.97,y+.01),(ri*.84,y+.02)],n,tappi=False),(slot2 or slot) if i%2 else slot); spalla(P,toro((0,y-lung*1.18,0),ri*1.03,.0055,'y',n,5),bordo) if bordo else None
    spalla(P,(W,F),slot)
    if bordo: spalla(P,toro((0,-.062,0),r*1.026,.0085,'y',n+4,6),bordo)
APICE=V3(.268,1.612,-.005); NAP=V3(.50,.86,0)
def pelliccia(P,slot='pelo',slot2='capelli',l=.075,spalle=True,giro=True,n=15):
    """mantello di pelo su spalle e collo"""
    if spalle:
        for q in range(3):
            for i in range(n-2*q): 
                a=TAU*(i+.5*q)/(n-2*q); y=-.045+.048*q; r=.128-.022*q*q*.6; d=V3(math.sin(a)*.8,-.75+.1*q,math.cos(a)*.8); Q=Pezzo('c'); ciuffo(Q,(math.sin(a)*r,y,math.cos(a)*r),d,l*(1+.15*math.sin(i*2.7)),.032,slot if (i+q)%3 else slot2,su=(0,1,0)); [spalla(P,(w,f),SLOT[s],ol=True) for w,f,s,*_ in Q.p]
        spalla(P,sfera((0,.0,0),(.118,.098,.118),14,8),slot2)
    if giro:
        for q in range(2):
            for i in range(20): a=TAU*(i+.5*q)/20; p=sulb(a,1.545-.030*q,.006); d=nb(a,1.53)*.9+V3(0,-.75,0); Q=Pezzo('c'); ciuffo(Q,p,d,l*.95,.030,slot if (i+q)%3 else slot2); w,f,s,*_=Q.p[0]; P.add((w,f),SLOT[s],osso={2:.75,1:.25})
# rilievi
def r_scaglie(nx=22,ny=14,h=.007):
    def f(a,y,u): i=math.floor(u*ny); v=u*ny-i; x=a*nx/TAU+.5*(i%2); x-=math.floor(x); return h*(1-v)*(1-(2*x-1)**2*.7)
    return f
def r_fasce(n=6,h=.010): return lambda a,y,u:h*(1-(u*n)%1)
def r_muscoli(a,y,u):
    p=.015*math.exp(-((abs(a)-.42)/.30)**2-((y-1.415)/.055)**2); s=-.007*math.exp(-(a/.07)**2)*(1 if y<1.46 else 0); ad=sum(.0075*math.exp(-((abs(a)-.16)/.12)**2-((y-q)/.020)**2) for q in (1.315,1.265,1.215)); sc=.010*math.exp(-((abs(a)-2.6)/.3)**2-((y-1.42)/.07)**2); return p+s+ad+sc
def r_trapunta(a,y,u): return .008*abs(math.cos(a*9))+.003*math.sin(u*40)*0
def r_spigolo(a,y,u): return .022*max(0,1-abs(a)/.9)*math.sin(min(1,u*1.25)*PI)+.008*max(0,1-abs(abs(a)-PI)/.8)
def r_maglia(a,y,u): return .0035*math.sin(a*30+(math.floor(u*24)%2)*PI)*math.sin(u*24*PI)
def r_roccia(a,y,u): return .022*noise.noise(Vector((math.sin(a)*2.2,y*9,math.cos(a)*2.2)))+.008
# ---------------------------------------------------------------- disegni della corazza
def corazza(t,P):
    if t=='brigante':
        guscio(P,'cuoio',lambda a,y,u:.003+.004*math.sin(a*3+y*30)*.5,bordo='cuoio2'); striscia(P,[(.95,1.535),(.45,1.45),(0,1.36),(-.5,1.25),(-1.1,1.14)],.017,'cuoio2',.010); striscia(P,[(2.1,1.535),(2.7,1.42),(PI,1.33),(3.8,1.22),(4.5,1.15)],.017,'cuoio2',.010)
        for q in (.16,.38,.60): a,y=lerp(.70,-.80,q),lerp(1.495,1.195,q); p=sulb(a,y,.024); metti(P,coltello(),base(nb(a,y))@euler(0,PI/2,0)@euler(.45),p+V3(0,.012,0),.125,osso_busto)
        cintura(P,'cuoio2','acciaio2'); cupola(P,'cuoio','cuoio2',2,.126); 
        for a in (-.9,-.3,.3,.9,1.6): spalla(P,sfera((math.sin(a+1.57)*.131,-.035,math.cos(a+1.57)*.131),.0095,8,5),'acciaio2',ol=False)
    elif t=='miliziano':
        guscio(P,'stoffa',r_trapunta,bordo='cuoio',ncol=72); [P.add(sfera(sulb(0,y,.014),(.012,.012,.009),9,6),'cuoio2',osso=osso_busto) for y in (1.46,1.39,1.32,1.25,1.18)]; colletto(P,'stoffa','cuoio',.045,.098,.006,.35); cintura(P,'cuoio','acciaio2')
        emblema(P,Q1(piastra([(-.55,.6),(.55,.6),(.52,0),(0,-.75),(-.52,0)],.16,.05,'xy'),'acciaio'),.085,1.40,.018,a=.42); emblema(P,Q1(stella((0,0,0),.4,.18,4,.12),'acciaio2'),.085,1.40,.027,a=.42)
        cupola(P,'acciaio','acciaio2',1,.128); spalla(P,tornio([(.104,-.155),(.126,-.150),(.130,-.10),(.122,-.05),(.10,-.04)],22,tappi=False),'stoffa')
    elif t=='cacciatore':
        guscio(P,'cuoio',lambda a,y,u:.003,bordo='cuoio2'); pelliccia(P); striscia(P,[(0,1.48),(0,1.12)],.006,'cuoio2',.006)
        for i,y in enumerate((1.43,1.36,1.29,1.22)): [striscia(P,[(-.16,y+.012*s),(.16,y-.012*s)],.005,'osso',.010,ol=False,k=6) for s in (1,-1)]
        striscia(P,[(.80,1.50),(.30,1.40),(-.1,1.34)],.007,'cuoio2',.012); [P.add(tubo([sulb(a,y,.016),sulb(a,y-.028,.022),sulb(a+.03,y-.052,.018)],[.010,.008,.001],7,5),'osso',osso=osso_busto) for a,y in ((.55,1.452),(.36,1.414),(.17,1.385),(-.03,1.355))]; cintura(P,'cuoio2','osso')
    elif t=='maglia':
        guscio(P,'acciaio',r_maglia,bordo='cuoio',ncol=84,nr=30); cintura(P,'cuoio','acciaio2'); cupola(P,'acciaio','acciaio2',2,.127,rilievo=lambda a,y:.003*math.sin(a*13)*math.sin(y*150),n=34)
        emblema(P,Q1(tornio([(0,.16),(.35,.13),(.8,.06),(1,-.02),(.95,-.08)],22,asse='z'),'acciaio2'),.062,1.41,.012); emblema(P,Q1(sfera((0,0,.14),(.28,.28,.14),12,7),'oro'),.062,1.41,.012)
        spalla(P,muovi(tornio([(0,.16),(.35,.13),(.8,.06),(1,-.02),(.9,-.10)],20,asse='z'),base(V3(1,.15,0)),(.128,-.005,0),.062),'acciaio2')
        for s in (-1,1): striscia(P,[(s*.18,1.40),(s*.60,1.48),(s*1.0,1.535)],.011,'cuoio',.012); striscia(P,[(s*.10,1.36),(s*.40,1.24),(s*.75,1.12)],.011,'cuoio',.012)
    elif t=='nordico':
        guscio(P,'acciaio',r_scaglie(20,13,.009),bordo='cuoio',ncol=64,nr=34); pelliccia(P,l=.070,spalle=False); cupola(P,'acciaio','oro',2,.129,slot2='cuoio'); cintura(P,'cuoio','oro',h=.024)
        spalla(P,muovi(tornio([(0,.22),(.28,.20),(.34,.08),(.8,.05),(1,-.02),(.9,-.1)],20,asse='z'),base(V3(1,.25,0)),(.126,.012,0),.072),'oro'); emblema(P,nodo(),.070,1.385,.018)
    elif t=='messaggero':
        guscio(P,'acciaio',r_muscoli,bordo='oro',ncol=72,nr=26); cintura(P,'stoffa','oro'); emblema(P,due_ali(5,'bianco','oro'),.115,1.415,.016); emblema(P,Q1(sfera((0,0,.1),(.16,.19,.12),12,8),'oro'),.115,1.415,.020); cupola(P,'acciaio','oro',2,.124,slot2='stoffa')
        spalla_q(P,ala(5,1.,1.2,'bianco','acciaio',1),euler(0,-.75,-.50),APICE+V3(.02,-.02,-.01),.16)
    elif t=='legionario':
        guscio(P,'acciaio',r_fasce(7,.013),bordo='oro',ncol=56,nr=43); cupola(P,'acciaio','oro',4,.130,lung=.034); cintura(P,'cuoio','oro'); colletto(P,'stoffa',None,.030,.100,.010,0)
        for s in (-1,1): [P.add(muovi(scatola((0,0,0),(.030,.014,.010),.003,1),base(nb(s*.10,y)),sulb(s*.10,y,.018)),'oro',osso=osso_busto) for y in (1.42,1.35,1.28,1.21,1.14)]
        for i in range(11): a=lerp(-1.25,1.25,i/10); P.add(tubo([sulb(a,1.075,.006),sulb(a,1.035,.016)+V3(0,-.0,0),sulb(a,1.035,.020)+V3(0,-.050,0)],[.017,.018,.014],7,5,flat=.35,su=np.cross(nb(a,1.08),(0,1,0))*-1 if 0 else nb(a,1.08)),'cuoio',osso={0:.5,1:.5}); P.add(sfera(sulb(a,1.035,.027)+V3(0,-.040,0),.0075,7,5),'oro',ol=False,osso={0:.5,1:.5})
    elif t=='sentinella':
        guscio(P,'acciaio',r_spigolo,bordo='acciaio2',ncol=56); colletto(P,'acciaio','acciaio2',.070,.097,.012,.30); cintura(P,'cuoio','oro'); cupola(P,'acciaio','acciaio2',3,.134)
        spalla(P,muovi(piastra([(-.055,-.02),(.055,-.02),(.060,.065),(0,.085),(-.060,.065)],.014,.005,'xy'),euler(0,PI/2,0)@euler(-.0),(.232,1.585,0)),'acciaio',mondo=True)
        for s in (-1,1): striscia(P,[(s*.30,1.49),(s*.55,1.35),(s*.62,1.2),(s*.5,1.08)],.0055,'oro',.012,ol=False)
        emblema(P,torre(),.075,1.385,.026)
    elif t=='lupo':
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.7+.003,bordo='oro',ncol=64,nr=24); pelliccia(P,'acciaio2','stoffa',.070,spalle=False); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',2,.126); spalla_q(P,lupo(tri=600),base(V3(.75,.30,.62)),APICE+V3(-.010,-.035,.035),.155)
        for s in (-1,1): [striscia(P,[(s*(.28+.10*k),1.36),(s*(.20+.09*k),1.29),(s*(.16+.07*k),1.22)],.0055,'gemma',.011,ol=False) for k in range(3)]
        emblema(P,zampa(),.050,1.42,.016)
    elif t=='corvo':
        guscio(P,'acciaio',r_scaglie(18,11,.012),bordo='oro',ncol=64,nr=32); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',1,.124)
        for q in range(3):
            for i in range(9-q): a=lerp(-2.0,2.0,i/(8-q)); r=.128-.018*q; Q=Pezzo('c'); ciuffo(Q,(math.sin(a+PI/2)*r,-.055+.045*q,math.cos(a+PI/2)*r),(math.sin(a+PI/2)*.55,-.9,math.cos(a+PI/2)*.55-.25),.125-.015*q,.028,'x') if 0 else ciuffo(Q,(math.sin(a+PI/2)*r,-.055+.045*q,math.cos(a+PI/2)*r),(math.sin(a+PI/2)*.55,-.9,math.cos(a+PI/2)*.55-.25),.125-.015*q,.028,'stoffa' if (i+q)%2 else 'acciaio2'); spalla(P,Q.p[0][:2],SLOT[Q.p[0][2]])
        for i in range(13): a=PI+lerp(-1.5,1.5,i/12); Q=Pezzo('c'); ciuffo(Q,(math.sin(a)*.098,1.565,-.01+math.cos(a)*.098),(math.sin(a)*.6,1,math.cos(a)*.6),.085-.020*abs(i-6)/6,.020,'acciaio2' if i%2 else 'stoffa',su=np.cross(V3(math.sin(a),0,math.cos(a)),(0,1,0))); P.add(Q.p[0][:2],SLOT[Q.p[0][2]],osso=2)
        emblema(P,rapace(tri=420,becco='acciaio2'),.115,1.395,.0,euler(.15))
    elif t=='cervo':
        guscio(P,'cuoio',lambda a,y,u:.003+.004*math.sin(u*9*PI)*math.exp(-(a/1.2)**2),bordo='oro'); cintura(P,'stoffa2','oro'); cupola(P,'cuoio','oro',1,.124)
        for q in range(3):
            for i in range(9-q): a=TAU*(i+.5*q)/(9-q); r=.126-.016*q; spalla(P,muovi(foglia(),base(V3(math.sin(a)*.7,.45,math.cos(a)*.7),su=(0,-1,0)),(math.sin(a)*r,-.035+.042*q,math.cos(a)*r),.075),'stoffa2' if (i+q)%2 else 'acciaio')
        for s in (-1,1): P.copia(palco('oro'),(lambda p:muovi(p,base(nb(.10,1.36)),sulb(.06,1.345,.012),.135)) if s>0 else (lambda p:specchia(muovi(p,base(nb(.10,1.36)),sulb(.06,1.345,.012),.135))),osso_busto)
        emblema(P,gemmone(),.030,1.345,.016); [P.due(muovi(foglia(),base(nb(a,y))@euler(0,0,-.9),sulb(a,y,.010),.070),'stoffa2',osso=osso_busto) for a,y in ((.30,1.25),(.42,1.19),(.52,1.13))]
    elif t=='brina':
        guscio(P,'acciaio',lambda a,y,u:r_spigolo(a,y,u)*.6+.008*abs(math.sin(a*5+u*6)),bordo='oro',ncol=52,nr=14); colletto(P,'stoffa2','oro',.055,.097,.018,.45); cintura(P,'stoffa','oro'); cupola(P,'acciaio','oro',2,.126); spalla_q(P,cristalli(7,3),base(V3(0,0,1),su=NAP)@np.eye(3),APICE+V3(-.005,-.030,0),.165)
        emblema(P,fiocco(),.072,1.385,.022); [P.due(muovi(prisma(V3(0,0,0),V3(0,1,0),.055-.010*k,.010),np.diag([1,-1,-1]),sulb(.34+.28*k,1.062,.012)),'gemma',ol=False,osso=osso_busto) for k in range(4)]
    elif t=='ragno':
        guscio(P,'acciaio',lambda a,y,u:r_fasce(5,.010)(a,y,u)+.003,bordo='oro',nr=32); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',2,.126); emblema(P,ragnone(),.085,1.375,.016)
        for i in range(3): spalla(P,tubo([APICE+V3(-.02,-.02,(.05-.05*i)),APICE+V3(.04,.085-.01*i,(.07-.07*i)),APICE+V3(.135,.060-.02*i,(.085-.085*i)),APICE+V3(.185,-.065,(.085-.085*i))],[.016,.015,.011,.0015],7,14),'acciaio2' if i%2 else 'acciaio',mondo=True)
        for s in (-1,1): [striscia(P,[(s*.15,1.24-.05*k),(s*.45,1.215-.045*k),(s*.85,1.25-.05*k)],.0035,'gemma',.013,ol=False) for k in range(3)]
    elif t=='sepolcro':
        guscio(P,'acciaio2',lambda a,y,u:.0,bordo='oro',off=.001); cintura(P,'cuoio','oro',orn=(teschio(tri=350,mand=False),.085)); P.add(tubo([sulb(0,y,.010) for y in np.linspace(1.50,1.16,12)],[.013],8,24,bugna=lambda q,a:1+.25*math.sin(q*12*TAU)),'osso',osso=osso_busto)
        for i,y in enumerate((1.475,1.415,1.355,1.295,1.235)):
            for s in (-1,1): striscia(P,[(s*.04,y),(s*.45,y+.018),(s*1.0,y+.012),(s*1.6,y-.02),(s*2.2,y-.01),(s*2.9,y+.02)],.0125-.0008*i,'osso',.010,k=22)
        cupola(P,'acciaio','oro',2,.125); spalla_q(P,teschio(tri=600),base(V3(.80,.30,.52)),APICE+V3(-.005,-.030,.025),.165)
    elif t=='rovi':
        guscio(P,'acciaio',lambda a,y,u:.003+.004*math.cos(a*2+u*5),bordo='acciaio2'); cintura(P,'cuoio','oro'); cupola(P,'acciaio','acciaio2',2,.126); R=random.Random(6)
        for k in range(4):
            Q=[(.9*math.sin(q*3.2+k*1.6)+k*PI/2*.0+(PI if k>2 else 0),lerp(1.10,1.50,q)) for q in np.linspace(0,1,12)]; striscia(P,Q,.0095,'acciaio2',.012,k=40)
            for a,y in Q[1:-1]: n=nb(a,y)+V3(R.random()-.5,R.random()-.3,0); p=sulb(a,y,.016); P.add(tubo([p,p+n*.018,p+n*.038],[.0075,.005,.001],5,4),'osso',ol=False,osso=osso_busto)
        emblema(P,rosa(),.058,1.40,.018); [spalla_q(P,rosa(),base(d),APICE+o,.042) for d,o in ((V3(.6,.6,.5),V3(.0,-.01,.045)),(V3(.8,.5,-.3),V3(.03,-.02,-.035)))]
        for i in range(5): a=lerp(-1.1,1.1,i/4); spalla(P,tubo([APICE+V3(-.01,-.02,math.sin(a)*.07),APICE+V3(.045,.05,math.sin(a)*.10),APICE+V3(.055,.125-.04*abs(a),math.sin(a)*.12)],[.013,.010,.001],6,8),'acciaio2',mondo=True)
    elif t=='mietitore':
        guscio(P,'stoffa2',lambda a,y,u:.004+.008*abs(math.sin(a*5))*(1-u),bordo='oro',ncol=64); colletto(P,'stoffa2','oro',.075,.100,.030,.55); cintura(P,'cuoio','oro',orn=(gemmone(),.030))
        for s in (-1,1): striscia(P,[(s*.75,1.535),(s*.35,1.40),(0,1.24)],.014,'acciaio',.012)
        emblema(P,teschio(tri=350,mand=False),.095,1.245,.004); cupola(P,'acciaio','oro',1,.126); [spalla(P,tubo([(math.sin(a)*.118,-.05,math.cos(a)*.118),(math.sin(a)*.140,-.11,math.cos(a)*.140),(math.sin(a+.1)*.130,-.20-.025*math.sin(a*3),math.cos(a+.1)*.130)],[.030,.032,.003],7,7,flat=.35,su=(math.cos(a),0,-math.sin(a))),'stoffa2') for a in np.linspace(0,TAU,9,endpoint=False)]
        for k,(h,z) in enumerate(((.215,-.005),(.150,.045))):
            W,F=lama([(0,0),(-.06,-h*.5),(-.17,-h),(-.30,-h*1.05)],[.024,.032,.022,0],[.020,.020,.012,0],[.014,.014,.010,.002],18,'mono'); W=np.c_[W[:,0],-W[:,1],W[:,2]]; F=[f[::-1] for f in F]; spalla(P,muovi((W,F),euler(0,0,-.40),APICE+V3(0,-.02,z),.85),'acciaio',mondo=True)
    elif t=='leone':
        guscio(P,'acciaio',r_muscoli,bordo='oro',ncol=72,nr=26); cintura(P,'stoffa','oro'); cupola(P,'acciaio','oro',3,.128,slot2='stoffa'); spalla_q(P,leone(tri=480),base(V3(.80,.30,.52)),APICE+V3(-.012,-.032,.028),.170); emblema(P,Q1(tornio([(0,0),(1.05,0),(1.15,-.05),(1.0,-.1)],24,asse='z'),'oro'),.062,1.39,.010); emblema(P,leone(tri=450,criniera=False),.175,1.39,-.004)
        for i in range(13): a=PI+lerp(-1.7,1.7,i/12); Q=Pezzo('c'); ciuffo(Q,sulb(a,1.56,.0),nb(a,1.53)*.7+V3(0,-.8,0),.10,.030,'stoffa' if i%2 else 'acciaio2'); P.add(Q.p[0][:2],SLOT[Q.p[0][2]],osso={2:.8,1:.2})
    elif t=='fenice':
        guscio(P,'acciaio',r_scaglie(16,10,.011),bordo='oro',ncol=60,nr=30); cintura(P,'stoffa','oro'); emblema(P,due_ali(6,'stoffa','oro',.75),.150,1.375,.014); emblema(P,rapace(tri=380,cresta=True),.105,1.40,.006,euler(.1)); cupola(P,'acciaio','oro',2,.126)
        spalla_q(P,ala(6,1.,1.1,'stoffa','oro',2),euler(0,-.70,-.40),APICE+V3(.01,-.03,-.005),.235); [spalla(P,tubo([APICE+V3(-.03,-.02,z),APICE+V3(-.005,.06,z+.01),APICE+V3(-.025,.135-abs(z)*.8,z-.02)],[.014,.013,.0015],7,8),'gemma',ol=False,mondo=True) for z in (-.04,.01,.055)]
    elif t=='sole':
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.8,bordo='oro',ncol=64,nr=24); cintura(P,'stoffa','oro',orn=(sole(8),.045)); emblema(P,sole(16),.130,1.385,.018); cupola(P,'acciaio','oro',2,.127); spalla_q(P,sole(12),base(V3(.85,.45,.28)),APICE+V3(.025,-.030,.015),.125); metti(P,sole(16),euler(0,PI,0),(0,1.50,-.205),.235,{2:.6,1:.4})
        colletto(P,'oro',None,.040,.098,.016,.5)
    elif t=='grifone':
        guscio(P,'acciaio',lambda a,y,u:(r_scaglie(18,10,.010)(a,y,u) if y<1.33 else r_muscoli(a,y,u)),bordo='oro',ncol=64,nr=30); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',2,.127); spalla_q(P,rapace(tri=520,becco='oro',corpo='bianco'),base(V3(.80,.22,.55)),APICE+V3(-.010,-.035,.025),.185); emblema(P,scudo_ali(),.105,1.40,.014)
        for s in (-1,1): P.copia(ala(5,1.,1.1,'bianco','oro',2),(lambda p:muovi(p,euler(0,-1.0,0)@euler(-.10),(.060,1.42,-.185),.27)) if s>0 else (lambda p:specchia(muovi(p,euler(0,-1.0,0)@euler(-.10),(.060,1.42,-.185),.27))),{2:.6,1:.4})
    elif t=='minotauro':
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*1.2+.003,bordo='oro',ncol=64,nr=24); cintura(P,'cuoio','oro',h=.026,orn=(taurus(tri=420),.085,.004)); cupola(P,'acciaio','oro',3,.140,slot2='acciaio2'); pelliccia(P,'acciaio2','capelli',.065,spalle=False)
        for z,k in ((-.005,1.),): spalla(P,tubo([APICE+V3(-.02,-.03,z),APICE+V3(.075,.015,z+.01),APICE+V3(.125,.095,z+.03),APICE+V3(.095,.185,z+.06)],[.036,.031,.021,.002],9,16,bugna=lambda t,b:1+.08*max(0,math.sin(t*6*TAU))*(1-t)),'osso',mondo=True); spalla(P,tubo([APICE+V3(-.015,-.028,z),APICE+V3(.012,-.016,z)],[.046,.042],12,3),'oro',mondo=True)
        for s in (-1,1): [P.add(tubo([sulb(s*a,y,.012),sulb(s*a,y,.034),sulb(s*a,y+.010,.054)],[.014,.010,.001],7,5),'osso',osso=osso_busto) for a,y in ((.95,1.36),(1.05,1.28),(.95,1.20))]
        emblema(P,labirinto(),.058,1.375,.020)
    elif t=='drago':
        guscio(P,'acciaio',lambda a,y,u:(r_scaglie(20,14,.010)(a,y,u) if abs(a)>.38 else .004+.009*(1-(u*9)%1)),bordo='oro',ncol=72,nr=37,quale=lambda a,y:'oro' if abs(a)<.36 else 'acciaio'); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',2,.128,rilievo=lambda a,y:.005*abs(math.sin(a*6+y*60))); spalla_q(P,drago(tri=650,fauci=.22),base(V3(.78,.16,.60)),APICE+V3(-.035,-.035,.005),.170)
        for i,y in enumerate((1.53,1.46,1.38,1.30,1.22)): P.add(tubo([sulb(PI,y,.0),sulb(PI,y+.02,.040),sulb(PI,y+.045,.085-.008*i)],[.022,.015,.0015],7,6,flat=.55,su=(1,0,0)),'osso',osso=osso_busto)
        emblema(P,gemmone(),.034,1.44,.018)
    elif t=='vulcano':
        guscio(P,'acciaio',r_roccia,bordo=None,ncol=46,nr=17); cintura(P,'acciaio2','oro',orn=(gemmone(),.032)); R=random.Random(9); emblema(P,gemmone(),.048,1.39,.026)
        for s in (-1,1):
            for q in ([(.14,1.37),(.35,1.31),(.42,1.23),(.70,1.16)],[(.14,1.42),(.40,1.45),(.62,1.40),(.95,1.43)],[(.08,1.33),(.12,1.24),(.05,1.15)],[(2.5,1.45),(2.3,1.33),(2.7,1.22),(2.5,1.12)]): striscia(P,[(s*a,y) for a,y in q],.0060,'gemma',.016,ol=False,k=14)
        cupola(P,'acciaio',None,1,.130,rilievo=lambda a,y:.014*noise.noise(Vector((math.sin(a)*2,y*14,math.cos(a)*2))),n=18)
        for i in range(6): a=TAU*i/6; spalla(P,rumore(muovi(prisma(V3(0,0,0),V3(0,1,0)+V3(math.sin(a)*.4,0,math.cos(a)*.4),.10+.05*R.random(),.030,5),base(V3(0,0,1),su=NAP),APICE+V3(-.015,-.045,0)+V3(0,0,math.cos(a)*.05)),.004,30,i),'acciaio2' if i%2 else 'acciaio',mondo=True)
        for z in (-.03,.035): spalla(P,tubo([APICE+V3(-.01,-.02,z),APICE+V3(.030,.055,z),APICE+V3(.030,.125,z)],[.016,.013,.0015],6,7),'gemma',ol=False,mondo=True)
    elif t=='abisso':
        guscio(P,'acciaio',lambda a,y,u:.003+.010*abs(math.sin(a*4))*(1-u*.5),bordo='oro',ncol=64); cintura(P,'stoffa','oro',orn=(conchiglia(),.030)); cupola(P,'acciaio','oro',2,.127,rilievo=lambda a,y:.007*abs(math.sin(a*4))); spalla_q(P,conchiglia(),base(V3(.75,.55,.35)),APICE+V3(-.015,-.055,.010),.085)
        for i in range(4): z=.075-.05*i; s=1 if i%2 else -1; pts=[APICE+V3(-.02,-.03,z),APICE+V3(.02,.06,z+.02*s),APICE+V3(.085,.12,z-.02*s),APICE+V3(.075,.185,z+.02*s),APICE+V3(.035,.175,z+.03*s)]; spalla(P,tubo(pts,[.023,.019,.014,.009,.002],8,14),'stoffa',mondo=True); C=cr(pts,7); [spalla(P,sfera(C[q]+V3(.5,-.4,.2)*.018*(1.1-q*.12),.0055,6,4),'gemma',ol=False,mondo=True) for q in (1,2,3,4)]
        emblema(P,occhione(),.062,1.39,.016)
        for s in (-1,1): striscia(P,[(s*.22,1.36),(s*.45,1.30),(s*.40,1.20),(s*.65,1.14)],.011,'stoffa',.012)
    elif t=='serafino':
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.7+.003,bordo='oro',ncol=64,nr=24); cintura(P,'bianco','oro'); colletto(P,'bianco','oro',.050,.098,.014,.5); cupola(P,'acciaio','oro',2,.125,slot2='bianco'); emblema(P,due_ali(5,'bianco','oro',.9),.120,1.375,.014); emblema(P,occhione(),.040,1.40,.022)
        for s in (-1,1):
            for l,r,y,n in ((.42,.12,1.47,6),(.34,-.62,1.40,5),(.27,-1.30,1.32,4)): f=lambda p,l=l,r=r,y=y:muovi(p,euler(0,-1.10,0)@euler(r),(.050,y,-.185),l); P.copia(ala(n,1.,.75,'bianco','acciaio',2 if n>5 else 1),f if s>0 else (lambda p,f=f:specchia(f(p))),{2:.6,1:.4})
        spalla_q(P,ala(4,1.,1.1,'bianco','oro',1),euler(0,-.75,-.55),APICE+V3(.01,-.02,0),.15)
    elif t=='firmamento':
        guscio(P,'acciaio2',lambda a,y,u:.004,bordo='oro'); cintura(P,'stoffa','oro'); cupola(P,'acciaio2','oro',2,.127,slot2='acciaio'); R=random.Random(5); L=[(0,1.42),(.32,1.36),(.22,1.25),(-.12,1.20),(-.36,1.30),(-.62,1.41),(.70,1.43),(.78,1.22)]
        for i,j in ((0,1),(1,2),(2,3),(3,4),(4,0),(4,5),(1,6),(2,7)): striscia(P,[L[i],L[j]],.0030,'oro',.013,ol=False,k=8)
        for i,(a,y) in enumerate(L): emblema(P,Q1(stella((0,0,0),1,.42,5 if i else 8,.42),'gemma',True),.034 if i==0 else .019,y,.014,a=a)
        for a in np.linspace(1.5,TAU-1.5,8): emblema(P,Q1(stella((0,0,0),1,.42,5,.42),'gemma',True),.016,1.18+.30*R.random(),.014,a=a)
        spalla_q(P,Q1(stella((0,0,0),1,.45,5,.34),'gemma'),base(V3(.75,.60,.28)),APICE+V3(.018,.010,.005),.062); spalla(P,muovi(toro((0,0,0),.115,.0055,'y',30,6),euler(0,0,-.9)@euler(.25),APICE+V3(0,-.01,0)),'oro',mondo=True); spalla(P,sfera(APICE+euler(0,0,-.9)@euler(.25)@V3(0,0,.115)+V3(0,-.01,0),.015,10,7),'acciaio',mondo=True)
        P.add(muovi(toro((0,0,0),.185,.0065,'z',40,6),euler(.12),(0,1.62,-.215)),'oro',osso={2:.8,1:.2}); [P.add(muovi(stella((0,0,0),.030 if i%2==0 else .019,.011 if i%2==0 else .008,5,.011),None,euler(.12)@V3(math.sin(a)*.185,math.cos(a)*.185,0)+V3(0,1.62,-.212)),'gemma' if i%2==0 else 'oro',osso={2:.8,1:.2}) for i,a in enumerate(np.linspace(-2.1,2.1,9))]
    elif t=='luna':
        guscio(P,'acciaio',lambda a,y,u:.003+.010*math.exp(-((y-1.43+.10*math.cos(a*1.2))/.025)**2)*(abs(a)<1.4),bordo='oro',ncol=64,nr=26); cintura(P,'stoffa','oro',orn=(mezzaluna(),.045)); colletto(P,'acciaio','oro',.045,.098,.014,.45); cupola(P,'acciaio','oro',2,.125); emblema(P,mezzaluna(),.085,1.385,.016)
        for k,(s_,o,r) in enumerate(((.235,V3(.005,.030,0),0),)): spalla(P,muovi(luna(.5,.405,.20,.10),base(V3(.35,-.10,1))@euler(0,0,PI/2),APICE+o,s_),'acciaio',mondo=True)
        spalla(P,sfera(APICE+V3(.006,.040,.004),.024,12,8),'gemma',ol=False,mondo=True); P.add(muovi(luna(.5,.415,.185,.07),euler(.10)@euler(0,0,PI/2),(0,1.63,-.215),.46),'oro',osso={2:.8,1:.2})
        for i in range(5): a=lerp(-.75,.75,i/4); P.add(tubo([sulb(a,1.145,.010),sulb(a,1.10,.018)],[.003],5,3),'oro',ol=False,osso=osso_busto); P.add(prisma(sulb(a,1.115,.022),(0,-1,0),.040,.009),'gemma',ol=False,osso=osso_busto)
    elif t=='tempo':
        guscio(P,'acciaio',lambda a,y,u:r_fasce(4,.008)(a,y,u)+.003,bordo='oro',nr=30); cintura(P,'cuoio','oro',orn=(Q1(ingranaggio(.5,10,.16,.4),'oro'),.075)); cupola(P,'acciaio','oro',2,.127); emblema(P,orologio(),.078,1.385,.018)
        for a,y,s_,sl in ((.52,1.27,.085,'acciaio2'),(-.50,1.30,.070,'acciaio2'),(-.62,1.22,.055,'oro'),(.72,1.33,.055,'oro')): emblema(P,Q1(ingranaggio(.5,11,.16,.40),sl),s_,y,.014,a=a)
        spalla_q(P,Q1(ingranaggio(.5,12,.12,.45),'oro'),base(V3(.80,.55,.22)),APICE+V3(.022,-.018,.010),.150); spalla_q(P,gemmone(),base(V3(.80,.55,.22)),APICE+V3(.022,-.018,.010),.026); spalla_q(P,Q1(ingranaggio(.5,9,.16,.40),'acciaio2'),base(V3(.80,.35,-.48)),APICE+V3(.010,-.035,-.075),.085)
        metti_w(P,ingranaggio(.5,18,.05,.78),euler(.10),(0,1.60,-.215),.42,'oro',{2:.8,1:.2}); [P.add(muovi(piastra([(0,l),(-w,l*.6),(-w*.5,-.02),(w*.5,-.02),(w,l*.6)],.010,.002,'xy'),euler(.10)@euler(0,0,-a),(0,1.60,-.222)),'gemma',osso={2:.8,1:.2}) for a,l,w in ((.55,.15,.012),(-1.0,.10,.015))]
    return P
# emblemi (guardano +z, misura 1 circa)
@memo
def nodo():
    P=Pezzo('n'); P.add(toro((0,0,0),1.0,.12,'z',26,6),'oro')
    for k in range(3): a=TAU*k/3; P.add(tubo([(math.sin(a+q)*.55+math.sin(a)*.35,math.cos(a+q)*.55+math.cos(a)*.35,.08*math.sin(3*q)) for q in np.linspace(0,TAU,18,endpoint=False)],[.10],6,chiuso=True,k=18),'oro')
    return P
@memo
def torre():
    P=Pezzo('t'); P.add(piastra([(-.75,.8),(.75,.8),(.70,-.1),(0,-1.0),(-.70,-.1)],.14,.05,'xy'),'stoffa'); P.add(piastra([(-.28,-.45),(-.28,.15),(-.38,.22),(-.38,.55),(-.22,.55),(-.22,.42),(-.08,.42),(-.08,.55),(.08,.55),(.08,.42),(.22,.42),(.22,.55),(.38,.55),(.38,.22),(.28,.15),(.28,-.45)],.22,.03,'xy'),'oro'); P.add(scatola((0,-.2,.10),(.16,.32,.06),.02,1),'scuro',ol=False); return P
@memo
def zampa(): P=Pezzo('z'); P.add(sfera((0,-.25,0),(.55,.45,.25),12,8),'gemma',ol=False); [P.add(sfera((x,y,0),(.20,.28,.2),9,6),'gemma',ol=False) for x,y in ((-.62,.22),(-.22,.60),(.22,.60),(.62,.22))]; return P
def foglia():
    W,F=lama([(0,.5),(.04,.0),(0,-.75)],[.10,.34,0],[.10,.34,0],[.10,.14,.02],8,'rombo'); return np.c_[W[:,2],-W[:,1],W[:,0]],F
@memo
def gemmone(): P=Pezzo('g'); P.add(gemma_((0,0,.10),(1,1.2,.65),8),'gemma',ol=False); P.add(muovi(toro((0,0,0),1.12,.24,'z',18,6),s=(1,1.2,1)),'oro'); return P
@memo
def fiocco():
    P=Pezzo('f')
    for i in range(6):
        a=TAU*i/6; R=euler(0,0,a); P.add(muovi(tubo([(0,.1,0),(0,1,0)],[.10,.05],6,3),R),'gemma',ol=True); [P.add(muovi(tubo([(0,y,0),(s*.28,y+.24,0)],[.07,.03],5,3),R),'gemma',ol=True) for y in (.42,.68) for s in (-1,1)]
    P.add(gemma_((0,0,.1),(.26,.26,.2),6),'acciaio',ol=False); return P
@memo
def ragnone():
    P=Pezzo('r'); P.add(sfera((0,-.35,0),(.42,.55,.35),14,9),'acciaio2'); P.add(sfera((0,.30,.05),(.30,.28,.26),12,8),'acciaio2'); P.add(muovi(piastra([(0,.28),(-.18,0),(0,-.28),(.18,0)],.10,0,'xy'),None,(0,-.35,.34)),'gemma',ol=False); [P.add(sfera((s*x,y,.27),.055,7,5),'gemma',ol=False) for s in (-1,1) for x,y in ((.08,.38),(.19,.44))]
    for s in (-1,1):
        for i in range(4): a=lerp(.75,-.95,i/3); P.add(tubo([(s*.2,.1,0),(s*.75,.35+a*.6,.22),(s*1.15,a*1.1,.0)],[.085,.075,.015],6,9),'acciaio')
    return P
@memo
def labirinto():
    P=Pezzo('l'); P.add(tornio([(0,.02),(1.05,.02),(1.12,-.06),(1,-.12)],26,asse='z'),'acciaio2')
    for R,d in ((.95,0.),(.66,2.2),(.38,4.2)): P.add(muovi(toro((0,0,.04),R,.085,'z',22,6,TAU*.86),euler(0,0,d)),'oro')
    P.add(sfera((0,0,.06),.16,10,6),'gemma',ol=False); return P
@memo
def occhione(): P=Pezzo('o'); P.add(sfera((0,0,0),(1,.72,.45),18,11),'bianco'); P.add(sfera((0,0,.30),(.46,.50,.22),14,9),'gemma',ol=False); P.add(sfera((0,0,.46),(.12,.36,.09),9,7),'scuro',ol=False); P.add(muovi(toro((0,0,-.02),1.05,.16,'z',26,6),s=(1,.78,1)),'oro'); return P
@memo
def due_ali(n,a,b,ap=1.1):
    P=Pezzo('d')
    for s in (-1,1): f=lambda p:muovi(p,euler(0,PI/2+.0,0),(.12,-.25,0)); P.copia(ala(n,1.,ap,a,b,2),f if s>0 else (lambda p:specchia(f(p))))
    return P
@memo
def scudo_ali(): P=Pezzo('s'); P.copia(due_ali(5,'bianco','acciaio')); P.add(piastra([(-.30,.32),(.30,.32),(.28,-.05),(0,-.45),(-.28,-.05)],.14,.04,'xy'),'stoffa'); P.add(stella((0,0,.07),.2,.09,4,.08),'oro'); P.p[-2]=(P.p[-2][0]+V3(0,0,.12),*P.p[-2][1:]); P.p[-1]=(P.p[-1][0]+V3(0,0,.13),*P.p[-1][1:]); return P
@memo
def mezzaluna(): P=Pezzo('m'); P.add(muovi(luna(.95,.78,.36,.18),euler(0,0,.5)),'oro'); P.add(stella((.22,.12,.02),.36,.15,5,.12),'gemma'); return P
@memo
def orologio():
    P=Pezzo('o'); P.add(ingranaggio(1.1,14,.16,.80),'oro'); P.add(tornio([(0,.0),(.86,.0),(.90,-.06)],26,asse='z'),'bianco'); [P.add(muovi(scatola((0,.68,.05),(.07 if i%3 else .12,.16,.06),.01,1),euler(0,0,TAU*i/12)),'acciaio2',ol=False) for i in range(12)]
    for a,l,w in ((.62,.62,.07),(-1.0,.42,.09)): P.add(muovi(piastra([(0,l),(-w,l*.6),(-w*.5,-.1),(w*.5,-.1),(w,l*.6)],.06,.0,'xy'),euler(0,0,-a),(0,0,.08)),'gemma',ol=False)
    P.add(sfera((0,0,.10),.10,9,6),'oro'); return P

# ================================================================ GUANTI (spazio dell'avambraccio: origine nel gomito, -y verso la mano, +x verso fuori)
GO=V3(.2,1.505,-.005)+BR@V3(0,-.34,0)
def go(p): return muovi(p,BR,GO)
O7={7:1.}; O5={5:1.}
def g2(P,p,slot,ol=True): P.due(go(p),slot,ol=ol,osso=O7,osso2=O5)
def gq(P,Q,R=None,t=(0,0,0),s=1.): P.copia(Q,lambda p:go(muovi(p,R,t,s)),O7); P.copia(Q,lambda p:specchia(go(muovi(p,R,t,s))),O5)
_MANI={}
def mano(P,da,mappa=None,taglio=-.262):
    """la mano viene dal guanto già in gioco, così ogni eroe la chiude bene sull'arma"""
    from leggi import load
    if da not in _MANI:
        d=load('guanti%d'%da); W=(d['P']-GO)@BR; I=d['I']; I=I[(d['P'][I][:,:,0]>0).all(1)&(W[I][:,:,1]<taglio).all(1)]; u=np.unique(np.round(W[np.unique(I)],5),axis=0); key={tuple(np.round(w,4)):None for w in W}; V=[];m={};F=[];S=[]
        for t in I:
            f=[]
            for i in t:
                k=tuple(np.round(W[i],4)); 
                if k not in m: m[k]=len(V); V.append(W[i])
                f.append(m[k])
            if len(set(f))==3: F.append(tuple(f)); S.append(SLOT[d['S'][t[0]]])
        _MANI[da]=(np.array(V),F,S)
    V,F,S=_MANI[da]
    for sl in sorted(set(S)): P2=Pezzo('x'); P2.add((V,[f for f,q in zip(F,S) if q==sl]),sl); compatta(P2); g2(P,P2.p[0][:2],(mappa or {}).get(sl,sl))
def manica(P,slot='acciaio',bordo='oro',y0=-.255,y1=-.015,r0=.061,r1=.085,bugna=None,svaso=0,k=12,n=18):
    pr=np.linspace(0,1,k); G=np.array([[((lerp(r0,r1,u)+(bugna(a,u) if bugna else 0)+svaso*max(0,u-.72)**1.5*6)*math.sin(a),lerp(y0,y1,u),(lerp(r0,r1,u)+(bugna(a,u) if bugna else 0)+svaso*max(0,u-.72)**1.5*6)*math.cos(a)) for a in np.linspace(0,TAU,n,endpoint=False)] for u in pr]); H=G[[-1,0]]*V3(.88,1,.88); W,F=griglia(np.vstack([H[1:],G,H[:1]]),True); g2(P,(W,F),slot)
    if bordo:
        for g in (G[0],G[-1]): g2(P,tubo(g,[.0065],6,chiuso=True,k=n),bordo)
def nocche(P,slot='acciaio',r=.013,y=-.385,punta=0,n=4):
    for i in range(n): z=(i-(n-1)/2)*.0245; c=V3(.036-.004*abs(i-1.5),y,z); g2(P,sfera(c,(r*.8,r,r*.95),9,6),slot) if not punta else g2(P,tubo([c-V3(.008,0,0),c+V3(punta*.45,-.004,0),c+V3(punta,-.012,0)],[r,r*.7,.001],7,5),slot)
def lungo(P,Q,y,s,o=.0,R=None): r=lerp(.085,.061,(-.015-y)/.24); gq(P,Q,base(V3(1,0,0))@(R if R is not None else np.eye(3)),(r+o,y,0),s)
def guanti(t,P):
    me={'acciaio':'acciaio'}
    if t=='brigante': mano(P,0,{'cuoio':'cuoio'}); manica(P,'stoffa',None,bugna=lambda a,u:.005*math.sin(u*9*TAU+a),k=30); [g2(P,tornio([(.060+.1*(y+.25)*.1,y-.010),(.074+.10*(y+.25),y),(.060,y+.010)],18),'cuoio2') for y in (-.22,-.14,-.06)]; nocche(P,'acciaio2',.011); gq(P,coltello(),euler(0,0,.06),(.083,-.085,0),.115)
    elif t=='miliziano': mano(P,0,{'cuoio':'stoffa'}); manica(P,'stoffa','cuoio',bugna=lambda a,u:.005*abs(math.cos(a*5)),n=30,r1=.082); g2(P,muovi(piastra([(-.034,.095),(.034,.095),(.040,0),(.026,-.095),(-.026,-.095),(-.040,0)],.012,.005,'xy',bomb=.010),base(V3(1,.10,0)),(.080,-.130,0)),'acciaio'); [g2(P,sfera((.090,y,z),.0065,7,5),'acciaio2',ol=False) for y,z in ((-.06,.022),(-.06,-.022),(-.19,.016),(-.19,-.016))]; nocche(P,'acciaio',.0125)
    elif t=='cacciatore':
        mano(P,0); manica(P,'cuoio','cuoio2'); [g2(P,*(lambda Q:(Q.p[0][:2],SLOT[Q.p[0][2]]))(_cf(a,q))) for q in range(2) for a in np.linspace(0,TAU,13,endpoint=False)]
        for s in (1,-1): g2(P,tubo([(math.sin(s*q*TAU*1.5)*lerp(.068,.084,q),lerp(-.235,-.075,q),math.cos(s*q*TAU*1.5)*lerp(.068,.084,q)) for q in np.linspace(0,1,16)],[.0048],5,28),'cuoio2',ol=False)
        nocche(P,'osso',.008,punta=.030)
    elif t=='maglia': mano(P,0,{'cuoio':'acciaio2'}); manica(P,'acciaio','cuoio',bugna=lambda a,u:.0032*math.sin(a*13)*math.sin(u*13*PI),n=34,k=26); g2(P,muovi(tornio([(0,.16),(.35,.13),(.8,.06),(1,-.02),(.9,-.10)],20,asse='z'),base(V3(1,0,0)),(.076,-.115,0),.045),'acciaio2'); nocche(P,'acciaio2',.0125)
    elif t=='nordico': mano(P,1,{'stoffa':'cuoio'}); manica(P,'cuoio','oro'); lungo(P,nodo(),-.125,.034,.006); [g2(P,tornio([(.06,y-.009),(.074+.10*(y+.25),y),(.06,y+.009)],18),'acciaio') for y in (-.205,-.048)]; nocche(P,'acciaio',.0125); [g2(P,*(lambda Q:(Q.p[0][:2],SLOT[Q.p[0][2]]))(_cf(a,0))) for a in np.linspace(0,TAU,13,endpoint=False)]
    elif t=='messaggero': mano(P,1); manica(P,'acciaio','oro',bugna=lambda a,u:.004*math.sin(u*PI)); gq(P,ala(5,1.,1.0,'bianco','oro',2),euler(0,0,-.35)@euler(.25),(.078,-.150,.010),.170); nocche(P,'oro',.011)
    elif t=='legionario': mano(P,1,{'stoffa':'cuoio'}); manica(P,'acciaio','oro',bugna=lambda a,u:.009*(1-(u*5)%1),k=31); nocche(P,'oro',.0125); lungo(P,Q1(stella((0,0,0),1,.45,4,.4),'oro'),-.10,.032,.016); [g2(P,tubo([(math.sin(a)*.080,-.018,math.cos(a)*.080),(math.sin(a)*.098,.004,math.cos(a)*.098),(math.sin(a)*.102,.030,math.cos(a)*.102)],[.012,.013,.010],6,5,flat=.4,su=(math.sin(a),0,math.cos(a))),'stoffa') for a in np.linspace(.6,TAU-.6,10)]
    elif t=='sentinella': mano(P,2,{'cuoio':'acciaio2','gemma':'acciaio'}); manica(P,'acciaio','acciaio2',bugna=lambda a,u:.014*max(0,1-abs(ang(a-PI/2))/.9)*math.sin(u*PI),svaso=.030,n=22); lungo(P,torre(),-.105,.034,.017); nocche(P,'oro',.012)
    elif t=='lupo': mano(P,3,{'cuoio':'cuoio'}); manica(P,'acciaio','oro'); lungo(P,lupo(tri=480),-.115,.130,-.012,euler(0,0,PI)@euler(0)); [g2(P,*(lambda Q:(Q.p[0][:2],'acciaio2'))(_cf(a,0))) for a in np.linspace(0,TAU,12,endpoint=False)]; artigli(P,'osso')
    elif t=='corvo': mano(P,3); manica(P,'acciaio','oro'); [piuma_g(P,a,y,l,'stoffa' if i%2 else 'acciaio2') for i,(a,y,l) in enumerate([(PI/2+q,yy,ll) for yy,ll in ((-.185,.11),(-.125,.12),(-.065,.12)) for q in (-.55,0,.55)])]; artigli(P,'acciaio2')
    elif t=='cervo': mano(P,1,{'stoffa':'cuoio'}); manica(P,'cuoio','oro'); gq(P,palco('osso'),euler(0,0,-.55)@euler(0,-.5,0),(.072,-.14,.0),.125); [g2(P,muovi(foglia(),base(V3(math.sin(a),.25,math.cos(a)),su=(0,-1,0)),(math.sin(a)*.090,-.045,math.cos(a)*.090),.060),'stoffa2' if i%2 else 'acciaio') for i,a in enumerate(np.linspace(0,TAU,9,endpoint=False))]; lungo(P,gemmone(),-.19,.015,.004)
    elif t=='brina': mano(P,2); manica(P,'acciaio','oro',bugna=lambda a,u:.006*abs(math.sin(a*3)),n=24); [g2(P,prisma(V3(.070,y,z),V3(.75,.75,z*6),l,.015),'gemma' if i%2==0 else 'acciaio') for i,(y,z,l) in enumerate(((-.17,0,.085),(-.12,.022,.10),(-.11,-.024,.080),(-.06,0,.115)))]; nocche(P,'gemma',.011,punta=.030)
    elif t=='ragno': mano(P,3); manica(P,'acciaio','oro'); lungo(P,ragnone(),-.115,.052,.008); artigli(P,'acciaio2')
    elif t=='sepolcro': mano(P,2,{'cuoio':'acciaio2','acciaio':'osso','gemma':'osso'}); manica(P,'acciaio2','oro'); lungo(P,teschio(tri=420,mand=False),-.095,.125,-.004); [g2(P,tornio([(.06,y-.008),(.073+.1*(y+.25),y),(.06,y+.008)],16),'osso') for y in (-.225,-.195,-.165)]; nocche(P,'osso',.012)
    elif t=='rovi':
        mano(P,3); manica(P,'acciaio','acciaio2')
        for s in (0,2.1,4.2): g2(P,tubo([(math.sin(s+q*TAU*1.2)*lerp(.070,.092,q),lerp(-.24,-.03,q),math.cos(s+q*TAU*1.2)*lerp(.070,.092,q)) for q in np.linspace(0,1,16)],[.0085],6,30),'acciaio2'); [g2(P,tubo([(math.sin(a)*r,y,math.cos(a)*r),(math.sin(a)*(r+.036),y+.012,math.cos(a)*(r+.036))],[.008,.001],5,3),'osso',ol=False) for q in (.15,.4,.65,.9) for a,y,r in [(s+q*TAU*1.2,lerp(-.24,-.03,q),lerp(.072,.094,q))]]
        lungo(P,rosa(),-.11,.032,.012); artigli(P,'osso')
    elif t=='mietitore':
        mano(P,3); manica(P,'stoffa2','oro',bugna=lambda a,u:.008*abs(math.sin(a*3.5))*u,svaso=.050,n=28); W,F=lama([(0,.04),(-.02,-.08),(-.09,-.17),(-.18,-.20)],[.022,.028,.020,0],[.018,.016,.010,0],[.012,.012,.009,.002],16,'mono'); W=np.c_[W[:,0],-W[:,1],W[:,2]]; F=[f[::-1] for f in F]; g2(P,muovi((W,F),euler(0,PI/2*0,-.22),(.080,-.15,.0)),'acciaio'); g2(P,sfera((.080,-.15,0),(.016,.024,.024),10,7),'oro'); artigli(P,'acciaio')
    elif t=='leone': mano(P,4,{'cuoio':'cuoio'}); manica(P,'acciaio','oro'); lungo(P,leone(tri=420),-.105,.115,-.002); nocche(P,'oro',.013); [g2(P,*(lambda Q:(Q.p[0][:2],'stoffa'))(_cf(a,0))) for a in np.linspace(0,TAU,12,endpoint=False)]
    elif t=='fenice': mano(P,4); manica(P,'acciaio','oro',bugna=lambda a,u:.006*(1-(u*6)%1),k=25); gq(P,ala(6,1.,.95,'stoffa','oro',2),euler(0,0,-.40)@euler(.15),(.076,-.160,.015),.215); [g2(P,tubo([(.080,-.10+.03*k,z),(.112,-.04+.03*k,z*1.3),(.105,.03+.03*k,z)],[.010,.009,.001],6,7),'gemma',ol=False) for k,z in enumerate((-.025,.025))]; nocche(P,'gemma',.010)
    elif t=='sole': mano(P,4); manica(P,'acciaio','oro',svaso=.020); lungo(P,sole(12),-.110,.088,.012); nocche(P,'oro',.010,punta=.024)
    elif t=='grifone': mano(P,4,{'oro':'oro'}); manica(P,'acciaio','oro'); [piuma_g(P,PI/2+q,y,l,'bianco' if i%2 else 'oro') for i,(y,l,q) in enumerate(((-.17,.12,0),(-.14,.12,.5),(-.14,.12,-.5),(-.09,.13,.25),(-.09,.13,-.25),(-.05,.12,.7),(-.05,.12,-.7)))]; lungo(P,gemmone(),-.205,.016,.004); artigli(P,'oro')
    elif t=='minotauro': mano(P,5,{'osso':'osso'}); manica(P,'acciaio','oro',r1=.092,r0=.066); lungo(P,taurus(tri=480),-.105,.118,.004); [g2(P,tornio([(.06,y-.011),(.080+.1*(y+.25),y),(.06,y+.011)],18),'cuoio') for y in (-.225,-.045)]; nocche(P,'osso',.013,punta=.030)
    elif t=='drago': mano(P,3); manica(P,'acciaio','oro',bugna=lambda a,u:.007*abs(math.sin(a*4+(math.floor(u*7)%2)*PI/2))*(1-(u*7)%1),n=34,k=29); gq(P,drago(tri=520,fauci=.25),base(V3(.55,-.80,0),su=(1,0,0)),(.090,-.105,0),.130); artigli(P,'osso')
    elif t=='vulcano': mano(P,5,{'osso':'acciaio2','oro':'gemma'}); W0=len(P.p); manica(P,'acciaio',None,bugna=lambda a,u:.014*noise.noise(Vector((math.sin(a)*2,u*5,math.cos(a)*2)))+.006,n=16,k=8); [g2(P,tubo([(math.sin(a+.2*math.sin(q*7))*lerp(.075,.098,q),lerp(-.24,-.03,q),math.cos(a+.2*math.sin(q*7))*lerp(.075,.098,q)) for q in np.linspace(0,1,7)],[.0052],5,12),'gemma',ol=False) for a in (.3,1.57,2.8,4.2,5.4)]; [g2(P,prisma(V3(.078,y,z),V3(.8,.6,z*5),l,.020,5),'acciaio2') for y,z,l in ((-.16,.0,.07),(-.10,.026,.085),(-.09,-.028,.075),(-.04,0,.095))]; nocche(P,'gemma',.011)
    elif t=='abisso':
        mano(P,5,{'osso':'gemma'}); manica(P,'acciaio','oro',bugna=lambda a,u:.008*abs(math.sin(a*3.5))*u,n=28,svaso=.020); lungo(P,conchiglia(),-.175,.046,.004)
        for s in (0,PI): pts=[(math.sin(s+q*TAU*.9+.6)*lerp(.072,.112,q),lerp(-.225,.035,q),math.cos(s+q*TAU*.9+.6)*lerp(.072,.112,q)) for q in np.linspace(0,1,12)]; g2(P,tubo(pts,[.015,.014,.010,.002],7,22),'stoffa'); [g2(P,sfera(V3(*p)*V3(1.13,1,1.13),.0048,6,4),'gemma',ol=False) for p in pts[1:10:2]]
        nocche(P,'bianco',.011)
    elif t=='serafino': mano(P,6); manica(P,'acciaio','oro'); gq(P,ala(6,1.,.75,'bianco','acciaio',2),euler(0,0,-.30)@euler(.25),(.076,-.165,.018),.225); gq(P,ala(4,1.,.75,'bianco','acciaio',1),euler(0,0,-.85)@euler(.20),(.076,-.120,.018),.150); g2(P,toro((0,-.275,0),.083,.0045,'y',28,6),'gemma',ol=False); lungo(P,gemmone(),-.195,.016,.004); nocche(P,'oro',.010)
    elif t=='firmamento': mano(P,6,{'bianco':'acciaio2'}); manica(P,'acciaio2','oro'); [lungo_a(P,Q1(stella((0,0,0),1,.42,5,.4),'gemma'),a,y,s_) for a,y,s_ in ((PI/2,-.11,.032),(PI/2+.7,-.17,.016),(PI/2-.6,-.07,.018),(PI/2+.9,-.06,.014),(PI/2-.9,-.16,.013))]; [g2(P,muovi(toro((0,0,0),R_,.0048,'y',32,6),euler(*q),(0,-.14,0)),'oro') for R_,q in ((.122,(.35,0,.30)),(.135,(-.35,0,-.25)))]; nocche(P,'gemma',.009)
    elif t=='luna': mano(P,6); manica(P,'acciaio','oro',svaso=.020); g2(P,muovi(luna(.5,.405,.20,.10),euler(0,0,0),(.155,-.075,0),.200),'acciaio') if 0 else g2(P,muovi(luna(.5,.405,.20,.10),euler(0,0,-.45),(.135,-.080,0),.205),'acciaio'); lungo(P,gemmone(),-.115,.018,.006); [g2(P,prisma((math.sin(a)*.070,-.262,math.cos(a)*.070),(0,-1,0),.030,.007),'gemma',ol=False) for a in (.9,1.57,2.24)]; nocche(P,'oro',.010)
    elif t=='tempo': mano(P,6); manica(P,'acciaio','oro',bugna=lambda a,u:.006*(1-(u*4)%1),k=25); lungo(P,orologio(),-.110,.043,.014); [g2(P,muovi((lambda w:(np.c_[w[0][:,0],w[0][:,2],w[0][:,1]],[f[::-1] for f in w[1]]))(ingranaggio(.5,14,.07,.78)),None,(0,y,0),s_),'oro') for y,s_ in ((-.232,.178),(-.030,.222))]; nocche(P,'acciaio2',.011)
    return P
def _cf(a,q): Q=Pezzo('c'); r=.082; ciuffo(Q,(math.sin(a+.2*q)*r,-.022-.018*q,math.cos(a+.2*q)*r),(math.sin(a),.55-1.1*q,math.cos(a)),.046,.020,'pelo' if int(a*9+q)%3 else 'capelli'); return Q
def artigli(P,slot): nocche(P,slot,.010,punta=.026)
def piuma_g(P,a,y,l,slot):
    r=lerp(.085,.061,(-.015-y)/.24); Q=Pezzo('c'); d=V3(math.sin(a),0,math.cos(a)); ciuffo(Q,d*r+V3(0,y,0),d*.55+V3(0,1,0),l,.024,slot,su=np.cross(d,(0,1,0))); g2(P,Q.p[0][:2],slot)
def lungo_a(P,Q,a,y,s): r=lerp(.085,.061,(-.015-y)/.24); d=V3(math.sin(a),0,math.cos(a)); gq(P,Q,base(d),d*(r+.008)+V3(0,y,0),s)
# ---------------------------------------------------------------- temi per rarità e nomi
TEMI=[['brigante','miliziano','cacciatore','maglia'],['nordico','messaggero','legionario','sentinella'],['lupo','corvo','cervo','brina'],['ragno','sepolcro','rovi','mietitore'],['leone','fenice','sole','grifone'],['minotauro','drago','vulcano','abisso'],['serafino','firmamento','luna','tempo']]
