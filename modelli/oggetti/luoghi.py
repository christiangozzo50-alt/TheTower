"""Il luogo di ogni eroe, dietro al piedistallo delle classi. Coordinate della sala: eroe in (0,.5,0), si guarda da z=+6.
Ogni eroe ha il suo file (c_l_<eroe>), che si scarica solo quando lo si guarda."""
from lib import *
from cantina import B,asse,pietra
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,I_,fiamma,spada
RL=random.Random(4)
def r_(a,b): return RL.uniform(a,b)
def muro(P,x0,x1,y0,y1,z,sp=.5,n=30,s='pelo',s2='capelli'):
    """parete liscia con pietre che sporgono qua e là"""
    P.add(B(((x0+x1)/2,(y0+y1)/2,z),(x1-x0,y1-y0,sp),.03),s)
    for i in range(n):
        w,h=r_(.34,.72),r_(.20,.30); x=r_(x0+w/2,x1-w/2); y=y0+.18+round(r_(0,(y1-y0-.36)/.32))*.32; pietra(P,(x,min(y,y1-h/2),z+sp/2),(w,h,.12),s2 if i%3 else s,.012,.03)
def merli(P,x0,x1,y,z,sp=.6,n=8,s='pelo'):
    P.add(B(((x0+x1)/2,y+.09,z),(x1-x0+.1,.18,sp+.16),.03),'capelli'); p=(x1-x0)/n
    for i in range(n): pietra(P,(x0+p*(i+.5),y+.42,z),(p*.56,.50,sp),s,.012,.04)
def arcodi(P,x,y,r,z,sp,s='capelli',n=9,l=.34):
    for i in range(n): a=PI*(i+.5)/n; pietra(P,(x+math.cos(a)*r,y+math.sin(a)*r*1.12,z),(l,PI*r/n*1.02,sp),s,.010,.03,euler(0,0,a))
def sagarco(w,h,r=None,n=12):
    r=r or w; return [(-w,0),(w,0)]+[(math.cos(PI*i/n)*w,h+math.sin(PI*i/n)*w*1.12) for i in range(n+1)]
# ============================================================ CAVALIERE: il cortile del castello
def c_mura():
    P=Pezzo('mura')
    for s in(-1,1):
        a,b=sorted((s*3.4,s*12.5)); muro(P,a,b,0,3.7,-7.6,.6,34); merli(P,a,b,3.7,-7.6,.7,9)
        for x in(5.2,8.2): P.add(muovi(piastra(sagarco(.16,.7),.10,.01,'xy'),None,(s*x,1.7,-7.28)),'scuro',ol=False); arcodi(P,s*x,2.4,.26,-7.26,.14,'capelli',5,.16)
        for i in range(9): P.add(rumore(sfera((s*(3.6+i*1.0),.02,-7.1),(.55,.20+.12*(i%3),.30),8,5),.05,4,i),'stoffa2')
        # edera che scende dai merli
        for i in range(26): x=s*(6.6+r_(-1,1)*.9); y=3.8-r_(0,1)**.7*2.9; P.add(sfera((x,y,-7.22),(r_(.10,.20),r_(.08,.15),.07),6,4),'stoffa2',ol=i%2==0)
    return P,6500
