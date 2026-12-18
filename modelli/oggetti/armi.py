"""Armi nuove: per ogni tipo il quinto modello (4 fatture) e le due esclusive, Zannadrago ed Eclissi."""
from bestie import *
def T(t): return 'oro' if t>=1 else 'acciaio2'
def metti(P,Q,R=None,t=(0,0,0),s=1.,osso='='): P.copia(Q,lambda p:muovi(p,R,t,s),osso)
def presa(P,y0,y1,r,slot='cuoio',giri=None,n=12,sch=.82):
    """impugnatura fasciata"""
    g=giri or max(4,int((y1-y0)/.026)); P.add(tubo([(0,y0,0),(0,y1,0)],[r],n,g*4+1,flat=sch,su=(1,0,0),bugna=lambda t,a:1+.07*math.sin(t*g*TAU+a)),slot)
def pomo(P,y,r,t,gemma=True):
    P.add(tornio([(r*.55,y-.03),(r*.8,y-.018),(r*.62,y-.008),(r,y+.012),(r*.92,y+.034),(r*.4,y+.052),(0,y+.056)],14),T(t))
    if t>=2 and gemma: P.add(sfera((0,y+.052,0),(r*.5,r*.42,r*.5),10,6),'gemma',ol=False)
def asta(P,y0,y1,r,t,legno='pelo',fasce=4,presa_=(-.22,.18)):
    P.add(tubo([(0,y0,0),(.0,lerp(y0,y1,.5),0),(0,y1,0)],[r*.95,r,r*.97],10,24,bugna=lambda q,a:1+.035*math.sin(a*3+q*9)*(t<2)),legno)
    for i in range(fasce): y=lerp(y0+.12,presa_[0]-.12,i/max(1,fasce-1)); P.add(tornio([(r*.9,y-.018),(r*1.2,y-.014),(r*1.28,y),(r*1.2,y+.014),(r*.9,y+.018)],12),T(t))
    presa(P,presa_[0],presa_[1],r*1.12,n=10,sch=1); 
    for y in presa_: P.add(tornio([(r,y-.012),(r*1.3,y),(r,y+.012)],12),T(t))
    P.add(tornio([(r*1.0,y1-.03),(r*1.35,y1-.01),(r*1.2,y1+.02),(r*.6,y1+.05),(0,y1+.07)],12),T(t))
    if t>=2: P.add(sfera((0,y1+.065,0),r*.62,10,6),'gemma',ol=False)
def runa(P,pts,r=.0055,x=.012):
    """venatura luminosa incisa sui due lati"""
    for s in (-1,1): P.add(tubo([(s*x,y,z) for z,y in pts],[r*.4,r,r,r*.3],5,max(8,len(pts)*3)),'gemma',ol=False)
def collare(P,y,r,h=.05,slot='oro',sz=1): P.add(tornio([(r*.8,y-h/2),(r*1.1,y-h*.38),(r,y),(r*1.1,y+h*.38),(r*.8,y+h/2)],14,sz=sz),slot)
def tacche_(L,dove,quanto,lato=0):
    def f(u,l,r):
        l=l.copy(); r=r.copy(); w=(l,r)[lato]
        for d in dove: w*=1-quanto*np.exp(-((u-d)/.012)**2)
        return l,r
    return f
vecchia=lambda t:tacche_(0,(.33,.58,.8),.16) if t==0 else None

# ================================================================ quinto modello di ogni tipo
def spada4(t):
    """Falcione: lama larga a un filo, punta pesante"""
    P=Pezzo('Falcione_%d'%t); A=[(0,-.14),(0,-.55),(-.012,-1.0),(.0,-1.30),(.035,-1.46)]
    P.add(lama(A,[.045,.052,.085,.120,.0],[.036,.038,.045,.028,.0],[.030,.028,.026,.020,.004],30,'mono',tacche=vecchia(t)),'acciaio')
    P.add(lama([(0,-.12),(0,-.26)],[.05,.047],[.042,.04],[.042,.034],4,'piatta'),'acciaio2' if t<2 else 'oro')
    if t>=1: runa(P,[(.005,-.34),(0,-.7),(-.015,-1.12)],.004 if t<2 else .006,.014) if t>=2 else [P.add(tubo([(s*.0135,-.32,.012),(s*.0125,-.95,.004)],[.004,.004],5,6),'acciaio2',ol=False) for s in (-1,1)]
    if t>=3:
        for y,l in ((-.60,.07),(-.78,.085),(-.96,.075)): P.add(tubo([(0,y,.03),(0,y-.03,.03+l*.6),(0,y+.025,.03+l)],[.018,.014,.002],6,6,flat=.5,su=(1,0,0)),'oro')
    g=[(0,-.118,0),(0,-.125,-.09),(0,-.16,-.16)]; P.add(tubo(g,[.028,.020,.026],10,12),T(t)); P.add(tubo([(0,-.118,0),(0,-.110,.08),(0,-.07,.13)],[.028,.019,.024],10,12),T(t))
    P.add(sfera((0,-.118,0),(.036,.03,.045),12,8),T(t)); P.add(sfera((0,-.165,-.165),.026,10,7),T(t)); P.add(sfera((0,-.065,.135),.024,10,7),T(t))
    if t>=2: P.due(sfera((.034,-.118,0),(.012,.020,.020),10,6),'gemma',ol=False)
    if t>=3: metti(P,leone(tri=420,criniera=False),euler(PI/2),(0,.175,0),.13)
    else: pomo(P,.135,.036,t)
    presa(P,-.095,.125,.031); return P
