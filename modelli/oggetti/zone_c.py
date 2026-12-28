"""Osservatorio, Sala del trono, Vetta (piani 71-100): arredi delle stanze e pezzi con cui si scrive il numero del piano."""
from lib import *
from cantina import B,asse,pietra,slp,candela,arcopietre,R_
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,cassone,ripiani,fiamma,I_,spada,elmo_,scudo_,libri,aperto,gufo_
from zone_b import sposta
def stella_(P,c,r,slot='gemma',sp=.10,ol=True,a=0): q=[(math.sin(TAU*i/10+a)*(r if i%2==0 else r*.45),math.cos(TAU*i/10+a)*(r if i%2==0 else r*.45)) for i in range(10)][::-1]; P.add(piastra(q,sp,.015,'xy'),slot,ol=ol); sposta(P,c)
def luna_(P,c,r,slot='gemma',sp=.10,ol=True): A=np.linspace(-2.1,2.1,13); q=[(-math.cos(a)*r,math.sin(a)*r) for a in A]+[(-math.cos(a)*r*.80+r*.38,math.sin(a)*r*.86) for a in A[::-1]]; P.add(piastra(q,sp,.012,'xy'),slot,ol=ol); sposta(P,c)
# ============================================================ OSSERVATORIO
def fregio_g():
    """sole e luna d'ottone sulla lesena"""
    P=Pezzo('fregio'); P.add(tornio([(.34,0),(.34,.06),(.26,.12),(.01,.16)],22,asse='z',c=(0,0,.04)),'oro')
    for i in range(12): a=TAU*i/12; L=.60 if i%2==0 else .48; P.add(muovi(piastra([(-.07,.36),(.07,.36),(0,L)],.06,.01,'xy'),euler(0,0,a),(0,0,.08)),'oro')
    luna_(P,(.06,0,.22),.22,'iride',.05); [pal(P,(s*.09-.02,.06,.205),(.025,.03,.02),'scuro',5,False) for s in()]; return P,800
def telescopio():
    """telescopio grande d'ottone sul treppiede"""
    P=Pezzo('telescopio'); [cil(P,(math.sin(a)*.80,0,math.cos(a)*.60),(0,1.30,0),.06,'cuoio') for a in(.4,2.5,4.6)]; pal(P,(0,1.36,0),.15,'oro',12); R=euler(0,0,-.95)
    P.add(muovi(tornio([(.09,-1.0),(.12,-.96),(.12,-.70),(.17,-.66),(.17,-.05),(.23,0),(.23,.85),(.30,.90),(.30,1.10),(.24,1.10),(.23,.98)],20),R,(.05,1.62,0)),'oro'); [P.add(muovi(toro((0,t,0),r,.030,'y',22,5),R,(.05,1.62,0)),'cuoio') for t,r in((-.66,.17),(0,.235),(.42,.235),(.88,.30))]
    P.add(muovi(tornio([(.235,1.02),(.01,1.06)],18,tappi=False),R,(.05,1.62,0)),'gemma',ol=False); cil(P,(-.05,1.95,.20),(.45,2.32,.20),.045,'cuoio',7); pal(P,(-.35,1.25,.22),.09,'oro',8); return P,1700
def armillare():
    """sfera armillare: anelli d'ottone attorno a un sole acceso"""
    P=Pezzo('armillare'); P.add(tornio([(.46,0),(.46,.08),(.20,.18),(.09,.34),(.07,.70),(.14,.86)],16),'cuoio2')
    for R,r in((euler(0,0,.4),.84),(euler(PI/2,0,.4),.78),(euler(PI/2-.5,.3,0),.72),(euler(.2,PI/2,0),.68)): P.add(muovi(toro((0,0,0),r,.030,'z',32,5),R,(0,1.72,0)),'oro')
    pal(P,(0,1.72,0),.20,'gemma',14,False); [pal(P,(math.cos(a)*r,1.72+math.sin(a)*r*.6,math.sin(a*1.7)*.35),k,s,9) for a,r,k,s in((.5,.52,.08,'iride'),(2.4,.58,.10,'stoffa'),(4.2,.50,.07,'stoffa2'))]; return P,1700
def orologione():
    """orologio astrale a muro coi segni"""
    P=Pezzo('orologione'); P.add(tornio([(1.45,0),(1.45,.14),(1.32,.20),(1.28,.12),(.01,.12)],36,asse='z',c=(0,0,0)),'cuoio2'); P.add(tornio([(1.27,.125),(.01,.13)],32,asse='z',tappi=False),'iride',ol=False); P.add(toro((0,0,.15),1.33,.05,'z',40,6),'oro'); P.add(toro((0,0,.14),.86,.022,'z',32,5),'oro')
    for i in range(12): a=TAU*i/12; c=(math.sin(a)*1.07,math.cos(a)*1.07,.17); (stella_(P,c,.13,'gemma',.05,False) if i%3==0 else pal(P,c,(.055,.055,.03),'oro',8,False))
    for i in range(16): a=i*2.4; r=.75*math.sqrt(((i*.618)%1)); pal(P,(math.cos(a)*r,math.sin(a)*r,.14),.018+.012*(i%3==0),'bianco',5,False)
    P.add(muovi(piastra([(-.05,-.2),(.05,-.2),(.035,.72),(0,.86),(-.035,.72)],.04,.006,'xy'),euler(0,0,-.7),(0,0,.24)),'oro'); P.add(muovi(piastra([(-.06,-.15),(.06,-.15),(.05,.42),(0,.58),(-.05,.42)],.04,.006,'xy'),euler(0,0,1.4),(0,0,.20)),'bianco'); pal(P,(0,0,.28),.10,'oro',10); luna_(P,(-.34,.34,.17),.17,'gemma',.04,False); return P,1700
