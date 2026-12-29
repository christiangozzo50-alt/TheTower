"""Le altre dodici stanze private dietro all'armadio (le prime tre e gli attrezzi comuni sono in stanze.py)."""
from lib import *
from cantina import B,asse,pietra
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,I_,fiamma,spada,ascia
from zone_b import cristallo
from luoghi import r_,muro,arcodi,sagarco
from stanze import E,poli,travi,espositore,base_,baule,candela,libri,pareti
import luoghi2 as L2
Z=-5.0
S0=lambda c,d: scatola(c,d,0)
def ex(a,b,c): return {'espositore':lambda:espositore(a,b,c),'base':lambda:base_(a,c)}
def fianchi(P,fn,x=6.15,pr=4.2,q=.88):
    """fn(Q) disegna una parete larga pr nell'origine: la si mette ai due lati"""
    for s in(-1,1): G(P,fn,E(0,-s*PI/2*q,0),(s*x,0,Z+pr/2))
def assito(P,x0,x1,h,z,S=('cuoio','cuoio2'),w=.42,vert=True):
    n=int((x1-x0)/w)
    for i in range(n): x=x0+w*(i+.5); P.add(rumore(S0((x,h/2,z),(w*.94,h,.12)),.010,2.5,i),S[i%len(S)])
def tronchi(P,x0,x1,h,z,r=.21,S=('cuoio2','cuoio')):
    for i in range(int(h/(r*1.85))): y=r+i*r*1.85; P.add(rumore(tubo([(x0,y,z),((x0+x1)/2,y+.02,z),(x1,y,z)],[r]*3,8,7),.02,2,i),S[i%2])
def pelliccia(P,c,d,s='pelle',seme=1,R=None): P.add(muovi(rumore(rumore(scatola((0,0,0),d,min(d)*.45,3),.04,3,seme),.03,9,seme),R,c),s)
def botte(P,c,r=.34,h=.85,R=None,s='cuoio2'):
    def f(Q):
        Q.add(tornio([(r*.82,0),(r,h*.5),(r*.82,h)],14),s); [Q.add(tornio([(r*k,h*y),(r*k,h*(y+.08))],14,tappi=False),'acciaio2') for y,k in((.08,.90),(.30,1.0),(.62,1.0),(.84,.90))]
    G(P,f,R,c)
def scudo(P,c,r=.42,s='stoffa',R=None):
    def f(Q): Q.add(muovi(tornio([(r,0),(r,.05),(r*.4,.11),(.01,.15)],18),E(PI/2)),s); Q.add(muovi(toro((0,.05,0),r*.97,.04,'y',20,5),E(PI/2)),'acciaio2'); Q.add(muovi(tornio([(r*.28,.08),(r*.22,.17),(.01,.20)],10),E(PI/2)),'oro')
    G(P,f,R,c)
def oblo(P,c,r,s='cuoio',t=.13,croce=True,sp=.08):
    P.add(muovi(toro((0,0,0),r+t*.4,t,'z',32,7),None,c),s)
    if croce: [P.add(S0(np.array(c)+(0,0,.02),d),s) for d in((r*2,sp,sp),(sp,r*2,sp))]
def cuscino(P,c,d,s,seme=1): P.add(rumore(scatola(c,d,min(d)*.42,3),.02,5,seme),s)
def tavolo(P,w,h,d,s='cuoio2',s2='cuoio',c=(0,0,0)):
    c=np.array(c,float); asse(P,c+(0,h,0),(w,.10,d),s); [asse(P,c+(x*(w/2-.12),h/2,z*(d/2-.12)),(.12,h,.12),s2) for x in(-1,1) for z in(-1,1)]
def mensole(P,w,ys,s='cuoio2',s2='cuoio',d=.40,h=None):
    h=h or max(ys)+.6; [asse(P,(x*w/2,h/2,0),(.10,h,d),s2) for x in(-1,1)]; [asse(P,(0,y,0),(w,.08,d),s) for y in ys]; P.add(S0((0,h/2,-d/2),(w,h,.05)),s2,ol=False)
def ampolla(P,c,s,k=1.): P.add(tornio([(.07*k,0),(.085*k,.10*k),(.07*k,.19*k),(.025*k,.25*k),(.034*k,.31*k)],9,c=c),s,ol=False)
# ============================================================ BERSERKER: la sala lunga
def b_stanza():
    P=Pezzo('stanza'); tronchi(P,-6.4,6.4,4.6,Z); fianchi(P,lambda Q:tronchi(Q,-2.1,2.1,4.6,0))
    for x in(-2.35,2.35):
        P.add(rumore(tubo([(x,0,Z+.5),(x,2.4,Z+.5),(x,4.9,Z+.5)],[.24,.21,.22],10,8),.02,2),'cuoio'); [P.add(tubo([(x+math.sin(a*2.1+q)*.23,.5+a*.42,Z+.5+math.cos(a*2.1+q)*.23) for a in np.linspace(0,8.5,40)],[.045]*2,5,60),'oro' if q else 'cuoio2',ol=q==0) for q in(0,PI)]
    travi(P,-4.8,-1.2,4.75,(-4.6,-2.35,2.35,4.6)); P.add(B((0,4.55,Z+.5),(12.6,.32,.32),.03),'cuoio2')
    # il trono coi draghi e le pelli
    asse(P,(0,.22,Z+.95),(2.3,.44,1.5),'cuoio'); asse(P,(0,.72,Z+.80),(1.35,.56,.85),'cuoio2'); poli(P,[(-.72,0),(.72,0),(.72,1.7),(.35,2.25),(0,2.42),(-.35,2.25),(-.72,1.7)],.16,'cuoio2',(0,.6,Z+.40)); [P.add(tubo([(s*.76,.6,Z+.44),(s*.80,1.9,Z+.44),(s*.95,2.65,Z+.5),(s*1.28,2.82,Z+.62),(s*1.52,2.62,Z+.72)],[.13,.12,.13,.15,.05],8,14),'cuoio') for s in(-1,1)]; [pal(P,(s*1.28,2.92,Z+.74),.045,'gemma',6,False) for s in(-1,1)]; [asse(P,(s*.74,1.20,Z+.84),(.16,.14,.85),'cuoio') for s in(-1,1)]
    pelliccia(P,(0,1.10,Z+.95),(1.15,.22,.85)); pelliccia(P,(0,1.85,Z+.55),(.95,1.3,.16),'pelle',4); pelliccia(P,(0,.48,Z+1.45),(1.5,.10,.9),'pelo',7)
    # testa d'orso, asce incrociate e scudi
    for s in(-1,1): G(P,lambda Q:ascia(Q,1.75),E(0,0,s*.80),(s*.72,3.05,Z+.34),1.0)
    P.add(rumore(sfera((0,3.62,Z+.62),(.44,.40,.40),13,9),.04,4),'cuoio'); P.add(rumore(sfera((0,3.48,Z+.98),(.22,.19,.28),10,7),.02,5),'pelle'); pal(P,(0,3.56,Z+1.24),(.08,.06,.05),'scuro',7,False)
    for s in(-1,1): pal(P,(s*.17,3.74,Z+.95),.042,'gemma',6,False); pal(P,(s*.32,3.98,Z+.60),(.13,.14,.08),'cuoio',8); P.add(tornio([(.03,0),(.004,-.13)],5,c=(s*.09,3.38,Z+1.18)),'osso')
    [scudo(P,(s*x,y,Z+.32),.44,c) for s in(-1,1) for x,y,c in((3.4,2.9,'stoffa'),(4.5,2.6,'oro'))]; return P,11000
def b_tavola():
    """tavola del banchetto: botti, corni, cosciotto"""
    P=Pezzo('tavola'); tavolo(P,2.0,.88,.95); P.add(tornio([(.34,0),(.38,.05),(.01,.05)],16,c=(-.1,.94,.05)),'acciaio2'); P.add(rumore(sfera((-.1,1.13,.05),(.32,.17,.20),12,8),.02,5),'bocca'); osso(P,(.18,1.13,.05),(.48,1.18,.08),.035)
    for x,z in((-.72,.22),(.62,.28)): P.add(tubo([(x-.16,1.02,z),(x,.99,z),(x+.17,1.08,z),(x+.24,1.26,z)],[.012,.04,.07,.09],8,12),'osso'); P.add(toro((x+.24,1.25,z),.09,.018,'y',12,4),'oro')
    candela(P,(-.70,.94,-.25),.24,1.2); candela(P,(.55,.94,-.28),.32,1.2); botte(P,(-1.45,0,-.25)); botte(P,(-1.30,.36,.62),.30,.75,E(PI/2)); G(P,lambda Q:ascia(Q,1.2),E(.25,0,.2),(1.18,.05,.25)); return P,2600
def b_giaciglio():
    P=Pezzo('giaciglio'); [asse(P,(x,.30,0),(.16,.42,2.3),'cuoio') for x in(-.9,.9)]; asse(P,(0,.30,0),(1.7,.20,2.2),'cuoio2'); pelliccia(P,(0,.55,.05),(1.75,.34,2.1),'pelle',2); pelliccia(P,(.1,.72,.45),(1.6,.24,1.2),'pelo',5); cuscino(P,(-.1,.80,-.75),(1.0,.26,.50),'stoffa'); [P.add(tubo([(s*.9,.4,-1.2),(s*.92,1.5,-1.25),(s*.70,1.95,-1.2),(s*.48,1.80,-1.1)],[.11,.10,.12,.04],8,12),'cuoio') for s in(-1,1)]; baule(P,(1.6,0,.4),-.4,k=.85); return P,1900
BER=dict(stanza=b_stanza,tavola=b_tavola,giaciglio=b_giaciglio,**ex('cuoio','cuoio2','acciaio2'))
PAL_BER=dict(cuoio=0x4a2f20,cuoio2=0x7a5034,pelle=0x8a6444,pelo=0xc8c0b4,stoffa=0xa83026,bocca=0x9a4a30,gemma=0xff8a3a,oro=0xd09a40,osso=0xe4d8bc,acciaio2=0x5a5e6a)
# ============================================================ LANCIERE: la tenda da campo
def l_stanza():
    P=Pezzo('stanza')
    def telo(Q,x0,x1,n,buco=None):
        for i in range(n):
            w=(x1-x0)/n; x=x0+w*(i+.5)
            if buco and abs(x)<buco: continue
            Q.add(tubo([(x,0,0),(x,2.2,.05),(x,3.9,0)],[w*.56]*3,8,6,flat=.34,su=(0,0,1)),'lana' if i%2 else 'stoffa')
    G(P,lambda Q:telo(Q,-6.3,6.3,21,1.45),None,(0,0,Z)); fianchi(P,lambda Q:telo(Q,-2.1,2.1,7))
    for i in range(21):      # il tetto a falde del padiglione
        x=-6.3+.6*(i+.5); P.add(tubo([(x,3.85,Z),(x*.80,4.55,Z+1.6),(x*.55,5.1,Z+3.4)],[.34,.30,.24],8,8,flat=.3,su=(0,1,0)),'lana' if i%2 else 'stoffa')
    for i in range(21): x=-6.3+.6*(i+.5); poli(P,[(-.29,0),(.29,0),(.26,-.34),(0,-.48),(-.26,-.34)],.04,'oro' if i%2 else 'stoffa',(x,3.92,Z+.36)) if abs(x)>1.3 else None
    # l'ingresso, coi lembi raccolti
    for s in(-1,1): cil(P,(s*1.42,0,Z+.25),(s*1.42,4.1,Z+.25),.08,'cuoio2',8); pal(P,(s*1.42,4.18,Z+.25),.12,'oro',9); [P.add(tubo([(s*(.95+i*.15),3.95,Z+.22),(s*(1.10+i*.11),2.8,Z+.26),(s*(1.40+i*.04),1.75,Z+.30),(s*(1.35+i*.10),.05,Z+.26)],[.10,.10,.06,.12],7,12),'stoffa' if i%2 else 'lana') for i in range(4)]; P.add(toro((s*1.45,1.75,Z+.30),.17,.04,'y',12,5),'oro')
    P.add(B((0,4.05,Z+.25),(3.2,.16,.16),.03),'cuoio2'); P.add(sfera((0,4.12,Z+.42),(.13,.24,.10),8,6),'oro'); [P.add(muovi(piastra([(0,-.12),(.0,.14),(.34,.34),(.64,.36),(.58,.12),(.40,-.02),(.22,-.16)],.06,.01,'xy'),None,(.06,4.10,Z+.40),(s,1,1)),'oro') for s in(-1,1)]
    return P,7500
