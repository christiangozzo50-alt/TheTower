"""LA FONDERIA (piani 111-120): arredi, bocche di colata, Crogiolo, Tizzone e l'Altoforno, un pezzo per snodo.
Le figure sono quelle scelte nelle proposte (ferro_proposte: crogiolo B, tizzone C, guardiano C). Stesse misure e colori di ferro.py.
→ python3 cuoci_ferro.py <cartella> fonderia FONDERIA fonderia, poi strumenti/comprimi-modelli.mjs"""
from ferro import *
import random
t=tubo; to=tornio; sf=sfera; sc=scatola; tr=toro; mv=muovi; eu=euler
def bull(P,pts,r=.03,s='oro'): [P.add(sf(p,r,6,4),s,ol=False) for p in pts]
def arto(P,pts,r,s,sn='oro'):
    for i in range(len(pts)-1): P.add(t([pts[i],pts[i+1]],[r[i],r[i+1]],9),s)
    for p,q in zip(pts[1:-1],r[1:-1]): P.add(sf(p,1.35*q,9,6),sn)
def occhi(P,c,d,r,slot='gemma',b='acciaio2'):
    for s in (-1,1):
        R=base(V3(s*.18,0,1)); o=(c[0]+s*d,c[1],c[2]); P.add(mv(to([(r*1.25,-r*.4),(r*1.3,r*.1),(r*1.0,r*.35)],14,asse='z'),R,o),b); P.add(mv(sf((0,0,r*.12),(r*.95,r*.95,r*.5),11,7),R,o),slot,ol=False)
def denti(P,c,R,n,h,r,arco=2.2,giu=1,slot='osso',incl=.25):
    for a in np.linspace(-arco/2,arco/2,n): d=V3(math.sin(a),0,math.cos(a)); p=V3(*c)+d*R; P.add(t([p,p+V3(0,-h*giu,0)+d*h*incl],[r,.002],6),slot)
def carbone(P,pts,seme=1,s='scuro'):
    rr=random.Random(seme)
    for c,r in pts:
        W,F=sf(c,r,8,6); W=W+np.array([[rr.uniform(-.13,.13)*(r if np.isscalar(r) else min(r)) for _ in range(3)] for _ in W]); P.add((W,F),s,ang=12)
def pistone(P,a,b,r,s='acciaio2',s2='acciaio'):
    a,b=V3(*a),V3(*b); d=(b-a)/np.linalg.norm(b-a); P.add(t([a,a+(b-a)*.55],[r,r],12),s); P.add(t([a+(b-a)*.5,b],[r*.62,r*.62],10),s2); P.add(mv(to([(r*.98,-r*.2),(r*1.2,-r*.1),(r*1.2,r*.1),(r*.98,r*.2)],14,tappi=False),base(d)@eu(PI/2),a+(b-a)*.53),'oro')
def cola(P,pts,r,n=8,k=14): P.add(t(pts,r,n,k),'gemma',ol=False)
# ------------------------------------------------------------ arredi
def forno():
    """altoforno di fondo: torre di mattoni cerchiata, bocca accesa e canna dei fumi (alto 6,4)"""
    P=Pz('forno'); prof=[(1.55,0),(1.60,.12),(1.42,.9),(1.50,1.9),(1.30,3.6),(.95,5.0),(.92,5.6),(1.05,5.7),(1.05,5.95),(.80,5.96)]; P.add(to(prof,30,sz=.62),'stoffa')
    for y,r in ((.55,1.50),(1.95,1.51),(3.0,1.37),(4.1,1.17),(5.1,.94)): P.add(to([(r-.02,-.08),(r+.06,-.06),(r+.06,.06),(r-.02,.08)],30,c=(0,y,0),sz=.62,tappi=False),'acciaio2')
    for y,r in ((1.95,1.57),(3.0,1.43)): bull(P,[(math.sin(a)*r,y,math.cos(a)*r*.62) for a in np.linspace(-1.5,1.5,11)],.04)
    P.add(piastra([(math.cos(a)*.62,math.sin(a)*.62+.95) if a>=0 else (0,0) for a in np.linspace(0,PI,13)]+[(-.62,.25),(.62,.25)],.24,.03,'xy',buchi=[[(math.cos(a)*.44,math.sin(a)*.44+.93) for a in np.linspace(0,PI,11)]+[(-.44,.36),(.44,.36)]]),'acciaio2'); P.p[-1]=(P.p[-1][0]+V3(0,0,.90),)+P.p[-1][1:]
    P.add(B((0,.82,.86),(.86,.98,.06),.01),'gemma',ol=False); [P.add(B((x,.80,.98),(.05,.92,.05),.012),'acciaio2',ol=False) for x in (-.24,0,.24)]
    P.add(to([(.78,5.90),(.004,5.98)],22,sz=.62,tappi=False),'gemma',ol=False)
    for s in (-1,1): P.add(t([(s*1.28,4.6,0),(s*1.75,4.2,.1),(s*1.75,1.2,.15),(s*1.40,.8,.2)],[.13],10,20),'stoffa3'); P.add(tr((s*1.75,2.7,.12),.15,.04,'y',14,5),'oro',ol=False)
    volantino(P,(.98,1.45,.92),.24); manometro(P,(-.95,2.35,.72),.20,.9); return P,4800
