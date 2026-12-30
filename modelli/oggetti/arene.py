"""Le arene del PvP (eroi/c_arene-4.bin). Origine a terra; dietro i giocatori la parete sta a z negativa, il disegno guarda +z.
Ogni arena ha: parete (modulo da ripetere), quinta (chiude ai lati), piatt (piattaforma larga 3,2: sopra a y=0), pezzo forte e arredi.
I colori sono quelli base: ogni arena li ridipinge con la sua tavolozza in 98z-arene.js."""
from lib import *
from cantina import B,asse,pietra
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,I_,fiamma,spada,ascia
from zone_b import cristallo
from luoghi import r_,muro,merli,arcodi,sagarco
def braciere(P,c,k=1.):
    P.add(tornio([(.10*k,0),(.06*k,.12*k),(.05*k,.55*k),(.10*k,.62*k),(.30*k,.78*k),(.34*k,.92*k),(.30*k,.92*k),(.22*k,.82*k)],14,c=c),'acciaio2')
    for i in range(5): a=TAU*i/5; fiamma(P,(c[0]+math.cos(a)*.12*k,c[1]+.84*k,c[2]+math.sin(a)*.12*k),1.9*k)
    fiamma(P,(c[0],c[1]+.86*k,c[2]),3.0*k)
def persona(P,x,y,z,i):
    """uno spettatore: mantello, testa, a volte braccia alzate o bandierina"""
    s=('stoffa','stoffa2','stoffa3','cuoio2','iride','lana')[i%6]; h=r_(.30,.40)
    P.add(tornio([(.17,0),(.15,h*.6),(.09,h)],7,c=(x,y,z)),s); P.add(sfera((x,y+h+.09,z+.02),(.085,.10,.09),7,5),'pelle' if i%4 else 'capelli')
    if i%5==0: [P.add(tubo([(x+q*.13,y+h*.8,z+.03),(x+q*.20,y+h+.22,z+.05)],[.04,.03],5),s,ol=False) for q in(-1,1)]
    if i%9==4: cil(P,(x+.14,y+.2,z+.05),(x+.16,y+.95,z+.05),.012,'cuoio2',4,ol=False); P.add(piastra([(x+.16,y+.95),(x+.46,y+.85),(x+.16,y+.72)],.012,.002,'xy'),'stoffa' if i%2 else 'iride',ol=False)
def capitello(P,x,y,z,r,s='lana'): P.add(tornio([(r*1.0,0),(r*1.35,.10),(r*1.35,.16),(r*1.12,.20)],14,c=(x,y,z)),s); P.add(B((x,y+.27,z),(r*3.0,.16,r*3.0),.03),s)
def colonna(P,x,z,h,r,s='lana',scan=14,y=0):
    P.add(B((x,y+.10,z),(r*3.1,.20,r*3.1),.03),s); P.add(tornio([(r*1.35,.2),(r*1.35,.30),(r*1.05,.40)],14,c=(x,y,z)),s)
    n=scan*2; Gx=np.zeros((9,n,3))
    for i in range(9):
        t=i/8; rr=r*(1-.12*t+.03*math.sin(t*PI))
        for j in range(n): a=TAU*j/n; q=rr*(1 if j%2 else .90); Gx[i,j]=(x+math.sin(a)*q,y+.38+(h-.75)*t,z+math.cos(a)*q)
    P.add(griglia(Gx,True),s); capitello(P,x,y+h-.38,z,r,s)
# ============================================================ 1. FOSSA DEL COLOSSEO
def col_parete():
    """campata da 4,4: arco con la grata, lesene, cornice, scudo"""
    P=Pezzo('col_parete'); 
    for s in(-1,1): muro(P,*sorted((s*.92,s*2.2)),0,3.9,-.30,.5,14,'lana','osso'); P.add(B((s*2.2,2.0,0),(.46,4.0,.40),.04),'osso'); P.add(B((s*2.2,.18,.04),(.62,.36,.52),.04),'pelo'); P.add(B((s*2.2,3.86,.04),(.62,.24,.52),.04),'pelo')
    muro(P,-.94,.94,2.55,3.9,-.30,.5,7,'lana','osso'); arcodi(P,0,1.62,.98,.02,.30,'osso',11,.34); P.add(B((0,.8,-.62),(2.0,3.6,.10),.01),'scuro',ol=False)
    for i in range(6): x=-.76+i*.304; cil(P,(x,0,-.32),(x,2.5,-.32),.038,'acciaio2',6); P.add(tornio([(.05,.0),(.004,-.16)],6,c=(x,.34,-.32)),'acciaio2',ol=False)
    for y in(.62,1.24,1.86): P.add(B((0,y,-.32),(1.85,.075,.06),.01),'acciaio2')
    P.add(B((0,4.10,.06),(4.7,.24,.74),.04),'pelo'); P.add(B((0,4.28,.10),(4.7,.13,.90),.03),'osso')
    for i in range(13): P.add(B((-2.1+i*.35,3.93,.24),(.17,.14,.20),.02),'osso',ol=False)
    P.add(muovi(tornio([(.40,0),(.40,.05),(.18,.12),(.01,.16)],18),euler(PI/2,0,0),(0,3.18,.0)),'stoffa'); P.add(muovi(toro((0,.045,0),.39,.035,'y',22,5),euler(PI/2,0,0),(0,3.18,.0)),'oro'); G(P,lambda Q:spada(Q,1.05,.10),euler(0,0,2.4),(-.36,3.56,.02)); G(P,lambda Q:spada(Q,1.05,.10),euler(0,0,-2.4),(.36,3.56,.02))
    return P,9000
def col_spalti():
    """tre file di pubblico, 6,6 di larghezza"""
    P=Pezzo('col_spalti'); n=0
    for k in range(3):
        y,z=k*.95,-k*1.15; P.add(B((0,y-.30,z),(6.6,.60,1.2),.03),'osso' if k%2 else 'lana')
        for i in range(13):
            n+=1
            if r_(0,1)>.10: persona(P,-3.05+i*.505+r_(-.09,.09),y,z+r_(-.12,.22),n+k*2)
    return P,14000