def l_mappa():
    """tavolo di guerra: mappa, soldatini, elmo"""
    P=Pezzo('mappa'); tavolo(P,2.1,.90,1.1); P.add(rumore(S0((0,.965,0),(1.8,.02,.92)),.006,4),'osso'); [P.add(rumore(sfera((x,.98,z),(rx,.05,rz),9,4),.02,6),s,ol=False) for x,z,rx,rz,s in((-.5,-.2,.28,.18,'stoffa2'),(.3,.22,.34,.14,'stoffa2'),(.45,-.25,.16,.12,'cuoio2'))]; P.add(tubo([(-.8,.985,.25),(-.3,.985,.12),(.1,.985,-.05),(.8,.985,.0)],[.022]*4,5,14),'iride',ol=False)
    for i in range(7): x=-.55+i*.17; z=.30-.06*(i%2); P.add(tornio([(.05,0),(.045,.02),(.022,.06),(.03,.14),(.005,.20)],7,c=(x,.97,z)),'stoffa' if i<4 else 'bocca'); cil(P,(x+.03,.98,z),(x+.03,1.24,z),.007,'oro',4)
    P.add(tornio([(.18,0),(.19,.16),(.15,.30),(.01,.36)],13,c=(.78,.96,-.20)),'oro'); [P.add(S0((.78,1.33+.04*math.cos((i-4)*.3),-.20+(i-4)*.05),(.05,.15,.05)),'bocca') for i in range(9)]; [P.add(muovi(tornio([(.045,-.28),(.045,.28)],8),E(PI/2,q,0),(-.75+.1*k,.55,.1*k)),'osso') for k,q in enumerate((.2,.5,-.1))]; candela(P,(-.88,.96,-.36),.26,1.2); return P,2700
def l_branda():
    P=Pezzo('branda'); [asse(P,(x,.42,0),(.10,.10,2.2),'cuoio2') for x in(-.62,.62)]; [cil(P,(s*.62,.42,z),(-s*.62,0,z),.045,'cuoio',6) for s in(-1,1) for z in(-.9,.9)]; cuscino(P,(0,.50,0),(1.2,.14,2.1),'lana'); cuscino(P,(0,.60,.35),(1.26,.12,1.3),'stoffa',3); cuscino(P,(0,.66,-.80),(.85,.18,.36),'osso',4)
    # scutum appoggiato e anfore
    g=[[(math.sin(a)*.55,y,math.cos(a)*.55-.55) for a in np.linspace(-.72,.72,9)] for y in(0,.4,.8,1.25)]; W,F=griglia(np.array(g)); G(P,lambda Q:(Q.add((W,F),'stoffa'),Q.add((W+np.array((0,0,-.05)),[f[::-1] for f in F]),'cuoio'),scudo(Q,(0,.62,.0),.15,'oro'),[Q.add(muovi(piastra([(-.04,0),(.10,.20),(.02,.18),(.08,.42),(-.08,.16),(.0,.18)],.02,.003,'xy'),E(0,0,q),(.0,.62,.03)),'oro',ol=False) for q in(.5,PI+.5,-.5,PI-.5)]),E(-.18),(1.25,.05,-.1))
    for x,z,k in((1.15,.75,1.),(1.55,.55,.8)): P.add(tornio([(.05*k,0),(.20*k,.30*k),(.22*k,.52*k),(.08*k,.72*k),(.07*k,.84*k),(.11*k,.88*k)],12,c=(x,0,z)),'bocca'); [P.add(tubo([(x+s*.08*k,.82*k,z),(x+s*.20*k,.78*k,z),(x+s*.18*k,.58*k,z)],[.025*k]*3,5,7),'bocca') for s in(-1,1)]
    return P,2400
LAN=dict(stanza=l_stanza,mappa=l_mappa,branda=l_branda,insegna=L2.l_insegna,**ex('cuoio','cuoio2','oro'))
PAL_LAN=dict(lana=0xe2d2ae,stoffa=0x1f8a80,stoffa2=0x6a8a4a,cuoio=0x5a3a22,cuoio2=0x8a5c38,osso=0xe6d4a8,bocca=0xb85a38,iride=0x4a8ab0,gemma=0xffc05a,oro=0xd9a441)
# ============================================================ ARCIERE: la casa sull'albero
def a_stanza():
    P=Pezzo('stanza'); assito(P,-6.3,6.3,4.8,Z,('cuoio2','cuoio','cuoio2'),.50); fianchi(P,lambda Q:assito(Q,-2.1,2.1,4.8,0,('cuoio2','cuoio'),.50)); bg=lambda t,a:1+.13*math.sin(a*3+t*12)
    # rami vivi che fanno da pilastri e arco
    for s in(-1,1):
        P.add(tubo([(s*2.5,-.1,Z+.45),(s*2.25,1.4,Z+.40),(s*2.45,2.9,Z+.42),(s*1.7,4.2,Z+.45),(s*.2,4.75,Z+.5)],[.42,.26,.24,.20,.14],10,26,bugna=bg),'cuoio'); P.add(tubo([(s*2.45,2.8,Z+.42),(s*3.6,3.7,Z+.6),(s*5.2,4.1,Z+.9)],[.18,.13,.07],8,14,bugna=bg),'cuoio')
        for i,(x,y,r) in enumerate(((1.6,4.25,.52),(2.6,4.35,.58),(3.7,4.0,.55),(4.9,4.25,.62),(.6,4.75,.5))): P.add(rumore(sfera((s*x,y,Z+.75),(r,r*.52,r*.6),11,7),r*.15,3,i+3*s),'stoffa2' if i%2 else 'stoffa3')
        for k in range(4): x=s*(1.3+k*.75); P.add(tubo([(x,4.0,Z+.95),(x+.05,3.5-.1*(k%2),Z+1.0),(x-.03,3.1-.2*(k%3),Z+.97)],[.022,.02,.008],5,8),'stoffa2',ol=False)
    oblo(P,(0,2.55,Z+.20),1.22,'cuoio',.17,False); [P.add(tubo([(0,2.55,Z+.20),(math.sin(a)*.6,2.55+math.cos(a)*.6,Z+.22),(math.sin(a+.18)*1.2,2.55+math.cos(a+.18)*1.2,Z+.20)],[.035,.04,.05],6,8),'cuoio') for a in np.linspace(0,TAU,7)[:-1]]; asse(P,(0,1.22,Z+.42),(2.7,.12,.55),'cuoio')
    for x,s in((-.85,'bocca'),(-.55,'stoffa3'),(.75,'bocca')): P.add(tornio([(.10,0),(.14,.20),(.15,.22)],9,c=(x,1.28,Z+.45)),'pelle'); [P.add(sfera((x+math.sin(q)*.11,1.60+.05*math.cos(q*2),Z+.45+math.cos(q)*.09),(.085,.075,.07),6,4),s if q%2<1 else 'stoffa2') for q in(0,1.3,2.6,3.9,5.2)]
    for x,y in((-1.55,3.35),(1.6,3.15)): cil(P,(x,4.4,Z+1.0),(x,y+.36,Z+1.0),.015,'cuoio2',4); P.add(tornio([(.03,.38),(.16,.24),(.16,.20)],8,c=(x,y,Z+1.0)),'oro'); P.add(tornio([(.11,-.10),(.14,.20)],8,c=(x,y,Z+1.0)),'gemma',ol=False)
    return P,8500
def a_banco():
    """banco dell'arciere: arco in lavorazione, frecce, penne e un gufo"""
    P=Pezzo('banco'); tavolo(P,1.9,.90,.80); P.add(tubo([(-.85,1.02,.15),(-.45,1.10,.02),(0,1.04,.08),(.45,1.10,.02),(.85,1.02,.15)],[.018,.035,.045,.035,.018],7,20),'pelle'); P.add(tornio([(.14,0),(.16,.50),(.17,.52)],11,c=(-.75,.95,-.18)),'cuoio')
    for i in range(7): x=-.75+.08*math.cos(i*2.2); z=-.18+.08*math.sin(i*2.2); cil(P,(x,1.0,z),(x*1.02,1.75+.05*(i%3),z),.011,'lana',4); [P.add(muovi(piastra([(0,0),(.05,.03),(.05,.15),(0,.12)],.008,.001,'xy'),E(0,a+i,0),(x*1.02,1.60+.05*(i%3),z)),('bocca','stoffa3','lana')[i%3],ol=False) for a in(0,2.1,4.2)]
    [cil(P,(.1+i*.09,.965,.26),(.55+i*.06,.965,-.22),.012,'lana',4) for i in range(4)]; [P.add(muovi(piastra([(-.03,0),(.03,0),(0,.11)],.02,.004,'xy'),E(PI/2,0,q),(x,.98,.30)),'acciaio') for x,q in((-.25,.3),(-.12,-.4),(-.35,1.2))]
    cil(P,(.98,0,-.25),(.98,1.72,-.25),.05,'cuoio',7); cil(P,(.70,1.70,-.25),(1.26,1.70,-.25),.04,'cuoio2',7); P.add(rumore(sfera((.98,2.0,-.25),(.19,.27,.17),11,8),.012,6),'pelle'); P.add(sfera((.98,1.98,-.14),(.12,.19,.09),9,6),'lana',ol=False); P.add(sfera((.98,2.28,-.22),(.18,.15,.15),11,7),'pelle')
    for s in(-1,1): P.add(muovi(tornio([(.075,0),(.01,.02)],11),E(PI/2),(.98+s*.075,2.29,-.09)),'lana',ol=False); pal(P,(.98+s*.075,2.29,-.065),.032,'gemma',6,False); P.add(tornio([(.035,0),(.004,.12)],5,c=(.98+s*.12,2.38,-.22)),'pelle')
    P.add(tornio([(.025,0),(.004,-.07)],5,c=(.98,2.26,-.07)),'oro'); return P,2800
