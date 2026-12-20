"""Torre di Ferro, gli altri 32 completi (5 per rarità con i tre di equip_ferro.py): stessi attrezzi, stessi punti d'appoggio.
python3 equip_ferro2.py <cartella> [temi…]"""
from equip_ferro import *
import equip_ferro as E1
# ================================================================ ornamenti (guardano +z, misura 1 circa)
def O_(f):
    c={}
    def g(*a):
        if a not in c: P=Pezzo('o'); f(P,*a); c[a]=P
        return c[a]
    return g
@O_
def ruota(P,s='oro',n=12,foro=.55,perno='acciaio2'): P.add(ingranaggio(1.,n,.24,foro),s); P.add(sfera((0,0,.02),(.26,.26,.20),10,6),perno); [P.add(muovi(scatola((0,foro*.5,0),(.14,foro,.13),.02,1),euler(0,0,TAU*k/3)),s,ol=False) for k in range(3)]
@O_
def ruota2(P): P.copia(ruota('oro',12,.55,'acciaio2')); P.copia(ruota('acciaio',9,.50,'oro'),lambda p:muovi(p,None,(1.25,.95,-.06),.62))
@O_
def bobina(P,s='oro'): P.add(tubo([(0,-1,0),(0,1,0)],[.42],10,2),'acciaio2'); [P.add(toro((0,-.72+k*.24,0),.52,.13,'y',16,5),s,ol=False) for k in range(7)]; [P.add(tornio([(.66,q-.08),(.72,q),(.66,q+.08)],16),'acciaio2') for q in (-.98,.98)]
@O_
def isolatore(P,n=3): P.add(tubo([(0,-.2,0),(0,n*.5+.2,0)],[.16],8,2),'acciaio2'); [P.add(tornio([(.18,k*.5-.02),(.52,k*.5+.02),(.56,k*.5+.12),(.30,k*.5+.30),(.20,k*.5+.40)],16),'bianco') for k in range(n)]; P.add(sfera((0,n*.5+.26,0),.22,10,7),'oro')
@O_
def saetta(P,s='gemma'): P.add(piastra([(.12,1.),(-.46,.02),(-.06,.06),(-.26,-1.),(.46,.22),(.06,.18),(.52,1.)],.22,.05,'xy'),s)
@O_
def volantino(P,s='stoffa'): P.add(toro((0,0,.2),.85,.15,'z',22,7),s); [P.add(tubo([(0,0,.12),(math.sin(a)*.82,math.cos(a)*.82,.2)],[.09],6,2),s) for a in np.linspace(0,TAU,5,endpoint=False)]; P.add(tubo([(0,0,-.3),(0,0,.28)],[.20],9,2),'oro')
@O_
def faro(P): P.add(tornio([(.55,-.75),(.92,-.45),(1.,.1),(1.16,.16),(1.16,.40),(.94,.44),(.90,.22)],20,asse='z'),'oro'); P.add(tornio([(.90,.24),(.55,.42),(.004,.50)],16,asse='z',tappi=False),'gemma',ol=False)
@O_
def trivella(P,s='acciaio'):
    """punta verso +y"""
    P.add(tubo([(0,-.1,0),(0,.5,0),(0,1.25,0)],[.46,.34,.01],12,10),'acciaio2'); P.add(tubo([(math.sin(q*TAU*3.2)*lerp(.46,.06,q),q*1.2,math.cos(q*TAU*3.2)*lerp(.46,.06,q)) for q in np.linspace(0,1,46)],[.12,.10,.03],5,46),s); P.add(tornio([(.50,-.30),(.60,-.25),(.60,-.06),(.48,0)],16),'oro')
@O_
def fiala(P,s='gemma'): P.add(tornio([(.02,-.75),(.50,-.62),(.56,-.2),(.40,.15),(.18,.35),(.18,.62),(.26,.66),(.24,.74)],14),s); P.add(tubo([(0,.70,0),(0,.95,0)],[.18,.15],8,2),'cuoio'); P.add(toro((0,.36,0),.20,.06,'y',12,5),'oro',ol=False)
@O_
def cannone(P,l=1.5): P.add(tornio([(.02,-.55),(.42,-.45),(.48,-.1),(.40,.0),(.36,l*.8),(.46,l*.86),(.46,l),(.28,l),(.26,l*.7)],16,asse='z',tappi=False),'acciaio2'); [P.add(toro((0,0,z),r,.07,'z',18,5),'oro') for z,r in ((-.08,.48),(l*.45,.40))]; P.add(sfera((0,0,l*.72),(.25,.25,.05),10,5),'gemma',ol=False)
@O_
def maschera_p(P): 
    """viso di porcellana da burattino"""
    P.add(piastra([(-.62,.55),(-.40,.95),(0,1.05),(.40,.95),(.62,.55),(.56,-.2),(.32,-.78),(0,-1.0),(-.32,-.78),(-.56,-.2)],.30,.08,'xy',bomb=.34),'bianco')
    for s in (-1,1): P.add(sfera((s*.25,.28,.40),(.15,.10,.06),10,6),'scuro',ol=False); P.add(sfera((s*.40,-.12,.33),(.13,.11,.05),9,6),'gemma',ol=False); P.add(tubo([(s*.10,.50,.42),(s*.28,.60,.38),(s*.44,.50,.30)],[.035],5,8),'scuro',ol=False); P.add(tubo([(s*.16,-.50,.34),(s*.15,-.88,.16)],[.022],5,4),'scuro',ol=False)
    P.add(sfera((0,-.42,.40),(.15,.07,.06),9,6),'stoffa',ol=False); P.add(sfera((0,.02,.46),(.07,.13,.08),8,6),'bianco')