def pera_piede():
    """cavalletto del convertitore"""
    P=Pz('pera_piede')
    for s in (-1,1): P.add(piastra([(s*1.42,0),(s*1.02,0),(s*1.12,1.95),(s*1.32,1.95)] if s>0 else [(s*1.42,0),(s*1.32,1.95),(s*1.12,1.95),(s*1.02,0)],.55,.04,'xy',buchi=[]),'acciaio2'); P.add(to([(.27,-.10),(.30,0),(.27,.10)],18,asse='x',c=(s*1.22,1.92,0)),'oro'); bull(P,[(s*1.22,y,.30) for y in (.25,.8,1.35)],.045); P.add(B((s*1.22,.05,0),(.75,.10,.95),.02),'acciaio')
    P.add(to([(.36,-.05),(.44,-.04),(.44,.04),(.36,.05)],22,asse='x',c=(1.45,1.92,0)),'stoffa'); return P,1100
def pera():
    """convertitore: pancia d'acciaio e collo storto, gira attorno a x nell'origine"""
    P=Pz('pera'); P.add(to([(.30,-1.05),(.62,-.98),(.86,-.62),(.92,-.05),(.86,.42),(.60,.86),(.44,1.18),(.50,1.24),(.50,1.34),(.36,1.35)],28),'acciaio'); [P.add(to([(r-.01,-.06),(r+.05,-.05),(r+.05,.05),(r-.01,.06)],28,c=(0,y,0),tappi=False),'acciaio2') for y,r in ((-.45,.90),(0,.925),(.45,.845))]
    bull(P,[(math.sin(a)*.99,0,math.cos(a)*.99) for a in np.linspace(0,TAU,19)[:-1]],.04); P.add(t([(-1.2,0,0),(1.2,0,0)],[.13]*2,12),'acciaio2'); P.add(to([(.37,1.30),(.004,1.33)],18,tappi=False),'gemma',ol=False)
    cola(P,[(.10,1.32,.40),(.10,1.26,.53),(.10,.92,.62),(.12,.70,.80)],[.06,.06,.045,.03],7,12); return P,2000
def siviera():
    """secchia di ghisa piena, appesa alla gru: origine al gancio, pende di 2,6"""
    P=Pz('siviera'); [P.add(tr((0,-.10-.17*k,0),.075,.022,'x' if k%2 else 'z',10,5,),'acciaio',ol=False) for k in range(6)]; P.add(t([(-.62,-1.60,0),(-.60,-1.25,0),(0,-1.02,0),(.60,-1.25,0),(.62,-1.60,0)],[.05],8,20),'acciaio2'); P.add(tr((0,-1.02,0),.10,.035,'z',14,6),'oro')
    P.add(to([(.34,-2.55),(.42,-2.50),(.56,-1.62),(.64,-1.58),(.64,-1.48),(.52,-1.47)],26),'acciaio2'); [P.add(to([(r,-.04),(r+.04,-.03),(r+.04,.03),(r,.04)],26,c=(0,y,0),tappi=False),'oro') for y,r in ((-2.25,.465),(-1.85,.525))]; P.add(to([(.54,-1.54),(.004,-1.50)],22,tappi=False),'gemma',ol=False)
    [P.add(to([(.10,-.05),(.12,.05)],12,asse='x',c=(s*.62,-1.62,0)),'oro') for s in (-1,1)]; cola(P,[(.42,-1.50,.30),(.50,-1.52,.38),(.50,-1.95,.39)],[.06,.055,.02],7,10); return P,1700
