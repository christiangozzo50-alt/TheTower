"""La Filanda (piani 101-110): telai, filatoi, trasmissioni, porta, lampade, orologio marcatempo, stufa, caldaia maledetta, gabbia da montacarichi.
Stesse misure e colori di ferro.py. → eroi/c_filanda-4.bin (cuoci_filanda.py)"""
from ferro import *
def rocca(P,c,r,h,slot,n=14):
    P.add(tornio([(r*1.1,0),(r*1.15,.01),(r*1.1,h*.07),(r*.45,h*.09),(r*.45,h*.91),(r*1.0,h*.93),(r*1.05,h*.99),(r*.95,h)],n,c=c),'cuoio2'); P.add(tornio([(r*.5,h*.09),(r*.98,h*.17),(r,h*.5),(r*.92,h*.83),(r*.5,h*.91)],n,c=c,tappi=False),slot,ol=False)
def telaio():
    """telaio meccanico, largo 3,4: la cassa battente e i licci sono pezzi a parte"""
    P=Pz('telaio')
    for s in (-1,1):
        P.add(piastra([(s*1.62,0),(s*1.30,0),(s*1.36,.9),(s*1.30,1.5),(s*1.42,2.5),(s*1.58,2.5),(s*1.66,1.4)],1.0,.03,'xy',buchi=[[(s*1.57,.35),(s*1.42,.35),(s*1.44,.85),(s*1.57,.85)]]),'acciaio2'); rivetti(P,[(s*1.50,y,.53) for y in (.15,1.05,1.35,2.3)],.035); P.add(tornio([(.30,-.06),(.34,-.04),(.34,.04),(.30,.06)],22,asse='x',c=(s*1.76,1.15,.1)),'stoffa'); P.add(tornio([(.10,-.08),(.10,.08)],12,asse='x',c=(s*1.76,1.15,.1)),'oro')
    P.add(tubo([(-1.4,.75,.42),(1.4,.75,.42)],[.17,.17],16),'lana'); P.add(tubo([(-1.4,1.05,-.42),(1.4,1.05,-.42)],[.24,.24],18),'lana'); P.add(tubo([(-1.45,1.05,-.42),(-1.36,1.05,-.42)],[.34,.34],18),'acciaio2'); P.add(tubo([(1.36,1.05,-.42),(1.45,1.05,-.42)],[.34,.34],18),'acciaio2')
    P.add(B((0,2.50,0),(3.1,.14,.5),.03),'acciaio2'); P.add(tubo([(-1.45,1.28,.50),(1.45,1.28,.50)],[.07,.07],10),'cuoio2')
    # la stoffa che scende sul davanti, a righe
    for k in range(9): x=-1.12+k*.28; P.add(B((x,1.02,.53),(.275,.56,.02),.004),['stoffa','lana','stoffa2'][k%3],ol=False)
    G=np.array([[(x,1.29,.48),(x,1.30,0.),(x,1.24,-.40)] for x in (-1.26,1.26)]); W,F=griglia(G); P.add((np.vstack([W,W-V3(0,.02,0)]),F+[tuple(i+6 for i in f[::-1]) for f in F]),'lana',ol=False)
    P.add(tubo([(1.2,2.55,0),(1.2,3.2,-.1)],[.05,.05],8),'acciaio'); manometro(P,(-1.50,1.95,.50),.13,.4); return P,3600
def licci():
    """i due quadri che salgono e scendono"""
    P=Pz('licci')
    for z in (-.06,.06): P.add(B((0,.42,z),(2.5,.07,.05),.01),'cuoio2'); P.add(B((0,-.42,z),(2.5,.07,.05),.01),'cuoio2')
    for k in range(17): P.add(tubo([(-1.15+k*.144,-.40,0),(-1.15+k*.144,.40,0)],[.011]*2,4),'acciaio',ol=False)
    return P,900
def navetta():
    P=Pz('navetta'); P.add(tubo([(-.30,0,0),(-.16,.0,0),(.16,0,0),(.30,0,0)],[.005,.06,.06,.005],8,12,flat=.75,su=(0,1,0)),'cuoio'); P.add(tubo([(-.12,.05,0),(.12,.05,0)],[.03,.03],7),'stoffa',ol=False); return P,260