@O_
def nuvola(P,s='lana'): [P.add(sfera(c,r,12,8),s) for c,r in (((0,0,0),.52),((.55,-.12,.05),.40),((-.55,-.10,.05),.42),((.25,.36,-.05),.38),((-.28,.34,-.05),.36),((.95,-.25,0),.24),((-.95,-.22,0),.25))]
@O_
def goccia(P,s='gemma'): P.add(tubo([(0,.9,0),(0,.25,0),(0,-.35,0),(0,-.72,0)],[.10,.22,.44,.12],10,10),s)
@O_
def ancora(P,s='oro'): P.add(toro((0,.82,0),.20,.08,'z',14,6),s); P.add(tubo([(0,.62,0),(0,-.85,0)],[.11],8,2),s); P.add(scatola((0,.36,0),(.82,.17,.17),.04,1),s); P.add(tubo([(math.sin(a)*.72,-.22-math.cos(a)*.62,0) for a in np.linspace(-1.35,1.35,13)],[.05,.12,.14,.12,.05],7,13),s); [P.add(piastra([(q*.50,.02),(q*.92,.02),(q*.84,.38)][::int(q)],.16,.03,'xy'),s) for q in (-1,1)]
@O_
def diamante(P): P.add(gemma_((0,0,.14),(.92,.92,.70),8),'gemma',ol=False); [P.add(muovi(tubo([(0,.80,.10),(0,1.04,.36)],[.10,.07],6,2),euler(0,0,TAU*k/4+PI/4)),'oro') for k in range(4)]; P.add(toro((0,0,-.05),1.0,.15,'z',20,6),'oro')
@O_
def griglia_f(P): P.add(piastra([(-.9,.62),(.9,.62),(.9,-.62),(-.9,-.62)],.16,.05,'xy'),'acciaio2'); P.add(scatola((0,0,.06),(1.5,.94,.10),.02,1),'gemma',ol=False); [P.add(tubo([(x,.58,.16),(x,-.58,.16)],[.075],6,2),'acciaio2') for x in np.linspace(-.6,.6,5)]
@O_
def chiave_m(P,s='oro'): P.add(tubo([(0,0,-.5),(0,0,.45)],[.16],9,2),s); [P.add(toro((q*.46,0,.62),.36,.13,'z',16,6),s) for q in (-1,1)]
@O_
def cristallo(P,s='gemma',b='oro'): P.add(gemma_((0,0,.10),(.80,1.15,.60),6),s,ol=False); P.add(muovi(toro((0,0,-.04),.86,.12,'z',6,6),s=(1,1.38,1)),b)
@O_
def serpe(P): 
    P.add(tubo([(0,-.9,0),(.30,-.35,.15),(-.22,.2,.22),(.12,.75,.15),(0,1.05,.42)],[.10,.22,.22,.18,.20],9,22,bugna=lambda u,a:1+.07*math.sin(u*60)),'acciaio'); P.add(sfera((0,1.02,.55),(.24,.17,.32),11,7),'acciaio'); [P.add(sfera((s*.15,1.12,.66),.07,8,5),'gemma',ol=False) for s in (-1,1)]; [P.add(tubo([(s*.12,.92,.78),(s*.12,.72,.82)],[.04,.002],5,3),'osso',ol=False) for s in (-1,1)]
def giro(n,da=0.,arco=TAU): return [da+arco*i/n for i in range(n)]
def stira(f,s): return [tuple(q*s for q in p) for p in f]
# ---- copricapi
def tesa(P,r=1.5,slot='cuoio',y=1.822,giu=.02,su=0.,bordo=None,dav=0.):
    """falda intorno alla testa; su: quanto si alza ai lati; dav: quanto sporge davanti"""
    R=[]; f=lambda a,q:(1+(q-1)*(1+dav*max(0,math.cos(a))))
    for q,dy in ((1.0,.006),(lerp(1,r,.5),-giu*.3),(r,-giu),(r*1.01,-giu-.006),(r,-giu-.011),(lerp(1,r,.5),-giu*.3-.011),(.97,-.010)): R.append([(math.sin(a)*TR[0]*f(a,q),y+dy+su*max(0,q-1)*(math.sin(a)**2),TC[2]+math.cos(a)*TR[2]*f(a,q)) for a in np.linspace(0,TAU,40,endpoint=False)])
    W,F=griglia(np.array(R),True); P.add((W,[q[::-1] for q in F]),slot,osso=3)
    if bordo: P.add(tubo(np.array(R[3]),[.0065],6,chiuso=True,k=40),bordo,osso=3)
def tuba(P,h=.17,r0=.128,r1=.134,slot='stoffa2',y=1.835,nastro='stoffa',ncol=30,alto=None):
    """cilindro"""
    P.add(tornio([(r0,0),(r0*.99,h*.3),(r0*.985,h*.65),(r1,h*.96),(r1*.98,h),(r1*.5,h+.004),(.003,h+.004)],ncol,c=(0,y,TC[2]),sz=1.10),slot,osso=3)
    if nastro: P.add(tornio([(r0*1.005,.004),(r0*1.035,.010),(r0*1.03,.046),(r0*1.0,.052)],ncol,c=(0,y,TC[2]),sz=1.10,tappi=False),nastro,osso=3)
def visiera(P,slot='cuoio2',y=1.838,z=.185,w=.100,l=.062,inc=.34): P.add(muovi(sfera((0,0,0),(w,.011,l),16,7),euler(inc),(0,y,z)),slot,osso=3)
def M_(P,M,Q,a=0,y=0,s=.03,o=.014,R=None): metti(P,Q,base(M.n(a))@(R if R is not None else np.eye(3)),M.p(a,y,o),s*M.k,M.osso)
def due_lati(P,M,Q,a,y,s,o=.02,R=None):
    f=lambda p:muovi(p,base(M.n(a))@(R if R is not None else np.eye(3)),M.p(a,y,o),s*M.k); P.copia(Q,f,M.osso); P.copia(Q,lambda p:specchia(f(p)),M.osso)
def cima(P,M,Q,s,y=.0,z=0.,R=None): metti(P,Q,R,(0,1.972+y,TC[2]+z) if M.e else (0,.055+y*.6,-.02+z),s*M.k,M.osso)
def cinghia(P,slot='cuoio2'): [P.add(tubo([(s*.132,1.80,-.02),(s*.119,1.72,.01),(s*.075,1.655,.04),(0,1.638,.055)],[.0075],6,10,flat=.6),slot,osso=3) for s in (-1,1)]
# ---- busto e spalle
def bottoni(P,a,ys,r=.010,slot='oro'): [P.add(sfera(sulb(a,y,.016),(r,r,r*.8),9,6),slot,osso=osso_busto) for y in ys]
def bretelle_(P,slot='cuoio2',r=.013,x=.42): [(striscia(P,[(s*x,1.12),(s*x,1.42),(s*.62,1.50),(s*1.15,1.552)],r,slot,.012),striscia(P,[(s*1.15,1.552),(s*2.2,1.48),(s*2.72,1.25),(s*2.8,1.10)],r,slot,.012)) for s in (-1,1)]
def tracolla(P,slot='cuoio2',r=.016,o=.014): striscia(P,[(1.0,1.54),(.45,1.43),(0,1.33),(-.5,1.22),(-1.1,1.12)],r,slot,o); striscia(P,[(1.0+PI*.35,1.545),(2.7,1.42),(PI,1.32),(3.9,1.22),(TAU-1.1,1.12)],r,slot,o)
def spalline(P,slot='oro',frange='oro',r=.112,n=22): spalla(P,tornio([(.004,.104),(r*.55,.098),(r,.062),(r*1.06,.040),(r*.98,.030)],22),slot); [spalla(P,tubo([(math.sin(a)*r*1.02,.040,math.cos(a)*r*1.02),(math.sin(a)*r*1.14,-.02,math.cos(a)*r*1.14)],[.010,.009],6,3),frange) for a in giro(n)]
def in_spalla(P,Q,s,dy=0,R=None,dx=0,dz=0): spalla_q(P,Q,R,APICE+V3(dx,dy,dz),s)
def manica_l(P,slot,bordo=None,r=.116,y=-.115): spalla(P,tornio([(r*.90,y),(r,y+.012),(r*1.06,y+.06),(r*1.02,-.01),(r*.84,.050),(r*.50,.088),(.005,.100)],22),slot); spalla(P,toro((0,y+.006,0),r*1.01,.011,'y',22,6),bordo) if bordo else None
def anelli(P,ys,slot='oro',r=.0075,o=.014): [P.add(tubo([sulb(a,y,o) for a in np.linspace(0,TAU,44,endpoint=False)],[r],6,44,chiuso=True),slot,osso=osso_busto) for y in ys]
def rivetti(P,ys,n=14,slot='oro',r=.0085,o=.016): [P.add(sfera(sulb(a,y,o),r,7,5),slot,ol=False,osso=osso_busto) for y in ys for a in giro(n)]
# ---- guanti
def polso(P,ys,slot='oro',r=.0065): [g2(P,toro((0,y,0),lerp(.085,.061,(-.015-y)/.24)+.005,r,'y',20,5),slot) for y in ys]
def paramano(P,slot,bordo='oro',y0=-.10,r=.100): g2(P,tornio([(.074,y0),(.082,y0+.004),(r,y0+.075),(r+.006,y0+.088),(r-.008,y0+.088)],22,tappi=False),slot); g2(P,toro((0,y0+.088,0),r+.001,.0065,'y',22,5),bordo) if bordo else None
ME={'stoffa':'cuoio'}
L_=lambda t:T_[t]
T_={}
def tema(n): 
    def d(c): T_[n]=c; return c
    return d