def ascia4(t):
    """Mezzaluna: lama a falce di luna traforata"""
    P=Pezzo('Mezzaluna_%d'%t); r=.038; asta(P,-1.40,.19,r,t,'pelo' if t!=1 else 'capelli'); c=(0,-1.14)
    # arco della lama: filo all'esterno (verso -z)
    R=.36; cz=-.02; a=np.linspace(-1.22,1.22,30); A=[(cz-R*math.cos(q)*1.02,c[1]+R*1.10*math.sin(q)) for q in a]
    w=[.012,.07,.105,.115,.105,.07,.012]; P.add(lama(A[::-1],[.004,.035,.05,.055,.05,.035,.004],w,[.012,.030,.036,.038,.036,.030,.012],30,'mono',tacche=vecchia(t)),'acciaio')
    for s in (-1,1): P.add(lama([(-.02,c[1]+s*.05),(-.14,c[1]+s*.085),(-.275,c[1]+s*.17)],[.030,.022,.034],[.030,.022,.034],[.05,.036,.026],8,'piatta'),'acciaio2' if t<2 else 'oro')
    P.add(lama([(-.02,c[1]),(-.16,c[1]),(-.28,c[1])],[.032,.018,.030],[.032,.018,.030],[.05,.032,.026],6,'piatta'),'acciaio2' if t<2 else 'oro')
    P.add(scatola((0,c[1],0),(.105,.21,.115),.022),'acciaio2' if t<1 else T(t)); collare(P,c[1]+.12,.05,.03,T(t)); collare(P,c[1]-.12,.05,.03,T(t))
    P.add(tubo([(0,c[1],.05),(0,c[1]-.01,.13),(0,c[1]-.05,.22)],[.040,.028,.003],7,7,flat=.7),'acciaio'); P.add(tubo([(0,-1.38,0),(0,-1.46,0),(0,-1.56,0)],[.034,.026,.003],8,6),'acciaio' if t<2 else 'oro')
    if t>=2: P.due(muovi(gemma_((0,0,0),(.036,.044,.022),8),euler(0,PI/2),(.054,c[1],0)),'gemma',ol=False); runa(P,[(-.30,c[1]+.20),(-.335,c[1]),(-.30,c[1]-.20)],.007,.020)
    if t>=3:
        for s in (-1,1): P.add(stella((0,c[1]+s*.045,-.225),.045,.02,5,.022,piano='yz'),'gemma',ol=False); P.add(tubo([(0,c[1]+s*.10,.04),(0,c[1]+s*.17,.10),(0,c[1]+s*.25,.07)],[.020,.016,.002],6,6),'oro')
    return P
def lancia4(t):
    """Roncone: lama lunga con uncino"""
    P=Pezzo('Roncone_%d'%t); r=.034; asta(P,-1.70,.40,r,t,'pelo' if t%2 else 'capelli',5,(-.30,.16))
    P.add(lama([(0,-1.66),(-.005,-1.86),(.0,-2.08),(.05,-2.27)],[.040,.085,.085,.0],[.036,.040,.030,.0],[.036,.030,.026,.004],24,'mono',tacche=vecchia(t)),'acciaio')
    P.add(lama([(.02,-1.80),(.10,-1.86),(.155,-1.97),(.145,-2.09)],[.032,.028,.020,0],[.032,.024,.016,0],[.030,.026,.020,.004],12,'rombo'),'acciaio')
    P.add(tubo([(0,-1.70,-.02),(0,-1.66,-.12),(0,-1.60,-.18)],[.026,.020,.003],7,7,flat=.7),'acciaio2' if t<2 else 'oro')
    P.add(tornio([(r*.9,-1.56),(r*1.4,-1.58),(r*1.25,-1.66),(r*1.5,-1.70),(r*.8,-1.74)],14),T(t))
    n=5 if t<2 else 8
    for i in range(n): a=TAU*i/n; ciuffo(P,(math.sin(a)*r,-1.56,math.cos(a)*r),(math.sin(a)*.5,.9,math.cos(a)*.5),.16 if t else .11,.022,'stoffa',su=(math.cos(a),0,-math.sin(a)))
    if t>=2: runa(P,[(-.01,-1.76),(-.015,-1.95),(.02,-2.14)],.006,.014); P.due(sfera((.044,-1.66,0),(.012,.022,.022),10,6),'gemma',ol=False)
    if t>=3: metti(P,ala(5,1.,strati=1),euler(PI-.5),(0,-1.68,.02),.20); metti(P,ala(5,1.,strati=1),euler(PI-.5)@np.diag([-1,1,1]),(0,-1.68,.02),.20)
    return P
def pugnali4(t):
    """Kriss: lama a onda"""
    P=Pezzo('Kriss_%d'%t); y=np.linspace(-.13,-.62,24); A=[(.020*math.sin((q+.13)*26)*(1-.3*(-.13-q)/.49),q) for q in y]
    P.add(lama(A,[.052,.036,.032,.026,0],[.046,.036,.032,.026,0],[.026,.024,.021,.017,.003],30,'rombo'),'acciaio')
    if t>=2: runa(P,A[2:19:3],.0045,.011)
    P.add(tubo([(0,-.125,-.085),(0,-.105,-.04),(0,-.118,0),(0,-.105,.045),(0,-.150,.095)],[.010,.017,.024,.017,.006],9,14),T(t)); P.add(tubo([(0,-.125,-.085),(0,-.16,-.10),(0,-.185,-.085)],[.011,.010,.002],7,6),T(t))
    presa(P,-.098,.075,.025,'cuoio' if t<3 else 'stoffa'); P.add(tubo([(0,.07,0),(0,.115,.004),(0,.135,.030),(0,.118,.055)],[.027,.030,.022,.004],10,9),T(t))
    if t>=2: P.due(sfera((.022,-.118,0),(.010,.016,.016),8,6),'gemma',ol=False)
    if t>=3:
        for s in (-1,1): P.add(tubo([(0,-.115,s*.05),(0,-.17,s*.075),(0,-.215,s*.062)],[.012,.009,.002],6,6),'oro')
    return P
def martello4(t):
    """Becco di corvo: martello d'arme con rostro"""
    P=Pezzo('BeccoDiCorvo_%d'%t); r=.037; asta(P,-1.36,.19,r,t); c=-1.22
    P.add(scatola((0,c,0),(.12,.17,.13),.024),'acciaio2'); P.add(tornio([(.050,.05),(.062,.09),(.052,.13),(.080,.17),(.092,.20),(.092,.265),(.078,.285)],8,c=(0,c,0),asse='z'),'acciaio')
    for i in range(4): a=TAU*(i+.5)/4; P.add(muovi(prisma(V3(0,0,0),V3(0,1,0),.055,.026,4),euler(PI/2),(math.sin(a)*.038,c+math.cos(a)*.038,.275)),'acciaio2' if t<2 else 'oro')
    P.add(tubo([(0,c,-.04),(0,c-.015,-.16),(0,c+.02,-.29),(0,c+.10,-.385)],[.066,.058,.038,.003],8,14,flat=.72,su=(1,0,0)),'acciaio')
    P.add(tubo([(0,-1.30,0),(0,-1.42,0),(0,-1.54,0)],[.036,.026,.003],4,6),'acciaio' if t<2 else 'oro')
    for s in (-1,1): P.add(piastra([(-.028,c+.06),(.028,c+.06),(.020,c+.34),(0,c+.40),(-.020,c+.34)],.014,.004),'acciaio2' if t<1 else T(t)); w,f,*z=P.p[-1]; P.p[-1]=(w+V3(s*.040,0,0),f,*z)
    if t>=1: collare(P,c,.062,.0,T(t)) if 0 else P.add(tornio([(.062,-.075),(.072,-.06),(.062,-.045)],12,c=(0,c,0),asse='z'),T(t))
    if t>=2: P.due(muovi(gemma_((0,0,0),(.034,.040,.022),8),euler(0,PI/2),(.060,c,0)),'gemma',ol=False); runa(P,[(-.07,c),(-.17,c-.012),(-.28,c+.02)],.007,.042)
    if t>=3:
        for s in (-1,1): metti(P,ala(5,1.,strati=1),(euler(PI-.9) if s>0 else euler(PI-.9)@np.diag([-1,1,1])),(s*.035,c-.05,.02),.22)
    return P