def col_statua():
    """gladiatore di pietra col tridente, su piedistallo"""
    P=Pezzo('col_statua'); P.add(B((0,.35,0),(1.5,.7,1.2),.05),'pelo'); P.add(B((0,.76,0),(1.3,.14,1.0),.03),'osso')
    for s in(-1,1): P.add(tubo([(s*.20,.82,s*.10),(s*.22,1.40,.10),(s*.14,2.0,0)],[.15,.15,.20],9,8),'osso'); P.add(B((s*.21,.88,s*.10+.08),(.24,.14,.40),.04),'osso')
    P.add(tornio([(.34,1.75),(.40,1.95),(.30,2.10),(.30,2.3),(.46,2.72),(.42,2.98),(.14,3.08)],14,sz=.68),'osso')
    for i in range(9): a=-1.3+i*.325; P.add(muovi(B((0,-.22,0),(.13,.46,.05),.01),euler(0,a,0),(math.sin(a)*.38,2.0,math.cos(a)*.28)),'pelo',ol=False)
    P.add(sfera((0,3.30,.02),(.20,.24,.22),12,9),'osso'); P.add(tornio([(.25,3.22),(.25,3.40),(.17,3.56),(.02,3.62)],14),'pelo'); P.add(piastra([(-.30,3.40),(.10,3.62),(.02,3.95),(-.34,3.80)],.08,.02,'yz'),'pelo')
    P.add(tubo([(.42,2.86,0),(.78,2.55,.12),(.92,2.95,.25)],[.15,.12,.10],8,8),'osso'); P.add(tubo([(-.42,2.86,0),(-.72,2.42,.10),(-.52,2.10,.34)],[.15,.12,.10],8,8),'osso'); cil(P,(.94,.9,.28),(.94,4.05,.24),.045,'pelo',7)
    for x in(-.20,0,.20): P.add(tornio([(.045,0),(.05,.30),(.004,.62)],6,c=(.94+x,4.05,.24)),'pelo')
    P.add(B((.94,4.05,.24),(.52,.09,.09),.02),'pelo'); P.add(muovi(tornio([(.52,0),(.52,.06),(.22,.15),(.01,.20)],18),euler(PI/2,-.35,0),(-.62,2.05,.42)),'pelo'); return P,6500
def col_piatt():
    P=Pezzo('col_piatt'); P.add(rumore(B((0,-.16,0),(3.2,.32,1.9),.06),.012,3,2),'osso'); P.add(B((0,-.03,0),(3.28,.08,1.98),.03),'lana')
    for i in range(7): P.add(B((-1.35+i*.45,-.18,.97),(.24,.18,.04),.01),'stoffa' if i%2 else 'oro',ol=False)
    for s in(-1,1): P.add(muovi(B((0,-.45,.2),(.26,.62,.34),.05),euler(0,0,s*.35),(s*1.15,-.10,-.1)),'pelo'); cil(P,(s*1.35,-2.75,-.55),(s*1.35,-.3,-.55),.10,'cuoio2',8); cil(P,(s*1.35,-1.3,-.55),(s*.75,-.32,-.55),.06,'cuoio',6)
    return P,3200
def col_quinta():
    """torrione laterale, alto 6: arco cieco, stendardo, braciere in cima"""
    P=Pezzo('col_quinta'); muro(P,-.6,.6,0,5.6,0,3.0,40,'lana','osso'); P.add(B((0,5.72,0),(1.5,.26,3.3),.05),'pelo'); P.add(B((0,.22,0),(1.4,.44,3.2),.05),'pelo'); braciere(P,(0,5.84,.5),1.5)
    for y in(1.5,3.0,4.5): P.add(B((0,y,1.52),(1.28,.14,.12),.02),'pelo')
    return P,6000
# ============================================================ 2. PONTE SOSPESO
def pon_parete():
    """campata del ponte (4,4): parapetto a trafori dietro, archi e pilone sotto"""
    P=Pezzo('pon_parete'); P.add(B((0,.12,0),(4.4,.24,.42),.03),'pelo'); P.add(B((0,1.12,0),(4.4,.18,.46),.03),'pelo')
    for i in range(8): x=-1.92+i*.55; P.add(tornio([(.09,.24),(.055,.36),(.115,.62),(.055,.90),(.09,1.04)],9,c=(x,0,0)),'capelli')
    for s in(-1,1): P.add(B((s*2.2,.75,0),(.44,1.5,.56),.04),'pelo'); P.add(tornio([(.20,1.5),(.26,1.60),(.20,1.70),(.02,2.02)],10,c=(s*2.2,0,0)),'capelli')
    return P,3600
def pon_sotto():
    P=Pezzo('pon_sotto')
    for s in(-1,1):
        P.add(tornio([(1.0,-7),(.86,-3.2),(.80,-1.4),(1.0,-1.0)],14,c=(s*2.2,0,0),sz=1.3),'pelo')
        for i in range(12): a=r_(-1.4,1.4); pietra(P,(s*2.2+math.sin(a)*.84,-1.6-r_(0,1)*3.8,math.cos(a)*1.10),(.42,.28,.16),'capelli',.01,.03,euler(0,a,0))
    arcodi(P,0,-2.0,1.52,.9,.5,'capelli',13,.40); P.add(B((0,-.45,.0),(4.4,.55,2.4),.03),'pelo'); return P,4500
def pon_torre():
    """porta del ponte: due torrette, arco, tetto aguzzo, finestre accese"""
    P=Pezzo('pon_torre'); muro(P,-.85,.85,0,6.4,0,3.0,44); merli(P,-.95,.95,6.4,.9,.8,3); merli(P,-.95,.95,6.4,-.9,.8,3)
    P.add(tornio([(1.45,7.0),(.72,8.6),(.03,10.2)],4,sz=1.3),'stoffa3'); pal(P,(0,10.25,0),.12,'oro',8); P.add(B((0,.25,0),(2.0,.5,3.3),.05),'capelli')
    for y in(2.6,4.6): P.add(muovi(piastra(sagarco(.20,.52),.10,.01,'xy'),None,(0,y,1.52)),'gemma',ol=False); arcodi(P,0,y+.52,.27,1.56,.16,'capelli',7,.15); P.add(B((0,y-.05,1.60),(.62,.12,.26),.02),'capelli')
    return P,8000
