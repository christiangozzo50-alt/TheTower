"""Cripta, Fucina, Ghiacciaia (piani 41-70): arredi delle stanze e pezzi con cui si scrive il numero del piano."""
from lib import *
from cantina import B,asse,pietra,slp,candela,arcopietre,R_
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,cassone,ripiani,fiamma,I_
def sposta(P,v): q=P.p[-1]; P.p[-1]=(q[0]+np.array(v,float),)+q[1:]
def cristallo(P,c,L,r,slot='iride',R=None,ol=True): P.add(muovi(tornio([(r*.75,0),(r,L*.18),(r*.82,L*.74),(.004,L)],6),I_ if R is None else R,c),slot,ol=ol)
def scheletro(P,c,k=1.,R=None,su=.0,saluta=True):
    """in piedi, alto 1,7"""
    def f(Q):
        for s in(-1,1): osso(Q,(s*.10,.84,0),(s*.13,.46,.05)); osso(Q,(s*.13,.46,.05),(s*.13,.06,0)); Q.add(sfera((s*.13,.04,.07),(.05,.035,.11),7,5),'osso')
        Q.add(muovi(toro((0,0,0),.13,.045,'y',14,6,sz=.62),None,(0,.88,0)),'osso'); Q.add(tubo([(0,.86,0),(0,1.40,-.02)],[.035,.035],6,4),'osso')
        for i in range(4): Q.add(toro((0,1.34-i*.095,.0),.175-.014*i,.020,'y',14,5,sz=.65),'osso')
        osso(Q,(-.20,1.36,0),(-.30,1.08,.06),.024); osso(Q,(-.30,1.08,.06),(-.22,.82,.16),.022)
        if saluta: osso(Q,(.20,1.36,0),(.42,1.20,.06),.024); osso(Q,(.42,1.20,.06),(.50,1.52,.10),.022); [Q.add(tubo([(.50,1.52,.10),(.50+t*.05,1.66,.12)],[.014,.008],5,3),'osso') for t in(-1,0,1)]
        else: osso(Q,(.20,1.36,0),(.30,1.08,.06),.024); osso(Q,(.30,1.08,.06),(.22,.82,.16),.022)
        cranio(Q,(0,1.60,.02),1.1,euler(0,0,.12))
    G(P,f,R,c,k)
# ============================================================ CRIPTA
def fregio_d():
    """teschio con le ali di pietra sulla lesena"""
    P=Pezzo('fregio'); pietra(P,(0,-.42,.14),(.86,.14,.40),'capelli')
    for s in(-1,1):
        for i in range(5): a=.25+i*.30; L=.95-i*.12; P.add(muovi(sfera((L*.5,0,0),(L*.5,.085,.05),8,5),euler(0,0,a),(.16,-.20+i*.03,.10)) if s>0 else muovi(sfera((-L*.5,0,0),(L*.5,.085,.05),8,5),euler(0,0,-a),(-.16,-.20+i*.03,.10)),'pelo')
    cranio(P,(0,0,.20),2.2); return P,1500
def sarcofago():
    """sarcofago col coperchio spostato e una mano che esce"""
    P=Pezzo('sarcofago'); pietra(P,(0,.12,0),(2.7,.24,1.10),'capelli'); pietra(P,(0,.55,0),(2.4,.66,.86),'pelo')
    for x in(-.80,0,.80): P.add(B((x,.55,.44),(.56,.46,.05),.02),'capelli'); P.add(B((x,.55,.475),(.07,.34,.03)),'pelo',ol=False); P.add(B((x,.62,.475),(.22,.07,.03)),'pelo',ol=False)
    P.add(B((0,.885,0),(2.2,.02,.66)),'scuro',ol=False); P.add(muovi(rumore(scatola((0,0,0),(2.55,.20,.95),.04,2),.012,3),euler(.05,.16,.03),(.16,1.0,-.12)),'pelo'); P.add(muovi(scatola((0,.12,0),(2.1,.08,.6),.03,2),euler(.05,.16,.03),(.16,1.0,-.12)),'capelli')
    P.add(muovi(sfera((0,0,0),(.62,.10,.16),12,6),euler(0,.16,.03),(.30,1.17,-.12)),'pelo'); P.add(sfera((-.55,1.20,-.02),(.17,.13,.15),10,7),'pelo')
    osso(P,(-.82,.80,.28),(-.90,1.18,.46),.030); [P.add(tubo([(-.90,1.18,.46),(-.98+k*.06,1.30,.52),(-1.0+k*.075,1.30,.62)],[.017,.014,.010],5,6),'osso') for k in range(4)]; return P,1900