def lama_falce(P,pts,w0,sp,slot='acciaio',n=34,t=1,denti=0):
    def f(u,l,r):
        if denti: l=l*(1+.28*np.abs(np.sin(u*denti*PI)))
        elif t==0: l=vecchia(0)(u,l,r)[0]
        return l,r
    P.add(lama(pts,[w0*.55,w0*.75,w0*.62,w0*.4,0],[w0*.45,w0*.5,w0*.38,w0*.2,0],[sp,sp*.9,sp*.75,sp*.5,.004],n,'mono',tacche=f),slot)
def falce4(t):
    """Falce doppia: una lama in alto e una più corta dall'altra parte"""
    P=Pezzo('FalceDoppia_%d'%t); r=.034; asta(P,-1.80,.36,r,t,'capelli' if t%2 else 'pelo',5,(-.26,.16))
    lama_falce(P,[(-.01,-1.74),(-.30,-1.80),(-.66,-1.66),(-.90,-1.38),(-1.0,-1.10)][::1],.14,.036,t=t)
    lama_falce(P,[(.01,-1.70),(.20,-1.80),(.42,-1.78),(.60,-1.62),(.66,-1.44)],.0001 if 0 else .11,.032,t=t)
    P.add(scatola((0,-1.74,0),(.095,.20,.12),.022),T(t) if t else 'acciaio2'); P.add(tubo([(0,-1.82,0),(0,-1.92,0),(0,-2.04,0)],[.036,.026,.003],7,6),'acciaio' if t<2 else 'oro')
    P.add(tubo([(0,-.62,0),(0,-.63,.07),(0,-.66,.12)],[.018,.020,.018],8,6),'cuoio')
    if t>=2:
        P.due(muovi(gemma_((0,0,0),(.030,.038,.020),8),euler(0,PI/2),(.049,-1.74,0)),'gemma',ol=False); runa(P,[(-.12,-1.785),(-.42,-1.76),(-.72,-1.58),(-.88,-1.36)],.007,.015); runa(P,[(.10,-1.765),(.30,-1.80),(.50,-1.70)],.006,.013)
    if t>=3:
        metti(P,teschio(tri=420),euler(0,PI/2),(.03,-1.58,0),.16); metti(P,teschio(tri=420),euler(0,-PI/2),(-.03,-1.58,0),.16)
        for z,y,d in ((-.40,-1.83,-.10),(-.62,-1.74,-.11),(.30,-1.87,-.09)): P.add(tubo([(0,y+.02,z),(0,y+d*.5,z),(0,y+d,z+.03*(1 if z<0 else -1))],[.020,.014,.002],6,5,flat=.6,su=(1,0,0)),'oro')
    return P
def katana4(t):
    """Nokogiri: dorso a denti di sega"""
    P=Pezzo('Nokogiri_%d'%t); A=[(0,-.20),(-.012,-.55),(.0,-.95),(.032,-1.30),(.075,-1.55)]
    def f(u,l,r):
        k=(u*13)%1; m=(u>.10)&(u<.86); r=np.where(m,r*(1+.95*(1-k)),r); return l,r
    P.add(lama(A,[.026,.027,.026,.024,0],[.020,.020,.019,.016,0],[.020,.020,.019,.016,.004],66,'mono',tacche=f),'acciaio')
    if t>=2: runa(P,[(-.006,-.30),(-.016,-.6),(-.004,-.95),(.026,-1.28)],.0042,.0105)
    P.add(tornio([(.026,-.235),(.034,-.225),(.030,-.185)],12,sx=.7,sz=1),T(t) if t else 'acciaio2')
    pts=[(math.sin(a)*q,math.cos(a)*q) for a,q in [(TAU*i/24,.098+.012*math.cos(6*TAU*i/24)) for i in range(24)]]; W,F=piastra(pts,.016,.005,'xy'); P.add((W[:,[0,2,1]]+V3(0,-.175,0),[f[::-1] for f in F]),T(t) if t else 'acciaio2')
    presa(P,-.160,.125,.030,'stoffa' if t!=1 else 'stoffa2',n=10,sch=.8)
    for i in range(6): y=-.135+i*.045; P.due(muovi(piastra([(0,.013),(.011,0),(0,-.013),(-.011,0)],.006,0),None,(.0245,y,0)),'bianco',ol=False)
    P.add(tornio([(.028,.115),(.033,.125),(.031,.155),(.018,.165)],12,sx=.82),T(t) if t else 'acciaio2')
    if t>=1:
        for q in (-1,1): P.add(tubo([(0,.15,.012*q),(.01,.21,.03*q),(0,.27,.02*q+.02)],[.010,.013,.004],6,8),'stoffa')
    if t>=3:
        for s in (-1,1): P.add(tubo([(0,-.18,s*.07),(0,-.24,s*.11),(0,-.31,s*.095)],[.016,.012,.002],7,7),'oro')
        P.due(sfera((.018,-.21,0),(.010,.014,.014),8,6),'gemma',ol=False)
    return P
def fascia_polso(P,t,y0=.035,y1=.185,r=.062,slot='cuoio'):
    P.add(tubo([(0,y0,0),(0,y1,0)],[r*.98,r*1.04],14,19,bugna=lambda q,a:1+.05*math.sin(q*5*TAU)),slot)
    for y in (y0,y1): P.add(tornio([(r*.95,y-.012),(r*1.14,y),(r*.95,y+.012)],16),T(t) if t else 'acciaio2')
