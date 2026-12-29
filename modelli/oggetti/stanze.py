"""Le stanze private degli eroi, dietro all'armadio. Pavimento a y=0, eroe in (0,.42,0) sulla pedana, si guarda da z=+5; parete di fondo a z=-5."""
from lib import *
from cantina import B,asse,pietra
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,I_,fiamma,spada
from luoghi import r_,muro,arcodi,sagarco
def E(x=0,y=0,z=0): return euler(x,y,z)
def poli(P,pts,sp,slot,c=(0,0,0),R=None,b=.02,ol=True): P.add(muovi(piastra(pts,sp,b,'xy'),R,c),slot,ol=ol)
def travi(P,z0,z1,y,xs,s='cuoio',d=.26):
    for x in xs: P.add(rumore(B((x,y,(z0+z1)/2),(d,d*1.1,z1-z0),.03),.012,2,int(x*3)),s)
def espositore(slot='cuoio',slot2='cuoio2',orn='oro'):
    """rastrelliera vuota: le armi del giocatore le mette il gioco (tre posti a x=-.46, 0, .46)"""
    P=Pezzo('espositore'); [P.add(rumore(B((s*.80,.95,-.10),(.13,1.9,.16),.03),.008,3,s),slot) for s in(-1,1)]; [P.add(B((s*.80,.05,.06),(.20,.10,.62),.03),slot) for s in(-1,1)]; [P.add(B((0,y,-.10),(1.72,.13,.12),.02),slot2) for y in(.42,1.42)]; P.add(B((0,.10,.10),(1.6,.10,.36),.02),slot2)
    for x in(-.46,0,.46): [P.add(tubo([(x+s*.10,1.42,-.04),(x+s*.11,1.42,.12),(x+s*.11,1.52,.15)],[.025,.022,.016],6,6),orn) for s in(-1,1)]
    [pal(P,(s*.80,1.96,-.10),.085,orn,9) for s in(-1,1)]; return P,900
def base_(slot='cuoio',orn='oro'):
    """zoccolo tondo del manichino"""
    P=Pezzo('base'); P.add(tornio([(.62,0),(.62,.10),(.54,.16),(.50,.26),(.56,.32),(.56,.36)],22),slot); P.add(toro((0,.33,0),.565,.028,'y',26,5),orn); return P,500
def baule(P,c,ry=0,s='cuoio2',m='acciaio2',k=1.,aperto=False):
    def f(Q):
        Q.add(rumore(B((0,.26,0),(1.05,.52,.62),.03),.01,3),s); [Q.add(B((x,.26,0),(.10,.55,.66),.02),m) for x in(-.40,.40)]; Q.add(B((0,.42,.33),(.18,.20,.06),.02),'oro')
        co=[(math.cos(a)*.31,math.sin(a)*.24) for a in np.linspace(0,PI,9)]
        def cop(W): W.add(muovi(piastra(co,1.05,.02,'xy'),E(0,PI/2,0)),s); [W.add(muovi(piastra([(x*1.05,y*1.07) for x,y in co],.10,.01,'xy'),E(0,PI/2,0),(q,0,0)),m) for q in(-.40,.40)]
        G(Q,cop,E(-1.0) if aperto else None,(0,.53,-.18 if aperto else 0))
        if aperto: Q.add(rumore(sfera((0,.50,.04),(.42,.14,.22),12,6),.05,7),'oro'); [pal(Q,(x,.62,z),.05,'gemma',6,False) for x,z in((-.2,.08),(.15,.02),(.28,.12))]
    G(P,f,E(0,ry,0),c,k)
def candela(P,c,h=.24,k=1.): P.add(tornio([(.05*k,0),(.045*k,h),(.01,h+.01)],8,c=c),'lana'); fiamma(P,(c[0],c[1]+h+.01,c[2]),.8*k)
def libri(P,x0,x1,y,z,h=.30,seme=0,S=('stoffa','stoffa2','stoffa3','cuoio2','bocca')):
    R=random.Random(seme); x=x0
    while x<x1-.05:
        w=R.uniform(.045,.10); a=h*R.uniform(.72,1.0)
        if R.random()<.06: x+=w*2; continue
        P.add(scatola((x+w/2,y+a/2,z),(w*.94,a,.22),0),R.choice(S)); 
        if R.random()<.4: P.add(scatola((x+w/2,y+a*.75,z+.112),(w*.8,.022,.006),0),'oro',ol=False)
        x+=w