def rotaia():
    """binario della gru sotto il soffitto (6 metri)"""
    P=Pz('rotaia'); P.add(B((0,0,0),(6.02,.10,.44),.02),'acciaio2'); P.add(B((0,.22,0),(6.02,.36,.10),.01),'acciaio2'); P.add(B((0,.42,0),(6.02,.09,.44),.02),'acciaio2'); [P.add(B((x,.22,0),(.10,.34,.40),.01),'acciaio') for x in (-2.4,-.8,.8,2.4)]; rivetti(P,[(x,.0,.23) for x in np.linspace(-2.8,2.8,15)],.03); return P,700
def carrello_gru():
    P=Pz('carrello_gru'); P.add(B((0,.02,0),(.70,.26,.62),.04),'stoffa'); [P.add(to([(.13,-.05),(.15,0),(.13,.05)],14,asse='z',c=(x,.22,s*.28)),'oro') for x in (-.22,.22) for s in (-1,1)]; P.add(tr((0,-.20,0),.10,.03,'z',12,6),'acciaio'); return P,420
def canale():
    """canale di colata su cavalletti, lungo 3,6: il metallo scorre da sinistra a destra"""
    P=Pz('canale'); G=np.array([[(x,1.02-.09*x+y,z) for z,y in ((-.42,.40),(-.30,-.02),(.30,-.06),(.44,.10),(.36,.10),(.24,.04),(-.22,.10),(-.32,.40),(-.42,.40))] for x in np.linspace(-1.8,1.8,8)]); W,F=griglia(G); P.add((W,F),'acciaio2')
    G=np.array([[(x,1.02-.09*x+.17-.22*z+.015*math.sin(x*9+z*7),z) for z in np.linspace(-.27,.35,5)] for x in np.linspace(-1.82,1.84,16)]); W,F=griglia(G); P.add((W,F),'gemma',ol=False)
    for x in (-1.25,1.15): y=1.0-.09*x; [P.add(t([(x,y,z*.8),(x,0,z*1.4)],[.06,.07],8),'acciaio') for z in (-.26,.26)]; P.add(B((x,y-.02,0),(.16,.12,.86),.02),'oro')
    cola(P,[(1.80,1.05,0),(1.93,.98,0),(1.97,.55,0)],[.17,.13,.09],8,10); P.add(to([(.24,0),(.34,.03),(.40,.50),(.45,.52),(.45,.58),(.36,.59)],20,c=(1.98,0,0)),'acciaio'); P.add(to([(.38,.54),(.004,.57)],18,c=(1.98,0,0),tappi=False),'gemma',ol=False); return P,1500
def lingotto(P,c,ry,s,k=1.):
    W,F=B((0,0,0),(1.05,.24,.34),.03); W=W.copy(); W[:,0]*=1-.18*(W[:,1]+.12)/.24; W[:,2]*=1-.35*(W[:,1]+.12)/.24; P.add(mv((W*k,F),eu(0,ry,0),c),s,ol=s!='gemma')
def lingotti():
    """catasta di lingotti: quelli in alto sono ancora caldi"""
    P=Pz('lingotti'); P.add(B((0,.05,0),(1.55,.10,1.0),.02),'cuoio2')
    for i in range(3): lingotto(P,(0,.23,-.32+.32*i),.02*i,'acciaio')
    for i in range(3): lingotto(P,(-.36+.36*i,.48,0),PI/2+.03,'acciaio2',.92)
    for i in range(2): lingotto(P,(.02,.72,-.18+.34*i),-.04+.08*i,'gemma')
    return P,560
