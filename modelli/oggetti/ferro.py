"""Torre di Ferro (rivoluzione industriale). FERRO: arredi della filanda · AUTOMI: gli abitanti, un pezzo per snodo.
Misure del gioco (un eroe è alto 1,9), avanti è +z. acciaio ghisa chiara, acciaio2 ghisa scura, oro ottone, stoffa3 rame, stoffa vernice rossa, stoffa2 verderame, gemma ciò che brilla, iride vetro."""
from lib import *
def B(c,d,b=.02): return scatola(c,d,b,2)
def Pz(n): return Pezzo(n)
def cil(c,r,h,n=18,b=.02): return tornio([(r-b,0),(r,b),(r,h-b),(r-b,h)],n,c=c)
def rivetti(P,pts,r=.026,slot='oro',ol=False):
    for p in pts: P.add(sfera(p,(r,r,r),6,4),slot,ol=ol)
def giro(n,r,y,f=0): return [(math.sin(TAU*(i+f)/n)*r,y,math.cos(TAU*(i+f)/n)*r) for i in range(n)]
def fascia(P,r,y,h=.07,sp=.02,n=24,slot='acciaio2',c=(0,0,0),riv=0,rr=.022):
    P.add(tornio([(r,-h/2),(r+sp,-h/2+.008),(r+sp,h/2-.008),(r,h/2)],n,c=(c[0],c[1]+y,c[2]),tappi=False),slot)
    if riv: rivetti(P,[(c[0]+x,c[1]+q,c[2]+z) for x,q,z in giro(riv,r+sp+.004,y)],rr,'oro')
def manometro(P,c,r,a=.6):
    P.add(tornio([(r,0),(r*1.02,.05),(r*.9,.07)],18,asse='z',c=c),'oro'); P.add(tornio([(r*.86,.05),(.01,.056)],18,asse='z',c=c),'lana',ol=False)
    P.add(tubo([(c[0],c[1],c[2]+.066),(c[0]+math.sin(a)*r*.7,c[1]+math.cos(a)*r*.7,c[2]+.066)],[r*.09,.004],5),'stoffa',ol=False)
    for k in range(7): t=-2.1+k*.7; P.add(B((c[0]+math.sin(t)*r*.70,c[1]+math.cos(t)*r*.70,c[2]+.060),(r*.09,r*.09,.006),.002),'scuro',ol=False)
def volantino(P,c,r,slot='stoffa'):
    P.add(toro(c,r,r*.13,'z',20,6),slot)
    for k in range(3): a=PI*k/3; d=(math.cos(a)*r,math.sin(a)*r); P.add(tubo([(c[0]-d[0],c[1]-d[1],c[2]),(c[0]+d[0],c[1]+d[1],c[2])],[r*.09]*2,6),slot,ol=False)
    P.add(sfera(c,r*.22,8,6),'oro',ol=False)
def ruota_(n,denti,r,sp,raggi,slot,mozzo='acciaio2'):
    P=Pz(n); pts=[]
    for i in range(denti):
        for d,q in ((-.30,.86),(-.19,1.),(.19,1.),(.30,.86)): a=TAU*(i+d)/denti; pts.append((math.cos(a)*q*r,math.sin(a)*q*r))
    bu=[]
    for k in range(raggi):
        a0=TAU*k/raggi; w=PI/raggi*.80; bu.append([(math.cos(a0+d)*q*r,math.sin(a0+d)*q*r) for d,q in ((-w,.70),(0,.73),(w,.70),(w*.55,.34),(0,.30),(-w*.55,.34))])
    P.add(piastra(pts,sp,sp*.12,'xy',buchi=bu),slot); P.add(tornio([(r*.24,-sp*.8),(r*.24,sp*.8),(r*.12,sp*.95)],18,asse='z'),mozzo); P.add(toro((0,0,sp*.52),r*.79,r*.022,'z',32,5),mozzo,ol=False)
    rivetti(P,[(math.cos(a)*r*.79,math.sin(a)*r*.79,sp*.6) for a in [TAU*i/raggi+PI/raggi for i in range(raggi)]],r*.035); return P
# ------------------------------------------------------------ arredi
def ruota(): return ruota_('ruota',22,1.5,.22,6,'acciaio2','oro'),2600
def ruotina(): return ruota_('ruotina',14,.8,.18,5,'oro','acciaio2'),1700
def caldaia():
    P=Pz('caldaia'); r=1.0; P.add(tornio([(r*.98,.42),(r,.50),(r,2.55),(r*.94,2.80),(r*.70,3.06),(r*.30,3.20)],30),'stoffa3')
    P.add(tornio([(1.12,0),(1.14,.06),(1.10,.40),(1.02,.46)],26),'acciaio2')
    for y,k in ((.62,20),(1.55,20),(2.45,20)): fascia(P,r,y,.12,.03,30,'acciaio2',riv=k,rr=.030)
    P.add(tornio([(.22,3.12),(.22,3.5),(.26,3.54),(.26,3.62),(.20,3.64)],16),'acciaio2'); P.add(tubo([(0,3.6,0),(0,4.3,-.05),(0,5.2,-.45),(0,7.4,-.62)],[.19,.19,.19,.19],14,22),'acciaio2'); fascia(P,.19,4.4,.09,.035,16,'oro',c=(0,0,-.06))
    P.add(tornio([(.46,0),(.50,.05),(.46,.12)],24,asse='z',c=(0,1.02,.94)),'acciaio2'); P.add(tornio([(.38,.09),(.01,.10)],20,asse='z',c=(0,1.02,.94)),'gemma',ol=False)
    for k in range(-2,3): P.add(B((k*.145,1.02,1.08),(.045,.74-.09*abs(k),.05),.012),'acciaio2',ol=False)
    P.add(tubo([(.44,1.02,1.06),(.58,1.02,1.08),(.58,.82,1.10)],[.028]*3,7),'oro',ol=False)
    manometro(P,(-.46,2.02,.86),.20,-.5); manometro(P,(.40,2.05,.90),.15,.9); volantino(P,(.95,1.95,.52),.20)
    P.add(tubo([(.80,1.9,.35),(1.20,1.9,.2),(1.34,1.5,.1),(1.34,.2,.05)],[.075]*4,10,16),'oro'); P.add(tubo([(-.85,2.3,0),(-1.25,2.45,0),(-1.36,3.1,-.2),(-1.36,5.4,-.5)],[.085]*4,10,18),'stoffa2')
    return P,4600