def tombe():
    """lapidi storte, una con scritto RIP e un topo sopra"""
    P=Pezzo('tombe')
    def lap(x,h,w,a,z): pts=[(-w/2,0),(w/2,0),(w/2,h-w/2)]+[(math.cos(t)*w/2,h-w/2+math.sin(t)*w/2) for t in np.linspace(.25,PI-.25,7)]+[(-w/2,h-w/2)]; P.add(muovi(rumore(piastra(pts,.20,.025,'xy'),.012,3,int(x*9)),euler(-.06,0,a),(x,0,z)),'pelo')
    lap(-.95,1.15,.78,.08,0); lap(.05,1.45,.92,-.05,-.05); lap(1.05,.95,.72,-.14,.08)
    def L(x,y,w,h,a=0): P.add(muovi(B((0,0,0),(w,h,.02),.002),euler(0,0,a),(.12+x,y,.10)),'scuro',ol=False)
    L(-.24,.92,.045,.28); L(-.17,1.04,.12,.04); L(-.17,.93,.12,.04); L(-.115,.985,.04,.10); L(-.15,.84,.04,.17,.6); L(0,.92,.045,.28); L(.14,.92,.045,.28); L(.21,1.04,.12,.04); L(.21,.93,.12,.04); L(.265,.985,.04,.10); L(0,.66,.42,.03)
    P.add(B((-.90,.70,.125),(.06,.40,.03)),'capelli',ol=False); P.add(B((-.90,.78,.125),(.26,.06,.03)),'capelli',ol=False)
    P.add(rumore(sfera((0,.0,.38),(1.5,.14,.40),16,5),.04,4),'cuoio'); 
    for i in range(9): x=-1.3+i*.33; cil(P,(x,.06,.30+.2*(i%2)),(x+.05,.26,.30+.2*(i%2)),.018,'stoffa2',4,.004,ol=False)
    P.add(rumore(sfera((1.02,1.02,.06),(.15,.09,.09),9,6),.01,8),'cuoio2'); pal(P,(1.17,1.06,.08),.065,'cuoio2',7); [pal(P,(1.15,1.12,.08+s*.045),(.03,.03,.012),'bocca',6,False) for s in(-1,1)]; P.add(tubo([(.88,1.0,.06),(.78,.92,.12),(.76,.78,.14)],[.014,.010,.005],5,8),'bocca'); return P,2000
def loculi():
    """muro di loculi: teschi, urne e un paio d'occhi"""
    P=Pezzo('loculi'); w,h=2.7,2.6; P.add(B((0,h/2,.03),(w,h,.05)),'scuro',ol=False)
    for i in range(4): pietra(P,(-w/2+i*w/3,h/2,.20),(.20,h+.1,.42),'pelo' if i%2 else 'capelli')
    for y in(.06,.90,1.74,2.60): pietra(P,(0,y,.21),(w+.24,.16,.46),'capelli' if y<.1 or y>2 else 'pelo')
    for i in range(3):
        for j in range(3):
            x=-w/2+(i+.5)*w/3; y=.15+j*.84
            if (i+j)%3==0: [cranio(P,(x+dx,y+dy,.26),1.08,euler(0,dx,0)) for dx,dy in((-.19,.14),(.19,.14),(0,.40))]
            elif (i+j)%3==1: P.add(tornio([(.10,0),(.20,.16),(.21,.28),(.10,.40),(.12,.46),(.01,.52)],14,c=(x,y,.24)),'iride' if j else 'pelle'); P.add(toro((x,y+.28,.24),.205,.018,'y',16,4),'oro')
            elif j==2: [pal(P,(x+s*.09,y+.34,.12),(.045,.055,.02),'gemma',7,False) for s in(-1,1)]
            else: candela(P,(x-.12,y,.26),.24,.055); fiamma(P,(x-.12,y+.27,.26)); osso(P,(x+.02,y+.05,.20),(x+.28,y+.07,.32),.03)
    return P,4200
def bara():
    """bara in piedi, aperta, con l'inquilino che saluta"""
    P=Pezzo('bara'); q=[(-.36,0),(.36,0),(.62,1.55),(.36,2.15),(-.36,2.15),(-.62,1.55)]; R=euler(-.08,0,0)
    P.add(muovi(piastra([(a*1.12,b*1.03-.03) for a,b in q],.12,.02,'xy'),R,(0,0,.06)),'cuoio'); P.add(muovi(piastra(q,.03,.005,'xy'),R,(0,0,.135)),'stoffa',ol=False)
    for i in range(6): a,b=np.array(q[i]),np.array(q[(i+1)%6]); m=(a+b)/2; d=b-a; P.add(muovi(scatola((0,0,0),(np.linalg.norm(d)+.08,.09,.42),.012,1),R@euler(0,0,math.atan2(d[1],d[0])),tuple(R@np.array((m[0]*1.05,m[1]*1.02,.30)))),'cuoio2')
    scheletro(P,(0,.08,.30),1.05); P.add(muovi(piastra([(a*1.12,b) for a,b in q],.09,.02,'xy'),euler(-.14,.15,.10),(1.25,0,.10)),'cuoio2'); P.add(muovi(B((0,1.35,.06),(.10,.80,.03)),euler(-.14,.15,.10),(1.25,0,.10)),'oro',ol=False); P.add(muovi(B((0,1.50,.06),(.42,.10,.03)),euler(-.14,.15,.10),(1.25,0,.10)),'oro',ol=False); return P,3600
def monaco_():
    """statua incappucciata con la lanterna"""
    P=Pezzo('statua'); pietra(P,(0,.18,0),(1.1,.36,.95),'capelli'); pietra(P,(0,.42,0),(.88,.14,.76),'pelo')
    P.add(rumore(tornio([(.42,.48),(.36,.9),(.30,1.5),(.33,1.85),(.20,2.05)],16,sz=.82),.015,4),'pelo'); P.add(rumore(sfera((0,2.20,.0),(.27,.32,.29),14,10),.012,5),'pelo'); P.add(sfera((0,2.16,.16),(.18,.22,.16),12,8),'scuro',ol=False); [pal(P,(s*.065,2.18,.315),(.026,.030,.012),'gemma',6,False) for s in(-1,1)]
    for s in(-1,1): P.add(tubo([(s*.30,1.80,0),(s*.44,1.45,.12),(s*.24,1.30,.40)],[.13,.13,.12],9,8),'pelo')
    for a in(-.5,0,.5): P.add(tubo([(math.sin(a)*.30,1.4,math.cos(a)*.26),(math.sin(a)*.42,.52,math.cos(a)*.36)],[.03,.045],6,4),'capelli',ol=False)
    P.add(tornio([(.10,.0),(.13,.03),(.10,.05)],8,c=(.24,.88,.46)),'acciaio2'); P.add(tornio([(.085,.05),(.085,.28)],8,c=(.24,.88,.46)),'gemma',ol=False); P.add(tornio([(.13,.28),(.02,.40)],8,c=(.24,.88,.46)),'acciaio2'); return P,1700
