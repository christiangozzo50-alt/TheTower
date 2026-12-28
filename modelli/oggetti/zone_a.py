"""Armeria, Biblioteca, Serra pensile (piani 11-40): arredi delle stanze e pezzi con cui si scrive il numero del piano.
Misure del gioco: un eroe è alto 1,9; il muro sta a z=0 e la stanza è verso +z."""
from lib import *
from cantina import B,asse,pietra,slp,candela,arcopietre,R_
from cantine import cranio,osso,catena
I_=np.eye(3)
def G(P,fn,R=None,c=(0,0,0),k=1.):
    """monta su P quello che fn disegna, girato e spostato"""
    Q=Pezzo('_'); fn(Q)
    for q in Q.p: w,f=muovi((q[0],q[1]),I_ if R is None else R,c,k); P.p.append((w,f)+tuple(q[2:]))
def cil(P,a,b,r,slot,n=7,r2=None,ol=True): P.add(tubo([a,b],[r,r if r2 is None else r2],n,2),slot,ol=ol)
def pal(P,c,r,slot,n=9,ol=True): P.add(sfera(c,r if isinstance(r,tuple) else (r,r,r),n,max(5,n*2//3)),slot,ol=ol)
def cassone(P,w,h,d,s1='cuoio',s2='cuoio2',y=0):
    asse(P,(0,y+h/2,d/2),(w,h,d),s2)
    for s in(-1,1): asse(P,(s*(w/2-.04),y+h/2,d/2+.02),(.12,h+.03,d+.03),s1)
def ripiani(P,w,h,d,ys,s1='cuoio',s2='cuoio2',fondo=True):
    if fondo: P.add(B((0,h/2,.03),(w-.1,h-.05,.05)),'scuro',ol=False)
    for s in(-1,1): asse(P,(s*w/2,h/2,d/2),(.11,h,d),s1)
    for y in ys: asse(P,(0,y,d/2),(w,.08,d-.02),s2)
def fiamma(P,c,k=1.): P.add(tornio([(.02*k,0),(.055*k,.05*k),(.035*k,.13*k),(.004,.21*k)],7,c=c),'gemma',ol=False)
# ---- armi stilizzate, impugnatura nell'origine, punta verso +y
def spada(P,L=1.2,w=.12):
    P.add(piastra([(-w/2,.12),(w/2,.12),(w*.42,L*.86),(0,L),(-w*.42,L*.86)],.045,.014,'xy'),'acciaio'); P.add(B((0,.09,0),(w*3.0,.07,.08),.02),'oro'); cil(P,(0,.06,0),(0,-.20,0),.034,'cuoio'); pal(P,(0,-.24,0),.055,'oro',7)
def ascia(P,L=1.3):
    cil(P,(0,-.1,0),(0,L,0),.036,'cuoio2')
    for s in(-1,1): P.add(piastra([(s*.03,L-.10),(s*.03,L-.34),(s*.30,L-.48),(s*.38,L-.22),(s*.30,L+.02)],.05,.014,'xy'),'acciaio')
    P.add(B((0,L-.22,0),(.10,.30,.09),.02),'acciaio2')
def lancia(P,L=2.5): cil(P,(0,0,0),(0,L,0),.030,'cuoio2',6); P.add(piastra([(0,L-.06),(.10,L+.12),(0,L+.42),(-.10,L+.12)],.045,.014,'xy'),'acciaio'); P.add(tornio([(.045,L-.12),(.05,L)],7),'oro')
def scudo_(P,c,r,slot,forma=0,emb='oro'):
    x,y,z=c
    if forma==0: P.add(tornio([(r,0),(r,.05),(r*.6,.10),(.01,.13)],20,asse='z',c=c),slot); P.add(toro((x,y,z+.05),r,.045*r/.5,'z',22,6),'acciaio2'); P.add(tornio([(r*.28,.10),(r*.22,.20),(.01,.25)],12,asse='z',c=c),emb)
    else:
        q=[(-r*.82,r*.85),(0,r*.98),(r*.82,r*.85),(r*.80,0),(r*.48,-r*.68),(0,-r*1.12),(-r*.48,-r*.68),(-r*.80,0)]
        P.add(muovi(piastra([(a*1.10,b*1.10) for a,b in q],.05,.012,'xy'),I_,(x,y,z+.02)),'acciaio2'); P.add(muovi(piastra(q,.06,.015,'xy',bomb=.04),I_,(x,y,z+.07)),slot)
        P.add(B((x,y-.05*r,z+.12),(.20*r,1.75*r,.03)),emb,ol=False); P.add(B((x,y+.25*r,z+.12),(1.45*r,.20*r,.03)),emb,ol=False)
def elmo_(P,c,k=1,piuma='stoffa'):
    def f(Q):
        Q.add(tornio([(.17,-.20),(.19,-.05),(.20,.06),(.15,.19),(.05,.25),(.01,.255)],16),'acciaio'); Q.add(B((0,.0,.18),(.26,.035,.06),.01),'scuro',ol=False); Q.add(B((0,-.07,.185),(.035,.18,.05),.01),'oro',ol=False); Q.add(toro((0,-.19,0),.18,.022,'y',18,5),'oro')
        Q.add(tubo([(0,.22,.08),(0,.38,.02),(0,.36,-.14),(0,.18,-.27)],[.03,.065,.065,.02],7,8),piuma)
    G(P,f,None,c,k)
# ============================================================ ARMERIA
def fregio_a():
    """trofeo sulla lesena: scudo con due spade incrociate"""
    P=Pezzo('fregio')
    for s in(-1,1): G(P,lambda Q:spada(Q,1.35,.12),euler(0,0,s*.75),(-s*.42,-.42,.06))
    scudo_(P,(0,0,.08),.40,'stoffa',1); return P,900
def lance():
    """rastrelliera con lance, alabarde e una scopa finita lì per sbaglio"""
    P=Pezzo('lance')
    for y in(.50,1.55): asse(P,(0,y,.22),(2.7,.13,.16),'cuoio')
    for s in(-1,1): asse(P,(s*1.28,.95,.18),(.14,1.9,.18),'cuoio')
    asse(P,(0,.06,.26),(2.7,.12,.50),'cuoio2')
    for i,x in enumerate((-1.02,-.62,-.20,.22,.98)): G(P,(lambda Q:lancia(Q,2.3)) if i%2==0 else (lambda Q:ascia(Q,2.35)),euler(-.06,0,(i%3-1)*.03),(x,.12,.36))
    cil(P,(.60,.95,.36),(.62,2.3,.30),.030,'cuoio2'); P.add(rumore(tornio([(.05,.95),(.10,.85),(.20,.30),(.17,.16)],10,c=(.60,0,.38)),.02,8),'stoffa3'); P.add(toro((.60,.80,.38),.115,.018,'y',12,4),'stoffa'); return P,2200
def armatura():
    """armatura completa sul suo piedistallo, spada in mano"""
    P=Pezzo('armatura'); pietra(P,(0,.10,.0),(1.1,.20,.85),'capelli'); pietra(P,(0,.26,.0),(.9,.13,.68),'pelo')
    for s in(-1,1):
        P.add(tubo([(s*.15,.36,.02),(s*.16,.75,.04),(s*.14,1.18,0)],[.085,.10,.125],9,8),'acciaio'); pal(P,(s*.16,.78,.09),.085,'oro',8); P.add(muovi(rumore(sfera((0,0,0),(.09,.06,.17),9,6),.004,4),None,(s*.16,.38,.08)),'acciaio2')
        P.add(sfera((s*.36,1.80,0),(.17,.13,.17),12,7),'acciaio'); P.add(toro((s*.36,1.74,0),.15,.020,'y',14,5),'oro'); P.add(tubo([(s*.38,1.74,0),(s*.44,1.45,.08),(s*.20,1.25,.32)],[.075,.07,.06],8,8),'acciaio'); pal(P,(s*.18,1.24,.33),.075,'acciaio2',8)
    P.add(tornio([(.22,1.14),(.20,1.28),(.27,1.55),(.29,1.75),(.20,1.90),(.10,1.94)],16,sz=.78),'acciaio'); P.add(toro((0,1.26,0),.215,.032,'y',18,5,sz=.8),'cuoio'); P.add(piastra([(-.13,1.24),(.13,1.24),(.10,.86),(0,.78),(-.10,.86)],.03,.008,'xy'),'stoffa'); w=P.p[-1]; P.p[-1]=(w[0]+np.array((0,0,.20)),)+w[1:]
    elmo_(P,(0,2.16,0),1.05); G(P,lambda Q:spada(Q,1.0,.13),euler(0,0,PI),(0,1.30,.38)); return P,3200
def manichino():
    """manichino d'allenamento pieno di frecce, con la faccia disegnata"""
    P=Pezzo('manichino'); cil(P,(0,0,0),(0,1.0,0),.07,'cuoio')
    for a in(0,PI/2): P.add(muovi(B((0,.05,0),(1.0,.10,.12),.015),euler(0,a+.4,0)),'cuoio')
    P.add(rumore(tornio([(.14,.85),(.27,.98),(.30,1.30),(.25,1.55),(.10,1.64)],14,sz=.8),.02,5),'stoffa3'); P.add(rumore(sfera((0,1.84,0),(.22,.24,.21),14,9),.015,5),'lana'); cil(P,(-.72,1.42,0),(.72,1.46,0),.055,'cuoio2')
    for s in(-1,1): P.add(rumore(sfera((s*.70,1.44,0),(.10,.10,.10),8,6),.02,7),'stoffa3')
    for y in(1.02,1.28,1.52): P.add(toro((0,y,0),.285 if y<1.5 else .24,.018,'y',18,4,sz=.82),'cuoio')
    for s in(-1,1): 
        for t in(-1,1): P.add(muovi(B((0,0,0),(.09,.016,.012),.002),euler(0,0,t*PI/4),(s*.075,1.88,.205)),'scuro',ol=False)
    P.add(tubo([(-.09,1.74,.19),(0,1.71,.205),(.09,1.74,.19)],[.010]*3,4,6),'scuro',ol=False)
    for x,y,a in((.10,1.36,.3),(-.12,1.12,-.25),(.04,1.22,.05),(.12,1.95,.4)): cil(P,(x,y,.18),(x+a*.6,y+.10,.72),.012,'cuoio2',5); P.add(muovi(piastra([(-.04,0),(.04,0),(.04,.13),(-.04,.13)],.012,.002,'xy'),euler(PI/2-.2,a,0),(x+a*.55,y+.09,.62)),'stoffa',ol=False)
    return P,2100
def bersaglio():
    """bersaglio di paglia sul cavalletto"""
    P=Pezzo('bersaglio')
    for s in(-1,1): cil(P,(s*.60,0,.45),(s*.22,2.1,.05),.045,'cuoio')
    cil(P,(0,0,-.35),(0,1.9,.02),.045,'cuoio'); R=euler(-.14,0,0); c=(0,1.18,.36)
    P.add(muovi(tornio([(.80,-.10),(.82,.04),(.78,.10),(.01,.10)],24,asse='z'),R,c),'stoffa3')
    for r,s,z in((.64,'stoffa',.105),(.46,'lana',.112),(.29,'stoffa',.119),(.12,'oro',.126)): P.add(muovi(tornio([(r,z),(.01,z+.002)],20,asse='z',tappi=False),R,c),s,ol=False)
    for x,y in((.05,.04),(.30,-.22),(-.36,.30)): cil(P,(x,1.18+y,.50),(x+.05,1.26+y,.98),.012,'cuoio2',5); P.add(muovi(piastra([(-.04,0),(.04,0),(.04,.13),(-.04,.13)],.012,.002,'xy'),euler(PI/2-.17,0,.6),(x+.045,1.245+y,.86)),'iride',ol=False)
    return P,1200
def scudi():
    """parete di scudi: tre appesi con le lance dietro"""
    P=Pezzo('scudi')
    for s in(-1,1): G(P,lambda Q:lancia(Q,2.2),euler(0,0,s*1.05),(-s*1.05,-.62,.05))
    scudo_(P,(0,.05,.10),.62,'stoffa',1); scudo_(P,(-1.02,.02,.05),.45,'iride',0); scudo_(P,(1.02,.02,.05),.45,'stoffa2',0); return P,1900
def mola():
    """mola a pedale con le scintille e la spada da affilare"""
    P=Pezzo('mola')
    for s in(-1,1): cil(P,(-.45,0,s*.26),(0,.85,s*.22),.05,'cuoio'); cil(P,(.45,0,s*.26),(0,.85,s*.22),.05,'cuoio')
    P.add(rumore(tornio([(.02,-.10),(.52,-.10),(.54,-.04),(.54,.04),(.52,.10),(.02,.10)],26,asse='z',c=(0,.86,0)),.008,5),'pelo'); P.add(tornio([(.10,-.30),(.10,.30)],10,asse='z',c=(0,.86,0)),'acciaio2')
    cil(P,(0,.86,.30),(.18,.70,.34),.03,'acciaio2'); cil(P,(.18,.70,.30),(.18,.70,.50),.035,'cuoio2'); G(P,lambda Q:spada(Q,1.2,.13),euler(0,0,1.45),(1.15,1.26,.0))
    asse(P,(1.3,.30,0),(.55,.60,.5),'cuoio2'); asse(P,(1.3,.63,0),(.65,.07,.6),'cuoio')
    for i in range(9): a=2.2+i*.13; r=.62+R_.random()*.5; pal(P,(math.cos(a)*r,.95+math.sin(a)*r*.75,.05),.022,'gemma',5,False)
    return P,1700
def bombarda():
    """bombarda sul suo carretto con la piramide di palle"""
    P=Pezzo('bombarda'); R=euler(0,0,-PI/2+.28)
    P.add(muovi(tornio([(.02,-.62),(.12,-.56),(.24,-.46),(.29,-.30),(.25,.10),(.21,.62),(.27,.66),(.27,.78),(.16,.79),(.15,.60)],20),R,(-.1,.76,0)),'acciaio2')
    for t,r in((-.18,.285),(.18,.25),(.46,.235)): P.add(muovi(toro((0,t,0),r,.028,'y',20,5),R,(-.1,.76,0)),'oro')
    for s in(-1,1): P.add(toro((-.05,.38,s*.36),.34,.045,'z',20,6),'cuoio'); [cil(P,(-.05-math.cos(a)*.33,.38-math.sin(a)*.33,s*.36),(-.05+math.cos(a)*.33,.38+math.sin(a)*.33,s*.36),.028,'cuoio2',5) for a in(0,PI/4,PI/2,PI*.75)]; P.add(tornio([(.08,-.05),(.08,.05)],10,asse='z',c=(-.05,.38,s*.38)),'acciaio2')
    asse(P,(-.45,.45,0),(1.2,.16,.44),'cuoio2',euler(0,0,.24))
    for x,y,z in((1.05,.17,-.18),(1.40,.17,-.18),(1.22,.17,.13),(1.22,.45,-.06),(1.60,.17,.16)): pal(P,(x,y,z),.175,'acciaio2',12)
    return P,2400
def bancoarmi():
    """banco dell'armiere con elmi, guanti e una pinza"""
    P=Pezzo('bancoarmi'); asse(P,(0,.92,.40),(2.5,.13,.84),'cuoio2')
    for s in(-1,1): asse(P,(s*1.05,.44,.40),(.18,.88,.70),'cuoio')
    asse(P,(0,.24,.40),(2.1,.09,.60),'cuoio'); elmo_(P,(-.78,1.19,.40),1.0,'iride'); elmo_(P,(.0,1.19,.36),1.0,'stoffa'); G(P,lambda Q:spada(Q,.95,.12),euler(PI/2,0,0)@euler(0,0,PI/2-.2),(1.10,1.02,.52))
    for x in(-.6,-.1,.4): P.add(rumore(tornio([(.19,.29),(.21,.36),(.20,.60)],10,c=(x,0,.40)),.01,5),'acciaio'); 
    scudo_(P,(.92,.62,.72),.28,'stoffa',0); return P,2700
def frecce():
    """botte piena di frecce e archi appoggiati"""
    P=Pezzo('frecce'); P.add(rumore(tornio([(.30,0),(.36,.22),(.36,.55),(.31,.80),(.27,.80),(.27,.70)],16),.006,5),'cuoio2')
    for y,r in((.14,.345),(.66,.35)): P.add(toro((0,y,0),r,.020,'y',20,4),'acciaio2')
    for i in range(13):
        a=i*2.4; r=.05+.19*math.sqrt(i/13); x,z=math.cos(a)*r,math.sin(a)*r; X,Y,Z=x*1.8,1.25+R_.uniform(0,.22),z*1.8; cil(P,(x,.6,z),(X,Y,Z),.011,'stoffa3',4,ol=False); P.add(muovi(piastra([(-.05,-.18),(.05,-.18),(.05,0),(-.05,0)],.014,.002,'xy'),euler(0,a,0),(X,Y,Z)),('stoffa','lana','iride')[i%3])
    P.add(tubo([(.52,.03,.05),(.74,.55,.0),(.70,.95,-.02),(.74,1.35,-.04),(.50,1.88,-.10)],[.018,.034,.040,.034,.018],7,16),'cuoio'); cil(P,(.52,.03,.05),(.50,1.88,-.10),.007,'lana',4,ol=False); return P,1500
def n_spada():
    """spada coricata, lunga 1 lungo x"""
    P=Pezzo('n_spada'); G(P,lambda Q:spada(Q,1.0,.17),euler(0,0,-PI/2),(-.36,0,.07),.72); return P,230
def n_scudo():
    P=Pezzo('n_scudo'); scudo_(P,(0,0,.0),.40,'stoffa',0); return P,360
def n_elmo():
    P=Pezzo('n_elmo'); elmo_(P,(0,-.02,.20),1.25); return P,480
def n_freccia():
    """freccia piantata nel muro, vista da davanti di tre quarti"""
    P=Pezzo('n_freccia'); cil(P,(0,0,0),(.05,.16,.55),.022,'cuoio2',5)
    for a in(0,PI/2): P.add(muovi(piastra([(-.10,-.02),(.10,-.02),(.10,.16),(-.10,.16)],.016,.003,'xy'),euler(0,0,a)@euler(PI/2-.25,0,0),(.04,.13,.42)),'stoffa')
    pal(P,(.05,.165,.565),.035,'lana',6); return P,130
Z_ARMERIA=dict(fregio=fregio_a,lance=lance,armatura=armatura,manichino=manichino,bersaglio=bersaglio,scudi=scudi,mola=mola,bombarda=bombarda,bancoarmi=bancoarmi,frecce=frecce,n_spada=n_spada,n_scudo=n_scudo,n_elmo=n_elmo,n_freccia=n_freccia)
PAL_Z_ARMERIA=dict(pelo=0x8a7668,capelli=0x665648,cuoio=0x4a2e1e,cuoio2=0x86562f,acciaio=0xa9b1bd,acciaio2=0x4a4e5a,oro=0xd9a441,stoffa=0xb02e34,stoffa2=0x4c7a44,stoffa3=0xd0a04c,iride=0x3a62a8,lana=0xeadfc4,gemma=0xffb040)
# ============================================================ BIBLIOTECA
LIB=('stoffa','stoffa2','iride','stoffa3','bocca','cuoio2','pelle')
def libri(P,x0,x1,y,z,hm=.46,d=.30,buchi=.12):
    """una fila di libri, qualcuno storto e qualche vuoto"""
    x=x0
    while x<x1-.06:
        w=R_.uniform(.07,.15); h=hm*R_.uniform(.72,1.0)
        if x+w>x1: break
        if R_.random()<buchi: x+=w*1.6; continue
        a=R_.choice((0,0,0,0,0,-.13)); s=R_.choice(LIB); P.add(muovi(scatola((0,h/2,0),(w*.94,h,d),.012,1),euler(0,0,a),(x+w/2,y,z)),s); P.add(muovi(B((0,h*.78,d/2+.004),(w*.80,.022,.006),.001),euler(0,0,a),(x+w/2,y,z)),'oro',ol=False); x+=w+(.05 if a else 0)
def aperto(P,c,k=1.,R=None):
    """libro aperto, pagine in su"""
    def f(Q):
        for s in(-1,1):
            Q.add(piastra([(0,0),(s*.12,.05),(s*.30,.045),(s*.44,.0),(s*.44,-.03),(0,-.03)],.62,.006,'xy'),'lana'); Q.add(B((s*.23,-.035,0),(.48,.025,.68),.006),'stoffa')
            for i in range(5): Q.add(muovi(B((0,0,0),(.26,.004,.018),.001),euler(0,0,-s*.06),(s*.23,.058,-.22+i*.10)),'scuro',ol=False)
    G(P,f,R,c,k)
def gufo_(P,c,k=1.):
    def f(Q):
        Q.add(rumore(sfera((0,.26,0),(.20,.27,.18),14,10),.008,8),'cuoio2'); Q.add(sfera((0,.22,.07),(.14,.19,.12),12,8),'lana'); Q.add(sfera((0,.50,.02),(.19,.16,.16),14,9),'cuoio2')
        for s in(-1,1): Q.add(tornio([(.090,.0),(.085,.03),(.01,.04)],12,asse='z',c=(s*.082,.51,.145)),'lana',ol=False); pal(Q,(s*.078,.51,.185),(.052,.052,.02),'oro',9,False); pal(Q,(s*.075,.51,.202),(.028,.030,.012),'scuro',7,False); Q.add(piastra([(s*.06,.60),(s*.19,.60),(s*.20,.76)],.05,.01,'xy'),'cuoio2'); Q.add(sfera((s*.19,.27,-.01),(.05,.19,.13),8,7),'cuoio'); [pal(Q,(s*.07+t*.03,.0,.10),(.018,.02,.04),'stoffa3',5,False) for t in(-1,0,1)]
        Q.add(piastra([(-.03,.49),(.03,.49),(0,.42)],.05,.008,'xy'),'stoffa3'); w=Q.p[-1]; Q.p[-1]=(w[0]+np.array((0,0,.20)),)+w[1:]
    G(P,f,None,c,k)
def fregio_b():
    """gufo di guardia sulla lesena"""
    P=Pezzo('fregio'); asse(P,(0,-.42,.16),(.90,.12,.42),'cuoio2'); asse(P,(0,-.54,.12),(.62,.14,.30),'cuoio'); gufo_(P,(0,-.36,.20),1.25); return P,1100
def scaffalone():
    """libreria alta fino alle finestre, con lo stemma in cima"""
    P=Pezzo('scaffalone'); w,h=2.9,4.1; ripiani(P,w,h,.52,(.10,.76,1.42,2.08,2.74,3.40,4.05)); asse(P,(0,4.17,.28),(w+.34,.14,.66),'cuoio'); P.add(piastra([(-.62,0),(.62,0),(.40,.30),(0,.42),(-.40,.30)],.12,.02,'xy'),'cuoio'); q=P.p[-1]; P.p[-1]=(q[0]+np.array((0,4.24,.30)),)+q[1:]; pal(P,(0,4.42,.38),.09,'oro')
    for i,y in enumerate((.14,.80,1.46,2.12,2.78,3.44)):
        if i==2: libri(P,-1.36,-.30,y,.30); cranio(P,(.10,y+.13,.32),1.05,euler(0,-.3,0)); libri(P,.42,1.36,y,.30)
        elif i==4: libri(P,-1.36,.30,y,.30); [P.add(muovi(scatola((0,0,0),(.44,.08,.30),.012,1),euler(0,.1*j,0),(.86,y+.05+j*.085,.30)),LIB[j]) for j in range(4)]
        else: libri(P,-1.36,1.36,y,.30)
    return P,5200
def scaffale_b():
    """libreria bassa coi libri impilati sopra e la candela che cola"""
    P=Pezzo('scaffale'); ripiani(P,2.4,1.9,.48,(.10,.72,1.32,1.90)); libri(P,-1.12,1.12,.14,.28); libri(P,-1.12,1.12,.76,.28,.44); libri(P,-1.12,1.12,1.36,.28,.42); [P.add(muovi(scatola((0,0,0),(.50,.10,.34),.012,1),euler(0,.15*(-1)**j,0),(-.70,2.0+j*.105,.28)),LIB[j+1]) for j in range(4)]; candela(P,(-.70,2.37,.28),.22,.06); fiamma(P,(-.70,2.62,.28)); aperto(P,(.55,2.0,.26),.9,euler(0,.2,0)); return P,3600
def scalone():
    """scala da biblioteca appoggiata, con un libro dimenticato sul piolo"""
    P=Pezzo('scalone')
    for s in(-1,1): cil(P,(s*.34,0,1.0),(s*.30,3.7,.14),.052,'cuoio')
    for i in range(8): t=(i+.7)/8.4; P.add(B((0,t*3.7,lerp(1.0,.14,t)),(.70,.05,.13),.01),'cuoio2')
    P.add(muovi(scatola((0,0,0),(.30,.07,.36),.012,1),euler(0,.4,.05),(.05,1.75,.62)),'stoffa'); return P,560
def leggio():
    """leggio con il librone aperto e la penna"""
    P=Pezzo('leggio'); P.add(tornio([(.34,0),(.34,.06),(.16,.14),(.07,.26),(.055,.70),(.10,.92),(.06,1.05)],14),'oro'); R=euler(.55,0,0); P.add(muovi(B((0,0,0),(1.05,.06,.76),.015),R,(0,1.16,.02)),'cuoio2'); P.add(muovi(B((0,.05,.39),(1.05,.10,.04),.01),R,(0,1.16,.02)),'cuoio'); aperto(P,(0,1.22,.04),1.05,R)
    P.add(tubo([(.34,1.26,.22),(.52,1.52,.18),(.50,1.86,.10)],[.012,.055,.008],6,8,flat=.3) ,'bianco'); return P,1200
def pila():
    """pile di libri per terra, una sta per cadere"""
    P=Pezzo('pila')
    for x,n,z,st in((-.62,9,-.1,.018),(.05,6,.12,.0),(.66,12,-.12,-.03)):
        for i in range(n): P.add(muovi(scatola((0,0,0),(R_.uniform(.46,.62),.105,R_.uniform(.36,.46)),.014,1),euler(0,R_.uniform(-.4,.4),0),(x+st*i*(1+i*.12),.055+i*.11,z)),LIB[int(R_.random()*7)])
    aperto(P,(.05,.70,.12),.8,euler(0,.5,0)); P.add(muovi(scatola((0,0,0),(.5,.10,.38),.014,1),euler(.0,.9,0),(1.15,.05,.35)),'iride'); return P,1500
def globo():
    """mappamondo d'ottone"""
    P=Pezzo('globo')
    for k in range(3): a=TAU*k/3+.5; P.add(tubo([(math.sin(a)*.44,0,math.cos(a)*.44),(math.sin(a)*.12,.42,math.cos(a)*.12),(0,.66,0)],[.05,.04,.05],7,7),'cuoio')
    P.add(toro((0,1.25,0),.70,.045,'y',30,6),'cuoio2'); R=euler(0,0,.40); P.add(muovi(toro((0,0,0),.62,.028,'z',30,6),R,(0,1.25,0)),'oro'); P.add(sfera((0,1.25,0),(.54,.54,.54),22,14),'iride')
    for a,b,r in((.3,.3,.24),(.9,-.2,.19),(-.5,.1,.26),(-.2,-.6,.20),(.1,.9,.17),(-1.1,.5,.22)):
        c=np.array((math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b))); P.add(muovi(rumore(sfera((0,0,0),(r,.03,r*.8),10,5),.05,6,int(a*9)),base(c),(c[0]*.525,1.25+c[1]*.525,c[2]*.525)),'stoffa2',ol=False)
    cil(P,(-.27,1.87,0),(.27,.63,0),.02,'oro'); return P,1900
def scrivania():
    """scrivania dello studioso: calamaio, fogli dappertutto, e il gatto che ci dorme sopra"""
    P=Pezzo('scrivania'); asse(P,(0,.94,0),(2.3,.10,.90),'cuoio2')
    for s in(-1,1): asse(P,(s*.86,.46,0),(.46,.88,.76),'cuoio'); [ (asse(P,(s*.86,.22+k*.28,.39),(.36,.22,.05),'cuoio2'),pal(P,(s*.86,.22+k*.28,.43),.03,'oro',6,False)) for k in range(3)]
    aperto(P,(.0,1.03,.10),.85); [P.add(muovi(B((0,0,0),(.30,.006,.40),.002),euler(0,a,0),(x,y,z)),'lana') for x,y,z,a in((-.62,1.0,.18,.3),(-.50,1.006,.05,-.2),(.60,1.0,.25,.5),(-.95,.02,.62,.8),(.35,.02,.7,.2))]
    P.add(rumore(sfera((.66,1.13,-.12),(.34,.16,.24),14,9),.012,5),'pelo'); P.add(sfera((.40,1.18,.04),(.14,.12,.13),12,8),'pelo'); P.add(tubo([(.98,1.08,-.05),(.96,1.04,.18),(.66,1.04,.20),(.46,1.04,.20)],[.055,.05,.045,.03],7,10),'pelo')
    for s in(-1,1): P.add(piastra([(s*.03,.0),(s*.12,.0),(s*.10,.11)],.04,.006,'xy'),'pelo'); q=P.p[-1]; P.p[-1]=(q[0]+np.array((.40,1.26,.04)),)+q[1:]; P.add(tubo([(.40+s*.03,1.19,.165),(.40+s*.055,1.175,.17),(.40+s*.08,1.19,.16)],[.007]*3,4,5),'scuro',ol=False)
    P.add(tornio([(.08,.99),(.10,1.04),(.05,1.12),(.05,1.15)],10,c=(-.30,0,-.22)),'iride'); P.add(tubo([(-.30,1.12,-.22),(-.22,1.36,-.24),(-.10,1.56,-.28)],[.01,.045,.006],6,8,flat=.3),'bianco'); candela(P,(-.95,.99,-.22),.26,.06); fiamma(P,(-.95,1.28,-.22)); return P,3000
def pergamene():
    """alveare di pergamene arrotolate"""
    P=Pezzo('pergamene'); w,h=2.0,1.9; ripiani(P,w,h,.50,(.06,h)); 
    for k in range(1,4): asse(P,(-w/2+k*w/4,h/2,.24),(.06,h-.1,.44),'cuoio2'); 
    for k in range(1,4): asse(P,(0,k*h/4+.02,.24),(w,.06,.44),'cuoio2')
    for i in range(4):
        for j in range(4):
            for q in range(R_.choice((1,2,3,3))): x=-w/2+(i+.5)*w/4+(q-1)*.13*(1 if q<3 else 0); y=j*h/4+.13+(.09 if q==1 else 0); P.add(tornio([(.02,.0),(.065,.0),(.068,R_.uniform(.46,.58)),(.03,.56)],8,asse='z',c=(x,y,.04)),'lana' if (i+j+q)%3 else 'osso'); 
            if (i+j)%3==0: pal(P,(-w/2+(i+.5)*w/4,j*h/4+.2,.60),(.04,.04,.015),'stoffa',7,False)
    return P,3000
def mappa():
    """grande mappa appesa, con la X sul tesoro"""
    P=Pezzo('mappa'); w,h=2.3,1.5; P.add(rumore(B((0,0,.05),(w,h,.03),.004),.012,3),'osso')
    for s in(-1,1): cil(P,(-w/2-.15,s*h/2,.07),(w/2+.15,s*h/2,.07),.055,'cuoio2'); [pal(P,(t*(w/2+.17),s*h/2,.07),.075,'oro',8) for t in(-1,1)]
    for x,y,rx,ry,s in((-.55,.18,.42,.30,'stoffa2'),(.48,-.16,.50,.34,'stoffa2'),(.70,.42,.22,.13,'stoffa3'),(-.70,-.44,.24,.14,'stoffa3')): P.add(rumore(sfera((x,y,.065),(rx,ry,.012),14,5),.05,4,int(x*9)),s,ol=False)
    for i in range(9): t=i/8; P.add(B((lerp(-.60,.46,t),.15+math.sin(t*5)*.18-t*.25,.088),(.07,.022,.006),.002),'stoffa',ol=False)
    for t in(-1,1): P.add(muovi(B((0,0,0),(.24,.045,.008),.002),euler(0,0,t*PI/4),(.60,-.14,.092)),'stoffa',ol=False)
    return P,900
def trespolo():
    """il gufo bibliotecario sul trespolo"""
    P=Pezzo('trespolo'); P.add(tornio([(.32,0),(.30,.06),(.08,.12),(.045,.3),(.045,1.25)],12),'cuoio'); cil(P,(-.42,1.28,0),(.42,1.28,0),.045,'cuoio2'); gufo_(P,(0,1.32,0),1.35); return P,1100
def n_libro():
    """libro di piatto, lungo .8 lungo x (dorso in vista)"""
    P=Pezzo('n_libro'); P.add(scatola((0,0,.10),(.80,.26,.20),.02,2),'stoffa'); P.add(B((0,.0,.205),(.72,.16,.02),.004),'stoffa',ol=False)
    for x in(-.26,.26): P.add(B((x,0,.206),(.035,.265,.03),.004),'oro',ol=False)
    P.add(B((0,0,.218),(.22,.07,.01),.002),'oro',ol=False); return P,150
def n_gufo():
    P=Pezzo('n_gufo'); gufo_(P,(0,-.32,.10),.95); return P,900
def n_aperto():
    """libro aperto verso chi guarda"""
    P=Pezzo('n_aperto'); aperto(P,(0,0,.06),.72,euler(PI/2,0,0)); return P,260
Z_BIBLIOTECA=dict(fregio=fregio_b,scaffalone=scaffalone,scaffale=scaffale_b,scalone=scalone,leggio=leggio,pila=pila,globo=globo,scrivania=scrivania,pergamene=pergamene,mappa=mappa,trespolo=trespolo,n_libro=n_libro,n_gufo=n_gufo,n_aperto=n_aperto)
PAL_Z_BIBLIOTECA=dict(pelo=0x7a828c,capelli=0x59626c,cuoio=0x46291c,cuoio2=0x7e4e2e,oro=0xd9a848,stoffa=0xa8343a,stoffa2=0x4a7c50,stoffa3=0xd6a44a,iride=0x3f6cae,bocca=0x8a4a8c,pelle=0xc46a3a,lana=0xf0e6cc,osso=0xe0cd9c,bianco=0xf6f2ea,gemma=0xffb84a,acciaio2=0x3c4450)
# ============================================================ SERRA
def foglia(P,a,b,w,slot='stoffa2',arc=.12,ol=True):
    """foglia a lancia da a verso b"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); d/=L; W,F=sfera((0,0,0),(w,L/2,w*.16),6,6); W=W.copy(); t=W[:,1]/L+.5; W[:,0]*=.55+.9*np.clip(1-t,0,1)
    n=np.cross(d,(0,0,1.)); n=n/np.linalg.norm(n) if np.linalg.norm(n)>.05 else V3(1,0,0); u=np.cross(n,d); u=u if u[2]>0 else -u; n=np.cross(d,u)
    P.add((a+np.outer(t*L,d)+np.outer(W[:,0],n)+np.outer(W[:,2],u)+np.outer(-np.sin(PI*t)*arc*L*.8,V3(0,-1,0)),F),slot,ol=ol)
def ciuffo_(P,c,n,L,w,slot='stoffa2',su=.8):
    for i in range(n): a=i*2.4+.3; e=su+R_.uniform(-.25,.2); l=L*R_.uniform(.75,1.05); foglia(P,c,(c[0]+math.cos(a)*math.cos(e)*l,c[1]+math.sin(e)*l,c[2]+math.sin(a)*math.cos(e)*l),w,slot if i%3 else 'capelli',.10)
def fiore_(P,c,r,slot='bocca',cuore='oro',n=6,R=None):
    def f(Q):
        for i in range(n): a=TAU*i/n; Q.add(muovi(sfera((0,0,0),(r*.42,r*.30,r*.12),8,5),euler(0,0,a),(math.cos(a)*r*.62,math.sin(a)*r*.62,0)),slot,ol=i%2==0)
        pal(Q,(0,0,r*.10),(r*.30,r*.30,r*.18),cuore,8,False)
    G(P,f,R,c)
def vaso_(P,c,r,h,slot='pelle'): P.add(tornio([(r*.68,0),(r*.92,h*.72),(r*.90,h*.76),(r*1.06,h*.78),(r*1.06,h),(r*.86,h),(r*.84,h*.86),(.01,h*.88)],16,c=c),slot)
def tralcio(P,pts,n,w=.12,fiori=None,seme=0):
    P.add(tubo(pts,[.030]*len(pts),6,len(pts)*4),'cuoio2'); q=cr(np.array(pts,float),n+1)
    for i in range(n): p=q[i]; a=i*2.4+seme; foglia(P,p,(p[0]+math.cos(a)*w*1.9,p[1]+math.sin(a)*w*1.5-.05,p[2]+.10),w*.72,'stoffa2' if i%3 else 'capelli',.03,ol=i%2==0); (fiori and i%4==2) and fiore_(P,(p[0],p[1],p[2]+.12),w*.8,fiori)
def fregio_c():
    """capitello invaso dall'edera"""
    P=Pezzo('fregio'); ciuffo_(P,(0,.1,.14),10,.62,.11,'stoffa2',.2)
    for x,l,s in((-.38,1.7,1),(-.12,1.0,2),(.16,2.3,3),(.42,1.3,4)): tralcio(P,[(x,.05,.18),(x+.08,-l*.4,.22),(x-.05,-l*.75,.16),(x+.03,-l,.15)],int(l*7),.12,'bocca' if s%2 else None,s)
    return P,3000
def aiuola():
    """cassone di cavoli e carote, una carota ha la faccia"""
    P=Pezzo('aiuola'); asse(P,(0,.22,.34),(2.7,.40,.08),'cuoio2'); asse(P,(0,.22,-.34),(2.7,.40,.08),'cuoio2')
    for s in(-1,1): asse(P,(s*1.34,.24,0),(.12,.48,.80),'cuoio')
    P.add(rumore(B((0,.30,0),(2.56,.20,.62),.05),.03,5),'cuoio',ol=False)
    for x in(-.98,-.36,.26):
        for i in range(9): a=i*2.4; r=.10+.17*(i/9); P.add(muovi(sfera((0,0,0),(.17,.15,.035),8,5),euler(0,a,0)@euler(.5+.5*i/9,0,0),(x+math.sin(a)*r,.50-.05*i/9,math.cos(a)*r)),'stoffa2' if i%3 else 'capelli',ol=i%2==0)
        pal(P,(x,.52,0),.15,'capelli',10)
    for x,z in((.75,.1),(1.08,-.08)): P.add(tornio([(.09,.36),(.11,.46),(.06,.52)],10,c=(x,0,z)),'pelle'); ciuffo_(P,(x,.50,z),7,.36,.04,'stoffa2',1.1)
    P.add(tornio([(.02,.40),(.11,.62),(.14,.86),(.07,.94)],12,c=(.92,0,.22)),'pelle'); ciuffo_(P,(.92,.92,.22),7,.40,.045,'stoffa2',1.15); [pal(P,(.92+s*.05,.80,.345),(.022,.030,.012),'scuro',6,False) for s in(-1,1)]; P.add(tubo([(.88,.70,.335),(.92,.68,.335),(.96,.70,.335)],[.008]*3,4,5),'scuro',ol=False); return P,3200
def vasone():
    """grande vaso di coccio con la palma"""
    P=Pezzo('vasone'); vaso_(P,(0,0,0),.50,.80); P.add(toro((0,.40,0),.445,.03,'y',20,5),'stoffa3'); P.add(tubo([(0,.65,0),(.10,1.3,.0),(.02,2.0,.0)],[.12,.09,.08],9,12,bugna=None),'cuoio2')
    for i in range(6): y=.85+i*.2; P.add(toro((.02+.09*math.sin((y-.65)*2.2),y,0),.11,.016,'y',10,4),'cuoio',ol=False)
    for i in range(11): a=i*2.4; e=.75-(i%3)*.35; l=1.15; m=(.02+math.cos(a)*l*.55*math.cos(e),2.0+math.sin(e)*l*.55,math.sin(a)*l*.45*math.cos(e)); foglia(P,(.02,2.0,0),(.02+math.cos(a)*l*math.cos(e),2.0+math.sin(e)*l-.25,math.sin(a)*l*.7*math.cos(e)),.15,'stoffa2' if i%3 else 'capelli',-.18)
    return P,2000
def rampicante():
    """graticcio a muro coi rampicanti in fiore"""
    P=Pezzo('rampicante'); w,h=2.6,3.3
    for k in range(-4,7):
        for s in(-1,1):
            pts=[(k*.62+s*t-.6,t) for t in np.linspace(0,h,60) if abs(k*.62+s*t-.6)<w/2]
            if len(pts)>8: cil(P,(pts[0][0],pts[0][1]+.05,.06+s*.012),(pts[-1][0],pts[-1][1]+.05,.06+s*.012),.022,'cuoio2',4,ol=False)
    for s in(-1,1): asse(P,(s*w/2,h/2+.05,.07),(.09,h+.1,.09),'cuoio'); asse(P,(0,.08 if s<0 else h+.05,.07),(w+.1,.09,.09),'cuoio')
    tralcio(P,[(-1.0,0,.14),(-.6,.9,.15),(-1.0,1.8,.14),(-.4,2.6,.15),(.1,3.3,.14)],26,.16,'bocca',1); tralcio(P,[(.9,0,.14),(.4,.8,.15),(.95,1.7,.14),(.5,2.5,.15),(1.0,3.2,.14)],24,.16,'stoffa3',2); tralcio(P,[(0,0,.12),(-.1,1.0,.13),(.25,1.9,.12),(-.1,2.8,.12)],16,.15,'iride',3); return P,4600
def fungo_(P,c,h,r,slot='stoffa',inc=0.,occhi=False):
    def f(Q):
        Q.add(rumore(tubo([(0,0,0),(inc*.3,h*.5,0),(inc,h,0)],[r*.36,r*.26,r*.30],10,8),.01,5),'lana'); Q.add(tornio([(r*.30,h-.02),(r*.95,h-.06),(r*1.02,h+r*.08),(r*.82,h+r*.46),(r*.42,h+r*.70),(.01,h+r*.76)],20,c=(inc,0,0)),slot); Q.add(tornio([(r*.94,h-.055),(r*.30,h+.0)],20,c=(inc,0,0),tappi=False),'lana',ol=False)
        for i in range(8): a=i*2.4+.5; u=.30+.6*((i*.37)%1); y=h+r*(.76-.62*u*u); pal(Q,(inc+math.sin(a)*r*u*.94,y,math.cos(a)*r*u*.94),(r*.13,r*.06,r*.13),'bianco',7,False)
        if occhi: [pal(Q,(inc*.6+s*r*.12,h*.62,r*.27),(r*.05,r*.08,r*.03),'scuro',6,False) for s in(-1,1)]; Q.add(tubo([(inc*.6-r*.08,h*.48,r*.28),(inc*.6,h*.45,r*.29),(inc*.6+r*.08,h*.48,r*.28)],[.01]*3,4,5),'scuro',ol=False)
    G(P,f,None,c)
def fungoni():
    """funghi alti come un eroe, uno sorride"""
    P=Pezzo('fungoni'); fungo_(P,(-.55,0,-.15),1.65,.72,'stoffa',.08); fungo_(P,(.55,0,.05),1.05,.55,'bocca',-.06,True); fungo_(P,(1.12,0,.25),.50,.28,'stoffa',.04); fungo_(P,(-1.10,0,.30),.42,.24,'bocca',-.03); fungo_(P,(.02,0,.42),.30,.18,'stoffa3'); return P,2400
def carnivora():
    """pianta carnivora in vaso, con uno stivale tra i denti"""
    P=Pezzo('carnivora'); vaso_(P,(0,0,0),.46,.62,'iride'); P.add(tubo([(0,.5,0),(-.34,1.0,0),(.10,1.55,.05),(.05,1.95,.15)],[.12,.10,.085,.10],9,18),'stoffa2')
    for i in range(6): a=i*TAU/6; foglia(P,(0,.58,0),(math.cos(a)*.85,.62+(i%2)*.25,math.sin(a)*.55),.17,'stoffa2' if i%2 else 'capelli',-.20)
    for s,r in((1,-.42),(-1,.36)):
        R=euler(r,0,0); P.add(muovi(tornio([(.01,.42*s),(.30,.36*s),(.48,.16*s),(.52,0),(.47,0),(.42,.12*s),(.01,.30*s)],18,sz=1.12),R,(.05,2.22,.24)),'stoffa2'); P.add(muovi(toro((0,.0,0),.50,.05,'y',22,6,sz=1.12),R,(.05,2.22,.24)),'bocca')
        for i in range(9): a=-1.35+i*2.7/8; P.add(muovi(tornio([(.045,0),(.002,-.17*s)],6),R@euler(0,a,0),tuple(np.array((.05,2.22,.24))+R@np.array((math.sin(a)*.47,0,math.cos(a)*.53)))),'bianco')
    for x,y,z,r in((-.22,2.62,.45,.09),(.30,2.60,.42,.11),(.05,2.70,.30,.07)): pal(P,(x,y-.05,z-.05),r,'bocca',7,False)
    P.add(tubo([(.26,2.12,.70),(.34,1.86,.80),(.35,1.70,.82),(.36,1.66,.98)],[.10,.085,.09,.055],8,10),'cuoio'); return P,3000
def serretta():
    """serra di vetro in miniatura con le orchidee"""
    P=Pezzo('serretta'); cassone(P,1.9,.70,.80); P.add(rumore(B((0,.72,.40),(1.7,.10,.62),.04),.03,6),'cuoio',ol=False)
    for x in(-.60,.0,.60): P.add(tubo([(x,.72,.40),(x+.08,1.1,.42),(x-.06,1.42,.44)],[.02,.018,.012],5,8),'stoffa2'); [fiore_(P,(x+.08-.05*k,1.06+k*.18,.52),.12,('bocca','bianco','iride')[k]) for k in range(3)]; ciuffo_(P,(x,.74,.40),5,.34,.06)
    X,Z0,Z1=.92,.03,.77
    for x in(-X,-X/3,X/3,X): cil(P,(x,.72,Z1),(x,1.55,Z1),.024,'bianco',4); cil(P,(x,1.55,Z1),(x,1.98,.40),.024,'bianco',4); cil(P,(x,1.98,.40),(x,1.55,Z0),.024,'bianco',4)
    for y,z in((.74,Z1),(1.55,Z1),(1.98,.40),(1.15,Z1)): cil(P,(-X,y,z),(X,y,z),.024,'bianco',4)
    return P,5200
def attrezzi_c():
    """annaffiatoio, zappa, rastrello e stivali"""
    P=Pezzo('attrezzi'); P.add(tornio([(.24,0),(.26,.06),(.23,.40),(.18,.44)],14,c=(-.45,0,.1)),'acciaio'); P.add(tubo([(-.24,.10,.1),(.02,.30,.1),(.16,.50,.1)],[.05,.04,.035],7,8),'acciaio'); P.add(tornio([(.03,-.04),(.10,.06),(.01,.07)],10,c=(.18,.52,.1)),'oro'); P.add(tubo([(-.60,.12,.1),(-.86,.34,.1),(-.62,.62,.1),(-.34,.46,.1)],[.024]*4,6,12),'acciaio2')
    cil(P,(.50,0,.25),(.62,1.75,-.35),.028,'cuoio2'); P.add(muovi(B((0,0,0),(.34,.05,.05)),None,(.62,1.75,-.33)),'acciaio2'); [cil(P,(.62-.14+i*.07,1.75,-.32),(.62-.14+i*.07,1.60,-.22),.014,'acciaio2',4) for i in range(5)]; cil(P,(.80,0,.2),(.88,1.6,-.35),.030,'cuoio2'); P.add(muovi(piastra([(-.13,0),(.13,0),(.10,.26),(-.10,.26)],.03,.006,'xy'),euler(.9,0,0),(.88,1.62,-.35)),'acciaio')
    for x in(1.15,1.42): P.add(tubo([(x,.52,-.05),(x,.20,-.05),(x,.09,.02),(x,.08,.24)],[.10,.085,.095,.07],9,10),'stoffa2'); P.add(toro((x,.50,-.05),.105,.02,'y',12,4),'stoffa3')
    return P,1500
def zucca_(P,c,r,faccia=False):
    x,y,z=c
    for i in range(9): a=TAU*i/9; P.add(sfera((x+math.sin(a)*r*.50,y+r*.78,z+math.cos(a)*r*.50),(r*.42,r*.74,r*.42),8,7),'pelle',ol=True)
    P.add(tubo([(x,y+r*1.42,z),(x+.03,y+r*1.68,z),(x+r*.24,y+r*1.80,z)],[r*.14,r*.10,r*.08],6,6),'capelli')
    if faccia: [P.add(muovi(piastra([(-.10*r/.4,0),(.10*r/.4,0),(0,.15*r/.4)],.05,.004,'xy'),None,(x+s*r*.30,y+r*.92,z+r*.93)),'gemma',ol=False) for s in(-1,1)]; P.add(muovi(piastra([(-r*.44,.08),(-r*.22,.0),(-r*.10,.06),(0,-.02),(r*.10,.06),(r*.22,.0),(r*.44,.08),(r*.22,-.10),(-r*.22,-.10)],.05,.004,'xy'),None,(x,y+r*.58,z+r*.95)),'gemma',ol=False)
def zucche():
    """zucche ammucchiate, una intagliata"""
    P=Pezzo('zucche'); zucca_(P,(-.55,0,0),.46); zucca_(P,(.42,0,.12),.38,True); zucca_(P,(1.08,0,-.02),.30); zucca_(P,(-.02,.0,.52),.20); ciuffo_(P,(-1.0,.05,.2),6,.45,.12,'stoffa2',.35); ciuffo_(P,(.85,.05,.45),5,.35,.10,'stoffa2',.3); return P,3400
def fontanella():
    """fontana a muro con la testa di leone"""
    P=Pezzo('fontanella'); P.add(piastra([(-.85,.5),(.85,.5),(.85,2.1)]+[(math.cos(t)*.85,2.1+math.sin(t)*.6) for t in np.linspace(.2,PI-.2,9)]+[(-.85,2.1)],.16,.02,'xy'),'pelo'); q=P.p[-1]; P.p[-1]=(q[0]+np.array((0,0,.08)),)+q[1:]
    P.add(tornio([(.34,0),(.38,.10),(.22,.22),(.26,.42),(.86,.66),(.95,.78),(.92,.84),(.80,.80),(.01,.74)],22,c=(0,0,.52),sz=.72),'pelo'); P.add(tornio([(.80,.80),(.01,.805)],20,c=(0,0,.52),sz=.72,tappi=False),'iride',ol=False)
    for i in range(11): a=TAU*i/11; P.add(sfera((math.sin(a)*.30,1.72+math.cos(a)*.30,.20),(.15,.15,.08),8,5),'acciaio')
    P.add(sfera((0,1.72,.26),(.25,.26,.16),14,9),'pelo'); P.add(sfera((0,1.62,.40),(.13,.10,.08),10,6),'pelo'); [pal(P,(s*.10,1.79,.40),(.035,.03,.02),'scuro',6,False) for s in(-1,1)]; pal(P,(0,1.68,.475),(.04,.03,.02),'scuro',6,False); P.add(tubo([(0,1.56,.44),(0,1.44,.60),(0,1.1,.66),(0,.80,.66)],[.035,.045,.05,.07],7,12),'iride',ol=False)
    for i in range(8): a=i*.8; pal(P,(math.cos(a)*.14,.82,.66+math.sin(a)*.10),.03,'bianco',5,False)
    return P,2400
def cesto():
    """cesto fiorito appeso: si appende dall'origine"""
    P=Pezzo('cesto'); [cil(P,(0,-.6,0),(math.sin(a)*.44,-1.62,math.cos(a)*.44),.014,'cuoio2',4,ol=False) for a in(.3,2.4,4.5)]; catena(P,(0,0,0),(0,-.6,0),6,.045); P.add(rumore(tornio([(.10,-2.02),(.36,-1.90),(.47,-1.62),(.42,-1.60),(.01,-1.66)],16),.015,8),'cuoio2'); ciuffo_(P,(0,-1.66,0),12,.62,.10,'stoffa2',.45)
    for i in range(7): a=i*2.4; fiore_(P,(math.sin(a)*.30,-1.45+.1*math.cos(i),math.cos(a)*.26+.16),.14,('bocca','stoffa3','iride')[i%3])
    for x,l in((-.34,.9),(.30,1.25),(.02,.7)): tralcio(P,[(x,-1.62,.30),(x*1.2,-1.62-l*.5,.34),(x*1.1,-1.62-l,.30)],int(l*7),.09)
    return P,2800
def n_fiore():
    P=Pezzo('n_fiore'); [foglia(P,(0,0,.02),(s*.34,-.20+.1*s,.06),.10,'stoffa2',.02) for s in(-1,1)]; fiore_(P,(0,0,.10),.32,"bocca"); return P,650
def n_zucca():
    P=Pezzo('n_zucca'); zucca_(P,(0,-.26,.10),.30,True); return P,620
def n_fungo():
    P=Pezzo('n_fungo'); fungo_(P,(0,-.26,.12),.26,.30,'stoffa',0,True); return P,520
def n_edera():
    """tralcio fiorito lungo 1 lungo x"""
    P=Pezzo('n_edera'); tralcio(P,[(-.5,0,.08),(-.2,.06,.10),(.2,-.06,.10),(.5,0,.08)],12,.17,'stoffa3',1); return P,1300
Z_SERRA=dict(fregio=fregio_c,aiuola=aiuola,vasone=vasone,rampicante=rampicante,fungoni=fungoni,carnivora=carnivora,serretta=serretta,attrezzi=attrezzi_c,zucche=zucche,fontanella=fontanella,cesto=cesto,n_fiore=n_fiore,n_zucca=n_zucca,n_fungo=n_fungo,n_edera=n_edera)
PAL_Z_SERRA=dict(pelo=0x8a9a82,capelli=0x2f6a34,cuoio=0x4a3420,cuoio2=0x8a6238,pelle=0xd9752e,stoffa=0xc83a34,stoffa2=0x5aa03e,stoffa3=0xf0b83c,bocca=0xe87aa8,iride=0x4a8ad0,bianco=0xf6f4ea,lana=0xf0e4c8,oro=0xf2c04a,acciaio=0x8aa0a4,acciaio2=0x4c5a5c,gemma=0xffc040)