def pareti(P,h,s1,s2,n=34,z=-5.0,L=6.4,prof=4.2):
    muro(P,-L,L,0,h,z,.4,n,s1,s2)
    for s in(-1,1):
        Q=Pezzo('_'); muro(Q,-prof/2,prof/2,0,h,0,.4,n//4,s1,s2)
        for q in Q.p: w,f=muovi((q[0],q[1]),E(0,-s*PI/2*.88,0),(s*L*.96,0,z+prof/2)); P.p.append((w,f)+tuple(q[2:]))
# ============================================================ CAVALIERE: la camera nel castello
def k_stanza():
    P=Pezzo('stanza'); pareti(P,5.0,'pelo','capelli',46); z=-4.78
    for x in np.arange(-6.2,6.3,.62): P.add(B((x,.62,z+.05),(.56,1.22,.08),.02),'cuoio2'); P.add(scatola((x,.62,z+.10),(.34,.84,.04),0),'cuoio')
    P.add(B((0,1.28,z+.10),(12.8,.14,.22),.03),'cuoio'); P.add(B((0,.08,z+.10),(12.8,.18,.18),.03),'cuoio'); travi(P,-4.8,-1.2,4.55,(-5.2,-2.6,0,2.6,5.2)); P.add(B((0,4.45,z+.2),(12.8,.34,.36),.03),'cuoio2')
    # il finestrone: il vetro col cielo lo mette il gioco a z=-4.70
    arcodi(P,0,3.00,1.24,z+.10,.34,'capelli',13,.34); [pietra(P,(s*1.26,1.42+i*.33,z+.10),(.36 if i%2 else .46,.31,.34),'capelli' if i%2 else 'pelo',.01,.03) for s in(-1,1) for i in range(5)]; P.add(B((0,1.40,z+.24),(3.0,.14,.55),.03),'capelli')
    [cil(P,(x,1.45,z+.16),(x,yy,z+.16),.035,'acciaio2',6) for x,yy in((-.55,4.1),(0,4.4),(.55,4.1))]; [P.add(B((0,y,z+.16),(2.3,.055,.05),.01),'acciaio2') for y in(2.05,2.75,3.45)]
    # tende azzurre raccolte
    cil(P,(-2.05,4.30,z+.42),(2.05,4.30,z+.42),.05,'oro',8); [pal(P,(s*2.10,4.30,z+.42),.10,'oro',8) for s in(-1,1)]
    for s in(-1,1):
        for i in range(5): x=s*(1.30+i*.15); P.add(tubo([(x,4.28,z+.42),(x-s*.03,3.4,z+.46),(s*(1.62+i*.05),2.30,z+.48),(x+s*.04,1.40,z+.46),(x+s*.02,.12,z+.46)],[.10,.12,.07,.12,.13],7,14,flat=.8),'stoffa' if i%2 else 'iride')
        P.add(toro((s*1.72,2.30,z+.48),.20,.045,'y',14,5,sz=.7),'oro')
    # arazzi ai lati con lo stemma
    for s in(-1,1): x=s*3.45; cil(P,(x-.72,3.95,z+.24),(x+.72,3.95,z+.24),.04,'oro',7); poli(P,[(-.62,0),(.62,0),(.62,-2.1),(0,-2.5),(-.62,-2.1)],.05,'stoffa',(x,3.92,z+.24)); poli(P,[(-.50,-.08),(.50,-.08),(.50,-2.0),(0,-2.32),(-.50,-2.0)],.03,'iride',(x,3.92,z+.28),ol=False); P.add(B((x,2.85,z+.31),(.13,1.05,.03),.01),'bianco',ol=False); P.add(B((x,3.02,z+.31),(.66,.13,.03),.01),'bianco',ol=False)
    return P,10000
def k_letto():
    """letto a baldacchino, visto di tre quarti"""
    P=Pezzo('letto'); [P.add(tornio([(.10,0),(.12,.12),(.07,.22),(.07,1.0),(.10,1.08),(.06,1.2),(.06,2.9),(.11,2.98)],9,c=(x,0,z)),'cuoio2') for x in(-.95,.95) for z in(-1.15,1.15)]; P.add(B((0,.40,0),(1.95,.26,2.4),.04),'cuoio2'); P.add(rumore(scatola((0,.64,.05),(1.78,.30,2.25),.10,3),.02,3),'bianco'); P.add(rumore(scatola((0,.72,.42),(1.90,.26,1.55),.11,3),.03,3,2),'stoffa'); P.add(B((0,.86,-.32),(1.92,.05,.22),.02),'oro',ol=False); [P.add(rumore(scatola((x,.90,-.78),(.72,.22,.46),.10,3),.02,5,3),'bianco') for x in(-.42,.42)]
    P.add(B((0,1.05,-1.18),(1.95,1.2,.10),.03),'cuoio'); poli(P,[(-.90,0),(.90,0),(.55,.35),(0,.50),(-.55,.35)],.10,'cuoio2',(0,1.62,-1.18)); P.add(B((0,3.0,0),(2.15,.14,2.55),.03),'cuoio2')
    for i in range(9): x=-.96+i*.24; poli(P,[(-.12,0),(.12,0),(.10,-.26),(0,-.36),(-.10,-.26)],.03,'stoffa' if i%2 else 'iride',(x,2.96,1.28))
    for x in(-1,1):
        for i in range(4): zz=1.12-i*.13; P.add(tubo([(x*.98,2.94,zz),(x*1.0,2.0,zz+.02),(x*.98,1.35,1.02-i*.04),(x*1.02,.35,zz)],[.08,.10,.055,.10],7,10),'stoffa' if i%2 else 'iride')
    return P,3200
def k_scrittoio():
    """scrittoio con mappa, candele, calice e l'elmo del padre; sotto, un baule"""
    P=Pezzo('scrittoio'); asse(P,(0,.92,0),(1.9,.11,.86),'cuoio2'); [asse(P,(x,.45,z),(.13,.9,.13),'cuoio') for x in(-.82,.82) for z in(-.32,.32)]; asse(P,(0,.74,.36),(1.6,.18,.06),'cuoio'); P.add(muovi(B((0,0,0),(.92,.012,.60),.003),E(0,.12,0),(-.12,.985,.05)),'lana'); [P.add(tubo([(-.45+i*.2,.997,-.12),(-.35+i*.2,.997,.08),(-.42+i*.22,.997,.24)],[.010]*3,4,6),'bocca',ol=False) for i in range(3)]
    for x,z,h in((-.78,-.22,.30),(-.62,-.30,.20),(-.80,.02,.15)): candela(P,(x,.98,z),h,1.1)
    P.add(tornio([(.10,0),(.03,.04),(.025,.14),(.10,.20),(.11,.32),(.095,.32)],12,c=(.42,.98,.22)),'oro'); P.add(tornio([(.19,0),(.20,.16),(.15,.33),(.01,.40)],14,c=(.62,.98,-.16)),'acciaio'); P.add(B((.62,1.13,.04),(.28,.05,.05),.01),'scuro',ol=False); P.add(tubo([(.62,1.38,-.10),(.62,1.55,-.22),(.62,1.42,-.44)],[.05,.08,.02],7,8),'stoffa'); baule(P,(-1.55,0,.10),.35,k=.95); return P,3000
CAV={'stanza':k_stanza,'letto':k_letto,'scrittoio':k_scrittoio,'espositore':espositore,'base':base_}
PAL_CAV=dict(pelo=0x9a94a0,capelli=0x716b7a,cuoio=0x4e3222,cuoio2=0x83573a,stoffa=0x2f62b8,iride=0x24498c,stoffa2=0x4c7d3e,stoffa3=0xd9a441,bianco=0xeee8dc,bocca=0xb0483a,lana=0xe6d6b0,gemma=0xffc05a)
# ============================================================ ASSASSINO: il covo in soffitta
def n_stanza():
    """soffitta: falde inclinate con le travi, assi storte e una finestra tonda (il vetro lo mette il gioco)"""
    P=Pezzo('stanza'); z=-5.0; P.add(B((0,2.6,z-.1),(13,5.4,.2),.02),'scuro',ol=False)
    for i in range(31):
        x=-6.3+i*.42; h=min(5.3,max(1.3,5.6-abs(x)*.70)); P.add(rumore(B((x,h/2,z+.05),(.385,h,.12),.02),.014,2.5,i),('cuoio','cuoio2','cuoio')[i%3])
    a=math.atan(.70)
    for s in(-1,1):
        R=E(0,0,-s*a)
        for j in range(8): c=np.array((s*(.45+j*.82),5.42-(.45+j*.82)*.70,-3.0)); P.add(muovi(rumore(B((0,0,0),(.96,.10,4.4),.02),.015,2,j+s),R,c),'cuoio' if j%2 else 'cuoio2')
        for zz in(-4.75,-3.3,-1.8): P.add(muovi(rumore(B((0,0,0),(7.6,.24,.22),.03),.012,2,3),R,(s*3.05,3.08,zz)),'capelli')
    [P.add(rumore(B((0,3.75,zz),(4.6,.22,.20),.03),.012,2,5),'capelli') for zz in(-3.3,-1.8)]; [P.add(rumore(B((s*1.9,2.0,-4.72),(.24,4.0,.22),.03),.012,2,s),'capelli') for s in(-1,1)]
    c=np.array((0,2.62,z+.16)); P.add(muovi(toro((0,0,0),1.06,.13,'z',32,7),None,c),'capelli'); [P.add(B(c+(0,0,.03),d,.01),'capelli') for d in((2.05,.08,.08),(.08,2.05,.08))]; P.add(B((0,1.42,z+.32),(2.6,.12,.44),.03),'cuoio2')
    # bottiglie con le candele sul davanzale
    for x,h in((-.95,.30),(-.70,.20),(.85,.26)): P.add(tornio([(.085,0),(.09,.18),(.03,.28),(.035,.33)],9,c=(x,1.48,z+.36)),'stoffa2'); candela(P,(x,1.80,z+.36),h*.6,.9)
    return P,9000
def n_mappa():
    """la mappa dei bersagli: fogli, spilli e filo rosso"""
    P=Pezzo('mappa'); P.add(rumore(B((0,0,0),(2.3,1.6,.08),.03),.01,2),'cuoio2'); P.add(muovi(B((-.08,.02,.06),(1.75,1.22,.02),.005),E(0,0,.02)),'lana'); R=random.Random(3)
    for i in range(16): x,y=R.uniform(-.85,.70),R.uniform(-.50,.52); P.add(B((x,y,.075),(R.uniform(.10,.26),R.uniform(.06,.16),.006),.001),'osso' if i%2 else 'cuoio2',ol=False)
    K=[(-.70,.42),(.10,.50),(.62,.10),(.20,-.42),(-.55,-.30),(-.05,.05)]
    for a,b in((0,5),(1,5),(2,5),(3,5),(4,5),(0,1),(2,3)): cil(P,(*K[a],.13),(*K[b],.13),.014,'bocca',4,ol=False)
    [pal(P,(x,y,.14),.045,'oro' if i==5 else 'bocca',6) for i,(x,y) in enumerate(K)]; [P.add(muovi(B((0,0,0),(.34,.42,.012),.003),E(0,0,q),(x,y,.09)),'bianco') for x,y,q in((.92,.46,-.12),(.98,-.36,.14),(-1.0,-.55,.10))]; [P.add(muovi(sfera((0,0,0),(.08,.11,.01),8,5),None,(x,y,.10)),'scuro',ol=False) for x,y in((.92,.48),(.98,-.34))]
    p=np.array((-.05,.05,.12)); P.add(muovi(piastra([(-.05,0),(.05,0),(0,-.40)],.02,.006,'xy'),E(PI/2-.5,0,.3),p+(.0,.10,.22)),'acciaio'); cil(P,p+(0,.10,.24),p+(.02,.18,.42),.028,'stoffa',6); return P,2200
def n_branda():
    """amaca, casse col bottino, corda e lanterna cieca"""
    P=Pezzo('branda'); [cil(P,(s*1.35,0,-.2),(s*1.35,2.0,-.2),.08,'capelli',8) for s in(-1,1)]; g=[]
    for i in range(13): t=i/12; x=lerp(-1.1,1.1,t); y=1.45-.85*(1-(2*t-1)**2)**.8; w=.10+.36*math.sin(PI*t); g.append([(x,y+.16*(q*q),-.2+q*w) for q in np.linspace(-1,1,7)])
    W,F=griglia(np.array(g)); P.add((W,F),'stoffa'); P.add(muovi((W+np.array((0,-.03,0)),[f[::-1] for f in F]),I_),'stoffa'); [P.add(tubo([(s*1.1,1.45,-.2+q),(s*1.35,1.68,-.2)],[.018,.018],4,2),'lana') for s in(-1,1) for q in(-.09,0,.09)]; P.add(rumore(scatola((-.55,.98,-.2),(.50,.16,.40),.07,3),.02,4),'lana')
    baule(P,(-.55,0,.55),.25,aperto=True,k=.95); [asse(P,c,d,'cuoio2',E(0,q,0)) for c,d,q in(((.70,.26,.45),(.62,.52,.56),.2),((.74,.70,.42),(.46,.38,.44),-.25))]; P.add(tornio([(.12,0),(.13,.24),(.05,.32),(.05,.37)],10,c=(.74,.89,.42)),'acciaio2'); P.add(muovi(tornio([(.07,0),(.01,.02)],10),E(PI/2),(.74,1.02,.55)),'gemma',ol=False); [P.add(toro((1.35,.05+i*.06,.35),.25-.02*i,.035,'y',16,5),'lana') for i in range(4)]
    return P,2600
def n_maschere():
    """asse coi travestimenti: maschere, cappelli e pugnali"""
    P=Pezzo('maschere'); P.add(rumore(B((0,0,0),(2.0,.16,.09),.02),.01,2),'cuoio2')
    def masc(c,s,naso=0):
        P.add(muovi(sfera((0,0,0),(.20,.27,.10),12,8),None,c),s); [P.add(muovi(sfera((0,0,0),(.055,.035,.03),7,5),E(0,0,-q*.3),np.array(c)+(q*.085,.05,.085)),'scuro',ol=False) for q in(-1,1)]
        if naso: P.add(tubo([np.array(c)+(0,0,.06),np.array(c)+(0,-.08,.30),np.array(c)+(0,-.22,.44)],[.075,.05,.012],8,7),s)
        else: P.add(tubo([np.array(c)+(-.08,-.13,.07),np.array(c)+(0,-.16,.085),np.array(c)+(.08,-.12,.07)],[.014]*3,4,5),'scuro',ol=False)
    masc((-.72,-.34,.08),'bianco'); masc((-.14,-.36,.08),'cuoio',1); masc((.44,-.34,.08),'oro')
    [cil(P,(x,0,.04),(x,-.10,.10),.02,'acciaio2',5) for x in(-.72,-.14,.44,.86)]; P.add(muovi(piastra([(-.04,0),(.04,0),(0,-.46)],.025,.008,'xy'),None,(.86,-.26,.08)),'acciaio'); P.add(B((.86,-.24,.08),(.18,.04,.05),.01),'oro'); cil(P,(.86,-.22,.08),(.86,-.08,.08),.028,'stoffa',6)
    P.add(tornio([(.34,.08),(.33,.11),(.17,.12),(.15,.34),(.02,.38)],14,c=(-.5,0,.05)),'scuro'); P.add(tornio([(.175,.13),(.17,.18)],14,c=(-.5,0,.05),tappi=False),'stoffa',ol=False); return P,1700
ASS={'stanza':n_stanza,'mappa':n_mappa,'branda':n_branda,'maschere':n_maschere,'espositore':lambda:espositore('capelli','cuoio2','acciaio2'),'base':lambda:base_('capelli','acciaio2')}
PAL_ASS=dict(cuoio=0x3f3040,cuoio2=0x5a4450,capelli=0x2e2536,stoffa=0x6a4ab0,stoffa2=0x3a6a58,stoffa3=0x8a6ad0,lana=0xcab88e,osso=0xa8946e,bocca=0xc83a3a,bianco=0xe8e2ea,acciaio2=0x5c5a72,gemma=0xffcf6a,oro=0xc99a4a,scuro=0x15111c)
# ============================================================ MAGO DEL FUOCO: lo studio col grande camino
def f_stanza():
    P=Pezzo('stanza'); z=-5.0; pareti(P,5.0,'pelo','capelli',30)
    # il camino: bocca larga, fauci di drago scolpite nella cappa
    [P.add(rumore(B((s*1.42,1.05,z+.55),(.62,2.1,.95),.06),.02,1.6,s),'capelli') for s in(-1,1)]; P.add(rumore(B((0,2.28,z+.62),(3.9,.42,1.15),.06),.02,1.6,4),'pelo'); P.add(B((0,2.54,z+.66),(4.2,.12,1.28),.03),'oro'); P.add(B((0,1.0,z+.24),(2.4,2.0,.10),.01),'scuro',ol=False); P.add(muovi(piastra([(-1.55,0),(1.55,0),(1.0,1.7),(.85,2.6),(-.85,2.6),(-1.0,1.7)],.75,.05,'xy'),None,(0,2.6,z+.40)),'pelo')
    P.add(rumore(sfera((0,3.45,z+.85),(.62,.50,.42),14,9),.05,2.2),'capelli'); P.add(rumore(sfera((0,3.18,z+1.15),(.40,.26,.36),12,8),.03,3),'capelli'); [P.add(muovi(sfera((0,0,0),(.11,.06,.05),8,5),E(0,0,-s*.45),(s*.30,3.52,z+1.20)),'gemma',ol=False) for s in(-1,1)]; [P.add(tubo([(s*.42,3.72,z+.80),(s*.85,4.10,z+.75),(s*.95,4.62,z+.85)],[.15,.10,.012],8,10),'oro') for s in(-1,1)]; [pal(P,(s*.14,3.24,z+1.48),.045,'scuro',6,False) for s in(-1,1)]; [P.add(tornio([(.045,0),(.004,-.17)],5,c=(-.27+i*.18,3.02,z+1.32)),'osso') for i in range(4)]
    [P.add(muovi(tornio([(.13,-.65),(.14,.65)],9),E(0,0,PI/2+.08*q),(.05*q,.26+.20*i,z+.62+.10*q)),'cuoio') for i,q in((0,1),(0,-1.2),(1,.2))]; P.add(rumore(sfera((0,.16,z+.62),(.90,.12,.34),12,5),.04,5),'gemma',ol=False)
    # oggetti sulla mensola
    [candela(P,(x,2.60,z+.95),h,1.2) for x,h in((-1.7,.34),(-1.48,.22),(1.72,.28))]; P.add(tornio([(.15,0),(.17,.22),(.06,.34),(.07,.40)],11,c=(1.30,2.60,z+.90)),'gemma',ol=False); cranio(P,(-1.12,2.76,z+.95),1.2,E(0,.3,0))
    # librerie fino al soffitto
    for s in(-1,1):
        x0=s*3.65; P.add(B((x0,2.35,z+.30),(2.9,4.7,.10),.01),'scuro',ol=False); [P.add(B((x0+q*1.45,2.35,z+.42),(.16,4.7,.44),.02),'cuoio') for q in(-1,1)]
        for k in range(7): y=.10+k*.66; P.add(B((x0,y,z+.42),(2.9,.09,.42),.015),'cuoio2'); (libri(P,x0-1.32,x0+1.32,y+.05,z+.46,.50,k*2+(s>0)) if k<6 else None)
        P.add(B((x0,4.72,z+.44),(3.2,.20,.54),.03),'cuoio2')
    [P.add(muovi(B((0,0,0),(.07,3.6,.08),.01),E(-.13),(-3.1+q,1.75,z+.98)),'oro') for q in(-.26,.26)]; [P.add(B((-3.1,.30+i*.42,z+1.17-i*.055),(.54,.05,.09),.01),'oro') for i in range(8)]
    travi(P,-4.8,-1.2,4.78,(-5.0,-2.4,2.4,5.0)); return P,13000
def f_banco():
    """banco da alchimista: alambicco, ampolle, grimorio aperto e una lucertola di fuoco"""
    P=Pezzo('banco'); asse(P,(0,.90,0),(2.0,.12,.90),'cuoio2'); [asse(P,(x,.43,z),(.15,.86,.15),'cuoio') for x in(-.85,.85) for z in(-.32,.32)]; asse(P,(0,.22,0),(1.8,.08,.6),'cuoio'); libri(P,-.75,.1,.27,.10,.34,9)
    P.add(tornio([(.05,0),(.19,.09),(.20,.22),(.07,.36),(.055,.55)],13,c=(-.62,1.12,-.08)),'gemma',ol=False); [cil(P,(-.62+math.sin(a)*.16,.96,-.08+math.cos(a)*.16),(-.62+math.sin(a)*.16,1.20,-.08+math.cos(a)*.16),.016,'acciaio2',4) for a in(0,2.1,4.2)]; P.add(tubo([(-.62,1.66,-.08),(-.50,1.82,-.08),(-.22,1.64,-.05),(-.08,1.28,-.02)],[.05,.045,.03,.02],7,12),'oro'); P.add(tornio([(.11,0),(.12,.16),(.04,.24),(.05,.30)],10,c=(-.08,.96,-.02)),'stoffa3'); fiamma(P,(-.62,.97,-.08),1.0)
    for x,z,s in((.18,-.26,'iride'),(.34,-.28,'stoffa2'),(.48,-.24,'gemma')): P.add(tornio([(.07,0),(.075,.14),(.025,.21),(.032,.27)],9,c=(x,.96,z)),s,ol=False)
    for s in(-1,1): P.add(muovi(rumore(scatola((s*.17,0,0),(.34,.05,.46),.02,2),.006,5),E(.18,-.2,-s*.12),(.52,1.02,.12)),'lana'); [P.add(muovi(B((s*.17,.03,-.14+i*.07),(.24,.006,.018),.001),E(.18,-.2,-s*.12),(.52,1.02,.12)),'bocca',ol=False) for i in range(5)]
    P.add(tubo([(.95,.99,.24),(.78,1.02,.34),(.58,1.02,.40),(.40,1.0,.36),(.22,.98,.40)],[.06,.075,.06,.035,.008],8,14),'bocca'); pal(P,(1.0,1.02,.20),.075,'bocca',8); [pal(P,(1.03,1.07,.20+q*.05),.018,'gemma',5,False) for q in(-1,1)]; return P,3400
def f_trespolo():
    """trespolo con la fenice"""
    P=Pezzo('trespolo'); P.add(tornio([(.34,0),(.32,.07),(.10,.15),(.05,.3),(.05,1.45),(.09,1.52)],12),'oro'); P.add(tubo([(-.44,1.62,0),(-.2,1.52,0),(.2,1.52,0),(.44,1.62,0)],[.035,.05,.05,.035],7,10),'cuoio2')
    P.add(muovi(sfera((0,0,0),(.19,.27,.20),13,9),E(.25),(0,1.86,.02)),'bocca'); P.add(tubo([(0,2.02,.06),(0,2.20,.10),(0,2.34,.12)],[.13,.09,.10],9,8),'bocca'); pal(P,(0,2.38,.13),.115,'bocca',10); P.add(muovi(tornio([(.045,0),(.004,.15)],6),E(PI/2+.35),(0,2.36,.23)),'oro'); [pal(P,(q*.07,2.42,.20),.022,'gemma',5,False) for q in(-1,1)]; P.add(muovi(sfera((0,0,0),(.12,.17,.06),9,6),E(.25),(0,1.86,.18)),'stoffa3',ol=False)
    [P.add(muovi(piastra([(-.03,0),(.03,0),(0,.26)],.02,.004,'xy'),E(-.5,0,q),(0,2.46,.08)),'gemma',ol=False) for q in(-.35,0,.35)]
    for s in(-1,1): [P.add(muovi(piastra([(-.05,0),(.05,0),(.06,-.34),(0,-.50),(-.06,-.34)],.03,.006,'xy'),E(.15,-s*.7,s*(.10+k*.10)),(s*(.18+k*.035),2.02-.03*k,-.03-.05*k)),('bocca','stoffa3','gemma')[k]) for k in range(3)]
    for k,q in enumerate((-.22,-.08,.08,.22)): P.add(tubo([(q*.4,1.66,-.12),(q*.8,1.30,-.26),(q*1.6,.92,-.24),(q*2.0,.66,-.10)],[.05,.045,.05,.008],6,12,flat=.4),('bocca','gemma')[k%2]); 
    return P,2000
def f_libro():
    """grimorio aperto, da far volare"""
    P=Pezzo('libro')
    for s in(-1,1): P.add(muovi(B((s*.16,0,0),(.32,.03,.42),.01),E(0,0,s*.35)),'stoffa'); P.add(muovi(rumore(B((s*.15,.035,0),(.28,.045,.38),.012),.004,6),E(0,0,s*.35)),'lana'); [P.add(muovi(B((s*.15,.06,-.12+i*.06),(.20,.004,.015),.001),E(0,0,s*.35)),'bocca',ol=False) for i in range(5)]
    return P,400
MAG={'stanza':f_stanza,'banco':f_banco,'trespolo':f_trespolo,'libro':f_libro,'espositore':espositore,'base':base_}
PAL_MAG=dict(pelo=0x7a6264,capelli=0x584448,cuoio=0x4a2a20,cuoio2=0x7c4a30,stoffa=0xa8322a,stoffa2=0x3f6a5a,stoffa3=0xe08a30,bocca=0xc8482a,lana=0xe8d8b0,iride=0x4a7ab8,gemma=0xffa040,oro=0xd9a441,osso=0xe0d4b4,scuro=0x1a0f12,acciaio2=0x5a4c54)