def candelabro_d():
    """candelabro alto con le candele che colano"""
    P=Pezzo('candelabro'); P.add(tornio([(.32,0),(.30,.05),(.09,.14),(.045,.3),(.06,.8),(.04,1.1),(.05,1.75)],12),'acciaio2')
    for x,y in((-.52,1.72),(-.27,1.60),(0,1.86),(.27,1.60),(.52,1.72)):
        if x: P.add(tubo([(0,1.35,0),(x*.6,1.32,0),(x,y-.16,0),(x,y,0)],[.026]*4,6,10),'acciaio2')
        P.add(tornio([(.03,0),(.10,.04),(.02,.05)],10,c=(x,y,0)),'acciaio2'); candela(P,(x,y+.04,0),.24,.05); fiamma(P,(x,y+.31,0),1.2)
    return P,1500
def tela():
    """ragnatela grande col ragno che dondola: angolo in alto a sinistra"""
    P=Pezzo('tela'); A=[-PI/2*i/6 for i in range(7)]
    for a in A: cil(P,(0,0,0),(math.cos(a)*2.3,math.sin(a)*2.3,.02),.011,'lana',4,ol=False)
    for r in(.6,1.05,1.5,1.95):
        for i in range(6): a,b=A[i],A[i+1]; m=(a+b)/2; P.add(tubo([(math.cos(a)*r,math.sin(a)*r,.02),(math.cos(m)*r*.90,math.sin(m)*r*.90,.02),(math.cos(b)*r,math.sin(b)*r,.02)],[.010]*3,4,5),'lana',ol=False)
    cil(P,(1.2,-1.0,.05),(1.2,-1.9,.10),.008,'lana',4,ol=False); pal(P,(1.2,-2.0,.10),(.15,.17,.15),'scuro',10); pal(P,(1.2,-2.17,.12),.09,'scuro',8); [pal(P,(1.2+s*.035,-2.18,.20),.022,'gemma',5,False) for s in(-1,1)]
    for s in(-1,1): [P.add(tubo([(1.2+s*.1,-2.0-k*.05,.1),(1.2+s*.30,-1.88-k*.08,.12),(1.2+s*.38,-2.10-k*.10,.12)],[.014]*3,4,6),'scuro',ol=False) for k in range(4)]
    return P,1900
def n_lapide():
    P=Pezzo('n_lapide'); w=.42; pts=[(-w/2,-.28),(w/2,-.28),(w/2,.08)]+[(math.cos(t)*w/2,.08+math.sin(t)*w/2) for t in np.linspace(.3,PI-.3,6)]+[(-w/2,.08)]; P.add(piastra(pts,.16,.02,'xy'),'pelo'); sposta(P,(0,0,.08)); P.add(B((0,.0,.17),(.05,.30,.02)),'scuro',ol=False); P.add(B((0,.06,.17),(.18,.05,.02)),'scuro',ol=False); return P,160
def n_tibia():
    """osso lungo .9 lungo x"""
    P=Pezzo('n_tibia'); P.add(tubo([(-.40,0,.10),(0,.015,.12),(.40,0,.10)],[.085,.055,.085],8,8),'osso'); [P.add(sfera((s*.415,y,.10),(.075,.070,.075),8,6),'osso') for s in(-1,1) for y in(-.06,.065)]; return P,280
def n_cranio():
    P=Pezzo('n_cranio'); cranio(P,(0,-.02,.14),1.75); return P,700
def n_occhi():
    """un paio d'occhi che guardano dal buio"""
    P=Pezzo('n_occhi'); pal(P,(0,0,.03),(.27,.20,.05),'scuro',12,False); [pal(P,(s*.10,0,.085),(.075,.095,.03),'gemma',9,False) for s in(-1,1)]; [pal(P,(s*.085,-.01,.115),(.022,.05,.012),'scuro',6,False) for s in(-1,1)]; return P,300
Z_CRIPTA=dict(fregio=fregio_d,sarcofago=sarcofago,tombe=tombe,loculi=loculi,bara=bara,statua=monaco_,candelabro=candelabro_d,tela=tela,n_lapide=n_lapide,n_tibia=n_tibia,n_cranio=n_cranio,n_occhi=n_occhi)
PAL_Z_CRIPTA=dict(pelo=0x7c788c,capelli=0x55506a,cuoio=0x382634,cuoio2=0x5e4048,osso=0xe4dac0,lana=0xd8d4e4,oro=0xb89a5a,stoffa=0x5a2a7a,stoffa2=0x4a7a5a,iride=0x4a4a9a,bocca=0xc88a9a,pelle=0x9a6a5a,acciaio2=0x343244,gemma=0xb46aff,scuro=0x100d18)
# ============================================================ FUCINA
def fregio_e():
    """bocca di drago di ferro che cola metallo fuso"""
    P=Pezzo('fregio'); P.add(rumore(sfera((0,0,.14),(.40,.34,.26),14,9),.02,5),'acciaio2'); P.add(rumore(sfera((0,-.10,.36),(.24,.18,.22),12,8),.01,5),'acciaio2'); P.add(sfera((0,-.20,.44),(.17,.09,.14),10,6),'scuro',ol=False)
    for s in(-1,1): P.add(tubo([(s*.26,.20,.12),(s*.50,.42,.10),(s*.48,.72,.14)],[.10,.07,.01],8,8),'acciaio'); pal(P,(s*.17,.09,.36),(.065,.045,.03),'gemma',8,False); pal(P,(s*.08,-.02,.56),(.03,.025,.02),'scuro',5,False); [P.add(tornio([(.028,0),(.002,-.11)],5,c=(s*(.05+.07*k),-.14,.53-.03*k)),'osso') for k in range(2)]
    P.add(tubo([(0,-.20,.44),(0,-.45,.50),(.02,-1.0,.44),(0,-1.55,.42)],[.07,.055,.045,.02],8,12),'gemma',ol=False); return P,1400