def maglio():
    """incudine e telaio del maglio a vapore: la testa è un pezzo a parte che sale e scende"""
    P=Pz('maglio')
    for s in (-1,1):
        P.add(piastra([(s*1.12,0),(s*.78,0),(s*.62,1.5),(s*.56,3.1),(s*.34,3.5),(s*.34,3.9),(s*.74,3.9),(s*.98,3.2),(s*1.02,1.4)],.50,.03,'xy'),'acciaio2'); rivetti(P,[(s*.86,.4+i*.62,.27) for i in range(5)],.035); P.add(tubo([(s*.52,1.1,.02),(s*.52,3.6,.02)],[.05,.05],10),'acciaio')
    P.add(B((0,3.86,0),(1.7,.34,.62),.05),'acciaio2'); P.add(tornio([(.34,3.95),(.36,4.02),(.36,4.95),(.32,5.05),(.12,5.12)],22),'stoffa3'); fascia(P,.36,4.2,.08,.03,22,'oro'); fascia(P,.36,4.8,.08,.03,22,'oro',riv=12,rr=.022)
    P.add(tubo([(.2,5.0,0),(.6,5.3,0),(1.1,5.2,-.2),(1.2,6.6,-.5)],[.06]*4,9,18),'oro'); P.add(B((0,.34,.05),(1.0,.68,.78),.06),'acciaio2'); P.add(B((0,.78,.05),(.74,.20,.62),.03),'acciaio'); P.add(B((0,.95,.05),(.60,.14,.40),.02),'gemma',ol=False); return P,3200
def magliotesta():
    P=Pz('magliotesta'); P.add(B((0,.30,.03),(.78,.60,.54),.05),'acciaio'); P.add(B((0,.02,.03),(.62,.10,.46),.02),'acciaio2'); P.add(tubo([(0,.55,0),(0,2.4,0)],[.085,.085],12),'acciaio'); rivetti(P,[(x,.30,.31) for x in (-.26,0,.26)],.04); return P,700
def lampione():
    """lampione a gas da muro"""
    P=Pz('lampione'); P.add(B((0,-.15,.04),(.20,.62,.08),.02),'acciaio2'); rivetti(P,[(0,.08,.09),(0,-.38,.09)],.028); P.add(tubo([(0,-.30,.06),(0,-.34,.30),(0,-.12,.42),(0,.02,.42)],[.030]*4,8,16),'acciaio2'); P.add(tubo([(0,.02,.08),(0,-.06,.22),(0,-.22,.26)],[.018]*3,6,12),'oro',ol=False)
    P.add(tornio([(.06,.02),(.13,.06),(.15,.10)],6,c=(0,0,.42)),'acciaio2'); P.add(tornio([(.145,.60),(.23,.66),(.16,.74),(.05,.80),(.035,.88),(.01,.90)],6,c=(0,-.02,.42)),'acciaio2')
    for k in range(6): a=TAU*k/6; P.add(tubo([(math.cos(a)*.135,.09,.42+math.sin(a)*.135),(math.cos(a)*.205,.64,.42+math.sin(a)*.205)],[.013,.013],5),'acciaio2',ol=False)
    return P,950
def tuboV():
    P=Pz('tuboV'); P.add(tubo([(0,0,0),(0,6.4,0)],[.13,.13],14),'stoffa3')
    for y in (.06,1.6,3.2,4.8,6.34): fascia(P,.13,y,.12,.05,16,'acciaio2')
    P.add(tubo([(.36,0,-.04),(.36,6.4,-.04)],[.07,.07],10),'acciaio2'); P.add(tubo([(0,2.3,0),(.18,2.3,.02),(.36,2.3,-.02)],[.06]*3,8),'oro'); volantino(P,(.18,2.3,.17),.16); manometro(P,(0,3.9,.14),.14,.4)
    for y in (.9,4.1): P.add(B((.18,y,-.05),(.72,.08,.16),.02),'acciaio2')
    return P,1900
def tuboO():
    P=Pz('tuboO'); P.add(tubo([(-3,0,0),(3,0,0)],[.16,.16],14),'stoffa2')
    for x in (-2.95,-1,1,2.95): P.add(tornio([(.16,-.06),(.215,-.05),(.215,.05),(.16,.06)],16,asse='x',c=(x,0,0)),'acciaio2')
    P.add(tubo([(-3,-.34,.05),(3,-.34,.05)],[.06,.06],9),'oro')
    for x in (-2,0,2): P.add(tubo([(x,.0,-.2),(x,-.40,-.05),(x,-.44,.14),(x,-.30,.16)],[.025]*4,6),'acciaio2',ol=False)
    return P,1100