# ================================================================ COMUNI
@tema('carbonaio')
class _:
    def e(P,M):
        if M.e: calotta(P,'cappuccio','stoffa','cuoio',lambda a,u,y:.011+.006*math.sin(a*6+u*5)*u+.018*sm(abs(a),2.1,3.1)*math.sin(u*PI),rb=.007); P.add(tubo([TC+V3(0,.12,-.11),TC+V3(.02,.12,-.20),TC+V3(.05,.02,-.25)],[.062,.044,.010],9,8),'stoffa',osso=3); [P.add(muovi(scatola((0,0,0),(.046,.036,.006),.002,1),base(sul(a,y)[1]),sul(a,y,.017)[0]),'cuoio2',osso=3) for a,y in ((1.2,1.90),(-1.7,1.84),(2.5,1.88))]
        else: cerchio(P,'stoffa','cuoio',.022); P.add(tubo([M.p(PI,0),M.p(PI-.2,-.04,.05),M.p(PI-.25,-.11,.05)],[.020,.024,.004],7,7,flat=.5),'stoffa')
        P.add(tubo([M.p(q,.0 if M.e else 0,.014) for q in np.linspace(0,TAU,40,endpoint=False)],[.008*M.k],6,40,chiuso=True,bugna=lambda u,a:1+.25*math.sin(u*150+a)),'lana',osso=M.osso); R=random.Random(2); [P.add(rumore(sfera(M.p(a,.012,.016),.015*M.k,7,5),.005,60,i),'scuro',osso=M.osso) for i,a in enumerate((.35,.62,-.5))]
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.008+.005*math.sin(a*5+y*22),bordo='cuoio',scollo=1.46); bretelle_(P,'lana',.010,.50); cintura(P,'lana','cuoio')
        Q=Pezzo('s'); Q.add(rumore(sfera((0,0,0),(.9,1.05,.55),14,10),.06,3),'cuoio2'); Q.add(tubo([(-.5,.86,.1),(0,.95,.28),(.5,.86,.1)],[.10],6,8),'lana'); [Q.add(rumore(sfera((x,.95,.0),.26,7,5),.08,9,i),'scuro') for i,x in enumerate((-.32,.05,.38))]; emblema(P,Q,.080,1.22,.028,a=-.55)
        emblema(P,Q1(scatola((0,0,0),(1.2,1,.12),.04,1),'cuoio'),.052,1.40,.016,a=.55); manica_l(P,'stoffa','lana')
        for s in (-1,1): pass
        spalla_q(P,Q1(rumore(sfera((0,0,0),(1.1,.55,1.2),12,8),.10,3),'cuoio2'),euler(0,0,-.5),APICE+V3(-.01,-.004,0),.080)
    def g(P): mano(P,0,{'acciaio':'cuoio2','acciaio2':'cuoio2','oro':'cuoio2','cuoio':'cuoio'}); manica(P,'stoffa',None,bugna=lambda a,u:.006*math.sin(u*9*TAU+a),k=28); [g2(P,tubo([(math.sin(q*TAU*2.5)*lerp(.068,.082,q),lerp(-.235,-.13,q),math.cos(q*TAU*2.5)*lerp(.068,.082,q)) for q in np.linspace(0,1,26)],[.0065],5,34),'lana',ol=False)]; lungo(P,Q1(scatola((0,0,0),(1.3,1,.12),.04,1),'cuoio2'),-.075,.028,.008)
@tema('fattorino')
class _:
    def e(P,M):
        if M.e: P.add(tornio([(.132,0),(.137,.012),(.140,.085),(.132,.100),(.004,.104)],34,c=(0,1.850,TC[2]),sz=1.10),'stoffa',osso=3); calotta(P,'corto','stoffa',None,lambda a,u,y:.002); P.add(tornio([(.139,.010),(.1455,.016),(.1455,.036),(.139,.042)],34,c=(0,1.850,TC[2]),sz=1.10,tappi=False),'oro',osso=3); P.add(sfera((0,1.958,TC[2]),(.014,.010,.014),9,6),'oro',osso=3); cinghia(P,'cuoio2')
        else: cerchio(P,'stoffa','oro',.022)
        M_(P,M,Q1(piastra([(-.7,.6),(0,.95),(.7,.6),(.55,-.4),(0,-.9),(-.55,-.4)],.16,.05,'xy'),'oro'),0,.040 if M.e else .006,.034,.022); M_(P,M,Q1(stella((0,0,0),.5,.22,5,.12),'lana'),0,.040 if M.e else .006,.034,.029)
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.006+.012*max(0,1-abs(a)/1.0)*math.sin(u*PI),bordo='oro',scollo=1.53); colletto(P,'stoffa','oro',.050,.098,.008,.25); cintura(P,'cuoio2','oro')
        for s in (-1,1): bottoni(P,s*.30,(1.44,1.375,1.31,1.245,1.18),.0115); striscia(P,[(s*.30,1.44),(0,1.425)],.0045,'oro',.018,k=6); striscia(P,[(s*.30,1.375),(0,1.36)],.0045,'oro',.020,k=6); striscia(P,[(s*.30,1.31),(0,1.295)],.0045,'oro',.020,k=6); striscia(P,[(s*.30,1.245),(0,1.23)],.0045,'oro',.018,k=6)
        manica_l(P,'stoffa','oro'); spalline(P,'oro','oro',.088,18); tracolla(P,'cuoio',.013,.022)
        Q=Pezzo('b'); Q.add(scatola((0,0,0),(1.5,1.1,.5),.1),'cuoio'); Q.add(piastra([(-.78,.6),(.78,.6),(.6,-.1),(-.6,-.1)],.12,.04,'xy'),'cuoio2'); Q.p[-1]=(Q.p[-1][0]+V3(0,0,.28),*Q.p[-1][1:]); Q.add(sfera((0,-.05,.38),.11,8,6),'oro'); emblema(P,Q,.062,1.135,.040,a=-.95)
    def g(P): mano(P,0,{'acciaio':'bianco','acciaio2':'lana','oro':'bianco','cuoio':'bianco','cuoio2':'lana'}); manica(P,'stoffa','oro',bugna=lambda a,u:.004); paramano(P,'stoffa','oro',-.245,.088); [g2(P,sfera((.090,y,.0),.0095,8,5),'oro') for y in (-.06,-.10)]