def fornacione():
    """fornace a bocca larga, con la faccia, che divora carbone"""
    P=Pezzo('fornacione')
    for k in range(7):
        n=5; w=3.0-max(0,k-4)*.55; 
        for i in range(n):
            x=(i-(n-1)/2)*w/n+(.0 if k%2 else .06)
            if k<3 and abs(x)<.95: continue
            pietra(P,(x,.22+k*.42,.50),(w/n-.03,.40,1.0-max(0,k-4)*.12),slp(),.02)
    P.add(B((0,.72,.35),(2.0,1.4,.3)),'scuro',ol=False); arcopietre(P,0,.72,.98,.90,.72,.30,.22,11)
    P.add(rumore(sfera((0,.18,.70),(.84,.34,.30),16,7),.08,5),'gemma',ol=False); [P.add(tornio([(.12,0),(.16,.16),(.08,.42),(.004,.68)],7,c=(x,.30,.62)),'gemma',ol=False) for x in(-.5,-.15,.25,.55)]
    for s in(-1,1): P.add(muovi(piastra([(-.24,-.05),(.24,.10),(.20,.20),(-.22,.12)],.05,.006,'xy'),np.diag([s,1.,1.]) if s>0 else I_,(s*.50,1.78,1.02)) if s>0 else muovi(piastra([(-.24,.10),(.24,-.05),(.22,.12),(-.20,.20)],.05,.006,'xy'),I_,(-.50,1.78,1.02)),'gemma',ol=False)
    for i in range(9): x=-.72+i*.18; P.add(tornio([(.05,0),(.003,-.18)],5,c=(x,.72+math.sqrt(max(0,1-(x/.9)**2))*.62,1.02)),'capelli')
    P.add(tornio([(.62,2.95),(.42,3.3),(.36,4.2),(.46,4.25),(.46,4.4)],14,c=(0,0,.45)),'acciaio2'); [P.add(toro((0,y,.45),r,.035,'y',18,5),'acciaio') for y,r in((3.3,.43),(3.8,.40))]; return P,3600
def incudinona():
    """incudine gigante col martello piantato e la spada rovente sopra"""
    P=Pezzo('incudinona'); P.add(rumore(tornio([(.62,0),(.54,.10),(.52,.60),(.50,.64)],16),.02,4),'cuoio'); [P.add(toro((0,y,0),.545,.03,'y',22,4),'acciaio2') for y in(.18,.50)]
    P.add(B((0,.74,0),(.92,.20,.56),.04),'acciaio2'); P.add(B((0,.94,0),(.54,.24,.36),.05),'acciaio2'); P.add(B((-.05,1.18,0),(1.30,.26,.52),.04),'acciaio'); P.add(muovi(tornio([(.24,0),(.20,.30),(.02,.66)],12,sz=.95),euler(0,0,-PI/2),(.58,1.16,0)),'acciaio')
    P.add(piastra([(-.9,-.055),(.35,-.055),(.52,0),(.35,.055),(-.9,.055)],.05,.012,'xy'),'gemma',ol=False); q=P.p[-1]; P.p[-1]=(np.c_[q[0][:,0]+.10,q[0][:,2]+1.35,-q[0][:,1]+.05],q[1])+q[2:]; cil(P,(-.80,1.35,.05),(-1.10,1.35,.05),.04,'cuoio2')
    cil(P,(.22,1.40,-.12),(.55,2.35,-.20),.045,'cuoio2'); P.add(muovi(B((0,0,0),(.62,.30,.32),.04),euler(0,0,-.33),(.24,1.52,-.12)),'acciaio2')
    for i in range(10): a=.4+i*.25; r=.5+.4*R_.random(); pal(P,(.25+math.cos(a)*r,1.40+math.sin(a)*r*.7,.18),.022,'gemma',5,False)
    return P,1700
def colata():
    """cascata di lava dal muro nella vasca di pietra"""
    P=Pezzo('colata'); arcopietre(P,0,3.0,.18,.55,.52,.40,.30,9); [pietra(P,(s*.70,2.80,.18),(.32,.42,.40),slp()) for s in(-1,1)]; pietra(P,(0,2.55,.22),(1.5,.16,.50),'capelli'); P.add(B((0,2.95,.04),(1.0,.8,.05)),'scuro',ol=False)
    w=rumore(tubo([(0,3.02,.18),(0,2.88,.44),(.02,2.3,.52),(-.02,1.4,.54),(0,.55,.56)],[.34,.36,.30,.33,.42],12,20,flat=.45),.05,3); P.add(w,'gemma',ol=False)
    for i in range(12): a=PI+PI*i/11; pietra(P,(math.cos(a)*1.25,.32,.10-math.sin(a)*.95),(.42,.62,.34),slp(),.03,.04,euler(0,-a+PI/2,0))
    P.add(rumore(tornio([(1.16,.44),(.01,.47)],22,c=(0,0,.12),sz=.82),.03,5),'gemma',ol=False); [pal(P,(x,.50,z),(r,.05,r*.8),'stoffa',8,False) for x,z,r in((-.62,.42,.17),(.55,.55,.20),(.12,.82,.13),(-.2,.78,.09))]; return P,2400