def mappastelle():
    """lavagna con le costellazioni e un orsetto disegnato male"""
    P=Pezzo('mappastelle'); w,h=2.7,1.75; P.add(B((0,h/2,.05),(w,h,.07),.01),'stoffa3'); [asse(P,(0,y,.09),(w+.18,.12,.12),'cuoio2') for y in(0,h)]; [asse(P,(s*w/2,h/2,.09),(.12,h,.12),'cuoio2') for s in(-1,1)]
    def cos_(L,pts):
        for x,y in pts: stella_(P,(x,y,.105),.062,'bianco',.02,False)
        for a,b in L: cil(P,(pts[a][0],pts[a][1],.095),(pts[b][0],pts[b][1],.095),.010,'bianco',4,ol=False)
    cos_([(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,3)],[(-1.15,1.45),(-.92,1.38),(-.74,1.22),(-.52,1.12),(-.46,.86),(-.16,.90),(-.12,1.18)]); cos_([(0,1),(1,2),(2,3),(3,4)],[(.20,1.50),(.38,1.22),(.58,1.42),(.78,1.18),(.98,1.46)])
    for c,r in(((.62,.48),.24),((.42,.72),.09),((.82,.72),.09)): P.add(toro((c[0],c[1],.095),r,.012,'z',18,4),'bianco',ol=False)
    [pal(P,(.62+s*.09,.54,.10),(.022,.022,.01),'bianco',5,False) for s in(-1,1)]; P.add(tubo([(.52,.42,.10),(.62,.36,.10),(.72,.42,.10)],[.010]*3,4,5),'bianco',ol=False)
    for i in range(4): P.add(B((-.95+(i%2)*.14,.62-i*.12,.095),(.50-.1*(i%2),.022,.01),.002),'bianco',ol=False)
    P.add(B((0,.02,.20),(w*.8,.05,.16)),'cuoio2'); [cil(P,(x,.07,.22),(x+.13,.07,.24),.02,s,5,ol=False) for x,s in((-.5,'bianco'),(-.2,'gemma'),(.3,'bianco'))]; return P,2300
def planetario():
    """pianeti appesi che girano: si appende dall'origine"""
    P=Pezzo('planetario'); cil(P,(0,0,0),(0,-1.6,0),.03,'oro'); pal(P,(0,-1.75,0),.30,'gemma',14,False)
    for a,L,d,r,s in((.3,1.45,-.95,.20,'stoffa'),(2.1,1.15,-1.25,.15,'stoffa2'),(3.6,1.60,-.75,.24,'iride'),(5.0,1.0,-1.45,.12,'bocca')):
        x,z=math.cos(a)*L,math.sin(a)*L*.55; cil(P,(0,-.55,0),(x,-.45,z),.018,'oro',5); cil(P,(x,-.45,z),(x,d-r,z),.008,'oro',4,ol=False); pal(P,(x,d-r-.1,z),r,s,13); (s=='iride') and P.add(muovi(toro((0,0,0),r*1.6,.030,'y',24,4,flat=.4),euler(.35,0,.3),(x,d-r-.1,z)),'oro')
    return P,1700
def strumenti():
    """banco dell'astronomo: ampolle, cannocchiale, sfera di cristallo"""
    P=Pezzo('strumenti'); asse(P,(0,.92,0),(2.4,.10,.86),'cuoio2'); [cil(P,(x,0,z),(x*.94,.88,z*.9),.055,'cuoio') for x in(-1.05,1.05) for z in(-.32,.32)]; asse(P,(0,.32,0),(2.1,.07,.62),'cuoio')
    P.add(tornio([(.17,.97),(.12,1.04),(.12,1.06)],14,c=(0,0,.05)),'oro'); pal(P,(0,1.26,.05),.23,'iride',16); [pal(P,(x,y,.24),.022,'bianco',5,False) for x,y in((-.06,1.32),(.05,1.22),(.02,1.36))]
    for x,r,s in((-.85,.13,'stoffa'),(-.55,.10,'stoffa2'),(.95,.12,'bocca')): P.add(tornio([(r*.8,.97),(r,1.02),(r*.95,1.14),(r*.35,1.26),(r*.35,1.40),(r*.48,1.42)],12,c=(x,0,-.08)),s)
    cil(P,(.38,1.03,.22),(.78,1.05,.10),.06,'oro',9,.045); cil(P,(.78,1.05,.10),(.98,1.06,.04),.042,'cuoio',8); aperto(P,(-.62,1.0,.24),.55); [libri(P,-.9,.4,.36,0,.36,.26)]; P.add(muovi(cil_carta:=tornio([(.05,-.3),(.05,.3)],7),euler(0,.4,PI/2),(.72,.42,.05)),'lana'); return P,2600