@tema('mozzo')
class _:
    def e(P,M):
        k=lambda a,u,y:.010+.0042*abs(math.sin(a*17))+.004*math.sin(u*9)
        if M.e: calotta(P,'aperto','stoffa2',None,k,ncol=70); P.add(tornio([(.138,-.026),(.152,-.022),(.156,.0),(.152,.024),(.138,.028)],52,c=(0,1.846,TC[2]),sz=1.10,tappi=False),'lana',osso=3); P.add(sfera((0,1.998,TC[2]),(.034,.030,.034),12,8),'lana',osso=3)
        else: cerchio(P,'lana',None,.024); cerchio(P,'stoffa2',None,.010,r=.126)
        M_(P,M,ancora('oro'),.0,.0,.026,.026)
    def c(P):
        guscio(P,'lana',lambda a,y,u:.010+.0045*abs(math.sin(a*20))+.003*math.sin(y*150),bordo='stoffa2',ncol=84,nr=24,quale=lambda a,y:'stoffa2' if int((y-1.0)/.048)%2 else 'lana'); colletto(P,'stoffa2',None,.052,.100,.006,0); cintura(P,'cuoio','oro')
        P.add(tubo([sulb(a,1.50-.02*math.cos(a),.026) for a in np.linspace(0,TAU,36,endpoint=False)],[.018],8,36,chiuso=True,bugna=lambda u,a:1+.22*math.sin(u*110+a*2)),'cuoio2',osso={2:.8,1:.2}); emblema(P,ancora('oro'),.060,1.36,.028,a=.0)
        manica_l(P,'stoffa2','lana',.118); spalla_q(P,Q1(toro((0,0,0),1.,.30,'y',22,7),'cuoio2'),euler(0,0,-.5),APICE+V3(-.006,.0,0),.070)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'lana',None,bugna=lambda a,u:.008+.004*abs(math.sin(a*10)),n=36); polso(P,(-.225,-.185,-.145),'stoffa2',.0085); [g2(P,tubo([(math.sin(a)*.080,-.05+.018*math.sin(a*3),math.cos(a)*.080) for a in giro(22)],[.011],6,22,chiuso=True,bugna=lambda u,a:1+.2*math.sin(u*70+a)),'cuoio2')]
@tema('saldatore')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','cuoio2','cuoio',lambda a,u,y:.004); costola(P,'cuoio',r=.010)
        else: cerchio(P,'cuoio','cuoio2',.018)
        # maschera alzata sulla fronte
        G=[[(math.sin(a)*(.128+.018*math.sin(v*PI)),lerp(0,.175,v),math.cos(a)*(.125+.020*math.sin(v*PI))-.030*v**2) for a in np.linspace(-1.15,1.15,15)] for v in np.linspace(0,1,8)]; G=np.array(G); W,F=griglia(G); m=len(W); W2=W*V3(.94,1,.94); p=(np.vstack([W,W2]),[q[::-1] for q in F][::-1] and F+[tuple(i+m for i in q[::-1]) for q in F]); t=(0,1.858,TC[2]+.040) if M.e else (0,.004,.016); R=euler(-.42)
        P.add(muovi(p,R,t),'acciaio2',osso=M.osso); q=muovi(scatola((0,.085,.148),(.135,.052,.018),.008,1),R,t); P.add(q,'acciaio',osso=M.osso); P.add(muovi(scatola((0,.085,.156),(.108,.030,.014),.004,1),R,t),'gemma',ol=False,osso=M.osso); [P.add(muovi(sfera((s*.118,.015,.055),(.016,.022,.022),9,6),None,t),'oro',osso=M.osso) for s in (-1,1)]
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.010+.004*math.sin(a*4+y*14),bordo='cuoio2',scollo=1.47); bretelle_(P,'cuoio2',.014,.36); cintura(P,'cuoio2','acciaio')
        [emblema(P,Q1(piastra([(-1,.9),(1,.9),(.9,-.8),(0,-1),(-.9,-.8)],.10,.03,'xy',bomb=.05),'acciaio2'),.052,1.36,.018,a=0)]; rivetti(P,(1.47,),12,'acciaio'); 
        Q=Pezzo('c'); Q.add(tubo([(0,-.9,0),(0,.5,0),(.2,.95,.1)],[.11,.11,.06],8,9),'oro'); Q.add(tubo([(.2,.95,.1),(.38,1.2,.22)],[.06,.03],6,3),'acciaio'); Q.add(sfera((.42,1.25,.25),.07,8,6),'gemma',ol=False); Q.add(tubo([(0,-.9,0),(-.35,-1.35,.0),(-.9,-1.3,-.1)],[.08],7,9),'stoffa'); emblema(P,Q,.070,1.25,.032,R=euler(0,0,-.35),a=-.62)
        cupola(P,'cuoio','acciaio2',2,.130); in_spalla(P,Q1(scatola((0,0,0),(1.4,.18,1.7),.06,1),'acciaio2'),.062,.008,euler(0,0,-.50),-.008)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'cuoio','cuoio2',svaso=.040,bugna=lambda a,u:.003*math.sin(a*4)); lungo(P,Q1(piastra([(-.8,1.4),(.8,1.4),(.95,0),(.6,-1.4),(-.6,-1.4),(-.95,0)],.16,.05,'xy',bomb=.12),'acciaio2'),-.13,.046,.006); [g2(P,sfera((.094,y,z),.0065,7,5),'acciaio',ol=False) for y in (-.085,-.175) for z in (-.022,.022)]
