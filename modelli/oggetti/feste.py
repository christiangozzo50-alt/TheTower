"""Feste del calendario. Capodanno: addobbi delle stanze, bancarella, cappelli, l'Anno Vecchio e l'Anno Nuovo.
Le stoffe vanno in tinta con la festa: stoffa rosso, stoffa2 blu notte, stoffa3 rosa, oro, gemma luce calda."""
from lib import *
from cantina import B,asse,R_
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,I_,fiamma
from zone_b import sposta
COL=('stoffa','oro','stoffa2','stoffa3','iride')
def calice(P,c,k=1.,vino='gemma'):
    P.add(muovi(tornio([(.062,0),(.058,.008),(.010,.018),(.009,.13),(.030,.16),(.036,.24),(.032,.33),(.028,.33)],12),I_,c,k),'bianco'); P.add(muovi(tornio([(.012,.158),(.033,.18),(.036,.245),(.034,.285),(.01,.287)],10),I_,c,k*1.02),vino,ol=False)
def bott(P,c,R=None,k=1.,tappo=True):
    def f(Q):
        Q.add(tornio([(.085,0),(.100,.03),(.100,.30),(.070,.42),(.036,.50),(.034,.62),(.042,.625),(.042,.65),(.034,.66)],14),'stoffa2' if False else 'pelo'); Q.add(tornio([(.040,.44),(.050,.46),(.040,.655),(.038,.66)],12,tappi=False),'oro',ol=False); Q.add(tornio([(.102,.10),(.102,.25)],14,tappi=False),'bianco',ol=False); Q.add(B((0,.175,.103),(.07,.06,.006),.002),'oro',ol=False)
        if tappo: Q.add(tornio([(.034,.66),(.036,.70),(.050,.72),(.046,.755),(.01,.77)],10),'cuoio2')
    G(P,f,R,c,k)
def razzo_(P,c,R=None,k=1.,s='stoffa',asta=True):
    """razzo col bastoncino: punta verso +y"""
    def f(Q):
        Q.add(tornio([(.085,0),(.095,.02),(.095,.42),(.085,.44)],12),s); Q.add(tornio([(.125,.42),(.06,.60),(.004,.72)],12),'oro'); [Q.add(toro((0,y,0),.097,.012,'y',14,4),'bianco') for y in(.10,.30)]
        [Q.add(piastra([(sx*.09,.0),(sx*.20,-.10),(sx*.20,.02),(sx*.09,.20)],.016,.003,'xy'),'oro') for sx in(-1,1)]
        if asta: cil(Q,(.06,.30,-.08),(.06,-.85,-.08),.014,'cuoio2',5)
        Q.add(tubo([(0,0,0),(.02,-.08,.02),(-.01,-.15,.0)],[.012]*3,5,5),'lana')
    G(P,f,R,c,k)
def coccarda(P,c,r,s='stoffa',R=None):
    def f(Q):
        for i in range(12): a=TAU*i/12; Q.add(muovi(sfera((0,0,0),(r*.40,r*.20,r*.10),7,5),euler(0,0,a),(math.cos(a)*r*.62,math.sin(a)*r*.62,0)),s,ol=i%2==0)
        pal(Q,(0,0,r*.10),(r*.36,r*.36,r*.14),'oro',10)
    G(P,f,R,c)