def meteorite_():
    """meteorite sul piedistallo, crepe che brillano"""
    P=Pezzo('meteorite'); pietra(P,(0,.14,0),(1.2,.28,1.0),'capelli'); pietra(P,(0,.40,0),(.86,.26,.72),'pelo'); P.add(rumore(sfera((0,1.12,0),(.66,.60,.55),18,12),.13,2.2,6),'scuro')
    for i in range(12): a=i*2.4; b=((i*.618)%1-.5)*2.2; d=np.array((math.sin(a)*math.cos(b)*.62,math.sin(b)*.56,abs(math.cos(a)*math.cos(b))*.50+.04)); pal(P,(d[0],1.12+d[1],d[2]),(.07,.06,.06),'gemma',7,False)
    [cil(P,(math.sin(a)*.5,.54,math.cos(a)*.42),(math.sin(a)*.40,.80,math.cos(a)*.34),.03,'oro',5) for a in(.8,2.3,3.9,5.5)]; return P,1400
def n_stella():
    P=Pezzo('n_stella'); stella_(P,(0,0,.08),.30,'gemma',.10); return P,120
def n_luna():
    P=Pezzo('n_luna'); luna_(P,(0,0,.08),.27,'oro',.12); return P,200
def n_filo():
    """filo d'oro fra due stelle, lungo 1 lungo x"""
    P=Pezzo('n_filo'); cil(P,(-.5,0,.06),(.5,0,.06),.028,'oro',6); return P,40
def n_pianeta():
    P=Pezzo('n_pianeta'); pal(P,(0,0,.18),.17,'stoffa',14); P.add(muovi(toro((0,0,0),.27,.030,'y',22,5,flat=.4),euler(.45,0,.35),(0,0,.18)),'oro'); return P,380
Z_OSSERVA=dict(fregio=fregio_g,telescopio=telescopio,armillare=armillare,orologione=orologione,mappastelle=mappastelle,planetario=planetario,strumenti=strumenti,meteorite=meteorite_,n_stella=n_stella,n_luna=n_luna,n_filo=n_filo,n_pianeta=n_pianeta)
PAL_Z_OSSERVA=dict(pelo=0x7a7aa2,capelli=0x54547c,cuoio=0x3e2c3a,cuoio2=0x6e4a44,oro=0xd8a24c,stoffa=0xd8583e,stoffa2=0x52a878,stoffa3=0x22284e,iride=0x3a5ac8,bocca=0xb060c0,bianco=0xf0f2ff,lana=0xe8e0d0,gemma=0xffe49a,scuro=0x141428)
# ============================================================ SALA DEL TRONO
def fregio_h():
    """leone d'oro coronato sulla lesena"""
    P=Pezzo('fregio'); [P.add(sfera((math.sin(a)*.34,math.cos(a)*.34,.10),(.17,.17,.10),8,6),'pelle') for a in np.linspace(0,TAU,13)[:-1]]; P.add(sfera((0,0,.18),(.32,.33,.20),16,10),'oro'); P.add(sfera((0,-.12,.36),(.17,.13,.12),12,7),'oro'); pal(P,(0,-.04,.47),(.06,.045,.03),'scuro',7,False); [pal(P,(s*.13,.09,.345),(.045,.035,.02),'scuro',6,False) for s in(-1,1)]; P.add(tubo([(-.09,-.18,.46),(0,-.15,.48),(.09,-.18,.46)],[.012]*3,4,5),'scuro',ol=False)
    P.add(tornio([(.22,.34),(.24,.44),(.22,.44)],14,c=(0,0,.14),tappi=False),'oro'); [P.add(piastra([(-.06,0),(.06,0),(0,.20)],.05,.008,'xy'),'oro') or sposta(P,(x,.42,.30-.2*abs(x))) for x in(-.18,0,.18)]; return P,1500
def trono():
    """trono di scorta, con la corona dimenticata sul cuscino"""
    P=Pezzo('trono'); pietra(P,(0,.12,.1),(2.3,.24,1.5),'capelli'); pietra(P,(0,.32,.0),(1.8,.18,1.2),'pelo'); asse(P,(0,.78,.05),(1.10,.16,.92),'oro'); P.add(rumore(B((0,.92,.06),(.96,.16,.80),.07),.01,5),'stoffa')
    [cil(P,(s*.50,.40,z),(s*.50,.74,z),.07,'oro') for s in(-1,1) for z in(-.32,.42)]; P.add(piastra([(-.56,.8),(.56,.8),(.60,2.3),(.34,2.62),(0,2.95),(-.34,2.62),(-.60,2.3)],.16,.03,'xy'),'oro'); sposta(P,(0,0,-.36)); P.add(piastra([(-.42,1.05),(.42,1.05),(.44,2.2),(0,2.62),(-.44,2.2)],.08,.02,'xy',bomb=.03),'stoffa'); sposta(P,(0,0,-.26))
    for s in(-1,1): asse(P,(s*.56,1.28,.06),(.15,.12,.86),'oro'); cil(P,(s*.56,.84,.42),(s*.56,1.26,.42),.05,'oro'); pal(P,(s*.56,1.32,.48),.11,'oro',10); pal(P,(s*.58,2.42,-.36),.11,'oro',10)
    pal(P,(0,2.70,-.24),(.10,.12,.06),'gemma',8,False); P.add(tornio([(.17,1.0),(.19,1.10),(.17,1.10)],14,c=(.12,0,.20),tappi=False),'pelle'); [P.add(muovi(piastra([(-.05,0),(.05,0),(0,.13)],.03,.005,'xy'),euler(0,TAU*i/6,0),(.12+math.sin(TAU*i/6)*.18,1.09,.20+math.cos(TAU*i/6)*.18)),'pelle') for i in range(6)]; return P,2400