# ================================================================ NON COMUNI
@tema('ferroviere')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','stoffa2',None,lambda a,u,y:.002); P.add(tornio([(.134,0),(.139,.010),(.136,.072),(.142,.092),(.130,.100),(.004,.094)],34,c=(0,1.846,TC[2]),sz=1.10),'stoffa2',osso=3); P.add(tornio([(.140,.006),(.146,.010),(.146,.034),(.140,.038)],34,c=(0,1.846,TC[2]),sz=1.10,tappi=False),'stoffa',osso=3); visiera(P,'scuro',1.840,.182,.104,.066,.42); P.add(tubo([sul(q,1.850,.012)[0] for q in np.linspace(-1.25,1.25,16)],[.0065],6,16),'oro',osso=3)
        else: cerchio(P,'stoffa2','stoffa',.022); P.add(tubo([M.p(q,-.012,.016) for q in np.linspace(-1.1,1.1,16)],[.007],6,16),'oro')
        M_(P,M,ruota('oro',10,.5,'oro'),0,.050 if M.e else .012,.026,.024); ali(P,M,3,.070,.38,.048 if M.e else .012,1.0,'oro','oro',1.25,.10,strati=1,o=.016)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.008+.010*max(0,1-abs(a)/.95)*math.sin(u*PI),bordo='oro',scollo=1.52); colletto(P,'stoffa','oro',.052,.098,.008,.30); cintura(P,'cuoio','oro',h=.022)
        for s in (-1,1): bottoni(P,s*.36,(1.45,1.375,1.30,1.225,1.15),.0125); striscia(P,[(s*.58,1.50),(s*.54,1.35),(s*.50,1.12)],.0055,'stoffa',.016)
        emblema(P,E1.manometro_(),.036,1.28,.030,a=-.0); striscia(P,[(0,1.265),(.20,1.215),(.42,1.235),(.50,1.30)],.0045,'oro',.026,k=16); cupola(P,'stoffa2','oro',1,.126); spalline(P,'stoffa','oro',.092,16); manica_l(P,'stoffa2','oro',.117,-.135)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'oro'}); manica(P,'stoffa2','oro'); paramano(P,'stoffa','oro',-.135,.104); [g2(P,sfera((.102,y,0),.0095,8,5),'oro') for y in (-.060,-.095)]; nocche(P,'oro',.010)
@tema('lampista')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio',None,lambda a,u,y:.008+.004*abs(math.cos(a*3))*math.sin(u*PI)); costola(P,'acciaio',r=.013); tesa(P,1.22,'acciaio',1.826,.014,0,None,.35); cinghia(P,'cuoio2')
        else: cerchio(P,'acciaio','cuoio2',.022)
        M_(P,M,faro(),0,.050 if M.e else .010,.040,.030); P.add(tubo([M.p(-.3,.045 if M.e else .005,.016),M.p(-1.2,.030 if M.e else 0,.020),M.p(-2.2,.010 if M.e else -.004,.020),M.p(-2.7,-.05,.028)],[.0065*M.k],6,18),'stoffa',osso=M.osso); M_(P,M,Q1(scatola((0,0,0),(1.1,1.4,.7),.1,1),'cuoio2'),PI+.35,-.045,.030,.020)
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.006+.004*math.sin(a*5+y*11),bordo='cuoio2',scollo=1.47); bretelle_(P,'stoffa',.015,.40); anelli(P,(1.245,),'stoffa',.015,.010); cintura(P,'cuoio2','acciaio',h=.024); emblema(P,Q1(toro((0,0,.1),1,.24,'z',18,6),'acciaio'),.026,1.245,.022)
        # corda arrotolata e moschettone
        for k in range(3): P.add(muovi(toro((0,0,0),.070-.004*k,.011,'z',22,6),base(nb(-.95,1.20)),sulb(-.95,1.20,.022+.013*k)),'lana',osso=osso_busto)
        Q=Pezzo('l'); Q.add(tornio([(.5,-.75),(.6,-.6),(.45,-.5)],12),'oro'); Q.add(tornio([(.42,-.5),(.48,0),(.42,.45)],12),'gemma',ol=False); Q.add(tornio([(.5,.42),(.6,.55),(.3,.85),(.02,.9)],12),'oro'); Q.add(toro((0,1.05,0),.22,.06,'z',12,5),'acciaio2'); [Q.add(tubo([(math.sin(a)*.5,-.5,math.cos(a)*.5),(math.sin(a)*.5,.45,math.cos(a)*.5)],[.05],5,2),'oro') for a in giro(4,.4)]; emblema(P,Q,.054,1.17,.052,a=.88)
        cupola(P,'acciaio','cuoio2',2,.128,slot2='cuoio'); spalla(P,toro((0,.02,0),.112,.010,'y',20,5),'stoffa')
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'cuoio','cuoio2'); lungo(P,faro(),-.115,.030,.018); polso(P,(-.06,-.17),'stoffa',.010); nocche(P,'acciaio',.0125)
@tema('pompiere')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','oro',None,lambda a,u,y:.004); tesa(P,1.30,'oro',1.824,.030,0,'cuoio',.15); cinghia(P,'cuoio2'); P.add(muovi(piastra([(.10,-.005),(.150,.045),(.120,.118),(.02,.170),(-.09,.165),(-.165,.090),(-.172,.0)],.026,.008,'yz'),None,(0,1.872,TC[2])),'acciaio',osso=3); P.add(tubo([(0,1.915,TC[2]+.152),(0,1.995,TC[2]+.118),(0,2.045,TC[2]+.02),(0,2.040,TC[2]-.09),(0,1.965,TC[2]-.168)],[.015],8,20),'stoffa',osso=3)
        else: cerchio(P,'oro','stoffa',.020); [P.add(tubo([M.p(PI,0),M.p(PI,.07*h,.03),M.p(PI,.13*h,.0)],[.012,.012,.004],7,7),'stoffa') for h in (1,)]
        M_(P,M,Q1(piastra([(-.85,.9),(.85,.9),(.75,-.2),(0,-1.1),(-.75,-.2)],.18,.06,'xy',bomb=.10),'stoffa'),0,.052 if M.e else .012,.044,.024); M_(P,M,goccia('gemma'),0,.052 if M.e else .012,.024,.036)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.012+.004*math.sin(y*40),bordo='stoffa',scollo=1.53,ncol=50); colletto(P,'stoffa2','stoffa',.062,.100,.012,.30); anelli(P,(1.20,1.40),'oro',.0105,.016); cintura(P,'cuoio','oro',h=.026)
        for y in (1.46,1.335,1.265): P.add(muovi(scatola((0,0,0),(.072,.013,.012),.004,1),base(nb(0,y)),sulb(0,y,.022)),'acciaio',osso=osso_busto); [P.add(sfera(sulb(s*.20,y,.020),.009,8,5),'acciaio',osso=osso_busto) for s in (-1,1)]
        Q=Pezzo('a'); Q.add(tubo([(0,-1.5,0),(0,.9,0)],[.10],8,2),'cuoio'); Q.add(piastra([(.02,.55),(.02,1.0),(.75,1.15),(.95,.35),(.45,.55)],.14,.05,'xy'),'acciaio'); Q.add(piastra([(-.02,.95),(-.02,.65),(-.75,.68),(-.85,.75)],.12,.04,'xy'),'acciaio'); emblema(P,Q,.085,1.24,.040,R=euler(0,0,.5),a=2.75)
        manica_l(P,'stoffa2','oro',.122); cupola(P,'oro','stoffa',1,.128)
    def g(P): mano(P,0,{'acciaio':'cuoio2','acciaio2':'cuoio2','oro':'cuoio2','cuoio':'stoffa'}); manica(P,'stoffa2','stoffa',svaso=.03); polso(P,(-.09,-.135),'oro',.0105); nocche(P,'oro',.012); lungo(P,volantino('stoffa'),-.195,.024,.010)