def c_porta():
    """il mastio: portone ad arco con la grata alzata, due torri tonde coi tetti a punta e finestre accese"""
    P=Pezzo('porta'); muro(P,-1.9,-1.15,0,4.9,-7.7,1.0,6); muro(P,1.15,1.9,0,4.9,-7.7,1.0,6); muro(P,-1.2,1.2,3.0,4.9,-7.7,1.0,8); merli(P,-1.9,1.9,4.9,-7.6,1.0,5)
    arcodi(P,0,1.9,1.18,-7.16,.26,'capelli',11,.36); P.add(muovi(piastra(sagarco(1.14,1.9),.06,.005,'xy'),None,(0,0,-8.15)),'iride',ol=False)
    for i in range(5): x=-.88+i*.44; cil(P,(x,1.95,-7.55),(x,3.1,-7.55),.05,'acciaio2',6); P.add(tornio([(.05,1.95),(.004,1.72)],6,c=(x,0,-7.55)),'acciaio2')
    for y in(2.25,2.7): P.add(B((0,y,-7.55),(2.1,.09,.07),.01),'acciaio2')
    # lo stemma sopra il portone
    P.add(muovi(piastra([(-.46,.55),(.46,.55),(.46,-.05),(.28,-.42),(0,-.66),(-.28,-.42),(-.46,-.05)],.14,.03,'xy'),None,(0,4.15,-7.12)),'oro'); P.add(muovi(piastra([(-.36,.45),(.36,.45),(.36,-.02),(.22,-.34),(0,-.52),(-.22,-.34),(-.36,-.02)],.10,.02,'xy'),None,(0,4.15,-7.04)),'stoffa'); P.add(B((0,4.16,-6.97),(.13,.84,.05),.01),'bianco',ol=False); P.add(B((0,4.27,-6.97),(.62,.13,.05),.01),'bianco',ol=False)
    for s in(-1,1):
        c=(s*2.75,0,-7.2); P.add(tornio([(1.22,0),(1.16,.5),(1.02,.7),(1.0,5.0),(1.22,5.35),(1.22,5.62)],22,c=c),'pelo')
        for i in range(34):
            a=r_(-1.45,1.45); y=.9+round(r_(0,12))*.32; pietra(P,(c[0]+math.sin(a)*1.0,y,c[2]+math.cos(a)*1.0),(r_(.30,.46),.25,.14),'capelli' if i%3 else 'pelo',.010,.03,euler(0,a,0))
        for i in range(11): a=TAU*i/11; pietra(P,(c[0]+math.sin(a)*1.13,5.85,c[2]+math.cos(a)*1.13),(.36,.46,.22),'pelo',.01,.03,euler(0,a,0))
        P.add(tornio([(1.02,5.6),(1.36,5.72),(.62,6.75),(.02,8.05)],18,c=c),'stoffa3'); [P.add(toro((c[0],y,c[2]),r,.035,'y',18,4),'acciaio2',ol=False) for r,y in((1.10,6.08),(.80,6.50),(.48,7.05))]; pal(P,(c[0],8.08,c[2]),.09,'oro',8)
        for y,q in((2.2,-s*.25),(4.0,-s*.05)):
            R=euler(0,q,0); t=np.array(c)+R@np.array((0,y,1.0)); P.add(muovi(piastra(sagarco(.17,.46),.10,.01,'xy'),R,t),'gemma',ol=False); P.add(muovi(piastra([(-.27,-.09),(.27,-.09),(.27,.0),(-.27,.0)],.24,.01,'xy'),R,t),'capelli'); P.add(muovi(B((0,.30,.07),(.035,.66,.03),.005),R,t),'acciaio2',ol=False); P.add(muovi(B((0,.34,.07),(.34,.035,.03),.005),R,t),'acciaio2',ol=False)
    return P,9000
def c_manichino():
    """fantoccio da allenamento con elmo ammaccato, scudo e una spada piantata"""
    P=Pezzo('manichino'); cil(P,(0,0,0),(0,1.5,0),.075,'cuoio',8); [cil(P,(0,.08,0),(math.sin(a)*.5,.04,math.cos(a)*.5),.06,'cuoio2',6) for a in(.6,2.7,4.8)]; cil(P,(-.62,1.30,0),(.62,1.30,0),.055,'cuoio2',7)
    P.add(rumore(tornio([(.10,.72),(.27,.80),(.30,1.05),(.27,1.36),(.10,1.48)],12,sz=.78),.02,6),'lana'); [P.add(toro((0,y,0),.285,.022,'y',14,4,sz=.80),'cuoio') for y in(.88,1.20)]; P.add(muovi(toro((0,0,0),.12,.022,'z',14,4),None,(0,1.05,.235)),'stoffa',ol=False); pal(P,(0,1.05,.24),.04,'stoffa',6,False)
    pal(P,(0,1.68,0),(.17,.20,.17),'lana',10); P.add(tornio([(.21,1.64),(.205,1.80),(.13,1.94),(.01,1.98)],12),'acciaio'); P.add(B((0,1.70,.19),(.05,.26,.05),.01),'acciaio')
    P.add(muovi(tornio([(.34,0),(.34,.05),(.14,.10),(.01,.13)],16),euler(PI/2,0,0),(-.55,1.18,.10)),'stoffa'); P.add(muovi(toro((0,.045,0),.33,.03,'y',18,5),euler(PI/2,0,0),(-.55,1.18,.10)),'acciaio')
    G(P,lambda Q:spada(Q,1.05,.12),euler(-1.9,.35,.5),(.32,1.25,.36)); return P,2600