def colonnona():
    """colonna di marmo con foglie d'oro e il busto del re"""
    P=Pezzo('colonnona'); P.add(B((0,.10,0),(1.1,.20,.95),.03),'oro'); P.add(tornio([(.44,.20),(.40,.34),(.34,.42),(.32,1.35),(.38,1.44),(.46,1.52)],18),'bianco'); [P.add(tubo([(math.sin(a)*.335,.46,math.cos(a)*.335),(math.sin(a)*.325,1.32,math.cos(a)*.325)],[.022,.022],5,2),'lana',ol=False) for a in np.linspace(-1.3,1.3,7)]; P.add(B((0,1.60,0),(1.0,.14,.86),.03),'oro')
    P.add(tornio([(.15,1.67),(.36,1.86),(.34,2.02),(.13,2.12),(.12,2.24)],16,sz=.72),'bianco'); P.add(sfera((0,2.42,.02),(.20,.25,.21),14,10),'bianco'); P.add(sfera((0,2.26,.12),(.15,.17,.13),10,7),'lana'); pal(P,(0,2.42,.24),(.04,.06,.05),'bianco',6); [pal(P,(s*.075,2.47,.205),(.03,.018,.015),'capelli',5,False) for s in(-1,1)]
    P.add(tornio([(.20,2.56),(.22,2.68),(.20,2.68)],14,tappi=False),'oro'); [P.add(muovi(piastra([(-.055,0),(.055,0),(0,.14)],.03,.005,'xy'),euler(0,TAU*i/7,0),(math.sin(TAU*i/7)*.21,2.66,math.cos(TAU*i/7)*.21)),'oro') for i in range(7)]; return P,2000
def vetrata():
    """vetrata a colori con la torre"""
    P=Pezzo('vetrata'); w=1.1; q=[(-w,0),(w,0),(w,2.2)]+[(math.cos(t)*w,2.2+math.sin(t)*1.15) for t in np.linspace(.12,PI-.12,13)]+[(-w,2.2)]; P.add(piastra([(a*1.14,b*1.05-.08) for a,b in q],.16,.02,'xy'),'pelo'); sposta(P,(0,0,.06)); P.add(piastra(q,.04,.004,'xy'),'iride',ol=False); sposta(P,(0,0,.24))
    def vet(pts,s): P.add(piastra(pts,.03,.004,'xy'),s,ol=False); sposta(P,(0,0,.33 if s in('cuoio','gemma') else .28))
    vet([(-w*.95,.08),(w*.95,.08),(w*.95,.62),(-w*.95,.50)],'stoffa2'); vet([(-.34,.45),(.34,.45),(.26,2.1),(-.26,2.1)],'lana'); vet([(-.42,2.1),(.42,2.1),(.42,2.34),(-.42,2.34)],'lana'); vet([(-.42,2.36),(.42,2.36),(0,2.95)],'stoffa'); vet([(-.10,.45),(.10,.45),(.10,.80),(0,.92),(-.10,.80)],'cuoio')
    P.add(tornio([(.22,.0),(.01,.01)],16,asse='z',c=(.68,2.15,.295),tappi=False),'gemma',ol=False); [vet([(x-.05,y),(x+.05,y),(x+.05,y+.18),(x-.05,y+.18)],'gemma') for x,y in((0,1.2),(0,1.65))]; [vet([(x-.09,y),(x,y-.13),(x+.09,y),(x,y+.13)],s) for x,y,s in((-.72,1.2,'stoffa'),(-.70,1.9,'gemma'),(.72,1.1,'bocca'),(-.55,2.55,'bocca'))]
    for x in(-.52,.52): cil(P,(x,.04,.36),(x,3.05,.36),.034,'acciaio2',4,ol=False)
    for y in(.62,1.4,2.2): cil(P,(-w,y,.36),(w,y,.36),.034,'acciaio2',4,ol=False)
    return P,1500
def tesoro():
    """montagna di monete col forziere aperto e un piede che spunta"""
    P=Pezzo('tesoro'); W,F=rumore(sfera((0,0,-.05),(1.35,.72,.75),20,10),.06,3); P.add((W,F),'oro')
    for i in range(46): a=i*2.39996; u=math.sqrt(i/46); x,z=math.cos(a)*u*1.38,-.05+abs(math.sin(a))*u*.78; y=.72*math.sqrt(max(0,1-u*u))+.03; P.add(muovi(tornio([(.10,0),(.10,.025),(.01,.028)],10),euler(R_.uniform(-.5,.9),0,R_.uniform(-.6,.6)),(x,y,z)),'pelle' if i%3 else 'oro',ol=i%2==0)
    asse(P,(-.10,.86,-.12),(1.0,.46,.56),'cuoio2'); [asse(P,(-.10+s*.40,.86,-.12),(.10,.49,.60),'oro') for s in(-1,1)]; P.add(muovi(B((0,.20,0),(1.02,.42,.12),.03),euler(-.35,0,0),(-.10,1.08,-.42)),'cuoio2'); P.add(rumore(sfera((-.10,1.08,-.10),(.42,.14,.22),12,6),.03,8),'pelle')
    for x,y,z,s in((-.35,1.22,.0,'stoffa'),(.12,1.20,.02,'iride'),(.75,.48,.42,'stoffa2'),(-.85,.42,.46,'bocca'),(.25,.62,.62,'stoffa')): P.add(muovi(gemma_((0,0,0),(.10,.12,.08)),euler(.4,.3,.2),(x,y,z)),s)
    P.add(tubo([(.95,.20,.55),(1.12,.46,.62)],[.085,.075],8,4),'pelo'); P.add(muovi(sfera((0,0,0),(.08,.19,.09),9,7),euler(-.4,0,-.2),(1.15,.62,.68)),'cuoio'); return P,3400