@tema('ingranaggio')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.004+.006*(1 if math.sin(a*4)>0 else 0)*sm(u,.2,.3)*(1-sm(u,.9,.97))); costola(P,'oro',PI/2,-PI/2,r=.010)
        else: cerchio(P,'acciaio','oro',.018)
        P.add(muovi(ingranaggio(.5,18,.07,.78),None,(0,1.935,TC[2]-.020) if M.e else (0,.040,-.10),.31*M.k),'oro',osso=M.osso) if 0 else None
        due_lati(P,M,ruota('oro',12,.55,'acciaio2'),1.40,.030 if M.e else .016,.060,.022); due_lati(P,M,ruota('acciaio2',9,.5,'oro'),.82,.060 if M.e else .038,.036,.020); M_(P,M,ruota('oro',10,.5,'acciaio2'),0,.058 if M.e else .030,.040,.018)
        if M.e: [P.add(muovi(ingranaggio(1.,10,.22,.5),euler(0,PI/2),TC+V3(0,math.cos(q),-math.sin(q))*TR*1.06,.030),'acciaio2',osso=3) for q in (.05,.55,1.05,1.5)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.006+.007*(1 if (int(y*18)+int((a+PI)*2.2))%2 else 0),bordo='oro',ncol=60,nr=26,quale=lambda a,y:'acciaio2' if abs(a)<.36 and 1.16<y<1.46 else 'acciaio'); cintura(P,'cuoio','oro',orn=(ruota('oro',12,.55,'acciaio2'),.030,0))
        for a,y,s,q in ((-.10,1.40,.052,0),(.20,1.315,.040,1),(-.16,1.265,.036,1),(.10,1.215,.028,0)): emblema(P,ruota('oro' if q==0 else 'acciaio',12-2*q,.55,'stoffa'),s,y,.026,a=a)
        colletto(P,'acciaio','oro',.060,.096,.018,.45); cupola(P,'acciaio','oro',2,.132); spalla(P,muovi(ruota('oro',14,.6,'acciaio2').p[0][:2],base(V3(1,.35,0)),(.128,.010,0),.070),'oro'); spalla(P,muovi(sfera((0,0,0),(.30,.30,.28),10,7),base(V3(1,.35,0)),(.130,.012,0),.070),'acciaio2')
    def g(P): mano(P,2,{'cuoio':'cuoio','gemma':'oro'}); manica(P,'acciaio','oro'); lungo(P,ruota('oro',12,.55,'acciaio2'),-.085,.040,.010); lungo(P,ruota('acciaio2',9,.5,'oro'),-.165,.030,.010); nocche(P,'oro',.0125)
# ================================================================ RARI
@tema('fonditore')
class _:
    def e(P,M):
        if M.e: calotta(P,'chiuso','acciaio2','acciaio',lambda a,u,y:.008+.004*noise.noise(Vector((math.sin(a)*4,u*5,math.cos(a)*4))))
        else: cerchio(P,'acciaio2','acciaio',.020)
        # crogiolo che trabocca
        Q=Pezzo('k'); Q.add(tornio([(.55,-.35),(.80,-.20),(.95,.45),(1.08,.50),(1.08,.64),(.90,.64),(.84,.40)],20,tappi=False),'acciaio'); Q.add(tornio([(.88,.46),(.004,.54)],18,tappi=False),'gemma',ol=False); [Q.add(tubo([(math.sin(a)*.80,.52,math.cos(a)*.80),(math.sin(a)*1.14,.58,math.cos(a)*1.14),(math.sin(a)*1.10,.58-l*.6,math.cos(a)*1.10),(math.sin(a)*1.02,.58-l,math.cos(a)*1.02)],[.12,.14,.11,.13],7,9),'gemma',ol=False) for a,l in ((.2,.75),(1.35,.5),(2.6,.95),(3.9,.6),(5.2,.85))]
        cima(P,M,Q,.112 if M.e else .098,-.020 if M.e else -.018)
        for a,l in ((.55,.055),(-.35,.040),(1.2,.07),(-1.1,.06),(2.2,.08),(-2.0,.06)): P.add(tubo([M.p(a,.095 if M.e else .016,.006),M.p(a,.05 if M.e else 0,.012),M.p(a,.05-l if M.e else -.02,.012)],[.008*M.k,.009*M.k,.011*M.k],7,8),'gemma',ol=False,osso=M.osso)
        occhialoni(P,M,.005,.032)
    def c(P):
        guscio(P,'acciaio2',lambda a,y,u:.010+.010*noise.noise(Vector((math.sin(a)*3,y*8,math.cos(a)*3))),bordo='acciaio'); cintura(P,'cuoio','acciaio',h=.024); emblema(P,griglia_f(),.072,1.26,.020)
        for a,y0,l in ((.35,1.49,.10),(-.28,1.49,.15),(.95,1.52,.17),(-1.05,1.52,.12),(2.2,1.52,.16),(-2.5,1.52,.2),(0.02,1.48,.07)): P.add(tubo([sulb(a,y0+.02,.010),sulb(a,y0-l*.5,.016),sulb(a,y0-l,.018)],[.010,.009,.0135],7,9),'gemma',ol=False,osso=osso_busto)
        colletto(P,'acciaio','gemma',.065,.098,.020,.5); cupola(P,'acciaio','acciaio2',2,.134,slot2='acciaio2'); [spalla(P,tubo([(math.sin(a)*.085,.065,math.cos(a)*.085),(math.sin(a)*.136,.0,math.cos(a)*.136),(math.sin(a)*.142,-.02-l,math.cos(a)*.142)],[.011,.011,.014],7,9),'gemma',ol=False) for a,l in ((1.57,.05),(.7,.02),(2.5,.035),(.0,.04),(3.4,.02))]
    def g(P): mano(P,2,{'acciaio':'acciaio2','gemma':'gemma'}); manica(P,'acciaio2','acciaio',svaso=.035); [g2(P,tubo([(math.sin(a)*.112,-.014,math.cos(a)*.112),(math.sin(a)*.096,-.05,math.cos(a)*.096),(math.sin(a)*.090,-.05-l,math.cos(a)*.090)],[.009,.009,.012],7,8),'gemma',ol=False) for a,l in ((1.57,.07),(.8,.04),(2.4,.055),(3.6,.04),(5.2,.06))]; nocche(P,'gemma',.011); polso(P,(-.20,),'acciaio',.009)