def pon_lanterna():
    P=Pezzo('pon_lanterna'); catena(P,(0,3.2,0),(0,.62,0),22,.055); P.add(tornio([(.02,.66),(.20,.50),(.24,.44)],8),'acciaio2'); P.add(tornio([(.15,0),(.18,.42)],8),'gemma',ol=False)
    for i in range(8): a=TAU*i/8; cil(P,(math.sin(a)*.17,0,math.cos(a)*.17),(math.sin(a)*.20,.44,math.cos(a)*.20),.018,'acciaio2',4)
    P.add(tornio([(.02,-.16),(.14,-.05),(.20,.02)],8),'acciaio2'); return P,1800
def pon_piatt():
    """piattaforma di assi appesa a quattro catene"""
    P=Pezzo('pon_piatt')
    for i in range(9): asse(P,(-1.42+i*.355,-.10+r_(-.01,.01),0),(.335,.13,1.85+r_(-.10,.10)),'cuoio2' if i%3 else 'cuoio')
    for z in(-.7,.7): asse(P,(0,-.24,z),(3.25,.15,.16),'cuoio')
    for s in(-1,1): 
        for z in(-.7,.7): catena(P,(s*1.5,0,z),(s*1.36,5.0,z*.6),30,.07); P.add(toro((s*1.5,-.08,z),.09,.025,'z',12,5),'acciaio2')
    return P,5200
def pon_rupe():
    P=Pezzo('pon_rupe'); P.add(rumore(tornio([(3.4,-6),(2.9,-2),(2.0,1.5),(1.5,4.2),(.7,6.2),(.05,7.0)],13,sz=.6),.55,.55,5),'capelli'); P.add(rumore(tornio([(2.0,-6),(1.5,-1),(.9,1.6),(.05,3.2)],11,c=(2.7,0,.5),sz=.7),.4,.7,9),'pelo'); return P,1400
# ============================================================ 3. SALA DEL TRONO
def tro_parete():
    """campata da 4,4: vetrata gotica a due luci col rosone, colonna a fascio, zoccolo"""
    P=Pezzo('tro_parete'); 
    for s in(-1,1): P.add(B((s*1.72,4.2,-.3),(.98,8.4,.4),.03),'stoffa3'); colonna(P,s*2.2,.18,8.2,.30,'lana',9); [cil(P,(s*2.2+q*.36,.4,.18),(s*2.2+q*.36,7.7,.18),.075,'bianco',7) for q in(-1,1)]
    P.add(B((0,.85,-.3),(2.6,1.7,.4),.03),'stoffa3'); P.add(B((0,7.6,-.3),(2.6,1.7,.4),.03),'stoffa3'); P.add(B((0,.55,-.05),(4.0,1.0,.10),.03),'cuoio'); P.add(B((0,1.08,-.02),(4.1,.12,.18),.03),'oro')
    for i in range(5): P.add(B((-1.5+i*.75,.55,.01),(.55,.70,.06),.02),'cuoio2',ol=False)
    V=('stoffa','iride','gemma','stoffa2','bocca'); 
    for sx in(-.56,.56):
        for j in range(9):
            for i in range(2): P.add(B((sx+(i-.5)*.46,2.0+j*.47,-.24),(.43,.44,.04),.005),V[(i*2+j*3+(sx>0))%5],ol=False)
        P.add(muovi(piastra([(-.46,0),(.46,0),(.30,.42),(0,.78),(-.30,.42)],.04,.004,'xy'),None,(sx,6.0,-.24)),V[int(sx>0)+1],ol=False)
        for x in(sx-.50,sx+.50): cil(P,(x,1.7,-.12),(x,6.05,-.12),.055,'lana',6)
        for s in(-1,1): P.add(tubo([(sx+s*.50,6.0,-.12),(sx+s*.34,6.48,-.12),(sx,6.86,-.12)],[.055],6,6),'lana')
        for y in(3.0,4.4): P.add(B((sx,y,-.14),(1.0,.06,.06),.01),'lana',ol=False)
    P.add(muovi(tornio([(.34,0),(.34,.04),(.01,.05)],20),euler(PI/2,0,0),(0,7.15,-.10)),'gemma',ol=False); P.add(toro((0,7.15,-.08),.36,.05,'z',22,6),'oro')
    P.add(B((0,8.55,.0),(4.6,.34,.8),.04),'oro'); return P,10500
def tro_trono():
    """trono su tre gradini, con raggiera di spade e corona"""
    P=Pezzo('tro_trono'); [P.add(B((0,.12+i*.24,.55-i*.28),(4.4-i*.8,.24,2.0-i*.3),.03),'lana' if i%2 else 'bianco') for i in range(3)]; P.add(B((0,.735,.2),(1.3,.03,1.3),.005),'stoffa',ol=False)
    y=.74; P.add(B((0,y+.32,0),(1.34,.28,1.0),.05),'oro'); P.add(B((0,y+.52,.04),(1.08,.16,.86),.07),'stoffa'); [P.add(B((s*.58,y+.11,z),(.16,.24,.16),.03),'oro') for s in(-1,1) for z in(-.36,.36)]
    P.add(piastra([(-.62,.4),(.62,.4),(.66,2.1),(.34,2.52),(0,2.72),(-.34,2.52),(-.66,2.1)],.22,.04,'xy'),'oro') if 0 else P.add(muovi(piastra([(-.62,.4),(.62,.4),(.66,2.1),(.34,2.52),(0,2.72),(-.34,2.52),(-.66,2.1)],.20,.04,'xy'),None,(0,y,-.46)),'oro'); P.add(muovi(piastra([(-.46,.6),(.46,.6),(.48,2.0),(.24,2.30),(0,2.42),(-.24,2.30),(-.48,2.0)],.10,.03,'xy',bomb=.06),None,(0,y,-.36)),'stoffa')
    for i in range(3): 
        for j in range(4): pal(P,(-.26+i*.26,y+.95+j*.34,-.27),.030,'oro',6,False)
    for s in(-1,1): P.add(tubo([(s*.62,y+.95,-.35),(s*.68,y+1.02,.1),(s*.68,y+.90,.42),(s*.68,y+.72,.48)],[.075,.085,.095,.06],8,10),'oro'); cil(P,(s*.64,y+.4,.40),(s*.68,y+.86,.42),.06,'oro',7); P.add(tornio([(.07,0),(.14,.12),(.02,.34)],8,c=(s*.66,y+2.12,-.46)),'oro')
    for i in range(11): a=-1.25+i*.25; G(P,lambda Q:spada(Q,1.35 if i%2 else 1.65,.12),euler(0,0,-a),(math.sin(a)*.62,y+1.75+math.cos(a)*.72,-.62))
    P.add(tornio([(.30,0),(.34,.10),(.32,.16)],16,c=(0,y+2.78,-.44),sz=.7),'oro'); [P.add(tornio([(.05,0),(.055,.12),(.004,.30)],6,c=(math.sin(a)*.31,y+2.92,-.44+math.cos(a)*.21)),'oro') for a in np.linspace(0,TAU,8)[:-1]]; pal(P,(0,y+2.5,-.30),.10,'gemma',8); return P,8000