def banchetto():
    """tavola imbandita, un posto l'ha già mangiato qualcuno"""
    P=Pezzo('banchetto'); asse(P,(0,.92,0),(2.7,.12,.92),'cuoio2'); [cil(P,(x,0,z),(x*.96,.88,z*.9),.075,'cuoio') for x in(-1.15,1.15) for z in(-.34,.34)]; P.add(B((0,.995,0),(1.9,.02,.96),.004),'stoffa'); P.add(B((0,.80,.485),(1.9,.38,.02),.004),'stoffa'); [P.add(B((0,y,.50),(1.92,.035,.012),.002),'oro',ol=False) for y in(.66,)]
    P.add(tornio([(.30,1.01),(.36,1.05),(.34,1.06),(.01,1.03)],18,c=(0,0,.02)),'oro'); P.add(rumore(sfera((0,1.20,.02),(.27,.19,.21),14,9),.01,5),'pelle'); [P.add(tubo([(s*.16,1.16,.14),(s*.32,1.24,.26),(s*.38,1.32,.30)],[.085,.045,.03],8,6),'pelle') or pal(P,(s*.39,1.34,.31),.04,'lana',6) for s in(-1,1)]
    for x,s in((-.75,'stoffa2'),(.72,'bocca')): P.add(tornio([(.10,1.01),(.03,1.05),(.03,1.13),(.24,1.20),(.25,1.23),(.01,1.18)],16,c=(x,0,-.12)),'oro'); [pal(P,(x+math.cos(i*2.4)*.13*(i%5>0),1.28+.10*(i%5==0),-.12+math.sin(i*2.4)*.11*(i%5>0)),.075,(s,'stoffa','pelle')[i%3],8) for i in range(8)]
    for x,z in((-.45,.26),(.48,.28),(1.12,.05)): P.add(tornio([(.07,1.0),(.02,1.03),(.02,1.12),(.075,1.18),(.07,1.30),(.06,1.30)],10,c=(x,0,z)),'oro')
    P.add(tornio([(.17,1.0),(.19,1.02),(.01,1.015)],14,c=(-1.12,0,.20)),'bianco'); osso(P,(-1.20,1.05,.18),(-1.02,1.06,.24),.022); candela(P,(-1.05,.99,-.25),.30,.05); fiamma(P,(-1.05,1.32,-.25)); candela(P,(1.10,.99,-.28),.24,.05); fiamma(P,(1.10,1.26,-.28)); return P,3200
def drappo():
    """tendone di velluto con le nappe"""
    P=Pezzo('drappo'); cil(P,(-1.5,3.6,.16),(1.5,3.6,.16),.06,'oro',9); [pal(P,(s*1.55,3.6,.16),.12,'oro',10) for s in(-1,1)]
    for s in(-1,1):
        C=[]
        for j in range(12):
            t=j/11; y=3.6-t*3.5; st=1-.55*math.exp(-((t-.62)/.16)**2); row=[]
            for i in range(17): u=i/16; x=s*(1.42-u*1.15*st); row.append((x,y,.16+.075*math.sin(u*TAU*3.2)*(.5+.5*st)+(.03 if j else 0)))
            C.append(row)
        W,F=griglia(np.array(C)); d=np.array((0,0,-.05)); P.add((np.vstack([W,W+d]),list(F)+[tuple(i+len(W) for i in reversed(q)) for q in F]),'stoffa'); P.add(toro((s*1.18,1.43,.17),.30,.05,'y',16,5,sz=.45),'oro'); P.add(tornio([(.05,1.38),(.09,1.20),(.10,.98)],8,c=(s*.94,0,.30)),'oro')
    P.add(rumore(B((0,3.42,.24),(2.7,.42,.10),.04),.03,5),'stoffa'); [P.add(tornio([(.03,3.24),(.06,3.12),(.05,3.02)],7,c=(-1.2+i*.4,0,.28)),'oro') for i in range(7)]; return P,2600