def mantice_():
    """mantice a pedale grande"""
    P=Pezzo('mantice'); 
    for s in(-1,1): cil(P,(-.55+s*.0,0,s*.42),(-.25,1.55,s*.36),.055,'cuoio'); cil(P,(.25,0,s*.42),(-.25,1.55,s*.36),.055,'cuoio')
    cil(P,(-.25,1.50,-.46),(-.25,1.50,.46),.05,'acciaio2'); q=lambda y,k:muovi(piastra([(-.80*k,-.36*k),(-.55*k,-.44*k),(.45,-.14),(.62,0),(.45,.14),(-.55*k,.44*k),(-.80*k,.36*k)],.07,.012,'xy'),euler(-PI/2,0,0)@I_,(0,y,0))
    P.add(muovi(q(0,1),euler(0,0,-.22),(0,1.18,0)),'cuoio2'); P.add(muovi(q(0,1),euler(0,0,.16),(0,.72,0)),'cuoio2')
    for i in range(3): P.add(muovi(q(0,.94),euler(0,0,.08-.10*i),(-.02,.83+i*.115,0)),'stoffa')
    cil(P,(.50,.93,0),(1.15,.93,0),.085,'acciaio2',9,.05); P.add(muovi(sfera((0,0,0),(.16,.12,.12),8,5),None,(1.30,.95,0)),'gemma',ol=False); cil(P,(-.80,1.36,0),(-1.15,1.62,0),.035,'cuoio2'); return P,1300
def stampi():
    """lingotti accatastati, due ancora roventi"""
    P=Pezzo('stampi')
    def lin(x,y,z,s,a=0): P.add(muovi(tornio([(.0,0)],4),None) if False else muovi((np.array([(-.30,0,-.13),(.30,0,-.13),(.30,0,.13),(-.30,0,.13),(-.24,.16,-.08),(.24,.16,-.08),(.24,.16,.08),(-.24,.16,.08)],float),[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]),euler(0,a,0),(x,y,z)),s,ol=s!='gemma')
    for i in range(4): lin(-.96+i*.64,0,0,('oro','acciaio','oro','acciaio')[i]); lin(-.96+i*.64,0,.32,('acciaio','oro','acciaio','gemma')[i])
    for i in range(3): lin(-.64+i*.64,.165,.16,('oro','acciaio','oro')[i],.06*(i-1))
    lin(-.30,.33,.16,'acciaio',.1); lin(.32,.33,.16,'gemma',-.1); lin(0,.495,.16,'oro',.2); return P,700
def attrezzi_e():
    """rastrelliera a muro di martelli, tenaglie e lime"""
    P=Pezzo('attrezzi'); asse(P,(0,1.30,.06),(2.7,.18,.12),'cuoio'); asse(P,(0,.30,.06),(2.7,.14,.10),'cuoio')
    for i,x in enumerate((-1.1,-.62,.62,1.1)): cil(P,(x,1.36,.18),(x,.30,.18),.035,'cuoio2'); P.add(B((x,1.42,.18),(.34,.22,.20) if i%2 else (.24,.30,.22),.03),'acciaio2' if i%2 else 'acciaio')
    for x in(-.15,.25): [P.add(tubo([(x+s*.02,1.42,.18),(x-s*.11,1.18,.18),(x+s*.02,1.0,.18),(x+s*.10,.42,.18)],[.022,.026,.026,.022],6,12),'acciaio2') for s in(-1,1)]; pal(P,(x,1.0,.20),.045,'acciaio',7)
    return P,1000
def calderone_e():
    """crogiolo appeso alle catene, pieno di metallo fuso: si appende dall'origine"""
    P=Pezzo('crogiolo'); [catena(P,(s*.05,0,0),(s*.52,-1.65,0),14,.065) for s in(-1,1)]; P.add(toro((0,-1.72,0),.58,.055,'y',24,6),'acciaio'); P.add(tornio([(.56,-1.70),(.60,-1.95),(.50,-2.35),(.28,-2.62),(.01,-2.68)],20),'acciaio2'); P.add(tornio([(.54,-1.74),(.01,-1.72)],20,tappi=False),'gemma',ol=False); P.add(tubo([(.50,-1.76,.16),(.62,-1.95,.20),(.60,-2.30,.20)],[.05,.045,.02],7,8),'gemma',ol=False); [P.add(toro((s*.58,-1.80,0),.10,.03,'z',12,5),'acciaio') for s in(-1,1)]; return P,1500
def spegnitoio():
    """tinozza d'acqua con le spade a raffreddare"""
    P=Pezzo('tinozza')
    for i in range(16): a=TAU*i/16; P.add(muovi(scatola((0,0,0),(.255,.74,.06),.012,1),euler(0,a,0)@euler(.06,0,0),(math.sin(a)*.62,.38,math.cos(a)*.62)),'cuoio2' if i%4 else 'cuoio',ol=i%2==0)
    [P.add(tornio([(r-.01,y-.04),(r+.03,y-.04),(r+.03,y+.04),(r-.01,y+.04)],22,tappi=False),'acciaio2') for y,r in((.18,.635),(.58,.66))]; P.add(tornio([(.60,.62),(.01,.63)],18),'iride',ol=False)
    from zone_a import spada
    for x,a in((-.25,.25),(.08,-.10),(.32,-.35)): G(P,lambda Q:spada(Q,1.0,.13),euler(0,0,PI+a),(x-a*.9,1.32,.0))
    [pal(P,(math.cos(i*2.4)*.34,.72+.12*(i%4),math.sin(i*2.4)*.3),.05+.02*(i%3),'bianco',6,False) for i in range(7)]; return P,2400
def n_ferro():
    """ferro di cavallo"""
    P=Pezzo('n_ferro'); P.add(tubo([(math.cos(a)*(.21-.03*(a<0 or a>PI)),.04+math.sin(a)*.23,.05) for a in np.linspace(-.95,PI+.95,13)],[.062]*13,7,18,flat=.75),'acciaio'); [pal(P,(math.cos(a)*.21,.04+math.sin(a)*.23,.10),.024,'scuro',5,False) for a in np.linspace(-.5,PI+.5,6)]; return P,330