def tro_armatura():
    P=Pezzo('tro_armatura'); P.add(B((0,.12,0),(.9,.24,.8),.03),'cuoio')
    for s in(-1,1): P.add(tubo([(s*.15,.3,.03),(s*.16,.75,.05),(s*.12,1.2,0)],[.10,.11,.14],9,7),'acciaio'); P.add(B((s*.16,.30,.10),(.18,.12,.34),.04),'acciaio'); P.add(sfera((s*.34,1.84,0),(.17,.15,.17),10,7),'acciaio'); P.add(tubo([(s*.36,1.75,0),(s*.40,1.45,.10),(s*.10,1.32,.30)],[.09,.08,.07],8,7),'acciaio')
    P.add(tornio([(.22,1.12),(.26,1.28),(.22,1.42),(.32,1.74),(.27,1.92),(.10,1.98)],14,sz=.72),'acciaio'); P.add(tornio([(.14,1.98),(.17,2.12),(.17,2.24),(.10,2.38),(.01,2.42)],12),'acciaio'); P.add(B((0,2.17,.15),(.24,.035,.06),.005),'scuro',ol=False); P.add(tubo([(0,2.40,0),(0,2.66,-.08),(0,2.60,-.26),(0,2.36,-.34)],[.03,.09,.08,.01],7,8),'stoffa')
    P.add(B((0,1.30,.22),(.40,.05,.05),.01),'oro',ol=False); cil(P,(0,.24,.34),(0,3.05,.34),.032,'cuoio2',7); P.add(muovi(piastra([(.03,-.45),(.34,-.52),(.44,-.20),(.34,.10),(.03,.02)],.04,.012,'xy'),None,(0,2.9,.34)),'acciaio'); P.add(tornio([(.05,0),(.004,.40)],6,c=(0,3.05,.34)),'acciaio'); return P,4200
def tro_lampadario():
    P=Pezzo('tro_lampadario'); catena(P,(0,4.2,0),(0,.75,0),26,.07); P.add(tornio([(.03,.80),(.14,.62),(.09,.40),(.16,.18),(.03,-.05)],12),'oro')
    for r,y,n in((1.15,.12,10),(.62,.50,6)):
        P.add(toro((0,y,0),r,.05,'y',30,7),'oro'); 
        for i in range(n):
            a=TAU*i/n; c=(math.sin(a)*r,y,math.cos(a)*r); P.add(tubo([(0,y+.12,0),(c[0]*.6,y-.10,c[2]*.6),c],[.022],5,8),'oro',ol=False) if i%2==0 else None; P.add(tornio([(.09,.04),(.05,.02),(.045,.05),(.045,.24)],8,c=c),'lana'); fiamma(P,(c[0],c[1]+.24,c[2]),1.0)
    return P,5200
def tro_piatt():
    P=Pezzo('tro_piatt'); P.add(B((0,-.14,0),(3.2,.28,1.9),.05),'lana'); P.add(B((0,-.03,0),(3.3,.09,2.0),.03),'oro'); P.add(B((0,-.29,.90),(3.0,.09,.10),.02),'oro')
    P.add(B((0,.012,0),(3.1,.015,1.0),.004),'stoffa',ol=False)
    for i in range(6): P.add(muovi(sfera((0,0,0),(.16,.24,.05),9,6),None,(-1.25+i*.5,-.42,.90)),'stoffa',ol=False)
    for s in(-1,1): P.add(tubo([(s*1.2,-.3,-.3),(s*1.2,-.75,-.45),(s*.95,-1.05,-.80),(s*1.2,-1.30,-.92)],[.14,.13,.10,.12],9,10),'oro'); cil(P,(s*1.5,-.2,-.7),(s*1.5,6,-.9),.035,'oro',6)
    return P,3600
def tro_quinta():
    P=Pezzo('tro_quinta'); P.add(B((0,4.3,0),(1.2,8.6,3.0),.05),'stoffa3'); P.add(B((0,.5,0),(1.4,1.0,3.2),.05),'cuoio')
    for z in(-1.3,1.3): colonna(P,.0,z,8.4,.40,'lana',10)
    for i in range(12):   # tendaggio
        P.add(tubo([(-.52+i*.095,8.0,1.55),(-.50+i*.075,4.4,1.62),(-.52+i*.06,3.2,1.60),(-.50+i*.075,.2,1.66)],[.075,.07,.045,.085],6,10,flat=.8),'stoffa')
    P.add(B((-.14,3.2,1.68),(.86,.16,.16),.04),'oro'); return P,6500
# ============================================================ 4. TERRAZZA DELLA TEMPESTA
def tem_parete():
    P=Pezzo('tem_parete'); muro(P,-2.2,2.2,0,1.35,0,.55,22); merli(P,-2.2,2.2,1.35,0,.62,5); P.add(B((0,.14,.10),(4.4,.28,.6),.03),'capelli')
    P.add(muovi(piastra(sagarco(.24,.40),.10,.01,'xy'),None,(0,.42,.27)),'scuro',ol=False); arcodi(P,0,.80,.32,.30,.12,'capelli',7,.15); return P,3600