def lampadarione():
    """lampadario d'oro coi cristalli: si appende dall'origine"""
    P=Pezzo('lampadarione'); catena(P,(0,0,0),(0,-.9,0),8,.055); P.add(tornio([(.04,-.9),(.12,-1.05),(.07,-1.25),(.16,-1.45),(.05,-1.65),(.09,-1.78),(.01,-1.90)],12),'oro')
    for r,y,n in((.95,-1.55,8),(.52,-1.15,5)):
        P.add(toro((0,y,0),r,.030,'y',28,5,sz=.75),'oro')
        for i in range(n): a=TAU*i/n+.2; x,z=math.sin(a)*r,math.cos(a)*r*.75; P.add(tornio([(.02,0),(.07,.04),(.02,.05)],8,c=(x,y,z)),'oro',ol=False); cil(P,(x,y+.04,z),(x,y+.24,z),.030,'lana',6); fiamma(P,(x,y+.25,z),1.1); P.add(tornio([(.0,-.05),(.04,-.12),(.004,-.24)],5,c=(x,y,z)),'iride',ol=False)
    return P,2200
def n_moneta():
    P=Pezzo('n_moneta'); P.add(tornio([(.26,0),(.27,.03),(.27,.07),(.24,.09),(.21,.07),(.01,.07)],18,asse='z'),'oro'); stella_(P,(0,0,.085),.13,'pelle',.03,False); return P,260
def n_corona():
    P=Pezzo('n_corona'); P.add(piastra([(-.26,-.18),(.26,-.18),(.32,.18),(.14,.0),(0,.26),(-.14,.0),(-.32,.18)],.12,.015,'xy'),'oro'); sposta(P,(0,0,.08)); [pal(P,(x,y,.08),.045,'stoffa',7) for x,y in((-.32,.21),(0,.29),(.32,.21))]; [pal(P,(x,-.11,.15),(.035,.035,.02),'iride',6,False) for x in(-.13,0,.13)]; return P,260
def n_gemma():
    P=Pezzo('n_gemma'); P.add(muovi(tornio([(.27,0),(.25,.08),(.13,.18),(.01,.18)],6,asse='z')),'stoffa'); return P,60
def n_scettro():
    """scettro lungo 1 lungo x"""
    P=Pezzo('n_scettro'); cil(P,(-.44,0,.09),(.26,0,.09),.045,'oro',8); [P.add(toro((x,0,.09),.06,.022,'x',12,4),'pelle') for x in(-.30,-.05,.20)]; pal(P,(-.46,0,.09),.075,'oro',8); pal(P,(.36,0,.09),.125,'gemma',10,False); [P.add(tubo([(.26,0,.09),(.36,s*.15,.09),(.47,s*.03,.09)],[.026]*3,5,7),'oro') for s in(-1,1)]; return P,380
Z_TRONO=dict(fregio=fregio_h,trono=trono,colonnona=colonnona,vetrata=vetrata,tesoro=tesoro,banchetto=banchetto,drappo=drappo,lampadarione=lampadarione,n_moneta=n_moneta,n_corona=n_corona,n_gemma=n_gemma,n_scettro=n_scettro)
PAL_Z_TRONO=dict(pelo=0x9a869a,capelli=0x705c74,cuoio=0x4a2620,cuoio2=0x84482c,oro=0xe8b040,pelle=0xf6cc60,stoffa=0xb02038,stoffa2=0x3e8a54,iride=0x4a6ad8,bocca=0xa84ac0,bianco=0xf2eadc,lana=0xe4d6bc,acciaio2=0x2e2834,osso=0xf0e6cc,gemma=0xffd868,scuro=0x1c1220)
# ============================================================ VETTA
def fregio_i():
    """gargolla accovacciata sulla lesena"""
    P=Pezzo('fregio'); pietra(P,(0,-.44,.18),(.80,.14,.50),'capelli'); P.add(rumore(sfera((0,-.10,.18),(.26,.30,.24),12,9),.02,5),'pelo'); P.add(rumore(sfera((0,.24,.34),(.20,.18,.20),12,9),.012,6),'pelo'); P.add(sfera((0,.17,.50),(.12,.09,.10),9,6),'pelo'); [pal(P,(s*.085,.29,.50),(.035,.028,.02),'gemma',6,False) for s in(-1,1)]
    for s in(-1,1): P.add(tubo([(s*.12,.38,.30),(s*.22,.54,.26),(s*.20,.68,.30)],[.05,.035,.005],6,7),'capelli'); P.add(piastra([(s*.10,-.05),(s*.50,.62),(s*.62,.30),(s*.80,.34),(s*.70,.04),(s*.78,-.10),(s*.40,-.12)],.05,.01,'xy'),'capelli'); sposta(P,(0,0,.10)); P.add(tubo([(s*.18,-.05,.34),(s*.22,-.24,.46),(s*.16,-.36,.48)],[.08,.065,.075],7,7),'pelo')
    return P,1100
def merli():
    """pezzo di merlatura crollata con la bandiera stracciata"""
    P=Pezzo('merli')
    for k in range(3):
        n=6-(k==2); 
        for i in range(n): pietra(P,((i-(n-1)/2)*.48+(.12 if k%2 else 0),.20+k*.38,.24),(.46,.36,.50),slp(),.025)
    for x in(-1.05,-.05): [pietra(P,(x+dx,1.36+dy,.24),(.36,.36,.46),slp(),.025) for dx,dy in((-.19,0),(.19,0),(0,.36))]
    [P.add(muovi(rumore(scatola((0,0,0),(.42,.34,.40),.03,2),.02,4,i),euler(.3*i,.6*i,.4*i),(1.15+.25*(i%2),.18+.02*i,.40+.22*(i%3))),slp()) for i in range(4)]
    cil(P,(.86,1.0,.24),(1.0,3.0,.20),.04,'cuoio2'); P.add(piastra([(0,0),(0,-.85),(.45,-.92),(.62,-.74),(.80,-.95),(.98,-.70),(1.15,-.86),(1.22,-.40),(1.05,-.30),(1.25,-.08)],.05,.008,'xy'),'stoffa'); sposta(P,(1.0,2.95,.20)); return P,1900