def c_armi():
    """rastrelliera di lance e spade con due scudi appesi"""
    P=Pezzo('armi'); [asse(P,(x,.75,0),(.12,1.5,.14),'cuoio') for x in(-.9,.9)]; [asse(P,(0,y,.02),(2.0,.11,.12),'cuoio2') for y in(.42,1.28)]
    for i,x in enumerate((-.64,-.30,.30,.64)):
        if i in(0,3): cil(P,(x,.05,.13),(x+.04,2.15,.02),.032,'cuoio2',6); P.add(muovi(piastra([(-.075,0),(.075,0),(.05,.18),(0,.40),(-.05,.18)],.04,.012,'xy'),None,(x+.04,2.12,.02)),'acciaio')
        else: G(P,lambda Q:spada(Q,1.1,.12),euler(PI-.06,0,0),(x,1.42,.12))
    for x,s in((-.02,'stoffa'),): P.add(muovi(piastra([(-.32,.42),(.32,.42),(.32,-.02),(.19,-.32),(0,-.50),(-.19,-.32),(-.32,-.02)],.08,.02,'xy',bomb=.05),None,(x,.90,.20)),'oro'); P.add(muovi(piastra([(-.26,.36),(.26,.36),(.26,-.02),(.15,-.27),(0,-.41),(-.15,-.27),(-.26,-.02)],.08,.02,'xy',bomb=.05),None,(x,.90,.23)),s); P.add(B((x,.93,.31),(.08,.62,.04),.01),'bianco',ol=False)
    return P,2400
def c_fieno():
    P=Pezzo('fieno'); 
    for c,a in(((0,.28,0),.1),((.85,.26,.10),-.2),((.35,.80,.02),.25)):
        R=euler(0,a,0); P.add(muovi(rumore(scatola((0,0,0),(.88,.52,.56),.05,2),.03,5,int(c[0]*9)),R,c),'lana'); [P.add(muovi(B((x,0,0),(.045,.54,.58),.01),R,c),'cuoio',ol=False) for x in(-.22,.22)]
    G(P,lambda Q:(cil(Q,(0,0,0),(0,1.5,0),.03,'cuoio2',6),[cil(Q,(x,-.36,0),(x,0,0),.018,'acciaio',5) for x in(-.12,0,.12)],cil(Q,(-.13,0,0),(.13,0,0),.022,'acciaio',5)),euler(PI-.1,0,.32),(1.05,1.75,.38)); return P,900