def stampi():
    """cassa di sabbia con due forme appena colate: un ingranaggio e un'ancora di binario"""
    P=Pz('stampi'); P.add(B((0,.30,0),(1.75,.60,1.05),.03),'cuoio2'); P.add(B((0,.60,0),(1.60,.05,.90),.01),'cuoio'); [P.add(B((s*.88,.32,0),(.06,.50,.30),.01),'acciaio2') for s in (-1,1)]
    pts=[]
    for i in range(9):
        for d,q in ((-.30,.78),(-.19,1.),(.19,1.),(.30,.78)): a=TAU*(i+d)/9; pts.append((math.cos(a)*q*.33,math.sin(a)*q*.33))
    W,F=piastra(pts,.03,.004,'xy',buchi=[[(math.cos(TAU*k/9)*.11,math.sin(TAU*k/9)*.11) for k in range(9)]]); P.add(mv((W,F),eu(-PI/2),(-.40,.632,0)),'gemma',ol=False); P.add(B((.40,.632,0),(.15,.03,.66),.005),'gemma',ol=False); P.add(B((.40,.632,.27),(.52,.03,.13),.005),'gemma',ol=False); P.add(B((.40,.632,-.27),(.36,.03,.13),.005),'gemma',ol=False); return P,700
def carbonaia():
    """mucchio di carbone con la carriola e un badile piantato"""
    P=Pz('carbonaia'); rr=random.Random(5); carbone(P,[((-.35+rr.uniform(-.6,.6),.12+.05*k,rr.uniform(-.25,.35)),rr.uniform(.18,.27)) for k in range(9)]+[((-.35,.45,0),.30),((-.15,.62,.05),.20),((-.60,.40,.1),.22)],5); carbone(P,[((.10,.36,.34),.09),((-.55,.52,.25),.08)],3,'gemma')
    P.add(t([(-.62,.35,.10),(-.95,1.55,-.22)],[.035,.035],8),'pelo'); P.add(t([(-1.06,1.58,-.24),(-.84,1.52,-.21)],[.03,.03],7),'pelo')
    G=[(.62,.30),(1.45,.30),(1.62,.80),(.45,.80)]; P.add(piastra(G,.72,.03,'xy'),'stoffa2'); P.add(B((1.04,.79,0),(1.04,.05,.62),.01),'scuro',ol=False); carbone(P,[((.80,.84,.05),.16),((1.12,.86,-.08),.17),((1.36,.83,.10),.13)],9); P.add(to([(.10,-.05),(.21,-.04),(.21,.04),(.10,.05)],16,asse='z',c=(.62,.21,0)),'acciaio2'); [P.add(t([(1.45,.45,z),(2.02,.68,z)],[.03,.03],6),'pelo') for z in (-.26,.26)]; [P.add(t([(1.40,.32,z),(1.46,0,z)],[.03,.03],6),'acciaio2') for z in (-.24,.24)]; return P,1500
def attrezzi():
    """rastrelliera al muro: mestoli, tenaglie, gancio"""
    P=Pz('attrezzi'); P.add(B((0,2.35,0),(2.3,.16,.10),.02),'cuoio2'); [P.add(t([(x,2.35,.05),(x,2.33,.17),(x,2.42,.19)],[.025]*3,6,8),'oro',ol=False) for x in (-.9,-.3,.3,.9)]
    P.add(t([(-.9,2.45,.15),(-.9,1.05,.13)],[.028,.028],7),'acciaio2'); P.add(to([(.05,-.18),(.17,-.08),(.20,.06),(.17,.05)],14,c=(-.9,.98,.16)),'acciaio')
    for s in (-1,1): P.add(t([(-.3+s*.05,2.42,.15),(-.3+s*.10,1.75,.14),(-.3-s*.02,1.45,.14),(-.3-s*.13,1.22,.14),(-.3-s*.02,1.02,.14)],[.024,.026,.032,.028,.012],7,16),'acciaio')
    P.add(t([(.3,2.45,.15),(.3,1.30,.13),(.3,1.12,.14),(.42,1.06,.14),(.48,1.18,.14)],[.028,.028,.028,.024,.004],7,14),'acciaio2'); P.add(t([(.9,2.45,.15),(.9,1.35,.13)],[.028,.028],7),'pelo'); P.add(B((.9,1.25,.13),(.42,.24,.22),.03),'acciaio'); return P,1000