def pugni4(t):
    """Lune gemelle: due falci di luna incrociate intorno al pugno"""
    P=Pezzo('LuneGemelle_%d'%t); fascia_polso(P,t)
    for s in (-1,1):
        a=np.linspace(-1.30,1.30,24); A=[(s*.035-s*.135*math.cos(q),-.035+.150*math.sin(q)*1.05) for q in a]
        if s<0: A=A
        A=A[::-1] if s>0 else A
        L=[0,.016,.022,.016,0]; W_=[0,.030,.040,.030,0]; P.add(lama(A,W_ if 1 else L,L,[.004,.016,.020,.016,.004],24,'mono',tacche=None),'acciaio')
    P.add(tubo([(0,-.035,-.085),(0,-.035,.085)],[.021],10,8),'cuoio'); P.add(scatola((0,-.095,0),(.030,.030,.13),.010),T(t) if t else 'acciaio2')
    for z in (-.045,-.015,.015,.045): P.add(tubo([(0,-.10,z),(0,-.135,z*1.05),(0,-.165 if t>=1 else -.15,z*1.1)],[.011,.009,.002],6,5),'acciaio' if t<3 else 'oro')
    if t>=2: P.due(muovi(gemma_((0,0,0),(.022,.026,.014),7),euler(0,PI/2),(.066,.11,0)),'gemma',ol=False)
    if t>=3:
        for s in (-1,1): P.add(tubo([(0,.17,s*.055),(0,.215,s*.10),(0,.275,s*.095)],[.018,.014,.002],7,7),'oro')
    return P
def arco_lati(P,pts,r,slot,n=26,flat=1.,**k):
    for s in (1,-1): P.add(tubo([(0,s*y,z) for z,y in pts],r,9,n,flat=flat,su=(1,0,0),**k),slot)
def corda(P,y,z): P.add(tubo([(0,-y,z),(0,y,z)],[.0042],5,2),'bianco',ol=False)
def arco4(t):
    """Arco a lame: i flettenti tagliano"""
    P=Pezzo('ArcoALame_%d'%t); L=[(.012,.04),(.0,.22),(-.10,.46),(-.26,.64),(-.43,.74)]
    arco_lati(P,L,[.030,.027,.022,.017,.010],'pelo' if t!=1 else 'capelli'); corda(P,.725,-.415)
    for s in (1,-1):
        A=[(.035,s*.14),(.045,s*.30),(-.035,s*.50),(-.20,s*.69),(-.36,s*.80)]; w=[0,.045,.055,.045,0]; b=[0,.022,.022,.018,0]
        P.add(lama(A if s<0 else A,w if s>0 else b,b if s>0 else w,[.006,.020,.022,.018,.004],22,'rombo',tacche=None),'acciaio')
        P.add(tubo([(0,s*.16,.02),(0,s*.20,.015)],[.032,.032],10,3),T(t)); P.add(tubo([(0,s*.73,-.42),(0,s*.77,-.455),(0,s*.785,-.50)],[.013,.012,.004],7,5),T(t) if t else 'osso')
        if t>=2: runa(P,[(.035,s*.22),(.02,s*.36),(-.07,s*.54),(-.22,s*.69)],.005,.012)
        if t>=3: P.add(tubo([(0,s*.13,.03),(0,s*.11,.10),(0,s*.17,.15)],[.018,.013,.002],7,7),'oro')
    presa(P,-.105,.105,.033,'cuoio',n=10,sch=.85); W,F=P.p[-1][:2]; P.p[-1]=(W+V3(0,0,.012),F,*P.p[-1][2:])
    if t>=2: P.due(sfera((.030,.135,.015),(.010,.018,.018),8,6),'gemma',ol=False)
    return P
def bracciale4(t):
    """bracciale del catalizzatore: fascia con tre sigilli"""
    P=Pezzo('BraccialeLanterna_%d'%t); r=.060; P.add(tubo([(0,.055,0),(0,.175,0)],[r,r*1.06],16,9,bugna=lambda q,a:1+.04*math.cos(a*8)),'cuoio' if t<2 else 'acciaio')
    for y in (.055,.115,.175): P.add(tornio([(r*.97,y-.010),(r*1.15,y),(r*.97,y+.010)],18),T(t) if t else 'acciaio2')
    for i in range(3): a=TAU*i/3; d=V3(math.sin(a),0,math.cos(a)); metti(P,_sig(t),base(d),d*r*1.05+V3(0,.115,0),.038)
    if t>=2:
        for i in range(4): a=TAU*(i+.5)/4; P.add(tubo([(math.sin(a)*r,.06,math.cos(a)*r),(math.sin(a)*r*1.35,-.02,math.cos(a)*r*1.35),(math.sin(a)*r*1.15,-.10,math.cos(a)*r*1.15)],[.012,.010,.002],6,8),'oro')
    if t>=3:
        for i in range(6): a=TAU*i/6; P.add(tubo([(math.sin(a)*r,.175,math.cos(a)*r),(math.sin(a)*r*1.5,.205,math.cos(a)*r*1.5),(math.sin(a)*r*1.6,.26,math.cos(a)*r*1.6)],[.010,.008,.002],6,6),'oro')
    return P
def _sig(t): P=Pezzo('s'); P.add(gemma_((0,0,0),(.55,.75,.35),6),'gemma' if t else 'acciaio2',ol=False); P.add(toro_((0,0,-.05),.72,.16),T(t) if t else 'acciaio2'); return P
def nucleo4(t):
    """Lanterna dell'anima: una fiamma chiusa in una gabbia"""
    P=Pezzo('Lanterna_%d'%t); n=4+(t>0)*2; R=.072; H=.082; fer='acciaio2' if t==0 else 'oro'
    for s in (-1,1): P.add(tornio([(0,0),(R*.95,0),(R*.95,.014),(R*.55,.026),(R*.35,.044),(.0,.05)],12,c=(0,0,0)) if 0 else muovi(tornio([(R*.2,0),(R*.95,.0),(R*.98,.012),(R*.55,.024),(R*.30,.044),(.0,.052)],14),None if s>0 else np.diag([1,-1,-1]),(0,s*H*.8,0)),fer)
    for i in range(n): a=TAU*i/n; P.add(tubo([(math.sin(a)*R*.82,-H*.8,math.cos(a)*R*.82),(math.sin(a)*R*1.12,0,math.cos(a)*R*1.12),(math.sin(a)*R*.82,H*.8,math.cos(a)*R*.82)],[.0075],6,8),fer)
    P.add(tubo([(0,-.058,0),(.006,-.02,0),(-.004,.02,.004),(.006,.062,0)],[.018,.040,.026,.002],10,12),'gemma',ol=False)
    P.add(toro_((0,H*.8+.065,0),.016,.005),fer)
    if t>=2:
        P.add(toro((0,0,0),R*1.42,.006,'y',28,6),'oro')
        for i in range(4): a=TAU*(i+.5)/4; P.add(prisma(V3(math.sin(a),0,math.cos(a))*R*1.42-V3(0,.022,0),(0,1,0),.044,.011,4),'gemma',ol=False)
    if t>=3:
        for s in (-1,1):
            for i in range(6): a=TAU*i/6; P.add(tubo([(math.sin(a)*R*.8,s*H*.85,math.cos(a)*R*.8),(math.sin(a)*R*1.15,s*(H+.02),math.cos(a)*R*1.15),(math.sin(a)*R*1.1,s*(H+.062),math.cos(a)*R*1.1)],[.009,.008,.002],6,6),'oro')
    return P