CAV={'mura':c_mura,'porta':c_porta,'manichino':c_manichino,'armi':c_armi,'fieno':c_fieno}
PAL_CAV=dict(pelo=0x9d98a0,capelli=0x77717f,stoffa=0x2f62b8,stoffa2=0x4c7d3e,stoffa3=0x33528c,lana=0xd8b765,cuoio=0x563822,cuoio2=0x8d6038,gemma=0xffc05a,iride=0xf2b27a)
# ============================================================ SAMURAI: il giardino dei ciliegi
def s_torii():
    P=Pezzo('torii')
    for s in(-1,1):
        P.add(tubo([(s*2.95,0,-5.4),(s*2.72,5.0,-5.4)],[.27,.21],14,8),'stoffa'); P.add(tornio([(.42,0),(.40,.36),(.30,.42)],14,c=(s*2.95,0,-5.4)),'capelli'); P.add(tornio([(.285,.42),(.28,.80)],14,c=(s*2.93,0,-5.4),tappi=False),'scuro',ol=False); P.add(tornio([(.24,4.88),(.34,4.98),(.34,5.08)],12,c=(s*2.72,0,-5.4)),'scuro')
    P.add(B((0,4.05,-5.4),(6.7,.34,.22),.03),'stoffa'); [P.add(B((s*2.80+s*.36,4.05,-5.4),(.16,.46,.30),.02),'oro') for s in(-1,1)]
    X=np.linspace(-3.95,3.95,17); y=lambda x:5.12+.034*x*x
    for h,sp,d,s in((.0,.34,.34,'stoffa'),(.30,.20,.62,'scuro')):
        W=[];
        for x in X: k=y(x)+h; W.append([(x,k-sp/2,-5.4-d/2),(x,k-sp/2,-5.4+d/2),(x,k+sp/2,-5.4+d/2),(x,k+sp/2,-5.4-d/2)])
        w,f=griglia(np.array(W),True); f+=[(3,2,1,0),tuple(16*4+i for i in range(4))]; P.add((w,f),s)
    P.add(B((0,4.60,-5.32),(.72,.86,.16),.03),'oro'); P.add(B((0,4.60,-5.22),(.54,.68,.06),.01),'scuro',ol=False); [P.add(B(c,d,.01),'oro',ol=False) for c,d in(((0,4.72,-5.17),(.34,.06,.04)),((0,4.60,-5.17),(.06,.44,.04)),((0,4.48,-5.17),(.26,.06,.04)))]
    # corda sacra con le strisce di carta
    P.add(tubo([(x,3.72-.42*(1-(x/2.6)**2),-5.18) for x in np.linspace(-2.6,2.6,9)],[.05,.08,.12,.08,.05],8,24,bugna=lambda t,a:1+.18*math.sin(a+t*90)),'lana')
    for x in(-1.7,-.6,.6,1.7):
        yy=3.62-.42*(1-(x/2.6)**2); [P.add(B((x+(.09 if i%2 else -.03),yy-.13-i*.17,-5.12),(.18,.19,.03),.004),'bianco') for i in range(4)]
    return P,5000
def s_ciliegio():
    """ciliegio in fiore: tronco storto a sinistra, chioma a nuvole che si apre verso destra (+x)"""
    P=Pezzo('ciliegio'); P.add(tubo([(0,-.1,0),(-.14,.8,.05),(.16,1.7,.0),(.02,2.6,.1),(.42,3.5,.0)],[.46,.30,.25,.21,.13],11,26,bugna=lambda t,a:1+.12*math.sin(a*3+t*14)),'cuoio2'); [P.add(tubo([(0,.25,0),(math.sin(a)*.5,.05,math.cos(a)*.5),(math.sin(a)*.95,-.06,math.cos(a)*.95)],[.20,.12,.03],7,8),'cuoio2') for a in(.4,1.7,3.0,4.3,5.5)]
    RAMI=(((.10,1.8,0),(.9,2.5,.3),(1.75,2.85,.45)),((.05,2.3,0),(-.7,2.9,.2),(-1.35,3.5,.1)),((.10,2.7,0),(.9,3.5,-.1),(1.9,3.95,.1)),((.42,3.4,0),(.5,4.1,.1),(.35,4.7,.0)),((.2,2.9,.05),(.0,3.6,.55),(-.3,4.0,.75)))
    for r in RAMI: P.add(tubo(r,[.13,.085,.035],7,10),'cuoio2')
    N=((1.75,2.95,.45,.62),(1.10,2.85,.45,.42),(2.10,3.95,.10,.72),(1.25,3.85,.10,.66),(-1.35,3.55,.10,.72),(-.70,3.25,.30,.48),(.35,4.80,0,.80),(-.45,4.35,.55,.70),(1.10,4.65,-.10,.62),(-1.15,4.35,.0,.55),(.40,4.0,.45,.60),(2.55,3.45,.30,.42))
    for i,(x,yy,z,r) in enumerate(N):
        W,F=sfera((0,0,0),(r,r*.66,r*.82),16,10); q=rumore((W,F),r*.17,3.4/r*.62,i+3); P.add(muovi(q,None,(x,yy,z)),'stoffa3' if i%3 else 'bocca')
        for k in range(9): a,b=r_(0,TAU),r_(-.2,1.2); P.add(sfera((x+math.cos(a)*math.cos(b)*r*.98,yy+math.sin(b)*r*.66,z+math.sin(a)*math.cos(b)*r*.8),(.11,.09,.09),6,4),'bocca' if i%3 else 'bianco',ol=False)
    return P,6500