def n_lingotto():
    """lingotto rovente lungo .6 lungo x"""
    P=Pezzo('n_lingotto'); W=np.array([(-.31,-.13,0),(.31,-.13,0),(.31,.13,0),(-.31,.13,0),(-.25,-.08,.16),(.25,-.08,.16),(.25,.08,.16),(-.25,.08,.16)],float); F=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; P.add((W,F),'oro'); P.add(B((0,0,.165),(.30,.06,.01),.002),'cuoio2',ol=False); return P,60
def n_barra():
    """barra rovente lunga 1 lungo x, con gli anelli di ferro"""
    P=Pezzo('n_barra'); P.add(tubo([(-.5,0,.10),(.5,0,.10)],[.085,.085],8,2),'gemma',ol=True); [P.add(toro((x,0,.10),.095,.028,'x',12,5),'acciaio2') for x in(-.42,.42)]; return P,200
def n_ruota():
    """ruota dentata"""
    P=Pezzo('n_ruota'); P.add(tornio([(.10,0),(.22,0),(.22,.12),(.10,.12),(.10,0)],18,asse='z',tappi=False),'acciaio'); [P.add(muovi(B((0,.25,.06),(.09,.10,.11),.012),euler(0,0,TAU*i/8)),'acciaio',ol=i%2==0) for i in range(8)]; P.add(toro((0,0,.06),.10,.025,'z',12,4),'oro'); return P,320
Z_FUCINA=dict(fregio=fregio_e,fornacione=fornacione,incudinona=incudinona,colata=colata,mantice=mantice_,stampi=stampi,attrezzi=attrezzi_e,crogiolo=calderone_e,tinozza=spegnitoio,n_ferro=n_ferro,n_lingotto=n_lingotto,n_barra=n_barra,n_ruota=n_ruota)
PAL_Z_FUCINA=dict(pelo=0x7a5f54,capelli=0x56423c,cuoio=0x4a2c1c,cuoio2=0x80502c,acciaio=0x8a8c96,acciaio2=0x44424c,oro=0xe0a03c,stoffa=0xa83a1c,iride=0x3a7aa0,osso=0xe0d0b0,bianco=0xd8e4ec,gemma=0xff7a1e,scuro=0x140c0a)
# ============================================================ GHIACCIAIA
def fregio_f():
    """ghiaccioli e neve sul capitello"""
    P=Pezzo('fregio'); P.add(rumore(sfera((0,.10,.14),(.66,.14,.34),14,7),.04,5),'bianco')
    for i in range(9): x=-.52+i*.13; L=.35+.75*((i*.618+.3)%1); P.add(tornio([(.075,.06),(.055,-L*.4),(.004,-L)],6,c=(x,0,.26+.05*(i%2))),'iride')
    return P,700
def blocco():
    """blocco di ghiaccio con uno scheletro surgelato dentro"""
    P=Pezzo('blocco'); scheletro(P,(0,.12,.36),1.0); P.add(rumore(scatola((0,1.05,-.05),(1.5,2.1,.55),.06,2),.02,2),'iride'); 
    for a,b in(((-.78,.03,.62),(-.78,2.12,.62)),((.78,.03,.62),(.78,2.12,.62)),((-.78,2.12,.62),(.78,2.12,.62)),((-.78,.03,.62),(.78,.03,.62)),((-.78,2.12,.62),(-.74,2.10,.1)),((.78,2.12,.62),(.74,2.10,.1))): cil(P,a,b,.045,'bianco',5)
    for x,y,l in((-.45,1.75,.42),(-.30,1.62,.25),(.50,.62,.34)): cil(P,(x,y,.66),(x+l*.6,y-l,.66),.016,'bianco',4,ol=False)
    P.add(rumore(sfera((0,.0,.3),(1.15,.16,.6),14,5),.05,4),'bianco'); P.add(rumore(sfera((.05,2.14,.2),(.72,.13,.42),12,6),.04,5),'bianco'); return P,2600
def cristalli():
    """grappolo di cristalli azzurri che brillano"""
    P=Pezzo('cristalli')
    for x,z,L,r,a,s in((0,0,2.1,.30,.05,'iride'),(-.42,.12,1.45,.24,.35,'iride'),(.45,.08,1.6,.25,-.32,'gemma'),(-.80,.22,.85,.18,.6,'gemma'),(.85,.20,.95,.19,-.55,'iride'),(.15,.38,.75,.16,-.12,'bianco'),(-.25,.42,.55,.13,.25,'gemma')): cristallo(P,(x,0,z),L,r,s,euler(.10,0,a))
    P.add(rumore(sfera((0,0,.2),(1.2,.15,.6),14,5),.05,4),'bianco'); return P,700
def cascata():
    """cascata gelata sul muro"""
    P=Pezzo('cascata')
    for i in range(13): x=-1.15+i*.19; L=3.4-1.7*((i*.618)%1)*(1 if i%2 else .35); r=.11+.05*((i*.38)%1); P.add(rumore(tornio([(r*1.25,3.6),(r*1.1,3.6-L*.35),(r*.75,3.6-L*.7),(.01,3.6-L)],7,c=(x,0,.14+.08*(i%3))),.012,4,i),'iride' if i%3 else 'gemma')
    for i in range(8): x=-1.1+i*.31; L=.5+.6*((i*.41)%1); P.add(tornio([(.17,0),(.11,L*.5),(.01,L)],7,c=(x,0,.26+.1*(i%2))),'iride' if i%2 else 'bianco')
    P.add(rumore(sfera((0,3.62,.16),(1.42,.22,.34),16,7),.05,4),'bianco'); P.add(rumore(sfera((0,.0,.3),(1.6,.18,.55),16,5),.05,4),'bianco'); return P,2000