def tem_torre():
    """torre laterale con orologio lunare e guglia"""
    P=Pezzo('tem_torre'); muro(P,-.7,.7,0,7.4,0,3.0,54); merli(P,-.85,.85,7.4,1.0,.8,3); [P.add(B((s*.72,3.6,1.42),(.22,7.2,.30),.03),'capelli') for s in(-1,1)]; P.add(tornio([(1.30,8.0),(.95,8.8),(.42,10.4),(.02,12.4)],8),'stoffa3')
    P.add(muovi(tornio([(.52,0),(.52,.08),(.01,.10)],26),euler(PI/2,0,0),(0,5.8,1.50)),'bianco'); P.add(toro((0,5.8,1.58),.54,.06,'z',28,6),'oro'); [cil(P,(0,5.8,1.63),(math.sin(a)*l,5.8+math.cos(a)*l,1.63),.025,'scuro',5) for a,l in((.7,.40),(-1.2,.28))]
    for y in(2.0,3.8): P.add(muovi(piastra(sagarco(.17,.62),.10,.01,'xy'),None,(0,y,1.52)),'gemma',ol=False); arcodi(P,0,y+.62,.24,1.56,.14,'capelli',7,.14)
    return P,8500
def tem_gargolla():
    """gargolla accovacciata con le ali aperte"""
    P=Pezzo('tem_gargolla'); P.add(B((0,.14,0),(.9,.28,.9),.04),'capelli'); W=[]
    corpo=scolpisci([sfera((0,.72,-.05),(.30,.36,.30)),sfera((0,.98,.12),(.27,.26,.25)),sfera((0,1.30,.30),(.19,.19,.22)),sfera((0,1.22,.50),(.12,.10,.14)),*[q for s in(-1,1) for q in(sfera((s*.27,.50,.12),(.15,.24,.27)),tubo([(s*.26,1.02,.18),(s*.36,.70,.34),(s*.22,.36,.46)],[.11,.09,.08],8,8),sfera((s*.20,.32,.46),(.11,.07,.14)))]],.035,1500,2)
    P.add(corpo,'pelo'); [pal(P,(s*.075,1.36,.47),.035,'gemma',6,False) for s in(-1,1)]
    for s in(-1,1):
        P.add(tubo([(s*.10,1.44,.24),(s*.22,1.66,.14),(s*.20,1.86,.20)],[.05,.035,.004],6,8),'capelli'); A=[(s*.18,1.10,-.12),(s*.62,1.80,-.30),(s*1.30,2.05,-.34),(s*1.62,1.60,-.36)]; P.add(tubo(A,[.07,.06,.045,.01],6,14),'capelli')
        for q in((1.18,.72),(.84,.50),(.42,.40)): P.add(tubo([A[1],(s*q[0]*.9,q[1]+.55,-.32),(s*q[0],q[1],-.32)],[.04,.03,.006],5,8),'capelli',ol=False)
        P.add(muovi(piastra([(s*x,y) for x,y in((.18,1.05),(.62,1.76),(1.28,2.0),(1.60,1.58),(1.36,1.20),(1.18,.72),(.98,.90),(.84,.50),(.60,.74),(.42,.40),(.24,.66))][::s],.035,.008,'xy'),None,(0,0,-.32)),'pelo')
    P.add(tubo([(0,.45,-.30),(.25,.32,-.55),(.60,.35,-.45),(.72,.55,-.35)],[.09,.07,.04,.01],7,12),'pelo'); return P,4600
def tem_campana():
    """campanile aperto con la grande campana"""
    P=Pezzo('tem_campana')
    for s in(-1,1): muro(P,*sorted((s*1.0,s*1.7)),0,5.2,0,1.0,16)
    arcodi(P,0,4.1,1.12,.05,1.0,'capelli',11,.44); muro(P,-1.7,1.7,5.2,5.9,0,1.0,8); merli(P,-1.7,1.7,5.9,0,1.0,4); P.add(tornio([(1.7,6.6),(.9,7.7),(.03,9.2)],4,sz=.7),'stoffa3')
    asse(P,(0,4.35,0),(2.2,.24,.24),'cuoio'); P.add(tornio([(.05,4.25),(.20,4.10),(.34,3.80),(.42,3.20),(.62,2.72),(.68,2.60),(.60,2.60),(.36,3.1)],22),'oro'); P.add(toro((0,2.86,0),.57,.03,'y',26,5),'cuoio2',ol=False); cil(P,(0,3.4,0),(0,2.55,0),.03,'acciaio2',5); pal(P,(0,2.48,0),.12,'acciaio2',9); return P,6000
def tem_piatt():
    P=Pezzo('tem_piatt'); P.add(rumore(B((0,-.17,0),(3.3,.34,1.9),.05),.012,3,4),'pelo'); [pietra(P,(-1.36+i*.545,-.05,.0),(.53,.14,1.95),'capelli' if i%2 else 'pelo',.010,.03) for i in range(6)]
    for s in(-1,1): P.add(tubo([(s*1.15,-.3,0),(s*1.0,-.75,-.25),(s*.70,-1.0,-.75)],[.20,.17,.10],8,8),'capelli'); pal(P,(s*1.15,-.42,.35),.13,'capelli',8)
    P.add(tornio([(.16,-.30),(.30,-.50),(.12,-.85),(.02,-1.05)],8),'capelli'); return P,3000
# ============================================================ 5. TEMPIO IN ROVINA
def foglie(P,x,y,z,n,rx,ry,s='stoffa2'):
    for i in range(n): P.add(sfera((x+r_(-rx,rx),y+r_(-ry,ry),z+r_(-.06,.10)),(r_(.09,.19),r_(.07,.13),.07),6,4),s if i%3 else 'pelle',ol=i%2==0)
def tmp_parete():
    """muro con fregio inciso, colonna scanalata, edera; 4,4"""
    P=Pezzo('tmp_parete'); muro(P,-2.2,2.2,0,3.6,-.5,.5,34,'osso','lana'); P.add(B((0,3.72,-.45),(4.5,.26,.72),.04),'lana'); P.add(B((0,2.55,-.22),(4.4,.74,.10),.02),'lana')
    for i in range(7): x=-1.86+i*.62; P.add(toro((x,2.55,-.15),.20,.032,'z',14,4,arco=5.0,da=i),'pelo',ol=False); pal(P,(x,2.55,-.15),.05,'oro',6,False)
    for x,h in((-2.2,6.4),(0,5.6)): colonna(P,x,.15,h,.34,'lana',9)
    for x in(-1.6,.8,1.7): foglie(P,x,3.3-r_(0,.4),-.10,16,.42,.62); [P.add(tubo([(x+q,3.2,-.12),(x+q+r_(-.1,.1),2.4,-.10),(x+q,1.5-r_(0,.7),-.12)],[.022,.018,.006],4,8),'stoffa2',ol=False) for q in(-.25,.05,.3)]
    return P,11000