def a_nido():
    """letto-nido di rami intrecciati con coperte di foglie"""
    P=Pezzo('nido'); R=random.Random(4)
    for i in range(16): y=.22+.05*(i%6); r=1.10+.05*math.sin(i); P.add(tubo([(math.sin(a)*r*(1+.03*math.sin(a*5+i)),y+.05*math.sin(a*3+i),math.cos(a)*r*(1+.03*math.cos(a*4+i))) for a in np.linspace(0,TAU,17)[:-1]],[.055],6,chiuso=True,k=16),('cuoio','cuoio2','pelle')[i%3])
    cuscino(P,(0,.42,0),(1.75,.30,1.75),'lana'); cuscino(P,(.05,.56,.30),(1.6,.22,1.2),'stoffa2',3); cuscino(P,(-.1,.66,-.55),(.95,.26,.48),'stoffa3',4)
    for i in range(22): a=R.uniform(0,TAU); r=R.uniform(.95,1.2); P.add(muovi(sfera((0,0,0),(.14,.03,.08),6,4),E(R.uniform(-.6,.6),a,.3),(math.sin(a)*r,.52+R.uniform(0,.1),math.cos(a)*r)),'stoffa3' if i%2 else 'stoffa2',ol=False)
    return P,3200
ARC=dict(stanza=a_stanza,banco=a_banco,nido=a_nido,**ex('cuoio','cuoio2','oro'))
PAL_ARC=dict(cuoio=0x4a3424,cuoio2=0x84603c,pelle=0xa07a4c,stoffa2=0x4a8a42,stoffa3=0x8fb848,bocca=0xe07a8a,lana=0xe8dcba,gemma=0xffe07a,oro=0xd9b04a)
# ============================================================ MONACO: la cella nel tempio
def carta(P,x0,x1,y0,y1,z,nx,ny,s='lana',s2='cuoio'):
    """pannello di carta col telaio"""
    P.add(S0(((x0+x1)/2,(y0+y1)/2,z),(x1-x0,y1-y0,.04)),s,ol=False); [P.add(S0((lerp(x0,x1,i/nx),(y0+y1)/2,z+.04),(.05 if 0<i<nx else .11,y1-y0,.06)),s2) for i in range(nx+1)]; [P.add(S0(((x0+x1)/2,lerp(y0,y1,i/ny),z+.04),(x1-x0,.05 if 0<i<ny else .11,.06)),s2) for i in range(ny+1)]
def rotolo(P,c,w,h,s='lana',seg='enso'):
    c=np.array(c,float); P.add(S0(c+(0,-h/2,0),(w,h,.03)),s); P.add(S0(c+(0,-h/2,-.01),(w*1.14,h*.98,.02)),'stoffa'); [cil(P,c+(-w*.64,y,.02),c+(w*.64,y,.02),.04,'cuoio',7) for y in(0,-h)]
    if seg=='enso': P.add(muovi(toro((0,0,0),w*.30,w*.05,'z',24,5,arco=TAU*.9,da=.4),None,c+(0,-h*.42,.03)),'scuro',ol=False)
    else: [P.add(muovi(S0((0,0,0),d),E(0,0,q),c+(x*w,-h*y,.03)),'scuro',ol=False) for d,q,x,y in(((w*.62,w*.08,.02),.06,0,.24),((w*.08,h*.34,.02),.0,0,.38),((w*.50,w*.07,.02),-.05,0,.42),((w*.07,h*.18,.02),.5,-.16,.60),((w*.07,h*.18,.02),-.5,.16,.60))]
def m_stanza():
    P=Pezzo('stanza'); P.add(S0((0,2.4,Z),(12.8,4.8,.2)),'lana'); fianchi(P,lambda Q:[carta(Q,-2.1+i*1.4,-.7+i*1.4,.2,3.4,0,3,6) for i in range(3)]+[Q.add(S0((0,4.1,0),(4.2,1.3,.1)),'lana')]); [P.add(B((x,2.4,Z+.18),(.26,4.8,.26),.03),'stoffa') for x in(-5.6,-2.2,2.2,5.6)]; [P.add(B((0,y,Z+.18),(12.8,h,.24),.03),s) for y,h,s in((.12,.26,'cuoio'),(3.95,.24,'cuoio'),(4.62,.30,'stoffa'))]; travi(P,-4.8,-1.2,4.80,(-3.9,0,3.9))
    oblo(P,(0,2.30,Z+.20),1.32,'cuoio',.15,False); [cil(P,(x,2.30-h,Z+.16),(x,2.30+h,Z+.16),.028,'cuoio',5) for x,h in((-.75,1.05),(.75,1.05))]; asse(P,(0,.86,Z+.45),(2.9,.12,.62),'cuoio2'); [asse(P,(s*1.2,.42,Z+.45),(.14,.84,.5),'cuoio') for s in(-1,1)]
    # bonsai e campana sulla mensola
    P.add(tornio([(.20,0),(.26,.12),(.24,.14)],10,c=(-.85,.93,Z+.48),sx=1.3),'iride'); P.add(tubo([(-.85,1.05,Z+.48),(-.70,1.22,Z+.48),(-.92,1.40,Z+.48),(-.75,1.55,Z+.48)],[.06,.05,.04,.02],7,12),'cuoio2'); [P.add(rumore(sfera((x,y,Z+.48),(r,r*.42,r*.8),10,6),.02,6),'stoffa2') for x,y,r in((-1.10,1.42,.20),(-.60,1.48,.18),(-.80,1.64,.22))]
    P.add(tornio([(.16,0),(.18,.04),(.14,.20),(.10,.28),(.02,.31)],13,c=(.90,.93,Z+.48)),'oro')
    for x,q in((-3.9,'enso'),(3.9,'segno')): rotolo(P,(x,3.55,Z+.20),1.05,2.35,seg=q)
    for x in(-2.75,2.75): cil(P,(x,3.9,Z+.9),(x,3.55,Z+.9),.015,'scuro',4); P.add(tornio([(.10,2.85),(.22,2.98),(.24,3.2),(.22,3.42),(.10,3.55)],12,c=(x,0,Z+.9)),'gemma',ol=False); [P.add(tornio([(.11,y),(.11,y+.05)],10,c=(x,0,Z+.9)),'cuoio') for y in(2.81,3.53)]
    return P,6500
def m_te():
    """tavolino del tè, cuscini e stuoia arrotolata"""
    P=Pezzo('te'); asse(P,(0,.42,0),(1.6,.09,.95),'cuoio'); [asse(P,(x,.2,z),(.12,.4,.12),'cuoio') for x in(-.65,.65) for z in(-.34,.34)]; P.add(tornio([(.10,0),(.17,.08),(.16,.20),(.06,.26),(.03,.31)],12,c=(-.12,.47,0)),'iride'); P.add(tubo([(.03,.58,0),(.12,.62,0),(.16,.70,0)],[.035,.025,.018],6,6),'iride'); P.add(muovi(toro((0,0,0),.12,.016,'z',14,4,arco=PI,da=-PI/2),None,(-.12,.72,0)),'cuoio2'); [P.add(tornio([(.045,0),(.07,.09),(.065,.09)],9,c=(x,.47,z)),'iride') for x,z in((.38,.22),(-.48,.24))]
    [cuscino(P,(x,.10,z),(.75,.18,.70),s,i) for i,(x,z,s) in enumerate(((-.2,1.05,'stoffa'),(1.25,.05,'bocca')))]; P.add(muovi(tornio([(.16,-.85),(.16,.85)],12),E(PI/2,.3,0),(-1.35,.17,-.1)),'cuoio2'); [candela(P,(x,0,z),h,1.5) for x,z,h in((-1.0,.75,.30),(-1.18,.58,.20),(-.82,.62,.16))]; return P,1700
def m_uomo():
    """uomo di legno per allenarsi, con le braccia"""
    P=Pezzo('uomo'); P.add(tornio([(.17,.12),(.19,.2),(.19,1.95),(.14,2.05)],13),'cuoio2'); [P.add(tornio([(.20,y),(.20,y+.07)],13,tappi=False),'cuoio') for y in(.5,1.1,1.75)]; asse(P,(0,.08,0),(1.1,.16,1.1),'cuoio'); [cil(P,(.0,y,.10),(x,y+.02,.72),.05,'cuoio',7,.035) for y,x in((1.55,-.24),(1.55,.24),(1.18,.0))]; P.add(tubo([(0,.75,.15),(.05,.62,.55),(.08,.25,.70)],[.06,.06,.045],7,8),'cuoio')
    asse(P,(1.05,.95,-.2),(.9,.08,.35),'cuoio'); [asse(P,(1.05+s*.4,.47,-.2),(.08,.94,.3),'cuoio') for s in(-1,1)]; [cil(P,(.75+i*.2,0,.1),(.72+i*.2,1.9,-.08),.028,'cuoio2',6) for i in range(4)]; P.add(tornio([(.20,0),(.22,.12),(.15,.22),(.13,.24)],12,c=(1.05,.99,-.2)),'iride'); return P,1300
MON=dict(stanza=m_stanza,te=m_te,uomo=m_uomo,**ex('cuoio','cuoio2','oro'))
PAL_MON=dict(lana=0xeadcbc,stoffa=0xa8352a,cuoio=0x4e3222,cuoio2=0x9a6e44,stoffa2=0x4a7f4c,bocca=0xe08a3a,iride=0x6a94a0,gemma=0xffcf7a,scuro=0x221a1e,oro=0xe0ab48)
# ============================================================ DRUIDO: la tana fra le radici
def d_stanza():
    P=Pezzo('stanza'); bg=lambda t,a:1+.14*math.sin(a*3+t*12); P.add(rumore(rumore(S0((0,2.4,Z-.2),(13,5.0,.3)),.0,1),.0,1),'cuoio2')
    R=random.Random(5)
    for i in range(70): x=R.uniform(-6.2,6.2); y=R.uniform(.1,4.7); P.add(rumore(sfera((x,y,Z),(R.uniform(.35,.75),R.uniform(.22,.45),.24),9,6),.05,3,i),('cuoio2','cuoio2','stoffa2','pelo')[i%4])
    for s in(-1,1):
        P.add(rumore(S0((s*6.1,2.4,Z+2),(.3,5,4.4)),.05,1),'cuoio2')
        for r,q in((((s*2.7,-.1,Z+.6),(s*2.2,1.3,Z+.5),(s*2.4,2.8,Z+.5),(s*1.4,4.1,Z+.6),(s*.1,4.65,Z+.8)),.40),(((s*4.6,-.1,Z+.9),(s*4.2,1.6,Z+.6),(s*4.7,3.1,Z+.7),(s*3.6,4.6,Z+1.2)),.34),(((s*3.2,4.9,Z+.9),(s*3.3,3.9,Z+.7),(s*2.9,3.1,Z+.6),(s*3.3,2.5,Z+.5)),.16),(((s*1.2,4.8,Z+1.1),(s*1.0,4.1,Z+.9),(s*1.5,3.5,Z+.7)),.12),(((s*5.8,4.8,Z+2.4),(s*5.2,3.4,Z+1.8),(s*5.6,1.6,Z+1.6),(s*5.0,-.1,Z+2.0)),.30)): P.add(tubo(r,[q,q*.8,q*.7,q*.45],9,22,bugna=bg),'cuoio')
    oblo(P,(0,2.30,Z+.22),1.18,'cuoio',.20,False); P.add(tubo([(math.sin(a)*1.32,2.30+math.cos(a)*1.32,Z+.36+.08*math.sin(a*4)) for a in np.linspace(0,TAU,25)[:-1]],[.05],6,chiuso=True,k=24),'stoffa2')
    for i in range(20): a=R.uniform(0,TAU); P.add(muovi(sfera((0,0,0),(.13,.07,.04),6,4),E(0,0,a),(math.sin(a)*1.42,2.30+math.cos(a)*1.42,Z+.42)),'stoffa2' if i%2 else 'iride',ol=False)
    for x,y,k in((-1.75,1.1,1.),(-2.0,.72,.7),(1.8,1.35,.9),(2.05,.95,1.1),(-3.3,2.0,1.2),(3.4,2.4,1.1),(-3.6,1.5,.8),(3.7,1.9,.7)): P.add(muovi(tornio([(.01,0),(.24*k,.02),(.20*k,.10*k),(.02,.15*k)],11),E(.35),(x,y,Z+.62)),'gemma',ol=False); P.add(tornio([(.04*k,-.16*k),(.05*k,.02)],6,c=(x,y,Z+.58)),'osso')
    for i in range(9): x=-3.8+i*.95; y=4.25-.1*(i%3); [P.add(tubo([(x+q*.05,y,Z+1.3),(x+q*.10,y-.25,Z+1.32),(x+q*.14,y-.50,Z+1.3)],[.025,.05,.01],5,6),('stoffa2','bocca','lana')[i%3]) for q in(-1,0,1)]
    return P,10500