def filatoio():
    """rastrelliera di rocche su due piani"""
    P=Pz('filatoio')
    for s in (-1,1): P.add(piastra([(s*1.50,0),(s*1.24,0),(s*1.32,.5),(s*1.32,2.3),(s*1.48,2.3)],.60,.03,'xy'),'acciaio2'); rivetti(P,[(s*1.41,y,.33) for y in (.2,.9,1.6,2.15)],.032)
    for y in (.50,1.42): P.add(B((0,y,.02),(2.7,.10,.50),.02),'acciaio2'); P.add(B((0,y+.07,.02),(2.72,.04,.54),.01),'oro',ol=False)
    P.add(B((0,2.24,0),(2.9,.12,.30),.02),'cuoio2'); c=['stoffa','lana','stoffa2','stoffa3']
    for r,y in enumerate((.60,1.52)):
        for k in range(8): x=-1.10+k*.314; rocca(P,(x,y,.06),.115,.46,c[(k+r*2)//2%4]); P.add(tubo([(x,y+.46,.06),(x,y+.62,.02),(x*.98,y+.78 if r else y+.80,-.02)],[.008]*3,4),'lana',ol=False)
    return P,4200
def cesta():
    P=Pz('cesta'); P.add(tornio([(.30,0),(.34,.02),(.44,.50),(.47,.52),(.47,.57),(.42,.58),(.40,.50)],18,tappi=False),'cuoio2'); P.add(tornio([(.01,.02),(.32,.02)],16,tappi=False),'cuoio')
    for y in (.14,.28,.42): P.add(toro((0,y,0),.335+y*.22,.016,'y',18,5),'cuoio',ol=False)
    rr=random.Random(3); c=['stoffa','lana','stoffa2','stoffa3','stoffa']
    for k in range(7): a=TAU*k/6; r=.22 if k<6 else 0; P.add(muovi(tubo([(0,-.16,0),(0,.16,0)],[.10,.10],9),euler(rr.uniform(-.9,.9),0,rr.uniform(-1.2,1.2)),(math.sin(a)*r,.56+.06*(k==6),math.cos(a)*r)),c[k%5])
    return P,1300
def rotoli():
    """rotoli di stoffa accatastati"""
    P=Pz('rotoli'); c=['stoffa2','stoffa','lana','stoffa3','stoffa']
    for (x,y,z),s in zip(((-.42,.21,0),(.02,.21,.04),(.46,.21,-.03),(-.20,.57,0),(.24,.57,.02)),c): P.add(tubo([(x,y,z-.55),(x,y,z+.55)],[.205,.205],14),s); P.add(tornio([(.05,.551),(.10,.553),(.10,.556),(.05,.558)],10,asse='z',c=(x,y,z),tappi=False),'cuoio',ol=False); P.add(tornio([(.13,.552),(.145,.557),(.16,.552)],12,asse='z',c=(x,y,z),tappi=False),'scuro',ol=False)
    P.add(B((0,.0,.0),(1.4,.05,.9),.01),'cuoio2'); return P,1300
def albero():
    """trasmissione: un tratto di albero con i supporti (6 metri)"""
    P=Pz('albero'); P.add(tubo([(-3.0,0,0),(3.0,0,0)],[.06,.06],10),'acciaio')
    for x in (-2.2,2.2): P.add(tubo([(x,0,0),(x,.55,-.12),(x,.75,-.12)],[.07,.06,.10],8),'acciaio2'); P.add(tornio([(.13,-.07),(.15,0),(.13,.07)],14,asse='x',c=(x,0,0)),'acciaio2'); rivetti(P,[(x,0,.14)],.03)
    return P,620
def puleggia():
    P=Pz('puleggia'); P.add(tornio([(.48,-.12),(.52,-.11),(.50,0),(.52,.11),(.48,.12)],26,asse='x',tappi=False),'acciaio2')
    for k in range(3): a=PI*k/3; P.add(tubo([(0,math.cos(a)*.48,math.sin(a)*.48),(0,-math.cos(a)*.48,-math.sin(a)*.48)],[.045]*2,7),'stoffa')
    P.add(tornio([(.12,-.14),(.12,.14)],14,asse='x'),'oro'); return P,760
def cinghia():
    """cinghia di cuoio incrociata, alta 1 (si allunga in y)"""
    P=Pz('cinghia'); 
    for s in (-1,1): P.add(B((0,.5,s*.40),(.17,1.0,.03),.008),'cuoio')
    return P,60
def porta():
    """ingresso: arco di mattoni, telaio di ferro, due lanterne a gabbia"""
    P=Pz('porta')
    for s in (-1,1):
        P.add(B((s*1.12,1.40,0),(.36,2.80,.50),.03),'acciaio2'); rivetti(P,[(s*1.12,y,.27) for y in (.25,.75,1.25,1.75,2.25,2.65)],.045); P.add(B((s*1.12,.10,.02),(.50,.20,.62),.03),'acciaio')
        P.add(tubo([(s*1.22,2.28,.20),(s*1.62,2.34,.30),(s*1.66,2.20,.34)],[.035]*3,7,10),'acciaio2'); c=(s*1.66,1.62,.34); P.add(tornio([(.02,.60),(.10,.56),(.17,.46),(.15,.44)],10,c=c),'acciaio2'); P.add(tornio([(.11,.05),(.13,.12),(.13,.38),(.11,.45)],10,c=c),'gemma',ol=False); P.add(tornio([(.13,.0),(.15,.03),(.12,.07)],10,c=c),'acciaio2')
        for k in range(5): a=TAU*k/5; P.add(tubo([(c[0]+math.sin(a)*.145,c[1]+.04,c[2]+math.cos(a)*.145),(c[0]+math.sin(a)*.150,c[1]+.46,c[2]+math.cos(a)*.150)],[.012]*2,4),'acciaio2',ol=False)
    for k in range(13):
        a=PI*(k+.5)/13; R_=euler(0,0,a-PI/2); P.add(muovi(B((0,0,0),(.27,.36,.46),.025),R_,(math.cos(a)*1.14,2.80+math.sin(a)*1.14,0)),'osso' if k%2 else 'stoffa3')
    P.add(B((0,4.06,.14),(.40,.46,.34),.03),'acciaio2'); P.add(ingr_(12,.17,.08),'oro'); W,F,*q=P.p[-1]; P.p[-1]=(W+V3(0,4.06,.34),F,*q)
    return P,3400
def ingr_(n,r,sp):
    pts=[]
    for i in range(n):
        for d,q in ((-.3,.82),(-.18,1.),(.18,1.),(.3,.82)): a=TAU*(i+d)/n; pts.append((math.cos(a)*q*r,math.sin(a)*q*r))
    return piastra(pts,sp,sp*.1,'xy',buchi=[[(math.cos(TAU*k/10)*r*.35,math.sin(TAU*k/10)*r*.35) for k in range(10)]])
def anta():
    """battente di lamiera, cardine in x=0"""
    P=Pz('anta'); P.add(B((.89,1.35,0),(1.78,2.66,.08),.015),'acciaio2')
    for y in (.12,.95,1.78,2.58): P.add(B((.89,y,.05),(1.74,.12,.05),.01),'acciaio'); rivetti(P,[(x,y,.08) for x in (.12,.5,.89,1.28,1.66)],.028)
    for a,b in (((.10,.18),(1.68,.90)),((.10,1.01),(1.68,1.73)),((.10,1.84),(1.68,2.52))): P.add(tubo([(a[0],a[1],.05),(b[0],b[1],.05)],[.035]*2,6),'acciaio',ol=False)
    volantino(P,(1.42,1.36,.16),.17); return P,1500
def lampada():
    """lampada industriale sospesa: traversa, quattro paralumi smaltati. Origine al centro della traversa"""
    P=Pz('lampada'); P.add(B((0,0,0),(2.1,.13,.16),.02),'acciaio2'); P.add(B((0,0,0),(.16,.13,1.1),.02),'acciaio2'); P.add(tubo([(0,.05,0),(0,.40,0)],[.06,.04],9),'acciaio2'); P.add(tornio([(.12,.06),(.14,.10),(.08,.20)],12),'oro')
    for x,z in ((-.95,0),(.95,0),(0,.48),(0,-.48)): c=(x,-.34,z); P.add(tubo([(x,0,z),(x,-.14,z)],[.03,.03],7),'acciaio2'); P.add(tornio([(.04,.24),(.09,.20),(.11,.12),(.30,-.02),(.31,-.04),(.28,-.03),(.10,.09)],16,c=c,tappi=False),'stoffa2'); P.add(sfera((x,-.36,z),(.09,.11,.09),9,7),'gemma',ol=False)
    P.add(tubo([(-.95,.07,0),(0,.38,0),(.95,.07,0)],[.018]*3,5,12),'acciaio',ol=False); return P,2200
def marcatempo():
    """l'orologio della fabbrica: un armadio con quadrante e sirena. Il quadrante è a y 3,05"""
    P=Pz('marcatempo'); P.add(B((0,.14,0),(1.7,.28,.95),.03),'acciaio2'); P.add(B((0,1.15,0),(1.40,1.80,.74),.04),'cuoio'); P.add(B((0,1.15,.37),(1.05,1.40,.04),.02),'cuoio2')
    for s in (-1,1): P.add(B((s*.64,1.15,.36),(.14,1.80,.10),.015),'acciaio2'); rivetti(P,[(s*.64,y,.42) for y in (.45,.95,1.45,1.9)],.032); P.add(tubo([(s*.62,2.05,0),(s*.80,2.5,0),(s*.70,2.95,0)],[.07,.06,.07],8,12),'acciaio2')
    P.add(B((0,1.05,.42),(.50,.07,.10),.01),'oro'); P.add(B((0,1.32,.40),(.30,.40,.05),.01),'lana',ol=False)
    for k in range(4): P.add(B((0,1.20+k*.08,.43),(.22,.02,.02),.003),'scuro',ol=False)
    P.add(tornio([(1.02,-.18),(1.12,-.14),(1.12,.16),(1.02,.22),(.97,.14)],36,asse='z',c=(0,3.05,.05),tappi=False),'oro'); P.add(tornio([(.01,-.16),(1.05,-.15)],30,asse='z',c=(0,3.05,.05),tappi=False),'acciaio2'); P.add(tornio([(1.0,.12),(.01,.125)],34,asse='z',c=(0,3.05,.05),tappi=False),'lana',ol=False)
    for k in range(12): a=TAU*k/12; P.add(muovi(B((0,.82,.18),(.07 if k%3 else .11,.20,.02),.004),euler(0,0,-a),(0,3.05,0)),'scuro',ol=False)
    # sirena in cima
    P.add(tornio([(.20,4.12),(.26,4.16),(.26,4.22),(.12,4.30)],16),'acciaio2'); P.add(tubo([(0,4.3,0),(.0,4.50,.06),(.02,4.58,.26)],[.06,.07,.10],9,10),'oro'); P.add(tornio([(.10,0),(.16,.18),(.28,.30),(.29,.32),(.25,.30),(.10,.10)],18,asse='z',c=(.02,4.60,.24),tappi=False),'oro'); return P,4200
def sfera_rossa(): return None
def lancetta():
    """lancetta del marcatempo, perno nell'origine, punta verso +y"""
    P=Pz('lancetta'); P.add(piastra([(-.05,-.22),(.05,-.22),(.045,.55),(.10,.60),(0,.86),(-.10,.60),(-.045,.55)],.035,.006,'xy'),'stoffa'); P.add(tornio([(.11,-.01),(.11,.05),(.04,.07)],16,asse='z'),'oro'); return P,200
def fetta(): return None
def stufa():
    """stufa di ghisa da accendere (piano buio)"""
    P=Pz('stufa'); P.add(tornio([(.42,.30),(.50,.36),(.52,1.0),(.46,1.14),(.36,1.18)],22),'acciaio2')
    for a in (.8,-.8,2.4,-2.4): P.add(tubo([(math.sin(a)*.36,.36,math.cos(a)*.36),(math.sin(a)*.50,.18,math.cos(a)*.50),(math.sin(a)*.46,.02,math.cos(a)*.46)],[.05,.05,.07],7,9),'acciaio2')
    fascia(P,.51,.50,.06,.02,22,'oro'); fascia(P,.51,.94,.06,.02,22,'oro'); P.add(tornio([(.22,0),(.25,.03),(.22,.08)],18,asse='z',c=(0,.72,.46)),'acciaio'); 
    for k in (-1,0,1): P.add(B((k*.10,.72,.55),(.03,.32,.03),.006),'acciaio2',ol=False)
    P.add(tornio([(.40,1.16),(.44,1.20),(.40,1.26),(.34,1.24)],20,tappi=False),'oro'); return P,1500
def idolo():
    """la macchina maledetta: un automa rotto inchiodato a una colonna di tubi"""
    P=Pz('idolo'); P.add(B((0,.16,0),(1.5,.32,1.1),.04),'acciaio2'); P.add(tornio([(.46,.3),(.52,.4),(.46,1.4),(.56,1.5),(.52,2.5),(.60,2.6),(.40,2.85)],20),'acciaio2')
    for s in (-1,1): P.add(tubo([(s*.42,.3,.1),(s*.80,.9,.2),(s*.70,1.9,.0),(s*.95,2.6,-.05),(s*.80,3.4,-.1)],[.10,.09,.09,.08,.02],9,30),'stoffa3'); P.add(tubo([(s*.45,2.2,.2),(s*1.05,2.35,.4),(s*1.25,1.75,.6)],[.10,.09,.06],9,14),'acciaio'); P.add(sfera((s*1.05,2.35,.4),.13,10,7),'oro')
    P.add(tornio([(.30,2.75),(.42,2.85),(.44,3.25),(.34,3.50),(.10,3.60)],20),'acciaio'); 
    for s in (-1,1): P.add(tornio([(.11,0),(.12,.04),(.09,.07)],12,asse='z',c=(s*.17,3.10,.38)),'acciaio2'); P.add(sfera((s*.17,3.10,.42),(.08,.08,.05),9,6),'gemma',ol=False)
    for k in range(5): P.add(B((-.20+k*.10,2.86,.42),(.06,.12,.05),.008),'osso',ol=False)
    for k in range(4): y=.8+k*.42; P.add(tornio([(.12,0),(.02,.02)],10,asse='z',c=(.0,y,.50),tappi=False),'gemma',ol=False); P.add(toro((0,y,.50),.13,.03,'z',14,5),'oro',ol=False)
    P.add(muovi(ingr_(12,.62,.12),euler(0,0,.2),(0,1.9,-.42)),'oro'); return P,3400
def m_base():
    """gabbia da montacarichi: pavimento"""
    P=Pz('m_base'); P.add(tornio([(1.06,0),(1.18,.03),(1.18,.16),(1.04,.22)],24),'acciaio2'); P.add(tornio([(1.0,.225),(.01,.23)],22,tappi=False),'cuoio2',ol=False); rivetti(P,[(math.sin(a)*1.19,.09,math.cos(a)*1.19) for a in np.linspace(0,TAU,13)[:-1]],.04); return P,700
def m_tetto():
    P=Pz('m_tetto'); P.add(tornio([(1.08,0),(1.18,.04),(1.16,.16),(.50,.42),(.12,.50)],24),'acciaio2'); P.add(toro((0,.06,0),1.15,.05,'y',26,6),'oro'); P.add(tornio([(.30,-.14),(.32,.06),(.28,.12),(.24,.06)],20,asse='z',c=(0,.74,0)),'stoffa'); P.add(tubo([(0,.48,0),(0,.74,0)],[.08,.07],8),'acciaio2'); rivetti(P,[(0,.74,.10)],.06); return P,1100
def m_sbarra():
    P=Pz('m_sbarra'); P.add(B((0,1.25,0),(.09,2.5,.06),.012),'acciaio2'); 
    for y in (.5,1.25,2.0): P.add(sfera((0,y,.04),(.045,.045,.03),7,5),'oro',ol=False)
    return P,160
def bidone():
    """bidone di ferro: prende il posto dei barili di legno"""
    P=Pz('bidone'); P.add(tornio([(.36,0),(.40,.02),(.40,.05),(.375,.07),(.375,.33),(.40,.355),(.375,.38),(.375,.66),(.40,.685),(.375,.71),(.375,.98),(.40,1.0),(.40,1.04),(.37,1.05),(.36,1.01),(.01,1.01)],20,tappi=False),'stoffa2')
    for y in (.035,1.02): P.add(toro((0,y,0),.395,.022,'y',20,5),'acciaio2',ol=False)
    P.add(tornio([(.07,1.01),(.07,1.05),(.02,1.06)],9,c=(.18,0,.10)),'oro',ol=False); P.add(B((0,.52,.375),(.30,.22,.02),.01),'lana',ol=False); P.add(B((0,.52,.388),(.20,.04,.01),.003),'stoffa',ol=False); return P,900
def trave():
    """capriata di ferro sotto il soffitto, 13 metri"""
    P=Pz('trave'); L=6.5
    for y in (-.36,.36): P.add(B((0,y,0),(2*L,.11,.34),.015),'acciaio2')
    n=14
    for i in range(n): x=-L+L/n+i*2*L/n; s=1 if i%2 else -1; P.add(tubo([(x-L/n,-.32*s,0),(x+L/n,.32*s,0)],[.04]*2,4),'acciaio2',ol=False)
    for i in range(0,n+1,2): x=-L+i*2*L/n; P.add(B((x*.985,0,.0),(.20,.82,.20),.015),'acciaio2'); rivetti(P,[(x*.985,y,.18) for y in (-.36,.36)],.03)
    return P,900
def portale():
    """rivestimento di ferro del cancello: due montanti, architrave, strisce di pericolo e lampada rossa (alto 6,9)"""
    P=Pz('portale')
    for z in (2.25,-2.95):
        for s in (-1,1): P.add(B((s*.40,3.2,z),(.20,6.4,.72),.02),'acciaio2')
        P.add(B((0,3.2,z),(.80,6.4,.56),.02),'acciaio2')
        for k in range(8): P.add(B((0,.35+k*.82,z),(.98,.14,.78),.015),'acciaio2'); rivetti(P,[(x,.35+k*.82,z+.41) for x in (-.36,0,.36)],.045)
        P.add(B((0,.10,z),(1.2,.24,.95),.03),'acciaio2')
    P.add(B((0,6.30,-.35),(1.16,.62,6.2),.03),'acciaio2')
    for k in range(5): P.add(muovi(B((0,0,0),(.16,.62,.03),.004),euler(0,0,-.55),(-.40+k*.20,6.30,2.77)),'stoffa3' if k%2 else 'oro',ol=False)
    for k in range(12): P.add(muovi(B((0,0,0),(.03,.58,.22),.004),euler(.55,0,0),(-.60,6.30,-3.1+k*.50)),'oro',ol=False)
    P.add(tornio([(.20,6.60),(.24,6.64),(.22,6.74),(.16,6.76)],14,c=(0,0,2.3)),'acciaio2'); P.add(sfera((0,6.86,2.3),(.16,.20,.16),12,8),'stoffa'); return P,2600
FILANDA=dict(portale=portale,bidone=bidone,trave=trave,telaio=telaio,licci=licci,navetta=navetta,filatoio=filatoio,cesta=cesta,rotoli=rotoli,albero=albero,puleggia=puleggia,cinghia=cinghia,porta=porta,anta=anta,lampada=lampada,marcatempo=marcatempo,lancetta=lancetta,stufa=stufa,idolo=idolo,m_base=m_base,m_tetto=m_tetto,m_sbarra=m_sbarra)