@tema('locomotiva')
class _:
    def e(P,M):
        if M.e: calotta(P,'chiuso','acciaio2','oro',lambda a,u,y:.006); costola(P,'oro',PI/2,-PI/2,r=.009); P.add(tornio([(.028,-.02),(.026,.06),(.044,.095),(.048,.105),(.036,.105),(.030,.09)],16,c=(0,1.972,TC[2]-.01),tappi=False),'acciaio2',osso=3); P.add(toro((0,2.075,TC[2]-.01),.046,.007,'y',18,5),'oro',osso=3); P.add(sfera((0,2.070,TC[2]-.01),(.036,.006,.036),10,5),'gemma',ol=False,osso=3)
        else: cerchio(P,'acciaio2','oro',.020); P.add(tornio([(.020,0),(.019,.05),(.034,.080),(.026,.080)],14,c=M.p(PI,.0,-.01),tappi=False),'acciaio2')
        M_(P,M,faro(),0,.060 if M.e else .018,.044,.020)
        # cacciapietre
        for i in range(7): x=(i-3)/3; b=M.p(x*.62,.012 if M.e else -.010,.010); f=M.p(x*.40,-.020 if M.e else -.044,.055 if M.e else .046); P.add(tubo([b,f],[.0075*M.k,.0055*M.k],6,3),'stoffa',osso=M.osso)
        P.add(tubo([M.p(q*.42,-.020 if M.e else -.044,.056 if M.e else .048) for q in np.linspace(-1,1,9)],[.0075*M.k],6,9),'stoffa',osso=M.osso)
    def c(P):
        guscio(P,'acciaio2',lambda a,y,u:.012+.014*math.sin(min(1,u*1.1)*PI)*max(0,math.cos(a*.5)),bordo='oro',ncol=56); anelli(P,(1.15,1.46),'oro',.0095,.026); rivetti(P,(1.15,1.46),18,'acciaio',.0075,.036); cintura(P,'cuoio','stoffa')
        emblema(P,Q1(tornio([(0,.10),(.85,.10),(1.0,.02),(1.0,-.10)],26,asse='z'),'acciaio'),.092,1.31,.030); emblema(P,Q1(toro((0,0,.06),.98,.09,'z',28,6),'oro'),.092,1.31,.030); emblema(P,Q1(stella((0,0,.08),.62,.27,5,.12),'oro'),.092,1.31,.034); [P.add(muovi(sfera((math.sin(a)*.078,math.cos(a)*.078,.008),.0065,6,4),base(nb(0,1.31)),sulb(0,1.31,.032)),'oro',ol=False,osso=osso_busto) for a in giro(10)]
        cupola(P,'acciaio2','oro',1,.126); w=ruota('stoffa',3,.80,'oro'); Q=Pezzo('w'); Q.add(tornio([(.82,-.14),(1.,-.14),(1.06,-.18),(1.06,.0),(1.,.14),(.82,.14),(.82,-.14)],26,asse='z',tappi=False),'stoffa'); [Q.add(tubo([(0,0,0),(math.sin(a)*.86,math.cos(a)*.86,0)],[.075],6,2),'stoffa') for a in giro(8)]; Q.add(tornio([(.004,.26),(.22,.22),(.26,-.1)],14,asse='z'),'oro'); spalla_q(P,Q,base(V3(.86,.5,0)),APICE+V3(.030,-.030,0),.098)
    def g(P): mano(P,2,{'acciaio':'acciaio2','cuoio':'cuoio','gemma':'stoffa'}); manica(P,'acciaio2','oro',bugna=lambda a,u:.004); polso(P,(-.205,-.06),'oro',.0075); g2(P,tubo([(.092,-.04,.020),(.086,-.20,.020)],[.0135],8,3),'acciaio'); g2(P,tubo([(.090,-.14,.020),(.072,-.31,.020)],[.0085],7,3),'oro'); g2(P,muovi(ingranaggio(1.,3,.3,.4),base(V3(1,0,0)),(.094,-.055,-.025),.026),'stoffa') if 0 else lungo_a(P,volantino('stoffa'),2.1,-.075,.026); nocche(P,'stoffa',.0125)