# ================================================================ ZANNADRAGO
GIU=euler(PI/2)           # +z (muso) verso -y (punta dell'arma), la fronte verso +z (dorso)
def testa_giu(P,y,s,z=0,tri=800,specchio=False):
    """testa di drago che sputa la lama: muso verso la punta"""
    metti(P,drago(tri=tri),GIU,(0,y,z),s)
def lama_drago(P,A,L,R,S,n=34,denti=7,crepe=True):
    def f(u,l,r): k=(u*denti)%1; m=(u>.08)&(u<.90); return np.where(m,l*(1+.34*(1-k)*(1-u*.4)),l),r
    P.add(lama(A,L,R,S,n*2,'mono',tacche=f),'acciaio')
    if crepe:
        C=cr(A,14); R_=random.Random(5); pts=[(c[0]+(.012 if i%2 else -.012)*(1-i/14),c[1]) for i,c in enumerate(C[1:12])]; sx=max(cr(S,14)[:,0])*.46
        runa(P,pts,.0085,sx)
        for i in (2,4,6,8): c=V3(*pts[i],0); runa(P,[(pts[i][0],pts[i][1]),(pts[i][0]-.030,pts[i][1]-.035)],.005,sx*.95)
def scaglie_presa(P,y0,y1,r): presa(P,y0,y1,r,'cuoio'); [P.due(muovi(stella((0,0,0),.016,.010,4,.010),euler(0,PI/2),(r*.80,lerp(y0,y1,(i+.5)/4),0)),'oro',ol=False) for i in range(4)]
def coda(P,y,r=.034):
    """pomo: artiglio che stringe una brace"""
    P.add(sfera((0,y+.035,0),r*.95,12,8),'gemma',ol=False); P.add(tornio([(r*.7,y-.025),(r*1.05,y-.01),(r*.7,y+.008)],12),'oro')
    for i in range(4): a=TAU*(i+.5)/4; d=V3(math.sin(a),0,math.cos(a)); P.add(tubo([V3(0,y-.005,0)+d*r*.75,V3(0,y+.035,0)+d*r*1.25,V3(0,y+.075,0)+d*r*.75,V3(0,y+.095,0)+d*r*.2],[.011,.010,.007,.002],6,8),'osso')
def asta_drago(P,y0,y1,r,pr=(-.24,.16)):
    P.add(tubo([(0,y0,0),(0,y1,0)],[r*.96],10,50,bugna=lambda q,a:1+.09*abs(math.sin(q*18*PI+a*.5))),'capelli'); presa(P,pr[0],pr[1],r*1.12,n=10,sch=1)
    for y in pr+(lerp(y0,pr[0],.35),lerp(y0,pr[0],.7)): collare(P,y,r*1.15,.04)
    for q in (.2,.5,.85): y=lerp(y0,pr[0],q); [P.add(tubo([(0,y,s*r*.8),(0,y+.02,s*(r+.035)),(0,y+.07,s*(r+.05))],[.014,.011,.002],6,6),'osso') for s in (-1,1)]
    coda(P,y1,r*1.0)
def spadaZ():
    P=Pezzo('Zannadrago_spada'); lama_drago(P,[(0,-.28),(-.005,-.60),(-.015,-1.0),(.005,-1.28),(.055,-1.48)],[.060,.066,.072,.060,0],[.045,.045,.042,.030,0],[.046,.042,.036,.026,.004]); testa_giu(P,-.17,.36); scaglie_presa(P,-.10,.13,.031); coda(P,.135); return P
def asciaZ():
    P=Pezzo('Zannadrago_ascia'); asta_drago(P,-1.42,.19,.038); c=-1.16
    metti(P,drago(tri=800),euler(0,PI),(0,c,-.02),.36)      # il drago morde la lama, verso il filo
    a=np.linspace(-1.05,1.05,24); A=[(-.03-.40*math.cos(q),c+.02+.40*math.sin(q)) for q in a][::-1]; lama_drago(P,A,[0,.07,.085,.07,0],[.0,.09,.17,.09,0],[.006,.034,.044,.034,.006],24,6,False); runa(P,[(-.33,c+.21),(-.36,c+.10),(-.345,c),(-.365,c-.10),(-.32,c-.22)],.009,.021)
    for i,(y,l) in enumerate(((c+.10,.15),(c-.02,.20),(c-.14,.15))): P.add(tubo([(0,y,.06),(0,y-.02,.06+l*.6),(0,y+.04,.06+l)],[.034,.026,.003],7,7),'osso')
    P.add(tubo([(0,-1.36,0),(0,-1.50,0),(0,-1.64,-.02)],[.034,.026,.003],7,6),'osso'); return P
def lanciaZ():
    P=Pezzo('Zannadrago_lancia'); asta_drago(P,-1.66,.40,.034,(-.30,.16)); lama_drago(P,[(0,-1.78),(0,-1.96),(0,-2.14),(.02,-2.32)],[.052,.074,.052,0],[.052,.066,.045,0],[.044,.038,.030,.004],20,5); testa_giu(P,-1.69,.34)
    for s in (-1,1): P.add(tubo([(s*.03,-1.66,0),(s*.13,-1.70,0),(s*.19,-1.80,0),(s*.18,-1.92,0)],[.022,.020,.014,.002],7,10),'osso')
    return P
def pugnaliZ():
    P=Pezzo('Zannadrago_pugnale'); lama_drago(P,[(0,-.17),(-.008,-.32),(.0,-.48),(.04,-.64)],[.040,.046,.034,0],[.034,.032,.024,0],[.032,.028,.022,.004],18,4); testa_giu(P,-.11,.19,tri=500); presa(P,-.07,.075,.025); coda(P,.075,.024); return P
def martelloZ():
    P=Pezzo('Zannadrago_martello'); asta_drago(P,-1.36,.19,.038); c=-1.20
    for s in (0,1): metti(P,drago(tri=700,fauci=.16),euler(0,PI*s),(0,c,.03*(1-2*s)),.40)
    P.add(sfera((0,c+.01,0),(.115,.13,.115),16,10),'acciaio2'); P.due(muovi(gemma_((0,0,0),(.055,.065,.035),8),euler(0,PI/2),(.108,c+.01,0)),'gemma',ol=False); P.due(toro((.104,c+.01,0),.066,.014,'x',18,6),'oro')
    P.add(tubo([(0,-1.32,0),(0,-1.44,0),(0,-1.60,0)],[.045,.034,.003],7,6),'osso'); return P