def pupazzo():
    """pupazzo di neve con l'elmo in testa"""
    P=Pezzo('pupazzo'); [P.add(rumore(sfera(c,(r,r*.92,r*.95),18,12),.02,4,i),'bianco') for i,(c,r) in enumerate((((0,.48,0),.56),((0,1.18,0),.41),((0,1.76,0),.30)))]
    P.add(muovi(tornio([(.055,0),(.003,.38)],7),euler(PI/2,0,0),(0,1.76,.27)),'pelle'); [pal(P,(s*.11,1.86,.265),.036,'scuro',7,False) for s in(-1,1)]; [pal(P,(-.12+i*.06,1.63-.03*math.sin(PI*i/4),.27),.020,'scuro',5,False) for i in range(5)]; [pal(P,(0,1.02+i*.17,.39),.035,'scuro',6,False) for i in range(3)]
    P.add(toro((0,1.50,0),.27,.075,'y',18,6),'stoffa'); P.add(tubo([(.18,1.48,.20),(.24,1.20,.40),(.22,.95,.42)],[.075,.08,.07],7,7,flat=.4),'stoffa')
    for s in(-1,1): P.add(tubo([(s*.36,1.24,0),(s*.72,1.48,.05),(s*.92,1.42 if s>0 else 1.78,.08)],[.03,.024,.014],5,7),'cuoio'); cil(P,(s*.72,1.48,.05),(s*.86,1.66,.12),.014,'cuoio',4)
    P.add(tornio([(.30,1.93),(.31,2.0),(.24,2.16),(.06,2.26),(.01,2.27)],16),'acciaio'); [P.add(tubo([(s*.24,2.06,0),(s*.46,2.14,0),(s*.50,2.40,0)],[.07,.055,.005],7,8),'osso') for s in(-1,1)]; return P,2200
def pinguini():
    """tre pinguini in riunione, uno con la sciarpa"""
    P=Pezzo('pinguini')
    def pin(c,k,sc,a,g=0):
        def f(Q):
            Q.add(sfera((0,.44,0),(.29,.42,.27),14,10),'scuro'); Q.add(sfera((0,.40,.09),(.22,.34,.20),12,9),'bianco',ol=False); Q.add(sfera((0,.90,.02),(.20,.19,.19),12,9),'scuro'); [Q.add(sfera((s*.075,.90,.13),(.085,.10,.08),9,6),'bianco',ol=False) for s in(-1,1)]; [pal(Q,(s*.075,.925,.205),.028,'scuro',6,False) for s in(-1,1)]
            Q.add(muovi(tornio([(.055,0),(.004,.16)],6),euler(PI/2+.1,0,0),(0,.86,.19)),'stoffa3')
            for s in(-1,1): Q.add(muovi(sfera((0,-.20,0),(.06,.24,.12),8,6),euler(0,0,s*(.35+g*(s>0))),(s*.26,.66,0)),'scuro'); Q.add(sfera((s*.12,.02,.12),(.10,.035,.15),7,5),'stoffa3')
            if sc: Q.add(toro((0,.74,.02),.19,.055,'y',16,6),sc); Q.add(tubo([(.12,.72,.18),(.16,.50,.28)],[.055,.05],6,4,flat=.5),sc)
        G(P,f,euler(0,a,0),c,k)
    pin((-.62,0,0),1.05,'stoffa',.35); pin((.08,0,-.08),1.2,None,0,1.6); pin((.72,0,.12),.75,'oro',-.5); return P,2600
def slitta():
    """slitta coi pacchi legati"""
    P=Pezzo('slitta')
    for s in(-1,1): P.add(tubo([(-1.05,.06,s*.32),(.75,.06,s*.32),(1.10,.22,s*.32),(1.10,.50,s*.32),(.92,.55,s*.32)],[.035]*5,6,18),'cuoio'); [cil(P,(x,.06,s*.32),(x,.36,s*.30),.03,'cuoio',5) for x in(-.8,0,.62)]
    for k in range(4): asse(P,(-.08,.39,-.27+k*.18),(1.85,.05,.16),'cuoio2')
    P.add(B((-.55,.68,0),(.72,.52,.56),.03),'stoffa'); P.add(B((-.55,.68,0),(.12,.54,.58),.02),'oro',ol=False); P.add(B((.18,.62,.02),(.56,.40,.50),.03),'stoffa2'); P.add(B((.18,.62,.02),(.58,.09,.52),.02),'bianco',ol=False); P.add(B((-.25,1.05,-.04),(.44,.26,.40),.03),'iride'); [P.add(muovi(toro((0,0,0),.10,.03,'z',10,5,sx=1.3),euler(0,0,s*.5),(-.55+s*.13,.99,.05)),'oro') for s in(-1,1)]; P.add(rumore(sfera((0,0,0),(1.4,.08,.6),14,4),.04,4),'bianco',ol=False); return P,1500