def s_pagoda():
    P=Pezzo('pagoda'); y=0; z=-12.0
    P.add(B((0,.35,z),(5.2,.7,3.4),.05),'capelli')
    y=.7
    for i in range(4):
        w=3.3-i*.55; h=1.35-i*.10; P.add(B((0,y+h/2,z),(w,h,w*.7),.02),'lana'); [P.add(B((x*w/2,y+h/2,z+w*.36),(.16,h,.16),.01),'stoffa') for x in(-1,-.34,.34,1)]; P.add(B((0,y+h*.5,z+w*.355),(w*.27,h*.72,.06),.01),'gemma',ol=False); [P.add(B((x*w*.33,y+h*.55,z+w*.355),(w*.17,h*.45,.06),.01),'gemma',ol=False) for x in(-1,1)]
        P.add(B((0,y+h*.16,z+w*.42),(w+.4,.08,.10),.01),'stoffa'); y+=h; k=w*.5+.85-i*.05
        G_=[]                      # tetto con le punte all'insù
        for r,yy in((1.0,0),(.80,.16),(.50,.46),(.30,.62)):
            G_.append([(math.copysign(min(1,abs(math.cos(a))*1.42),math.cos(a))*k*r,yy+(.30*r**6 if abs(abs(math.cos(a))-abs(math.sin(a)))<.2 else 0),math.copysign(min(1,abs(math.sin(a))*1.42),math.sin(a))*k*r*.78) for a in np.linspace(0,TAU,17)[:-1]])
        w_,f_=griglia(np.array(G_),True); f_.append(tuple(range(16))); f_.append(tuple(3*16+j for j in range(16))); P.add(muovi((w_,f_),None,(0,y,z)),'acciaio2'); y+=.50
    P.add(tornio([(.20,0),(.24,.12),(.06,.2),(.06,1.5),(.004,1.75)],10,c=(0,y,z)),'oro'); [P.add(toro((0,y+.35+i*.24,z),.17-.022*i,.035,'y',12,4),'oro') for i in range(5)]
    return P,4000
def s_lanterna():
    P=Pezzo('lanterna'); P.add(rumore(tornio([(.36,0),(.34,.14),(.20,.22),(.15,.34),(.14,.86),(.22,.96),(.36,1.06),(.36,1.14)],6),.01,5),'pelo'); P.add(tornio([(.21,1.13),(.21,1.44)],6),'gemma',ol=False); [P.add(B((math.sin(TAU*i/6)*.225,1.285,math.cos(TAU*i/6)*.225),(.075,.34,.075),.01),'pelo') for i in range(6)]
    P.add(rumore(tornio([(.30,1.42),(.52,1.50),(.50,1.58),(.20,1.80),(.10,1.84)],6),.01,5),'pelo'); P.add(tornio([(.07,1.82),(.12,1.92),(.09,2.02),(.01,2.12)],8),'pelo'); [P.add(sfera((math.sin(a)*.32,1.62,math.cos(a)*.32),(.15,.05,.12),7,4),'stoffa2',ol=False) for a in(.5,1.2,3.6)]; return P,900
def s_rocce():
    """rocce con muschio, bambù e un cespuglio tondo"""
    P=Pezzo('rocce'); 
    for x,z,r,h in((0,0,.55,.62),(.75,.12,.36,.34),(-.55,.25,.28,.26)): P.add(rumore(sfera((x,h*.35,z),(r,h,r*.8),12,8),.09,2.4,int(x*10)+3),'pelo'); P.add(sfera((x-.04,h*1.16,z),(r*.55,.10,r*.42),9,5),'stoffa2',ol=False)
    P.add(rumore(sfera((1.35,.30,-.2),(.48,.42,.44),12,8),.05,5,2),'stoffa2')
    for i,(x,h) in enumerate(((-.2,3.2),(.12,3.9),(.38,2.9),(-.48,2.5))):
        z=-.55-.12*(i%2); cil(P,(x,0,z),(x+.10*(i-1),h,z),.065,'iride',7); [P.add(toro((x+.10*(i-1)*q/h,q,z),.068,.018,'y',8,4),'stoffa2',ol=False) for q in np.arange(.5,h,.52)]
        for k in range(6): q=h-.2-k*.28; s=1 if k%2 else -1; P.add(muovi(piastra([(0,0),(.20,.07),(.52,-.04),(.20,-.05)],.012,.002,'xy'),euler(0,(0 if s>0 else PI)+.4*(k%3-1),-.35),(x+.10*(i-1)*q/h,q,z)),'stoffa2')
    return P,2400