def pilastro():
    P=Pz('pilastro'); h=13
    for s in (-1,1): P.add(B((s*.30,h/2,0),(.16,h,.34),.02),'acciaio2')
    n=9
    for i in range(n):
        y0,y1=h*i/n,h*(i+1)/n; s=1 if i%2 else -1; P.add(tubo([(-.26*s,y0,.06),(.26*s,y1,.06)],[.045,.045],4),'acciaio2'); P.add(B((0,y0+.02,.08),(.60,.12,.16),.02),'acciaio2')
        rivetti(P,[(x,y0+.02,.18) for x in (-.24,-.1,.1,.24)],.026)
    P.add(B((0,.16,0),(1.0,.32,.62),.05),'acciaio2'); P.add(B((0,h-.3,0),(1.1,.3,.6),.05),'acciaio2'); return P,2300
def carrello():
    P=Pz('carrello'); P.add(piastra([(-.62,.42),(.62,.42),(.82,1.02),(-.82,1.02)],.78,.02,'xy'),'acciaio2'); P.add(B((0,1.03,0),(1.72,.07,.86),.02),'oro'); rivetti(P,[(x,.72,.41) for x in (-.5,-.25,0,.25,.5)],.030)
    for x in (-.42,.42):
        for z in (-.34,.34): P.add(tornio([(.20,-.05),(.22,-.03),(.22,.03),(.20,.05),(.08,.06)],16,asse='z',c=(x,.22,z)),'acciaio')
        P.add(tubo([(x,.22,-.4),(x,.22,.4)],[.035]*2,7),'scuro',ol=False)
    rr=random.Random(3)
    for i in range(22): P.add(rumore(sfera((rr.uniform(-.62,.62),1.06+rr.uniform(0,.20),rr.uniform(-.28,.28)),rr.uniform(.12,.20),6,4),.04,4,i),'scuro')
    return P,1700
def cassa():
    P=Pz('cassa'); P.add(B((0,.45,0),(.86,.86,.80),.02),'cuoio2')
    for y in (.06,.84): P.add(B((0,y,.0),(.94,.13,.88),.02),'cuoio')
    for x in (-.40,.40): P.add(B((x,.45,.40),(.12,.70,.06),.015),'cuoio')
    P.add(muovi(B((0,0,0),(.12,.92,.05),.012),euler(0,0,.80),(0,.45,.41)),'cuoio'); rivetti(P,[(x,y,.45) for x in (-.4,.4) for y in (.06,.84)],.025,'acciaio'); return P,620
def balla():
    P=Pz('balla'); P.add(rumore(scolpisci([scatola((0,.36,0),(1.2,.66,.74),.14,3)],.05,420,3),.035,5,2),'osso')
    for x in (-.36,0,.36): P.add(toro((x,.36,0),.36,.022,'x',20,5,sx=1,sz=1.06),'cuoio',ol=False)
    return P,620
def ghisa():
    """telaio di ghisa per le finestre"""
    P=Pz('ghisa'); w,h=1.32,2.06; pts=[(-w,-h),(w,-h),(w,h-.85)]+[(math.cos(a)*w,h-.85+math.sin(a)*.95) for a in [PI*i/12 for i in range(13)]]+[(-w,h-.85)]; q=[(x*.89,y*.93) for x,y in pts]; P.add(piastra(pts,.16,.015,'xy',buchi=[q]),'acciaio2')
    for x in (-.44,.44): P.add(B((x,-.2,0),(.07,3.6,.09),.012),'acciaio2',ol=False)
    for y in (-1.15,-.2,.75): P.add(B((0,y,0),(2.4,.07,.08),.012),'acciaio2',ol=False)
    P.add(B((0,-h-.10,.12),(3.0,.18,.42),.03),'acciaio2'); rivetti(P,[(x,-h+.10,.10) for x in (-1.1,-.55,0,.55,1.1)],.030); return P,900
def ventola():
    P=Pz('ventola')
    for k in range(5):
        a=TAU*k/5; P.add(muovi(piastra([(-.10,.12),(.10,.12),(.26,.92),(-.12,.96)],.035,.006,'xy'),euler(0,0,a)@euler(0,.45,0)),'acciaio')
    P.add(tornio([(.20,-.08),(.20,.10),(.08,.18)],16,asse='z'),'oro'); return P,600
def gabbiaventola():
    P=Pz('gabbiaventola'); P.add(tornio([(1.10,-.20),(1.24,-.16),(1.24,.16),(1.10,.20),(1.06,.0)],34,asse='z',tappi=False),'acciaio2'); rivetti(P,[(math.cos(TAU*i/14)*1.17,math.sin(TAU*i/14)*1.17,.19) for i in range(14)],.032)
    for r in (.36,.72): P.add(toro((0,0,.17),r,.018,'z',26,4),'acciaio2',ol=False)
    for k in range(4): a=PI*k/4; P.add(tubo([(-math.cos(a)*1.1,-math.sin(a)*1.1,.17),(math.cos(a)*1.1,math.sin(a)*1.1,.17)],[.018]*2,4),'acciaio2',ol=False)
    return P,1300