def d_calderone():
    P=Pezzo('calderone'); [P.add(rumore(sfera((math.sin(a)*.62,.08,math.cos(a)*.62),(.17,.13,.15),8,5),.02,5,int(a*9)),'pelo') for a in np.linspace(0,TAU,9)[:-1]]; [cil(P,(math.sin(a)*.35,.08,math.cos(a)*.35),(-math.sin(a)*.2,.22,-math.cos(a)*.2),.07,'cuoio',7) for a in(.3,2.3,4.4)]; P.add(tornio([(.22,.32),(.50,.48),(.58,.75),(.48,.98),(.56,1.04),(.54,1.08),(.44,1.04)],18),'acciaio2'); P.add(tornio([(.47,.98),(.01,1.01)],16),'gemma',ol=False); [pal(P,(x,1.02,z),r,'gemma',7,False) for x,z,r in((.15,.1,.08),(-.18,-.05,.11),(.02,-.2,.06),(-.05,.22,.07))]; cil(P,(.15,1.0,0),(.42,1.65,.1),.03,'cuoio2',6)
    G(P,lambda Q:(mensole(Q,1.5,(.10,.62,1.14,1.66),h=2.0),[ampolla(Q,(-.6+i*.22,y+.04,.05),s,.95) for y in(.62,1.14) for i,s in enumerate(('gemma','bocca','iride','lana','stoffa3','gemma'))],[Q.add(tornio([(.11,0),(.13,.12),(.09,.22)],9,c=(-.5+i*.34,1.70,0)),'osso') for i in range(4)]),E(0,-.35,0),(1.45,0,-.35)); return P,3600
def d_tana():
    """giaciglio di muschio con una volpe che dorme"""
    P=Pezzo('tana'); P.add(rumore(sfera((0,.12,0),(1.35,.30,1.1),16,8),.06,2.5),'stoffa2'); P.add(rumore(sfera((.1,.28,.1),(1.05,.18,.82),14,7),.04,3),'iride',ol=False); [P.add(rumore(tubo([(math.sin(a)*1.2,.02,math.cos(a)*1.0),(math.sin(a+.3)*1.35,.30,math.cos(a+.3)*1.1),(math.sin(a+.7)*1.2,.36,math.cos(a+.7)*1.0)],[.10,.12,.05],7,8),.01,4),'cuoio') for a in np.linspace(0,TAU,8)[:-1]]
    P.add(tubo([(.45,.50,.05),(.30,.56,-.28),(-.10,.58,-.34),(-.42,.54,-.10),(-.38,.50,.22)],[.17,.22,.23,.20,.13],10,16),'stoffa3'); P.add(sfera((-.20,.55,.34),(.15,.13,.14),10,7),'stoffa3'); P.add(tornio([(.075,0),(.012,.17)],7,c=(0,0,0)),'lana'); q=P.p.pop(); P.p.append((muovi((q[0],q[1]),E(PI/2+.2,.6,0),(-.12,.51,.44))[0],)+tuple(q[1:])); [P.add(muovi(tornio([(.05,0),(.004,.13)],5),E(-.1,0,-s*.2),(-.20+s*.08,.65,.32)),'cuoio') for s in(-1,1)]; P.add(tubo([(.48,.48,.05),(.40,.46,.38),(.10,.46,.52),(-.12,.44,.55)],[.10,.15,.13,.03],8,12),'stoffa3'); pal(P,(-.13,.44,.56),.055,'lana',7)
    cranio(P,(1.35,.12,.65),1.1,E(0,-.5,0)); return P,2200
DRU=dict(stanza=d_stanza,calderone=d_calderone,tana=d_tana,**ex('cuoio','cuoio2','stoffa2'))
PAL_DRU=dict(cuoio=0x4e3a2a,cuoio2=0x5f4a34,pelo=0x6e7470,stoffa2=0x4a7a42,stoffa3=0xd8793a,iride=0x6a9a52,bocca=0xa85a8a,lana=0xe8dcbe,osso=0xe0d2ac,gemma=0x8dffb8,acciaio2=0x3c4048)
# ============================================================ STREGA DEL GELO: la camera di ghiaccio
def g_stanza():
    P=Pezzo('stanza'); pareti(P,5.0,'stoffa','stoffa2',40)
    for s in(-1,1):
        for x in(1.75,2.9,4.7): P.add(tornio([(.38,0),(.30,.25),(.20,.6),(.18,3.4),(.28,3.9),(.42,4.3)],8,c=(s*x,0,Z+.55)),'iride'); P.add(tornio([(.32,.25),(.36,.32),(.30,.4)],8,c=(s*x,0,Z+.55)),'bianco')
        [cristallo(P,(s*(2.0+i*.26),-.05,Z+.95+.1*(i%2)),.5+.35*((i*7)%4),.10+.02*(i%3),('iride','gemma')[i%2],E(.12,.3,-s*(.25-.12*(i%5)))) for i in range(11)]
    # finestra a sesto acuto col cielo del gioco, trina di ghiaccio
    poli(P,[(-1.55,0),(-1.25,0),(-1.25,1.9),(-.70,2.85),(0,3.35),(.70,2.85),(1.25,1.9),(1.25,0),(1.55,0),(1.55,2.0),(.90,3.12),(0,3.75),(-.90,3.12),(-1.55,2.0)],.30,'bianco',(0,1.05,Z+.32),b=.03); P.add(B((0,1.02,Z+.45),(3.3,.16,.60),.03),'bianco'); [P.add(S0((x,1.05+h/2,Z+.24),(.06,h,.06)),'iride') for x,h in((-.62,2.85),(0,3.3),(.62,2.85))]; [P.add(S0((0,y,Z+.24),(2.4,.05,.05)),'iride') for y in(1.95,2.8)]
    for k in range(6): a=TAU*k/6; cil(P,(0,3.35,Z+.26),(math.sin(a)*.42,3.35+math.cos(a)*.42,Z+.26),.022,'gemma',4,ol=False)
    for i in range(34): x=-6+i*.36; h=.25+.30*abs(math.sin(i*2.3)); P.add(tornio([(.11,0),(.07,-h*.5),(.004,-h)],6,c=(x,4.62,Z+.9+.5*math.sin(i))),'bianco' if i%3 else 'iride')
    P.add(B((0,4.72,Z+1.2),(12.8,.24,1.9),.04),'stoffa2'); return P,9000
def g_letto():
    """letto di ghiaccio con pellicce bianche"""
    P=Pezzo('letto'); P.add(rumore(scatola((0,.28,0),(1.9,.56,2.4),.09,2),.02,2),'iride'); pelliccia(P,(0,.68,.1),(1.85,.30,2.1),'bianco',3); cuscino(P,(0,.86,.45),(1.80,.16,1.2),'stoffa',2); [cuscino(P,(x,.95,-.78),(.75,.24,.45),'bianco',6) for x in(-.42,.42)]; [cristallo(P,(x,.3,-1.15),h,.20,'iride' if i%2 else 'gemma',E(-.05,.3,-x*.20)) for i,(x,h) in enumerate(((-.85,1.7),(-.45,2.2),(0,2.7),(.45,2.2),(.85,1.7)))]; [cristallo(P,(s*.98,0,1.15),1.0,.13,'iride') for s in(-1,1)]; return P,1700
def g_specchio():
    """specchio di ghiaccio, sgabello e cofanetto"""
    P=Pezzo('specchio'); P.add(muovi(sfera((0,0,0),(.68,1.05,.06),20,12),None,(0,1.55,-.1)),'gemma',ol=False); P.add(tubo([(math.sin(a)*.74,1.55+math.cos(a)*1.12,-.08) for a in np.linspace(0,TAU,29)[:-1]],[.085],7,chiuso=True,k=28),'bianco'); [cristallo(P,(math.sin(a)*.72,1.55+math.cos(a)*1.10,-.08),.40+.18*(abs(a)<.1),.075,'iride',E(0,0,-a)) for a in(-1.0,-.5,0,.5,1.0)]; [P.add(tubo([(s*.45,.55,-.08),(s*.55,.25,.0),(s*.70,0,.15)],[.07,.07,.09],7,7),'bianco') for s in(-1,1)]
    asse(P,(0,.55,.35),(1.7,.10,.5),'bianco'); [cristallo(P,(s*.7,0,.35),.55,.11,'iride') for s in(-1,1)]; [ampolla(P,(-.6+i*.2,.60,.35),s) for i,s in enumerate(('gemma','stoffa','bocca'))]; P.add(B((.5,.70,.35),(.36,.20,.26),.03),'stoffa2'); P.add(B((.5,.81,.35),(.38,.04,.28),.01),'oro'); P.add(tornio([(.32,0),(.26,.08),(.12,.2),(.12,.32),(.30,.42),(.30,.50)],12,c=(.15,0,1.15)),'iride'); cuscino(P,(.15,.55,1.15),(.56,.12,.56),'bocca'); return P,2300