def guglia():
    """guglia con la croce di ferro e la neve"""
    P=Pezzo('guglia'); pietra(P,(0,.20,0),(1.05,.40,.95),'capelli'); [pietra(P,(0,.62+k*.42,0),(.84-k*.05,.40,.76-k*.05),slp(),.025) for k in range(4)]; P.add(rumore(tornio([(.62,2.18),(.56,2.28),(.30,2.95),(.05,3.55)],4),.015,4),'capelli'); P.add(tornio([(.60,2.22),(.42,2.68),(.40,2.66),(.57,2.2)],4),'bianco'); cil(P,(0,3.5,0),(0,4.0,0),.03,'acciaio2'); cil(P,(-.16,3.80,0),(.16,3.80,0),.03,'acciaio2'); P.add(rumore(sfera((0,.42,0),(.66,.09,.60),14,5),.03,5),'bianco')
    P.add(piastra([(-.13,1.0),(.13,1.0),(.13,1.45),(0,1.64),(-.13,1.45)],.06,.006,'xy'),'gemma',ol=False); sposta(P,(0,0,.38)); return P,1100
def campana():
    """campana grande sul suo telaio, con la corda"""
    P=Pezzo('campana'); [cil(P,(s*1.15,0,z),(s*.92,2.5,0),.075,'cuoio') for s in(-1,1) for z in(-.35,.35)]; asse(P,(0,2.55,0),(2.3,.22,.24),'cuoio2'); P.add(tornio([(.08,2.36),(.26,2.28),(.36,2.05),(.42,1.65),(.56,1.28),(.68,1.12),(.62,1.10),(.50,1.24),(.30,1.9),(.01,2.1)],24),'oro'); [P.add(toro((0,y,0),r,.026,'y',26,5),'pelle') for y,r in((1.95,.385),(1.45,.49),(1.20,.62))]; pal(P,(0,1.10,0),.14,'acciaio2',10); cil(P,(0,1.2,0),(0,2.0,0),.03,'acciaio2',5); P.add(tubo([(.95,2.45,.12),(1.05,1.5,.30),(1.0,.35,.34)],[.022]*3,6,8),'lana'); pal(P,(1.0,.30,.34),.07,'lana',7); return P,1700
def nido():
    """nido gigante con le uova, una si sta schiudendo"""
    P=Pezzo('nido'); P.add(tornio([(.62,.0),(.95,.18),(1.02,.45),(.80,.42),(.55,.22),(.01,.20)],20,sz=.75),'cuoio')
    for i in range(38): a=i*2.4; r=.92+.12*(i%3-1); y=.12+.40*((i*.618)%1); d=a+PI/2+.35*(i%2*2-1); L=.36; c=np.array((math.cos(a)*r,y,math.sin(a)*r*.75)); v=np.array((math.cos(d)*L,.08*(i%3-1),math.sin(d)*L*.75)); P.add(tubo([tuple(c-v),tuple(c+v)],[.030,.018],5,2),'cuoio2' if i%3 else 'stoffa3',ol=i%2==0)
    [P.add(muovi(sfera((0,0,0),(.24,.32,.24),12,10),euler(0,0,a),(x,.52,z)),s) for x,z,a,s in((-.36,.06,.2,'bianco'),(.38,-.04,-.25,'iride'))]; P.add(tornio([(.02,.26),(.20,.36),(.24,.52),(.22,.58),(.18,.55)],12,c=(.02,0,.24)),'lana'); pal(P,(.02,.70,.24),(.17,.18,.16),'stoffa3',12); P.add(muovi(tornio([(.05,0),(.004,.13)],6),euler(PI/2,0,0),(.02,.68,.39)),'pelle'); [pal(P,(.02+s*.065,.75,.375),.025,'scuro',6,False) for s in(-1,1)]; P.add(muovi(tornio([(.17,0),(.13,.10),(.01,.16)],10),euler(.1,0,.2),(.04,.83,.22)),'lana'); return P,2400
def parafulmine():
    """parafulmine con le bobine e le scariche"""
    P=Pezzo('parafulmine'); pietra(P,(0,.18,0),(1.2,.36,1.0),'capelli'); P.add(tornio([(.34,.36),(.30,.50),(.12,.62),(.10,2.6)],14),'acciaio2'); [P.add(toro((0,.78+i*.16,0),.22-.008*i,.050,'y',18,5),'pelle') for i in range(8)]; pal(P,(0,2.72,0),.24,'oro',14); cil(P,(0,2.9,0),(0,3.6,0),.035,'acciaio',6,.01)
    for a,k in((.5,1),(2.3,.8),(-.6,.9),(3.6,1.0)):
        p=np.array((math.cos(a)*.22,2.72+math.sin(a)*.22,.08)); pts=[tuple(p)]; 
        for j in range(4): p=p+np.array((math.cos(a+(.7 if j%2 else -.7))*.20*k,math.sin(a+(.7 if j%2 else -.7))*.20*k,.02)); pts.append(tuple(p))
        [cil(P,pts[j],pts[j+1],.030-.005*j,'gemma',5,ol=False) for j in range(4)]
    return P,1500