SAM={'torii':s_torii,'ciliegio':s_ciliegio,'pagoda':s_pagoda,'lanterna':s_lanterna,'rocce':s_rocce}
PAL_SAM=dict(stoffa=0xcc3b2c,stoffa3=0xf08fb2,bocca=0xffc2d6,bianco=0xfff2f4,cuoio2=0x5c4140,cuoio=0x3a2a2e,pelo=0x8d8f9c,capelli=0x5d6072,stoffa2=0x5f8a48,iride=0x7fae58,gemma=0xffc865,lana=0xead9b8,acciaio2=0x2f4058,scuro=0x231c2a,oro=0xe0ae48)
# ============================================================ NEGROMANTE: il cimitero sotto la luna
def n_cripta():
    P=Pezzo('cripta'); z=-7.0
    for i in range(3): pietra(P,(0,.12+i*.22,z+1.75-i*.36),(4.6-i*.5,.24,.8),'capelli' if i%2 else 'pelo',.02,.03)
    muro(P,-2.5,-.95,.6,3.7,z,1.0,12); muro(P,.95,2.5,.6,3.7,z,1.0,12); muro(P,-1.0,1.0,2.9,3.7,z,1.0,4)
    P.add(muovi(piastra(sagarco(.94,1.3),.05,.005,'xy'),None,(0,.6,z-.35)),'gemma',ol=False); arcodi(P,0,1.9,1.02,z+.52,.24,'capelli',9,.30)
    # le ante di ferro, una scardinata
    for s,a,t in((-1,-1.05,0),(1,.72,.10)):
        def an(Q):
            [cil(Q,(x,0,0),(x,1.9+.10*(i%2),0),.035,'acciaio2',6) for i,x in enumerate((0,.21,.42,.63,.84))]; [Q.add(B((.42,y,0),(.88,.07,.05),.01),'acciaio2') for y in(.25,1.0,1.7)]
        G(P,an,euler(0,(0 if s<0 else PI)+a*(1 if s<0 else 1),0)@euler(0,0,t),(s*.92,.62,z+.55))
    for s in(-1,1):
        P.add(tornio([(.38,.6),(.38,.80),(.27,.90),(.23,1.1),(.22,3.2),(.30,3.35),(.38,3.45),(.38,3.62)],12,c=(s*2.15,0,z+.95)),'pelo'); P.add(tornio([(.38,.6),(.38,.80),(.27,.90),(.23,1.1),(.22,3.2),(.30,3.35),(.38,3.45),(.38,3.62)],12,c=(s*1.35,0,z+.95)),'pelo')
    pietra(P,(0,3.80,z+.35),(5.7,.36,2.1),'capelli',.02,.04); P.add(muovi(piastra([(-2.8,0),(2.8,0),(0,1.45)],1.6,.05,'xy'),None,(0,3.98,z+.30)),'pelo'); [P.add(muovi(B((0,0,0),(3.35,.22,2.0),.04),euler(0,0,-s*.478),(s*1.48,4.78,z+.30)),'capelli') for s in(-1,1)]
    cranio(P,(0,4.42,z+1.20),3.0,mandibola=.02); P.add(tornio([(.20,0),(.10,.12),(.10,.35)],8,c=(0,5.45,z+.9)),'capelli'); P.add(B((0,6.15,z+.9),(.18,1.1,.18),.03),'pelo'); P.add(B((0,6.35,z+.9),(.74,.18,.18),.03),'pelo')
    for i in range(22): s=RL.choice((-1,1)); P.add(sfera((s*r_(1.2,2.7),3.75-r_(0,1)**2*1.6,z+r_(.6,1.42)),(r_(.10,.2),r_(.08,.2),.08),6,4),'stoffa2',ol=i%2==0)
    return P,8000