GEL=dict(stanza=g_stanza,letto=g_letto,specchio=g_specchio,**ex('iride','bianco','oro'))
PAL_GEL=dict(stoffa=0x4a82b8,stoffa2=0x35629a,iride=0x78bce8,bianco=0xe0f0fc,gemma=0xc4f2ff,bocca=0x9a8ae0,oro=0xc4d4ea,cuoio=0x4a6a90)
# ============================================================ EVOCATORE: il laboratorio in cima alla torre
def e_stanza():
    P=Pezzo('stanza'); pareti(P,5.0,'pelo','capelli',44); arcodi(P,0,2.95,1.55,Z+.30,.34,'capelli',15,.34); [pietra(P,(s*1.60,1.12+i*.34,Z+.30),(.40 if i%2 else .50,.32,.34),'capelli' if i%2 else 'pelo',.01,.03) for s in(-1,1) for i in range(6)]; P.add(B((0,.98,Z+.42),(3.6,.16,.60),.03),'capelli'); [cil(P,(x,1.05,Z+.30),(x,h,Z+.30),.035,'acciaio2',6) for x,h in((-.8,4.25),(0,4.6),(.8,4.25))]; [P.add(S0((0,y,Z+.30),(3.0,.06,.05)),'acciaio2') for y in(1.9,2.95)]
    travi(P,-4.8,-1.2,4.78,(-4.4,4.4),'acciaio2')
    # due grandi bobine ai lati della finestra, collegate da tubi di rame
    for s in(-1,1):
        x=s*2.65; P.add(tornio([(.62,0),(.62,.16),(.46,.26),(.40,.36)],16,c=(x,0,Z+.75)),'acciaio2'); P.add(tornio([(.26,.3),(.24,2.5)],12,c=(x,0,Z+.75)),'cuoio'); [P.add(toro((x,.46+i*.135,Z+.75),.315,.052,'y',18,5),'oro') for i in range(15)]; P.add(tornio([(.20,2.48),(.36,2.58),(.20,2.72)],14,c=(x,0,Z+.75)),'acciaio2'); P.add(toro((x,2.86,Z+.75),.40,.15,'y',22,8),'oro'); pal(P,(x,3.18,Z+.75),.24,'gemma',12,False)
        P.add(tubo([(x+s*.4,.2,Z+.7),(s*3.6,.3,Z+.4),(s*3.7,2.2,Z+.32),(s*3.7,4.7,Z+.32)],[.07]*4,8,24),'oro'); [P.add(toro((s*3.7,y,Z+.32),.10,.035,'y',12,4),'acciaio2') for y in(1.2,2.6,3.9)]; P.add(muovi(tornio([(.26,0),(.26,.08),(.22,.10)],16),E(PI/2),(s*3.7,2.0,Z+.40)),'oro'); P.add(muovi(tornio([(.21,.09),(.01,.10)],14),E(PI/2),(s*3.7,2.0,Z+.40)),'lana',ol=False); cil(P,(s*3.7,2.0,Z+.52),(s*3.7+.10,2.13,Z+.52),.015,'bocca',4,ol=False)
    # lavagna coi calcoli e leve
    P.add(B((-4.85,2.35,Z+.30),(1.6,1.5,.08),.03),'cuoio'); P.add(S0((-4.85,2.35,Z+.35),(1.44,1.34,.03)),'stoffa2',ol=False); R=random.Random(3); [P.add(muovi(S0((0,0,0),(R.uniform(.12,.42),.025,.01)),E(0,0,R.choice((0,0,.6,-.8))),(-4.85+R.uniform(-.55,.55),2.35+R.uniform(-.5,.5),Z+.375)),'lana',ol=False) for i in range(22)]
    P.add(B((4.85,1.9,Z+.35),(1.3,1.5,.24),.04),'acciaio2'); [(cil(P,(4.45+i*.4,1.6,Z+.48),(4.45+i*.4,1.95+.12*(i%2),Z+.72),.03,'oro',6),pal(P,(4.45+i*.4,1.98+.12*(i%2),Z+.74),.06,'bocca',7),pal(P,(4.45+i*.4,2.42,Z+.49),.05,'gemma',6,False)) for i in range(3)]; return P,10000
def e_banco():
    """banco coi fulmini in bottiglia, ingranaggi e bobinetta"""
    P=Pezzo('banco'); tavolo(P,2.0,.92,.90)
    for x,z,k in((-.72,-.2,1.),(-.42,-.25,.85),(-.62,.18,.75)): P.add(tornio([(.14*k,0),(.15*k,.06),(.15*k,.36*k),(.08*k,.44*k)],11,c=(x,.97,z)),'iride',ol=False); P.add(tornio([(.09*k,.43*k),(.09*k,.52*k)],9,c=(x,.97,z)),'oro'); P.add(tubo([(x-.05,1.02,z+.13*k),(x+.04,1.10,z+.155*k),(x-.03,1.18,z+.155*k),(x+.04,1.30*k+.10*(1-k)*8,z+.14*k)],[.014]*4,4,8),'gemma',ol=False)
    for x,z,r in((.05,.22,.15),(.26,.12,.10),(.18,.32,.08)): P.add(tornio([(r,0),(r,.035)],14,c=(x,.97,z)),'oro'); [P.add(S0((x+math.sin(a)*r,.988,z+math.cos(a)*r),(.035,.035,.035)),'oro') for a in np.linspace(0,TAU,9)[:-1]]; P.add(tornio([(r*.3,.036),(.01,.04)],8,c=(x,.97,z)),'scuro',ol=False)
    P.add(tornio([(.20,0),(.18,.06),(.07,.10),(.06,.50)],12,c=(.68,.97,-.12)),'cuoio'); [P.add(toro((.68,1.10+i*.055,-.12),.085,.022,'y',12,4),'oro') for i in range(7)]; pal(P,(.68,1.60,-.12),.13,'gemma',10,False); P.add(muovi(S0((0,0,0),(.62,.012,.44)),E(0,.15,0),(-.12,.98,-.18)),'stoffa',ol=False); [P.add(muovi(tornio([(.045,-.3),(.045,.3)],8),E(PI/2,q,0),(.55+k*.12,.55,.05*k)),'lana') for k,q in enumerate((.2,-.3,.6))]; asse(P,(0,.42,0),(1.8,.07,.7),'cuoio'); return P,2700
def e_poltrona():
    """poltrona di cuoio con cannocchiale e pila di libri"""
    P=Pezzo('poltrona'); cuscino(P,(0,.42,0),(1.15,.34,1.0),'cuoio2'); cuscino(P,(0,1.02,-.45),(1.15,1.25,.32),'cuoio2',3); [cuscino(P,(s*.60,.66,-.02),(.26,.62,1.0),'cuoio2',5) for s in(-1,1)]; [cil(P,(x,0,z),(x,.28,z),.05,'oro',7) for x in(-.48,.48) for z in(-.4,.4)]; [pal(P,(x,y,-.28),.03,'oro',5,False) for x in(-.3,0,.3) for y in(.95,1.25)]
    for i in range(5): P.add(muovi(scatola((0,0,0),(.50-.03*i,.10,.38),0),E(0,.3*math.sin(i*2),0),(1.10,.06+i*.105,.35)),('stoffa','bocca','stoffa2','cuoio','iride')[i])
    c=np.array((-1.25,1.45,.1)); [cil(P,c,(c[0]+math.sin(a)*.42,0,c[2]+math.cos(a)*.42),.03,'cuoio',6) for a in(.4,2.5,4.6)]; d=np.array((.35,.45,-.6)); d/=np.linalg.norm(d); P.add(tubo([c-d*.55,c,c+d*.6],[.07,.10,.13],12,4),'oro'); [P.add(muovi(tornio([(r,0),(r,.06)],12),base(d)@E(PI/2),c+d*q),'acciaio2') for r,q in((.09,-.5),(.12,.1),(.15,.55))]; return P,2000
TEM=dict(stanza=e_stanza,banco=e_banco,poltrona=e_poltrona,**ex('acciaio2','cuoio','oro'))
PAL_TEM=dict(pelo=0x727a94,capelli=0x4e556e,acciaio2=0x3e445a,oro=0xc8804a,gemma=0xc9e4ff,iride=0x8ab4e0,stoffa=0x3a5a9a,stoffa2=0x2e4a48,lana=0xe6e0cc,bocca=0xc8503a,cuoio=0x4a3428,cuoio2=0x7c4a34,scuro=0x141620)
# ============================================================ SAMURAI: la sala dei tatami
def s_stanza():
    P=Pezzo('stanza'); P.add(S0((0,2.4,Z-.1),(12.8,4.8,.1)),'cuoio2'); [carta(P,x,x+1.45,.25,3.35,Z+.10,3,6) for x in(-5.35,-3.85,2.4,3.9)]; fianchi(P,lambda Q:[carta(Q,-2.1+i*1.4,-.7+i*1.4,.25,3.35,0,3,6) for i in range(3)]+[Q.add(S0((0,4.1,-.05),(4.2,1.4,.1)),'cuoio2')])
    [P.add(B((x,2.4,Z+.22),(.24,4.8,.24),.03),'cuoio') for x in(-5.5,-2.15,2.15,5.5)]; [P.add(B((0,y,Z+.22),(12.8,h,.22),.03),'cuoio') for y,h in((.12,.26),(3.52,.20),(4.66,.26))]
    for i in range(24): x=-5.9+i*.51; P.add(S0((x,4.08,Z+.16),(.05,.95,.05)),'cuoio') if abs(x)>2.2 else None       # il traforo in alto
    # nicchia: finestra tonda sul ciliegio, mensola con katana e lanterne
    P.add(S0((0,2.4,Z+.08),(4.1,4.4,.06)),'lana'); oblo(P,(0,2.62,Z+.16),1.18,'cuoio',.12,False); [P.add(S0((x,2.62,Z+.15),(.045,2*math.sqrt(1.18**2-x*x),.05)),'cuoio') for x in(-.55,.55)]; asse(P,(0,.98,Z+.52),(3.7,.14,.72),'cuoio'); P.add(B((0,.48,Z+.48),(3.6,.90,.60),.02),'cuoio2'); [P.add(S0((x,.48,Z+.80),(1.05,.70,.04)),'stoffa') for x in(-1.2,0,1.2)]; [pal(P,(x+.38,.48,Z+.84),.05,'oro',7) for x in(-1.2,0,1.2)]
    [P.add(tubo([(s*.42,1.05,Z+.55),(s*.42,1.35,Z+.55),(s*.42,1.55,Z+.62)],[.05,.04,.03],6,6),'scuro') for s in(-1,1)]
    for y,s in((1.36,'stoffa'),(1.58,'scuro')): P.add(tubo([(-.95,y+.03,Z+.62),(0,y,Z+.62),(.95,y+.06,Z+.62)],[.036]*3,8,12),s); P.add(muovi(tornio([(.085,-.012),(.085,.012)],12),E(0,0,PI/2),(-.42,y+.005,Z+.62)),'oro'); P.add(tubo([(-.95,y+.03,Z+.62),(-.44,y+.005,Z+.62)],[.044]*2,7,4),'lana')
    P.add(tornio([(.10,0),(.15,.16),(.07,.34),(.09,.40)],11,c=(1.45,1.05,Z+.55)),'iride'); P.add(tubo([(1.45,1.4,Z+.55),(1.55,1.75,Z+.6),(1.35,2.1,Z+.62),(1.6,2.45,Z+.6)],[.022,.018,.014,.006],5,12),'scuro'); R=random.Random(8); [P.add(sfera((1.35+R.uniform(-.1,.35),1.65+i*.09,Z+.62+R.uniform(-.06,.06)),(.06,.05,.05),6,4),'bocca',ol=False) for i in range(11)]; [candela(P,(x,1.05,Z+.60),h,1.2) for x,h in((-1.55,.28),(-1.36,.18))]
    return P,8000