def gancio():
    P=Pz('gancio')
    for i in range(11): P.add(muovi(toro((0,0,0),.075,.022,'z',12,5,sx=.72),euler(0,0 if i%2 else PI/2,0),(0,-.10-i*.125,0)),'acciaio2')
    P.add(B((0,-1.56,0),(.26,.30,.18),.04),'stoffa'); P.add(tubo([(0,-1.70,0),(0,-1.86,0),(.15,-2.02,0),(.10,-2.22,0),(-.10,-2.22,0),(-.17,-2.06,0)],[.05,.05,.06,.065,.05,.012],9,22),'acciaio'); return P,1200
def quadro():
    P=Pz('quadro'); P.add(B((0,0,0),(1.9,1.2,.14),.03),'cuoio'); P.add(toro((0,0,.06),.01,.01,'z',6,4),'oro',ol=False); P.add(B((0,.62,.02),(2.04,.10,.22),.02),'oro'); P.add(B((0,-.62,.02),(2.04,.10,.22),.02),'oro')
    manometro(P,(-.58,.18,.07),.26,-.9); manometro(P,(.05,.24,.07),.20,.3); manometro(P,(.58,.16,.07),.28,1.2)
    for i in range(5): x=-.7+i*.35; P.add(B((x,-.33,.08),(.10,.26,.05),.01),'acciaio2'); P.add(tubo([(x,-.34,.1),(x+.01,-.28+.09*(i%2),.26)],[.02,.018],6),'acciaio',ol=False); P.add(sfera((x+.01,-.27+.09*(i%2),.28),.038,8,6),'stoffa' if i%2 else 'gemma',ol=False)
    return P,1900
FERRO=dict(ruota=ruota,ruotina=ruotina,caldaia=caldaia,maglio=maglio,magliotesta=magliotesta,lampione=lampione,tuboV=tuboV,tuboO=tuboO,pilastro=pilastro,carrello=carrello,cassa=cassa,balla=balla,ghisa=ghisa,ventola=ventola,gabbiaventola=gabbiaventola,gancio=gancio,quadro=quadro)
PAL_FERRO=dict(acciaio=0x8d949e,acciaio2=0x3c4048,oro=0xb4843a,stoffa3=0x8a4c30,osso=0x83745a,stoffa=0xa83228,stoffa2=0x4f8272,cuoio=0x4c3222,cuoio2=0x80583a,lana=0xd8ccb0,scuro=0x15131a,gemma=0xff8a2a,iride=0xa8c8d0)
# ------------------------------------------------------------ automi
def a_bacino():
    P=Pz('a_bacino'); P.add(tornio([(.13,-.10),(.17,-.05),(.17,.05),(.12,.10)],16),'acciaio2'); P.add(tubo([(-.14,-.02,0),(.14,-.02,0)],[.075]*2,10),'acciaio'); P.add(tornio([(.185,-.02),(.195,0),(.185,.03)],18,tappi=False),'oro'); return P,360
def a_busto():
    P=Pz('a_busto'); P.add(tornio([(.14,.04),(.20,.10),(.265,.24),(.275,.44),(.23,.58),(.13,.645),(.09,.66)],22),'stoffa3'); fascia(P,.262,.23,.045,.016,22,'acciaio2',riv=12,rr=.013); fascia(P,.268,.46,.045,.016,22,'acciaio2',riv=12,rr=.013)
    P.add(tornio([(.125,0),(.135,.02),(.12,.045)],18,asse='z',c=(0,.345,.240)),'acciaio2'); P.add(tornio([(.10,.030),(.005,.034)],14,asse='z',c=(0,.345,.240)),'gemma',ol=False)
    for k in (-1,0,1): P.add(B((k*.05,.345,.285),(.018,.19-.03*abs(k),.02),.005),'acciaio2',ol=False)
    P.add(tubo([(-.25,.555,-.01),(.25,.555,-.01)],[.07]*2,10),'acciaio2')
    for s in (-1,1): P.add(tubo([(s*.10,.42,-.22),(s*.11,.62,-.26),(s*.11,.86,-.25)],[.036,.038,.044],9),'acciaio2'); P.add(toro((s*.11,.86,-.25),.044,.012,'y',12,5),'oro',ol=False)
    P.add(tubo([(0,.62,0),(0,.82,0)],[.062,.062],10),'acciaio2'); P.add(toro((0,.70,0),.066,.014,'y',14,5),'oro',ol=False); P.add(toro((0,.75,0),.066,.014,'y',14,5),'oro',ol=False)
    manometro(P,(.135,.505,.185),.05,.5); return P,1500
def a_testa():
    P=Pz('a_testa'); P.add(tornio([(.07,-.06),(.08,-.02),(.145,.01),(.155,.05),(.155,.21),(.135,.26),(.06,.29)],20),'acciaio'); P.add(tornio([(.158,.045),(.168,.055),(.168,.075),(.158,.085)],20,tappi=False),'oro'); P.add(tornio([(.04,.285),(.04,.35),(.055,.36),(.05,.38)],10),'oro')
    for s in (-1,1): P.add(tornio([(.050,0),(.054,.02),(.044,.035)],14,asse='z',c=(s*.066,.155,.128)),'oro'); P.add(tornio([(.040,.022),(.004,.032)],12,asse='z',c=(s*.066,.155,.128)),'gemma',ol=False); P.add(tornio([(.045,0),(.045,.03),(.02,.045)],10,asse='x',c=(s*.150,.13,0) if s>0 else (-.195,.13,0)),'acciaio2')
    for k in range(4): P.add(B((0,.090-.018*k,.150),(.10-.012*k,.008,.02),.002),'scuro',ol=False)
    return P,900