def n_albero():
    """albero morto, coi rami ad artiglio che si allungano verso +x, e una lanterna appesa"""
    P=Pezzo('albero'); bg=lambda t,a:1+.16*math.sin(a*3+t*11)
    P.add(tubo([(0,-.1,0),(-.20,1.0,.0),(.12,2.0,.05),(-.10,3.0,.0),(.25,4.1,.0),(.15,5.1,.05)],[.52,.34,.29,.22,.13,.03],10,30,bugna=bg),'cuoio'); [P.add(tubo([(0,.3,0),(math.sin(a)*.6,.08,math.cos(a)*.6),(math.sin(a)*1.2,-.08,math.cos(a)*1.2)],[.22,.12,.02],7,8,bugna=bg),'cuoio') for a in(.3,1.6,2.8,4.2,5.4)]
    for r,q in((((.05,1.9,0),(.9,2.6,.2),(1.7,2.7,.3),(2.5,3.2,.3)),.17),(((-.05,2.6,0),(-.8,3.2,.1),(-1.3,4.0,.1),(-1.9,4.3,.0)),.15),(((.0,3.2,0),(.8,3.9,.1),(1.5,4.0,.2),(2.2,4.6,.1)),.13),(((.25,4.0,0),(-.4,4.6,.1),(-.7,5.3,.0)),.09)):
        P.add(tubo(r,[q,q*.7,q*.45,.012],7,16,bugna=bg),'cuoio'); C=cr(r,9)
        for k in(3,4,5,6,7): s=1 if k%2 else -1; o=C[k]; P.add(tubo([o,o+np.array((.22*np.sign(r[-1][0]),.28*s,.05)),o+np.array((.50*np.sign(r[-1][0]),.40*s+.10,.02))],[q*.40,q*.22,.008],5,7),'cuoio')
    pal(P,(.02,1.55,.30),(.16,.22,.06),'scuro',9,False); catena(P,(1.72,2.64,.3),(1.72,2.02,.3),5,.055); P.add(tornio([(.02,2.02),(.17,1.90),(.17,1.86)],8,c=(1.72,0,.3)),'acciaio2'); P.add(tornio([(.11,1.50),(.13,1.86)],8,c=(1.72,0,.3)),'gemma',ol=False); P.add(tornio([(.10,1.42),(.17,1.45),(.17,1.50)],8,c=(1.72,0,.3)),'acciaio2'); [cil(P,(1.72+math.sin(a)*.15,1.48,.3+math.cos(a)*.15),(1.72+math.sin(a)*.15,1.88,.3+math.cos(a)*.15),.018,'acciaio2',4) for a in(0,PI/2,PI,PI*1.5)]
    # il corvo
    c=np.array((.92,2.86,.2)); P.add(muovi(sfera((0,0,0),(.24,.13,.12),10,7),euler(0,0,.35),c),'scuro'); pal(P,c+(.22,.16,0),.095,'scuro',9); P.add(muovi(tornio([(.045,0),(.004,.17)],6),euler(0,0,-PI/2-.15),c+(.29,.16,0)),'oro'); P.add(muovi(piastra([(-.08,.05),(-.08,-.05),(-.42,-.07),(-.40,.04)],.05,.01,'xy'),euler(0,0,.35),c),'scuro'); pal(P,c+(.26,.19,.075),.024,'gemma',5,False); return P,6000