@tema('telegrafo')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','cuoio','oro',lambda a,u,y:.004); costola(P,'oro',PI/2,-PI/2,r=.012,y0=1.80)
        else: cerchio(P,'cuoio','oro',.016)
        # cuffie e antenne con isolatori
        for s in (-1,1): Q=Pezzo('c'); Q.add(tornio([(0,.34),(.55,.32),(.80,.18),(1.,-.05),(1.,-.28)],18,asse='z'),'acciaio2'); Q.add(toro((0,0,.10),.78,.11,'z',18,6),'oro'); Q.add(sfera((0,0,.34),.20,9,6),'gemma',ol=False); metti(P,Q,base(M.n(s*PI/2)),M.p(s*PI/2,-.045 if M.e else -.012,.018),.044*M.k,M.osso)
        for s in (-1,1): metti(P,isolatore(3),euler(0,0,-s*.42),M.p(s*1.15,.075 if M.e else .016,-.004),.060*M.k,M.osso); P.add(tubo([M.p(s*1.15,.17 if M.e else .10,.055),M.p(s*1.15,.26 if M.e else .18,.095)],[.006*M.k,.002],5,3),'oro',osso=M.osso)
        P.add(tubo([M.p(1.15,.165 if M.e else .10,.052),M.p(.6,.12 if M.e else .070,.030),M.p(0,.10 if M.e else .055,.020),M.p(-.6,.12 if M.e else .070,.030),M.p(-1.15,.165 if M.e else .10,.052)],[.0045*M.k],5,20),'gemma',osso=M.osso,ol=False)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.006+.006*abs(math.sin(y*28)),bordo='oro',nr=24); cintura(P,'cuoio','oro'); colletto(P,'cuoio','oro',.060,.097,.014,.45)
        Q=Pezzo('t'); Q.add(scatola((0,0,0),(2.1,1.25,.35),.08),'cuoio'); Q.add(scatola((0,0,.2),(1.8,.95,.1),.03,1),'oro'); Q.add(tornio([(.34,.2),(.30,.55),(.0,.62)],14,asse='z',c=(-.5,.05,0)),'scuro'); Q.add(tubo([(-.5,.05,.45),(.2,.05,.42),(.75,.05,.35)],[.08],6,5),'acciaio'); [Q.add(sfera((x,-.28,.3),.10,8,5),'gemma',ol=False) for x in (.2,.5,.8)]; emblema(P,Q,.060,1.36,.022)
        for s in (-1,1): P.add(tubo([sulb(s*.30,1.34,.030),sulb(s*.75,1.28,.030),sulb(s*1.2,1.38,.034),sulb(s*1.35,1.52,.030)],[.0075],6,18,bugna=lambda u,a:1+.25*math.sin(u*120)),'stoffa',osso=osso_busto); P.add(tubo([sulb(s*.25,1.28,.016),sulb(s*.55,1.20,.016),sulb(s*1.1,1.17,.016)],[.005],5,12),'gemma',ol=False,osso=osso_busto)
        cupola(P,'cuoio','oro',2,.128); [spalla_q(P,isolatore(2),euler(0,0,-.62)@euler(0,0,q*.5),APICE+V3(q*.045,.006,z),.052) for q,z in ((-.5,-.035),(.6,.030))]
    def g(P): mano(P,1,{'stoffa':'cuoio'}); manica(P,'cuoio','oro'); gq(P,bobina('oro'),None,(.092,-.12,.0),.052); g2(P,tubo([(.085,-.18,.0),(.060,-.26,.02),(.045,-.34,.012)],[.0045],5,9),'gemma',ol=False); polso(P,(-.215,-.045),'stoffa2',.0085); nocche(P,'oro',.011)
@tema('aviatore')
class _:
    def e(P,M):
        if M.e: calotta(P,'cuffia','cuoio','lana',lambda a,u,y:.006+.003*math.sin(a*3),rb=.012); costola(P,'cuoio2',r=.007); costola(P,'cuoio2',PI/2,-PI/2,r=.007,y0=1.86); [P.add(tubo([(s*.126,1.69,.012),(s*.118,1.63,.022),(s*.100,1.585,.028)],[.015,.011,.007],7,6,flat=.5),'cuoio2',osso=3) for s in (-1,1)]
        else: cerchio(P,'cuoio','lana',.018)
        occhialoni(P,M,.055 if M.e else .008,.046); ali(P,M,5,.135,1.42,.020 if M.e else .0,1.15,'acciaio','oro',.55,.20)
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.010+.004*math.sin(a*4+y*18),bordo='cuoio2',scollo=1.46); cintura(P,'cuoio2','oro')
        [P.add(sfera(sulb(a,1.555,.018)+V3(0,.008*math.sin(i*2.2),0),(.032,.030,.032),9,6),'lana',osso={2:.9,1:.1}) for i,a in enumerate(giro(17))]; P.add(tubo([sulb(0,y,.016) for y in np.linspace(1.47,1.12,9)],[.0075],6,14),'oro',osso=osso_busto); striscia(P,[(.12,1.50),(.60,1.40),(.75,1.30)],.0085,'lana',.018); striscia(P,[(-.12,1.50),(-.60,1.40),(-.75,1.30)],.0085,'lana',.018)
        emblema(P,due_ali(4,'oro','acciaio'),.095,1.39,.026,a=.0); emblema(P,Q1(stella((0,0,.1),.5,.22,5,.2),'stoffa'),.062,1.38,.032)
        P.add(tubo([sulb(1.0,1.56,.055),sulb(1.9,1.50,.060),sulb(2.7,1.42,.075)+V3(.02,0,-.03),sulb(2.8,1.28,.12)+V3(.05,0,-.06)],[.036,.040,.046,.030],9,16,flat=.45),'stoffa',osso={2:.8,1:.2}); manica_l(P,'cuoio','lana',.120); in_spalla(P,ala(5,1.,1.0,'acciaio','oro',2),.150,.0,euler(0,0,-1.15)@euler(0,PI/2,0)@euler(.2),-.02,-.02)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'cuoio',None); [g2(P,sfera((math.sin(a)*.088,-.022,math.cos(a)*.088),(.021,.022,.021),8,6),'lana') for a in giro(13)]; lungo(P,Q1(stella((0,0,0),1,.45,5,.3),'oro'),-.125,.028,.014); polso(P,(-.185,),'cuoio2',.009); nocche(P,'oro',.010)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'equip_ferro3.py')).read())
FT=[(0,12,'carbonaio'),(0,13,'fattorino'),(0,14,'mozzo'),(0,15,'saldatore'),(1,12,'ferroviere'),(1,13,'lampista'),(1,14,'pompiere'),(1,15,'ingranaggio'),(2,12,'fonditore'),(2,13,'locomotiva'),(2,14,'telegrafo'),(2,15,'aviatore'),
 (3,11,'trivella'),(3,12,'palombaro'),(3,13,'artigliere'),(3,14,'serra'),(3,15,'veleno'),(4,11,'dinamo'),(4,12,'orologio'),(4,13,'corvomec'),(4,14,'ammiraglio'),(4,15,'tempesta'),
 (5,11,'cristallo'),(5,12,'burattinaio'),(5,13,'altoforno'),(5,14,'corazzata'),(5,15,'idra'),(6,11,'motore'),(6,12,'vapore'),(6,13,'fulmine'),(6,14,'orazero'),(6,15,'magnate')]
LIM={'elmo':4600,'fregio':4200,'corazza':7600,'guanti':5600}
if __name__=='__main__':
    import traceback
    D=sys.argv[1]; solo=sys.argv[2:]
    for r,n,t in FT:
        if solo and t not in solo: continue
        if t not in T_: print('MANCA',t); continue
        out=[]
        for k in ('elmo','fregio','corazza','guanti'):
            try:
                pulisci(); P=Pezzo(k+t); T=T_[t]; T.e(P,Mod(k=='elmo')) if k in('elmo','fregio') else T.c(P) if k=='corazza' else T.g(P)
                pelle=k!='fregio'; ob=P.oggetto(tri=LIM[k]); j,nv,nt=esporta(ob,pelle,.10); f='%s%d_%d'%(k,r,n); json.dump(j if pelle else {'r':{f:j}},open(os.path.join(D,f+'-3.json'),'w')); out.append('%s %d->%d'%(k,ob['tri'],nt))
            except Exception as e: out.append('ERR '+k+' '+repr(e)[:120]); traceback.print_exc(limit=-2)
        print(r,t,' | '.join(out),flush=True)