def bocca():
    """bocca di colata sotto il soffitto: origine all'attacco, il metallo esce a -1,05"""
    P=Pz('bocca'); P.add(B((0,-.08,0),(1.5,.16,1.1),.03),'acciaio2'); rivetti(P,[(x,-.10,.56) for x in (-.6,-.2,.2,.6)],.04); P.add(to([(.30,-1.05),(.42,-1.04),(.46,-.92),(.40,-.80),(.62,-.40),(.66,-.16),(.50,-.15)],24),'acciaio'); P.add(to([(.455,-.98),(.50,-.97),(.50,-.87),(.455,-.86)],24,tappi=False),'oro'); P.add(to([(.29,-1.02),(.004,-1.0)][::-1],18,tappi=False),'gemma',ol=False)
    [P.add(t([(math.sin(a)*.70,-.12,math.cos(a)*.70*.75),(math.sin(a)*.44,-.72,math.cos(a)*.44)],[.05,.04],7),'acciaio2') for a in (.7,-.7,2.4,-2.4)]; volantino(P,(.66,-.45,.18),.17); return P,1100
def griglia_t():
    """grata di scolo nel pavimento sotto la bocca, larga 2,3"""
    P=Pz('griglia'); [P.add(B((s*1.12,.02,0),(.12,.09,1.5),.015),'acciaio2') for s in (-1,1)]; [P.add(B((0,.02,s*.70),(2.3,.09,.12),.015),'acciaio2') for s in (-1,1)]; [P.add(B((x,.015,0),(.06,.06,1.36),.01),'acciaio') for x in np.linspace(-.92,.92,10)]; P.add(B((0,.004,0),(2.1,.012,1.3),.002),'scuro',ol=False); rivetti(P,[(a*1.12,.07,b*.70) for a in (-1,1) for b in (-1,1)],.045); return P,520
# ------------------------------------------------------------ Crogiolo (B: il secchione che cammina)
def k_corpo():
    """origine al centro della bocca del secchio (y 1,00 in piedi)"""
    P=Pz('k_corpo'); d=(0,-1.0,0); q=lambda *p:tuple(V3(*p)+V3(*d))
    P.add(to([(.16,.66),(.36,.72),(.40,1.20),(.46,1.22),(.46,1.30),(.36,1.31)],24,c=d),'acciaio'); P.add(to([(.38,1.26),(.004,1.34)],20,c=d,tappi=False),'gemma',ol=False); P.add(t([q(.40,1.26,0),q(.60,1.30,0)],[.10,.06],8),'acciaio'); cola(P,[q(.52,1.30,0),q(.62,1.28,0),q(.66,1.0,0),q(.65,.74,0)],[.05,.05,.04,.01],7,14)
    P.add(to([(.385,.80),(.41,.81),(.415,.87),(.39,.88)],24,c=d,tappi=False),'oro'); occhi(P,q(0,1.04,.39),.15,.07); denti(P,q(0,.94,.02),.40,6,.10,.028,1.5,1); return P,1500
def k_manico():
    P=Pz('k_manico'); P.add(t([(-.45,0,0),(-.52,.45,0),(-.30,.77,0),(0,.87,0),(.30,.77,0),(.52,.45,0),(.45,0,0)],[.035],8,30),'acciaio2'); P.add(tr((0,.93,0),.08,.025,'z',16,6),'oro'); [P.add(sf((s*.45,0,0),.06,8,6),'oro') for s in (-1,1)]; return P,420