def terra_(P,x,z,w=.6): P.add(rumore(sfera((x,.0,z+.25),(w,.16,w*.95),10,5),.04,3,int(x*7)),'cuoio2')
def n_lapidi():
    """tre lapidi storte, una con la croce, con erba, ossa e una mano che spunta dalla terra"""
    P=Pezzo('lapidi')
    def tonda(Q): Q.add(rumore(piastra(sagarco(.38,.72),.20,.03,'xy'),.012,5),'pelo'); Q.add(B((0,.70,.11),(.40,.05,.03),.005),'capelli',ol=False); [Q.add(B((0,.54-i*.12,.11),(.44-.08*i,.04,.03),.005),'capelli',ol=False) for i in range(3)]; Q.add(sfera((-.22,1.05,.02),(.18,.07,.13),7,4),'stoffa2',ol=False)
    def croce(Q): Q.add(rumore(B((0,.10,0),(.72,.24,.46),.03),.012,5),'capelli'); Q.add(rumore(B((0,.86,0),(.20,1.35,.17),.03),.010,5),'pelo'); Q.add(rumore(B((0,1.10,0),(.80,.20,.17),.03),.010,5),'pelo'); Q.add(muovi(toro((0,0,0),.27,.045,'z',18,5),None,(0,1.10,0)),'pelo')
    def rotta(Q): Q.add(rumore(piastra([(-.34,0),(.34,0),(.34,.44),(.12,.56),(.02,.42),(-.18,.66),(-.34,.60)],.20,.03,'xy'),.012,5),'pelo'); Q.add(muovi(rumore(piastra([(-.2,0),(.3,.05),(.2,.34),(-.1,.30)],.18,.03,'xy'),.012,5),euler(-1.35,.4,0),(.52,.12,.34)),'pelo')
    G(P,tonda,euler(-.08,.15,.09),(-.95,0,.05)); G(P,croce,euler(.05,-.1,-.10),(.10,0,-.35)); G(P,rotta,euler(-.05,-.2,.05),(1.05,0,.10)); terra_(P,-.95,.2); terra_(P,1.05,.3)
    x,z=-.92,.62; cil(P,(x,-.05,z),(x+.04,.34,z),.045,'osso',7); pal(P,(x+.04,.40,z),(.085,.08,.05),'osso',8)
    for i in range(5): a=(i-2)*.36; b=np.array((x+.04+math.sin(a)*.08,.44,z)); m=b+np.array((math.sin(a)*.13,.12,.02)); P.add(tubo([b,m,m+np.array((math.sin(a)*.02,.09,.09))],[.022,.020,.010],5,7),'osso')
    cranio(P,(.36,.13,.72),1.15,euler(-.1,.5,.15)); osso(P,(.62,.04,.80),(1.02,.05,.66),.032); return P,4200
def n_cancellata():
    """un tratto di cancellata con punte a lancia, storta"""
    P=Pezzo('cancellata')
    for x in(-1.5,1.5): pietra(P,(x,.75,0),(.34,1.5,.34),'pelo',.02,.04); pietra(P,(x,1.58,0),(.46,.18,.46),'capelli',.012,.03); pal(P,(x,1.80,0),.17,'capelli',9)
    for i in range(9):
        if i==5: continue
        x=-1.20+i*.30; d=.10 if i in(4,6) else 0; cil(P,(x,0,0),(x+d,1.45,d),.030,'acciaio2',6); P.add(tornio([(.02,1.42),(.075,1.50),(.004,1.74)],6,c=(x+d,0,d)),'acciaio2')
    [P.add(B((0,y,0),(2.7,.07,.06),.01),'acciaio2') for y in(.32,1.22)]; return P,1500
def n_candele():
    """teschi impilati con candele verdi che colano"""
    P=Pezzo('candele'); [cranio(P,c,k,euler(0,a,0)) for c,k,a in(((-.20,.17,.02),1.5,.5),((.22,.17,.05),1.45,-.4),((.0,.17,-.22),1.4,0),((.02,.50,.0),1.5,.1))]
    for x,yy,z,h in((.02,.68,-.02,.26),(-.48,.0,.20,.34),(.52,.0,.16,.24),(.44,.0,-.22,.46)): P.add(tornio([(.085,0),(.065,.03),(.058,h),(.02,h+.01)],9,c=(x,yy,z)),'lana'); [P.add(sfera((x+math.sin(a)*.058,yy+h-.07-.03*a,z+math.cos(a)*.058),(.018,.07,.018),5,4),'lana',ol=False) for a in(.3,2.0,4.1)]; fiamma(P,(x,yy+h+.01,z),1.1)
    return P,3200
NEG={'cripta':n_cripta,'albero':n_albero,'lapidi':n_lapidi,'cancellata':n_cancellata,'candele':n_candele}
PAL_NEG=dict(pelo=0x858da0,capelli=0x565d72,cuoio=0x43363f,cuoio2=0x4d3e3c,acciaio2=0x343a4c,gemma=0x8dff6e,osso=0xdcd6b8,lana=0xd9d2b4,stoffa2=0x4d6b45,scuro=0x15121b,stoffa=0x5a2f7c)