def tmp_rotta():
    """colonna spezzata col pezzo caduto a terra"""
    P=Pezzo('tmp_rotta'); colonna(P,0,0,2.9,.36,'lana',9); P.add(rumore(sfera((0,2.75,0),(.40,.22,.40),9,6),.10,3,3),'osso'); P.add(muovi(rumore(tornio([(.34,0),(.36,.6),(.34,1.5)],16),.02,3,5),euler(PI/2,.6,0),(1.0,.36,.5)),'lana'); [pietra(P,(r_(-.9,1.8),.10,r_(.3,1.0)),(r_(.2,.4),.22,.26),'osso',.03,.05,euler(0,r_(0,3),0)) for _ in range(5)]; foglie(P,0,.12,.3,10,.6,.05); return P,2600
def tmp_idolo():
    """volto gigante di pietra con la bocca aperta e gli occhi accesi"""
    P=Pezzo('tmp_idolo'); P.add(B((0,.30,0),(3.4,.6,1.4),.06),'pelo'); q=[sfera((0,2.35,-.25),(1.35,1.85,.75)),scatola((0,3.15,.32),(2.0,.34,.46),.1),sfera((0,2.35,.55),(.30,.62,.30)),scatola((0,1.08,.18),(1.5,.40,.60),.12)]+[sfera((s*.80,2.0,.22),(.42,.60,.36)) for s in(-1,1)]+[scatola((s*1.42,2.3,-.2),(.34,1.2,.5),.1) for s in(-1,1)]+[scatola((0,4.05,-.2),(2.3,.5,.8),.1)]
    P.add(rumore(scolpisci(q,.075,3400,2),.03,2.2,3),'osso'); P.add(muovi(piastra([(-.55,-.18),(.55,-.18),(.46,.24),(-.46,.24)],.10,.02,'xy'),None,(0,1.50,.48)),'scuro',ol=False); [P.add(B((-.36+i*.24,1.68,.54),(.16,.18,.10),.02),'lana') for i in range(4)]
    for s in(-1,1): P.add(muovi(sfera((0,0,0),(.26,.15,.10),12,7),None,(s*.52,2.76,.44)),'scuro',ol=False); pal(P,(s*.52,2.76,.50),(.13,.11,.07),'gemma',9,False)
    for i in range(7): P.add(B((-.9+i*.3,4.40,.02),(.20,.5+.18*math.cos((i-3)*.7),.30),.04),'lana')
    foglie(P,-1.0,3.9,.25,26,.6,.5); foglie(P,1.2,1.2,.25,20,.4,.6); foglie(P,.7,4.3,.2,12,.5,.2); return P,8500
def tmp_piatt():
    P=Pezzo('tmp_piatt'); [pietra(P,(-1.2+i*.80,-.17+r_(-.02,.02),0),(.80,.34,1.9),'lana' if i%2 else 'osso',.03,.06) for i in range(4)]; foglie(P,0,.0,.78,26,1.5,.03); [P.add(tubo([(x,-.1,.92),(x+.05,-.6,.98),(x,-.7-r_(.2,.8),.95)],[.03,.022,.006],4,8),'stoffa2',ol=False) for x in(-1.3,-.8,-.1,.5,1.2)]
    for s in(-1,1): P.add(rumore(tornio([(.30,-2.0),(.26,-1.2),(.34,-.34)],12,c=(s*1.05,0,-.65)),.03,2,s+3),'osso')
    return P,3200
def tmp_quinta():
    """radici di un albero enorme che stringono un pilastro"""
    P=Pezzo('tmp_quinta'); muro(P,-.6,.6,0,5.2,0,2.8,40,'osso','lana'); P.add(B((0,5.3,0),(1.6,.36,3.1),.05),'lana'); 
    for i in range(6): a=i*1.05; P.add(tubo([(math.sin(a)*1.3,.02,1.5+math.cos(a)*.7),(math.sin(a+.5)*.7,1.2,1.5),(math.sin(a+1.1)*.6,3.0,1.48),(math.sin(a+1.4)*.3,5.2,1.2),(0,7.2,.4)],[.20,.17,.15,.17,.25],7,16),'cuoio')
    P.add(tubo([(0,5.4,.4),(.1,7.2,.3),(-.2,9.0,.2)],[.62,.50,.40],10,8),'cuoio'); foglie(P,0,8.6,.6,46,1.7,.9); return P,9000
# ============================================================ 6. FUCINA DI LAVA
def fuc_parete():
    """parete di ferro e pietra: tubi, valvole, colata di lava, catene; 4,4"""
    P=Pezzo('fuc_parete'); muro(P,-2.2,2.2,0,6.4,-.5,.5,42,'pelo','capelli'); [P.add(B((x,3.2,-.16),(.26,6.4,.24),.03),'acciaio2') for x in(-2.2,2.2)]; [P.add(B((0,y,-.16),(4.4,.22,.20),.03),'acciaio2') for y in(2.2,4.6)]
    for x in np.linspace(-2.0,2.0,11): [pal(P,(x,y,-.04),.045,'acciaio',6,False) for y in(2.2,4.6)]
    P.add(tubo([(-1.4,6.4,-.02),(-1.4,3.6,-.02),(-1.4,3.0,.0),(-.7,2.75,.0),(.2,2.75,.0)],[.15],9,14),'cuoio2'); [P.add(toro((-1.4,y,-.02),.17,.045,'y',14,5),'oro') for y in(5.4,3.8)]; P.add(toro((.35,2.75,.12),.24,.04,'z',18,5),'stoffa'); [cil(P,(.35-math.cos(a)*.24,2.75-math.sin(a)*.24,.12),(.35+math.cos(a)*.24,2.75+math.sin(a)*.24,.12),.022,'stoffa',4,ol=False) for a in(0,1.05,2.1)]
    P.add(B((1.35,3.3,-.22),(.78,6.2,.10),.02),'scuro',ol=False); P.add(rumore(B((1.35,3.2,-.15),(.50,6.4,.12),.05),.05,2.5,6),'gemma',ol=False); [asse(P,(1.35+s*.42,3.2,-.10),(.14,6.4,.26),'acciaio2') for s in(-1,1)]
    P.add(B((1.35,.16,.10),(1.0,.32,.7),.05),'acciaio2'); P.add(B((1.35,.33,.10),(.78,.03,.5),.005),'gemma',ol=False); catena(P,(-.5,6.4,.25),(-.5,3.9,.25),16,.08); P.add(tubo([(-.5,3.85,.25),(-.5,3.6,.25),(-.32,3.42,.25),(-.22,3.62,.25)],[.05,.05,.04,.01],6,10),'acciaio2'); return P,7500