def pesci():
    """pesci appesi a gelare e un secchiello"""
    P=Pezzo('pesci'); [cil(P,(s*1.0,0,-.1),(s*1.0,1.95,-.1),.055,'cuoio') for s in(-1,1)]; cil(P,(-1.15,1.85,-.1),(1.15,1.85,-.1),.05,'cuoio2')
    def pe(x,L,s): cil(P,(x,1.85,-.1),(x,1.70,-.08),.01,'lana',4,ol=False); P.add(sfera((x,1.70-L*.5,-.06),(L*.19,L*.5,L*.12),10,8),s); P.add(piastra([(x-.02,1.70-L*.94),(x+.02,1.70-L*.94),(x+L*.22,1.70-L*1.22),(x,1.70-L*1.12),(x-L*.22,1.70-L*1.22)],.04,.008,'xy'),s); sposta(P,(0,0,-.06)); pal(P,(x+L*.07,1.70-L*.16,.0),.03,'bianco',6,False); pal(P,(x+L*.07,1.70-L*.16,.025),.016,'scuro',5,False)
    pe(-.70,.82,'iride'); pe(-.22,.62,'acciaio'); pe(.22,.95,'pelle'); pe(.70,.66,'iride'); P.add(tornio([(.19,0),(.26,.36),(.23,.36),(.17,.06)],14,c=(.1,0,.35)),'acciaio2'); [P.add(muovi(sfera((0,0,0),(.05,.20,.035),7,6),euler(0,0,a),(.1+a*.2,.42,.35)),'acciaio') for a in(-.4,.1,.5)]; return P,1500
def neve():
    """cumulo di neve con la pala e le palle pronte"""
    P=Pezzo('neve'); P.add(rumore(sfera((-.2,0,-.05),(1.2,.95,.65),20,11),.09,2.4,4),'bianco'); P.add(rumore(sfera((.85,0,.05),(.65,.45,.45),14,8),.06,3,2),'bianco'); cil(P,(-.10,.75,.25),(.42,1.95,.02),.032,'cuoio2'); P.add(muovi(piastra([(-.17,0),(.17,0),(.19,.34),(.0,.42),(-.19,.34)],.03,.006,'xy',bomb=.03),euler(-.2,0,2.73),(-.06,.86,.26)),'acciaio2'); [pal(P,(1.25+dx,.12+dy,.42+dz),.13,'bianco',9) for dx,dy,dz in((-.14,0,0),(.14,0,0),(0,0,.22),(0,.20,.07))]; return P,1700
def stalattiti():
    """grappolo di ghiaccioli dal soffitto: origine in alto"""
    P=Pezzo('stalattiti'); [P.add(rumore(tornio([(r*1.3,.1),(r,-L*.3),(r*.5,-L*.72),(.005,-L)],7,c=(x,0,z)),.012,4),s) for x,z,L,r,s in((0,0,2.3,.20,'iride'),(-.36,.08,1.5,.15,'gemma'),(.38,-.04,1.75,.16,'iride'),(-.68,-.05,.9,.11,'iride'),(.72,.06,1.05,.12,'gemma'),(.16,.2,.8,.10,'bianco'))]; return P,500
def n_cubo():
    P=Pezzo('n_cubo'); P.add(muovi(scatola((0,0,0),(.36,.36,.26),.045,2),euler(0,0,.12),(0,0,.14)),'iride'); P.add(muovi(B((0,0,0),(.04,.17,.012),.004),euler(0,0,.12),(-.11,.06,.275)),'bianco',ol=False); P.add(muovi(B((0,0,0),(.04,.05,.012),.004),euler(0,0,.12),(-.09,-.08,.275)),'bianco',ol=False); return P,180
def n_ghiaccio():
    """scheggia di ghiaccio lunga 1 lungo x"""
    P=Pezzo('n_ghiaccio'); P.add(muovi(tornio([(.07,-.5),(.13,-.32),(.12,.28),(.02,.5)],6),euler(0,0,PI/2),(0,0,.12)),'iride'); P.add(B((0,.04,.24),(.46,.03,.012),.004),'bianco',ol=False); return P,130
def n_fiocco():
    P=Pezzo('n_fiocco')
    for i in range(6):
        a=TAU*i/6+.26; d=np.array((math.cos(a),math.sin(a),0)); P.add(tubo([(0,0,.07),tuple(d*.30+np.array((0,0,.07)))],[.042,.034],6,2),'bianco')
        for s in(-1,1): b=a+s*.85; p=d*.18; P.add(tubo([(p[0],p[1],.07),(p[0]+math.cos(b)*.12,p[1]+math.sin(b)*.12,.07)],[.030,.022],5,2),'bianco')
    pal(P,(0,0,.08),.065,'gemma',7,False); return P,420
def n_pesce():
    """pesce surgelato lungo .8 lungo x"""
    P=Pezzo('n_pesce'); P.add(sfera((-.06,0,.10),(.30,.15,.09),12,8),'pelle'); P.add(piastra([(.20,.0),(.40,.17),(.34,0),(.40,-.17)],.06,.01,'xy'),'pelle'); sposta(P,(0,0,.10)); pal(P,(-.24,.04,.18),.032,'bianco',6,False); pal(P,(-.245,.04,.205),.017,'scuro',5,False); P.add(sfera((-.02,-.07,.155),(.20,.05,.04),9,5),'bianco',ol=False); return P,240
Z_GHIACCIO=dict(fregio=fregio_f,blocco=blocco,cristalli=cristalli,cascata=cascata,pupazzo=pupazzo,pinguini=pinguini,slitta=slitta,pesci=pesci,neve=neve,stalattiti=stalattiti,n_cubo=n_cubo,n_ghiaccio=n_ghiaccio,n_fiocco=n_fiocco,n_pesce=n_pesce)
PAL_Z_GHIACCIO=dict(pelo=0x9ab0c4,capelli=0x748ca4,iride=0x7ac4ee,bianco=0xf2f8fc,gemma=0xb8ecff,cuoio=0x4e3828,cuoio2=0x86603e,stoffa=0xc83a3e,stoffa2=0x3e8a5a,stoffa3=0xf0a030,oro=0xf0c04a,pelle=0xf08a4a,acciaio=0x9ab0c0,acciaio2=0x546878,osso=0xf0e6cc,lana=0xe8e0d0,scuro=0x1a2230)