def falceZ():
    P=Pezzo('Zannadrago_falce'); asta_drago(P,-1.78,.36,.034,(-.26,.16)); lama_drago(P,[(-.10,-1.78),(-.36,-1.83),(-.68,-1.70),(-.92,-1.42),(-1.02,-1.08)],[.060,.085,.075,.05,0],[.060,.065,.05,.03,0],[.046,.042,.034,.024,.004],34,8)
    metti(P,drago(tri=800),euler(0,PI),(0,-1.755,.02),.30)
    for i in range(3): metti(P,ala(4,1.,strati=1,slot='stoffa',slot2='osso'),euler(PI-.75-.0*i),(0,-1.70,.03),.30) if i==0 else None
    P.add(tubo([(0,-1.80,0),(0,-1.94,0),(0,-2.08,.03)],[.034,.026,.003],7,6),'osso'); return P
def katanaZ():
    P=Pezzo('Zannadrago_katana'); lama_drago(P,[(0,-.28),(-.012,-.6),(.0,-.95),(.032,-1.30),(.085,-1.56)],[.030,.034,.032,.028,0],[.026,.024,.022,.017,0],[.030,.026,.023,.018,.004],34,9); testa_giu(P,-.195,.25,tri=650); presa(P,-.15,.125,.030,'stoffa',n=10,sch=.8)
    for i in range(6): y=-.125+i*.045; P.due(muovi(piastra([(0,.013),(.011,0),(0,-.013),(-.011,0)],.006,0),None,(.0245,y,0)),'oro',ol=False)
    coda(P,.130,.028); return P
def pugniZ():
    P=Pezzo('Zannadrago_pugno'); fascia_polso(P,3,slot='cuoio'); metti(P,drago(tri=650,fauci=.34),GIU,(0,-.005,-.004),.235)
    for s in (-1,1): P.add(tubo([(0,.12,s*.055),(0,.14,s*.11),(0,.21,s*.14)],[.018,.014,.002],7,7),'osso')
    for z in (-.042,-.014,.014,.042): P.add(tubo([(.028,-.12,z),(.034,-.22,z*1.1),(.018,-.33,z*1.2)],[.013,.011,.002],7,8,flat=.7),'acciaio')
    return P
def arcoZ():
    P=Pezzo('Zannadrago_arco'); L=[(.015,.05),(.05,.22),(-.03,.46),(-.22,.63),(-.40,.70),(-.47,.79)]; arco_lati(P,L,[.040,.038,.032,.024,.014,.004],'osso',30,bugna=lambda q,a:1+.11*max(0,math.sin(q*11*TAU))*(1-q)); corda(P,.70,-.405)
    for s in (1,-1):
        for i,q in enumerate((.28,.42,.56)): y=s*q; z=float(np.interp(q,[.05,.22,.46,.63],[.015,.05,-.03,-.22])); P.add(tubo([(0,y,z+.02),(0,y+s*.02,z+.08),(0,y+s*.07,z+.12)],[.022,.016,.002],7,6),'acciaio')
        P.add(tubo([(0,s*.10,.018),(0,s*.145,.03)],[.046,.048],12,3),'oro')
    metti(P,drago(tri=800,fauci=.3),None,(0,.045,.05),.27); presa(P,-.10,.085,.034,n=10,sch=.85); return P
def braccialeZ():
    P=Pezzo('Zannadrago_bracciale'); r=.062; P.add(tubo([(0,.05,0),(0,.185,0)],[r,r*1.08],16,17,bugna=lambda q,a:1+.07*abs(math.sin(q*4*PI+a*4))),'acciaio2')
    for y in (.05,.185): P.add(tornio([(r*.97,y-.012),(r*1.2,y),(r*.97,y+.012)],18),'oro')
    metti(P,drago(tri=520,fauci=.25),euler(PI/2,0,0),(0,.085,.072),.125)
    for i in range(5): a=TAU*(i+1)/6; d=V3(math.sin(a),0,math.cos(a)); P.add(tubo([d*r+V3(0,.06,0),d*r*1.45+V3(0,-.03,0),d*r*1.1+V3(0,-.13,0)],[.014,.011,.002],7,8),'osso')
    return P
def nucleoZ():
    """occhio del drago stretto da quattro artigli"""
    P=Pezzo('Zannadrago_nucleo'); P.add(sfera((0,0,0),.066,20,12),'gemma',ol=False); P.due(muovi(lama([(0,.052),(0,0),(0,-.052)],[0,.014,0],[0,.014,0],[.004,.010,.004],8,'rombo'),None,(.064,0,0)),'scuro',ol=False)
    for i in range(4):
        a=TAU*(i+.5)/4; d=V3(math.sin(a),0,math.cos(a))
        for s in (-1,1): P.add(tubo([V3(0,s*.125,0)+d*.012,V3(0,s*.095,0)+d*.060,V3(0,s*.045,0)+d*.088,V3(0,s*.010,0)+d*.072],[.016,.015,.011,.002],7,10),'osso' if s>0 else 'acciaio')
    for s in (-1,1): P.add(tornio([(.010,.11),(.030,.115),(.024,.14),(.0,.175)],10) if s>0 else muovi(tornio([(.010,.11),(.030,.115),(.024,.14),(.0,.175)],10),np.diag([1,-1,-1])),'oro')
    return P

# ================================================================ ECLISSI
def corona(P,c,s,asse='x',raggi=14,due=True):
    """disco nero con la corona di luce: il sole coperto. Faccia verso ±x (o z)"""
    Q=Pezzo('c'); Q.add(tornio([(0,.14),(.45,.12),(.62,.03),(.62,-.03),(.45,-.12),(0,-.14)],26,asse='z'),'scuro'); Q.add(toro((0,0,0),.70,.085,'z',30,7),'gemma',ol=False); Q.add(toro((0,0,0),.82,.055,'z',30,6),'oro')
    for i in range(raggi):
        a=TAU*i/raggi; l=1.32 if i%2==0 else 1.10; W,F=lama([(0,-.80),(0,-.95),(0,-l)],[.075,.06,0],[.075,.06,0],[.09,.07,.01],4,'rombo'); W=np.c_[W[:,2],-W[:,1],W[:,0]]@euler(0,0,-a).T; Q.add((W,F),'oro')
    metti(P,Q,euler(0,PI/2) if asse=='x' else (euler(PI/2) if asse=='y' else None),c,s)