def s_paravento():
    """paravento a quattro ante con la gru e il sole rosso"""
    P=Pezzo('paravento'); g=[]
    for i in range(4):
        s=1 if i%2 else -1; x=-1.35+i*.9; R=E(0,s*.38,0)
        def an(Q,i=i): Q.add(B((0,1.15,0),(.94,2.3,.06),.02),'oro'); Q.add(S0((0,1.15,.035),(.82,2.12,.02)),'lana',ol=False); [Q.add(S0((0,y,.0),(.98,.08,.09)),'scuro') for y in(.03,2.28)]; [Q.add(rumore(sfera((q,.35+.12*k,.05),(.32,.12,.015),9,4),.02,5,k+i),'stoffa2' if k%2 else 'iride',ol=False) for k,q in enumerate((-.12,.14,-.05))]
        G(P,an,R,(x,0,0))
    P.add(muovi(tornio([(.34,0),(.01,.01)],20),E(PI/2),(.42,1.68,.10)),'stoffa',ol=False); P.add(muovi(sfera((0,0,0),(.26,.13,.02),10,6),E(0,0,.3),(-.45,1.30,.16)),'bianco',ol=False); P.add(tubo([(-.25,1.36,.17),(-.08,1.52,.17),(-.16,1.68,.17),(.0,1.76,.17)],[.035,.028,.024,.012],6,10),'bianco',ol=False); [P.add(muovi(piastra([(0,0),(.12,.10),(.05,.62),(-.10,.30)],.015,.002,'xy'),E(0,0,q),(-.48,1.34,.16)),'bianco',ol=False) for q in(.35,.85)]; [cil(P,(-.55+k*.08,1.20,.16),(-.80+k*.08,.86,.16),.012,'scuro',4,ol=False) for k in(0,1)]
    [cuscino(P,(x,.09,1.0),(.75,.16,.72),s) for x,s in((-.6,'stoffa'),(.6,'stoffa'))]; asse(P,(0,.34,1.05),(.62,.07,.62),'scuro'); [cil(P,(x,0,1.05+z),(x,.32,1.05+z),.03,'scuro',5) for x in(-.24,.24) for z in(-.24,.24)]; P.add(tornio([(.05,0),(.09,.10),(.085,.10)],9,c=(.12,.38,1.1)),'iride'); P.add(tornio([(.08,0),(.13,.07),(.11,.17),(.04,.22)],11,c=(-.12,.38,1.0)),'scuro'); return P,2300
def s_armatura():
    """baule laccato, ventagli e lanterna a terra"""
    P=Pezzo('armatura'); baule(P,(0,0,0),0,'stoffa','scuro',1.1); P.add(tornio([(.17,0),(.21,.10),(.20,.22),(.12,.33),(.01,.37)],13,c=(0,.92,0)),'scuro'); [P.add(tubo([(s*.06,1.18,.17),(s*.24,1.42,.19),(s*.30,1.70,.14)],[.03,.032,.006],6,8),'oro') for s in(-1,1)]; P.add(muovi(sfera((0,0,0),(.15,.12,.09),9,6),None,(0,.88,.15)),'stoffa'); [pal(P,(s*.055,.92,.235),.02,'gemma',5,False) for s in(-1,1)]
    asse(P,(1.05,.06,.2),(.55,.10,.55),'scuro'); [S for S in[P.add(B((1.05+x,.55,.2+z),(.05,.95,.05),.01),'scuro') for x in(-.22,.22) for z in(-.22,.22)]]; P.add(S0((1.05,.55,.2),(.42,.86,.42)),'gemma',ol=False); [P.add(S0((1.05,y,.2),(.50,.04,.50)),'scuro') for y in(.32,.62,1.02)]
    for x,q in((-1.0,.0),): [P.add(muovi(piastra([(0,0),(.05,.55),(-.05,.55)],.012,.001,'xy'),E(0,0,a),(x,.35,.15)),'stoffa' if k%2 else 'oro') for k,a in enumerate(np.linspace(-1.1,1.1,15))]; asse(P,(-1.0,.17,.1),(.7,.34,.4),'cuoio'); return P,1900
SAM=dict(stanza=s_stanza,paravento=s_paravento,armatura=s_armatura,**ex('scuro','cuoio','oro'))
PAL_SAM=dict(lana=0xf0e4c8,cuoio=0x4a2e24,cuoio2=0x9a7450,stoffa=0xb8342a,stoffa2=0x4a7a5a,iride=0x5a88a8,bocca=0xf4a0bc,bianco=0xf8f4ec,gemma=0xffcf7a,scuro=0x241a20,oro=0xdcab48)
# ============================================================ NINJA: la stanza segreta
def j_stanza():
    """sotto la casa: assi scure, scala verso la botola aperta, il grande simbolo rosso e la parete girevole"""
    P=Pezzo('stanza'); assito(P,-6.3,6.3,4.8,Z,('cuoio','cuoio2','cuoio','scuro'),.36); fianchi(P,lambda Q:assito(Q,-2.1,2.1,4.8,0,('cuoio','cuoio2'),.36)); [P.add(B((x,2.4,Z+.20),(.26,4.8,.28),.03),'capelli') for x in(-5.4,-2.2,2.2,5.4)]; [P.add(B((0,y,Z+.20),(12.8,.24,.24),.03),'capelli') for y in(.12,4.3)]; travi(P,-4.8,-1.2,4.68,(-5.4,-2.2,2.2,5.4),'capelli',.30)
    P.add(S0((0,2.42,Z+.10),(3.3,3.0,.04)),'lana'); [cil(P,(-1.8,y,Z+.18),(1.8,y,Z+.18),.07,'stoffa',8) for y in(3.95,.90)]; P.add(muovi(tornio([(1.08,0),(.01,.01)],34),E(PI/2),(0,2.48,Z+.13)),'stoffa',ol=False)       # lo stendardo: un sole rosso con lo shuriken
    P.add(muovi(piastra([(math.cos(TAU*k/8+PI/8)*(.86 if k%2==0 else .26),math.sin(TAU*k/8+PI/8)*(.86 if k%2==0 else .26)) for k in range(8)],.04,.01,'xy'),E(0,0,.2),(0,2.48,Z+.18)),'scuro',ol=False); P.add(muovi(tornio([(.15,0),(.01,.01)],16),E(PI/2),(0,2.48,Z+.21)),'stoffa',ol=False)
    for s in(-1,1): x=s*1.98; cil(P,(x,4.3,Z+.95),(x,3.62,Z+.95),.015,'scuro',4); P.add(tornio([(.12,2.75),(.26,2.92),(.28,3.2),(.26,3.45),(.12,3.62)],12,c=(x,0,Z+.95)),'bocca',ol=False); [P.add(tornio([(.13,y),(.13,y+.06)],10,c=(x,0,Z+.95)),'scuro') for y in(2.70,3.60)]
    # scala e botola con la luce che scende
    for q in(-.30,.30): P.add(muovi(B((0,0,0),(.09,4.9,.10),.02),E(-.16),(3.7+q,2.3,Z+1.05)),'cuoio2')
    [P.add(B((3.7,.35+i*.46,Z+1.36-i*.075),(.62,.07,.09),.015),'cuoio2') for i in range(9)]; P.add(S0((3.7,4.74,Z+.75),(1.4,.05,1.2)),'gemma',ol=False)
    # la parete che gira, socchiusa
    G(P,lambda Q:(Q.add(B((0,1.9,0),(1.7,3.4,.12),.02),'cuoio2'),[Q.add(S0((0,y,.08),(1.5,.08,.04)),'capelli') for y in(.5,1.9,3.3)],[cil(Q,(0,y,0),(0,y+.3,0),.07,'acciaio2',7) for y in(.0,3.6)]),E(0,.55,0),(-3.8,.1,Z+.45)); P.add(S0((-3.8,1.95,Z+.09),(1.7,3.4,.03)),'gemma',ol=False); return P,7000
def j_scaffale():
    """scaffale: fumogeni, rotoli, kunai, maschera"""
    P=Pezzo('scaffale'); mensole(P,1.9,(.12,.72,1.32),h=1.95,d=.45); [P.add(muovi(tornio([(.055,-.18),(.055,.18)],9),E(PI/2,0,0),(-.75+i*.13,.82+.10*(i%2),.02)),('lana','stoffa','osso')[i%3]) for i in range(7)]; [pal(P,(.25+i*.17,.85,.04),.085,('acciaio2','stoffa','iride')[i%3],9) for i in range(4)]; [cil(P,(.25+i*.17,.92,.04),(.27+i*.17,1.0,.05),.012,'lana',4) for i in range(4)]
    for i in range(4): x=-.70+i*.20; P.add(muovi(piastra([(-.05,.12),(.05,.12),(0,.42),],.025,.006,'xy'),E(PI),(x,1.80,.10)),'acciaio'); cil(P,(x,1.66,.10),(x,1.86,.10),.02,'stoffa',5); P.add(muovi(toro((0,0,0),.04,.012,'z',9,4),None,(x,1.90,.10)),'acciaio')
    P.add(sfera((.45,1.62,.05),(.20,.25,.14),11,8),'stoffa'); [P.add(muovi(sfera((0,0,0),(.05,.03,.03),6,4),E(0,0,-s*.4),(.45+s*.08,1.66,.17)),'gemma',ol=False) for s in(-1,1)]; [P.add(tornio([(.04,0),(.004,.17)],5,c=(.45+s*.12,1.82,.08)),'osso') for s in(-1,1)]; [P.add(tornio([(.02,0),(.004,-.09)],5,c=(.45+s*.06,1.50,.17)),'osso') for s in(-1,1)]; P.add(tornio([(.14,0),(.17,.20),(.10,.34)],10,c=(.0,.16,.03)),'cuoio2'); P.add(tornio([(.12,0),(.14,.24),(.08,.36)],10,c=(-.45,.16,.03)),'iride'); [P.add(toro((.55,.20+i*.06,.05),.20-.01*i,.03,'y',14,5),'lana') for i in range(4)]; return P,2400
def j_futon():
    P=Pezzo('futon'); cuscino(P,(0,.10,0),(1.3,.18,2.2),'lana'); cuscino(P,(0,.21,.35),(1.36,.14,1.5),'iride',3); cuscino(P,(0,.24,-.82),(.75,.18,.32),'stoffa',4); P.add(muovi(tornio([(.30,.0),(.30,.02),(.20,.22),(.02,.34)],16),E(.0,0,.25),(1.1,.02,.5)),'osso'); asse(P,(1.1,.28,-.5),(.6,.08,.5),'cuoio2'); [cil(P,(1.1+x,0,-.5+z),(1.1+x,.26,-.5+z),.035,'cuoio2',5) for x in(-.24,.24) for z in(-.18,.18)]; candela(P,(1.0,.33,-.5),.24,1.3); P.add(tornio([(.05,0),(.08,.09),(.07,.09)],9,c=(1.28,.33,-.42)),'iride'); return P,1000