def fuc_forno():
    """la grande fornace a testa di drago"""
    P=Pezzo('fuc_forno'); muro(P,-2.3,2.3,0,1.0,-.2,2.2,18,'pelo','capelli'); P.add(rumore(scolpisci([sfera((0,2.9,-.3),(1.75,1.55,1.0)),sfera((0,2.55,.65),(1.10,.72,.85)),scatola((0,1.05,.45),(2.3,.50,1.5),.15),*[sfera((s*1.35,2.0,.10),(.62,1.05,.75)) for s in(-1,1)],*[sfera((s*.85,3.75,.35),(.52,.30,.50)) for s in(-1,1)],*[sfera((s*.36,3.02,1.35),(.22,.16,.20)) for s in(-1,1)]],.085,4200,2),.025,2.4,4),'acciaio2')
    P.add(muovi(piastra([(-.92,-.42),(.92,-.42),(.80,.36),(-.80,.36)],.5,.04,'xy'),None,(0,1.66,1.02)),'gemma',ol=False); [P.add(tornio([(.11,0),(.09,-.22),(.004,-.50)],7,c=(x,2.18,1.38)),'osso') for x in(-.74,-.44,-.15,.15,.44,.74)]; [P.add(tornio([(.11,0),(.08,.18),(.004,.42)],7,c=(x,1.24,1.24)),'osso') for x in(-.60,-.2,.2,.60)]
    for s in(-1,1): pal(P,(s*.78,3.38,.92),(.20,.12,.12),'gemma',10,False); P.add(tubo([(s*1.05,4.1,-.1),(s*1.75,4.75,-.5),(s*2.05,5.6,-.4),(s*1.80,6.3,-.1)],[.34,.27,.17,.01],9,16),'osso'); [P.add(tubo([(s*(1.5+.1*i),3.5-i*.6,-.1),(s*(2.2+.05*i),3.7-i*.6,-.4)],[.16,.01],6,5),'capelli') for i in range(4)]
    P.add(tornio([(.75,4.2),(.60,5.2),(.62,7.4),(.80,7.6)],16,c=(0,0,-.7)),'acciaio2'); [P.add(toro((0,y,-.7),.66,.06,'y',22,5),'oro') for y in(5.2,6.4)]; return P,11000
def fuc_incudine():
    P=Pezzo('fuc_incudine'); P.add(rumore(tornio([(.46,0),(.40,.5)],12),.02,3,2),'cuoio'); P.add(B((0,.60,0),(.62,.20,.42),.04),'acciaio2'); P.add(B((0,.78,0),(.38,.20,.28),.03),'acciaio2'); P.add(B((0,.97,0),(1.05,.22,.42),.04),'acciaio2'); P.add(muovi(tornio([(.18,0),(.12,.30),(.01,.62)],10),euler(0,0,PI/2),(-.50,.98,0)),'acciaio2'); P.add(B((.12,1.10,0),(.80,.04,.12),.01),'gemma',ol=False)
    cil(P,(.5,1.12,.1),(1.05,1.42,.35),.035,'cuoio2',6); P.add(muovi(B((0,0,0),(.34,.22,.20),.04),euler(0,.4,.5),(.42,1.20,.08)),'acciaio'); return P,1800
def fuc_crogiolo():
    P=Pezzo('fuc_crogiolo'); catena(P,(-.62,4.2,0),(-.62,1.0,0),20,.08); catena(P,(.62,4.2,0),(.62,1.0,0),20,.08); P.add(tornio([(.10,0),(.42,.08),(.62,.45),(.66,1.0),(.74,1.06),(.66,1.08),(.56,.98)],18),'acciaio2'); P.add(tornio([(.58,.94),(.01,.97)],18),'gemma',ol=False); [P.add(toro((0,y,0),r,.04,'y',20,5),'oro') for y,r in((.45,.64),(.80,.67))]; return P,2800
def fuc_piatt():
    """grata di ferro con la lava che traspare"""
    P=Pezzo('fuc_piatt'); [P.add(B((0,-.12,z),(3.3,.24,.16),.03),'acciaio2') for z in(-.88,.88)]; [P.add(B((s*1.58,-.12,0),(.16,.24,1.9),.03),'acciaio2') for s in(-1,1)]
    for i in range(13): P.add(B((-1.38+i*.23,-.07,0),(.09,.14,1.7),.015),'capelli')
    P.add(B((0,-.20,0),(3.0,.05,1.6),.01),'gemma',ol=False); [pal(P,(-1.5+i*.5,-.12,.98),.05,'oro',7,False) for i in range(7)]
    for s in(-1,1): cil(P,(s*1.45,-2.7,-.6),(s*1.45,-.2,-.6),.11,'acciaio2',8); cil(P,(s*1.45,-1.2,-.6),(s*.7,-.25,-.6),.06,'acciaio2',6); [P.add(toro((s*1.45,y,-.6),.13,.04,'y',12,5),'oro') for y in(-.7,-2.2)]
    return P,3600
def fuc_quinta():
    P=Pezzo('fuc_quinta'); P.add(B((0,3.6,0),(1.2,7.2,2.8),.06),'capelli'); [P.add(B((0,y,0),(1.36,.30,3.0),.04),'acciaio2') for y in(.3,2.6,4.9,7.0)]; [[pal(P,(x,y,1.52),.06,'acciaio',6,False) for x in(-.5,-.17,.17,.5)] for y in(.3,2.6,4.9,7.0)]
    for y in(1.45,3.75,5.95): P.add(muovi(tornio([(.36,0),(.36,.08),(.01,.09)],18),euler(PI/2,0,0),(0,y,1.42)),'gemma',ol=False); P.add(toro((0,y,1.50),.38,.07,'z',20,6),'acciaio2'); [cil(P,(-.36+i*.24,y-.34,1.54),(-.36+i*.24,y+.34,1.54),.03,'acciaio2',5) for i in range(4)]
    return P,4500