# ------------------------------------------------------------ addobbi
def festone():
    """ghirlanda con bandierine e lucine, tesa fra due lesene: mezza larghezza 4,6, pancia .95"""
    P=Pezzo('festone'); y=lambda x:-.95*(1-(x/4.6)**2); X=np.linspace(-4.6,4.6,41); P.add(tubo([(x,y(x),.05) for x in X],[.030]*41,6,80),'cuoio2')
    for i in range(23):
        x=-4.32+i*.393
        if i%2==0: s=COL[(i//2)%5]; a=math.atan2(1.9*x/4.6**2,1); P.add(muovi(piastra([(-.17,0),(.17,0),(0,-.46)],.022,.004,'xy'),euler(0,0,a),(x,y(x),.07)),s)
        else: pal(P,(x,y(x)-.07,.09),(.050,.070,.050),'gemma',8,False); P.add(tornio([(.030,-.02),(.034,.03),(.01,.035)],7,c=(x,y(x),.09)),'acciaio2',ol=False)
    for s in(-1,1): coccarda(P,(s*4.6,.02,.10),.30,'stoffa'); [P.add(tubo([(s*4.6+q*.05,-.12,.09),(s*4.6+q*.14,-.45,.12),(s*4.6+q*.09,-.80,.09)],[.05,.06,.045],6,8,flat=.2),'oro') for q in(-1,1)]
    return P,3000
def lanterna_f():
    """lanterna di carta a spicchi: si appende dall'origine"""
    P=Pezzo('lanterna'); cil(P,(0,0,0),(0,-1.3,0),.016,'acciaio2',5); P.add(tornio([(.10,-1.30),(.13,-1.33),(.10,-1.36)],10),'oro')
    for i in range(10): a=TAU*(i+.5)/10; P.add(tubo([(math.sin(a)*.08,-1.35,math.cos(a)*.08),(math.sin(a)*.32,-1.52,math.cos(a)*.32),(math.sin(a)*.36,-1.70,math.cos(a)*.36),(math.sin(a)*.30,-1.90,math.cos(a)*.30),(math.sin(a)*.08,-2.05,math.cos(a)*.08)],[.05,.115,.125,.115,.05],6,8),'stoffa' if i%2 else 'gemma',ol=i%2==1)
    P.add(tornio([(.10,-2.04),(.13,-2.07),(.10,-2.10)],10),'oro'); P.add(tornio([(.02,-2.10),(.05,-2.18),(.055,-2.50),(.01,-2.51)],8),'oro'); return P,1200
def palloncini():
    """mazzo di palloncini legati a un pacco dono"""
    P=Pezzo('palloncini'); P.add(B((0,.20,0),(.46,.40,.46),.03),'stoffa2'); P.add(B((0,.20,0),(.10,.42,.48),.01),'oro',ol=False); P.add(B((0,.20,0),(.48,.42,.10),.01),'oro',ol=False); coccarda(P,(0,.44,.0),.16,'stoffa',euler(-PI/2,0,0))
    for x,y,z,s in((-.42,2.05,.0,'stoffa'),(.36,2.25,-.06,'oro'),(.0,2.72,.02,'stoffa3'),(.62,1.72,.10,'iride'),(-.10,1.78,.16,'stoffa2')):
        P.add(tornio([(.02,-.36),(.13,-.28),(.27,-.02),(.24,.20),(.12,.31),(.01,.33)],14,c=(x,y,z)),s); P.add(tornio([(.045,-.40),(.015,-.36)],7,c=(x,y,z)),s,ol=False); pal(P,(x-.10,y+.12,z+.20),(.045,.07,.02),'bianco',6,False); P.add(tubo([(x,y-.38,z),(x*.6,y*.6,z*.5),(0,.44,0)],[.008]*3,4,10),'lana',ol=False)
    return P,1500
def tavolata():
    """tavola del cenone: spumante, calici, panettone, lenticchie e cotechino, e uno scheletro coi festoni in testa"""
    P=Pezzo('tavolata'); asse(P,(0,.90,0),(2.7,.10,.92),'cuoio2'); [cil(P,(x,0,z),(x*.96,.86,z*.9),.07,'cuoio') for x in(-1.15,1.15) for z in(-.34,.34)]
    P.add(B((0,.965,0),(2.5,.02,.96),.004),'stoffa'); P.add(B((0,.74,.485),(2.5,.44,.02),.004),'stoffa'); [P.add(muovi(piastra([(-.15,0),(.15,0),(0,-.16)],.018,.003,'xy'),None,(-1.05+i*.35,.53,.49)),'oro',ol=False) for i in range(7)]
    bott(P,(-.95,.97,-.12)); bott(P,(-.72,.97,-.24),k=.95); [calice(P,(x,.97,z)) for x,z in((-1.10,.24),(-.86,.28),(.62,.30),(1.12,.22))]
    P.add(tornio([(.24,0),(.23,.05),(.21,.22),(.21,.24)],16,c=(-.28,.975,.02)),'cuoio2'); P.add(rumore(tornio([(.21,.22),(.27,.30),(.24,.42),(.12,.50),(.01,.52)],16,c=(-.28,.975,.02)),.012,7),'pelle'); [pal(P,(-.28+math.cos(i*2.4)*.15,1.45-.02*(i%3),.02+math.sin(i*2.4)*.13),.022,'scuro',5,False) for i in range(8)]
    P.add(tornio([(.22,0),(.34,.05),(.36,.08),(.01,.06)],20,c=(.24,.975,.10)),'bianco'); P.add(rumore(sfera((.24,1.04,.10),(.29,.10,.27),14,7),.02,12),'cuoio2'); [P.add(muovi(tornio([(.085,0),(.085,.05),(.01,.052)],12),euler(.35,0,.2*(i-1)),(.10+i*.14,1.10,.12+.03*(i%2))),'bocca') for i in range(3)]
    # lui, dietro la tavola, col cappellino e la trombetta
    for i in range(4): P.add(muovi(toro((0,0,0),.19-.012*i,.020,'y',14,5,sz=.66),None,(.86,1.34-i*.095,-.62)),'osso')
    cil(P,(.86,.7,-.62),(.86,1.42,-.62),.04,'osso'); cranio(P,(.86,1.62,-.56),1.25,euler(.05,-.25,.10)); P.add(muovi(tornio([(.125,0),(.07,.20),(.004,.40)],14),euler(-.1,0,-.22),(.89,1.73,-.58)),'stoffa3'); pal(P,(.985,2.12,-.62),.045,'oro',7)
    osso(P,(1.05,1.36,-.6),(1.22,1.12,-.36),.028); osso(P,(1.22,1.12,-.36),(1.0,1.30,-.24),.024); P.add(tubo([(.83,1.55,-.40),(.90,1.52,-.24),(1.02,1.50,-.02)],[.018,.022,.075],9,6),'oro'); return P,4600
def cassarazzi():
    """cassa di fuochi d'artificio con scritto di non toccare"""
    P=Pezzo('cassarazzi'); asse(P,(0,.34,0),(1.15,.62,.80),'cuoio2'); [asse(P,(s*.54,.34,0),(.12,.68,.86),'cuoio') for s in(-1,1)]; asse(P,(0,.34,.41),(1.2,.14,.06),'cuoio',euler(0,0,.42)); P.add(B((0,.64,0),(1.0,.04,.66),.01),'scuro',ol=False)
    for i,(x,z,a) in enumerate(((-.36,.05,.16),(-.12,-.12,.05),(.10,.10,-.04),(.34,-.06,-.16),(.0,.24,.02))): razzo_(P,(x,.66+.12*(i%2),z),euler(.05*(i%3-1),i,a),1.05,('stoffa','iride','stoffa3','stoffa2','stoffa')[i],False)
    razzo_(P,(.92,.62,.18),euler(0,0,.25),1.0,'iride'); P.add(muovi(tornio([(.10,-.22),(.10,.22)],12),euler(0,0,PI/2),(-.90,.10,.28)),'stoffa'); P.add(tubo([(-1.12,.10,.28),(-1.25,.20,.30),(-1.30,.14,.36)],[.012]*3,5,6),'lana'); return P,1900
def bottigliona():
    """bottiglia di spumante alta come un eroe, tappo già partito"""
    P=Pezzo('bottigliona'); bott(P,(0,0,0),None,3.6,False); P.add(tubo([(0,2.35,0),(.08,2.75,.05),(.0,3.05,.0)],[.10,.18,.06],9,8),'bianco')
    for i in range(16): a=i*2.4; r=.12+.030*i; pal(P,(math.cos(a)*r,2.55+.045*i+.10*(i%3),math.sin(a)*r*.6),.035+.03*((i*.6)%1),'bianco',6,i%3==0)
    coccarda(P,(0,1.62,.28),.24,'stoffa'); return P,1700
def contatore():
    """tabellone del conto alla rovescia: appeso a due catene, lampadine tutt'intorno e cinque stelle in cima. Le cifre le scrive il gioco (z .085)"""
    P=Pezzo('contatore'); P.add(B((0,0,-.02),(3.3,1.24,.12),.04),'cuoio'); P.add(B((0,0,.02),(3.14,1.08,.10),.03),'oro'); P.add(B((0,0,.035),(2.82,.78,.09),.01),'scuro',ol=False)
    for s in(-1,1):
        catena(P,(s*1.35,.60,0),(s*1.35,1.95,0),9,.045)
        for x in(1.62,): P.add(sfera((s*x,.59,.03),(.10,.10,.09),9,6),'stoffa'); P.add(sfera((s*x,-.59,.03),(.10,.10,.09),9,6),'stoffa')
    for i in range(11):
        for y in(-1,1):
            P.add(sfera((-1.35+i*.27,y*.465,.085),(.042,.042,.042),7,5),'gemma' if i%2 else 'stoffa3',ol=False)
    for y in(-.23,0,.23):
        for s in(-1,1): P.add(sfera((s*1.49,y,.085),(.042,.042,.042),7,5),'gemma',ol=False)
    for i in range(5): a=(i-2)*.46; q=[(math.sin(TAU*j/10)*(.15 if j%2==0 else .065),math.cos(TAU*j/10)*(.15 if j%2==0 else .065)) for j in range(10)][::-1]; P.add(piastra(q,.06,.01,'xy'),'gemma'); sposta(P,(a,.70-.03*abs(i-2),.05))
    return P,2200
def orologio_f():
    """orologio di mezzanotte meno cinque, con le ali di stelle: a muro"""
    P=Pezzo('orologio'); P.add(tornio([(1.05,0),(1.05,.14),(.95,.20),(.92,.12),(.01,.12)],32,asse='z'),'oro'); P.add(tornio([(.915,.125),(.01,.13)],28,asse='z',tappi=False),'bianco',ol=False)
    for i in range(12): a=TAU*i/12; P.add(muovi(B((0,0,0),(.05 if i%3 else .08,.17 if i%3 else .22,.03),.004),euler(0,0,-a),(math.sin(a)*.76,math.cos(a)*.76,.16)),'scuro',ol=False)
    for a,L,w in((-.10,.50,.075),(-TAU*5/60,.72,.05)): P.add(muovi(piastra([(-w,-.12),(w,-.12),(w*.6,L*.8),(0,L),(-w*.6,L*.8)],.035,.005,'xy'),euler(0,0,-a),(0,0,.20)),'stoffa')
    pal(P,(0,0,.24),.08,'oro',10)
    for s in(-1,1):
        for i in range(3): a=.5+i*.45; c=(s*(1.18+i*.16),.35+i*.32,.06); q=[(math.sin(TAU*j/10)*(.20 if j%2==0 else .09),math.cos(TAU*j/10)*(.20 if j%2==0 else .09)) for j in range(10)][::-1]; P.add(piastra(q,.06,.01,'xy'),'gemma'); sposta(P,c)
    return P,1500
def bancofesta():
    """bancarella dell'Anno Nuovo: tenda a righe, sacco di lenticchie, premi in mostra"""
    P=Pezzo('bancofesta'); asse(P,(0,.50,.10),(2.5,.95,.70),'cuoio2'); [asse(P,(x,.50,.47),(.10,.97,.06),'cuoio') for x in(-1.2,-.4,.4,1.2)]; asse(P,(0,1.02,.12),(2.7,.10,.90),'cuoio'); [cil(P,(s*1.22,0,-.36),(s*1.22,2.95,-.36),.055,'cuoio') for s in(-1,1)]; [cil(P,(s*1.22,1.0,.44),(s*1.22,2.55,.44),.045,'cuoio') for s in(-1,1)]
    for i in range(8):
        x0=-1.42+i*.355; x1=x0+.355; s='stoffa' if i%2 else 'bianco'; q=np.array([(x0,2.98,-.42),(x1,2.98,-.42),(x1,2.50,.66),(x0,2.50,.66)]); P.add((np.vstack([q,q-np.array((0,.05,0))]),[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]),s); P.add(tornio([(.178,.0),(.16,-.10),(.09,-.17),(.01,-.19)],10,c=((x0+x1)/2,2.50,.66),sz=.16),s)
    P.add(rumore(tornio([(.30,0),(.36,.16),(.30,.36),(.33,.42),(.26,.40)],14,c=(-1.62,0,.45)),.02,5),'osso'); P.add(rumore(sfera((-1.62,.38,.45),(.27,.10,.27),12,6),.02,14),'oro'); 
    P.add(rumore(tornio([(.17,0),(.21,.10),(.17,.22),(.14,.21)],12,c=(-.86,1.07,.20)),.012,6),'osso'); P.add(rumore(sfera((-.86,1.28,.20),(.14,.06,.14),10,5),.015,16),'oro'); bott(P,(.92,1.07,.10)); calice(P,(.70,1.07,.28)); calice(P,(1.10,1.07,.30))
    razzo_(P,(1.52,.86,.42),euler(0,.3,-.12),1.0,'stoffa3'); razzo_(P,(1.72,.86,.30),euler(0,.8,-.22),.95,'iride'); [pal(P,(-1.0+i*.50,2.34,.60),(.045,.062,.045),'gemma',7,False) for i in range(5)]; return P,4200
# ------------------------------------------------------------ cappelli dei nemici (base nell'origine, larghi .5)
def cappello1():
    P=Pezzo('cappello1'); P.add(tornio([(.24,0),(.235,.03),(.10,.40),(.004,.66)],16),'stoffa'); [P.add(tornio([(lerp(.24,.004,t)+.006,.66*t-.02),(lerp(.24,.004,t+.06)+.006,.66*(t+.06)-.02)],16,tappi=False),'oro',ol=False) for t in(.18,.42,.64)]; pal(P,(0,.68,0),.075,'oro',9); P.add(toro((0,.01,0),.235,.028,'y',18,5),'bianco'); return P,330
def cappello2():
    P=Pezzo('cappello2'); P.add(tornio([(.36,0),(.37,.02),(.23,.04),(.20,.10),(.22,.44),(.21,.46),(.01,.465)],20),'stoffa2'); P.add(tornio([(.207,.08),(.212,.09),(.215,.18),(.208,.19)],20,tappi=False),'oro',ol=False); coccarda(P,(.12,.15,.18),.085,'stoffa',euler(0,.6,0)); return P,1100
def cappello3():
    """cerchietto con due stelle a molla"""
    P=Pezzo('cappello3'); P.add(toro((0,-.06,0),.22,.022,'z',18,5,arco=PI,da=-PI/2),'oro')
    for s in(-1,1): P.add(tubo([(s*.10,.14,0),(s*.17,.26,.02),(s*.13,.36,0),(s*.20,.46,.02)],[.013]*4,5,10),'acciaio2'); q=[(math.sin(TAU*j/10)*(.13 if j%2==0 else .058),math.cos(TAU*j/10)*(.13 if j%2==0 else .058)) for j in range(10)][::-1]; P.add(piastra(q,.05,.01,'xy'),'gemma'); sposta(P,(s*.21,.56,.02))
    return P,330
def lenticchia():
    P=Pezzo('lenticchia'); P.add(sfera((0,0,0),(.17,.17,.075),14,8),'oro'); P.add(toro((0,0,0),.155,.022,'z',16,5),'pelle'); return P,240
def razzo():
    P=Pezzo('razzo'); razzo_(P,(0,-.25,0),None,1.15,'stoffa'); return P,420
# ------------------------------------------------------------ l'Anno Vecchio (sul telaio dello stregone)
def v_veste():
    P=Pezzo('v_veste'); W,F=tornio([(.17,.14),(.20,-.05),(.27,-.35),(.36,-.66),(.44,-.90),(.40,-.92)],24); W=W.copy(); a=np.arctan2(W[:,0],W[:,2]); k=1+.05*np.sin(a*8)*np.clip(-W[:,1],0,1); W[:,0]*=k; W[:,2]*=k; P.add((W,F),'stoffa2'); P.add(tornio([(.385,-.76),(.405,-.80),(.43,-.89)],24,tappi=False),'oro',ol=False); P.add(tornio([(.185,.03),(.215,.05),(.215,.10),(.185,.12)],20,tappi=False),'cuoio'); P.add(B((0,.075,.21),(.09,.09,.03),.01),'oro')
    for i in range(6): a=.6+i*TAU/6; q=[(math.sin(TAU*j/10)*(.055 if j%2==0 else .025),math.cos(TAU*j/10)*(.055 if j%2==0 else .025)) for j in range(10)][::-1]; r=.30+.06*(i%2); P.add(muovi(piastra(q,.012,.002,'xy'),euler(-.25,0,0),(0,0,0)),'gemma',ol=False); w=P.p[-1]; P.p[-1]=((w[0]@rotm((0,1,0),a).T)+np.array((math.sin(a)*r*1.10,-.42-.16*(i%2),math.cos(a)*r*1.10)),)+w[1:]
    return P,1000
def v_busto():
    P=Pezzo('v_busto'); P.add(scolpisci([sfera((0,.16,.03),(.20,.20,.17)),sfera((0,.40,-.02),(.215,.20,.155)),sfera((0,.55,-.03),(.17,.10,.12))],.02,560,3),'stoffa2'); P.add(rumore(tornio([(.13,.50),(.24,.54),(.25,.62),(.13,.66)],16,sz=.85,c=(0,0,-.02)),.012,9),'bianco')
    pts=[(.185,.52,.09),(.10,.36,.165),(-.02,.18,.205),(-.15,.02,.15)]; P.add(tubo(pts,[.075]*4,8,16,flat=.22),'stoffa'); 
    return P,1000
def v_testa():
    """vecchio dalla barba lunghissima, cuffia da notte e sopracciglia arrabbiate"""
    P=Pezzo('v_testa'); P.add(sfera((0,.10,0),(.145,.17,.150),16,11),'pelle'); P.add(muovi(sfera((0,0,0),(.040,.045,.055),9,6),None,(0,.085,.165)),'bocca')
    for s in(-1,1): pal(P,(s*.056,.135,.130),(.028,.026,.018),'bianco',8,False); pal(P,(s*.053,.133,.146),(.013,.015,.008),'scuro',6,False); P.add(muovi(rumore(sfera((0,0,0),(.055,.020,.024),8,5),.008,14),euler(0,0,s*.38),(s*.060,.182,.140)),'bianco'); pal(P,(s*.150,.09,0),(.028,.045,.035),'pelle',7); P.add(tubo([(s*.01,.045,.172),(s*.08,.03,.168),(s*.14,.055,.12)],[.022,.026,.006],7,8),'bianco')
    P.add(rumore(tubo([(0,.02,.10),(0,-.12,.17),(.02,-.34,.20),(-.02,-.58,.17),(.03,-.74,.19)],[.115,.125,.105,.065,.008],11,20,flat=.62),.012,9),'bianco'); [P.add(tubo([(s*.12,.05,.04),(s*.13,-.10,.10),(s*.08,-.30,.16),(s*.05,-.44,.17)],[.035,.050,.040,.006],7,10),'bianco') for s in(-1,1)]
    P.add(tornio([(.155,.175),(.175,.19),(.170,.235),(.150,.245)],18),'bianco'); P.add(tubo([(0,.22,0),(.03,.36,-.03),(.15,.44,-.07),(.27,.36,-.08),(.31,.20,-.06)],[.150,.125,.085,.050,.022],11,20),'stoffa2'); pal(P,(.315,.15,-.055),.055,'oro',9); return P,1700
def v_braccio():
    P=Pezzo('v_braccio'); P.add(scolpisci([sfera((0,0,0),(.095,.09,.095)),tubo([(0,-.02,0),(0,-.33,0)],[.080,.075],9)],.016,280,2),'stoffa2'); return P,300
def v_avamb():
    P=Pezzo('v_avamb'); P.add(tubo([(0,.02,0),(0,-.14,0),(0,-.26,0)],[.070,.090,.125],11),'stoffa2'); P.add(tornio([(.118,-.29),(.135,-.27),(.130,-.23),(.112,-.24)],14,tappi=False),'oro'); P.add(scolpisci([sfera((0,-.31,0),(.045,.055,.04)),sfera((0,-.36,.01),(.042,.04,.036))],.012,140,2),'pelle'); return P,360
def v_bastone():
    """bastone con la clessidra quasi vuota"""
    P=Pezzo('v_bastone'); P.add(rumore(tubo([(0,-.90,0),(.02,-.3,0),(-.02,.4,0),(0,1.16,0)],[.030,.034,.032,.036],8,20),.006,8),'cuoio2')
    for y in(1.18,1.66): P.add(tornio([(.13,y),(.15,y+.015),(.15,y+.045),(.13,y+.06)],14),'oro')
    [cil(P,(math.sin(a)*.125,1.22,math.cos(a)*.125),(math.sin(a)*.125,1.68,math.cos(a)*.125),.013,'oro',5) for a in(.5,2.6,4.7)]; P.add(tornio([(.10,1.23),(.105,1.28),(.025,1.45),(.105,1.62),(.10,1.67)],14),'iride'); P.add(tornio([(.108,1.235),(.110,1.27),(.04,1.36),(.01,1.38)],12),'gemma',ol=False); P.add(sfera((0,1.80,0),(.055,.06,.055),9,6),'oro'); return P,760
# ------------------------------------------------------------ l'Anno Nuovo: un bimbo col cilindro (alto 1)
def b_corpo():
    P=Pezzo('b_corpo'); P.add(scolpisci([sfera((0,.26,0),(.20,.19,.17)),sfera((0,.44,0),(.165,.15,.14))],.018,460,3),'pelle'); P.add(rumore(tornio([(.10,.05),(.205,.12),(.222,.24),(.200,.31),(.17,.32)],16,sz=.90),.008,7),'bianco'); pal(P,(0,.27,.200),.030,'oro',7)
    for s in(-1,1): P.add(tubo([(s*.10,.12,.02),(s*.13,.05,.05),(s*.13,.02,.10)],[.075,.066,.050],8,7),'pelle'); P.add(sfera((s*.13,.030,.13),(.055,.035,.075),8,5),'pelle')
    P.add(tubo([(.15,.50,.05),(.06,.42,.135),(-.07,.32,.170),(-.17,.22,.12)],[.060]*4,8,14,flat=.22),'stoffa'); return P,900
def b_testa():
    P=Pezzo('b_testa'); P.add(sfera((0,.17,0),(.215,.205,.195),18,12),'pelle'); [pal(P,(s*.145,.10,.135),(.040,.030,.020),'bocca',7,False) for s in(-1,1)]; [pal(P,(s*.078,.175,.180),(.030,.042,.018),'scuro',8,False) for s in(-1,1)]; [pal(P,(s*.078+.010,.192,.197),(.010,.012,.005),'bianco',5,False) for s in(-1,1)]
    P.add(tubo([(-.06,.092,.178),(0,.070,.192),(.06,.092,.178)],[.010,.014,.010],5,6),'stoffa',ol=False); pal(P,(0,.130,.198),(.024,.020,.018),'bocca',7,False); [pal(P,(s*.213,.15,0),(.030,.045,.035),'pelle',7) for s in(-1,1)]; P.add(tubo([(0,.34,.12),(.05,.33,.19),(.00,.29,.205)],[.022,.018,.004],6,7),'cuoio2')
    G(P,lambda Q:Q.p.extend(cappello2()[0].p),euler(-.08,0,-.20),(.045,.325,-.01),.72); return P,1300
def b_braccio():
    P=Pezzo('b_braccio'); P.add(tubo([(0,0,0),(0,-.11,.01),(0,-.21,.02)],[.056,.052,.038],8,7),'pelle'); P.add(sfera((0,-.245,.022),(.048,.045,.040),8,6),'pelle'); return P,170
FESTE=dict(festone=festone,lanterna=lanterna_f,palloncini=palloncini,tavolata=tavolata,cassarazzi=cassarazzi,bottigliona=bottigliona,orologio=orologio_f,contatore=contatore,bancofesta=bancofesta,cappello1=cappello1,cappello2=cappello2,cappello3=cappello3,lenticchia=lenticchia,razzo=razzo,v_veste=v_veste,v_busto=v_busto,v_testa=v_testa,v_braccio=v_braccio,v_avamb=v_avamb,v_bastone=v_bastone,b_corpo=b_corpo,b_testa=b_testa,b_braccio=b_braccio)
PAL_FESTE=dict(stoffa=0xd02a3c,stoffa2=0x2c3470,stoffa3=0xf078b0,oro=0xf2c04a,pelle=0xe8b48c,bocca=0xd8705c,iride=0x3fa8d8,gemma=0xffd98a,cuoio=0x5a3422,cuoio2=0x9a6236,bianco=0xf8f2e6,lana=0xe8dcc4,osso=0xe6d8b8,pelo=0x2f5a3a,acciaio2=0x4a4456,scuro=0x1a1420)