NIN=dict(stanza=j_stanza,scaffale=j_scaffale,futon=j_futon,palo=L2.j_palo,**ex('capelli','cuoio2','stoffa'))
PAL_NIN=dict(cuoio=0x3c2c2e,cuoio2=0x5e4438,capelli=0x2a1f26,scuro=0x1b151c,stoffa=0xb0322c,lana=0xd8c8a4,bocca=0xff6a3a,gemma=0xffd48a,iride=0x3a5a6a,osso=0xdcc894,acciaio=0xb0bccc,acciaio2=0x565e70,pelo=0x6c7484)
# ============================================================ PALADINO: la cappella
def p_stanza():
    P=Pezzo('stanza'); pareti(P,5.0,'bianco','lana',30)
    for s in(-1,1):
        for x in(1.95,3.35,5.3): c=(s*x,0,Z+.50); P.add(tornio([(.32,0),(.32,.25),(.22,.4),(.17,.55),(.16,3.5),(.24,3.7),(.36,3.95),(.36,4.12)],13,c=c),'bianco'); [P.add(toro((s*x,y,Z+.50),r,.035,'y',15,5),'oro') for y,r in((.48,.21),(3.62,.21))]
        # nicchia con la statuetta di un santo guerriero
        x=s*2.65; P.add(muovi(piastra(sagarco(.46,1.45),.06,.01,'xy'),None,(x,1.3,Z+.24)),'iride',ol=False); arcodi(P,x,2.75,.54,Z+.30,.18,'lana',9,.16); P.add(B((x,1.24,Z+.42),(1.15,.14,.44),.03),'oro'); P.add(tubo([(x,1.30,Z+.46),(x,1.75,Z+.46),(x,2.15,Z+.46)],[.20,.13,.15],10,7),'bianco'); pal(P,(x,2.36,Z+.47),(.10,.13,.11),'bianco',9); P.add(muovi(toro((0,0,0),.17,.022,'z',16,4),None,(x,2.40,Z+.38)),'oro'); G(P,lambda Q:spada(Q,.85,.08),E(PI),(x,2.0,Z+.66))
        for i in range(4): P.add(tubo([(s*(4.0+i*.16),4.4,Z+.36),(s*(4.0+i*.16),2.6,Z+.42),(s*(4.02+i*.16),1.0,Z+.38)],[.10]*3,7,8),'stoffa' if i%2 else 'oro')
    # rosone: il vetro lo dipinge il gioco
    P.add(muovi(toro((0,0,0),1.26,.17,'z',34,7),None,(0,2.95,Z+.26)),'oro'); P.add(muovi(toro((0,0,0),.40,.05,'z',20,5),None,(0,2.95,Z+.28)),'oro'); [cil(P,(math.sin(a)*.40,2.95+math.cos(a)*.40,Z+.28),(math.sin(a)*1.2,2.95+math.cos(a)*1.2,Z+.28),.035,'oro',5) for a in np.linspace(0,TAU,9)[:-1]]
    # altare con libro, calice e candele
    P.add(B((0,.55,Z+.95),(2.5,1.1,.85),.05),'bianco'); P.add(B((0,1.14,Z+.95),(2.75,.12,1.0),.03),'oro'); P.add(S0((0,.98,Z+1.41),(1.1,.36,.03)),'stoffa'); poli(P,[(-.55,0),(.55,0),(0,-.55)],.03,'stoffa',(0,.82,Z+1.41)); P.add(B((0,.55,Z+1.39),(.10,.62,.03),.01),'oro',ol=False); P.add(B((0,.66,Z+1.39),(.36,.10,.03),.01),'oro',ol=False)
    for s in(-1,1): P.add(muovi(rumore(scatola((s*.19,0,0),(.38,.06,.50),.02,2),.005,5),E(.35,0,-s*.10),(0,1.36,Z+1.0)),'lana'); [candela(P,(s*x,1.20,Z+.95),h,1.4) for x,h in((.80,.42),(1.05,.30))]
    P.add(B((0,1.27,Z+.98),(.7,.14,.4),.02),'cuoio'); travi(P,-4.8,-1.2,4.78,(-4.3,-1.5,1.5,4.3),'cuoio2'); return P,10500
def p_letto():
    P=Pezzo('letto'); [P.add(tornio([(.09,0),(.10,.10),(.06,.18),(.06,1.0),(.11,1.12),(.02,1.24)],9,c=(x,0,z)),'cuoio2') for x in(-.75,.75) for z in(-1.1,1.1)]; P.add(B((0,.38,0),(1.55,.24,2.2),.04),'cuoio2'); cuscino(P,(0,.56,0),(1.45,.24,2.1),'lana'); cuscino(P,(0,.66,.35),(1.52,.18,1.45),'stoffa',2); P.add(S0((0,.77,.35),(.14,.02,1.4)),'oro',ol=False); P.add(S0((0,.77,.15),(.9,.02,.14)),'oro',ol=False); cuscino(P,(0,.76,-.78),(.95,.22,.42),'bianco',4); poli(P,[(-.72,0),(.72,0),(.72,.45),(0,.95),(-.72,.45)],.10,'cuoio2',(0,.6,-1.12)); baule(P,(0,0,1.65),0,k=.9); return P,1700
def p_leggio():
    """inginocchiatoio, scudo col sole e martello"""
    P=Pezzo('leggio'); asse(P,(0,.10,.35),(1.0,.18,.5),'cuoio2'); cuscino(P,(0,.24,.35),(.9,.12,.42),'stoffa'); [asse(P,(s*.42,.62,-.05),(.10,1.2,.16),'cuoio2') for s in(-1,1)]; P.add(muovi(B((0,0,0),(1.05,.08,.55),.02),E(.45),(0,1.25,-.02)),'cuoio2'); [P.add(muovi(scatola((s*.18,.07,0),(.36,.05,.42),0),E(.45,0,0),(0,1.27,.0)),'lana') for s in(-1,1)]
    P.add(muovi(piastra([(-.52,.62),(.52,.62),(.52,-.05),(.32,-.52),(0,-.80),(-.32,-.52),(-.52,-.05)],.10,.03,'xy',bomb=.08),E(-.22),(1.35,.86,-.05)),'oro'); P.add(muovi(piastra([(-.43,.53),(.43,.53),(.43,-.05),(.26,-.44),(0,-.68),(-.26,-.44),(-.43,-.05)],.10,.02,'xy',bomb=.08),E(-.22),(1.35,.86,.0)),'bianco'); P.add(muovi(tornio([(.17,.0),(.01,.05)],14),E(PI/2-.22),(1.35,.92,.11)),'oro'); [P.add(muovi(piastra([(-.03,.20),(.03,.20),(0,.36)],.03,.005,'xy'),E(-.22)@E(0,0,TAU*i/8),(1.35,.92,.11)),'oro') for i in range(8)]
    G(P,L2.p_candelabro.__wrapped__ if hasattr(L2.p_candelabro,'__wrapped__') else (lambda Q:Q.p.extend(L2.p_candelabro()[0].p)),None,(-1.2,0,-.1),.95); return P,2700
PALA=dict(stanza=p_stanza,letto=p_letto,leggio=p_leggio,**ex('cuoio2','bianco','oro'))
PAL_PALA=dict(bianco=0xdcd4ca,lana=0xbdb0a4,oro=0xe0ae4a,stoffa=0x3a5aa8,iride=0x4a6ab8,gemma=0xffe08a,cuoio=0x5a3c2c,cuoio2=0x8a6040,acciaio=0xb8c4d8)
# ============================================================ ASTROMANTE: la sala dell'orologio celeste
def o_stanza():
    P=Pezzo('stanza'); pareti(P,5.0,'stoffa','stoffa2',26)
    for s in(-1,1):
        for x in(1.95,4.9): P.add(tornio([(.30,0),(.30,.22),(.19,.36),(.17,3.7),(.25,3.9),(.34,4.15)],12,c=(s*x,0,Z+.45)),'bianco'); [P.add(toro((s*x,y,Z+.45),.20,.035,'y',15,5),'oro') for y in(.44,2.0,3.82)]
        x0=s*3.42; P.add(S0((x0,2.1,Z+.28),(2.3,4.1,.08)),'scuro',ol=False); [P.add(B((x0+q*1.15,2.1,Z+.42),(.12,4.2,.42),.02),'cuoio') for q in(-1,1)]
        for k in range(6): y=.10+k*.68; P.add(S0((x0,y,Z+.42),(2.3,.08,.42)),'cuoio2'); (libri(P,x0-1.05,x0+(1.05 if k%2 else .35),y+.04,Z+.46,.50,k*3+(s>0),('stoffa2','stoffa3','iride','bocca','cuoio2')) if k<5 else None); (pal(P,(x0+.72,y+.24,Z+.46),.17,('gemma','iride','bocca')[k%3],10,k%3>0) if k in(0,2,4) else None)
    oblo(P,(0,2.55,Z+.25),1.42,'oro',.15,False); [P.add(muovi(toro((0,0,0),r,.028,'z',30,5),None,(0,2.55,Z+.27)),'oro') for r in(.95,.50)]; [cil(P,(math.sin(a)*.50,2.55+math.cos(a)*.50,Z+.27),(math.sin(a)*1.4,2.55+math.cos(a)*1.4,Z+.27),.022,'oro',4) for a in np.linspace(0,TAU,13)[:-1]]
    for i in range(12): a=TAU*i/12; c=np.array((math.sin(a)*1.68,2.55+math.cos(a)*1.68,Z+.32)); P.add(muovi(piastra([(math.cos(TAU*k/8)*(.12 if k%2==0 else .045),math.sin(TAU*k/8)*(.12 if k%2==0 else .045)) for k in range(8)],.04,.006,'xy'),None,c),'gemma',ol=False)
    P.add(B((0,.55,Z+.50),(3.2,1.0,.55),.04),'cuoio'); P.add(B((0,1.08,Z+.52),(3.4,.10,.70),.03),'oro'); [P.add(S0((x,.55,Z+.79),(.85,.72,.03)),'stoffa2',ol=False) for x in(-1.02,0,1.02)]; [P.add(muovi(toro((0,0,0),.22,.022,'z',18,4),None,(x,.55,Z+.82)),'oro',ol=False) for x in(-1.02,0,1.02)]; P.add(B((0,4.45,Z+.45),(12.8,.24,.5),.03),'oro'); return P,11500
def o_carte():
    """tavolo delle carte stellari con globo, compasso e rotoli"""
    P=Pezzo('carte'); tavolo(P,2.0,.90,1.0); P.add(rumore(S0((-.1,.965,.05),(1.5,.02,.80)),.005,4),'stoffa'); [P.add(muovi(toro((0,0,0),r,.010,'y',26,4),None,(-.2,.982,.05)),'oro',ol=False) for r in(.16,.27,.36)]; [pal(P,(-.2+math.sin(a)*r,.985,.05+math.cos(a)*r),.024,'gemma',5,False) for a,r in((.3,.16),(2.0,.27),(4.0,.36),(5.2,.27),(1.2,.36))]; [P.add(tubo([(.42,.985,.28),(.48,1.22,.22),(.42+q*.14,.985,.12)],[.012]*3,4,6),'oro') for q in(0,1)]
    c=(.72,1.36,-.20); P.add(tornio([(.17,0),(.15,.05),(.04,.10),(.04,.16)],12,c=(.72,.95,-.20)),'oro'); pal(P,c,.23,'iride',16); [P.add(rumore(sfera((c[0]+math.sin(a)*.10,c[1]+y,c[2]+math.cos(a)*.16),(.11,.07,.09),7,5),.02,6),'stoffa3',ol=False) for a,y in((.2,.08),(-.6,-.08),(1.2,-.02))]; P.add(muovi(toro((0,0,0),.28,.020,'z',24,5),E(0,.4,.35),c),'oro'); [P.add(muovi(tornio([(.045,-.32),(.045,.32)],8),E(PI/2,q,0),(-.7+k*.12,.45,.0)),'lana') for k,q in enumerate((.2,-.25,.5,.0))]; asse(P,(0,.36,0),(1.8,.07,.8),'cuoio'); candela(P,(-.86,.96,-.36),.30,1.2); return P,2700