def lama_eclissi(P,A,w,S,n=34,apri=.40,frammenti=True):
    """lama spaccata in due: metà bianca (filo) e metà nera (dorso), in mezzo la luce"""
    A_=cr(A,40); T_=np.gradient(A_,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; N=np.c_[-T_[:,1],T_[:,0]]; W=cr(w,40)[:,0]; u=np.linspace(0,1,40); g=W*apri*np.clip(np.sin(np.clip(u*1.12,0,1)*PI),0,1)*.55
    c1=A_-N*(g+W*.5)[:,None]*1.0; c2=A_+N*(g+W*.32)[:,None]
    P.add(lama(c1[::3].tolist()+[A_[-1].tolist()],(W[::3]*.5).tolist()+[0],(W[::3]*.46).tolist()+[0],S,n,'mono'),'acciaio')
    P.add(lama(c2[:34:3].tolist(),(W[:34:3]*.32).tolist()[:-1]+[0],(W[:34:3]*.34).tolist()[:-1]+[0],[q*.9 for q in S],n,'mono'),'scuro')
    k=[3,8,13,18,23,28]; P.add(tubo([(0,A_[i][1],A_[i][0]) for i in k],[.003,.012,.012,.010,.003],6,16,flat=.6,su=(1,0,0)),'gemma',ol=False)
    if frammenti:
        for i,o in ((12,1.75),(19,1.95),(26,1.85)): c=A_[i]+N[i]*(W[i]*o); P.add(muovi(stella((0,0,0),.030,.012,4,.014,piano='yz'),None,(0,c[1],c[0])),'oro' if i%2 else 'gemma',ol=False)
def asta_eclissi(P,y0,y1,r,pr=(-.24,.16)):
    P.add(tubo([(0,y0,0),(0,y1,0)],[r*.95],10,14),'scuro'); presa(P,pr[0],pr[1],r*1.1,'stoffa2',n=10,sch=1)
    for s in (0,PI): P.add(tubo([(math.sin(s+q*TAU*3)*r*1.0,lerp(y0+.05,pr[0]-.05,q),math.cos(s+q*TAU*3)*r*1.0) for q in np.linspace(0,1,36)],[.008],5,60),'oro',ol=False)
    for y in pr: collare(P,y,r*1.2,.04)
    P.add(muovi(luna(.5,.42,.2,.22),euler(0,0,PI/2)@np.eye(3),(0,y1+.045,0),.10),'oro'); P.add(sfera((0,y1+.05,0),.024,10,7),'gemma',ol=False); collare(P,y1,r*1.15,.04)
def spadaE():
    P=Pezzo('Eclissi_spada'); lama_eclissi(P,[(0,-.20),(0,-.6),(0,-1.1),(0,-1.50)],[.070,.078,.068,0],[.038,.034,.030,.004]); corona(P,(0,-.135,0),.128)
    for s in (-1,1): P.add(tubo([(0,-.12,s*.09),(0,-.125,s*.17),(0,-.19,s*.235),(0,-.27,s*.225)],[.018,.018,.013,.002],8,12),'acciaio' if s<0 else 'scuro')
    presa(P,-.055,.125,.030,'stoffa2'); P.add(muovi(luna(.5,.40,.22,.20),euler(0,PI/2)@euler(0,0,PI/2),(0,.165,0),.085),'oro'); P.add(sfera((0,.165,0),.019,10,7),'gemma',ol=False); collare(P,.125,.032,.03); return P
def asciaE():
    P=Pezzo('Eclissi_ascia'); asta_eclissi(P,-1.40,.19,.038); c=-1.14
    for s,sl in ((-1,'acciaio'),(1,'scuro')):
        a=np.linspace(-1.2,1.2,26); R=.37 if s<0 else .30; A=[(s*(.05+R*math.cos(q)),c+R*1.12*math.sin(q)) for q in a]; A=A[::-1] if s<0 else A
        P.add(lama(A,[0,.04,.052,.04,0],[0,.075,.115,.075,0],[.006,.032,.040,.032,.006],28,'mono'),sl) if s<0 else P.add(lama(A,[0,.04,.052,.04,0],[0,.065,.10,.065,0],[.006,.030,.036,.030,.006],28,'mono'),sl)
        for q in (-.55,0,.55): P.add(tubo([(0,c+q*.10,s*.06),(0,c+q*R*.9,s*(.02+R*.80))],[.018,.012],7,4),'oro')
    corona(P,(0,c,0),.150); P.add(tubo([(0,-1.30,0),(0,-1.46,0),(0,-1.62,0)],[.030,.024,.003],4,6),'oro'); return P
def lanciaE():
    P=Pezzo('Eclissi_lancia'); asta_eclissi(P,-1.70,.40,.034,(-.30,.16)); lama_eclissi(P,[(0,-1.82),(0,-1.98),(0,-2.14),(0,-2.36)],[.050,.078,.056,0],[.036,.034,.028,.004],22,.55,False); corona(P,(0,-1.76,0),.125)
    for s in (-1,1): P.add(tubo([(0,-1.72,s*.09),(0,-1.76,s*.17),(0,-1.88,s*.205),(0,-1.98,s*.17)],[.018,.018,.013,.002],8,12),'acciaio' if s<0 else 'scuro')
    return P
def pugnaliE():
    P=Pezzo('Eclissi_pugnale'); lama_eclissi(P,[(0,-.16),(0,-.32),(0,-.48),(0,-.66)],[.038,.046,.034,0],[.028,.026,.020,.004],20,.5,False); corona(P,(0,-.105,0),.070,raggi=10); presa(P,-.05,.075,.024,'stoffa2'); P.add(sfera((0,.10,0),.020,10,7),'gemma',ol=False); P.add(toro((0,.10,0),.028,.008,'x',16,6),'oro'); return P
def martelloE():
    P=Pezzo('Eclissi_martello'); asta_eclissi(P,-1.34,.19,.038); c=-1.20; P.add(sfera((0,c,0),(.15,.175,.175),24,14),'scuro')
    for s,sl in ((-1,'acciaio'),(1,'scuro')): P.add(tornio([(.10,.10),(.135,.15),(.12,.20),(.15,.24),(.165,.27),(.160,.335),(.125,.355)],8,c=(0,0,0),asse='z') if s>0 else specz(tornio([(.10,.10),(.135,.15),(.12,.20),(.15,.24),(.165,.27),(.160,.335),(.125,.355)],8,asse='z')),sl); W,F=P.p[-1][:2]; P.p[-1]=(W+V3(0,c,0),F,*P.p[-1][2:]); P.add(muovi(tornio([(.150,-.012),(.178,0),(.150,.012)],8,asse='z'),None,(0,c,s*.30)),'oro'); P.add(sfera((0,c,s*.35),(.075,.075,.02),16,6),'gemma',ol=False)
    corona(P,(.115,c,0),.125); corona(P,(-.115,c,0),.125); P.add(tubo([(0,-1.36,0),(0,-1.46,0),(0,-1.60,0)],[.032,.024,.003],4,6),'oro'); return P
def falceE():
    P=Pezzo('Eclissi_falce'); asta_eclissi(P,-1.76,.36,.034,(-.26,.16)); lama_eclissi(P,[(-.10,-1.80),(-.40,-1.84),(-.72,-1.68),(-.94,-1.38),(-1.02,-1.02)],[.060,.078,.066,.045,0],[.038,.036,.030,.022,.004],36,.5); corona(P,(0,-1.76,0),.135)
    P.add(tubo([(0,-1.78,.12),(0,-1.84,.22),(0,-1.80,.34),(0,-1.70,.40)],[.030,.026,.018,.002],8,12,flat=.5,su=(1,0,0)),'scuro'); return P
def katanaE():
    P=Pezzo('Eclissi_katana'); lama_eclissi(P,[(0,-.24),(-.010,-.6),(.004,-1.0),(.036,-1.32),(.085,-1.58)],[.034,.036,.034,.028,0],[.024,.023,.021,.017,.004],36,.34); corona(P,(0,-.178,0),.088,'y',12)
    presa(P,-.155,.125,.030,'stoffa2',n=10,sch=.8)
    for i in range(6): y=-.130+i*.045; P.due(muovi(piastra([(0,.013),(.011,0),(0,-.013),(-.011,0)],.006,0),None,(.0245,y,0)),'oro',ol=False)
    P.add(muovi(luna(.5,.40,.22,.20),euler(0,PI/2)@euler(0,0,PI/2),(0,.165,0),.075),'oro'); return P
def pugniE():
    P=Pezzo('Eclissi_pugno'); fascia_polso(P,3,slot='stoffa2'); corona(P,(.062,-.01,0),.072,raggi=12); P.add(scatola((0,-.085,0),(.052,.032,.135),.012),'oro')
    for i,z in enumerate((-.056,-.019,.019,.056)): P.add(lama([(z,-.09),(z*1.15,-.20),(z*1.1,-.31)],[.017,.018,0],[.017,.015,0],[.018,.016,.003],10,'rombo'),'acciaio' if i%2==0 else 'scuro'); 
    P.add(tubo([(0,-.112,-.06),(0,-.118,0),(0,-.112,.06)],[.008],6,6),'gemma',ol=False); return P
def arcoE():
    P=Pezzo('Eclissi_arco')
    for s,sl in ((1,'acciaio'),(-1,'scuro')):
        A=[(.02,s*.05),(.055,s*.24),(-.02,s*.48),(-.20,s*.68),(-.42,s*.80)]; a=[.030,.044,.040,.028,0]; b=[.026,.030,.026,.018,0]; P.add(lama(A,a if s>0 else b,b if s>0 else a,[.040,.034,.028,.022,.004],28,'mono'),sl)
        runa(P,[(.035,s*.14),(.045,s*.28),(-.02,s*.46),(-.17,s*.64)],.006,.019); P.add(tubo([(0,s*.72,-.30),(0,s*.70,-.385),(0,s*.73,-.43)],[.014,.013,.004],7,6),'oro')
        P.add(muovi(luna(.5,.41,.2,.16),euler(0,PI/2)@euler(0,0,-PI/2*s+.4),(0,s*.36,.10),.12),'oro')
    corda(P,.71,-.385); corona(P,(0,0,.03),.090); presa(P,-.16,-.075,.028,'stoffa2',n=10) if 0 else None; presa(P,-.075,.075,.030,'stoffa2',n=10); return P
def braccialeE():
    P=Pezzo('Eclissi_bracciale'); r=.061; P.add(tubo([(0,.05,0),(0,.185,0)],[r,r*1.05],18,9),'scuro')
    for y in (.05,.1175,.185): P.add(tornio([(r*.97,y-.010),(r*1.17,y),(r*.97,y+.010)],20),'oro')
    for i in range(4): a=TAU*i/4; d=V3(math.sin(a),0,math.cos(a)); Q=Pezzo('q'); corona(Q,(0,0,0),1,'z',8); metti(P,Q,base(d),d*r*1.05+V3(0,.1175,0),.034)
    for i in range(6): a=TAU*(i+.5)/6; d=V3(math.sin(a),0,math.cos(a)); P.add(tubo([d*r+V3(0,.06,0),d*r*1.4+V3(0,-.02,0),d*r*1.2+V3(0,-.11,0)],[.011,.009,.002],6,8),'oro' if i%2 else 'acciaio')
    return P
def nucleoE():
    """l'eclissi vera e propria: sfera nera, anelli inclinati e pianeti"""
    P=Pezzo('Eclissi_nucleo'); P.add(sfera((0,0,0),.056,22,13),'scuro'); P.add(toro((0,0,0),.066,.006,'x',32,6),'gemma',ol=False); P.add(toro((0,0,0),.066,.006,'z',32,6),'gemma',ol=False)
    for R,q in ((.092,(.5,0,.35)),(.112,(-.45,0,-.5))): P.add(muovi(toro((0,0,0),R,.0055,'y',34,6),euler(*q)),'oro'); a=1.1; P.add(sfera(euler(*q)@V3(math.sin(a)*R,0,math.cos(a)*R),.014,10,7),'acciaio'); P.add(sfera(euler(*q)@V3(math.sin(a+PI)*R,0,math.cos(a+PI)*R),.010,9,6),'gemma',ol=False)
    for s in (-1,1): P.add(muovi(prisma(V3(0,0,0),(0,1,0),.065,.012,4),np.diag([1,s,1]) if s>0 else np.diag([1,-1,-1]),(0,s*.075,0)),'oro')
    return P
TIPI=['spada','ascia','lancia','pugnali','martello','falce','katana','pugni','arco']
N4={'spada':spada4,'ascia':ascia4,'lancia':lancia4,'pugnali':pugnali4,'martello':martello4,'falce':falce4,'katana':katana4,'pugni':pugni4,'arco':arco4,'bastone':bracciale4,'nucleo':nucleo4}
NZ={'spada':spadaZ,'ascia':asciaZ,'lancia':lanciaZ,'pugnali':pugnaliZ,'martello':martelloZ,'falce':falceZ,'katana':katanaZ,'pugni':pugniZ,'arco':arcoZ,'bastone':braccialeZ,'nucleo':nucleoZ}
NE={'spada':spadaE,'ascia':asciaE,'lancia':lanciaE,'pugnali':pugnaliE,'martello':martelloE,'falce':falceE,'katana':katanaE,'pugni':pugniE,'arco':arcoE,'bastone':braccialeE,'nucleo':nucleoE}