def k_braccio():
    P=Pz('k_braccio'); arto(P,[(0,0,0),(.32,-.13,.15),(.24,-.47,.41)],[.06,.055,.045],'acciaio2'); P.add(sf((0,0,0),.075,9,6),'oro'); c=V3(.24,-.47,.41)
    for k in range(3): a=k*2.1; P.add(t([c,c+V3(.07*math.sin(a),-.12,.04+.06*math.cos(a)),c+V3(.03*math.sin(a),-.22,.04)],[.028,.026,.004],6,8),'acciaio')
    return P,420
def k_gamba():
    P=Pz('k_gamba'); arto(P,[(0,.04,0),(.06,-.32,.10),(.04,-.62,0)],[.07,.06,.055],'acciaio2'); P.add(sc((.04,-.65,.08),(.18,.10,.34),.03),'acciaio'); return P,360
# ------------------------------------------------------------ Tizzone (C: la ruota di brace con la faccia)
def t_ruota():
    P=Pz('t_ruota'); rr=random.Random(6); carbone(P,[((math.cos(a)*.40,math.sin(a)*.40,rr.uniform(-.05,.05)),(.17,.17,.20)) for a in np.linspace(0,TAU,11)[:-1]],6); P.add(tr((0,0,0),.40,.10,'z',20,6),'gemma',ol=False)
    for k in range(11): a=TAU*k/11+.2; d=V3(math.cos(a),math.sin(a),0); n=V3(-d[1],d[0],0); P.add(t([d*.46,d*.62+n*.10,d*.74+n*.28],[.075,.05,.004],6,9),'gemma',ol=False)
    return P,900
def t_faccia():
    P=Pz('t_faccia'); carbone(P,[((0,0,0),(.33,.33,.20))],4); occhi(P,(0,.10,.20),.13,.065,b='scuro'); P.add(t([(-.17,-.10,.21),(-.06,-.18,.24),(.06,-.18,.24),(.17,-.10,.21)],[.03,.045,.045,.03],6,12),'gemma',ol=False); denti(P,(0,-.09,.0),.24,5,.06,.02,1.1); return P,520
# ------------------------------------------------------------ L'Altoforno (C). Origini: busto a 1,5 · testa a 3,10 · mascella a 1,06 · braccio alla spalla · gamba a 1,25
def fascioni(P,L,y0,n=34): [P.add(to([(r-.03,y-y0-.07),(r+.07,y-y0-.05),(r+.07,y-y0+.05),(r-.03,y-y0+.07)],n,tappi=False),'acciaio2') for r,y in L]
def h_corpo():
    P=Pz('h_corpo'); o=1.5; q=lambda x,y,z:(x,y-o,z); P.add(to([(r,y-o) for r,y in [(.70,.70),(1.10,.75),(1.25,1.0),(1.24,1.5),(1.18,1.95),(1.10,2.45),(.95,3.10),(.80,3.16)]],34),'stoffa'); fascioni(P,((1.24,1.0),(1.15,2.15),(.95,3.06)),o); bull(P,[(math.sin(a)*1.24,2.15-o,math.cos(a)*1.24) for a in np.linspace(0,TAU,19)[:-1]],.055)
    P.add(sf(q(0,1.46,.95),(.70,.50,.42),20,12),'scuro'); P.add(sf(q(0,1.42,1.03),(.58,.38,.36),18,11),'gemma',ol=False); denti(P,q(0,1.90,.55),.84,7,.42,.10,1.3,1,'acciaio')
    P.add(t([q(-.72,1.55,.98),q(-.55,1.93,1.16),q(0,2.05,1.28),q(.55,1.93,1.16),q(.72,1.55,.98)],[.09],8,20),'acciaio2'); occhi(P,q(0,2.62,1.03),.36,.21); [P.add(mv(sc((0,0,0),(.58,.12,.18),.03),eu(0,0,s*.38),q(s*.38,2.93,1.06)),'acciaio2') for s in (-1,1)]
    for s in (-1,1): P.add(t([q(s*.72,3.0,-.45),q(s*1.25,2.95,-.55),q(s*1.42,2.0,-.45),q(s*1.10,1.3,-.55)],[.15],10,20),'oro'); P.add(sf(q(s*1.02,2.45,.08),.33,14,9),'acciaio2')
    volantino(P,q(.95,2.35,.72),.20); manometro(P,q(-.86,2.38,.72),.17,.9); return P,5600