def a_braccio():
    P=Pz('a_braccio'); P.add(sfera((0,.0,0),(.105,.095,.10),14,9),'stoffa3'); P.add(tornio([(.098,-.02),(.108,0),(.098,.02)],16,tappi=False),'oro',ol=False); P.add(tubo([(0,-.06,0),(0,-.31,0)],[.048,.044],10),'acciaio2'); P.add(tubo([(.04,-.08,.03),(.04,-.30,.03)],[.016]*2,6),'acciaio',ol=False); P.add(sfera((0,-.34,0),.058,10,7),'oro'); return P,520
def a_avamb():
    P=Pz('a_avamb'); P.add(tornio([(.050,-.30),(.085,-.27),(.088,-.12),(.060,-.04)],14),'stoffa3'); P.add(tornio([(.090,-.25),(.098,-.235),(.098,-.215),(.090,-.20)],14,tappi=False),'oro')
    for a in (-.9,.9,PI): d=(math.sin(a)*.055,math.cos(a)*.055); P.add(tubo([(d[0],-.29,d[1]),(d[0]*1.5,-.35,d[1]*1.5),(d[0]*.7,-.415,d[1]*.7)],[.022,.020,.008],6),'acciaio2')
    return P,520
def a_coscia():
    P=Pz('a_coscia'); P.add(sfera((0,0,0),.085,12,8),'oro'); P.add(tubo([(0,-.04,0),(0,-.45,0)],[.062,.050],11),'acciaio2'); P.add(tubo([(0,-.08,.055),(0,-.40,.055)],[.020]*2,7),'acciaio',ol=False); P.add(tornio([(.074,-.22),(.082,-.21),(.082,-.15),(.074,-.14)],13,tappi=False),'stoffa3'); P.add(sfera((0,-.48,0),(.072,.066,.076),10,7),'oro'); return P,520
def a_stinco():
    P=Pz('a_stinco'); P.add(tornio([(.052,-.40),(.090,-.34),(.094,-.18),(.062,-.05)],14),'stoffa3'); P.add(tornio([(.095,-.29),(.103,-.28),(.103,-.26),(.095,-.25)],14,tappi=False),'oro',ol=False); rivetti(P,[(0,-.14,.088),(0,-.34,.092)],.014); return P,360
def a_piede():
    P=Pz('a_piede'); P.add(scolpisci([scatola((0,.03,.045),(.17,.09,.30),.03,2),sfera((0,.06,-.01),(.075,.07,.08))],.018,240,2),'acciaio2'); P.add(B((0,.075,.12),(.14,.03,.10),.01),'oro',ol=False); return P,300
def a_chiave():
    """chiave inglese gigante, in mano"""
    P=Pz('a_chiave'); P.add(tubo([(0,-.34,0),(0,.62,0)],[.034,.040],9,flat=.7,su=(0,0,1)),'acciaio'); P.add(tornio([(.048,-.36),(.052,-.32),(.048,-.14),(.04,-.12)],10),'stoffa')
    P.add(piastra([(-.10,.58),(.10,.58),(.17,.74),(.17,.98),(.07,1.02),(.07,.84),(-.05,.84),(-.05,.96),(-.17,.92),(-.17,.72)],.085,.012,'xy'),'acciaio'); P.add(tornio([(.045,-.06),(.045,.06)],12,asse='z',c=(0,.70,0)),'oro',ol=False); return P,520
def l_cappotto():
    P=Pz('l_cappotto'); n=26; W=[];F=[]
    for j,(r,y) in enumerate(((.17,.12),(.185,-.02),(.23,-.28),(.30,-.58),(.37,-.86))):
        for i in range(n+1): a=TAU*(.035+.93*i/n); k=1+(.05*math.sin(a*7))*j/4; W.append((math.sin(a)*r*k,y+(.05*math.sin(a*6+1) if j==4 else 0),math.cos(a)*r*k))
    for j in range(4):
        for i in range(n): b=j*(n+1)+i; F.append((b,b+1,b+n+2,b+n+1))
    import numpy as _n; P.add((_n.array(W),F),'stoffa2'); P.add((_n.array(W)*_n.array((.95,1,.95)),[f[::-1] for f in F]),'scuro',ol=False); P.add(tornio([(.178,.04),(.195,.06),(.195,.10),(.178,.12)],20,tappi=False),'cuoio'); P.add(B((0,.08,.19),(.07,.07,.02),.008),'oro',ol=False); return P,700
def l_busto():
    P=Pz('l_busto'); P.add(scolpisci([sfera((0,.18,0),(.165,.20,.125)),sfera((0,.42,0),(.215,.20,.145)),sfera((0,.56,0),(.16,.09,.11))],.02,520,3),'stoffa2')
    for s in (-1,1): P.add(piastra([(s*.015,.52),(s*.12,.60),(s*.13,.45),(s*.05,.26)],.03,.006,'xy'),'scuro') if 0 else P.add(muovi(piastra([(s*.0,.50),(s*.11,.62),(s*.135,.46),(s*.03,.24)],.022,.005,'xy'),None,(0,0,.135)),'stoffa'); P.add(tubo([(s*.13,.60,.07),(s*.16,.70,-.02),(s*.09,.72,-.11)],[.018,.022,.018],6,8,flat=.4),'stoffa'); rivetti(P,[(s*.055,.12+.085*i,.135+.018*i-.004*i*i) for i in range(4)],.014)
    P.add(tubo([(-.10,.16,.14),(-.03,.10,.15),(.05,.14,.145)],[.006]*3,5),'oro',ol=False); P.add(tornio([(.07,.60),(.075,.66),(.06,.82)],12),'lana'); return P,900