def o_cannocchiale():
    """cannocchiale d'ottone sul treppiede e pila di mappe"""
    P=Pezzo('cannocchiale'); c=np.array((0,1.65,0)); [P.add(tubo([c+(0,-.1,0),c+(math.sin(a)*.38,-.8,math.cos(a)*.38),c+(math.sin(a)*.66,-1.65,math.cos(a)*.66)],[.05,.05,.04],7,6),'cuoio2') for a in(.5,2.6,4.7)]; P.add(tornio([(.14,-.16),(.17,-.06),(.10,.04)],12,c=c),'oro'); d=np.array((.30,.62,-.72)); d/=np.linalg.norm(d); P.add(tubo([c-d*.85,c-d*.2],[.09,.10],14,3),'oro'); P.add(tubo([c-d*.25,c+d*1.15],[.15,.19],16,3),'stoffa'); [P.add(muovi(tornio([(r,0),(r,.07)],16),base(d)@E(PI/2),c+d*q),'oro') for r,q in((.17,-.28),(.19,.35),(.22,1.10),(.12,-.88))]
    for i in range(4): P.add(muovi(scatola((0,0,0),(.55,.09,.42),0),E(0,.4*math.sin(i*2.5),0),(1.05,.05+i*.095,.3)),('stoffa3','cuoio2','iride','stoffa2')[i]); 
    P.add(muovi(sfera((0,0,0),(.17,.15,.17),12,8),None,(1.05,.56,.3)),'gemma',ol=False); P.add(toro((1.05,.44,.3),.12,.03,'y',14,5),'oro'); return P,1600
def o_sistema():
    """lampadario a sistema solare (si fa girare nel gioco)"""
    P=Pezzo('sistema'); pal(P,(0,0,0),.26,'gemma',14,False); [P.add(toro((0,0,0),r,.018,'y',34,4),'oro') for r in(.62,1.0,1.38)]
    for a,r,q,s in((.5,.62,.09,'bocca'),(2.6,1.0,.13,'iride'),(5.0,1.0,.07,'bianco'),(4.0,1.38,.17,'stoffa3'),(1.2,1.38,.10,'bocca')): c=(math.sin(a)*r,0,math.cos(a)*r); pal(P,c,q,s,11); (P.add(toro(c,q*1.7,.02,'y',18,4),'oro') if q>.15 else None)
    [cil(P,(math.sin(a)*1.38,0,math.cos(a)*1.38),(0,.95,0),.012,'oro',4) for a in(0,2.1,4.2)]; cil(P,(0,.95,0),(0,1.6,0),.02,'oro',5); return P,1500
AST=dict(stanza=o_stanza,carte=o_carte,cannocchiale=o_cannocchiale,sistema=o_sistema,**ex('cuoio','cuoio2','oro'))
PAL_AST=dict(stoffa=0x4a4488,stoffa2=0x3a3470,stoffa3=0xa85a9a,bianco=0xd4cce8,cuoio=0x45305a,cuoio2=0x6a4a72,bocca=0xe08ab0,iride=0x6aa8e8,gemma=0xffe9a0,lana=0xe8dcc0,oro=0xdcae52,scuro=0x15112a)
# ============================================================ NEGROMANTE: il laboratorio nella cripta
def n_stanza():
    P=Pezzo('stanza'); pareti(P,5.0,'pelo','capelli',40)
    # parete di teschi in nicchie, ai lati
    for s in(-1,1):
        x0=s*3.55; P.add(S0((x0,2.35,Z+.26),(2.5,3.9,.06)),'scuro',ol=False); [P.add(B((x0,y,Z+.40),(2.7,.12,.44),.02),'capelli') for y in(.40,1.05,1.70,2.35,3.00,3.65,4.28)]; [P.add(B((x0+q*1.32,2.35,Z+.40),(.18,4.0,.46),.03),'pelo') for q in(-1,1)]
        for k in range(6):
            for j in range(4):
                x=x0-.90+j*.60; y=.46+k*.65; w=(k*5+j*3+(s>0))%7
                if w<4: P.add(rumore(sfera((x,y+.22,Z+.42),(.17,.18,.18),9,7),.01,6,k*j),'osso'); [pal(P,(x+q*.065,y+.20,Z+.58),(.045,.048,.03),'gemma' if (k*3+j)%9==0 else 'scuro',5,False) for q in(-1,1)]; P.add(S0((x,y+.05,Z+.48),(.17,.09,.14)),'osso')
                elif w<6: ampolla(P,(x-.10,y,Z+.44),('gemma','stoffa','bocca')[j%3],1.25); ampolla(P,(x+.13,y,Z+.46),('iride','gemma')[k%2],.95)
                else: [P.add(muovi(scatola((0,0,0),(.09,.42,.26),0),E(0,0,.08*q),(x-.12+q*.12,y+.22,Z+.44)),('stoffa','bocca','cuoio')[q]) for q in range(3)]
    # arco con la vetrata verde, il teschio gigante sopra
    arcodi(P,0,2.75,1.24,Z+.28,.32,'capelli',13,.32); [pietra(P,(s*1.28,1.30+i*.33,Z+.28),(.36 if i%2 else .46,.31,.32),'capelli' if i%2 else 'pelo',.01,.03) for s in(-1,1) for i in range(5)]; P.add(B((0,1.14,Z+.42),(3.1,.14,.60),.03),'capelli'); [cil(P,(x,1.2,Z+.26),(x,h,Z+.26),.035,'scuro',5) for x,h in((-.5,3.85),(0,4.1),(.5,3.85))]; [P.add(S0((0,y,Z+.26),(2.3,.06,.05)),'scuro') for y in(1.95,2.75)]; cranio(P,(0,4.22,Z+.55),2.6)
    [candela(P,(x,1.21,Z+.50),h,1.4) for x,h in((-1.15,.36),(-.95,.22),(.90,.30),(1.12,.18))]
    for x in(-2.05,2.05): catena(P,(x,4.9,Z+1.2),(x,3.7,Z+1.2),11,.06); P.add(tornio([(.05,0),(.34,-.10),(.34,-.16),(.05,-.12)],14,c=(x,3.72,Z+1.2)),'acciaio2'); [candela(P,(x+math.sin(a)*.27,3.62,Z+1.2+math.cos(a)*.27),.16,1.) for a in(0,2.1,4.2)]
    return P,13000
def n_bara():
    """la bara foderata di viola in cui dorme"""
    P=Pezzo('bara'); K=[(-.42,-1.25),(.42,-1.25),(.72,-.55),(.40,1.25),(-.40,1.25),(-.72,-.55)]; T=lambda p:muovi(p,E(-PI/2)); [P.add(muovi(muovi(piastra([(x*k,y*k) for x,y in K],h,.02,'xy'),E(-PI/2)),None,(0,yy,0)),s) for k,h,yy,s in((1.0,.10,.30,'cuoio'),(1.05,.12,.10,'cuoio2'))]
    for i in range(6): a=np.array(K[i]); b=np.array(K[(i+1)%6]); m=(a+b)/2; d=b-a; l=np.linalg.norm(d); P.add(muovi(B((0,0,0),(l+.08,.52,.09),.02),E(0,math.atan2(d[1],d[0]),0),(m[0],.60,-m[1])),'cuoio')
    cuscino(P,(0,.50,-.05),(.98,.20,2.1),'stoffa'); cuscino(P,(0,.66,.85*-1),(.62,.20,.38),'osso',3); G(P,lambda Q:(Q.add(piastra(K,.12,.03,'xy'),'cuoio2'),Q.add(B((0,.15,.09),(.12,1.5,.04),.01),'oro',ol=False),Q.add(B((0,.55,.09),(.60,.12,.04),.01),'oro',ol=False)),E(-.12,-.35,0),(1.25,1.32,-.75)); [candela(P,(x,0,z),h,1.5) for x,z,h in((-1.0,.9,.34),(-1.18,.65,.20),(.95,1.1,.26))]; return P,2000
def n_leggio():
    """calderone verde e grimorio sul leggio d'ossa"""
    P=Pezzo('leggio'); P.add(tornio([(.20,.22),(.48,.38),(.56,.66),(.46,.90),(.54,.96),(.52,1.0),(.42,.96)],18,c=(.75,0,.1)),'acciaio2'); P.add(tornio([(.45,.90),(.01,.93)],16,c=(.75,0,.1)),'gemma',ol=False); [pal(P,(.75+x,.94,.1+z),r,'gemma',7,False) for x,z,r in((.14,.1,.08),(-.18,-.05,.11),(.02,-.2,.06),(-.08,.2,.07))]; [cil(P,(.75+math.sin(a)*.36,.45,.1+math.cos(a)*.36),(.75+math.sin(a)*.50,0,.1+math.cos(a)*.50),.05,'acciaio2',6) for a in(.4,2.5,4.6)]; osso(P,(.85,.90,.05),(1.12,1.45,-.05),.035); cranio(P,(.58,1.0,.28),.85,E(-.4,.3,0))
    osso(P,(-.75,.1,0),(-.75,1.05,0),.06); [osso(P,(-.75,.12,0),(-.75+math.sin(a)*.4,.04,math.cos(a)*.4),.035) for a in(.4,2.5,4.6)]; [P.add(tubo([(-.75,1.0,0),(-.75+s*.28,1.12,.05),(-.75+s*.36,1.30,.10)],[.04,.035,.02],6,8),'osso') for s in(-1,1)]
    for s in(-1,1): P.add(muovi(scatola((s*.20,0,0),(.40,.05,.52),0),E(.5,0,-s*.12),(-.75,1.22,.05)),'cuoio'); P.add(muovi(scatola((s*.19,.045,0),(.36,.05,.48),0),E(.5,0,-s*.12),(-.75,1.22,.05)),'lana'); [P.add(muovi(S0((s*.19,.075,-.14+i*.07),(.26,.006,.018)),E(.5,0,-s*.12),(-.75,1.22,.05)),'gemma' if i%3==0 else 'stoffa',ol=False) for i in range(5)]
    return P,3300
NEG=dict(stanza=n_stanza,bara=n_bara,leggio=n_leggio,**ex('cuoio','osso','osso'))
PAL_NEG=dict(pelo=0x767e90,capelli=0x505668,cuoio=0x43323c,cuoio2=0x5e4650,osso=0xd8d2b4,stoffa=0x6a3a94,bocca=0x9a4a5a,iride=0x4a8a9a,lana=0xd9d2b4,gemma=0x8dff6e,acciaio2=0x343a4c,scuro=0x15121b,oro=0xb8963e)