def h_testa():
    P=Pz('h_testa'); P.add(to([(.93,-.02),(.84,.35),(.70,.88),(.74,1.02),(.80,1.05),(.80,1.18),(.58,1.19)],30),'stoffa'); fascioni(P,((.76,.66),(.80,1.10)),0,30); P.add(to([(.62,1.12),(.004,1.22)],20,tappi=False),'gemma',ol=False); bull(P,[(math.sin(a)*.84,.66,math.cos(a)*.84) for a in np.linspace(0,TAU,13)[:-1]],.045)
    for a in np.linspace(0,TAU,8)[:-1]: d=V3(math.sin(a),0,math.cos(a)); P.add(t([d*.80+V3(0,1.10,0),d*.90+V3(0,1.36,0)],[.10,.004],6),'oro')
    return P,1500
def h_mascella():
    P=Pz('h_mascella'); P.add(t([(-.72,.42,-.08),(-.62,.04,.10),(0,-.10,.24),(.62,.04,.10),(.72,.42,-.08)],[.12],9,22),'acciaio2'); denti(P,(0,0,-.55),.84,6,.38,.10,1.2,-1,'acciaio'); return P,620
def h_braccio():
    P=Pz('h_braccio'); P.add(sf((0,0,0),.40,14,9),'oro'); pistone(P,(0,-.10,0),(.30,-.78,.10),.24); P.add(sf((.30,-.80,.10),.31,14,9),'oro'); pistone(P,(.30,-.85,.12),(.22,-1.45,.22),.22); P.add(t([(.10,-.18,-.24),(.46,-.75,-.20),(.36,-1.35,-.02)],[.06]*3,8,14),'stoffa3',ol=False)
    c=V3(.20,-1.72,.28); r=.40; P.add(sc(c,(r*1.65,r*1.45,r*1.6),r*.3),'acciaio2'); P.add(to([(.34,-.08),(.40,-.05),(.40,.05),(.34,.08)],18,c=(.22,-1.42,.22),tappi=False),'oro'); rivetti(P,[tuple(c+V3(x*r*.6,.10,r*.82)) for x in (-1,0,1)],.05)
    for k in range(4): x=c[0]+(k-1.5)*r*.42; P.add(t([(x,c[1]-r*.45,c[2]+r*.35),(x,c[1]-r*1.15,c[2]+r*.80),(x,c[1]-r*1.55,c[2]+r*.25)],[r*.23,r*.22,r*.14],8,10),'acciaio')
    P.add(t([(c[0]-r*.75,c[1],c[2]+r*.4),(c[0]-r*1.0,c[1]-r*.6,c[2]+r*.8),(c[0]-r*.6,c[1]-r*1.1,c[2]+r*.8)],[r*.23,r*.20,r*.12],8,10),'acciaio'); P.add(B(tuple(c+V3(0,.02,r*.80)),(.34,.16,.03),.01),'gemma',ol=False); return P,2400
def h_gamba():
    P=Pz('h_gamba'); P.add(sf((0,-.28,0),.33,14,9),'oro'); pistone(P,(0,-.35,0),(.06,-1.02,.06),.29); P.add(sc((.08,-1.12,.18),(.82,.27,1.15),.08),'acciaio2'); P.add(sc((.08,-1.06,.62),(.68,.18,.28),.05),'oro'); return P,1000
FONDERIA={f.__name__:f for f in (forno,pera_piede,pera,siviera,rotaia,carrello_gru,canale,lingotti,stampi,carbonaia,attrezzi,bocca,k_corpo,k_manico,k_braccio,k_gamba,t_ruota,t_faccia,h_corpo,h_testa,h_mascella,h_braccio,h_gamba)}; FONDERIA['griglia']=griglia_t
PAL_FONDERIA=dict(PAL_FERRO,stoffa=0x7a4438,acciaio2=0x3c3638,acciaio=0x7a6a62,gemma=0xff8a2a,oro=0xb8823a,scuro=0x262022,osso=0xd8cdb2,pelo=0x7a5838)