def l_testa():
    """testa a lanterna con la tuba"""
    P=Pz('l_testa'); P.add(tornio([(.05,-.05),(.06,-.02),(.115,.0),(.12,.03),(.10,.04)],6),'oro'); P.add(tornio([(.095,.03),(.125,.22),(.11,.235),(.01,.24)],6),'gemma',ol=False)
    for k in range(6): a=TAU*k/6; P.add(tubo([(math.cos(a)*.108,.03,math.sin(a)*.108),(math.cos(a)*.140,.235,math.sin(a)*.140)],[.012]*2,5),'oro')
    P.add(tornio([(.10,.225),(.245,.235),(.25,.25),(.145,.262),(.135,.30),(.150,.50),(.145,.515),(.01,.52)],24),'scuro'); P.add(tornio([(.139,.275),(.146,.28),(.146,.325),(.140,.33)],24,tappi=False),'stoffa'); P.add(sfera((.06,.135,.108),.016,6,4),'scuro',ol=False); P.add(sfera((-.06,.135,.108),.016,6,4),'scuro',ol=False); return P,760
def l_braccio():
    P=Pz('l_braccio'); P.add(scolpisci([sfera((0,0,0),(.085,.08,.085)),tubo([(0,-.02,0),(0,-.33,0)],[.070,.058],9)],.016,260,2),'stoffa2'); P.add(tornio([(.05,.05),(.098,.02),(.092,.0)],12),'stoffa',ol=False); return P,360
def l_avamb():
    P=Pz('l_avamb'); P.add(tubo([(0,.0,0),(0,-.24,0)],[.058,.070],10),'stoffa2'); P.add(tornio([(.066,-.26),(.082,-.25),(.080,-.18),(.066,-.17)],12),'stoffa'); P.add(scolpisci([sfera((0,-.32,0),(.045,.052,.04)),sfera((0,-.37,.01),(.04,.04,.035))],.012,130,2),'lana'); return P,340
def l_asta():
    """l'asta per accendere i lampioni"""
    P=Pz('l_asta'); P.add(tubo([(0,-.85,0),(0,1.42,0)],[.024,.022],8),'acciaio2'); P.add(tornio([(.03,-.88),(.04,-.80),(.03,-.76)],8),'oro'); P.add(tornio([(.03,1.36),(.06,1.40),(.10,1.46),(.10,1.48)],6),'oro'); P.add(tornio([(.07,1.47),(.10,1.70),(.01,1.71)],6),'gemma',ol=False)
    for k in range(6): a=TAU*k/6; P.add(tubo([(math.cos(a)*.092,1.47,math.sin(a)*.092),(math.cos(a)*.122,1.72,math.sin(a)*.122)],[.009]*2,4),'oro',ol=False)
    P.add(tornio([(.14,1.71),(.15,1.73),(.07,1.82),(.02,1.90)],6),'oro'); P.add(tubo([(0,1.2,0),(.10,1.24,0),(.16,1.36,0),(.12,1.42,0)],[.013]*4,5),'oro',ol=False); return P,640
def c_corpo():
    P=Pz('c_corpo'); P.add(tornio([(.02,-.34),(.10,-.28),(.165,-.10),(.165,.06),(.11,.20),(.04,.24)],16,asse='z',c=(0,.42,-.02)),'acciaio2')
    for z in (-.18,0,.12): P.add(tornio([(.168 if z!=.12 else .145,-.015),(.178 if z!=.12 else .155,0),(.168 if z!=.12 else .145,.015)],16,asse='z',c=(0,.42,z-.02),tappi=False),'oro',ol=False)
    P.add(sfera((0,.56,.22),(.115,.11,.13),14,9),'acciaio2'); P.add(tubo([(0,.56,.32),(0,.53,.46),(0,.46,.56)],[.055,.036,.005],8),'oro')
    for s in (-1,1): P.add(tornio([(.038,0),(.044,.012),(.034,.024)],12,asse='x',c=(s*.095 if s>0 else -.119,.59,.25)),'oro',ol=False); P.add(sfera((s*.118,.59,.25),.028,8,6),'gemma',ol=False); P.add(tubo([(s*.06,.28,.02),(s*.07,.14,.08),(s*.07,.08,.16)],[.018,.014,.005],6),'oro',ol=False)
    for k in range(-2,3): a=k*.24; P.add(tubo([(0,.42,-.32),(math.sin(a)*.2,.43,-.50),(math.sin(a)*.42,.46,-.74)],[.02,.045,.018],6,flat=.22,su=(0,1,0)),'acciaio' if k%2 else 'acciaio2')
    ch=muovi(piastra([(-.03,-.05),(.03,-.05),(.03,.05),(.07,.05),(.07,.12),(-.07,.12),(-.07,.05),(-.03,.05)],.02,.003,'xy'),None,(0,.64,-.10)); P.add(ch,'oro'); P.add(tornio([(.04,.18),(.045,.19),(.03,.34),(.01,.35)],12,c=(0,.40,-.06)),'acciaio2') if 0 else None; return P,1300