def nuvola_():
    """banco di nuvole basse con un faccino"""
    P=Pezzo('nuvola'); [P.add(sfera((x,y,z),(r,r*.78,r*.62),14,9),'bianco') for x,y,z,r in((-.95,.32,0,.42),(-.45,.55,.02,.55),(.18,.62,.0,.62),(.78,.42,.04,.48),(1.20,.24,0,.32),(.10,.26,.22,.52))]; [pal(P,(.10+s*.15,.50,.60),(.030,.045,.02),'scuro',6,False) for s in(-1,1)]; P.add(tubo([(.0,.36,.62),(.10,.32,.635),(.20,.36,.62)],[.014]*3,4,5),'scuro',ol=False); [pal(P,(.10+s*.27,.40,.555),(.055,.03,.02),'bocca',6,False) for s in(-1,1)]; return P,1100
def cannocchiale():
    """binocolo da belvedere a gettoni"""
    P=Pezzo('binocolo'); P.add(tornio([(.34,0),(.34,.08),(.11,.16),(.09,1.1),(.15,1.2)],14),'acciaio2'); P.add(B((0,1.46,0),(.52,.42,.40),.08),'acciaio'); [P.add(tornio([(.10,-.30),(.12,-.25),(.12,.20),(.16,.26),(.16,.36),(.13,.36)],14,asse='z',c=(s*.17,1.52,.10)),'oro') for s in(-1,1)]; [P.add(tornio([(.13,.44),(.01,.45)],12,asse='z',c=(s*.17,1.52,.0),tappi=False),'iride',ol=False) for s in(-1,1)]; P.add(B((.0,1.30,.21),(.12,.025,.02)),'scuro',ol=False); pietra(P,(0,.05,.4),(1.0,.10,1.0),'pelo'); return P,900
def nuvoletta():
    """nuvola appesa col temporale dentro: origine in alto"""
    P=Pezzo('nuvoletta'); [P.add(sfera((x,y-.8,z),(r,r*.75,r*.6),13,8),'acciaio') for x,y,z,r in((-.55,0,0,.36),(-.12,.16,0,.46),(.36,.08,0,.42),(.72,-.05,0,.28),(.05,-.12,.12,.42))]; P.add(piastra([(.02,-1.1),(.24,-1.1),(.12,-1.45),(.28,-1.45),(-.08,-2.05),(.04,-1.62),(-.12,-1.62)],.07,.01,'xy'),'gemma'); sposta(P,(0,0,.12)); return P,700
def n_nuvola():
    P=Pezzo('n_nuvola'); [P.add(sfera((x,y,.12),(r,r*.85,r*.6),10,7),'bianco') for x,y,r in((-.15,-.04,.14),(.0,.05,.18),(.16,-.02,.14))]; return P,260
def n_fulmine():
    """saetta lunga 1 lungo x"""
    P=Pezzo('n_fulmine'); P.add(piastra([(-.52,.04),(-.06,.17),(-.10,.03),(.52,-.05),(.04,-.17),(.08,-.03)],.10,.012,'xy'),'gemma'); sposta(P,(0,0,.08)); return P,60
def n_sasso():
    P=Pezzo('n_sasso'); P.add(rumore(scatola((0,0,.12),(.44,.40,.26),.05,2),.018,4,3),'pelo'); P.add(rumore(sfera((0,.17,.13),(.22,.06,.14),9,5),.02,5),'bianco',ol=False); return P,200
def n_piuma():
    """piuma lunga 1 lungo x"""
    P=Pezzo('n_piuma'); P.add(tubo([(-.55,0,.08),(.40,.03,.08)],[.018,.010],5,4),'lana'); P.add(muovi(sfera((0,0,0),(.42,.12,.035),12,6),euler(0,0,.03),(.08,.01,.08)),'iride'); P.add(muovi(sfera((0,0,0),(.13,.075,.04),8,5),euler(0,0,.03),(.40,.02,.08)),'stoffa',ol=False); P.add(B((.02,.015,.118),(.80,.014,.008),.002),'bianco',ol=False); return P,220
Z_VETTA=dict(fregio=fregio_i,merli=merli,guglia=guglia,campana=campana,nido=nido,parafulmine=parafulmine,nuvola=nuvola_,binocolo=cannocchiale,nuvoletta=nuvoletta,n_nuvola=n_nuvola,n_fulmine=n_fulmine,n_sasso=n_sasso,n_piuma=n_piuma)
PAL_Z_VETTA=dict(pelo=0x9aa0b4,capelli=0x6c7288,cuoio=0x54402e,cuoio2=0x8e6c46,oro=0xd8a848,pelle=0xe88a3a,stoffa=0xb83a48,stoffa3=0xf2c04a,iride=0x5a8ade,bocca=0xf0a0b0,bianco=0xf4f7ff,lana=0xe8dcc4,acciaio=0x8a94ac,acciaio2=0x444c60,gemma=0x9ae4ff,scuro=0x1a1c2c)