# ============================================================ 7. CUORE DEL GHIACCIAIO
def ghi_parete():
    P=Pezzo('ghi_parete'); random.seed(9)
    P.add(rumore(B((0,3.0,-1.0),(4.9,7.2,1.0),.2),.34,.8,7),'iride')
    for i in range(12): x=-2.1+i*.38+r_(-.1,.1); h=r_(1.2,3.6) if i%3 else r_(3.4,5.2); P.add(muovi(tornio([(r_(.22,.42),0),(r_(.20,.36),h*.72),(.01,h)],6),euler(r_(-.12,.05),r_(0,2),r_(-.22,.22)),(x,-.1,-.45+r_(-.2,.2))),'bianco' if i%4==0 else 'acciaio')
    for i in range(9): x=-2.0+i*.5; P.add(tornio([(r_(.12,.22),7.0),(.10,6.0),(.004,7.0-r_(1.4,3.0))],6,c=(x,0,-.4)),'bianco' if i%2 else 'acciaio')
    P.add(rumore(sfera((0,.02,-.2),(2.6,.22,.5),16,5),.06,2,4),'bianco'); return P,5200
def ghi_drago():
    """scheletro di drago chiuso nel ghiaccio"""
    P=Pezzo('ghi_drago'); P.add(rumore(scatola((0,2.3,-.7),(6.2,4.6,1.0),.35,2),.26,.7,3),'acciaio')
    C=cr([(-2.7,1.2,.1),(-1.6,2.6,.1),(0,2.9,.1),(1.2,2.4,.12),(1.7,3.4,.2),(2.3,3.7,.3)],26); [P.add(sfera(c,(.15,.15,.16),7,5),'osso') for c in C]
    for i in range(4,16): c=C[i]; l=1.5*math.sin((i-3)/14*PI)+.3; [P.add(tubo([c,c+V3(s*.12,-l*.35,.34),c+V3(.05,-l*.85,.16)],[.05,.045,.015],5,7),'osso',ol=i%2==0) for s in(1,)]
    h=V3(2.45,3.75,.35); P.add(rumore(scolpisci([sfera(h,(.46,.34,.30)),sfera(h+V3(.52,-.10,.05),(.42,.20,.22)),scatola(tuple(h+V3(.45,-.38,.05)),(.80,.12,.30),.05)],.05,900,1),.01,4),'osso'); pal(P,h+V3(.12,.06,.26),(.11,.09,.06),'gemma',8,False); [P.add(tubo([h+V3(-.2,.2,z),h+V3(-.75,.55,z*1.5),h+V3(-1.15,.50,z*1.8)],[.10,.07,.01],6,9),'osso') for z in(.18,-.05)]
    [P.add(tornio([(.035,0),(.004,-.16)],5,c=tuple(h+V3(.30+i*.13,-.20,.20))),'bianco',ol=False) for i in range(5)]
    for a,b in(((-.8,2.8,.1),((-1.9,4.7,.1),(-.7,4.9,.1),(.2,4.6,.1))),):
        for q in b: P.add(tubo([a,(lerp(a[0],q[0],.4),4.0,.12),q],[.10,.07,.02],6,10),'osso')
    return P,6500
def ghi_piatt():
    P=Pezzo('ghi_piatt'); P.add(rumore(B((0,-.18,0),(3.25,.36,1.9),.08),.03,2.2,3),'acciaio'); P.add(rumore(B((0,-.02,0),(3.2,.10,1.92),.05),.02,3,8),'bianco'); [P.add(tornio([(r_(.09,.16),0),(.004,-r_(.4,1.1))],6,c=(-1.4+i*.31,-.30,r_(-.3,.8))),'bianco' if i%2 else 'acciaio') for i in range(10)]; [cristallo(P,(s*1.3,-.3,-.6),2.0,.2) for s in()]; return P,1800
def ghi_quinta():
    P=Pezzo('ghi_quinta'); [P.add(muovi(tornio([(r,0),(r*.9,h*.7),(.01,h)],7),euler(rx,ry,rz),(x,-.2,z)),s) for x,z,r,h,rx,ry,rz,s in((0,0,.95,8.6,0,.2,.03,'acciaio'),(-.5,1.0,.62,6.2,.08,1,.12,'bianco'),(.5,1.2,.55,4.8,.10,.5,-.14,'acciaio'),(.1,1.7,.42,3.0,.18,.9,.05,'bianco'),(-.7,-.9,.6,7.0,-.05,.3,.10,'iride'),(.6,-.6,.6,5.6,0,.1,-.1,'bianco'))]; return P,900
ARENE=dict(col_parete=col_parete,col_spalti=col_spalti,col_statua=col_statua,col_piatt=col_piatt,col_quinta=col_quinta,pon_parete=pon_parete,pon_sotto=pon_sotto,pon_torre=pon_torre,pon_lanterna=pon_lanterna,pon_piatt=pon_piatt,pon_rupe=pon_rupe,
 tro_parete=tro_parete,tro_trono=tro_trono,tro_armatura=tro_armatura,tro_lampadario=tro_lampadario,tro_piatt=tro_piatt,tro_quinta=tro_quinta,tem_parete=tem_parete,tem_torre=tem_torre,tem_gargolla=tem_gargolla,tem_campana=tem_campana,tem_piatt=tem_piatt,
 tmp_parete=tmp_parete,tmp_rotta=tmp_rotta,tmp_idolo=tmp_idolo,tmp_piatt=tmp_piatt,tmp_quinta=tmp_quinta,fuc_parete=fuc_parete,fuc_forno=fuc_forno,fuc_incudine=fuc_incudine,fuc_crogiolo=fuc_crogiolo,fuc_piatt=fuc_piatt,fuc_quinta=fuc_quinta,
 ghi_parete=ghi_parete,ghi_drago=ghi_drago,ghi_piatt=ghi_piatt,ghi_quinta=ghi_quinta)
PAL_ARENE=dict(lana=0xd9c39a,osso=0xb79a70,pelo=0x8a7355,capelli=0x5a5260)