def c_ala():
    P=Pz('c_ala'); P.add(sfera((0,0,0),.055,9,6),'oro'); P.add(tubo([(0,0,0),(.24,.14,0),(.50,.10,-.02)],[.035,.030,.018],7),'oro')
    for i in range(7): t=i/6; o=np.array((lerp(.05,.48,t),lerp(.03,.11,math.sin(t*PI/2)),-.005*i)); a=lerp(-1.45,-.10,t); l=lerp(.30,.56,t); d=np.array((math.cos(a),math.sin(a),0)); P.add(tubo([o,o+d*l*.55,o+d*l],[.034,.052,.010],6,8,flat=.18,su=(0,0,1)),'acciaio' if i%2 else 'acciaio2')
    rivetti(P,[(lerp(.06,.46,i/4),lerp(.05,.125,math.sin(i/4*PI/2)),.03) for i in range(5)],.014); return P,900
def m_bulloni():
    """ferraglia che galleggia nella morchia"""
    P=Pz('m_bulloni'); rr=random.Random(8)
    for i in range(5):
        a=TAU*i/5+.3; r=.40; c=(math.sin(a)*r,.30+.10*(i%3),math.cos(a)*r*.92); R=base((math.sin(a),.3,math.cos(a)))
        if i%2: P.add(muovi(piastra([(math.cos(TAU*k/6)*.10,math.sin(TAU*k/6)*.10) for k in range(6)],.07,.008,'xy',buchi=[[(math.cos(TAU*k/8)*.05,math.sin(TAU*k/8)*.05) for k in range(8)]]),R,c),'acciaio')
        else:
            pts=[]
            for k in range(9):
                for d,q in ((-.3,.80),(-.17,1.),(.17,1.),(.3,.80)): b=TAU*(k+d)/9; pts.append((math.cos(b)*q*.135,math.sin(b)*q*.135))
            P.add(muovi(piastra(pts,.045,.005,'xy',buchi=[[(math.cos(TAU*k/8)*.05,math.sin(TAU*k/8)*.05) for k in range(8)]]),R,c),'oro')
    P.add(muovi(piastra([(math.cos(TAU*k/6)*.20,math.sin(TAU*k/6)*.20) for k in range(6)],.10,.012,'xy',buchi=[[(math.cos(TAU*k/10)*.10,math.sin(TAU*k/10)*.10) for k in range(10)]]),euler(PI/2-.2,0,.12),(0,.93,0)),'oro'); return P,900
def b_busto():
    P=Pz('b_busto'); P.add(tornio([(.55,.0),(.80,.12),(1.04,.50),(1.10,1.0),(1.04,1.50),(.80,1.86),(.42,2.04),(.22,2.08)],30,sz=.92),'stoffa')
    for y,r in ((.50,1.04),(1.50,1.04)): P.add(tornio([(r,-.07),(r+.04,-.06),(r+.04,.06),(r,.07)],30,c=(0,y,0),sz=.92,tappi=False),'acciaio2'); rivetti(P,[(x,q,z*.92) for x,q,z in giro(22,r+.045,y)],.036)
    c=(0,.98,.90); P.add(tornio([(.52,0),(.58,.06),(.52,.16)],26,asse='z',c=c),'acciaio2'); P.add(tornio([(.46,.11),(.01,.13)],22,asse='z',c=c),'gemma',ol=False)
    for k in range(-2,3): P.add(B((k*.17,.98,1.08),(.06,.88-.12*abs(k),.06),.014),'acciaio2',ol=False)
    P.add(piastra([(-.42,1.50),(.42,1.50),(.30,1.62),(-.30,1.62)],.10,.015,'xy'),'oro') if 0 else None
    manometro(P,(-.52,1.62,.70),.17,-.7); manometro(P,(.54,1.60,.70),.14,1.1)
    P.add(tubo([(-1.22,1.56,.04),(1.22,1.56,.04)],[.26,.26],16),'acciaio2')
    for s in (-1,1): P.add(tubo([(s*.42,1.5,-.72),(s*.46,2.1,-.92),(s*.46,2.95,-.92)],[.15,.16,.16],13),'acciaio2'); P.add(tornio([(.16,0),(.22,.03),(.22,.14),(.17,.17)],14,c=(s*.46,2.88,-.92)),'oro'); P.add(tubo([(s*.80,.3,.55),(s*1.10,.8,.50),(s*.95,1.5,.45)],[.055]*3,8,12),'oro',ol=False)
    return P,3600
def b_bacino():
    P=Pz('b_bacino'); P.add(tornio([(.40,-.16),(.66,-.06),(.70,.10),(.56,.22)],24),'acciaio2'); P.add(tubo([(-.74,-.22,0),(.74,-.22,0)],[.16]*2,12),'acciaio'); P.add(tornio([(.70,.0),(.74,.03),(.74,.09),(.69,.12)],24,tappi=False),'oro'); return P,620
def b_testa():
    """bombetta, monocolo e baffi d'ottone"""
    P=Pz('b_testa'); P.add(tornio([(.22,-.34),(.34,-.24),(.38,-.02),(.36,.18),(.26,.28)],22),'acciaio')
    P.add(tornio([(.30,.16),(.56,.17),(.60,.20),(.55,.24),(.37,.25),(.37,.38),(.32,.52),(.18,.60),(.01,.62)],28),'scuro'); P.add(tornio([(.375,.245),(.388,.25),(.388,.33),(.375,.335)],26,tappi=False),'stoffa')
    P.add(tornio([(.125,0),(.135,.03),(.11,.06)],18,asse='z',c=(.15,.02,.31)),'oro'); P.add(tornio([(.10,.04),(.005,.055)],16,asse='z',c=(.15,.02,.31)),'gemma',ol=False); P.add(tornio([(.07,0),(.075,.02),(.06,.035)],14,asse='z',c=(-.15,.02,.325)),'acciaio2'); P.add(tornio([(.055,.02),(.004,.03)],12,asse='z',c=(-.15,.02,.325)),'gemma',ol=False); P.add(tubo([(.27,.0,.28),(.32,-.16,.16),(.28,-.30,.05)],[.010]*3,5),'oro',ol=False)
    for s in (-1,1): P.add(tubo([(s*.02,-.10,.40),(s*.16,-.16,.42),(s*.34,-.12,.34),(s*.46,.0,.26),(s*.44,.10,.24)],[.055,.085,.070,.035,.008],10,20),'oro')
    P.add(sfera((0,-.06,.40),(.055,.075,.06),10,7),'stoffa3',ol=False)
    for k in range(4): P.add(B((-.105+.07*k,-.235,.315),(.05,.07,.03),.008),'lana',ol=False)
    return P,1900
def b_spalla(P,s=1):
    P.add(sfera((0,0,0),(.46,.44,.44),18,12),'stoffa'); P.add(tornio([(.44,-.06),(.49,-.03),(.49,.03),(.44,.06)],22,tappi=False),'oro'); P.add(tubo([(0,-.3,0),(0,-1.18,0)],[.20,.18],13),'acciaio2'); P.add(tubo([(.16,-.35,.14),(.16,-1.10,.14)],[.06]*2,8),'acciaio',ol=False); P.add(tubo([(-.16,-.35,.14),(-.16,-1.10,.14)],[.06]*2,8),'acciaio',ol=False); P.add(sfera((0,-1.22,0),.25,14,9),'oro')
def b_maglio():
    P=Pz('b_maglio'); b_spalla(P); P.add(tornio([(.22,-1.95),(.30,-1.90),(.32,-1.45),(.22,-1.32)],18),'stoffa3'); fascia(P,.32,-1.7,.09,.03,18,'acciaio2',riv=10,rr=.025)
    P.add(B((0,-2.34,.04),(.82,.66,1.06),.07),'acciaio'); P.add(B((0,-2.34,.60),(.94,.78,.14),.04),'acciaio2'); P.add(B((0,-2.34,-.52),(.94,.78,.14),.04),'acciaio2'); rivetti(P,[(x,y,.68) for x in (-.36,.36) for y in (-2.62,-2.06)],.05); P.add(B((0,-2.34,.675),(.5,.4,.02),.01),'gemma',ol=False); return P,2000
def b_tenaglia():
    P=Pz('b_tenaglia'); b_spalla(P); P.add(tornio([(.20,-1.92),(.28,-1.86),(.30,-1.48),(.22,-1.32)],18),'stoffa3'); fascia(P,.30,-1.66,.09,.03,18,'acciaio2',riv=10,rr=.025); P.add(sfera((0,-2.0,0),.21,12,8),'acciaio2')
    for a in (0,TAU/3,2*TAU/3): d=(math.sin(a),math.cos(a)); P.add(tubo([(d[0]*.12,-2.02,d[1]*.12),(d[0]*.46,-2.22,d[1]*.46),(d[0]*.48,-2.52,d[1]*.48),(d[0]*.14,-2.86,d[1]*.14)],[.11,.12,.10,.02],9,16),'acciaio'); P.add(sfera((d[0]*.46,-2.24,d[1]*.46),.075,8,6),'oro',ol=False)
    return P,2000
def b_gamba():
    P=Pz('b_gamba'); P.add(sfera((0,-.10,0),.30,14,9),'oro'); P.add(tubo([(0,-.15,0),(0,-.62,0)],[.20,.19],13),'acciaio2'); P.add(tornio([(.24,-1.08),(.34,-1.02),(.36,-.72),(.27,-.56)],18),'stoffa'); fascia(P,.355,-.80,.08,.02,18,'oro'); P.add(scolpisci([scatola((0,-1.12,.10),(.74,.26,.98),.08,2)],.05,220,2),'acciaio2'); P.add(B((0,-1.06,.48),(.60,.16,.26),.04),'oro'); return P,1200
AUTOMI=dict(a_bacino=a_bacino,a_busto=a_busto,a_testa=a_testa,a_braccio=a_braccio,a_avamb=a_avamb,a_coscia=a_coscia,a_stinco=a_stinco,a_piede=a_piede,a_chiave=a_chiave,l_cappotto=l_cappotto,l_busto=l_busto,l_testa=l_testa,l_braccio=l_braccio,l_avamb=l_avamb,l_asta=l_asta,c_corpo=c_corpo,c_ala=c_ala,m_bulloni=m_bulloni,b_busto=b_busto,b_bacino=b_bacino,b_testa=b_testa,b_maglio=b_maglio,b_tenaglia=b_tenaglia,b_gamba=b_gamba)
PAL_AUTOMI=dict(PAL_FERRO,stoffa2=0x2f4a52,stoffa=0x9a2c26,cuoio=0x3a2a20)
