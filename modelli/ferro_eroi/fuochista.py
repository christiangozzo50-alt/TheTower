"""IL FUOCHISTA (liberato al piano 120): tre aspetti (0 L'uomo caldaia, 1 Il carbonaio, 2 Il mastro fonditore), le pale e la salamandra di carbone.
python3 fuochista.py 0|1|2   → fuochista<n>-3.json   ·   python3 fuochista.py pezzi → c_pale, c_famiferro"""
from esporta_eroe import *
import eroi_f
from eroi_f import *
import random
def aspetto(k):
    v=[2,0,1][k]; eroi_f.impugna=lambda *a,**q:None      # il corpo senza la pala: in gioco è un oggetto vero
    P,pal,_=eroi_f.fuochista(v); return P,pal
# ---------- le pale: mano nell'origine, testa verso +y (poi capovolte: in gioco le armi puntano verso -y)
def brace(P,L,seme=0,s=1.):
    for i,(x,y,r) in enumerate(L): P.add(rumore(sf((x,y,.055),r*s,8,6),.012,18,seme+i*9),'scuro'); P.add(rumore(sf((x+.014,y+.012,.078),r*.68*s,7,5),.01,18,seme+i*5),'gemma',ol=False)
def asta(P,s='pelo',a=-.42,b=.92,r=.019,pomo='D'):
    P.add(t([(0,a,0),(0,b,0)],[r,r*.95],9),s)
    if pomo=='D': P.add(t([(-.07,a-.06,0),(.07,a-.06,0)],[.018],8),'cuoio2'); P.add(t([(-.062,a-.06,0),(-.03,a+.03,0),(0,a+.07,0),(.03,a+.03,0),(.062,a-.06,0)],[.013],6,14),'acciaio2')
    elif pomo=='T': P.add(t([(-.09,a,0),(.09,a,0)],[.022,.022],8),'cuoio2'); [P.add(sf((s_*.09,a,0),.027,8,6),'oro') for s_ in (-1,1)]
    else: P.add(to([(.022,a-.03),(.038,a-.02),(.034,a+.05),(.022,a+.07)],12),'oro')
    [P.add(tr((0,y,0),r*1.15,.006,'y',12,4),'cuoio',ol=False) for y in (-.12,-.08,.08,.12,.34,.38)]
def collo(P,y,r=.03): P.add(to([(r*.8,0),(r*1.05,.03),(r*.9,.16),(r*.7,.20)],12,c=(0,y,0)),'oro')
def piatto(P,pts,c=.05,s='acciaio2',sp=.022,filo=True):
    """lama della pala: contorno pts, curva a cucchiaio, bordo consumato lucido"""
    W,F=piastra(pts,sp,.005,'xy',seg=3); W=W.copy(); m=max(abs(p[0]) for p in pts); W[:,2]+=c*(W[:,0]/m)**2; P.add((W,F),s)
    if filo:
        Y=max(p[1] for p in pts); T=[p for p in pts if p[1]>Y-.17]; T.sort(key=lambda p:p[0]); P.add(t([(x,y,c*(x/m)**2) for x,y in T],[.013],6,18),'acciaio')
def pala(k):
    P=Pezzo('pala%d'%k)
    if k==0: asta(P); collo(P,.80); piatto(P,[(-.13,.90),(-.16,1.0),(-.155,1.20),(-.10,1.32),(0,1.38),(.10,1.32),(.155,1.20),(.16,1.0),(.13,.90)]); brace(P,((-.05,1.04,.05),(.06,1.09,.055),(0,1.0,.04),(.0,1.17,.045)))
    if k==1:   # badile largo e squadrato, il più pesante
        asta(P,'pelo',pomo='T'); collo(P,.78,.036); piatto(P,[(-.20,.88),(-.22,.95),(-.215,1.33),(-.16,1.36),(0,1.37),(.16,1.36),(.215,1.33),(.22,.95),(.20,.88)],.07,'acciaio2',.026); bull(P,[(x,.925,.035+.07*(x/.22)**2) for x in (-.13,0,.13)],.014); brace(P,((-.09,1.05,.055),(.08,1.08,.06),(-.01,1.0,.05),(.01,1.19,.055),(-.11,1.2,.04),(.12,1.21,.04)),3)
    if k==2:   # forcone da scorie: cinque rebbi arroventati in punta
        asta(P,'acciaio2',pomo='D'); collo(P,.80); P.add(t([(-.17,.98,0),(0,.95,0),(.17,.98,0)],[.026],8,14),'acciaio2')
        for x in (-.17,-.085,0,.085,.17): P.add(t([(x,.97,0),(x*1.02,1.12,.05),(x*.96,1.27,.05)],[.019,.018,.015],7,10),'acciaio'); P.add(t([(x*.965,1.25,.05),(x*.93,1.42,.02)],[.0165,.002],7),'gemma',ol=False)
        brace(P,((-.04,1.06,.05),(.06,1.1,.045)),7)
    if k==3:   # vanga a punta, bordo tagliente
        asta(P,'pelo',pomo='O'); collo(P,.78); piatto(P,[(-.12,.88),(-.165,.92),(-.15,1.12),(-.07,1.32),(0,1.45),(.07,1.32),(.15,1.12),(.165,.92),(.12,.88)],.045,'acciaio2',.024); P.add(t([(0,.90,.018),(0,1.28,.014)],[.017,.006],7),'acciaio',ol=False); brace(P,((-.05,1.0,.042),(.055,1.03,.046)),5)
    if k==4:   # mestolo da colata, pieno di metallo
        asta(P,'acciaio2',pomo='D'); collo(P,.80); q=Q(); q.add(to([(.04,-.13),(.13,-.10),(.17,.0),(.185,.05),(.165,.055),(.15,.0)],20),'acciaio2'); q.add(to([(.158,.030),(.004,.040)],18,tappi=False),'gemma',ol=False); q.add(tr((0,.052,0),.176,.014,'y',22,6),'oro'); q.add(t([(.15,.05,0),(.215,.06,0)],[.05,.03],8),'acciaio2'); q.add(t([(.18,.065,0),(.225,.05,0),(.235,-.06,0)],[.026,.024,.008],7,8),'gemma',ol=False); agg(P,q,eu(.95),(0,1.12,.05))
    if k==5:   # Colata: pala di ghisa spaccata, il metallo filtra dalle crepe e gocciola dal filo
        asta(P,'cuoio',pomo='O'); collo(P,.76,.038); piatto(P,[(-.17,.86),(-.215,.94),(-.20,1.18),(-.12,1.36),(0,1.43),(.12,1.36),(.20,1.18),(.215,.94),(.17,.86)],.06,'acciaio2',.032,False); T=[(-.19,1.20),(-.12,1.355),(0,1.425),(.12,1.355),(.19,1.20)]; P.add(t([(x,y,.06*(x/.215)**2) for x,y in T],[.022],7,20),'gemma',ol=False)
        for L in ([(-.12,.93),(-.05,1.05),(-.10,1.18),(-.02,1.32)],[(.13,.95),(.06,1.08),(.12,1.22)],[(-.05,1.05),(.06,1.08)]): P.add(t([(x,y,.040+.06*(x/.215)**2) for x,y in L],[.014,.017,.012],6,12),'gemma',ol=False)
        [P.add(t([(x,y,0),(x*1.05,y+.09,0)],[.018,.002],7),'gemma',ol=False) for x,y in ((-.10,1.37),(.03,1.42),(.13,1.34))]; [P.add(sf((0,y,0),.032,9,6),'oro') for y in (.55,.62)]
    if k==6:   # Arco Voltaico: pala di rame con la bobina sull'asta e due corni che scintillano
        asta(P,'acciaio2',pomo='O'); [P.add(tr((0,.50+i*.024,0),.032,.0105,'y',14,5),'oro') for i in range(9)]; collo(P,.78,.036); piatto(P,[(-.14,.88),(-.18,.95),(-.16,1.20),(-.09,1.33),(0,1.38),(.09,1.33),(.16,1.20),(.18,.95),(.14,.88)],.05,'acciaio',.024)
        [P.add(t([(s*.15,.90,0),(s*.25,1.05,.01),(s*.24,1.28,.02),(s*.17,1.42,.02)],[.022,.024,.018,.002],8,14),'oro') for s in (-1,1)]; P.add(pi([(.03,1.30),(-.075,1.09),(-.015,1.10),(-.045,.95),(.075,1.14),(.018,1.13),(.07,1.30)],.020,.005,'xy'),'gemma'); P.p[-1]=(P.p[-1][0]+V3(0,0,.036),)+P.p[-1][1:]; P.add(sf((0,.46,0),.036,10,7),'gemma',ol=False)
    return P,1700
def capov(f):
    def g():
        P,n=f(); R=np.asarray(eu(0,.98,0)); P.p=[((q[0]*np.array([1,-1,-1.]))@R.T,)+tuple(q[1:]) for q in P.p]; return P,n   # girata di tre quarti: di profilo si vede il piatto, non il taglio
    return g
PALE={'pala%d'%k:capov(lambda k=k:pala(k)) for k in range(7)}
# ---------- salamandra di carbone (famiglio): dorso di scaglie nere, pancia che arde
def sal_c():
    P=Pezzo('sal_c'); P.add(scolpisci([sf((0,0,.05),(.135,.115,.17)),sf((0,-.005,-.12),(.115,.10,.15))],.02,480,3),'gemma',ol=False); rr=random.Random(4)
    for i in range(6):
        z=.17-.075*i; w=.125-.010*abs(i-2)
        for x in (-1,0,1): W,F=sf((x*w*.72,.055+.045*(1-abs(x))-.02*abs(x),z),(.062,.040,.052),7,5); W=W+np.array([[rr.uniform(-.008,.008) for _ in range(3)] for _ in W]); P.add((W,F),'pelo',ang=14)
    [P.add(t([(0,.105,.12-.09*i),(0,.185-.01*i,.07-.09*i)],[.034,.003],6,flat=.6,su=(1,0,0)),'gemma',ol=False) for i in range(4)]; return P,900
def sal_t():
    P=Pezzo('sal_t'); P.add(scolpisci([sf((0,.03,0),(.165,.115,.145),14,9),sf((0,.0,.14),(.120,.070,.10))],.018,460,3),'pelo'); P.add(t([(-.105,-.02,.155),(-.05,-.035,.225),(0,-.03,.24),(.05,-.035,.225),(.105,-.02,.155)],[.012],6,16),'gemma',ol=False)
    for s in (-1,1): P.add(sf((s*.045,.035,.222),(.012,.010,.008),6,4),'gemma',ol=False); P.add(sf((s*.11,.105,.045),(.055,.05,.055),9,7),'pelo'); [P.add(t([(s*(.135+.01*k),.03+.03*k,-.05),(s*(.215+.012*k),.05+.06*k,-.10)],[.022,.002],6),'gemma',ol=False) for k in range(3)]
    return P,900
def sal_a():
    """due zampe dello stesso lato (davanti e dietro)"""
    P=Pezzo('sal_a')
    for z in (.13,-.17): P.add(t([(0,0,z),(.09,-.02,z+.02),(.115,-.11,z+.05)],[.036,.032,.026],8,9),'pelo'); [P.add(t([(.115,-.11,z+.05),(.115+.032*k,-.13,z+.10)],[.014,.004],5),'gemma',ol=False) for k in (-1,0,1)]
    return P,360
def sal_k():
    P=Pezzo('sal_k'); P.add(t([(0,0,0),(0,-.01,-.14),(0,.02,-.28),(0,.10,-.38)],[.082,.062,.042,.026],9,14),'pelo'); [P.add(tr((0,-.004,-.07-.08*i),.066-.012*i,.012,'z',12,5),'gemma',ol=False) for i in range(3)]; P.add(mv(to([(.02,0),(.066,.07),(.046,.15),(.004,.26)],9),eu(-.5),(0,.10,-.38)),'gemma',ol=False); return P,460
def sal_o():
    """coppola da fuochista e fazzoletto"""
    P=Pezzo('sal_o'); q=Q(); q.add(to([(.11,0),(.155,.015),(.150,.055),(.09,.085),(.01,.092)],20,sz=1.05),'stoffa3'); q.add(pi([(-.10,.08),(-.07,.19),(0,.215),(.07,.19),(.10,.08)],.016,.004,'xz') if 0 else sc((0,.012,.155),(.19,.018,.10),.008),'capelli'); q.add(sf((0,.095,0),.018,7,5),'capelli'); agg(P,q,eu(-.10,0,.10),(0,.135,-.01)); P.add(tr((0,-.03,-.10),.115,.026,'z',18,6),'stoffa'); [P.add(mv(sf((0,0,0),(.024,.060,.018),7,5),eu(0,0,s*.35),(s*.028,-.18,-.085)),'stoffa') for s in (-1,1)]; return P,700
SALAMANDRA=dict(sal_c=sal_c,sal_t=sal_t,sal_a=sal_a,sal_k=sal_k,sal_o=sal_o)
if __name__=='__main__':
    if sys.argv[1]=='pezzi':
        import filatrice as fl; fl.cuoci(PALE,'pale',{}); fl.cuoci({**fl.RAGNO,**SALAMANDRA},'famiferro',{},chiave='famigli'); sys.exit()
    v=int(sys.argv[1]); P,pal=aspetto(v)
    if '--foto' in sys.argv: salva('p_fuochista%d'%v,P,pal,posa(dx=(-.34,1.16,.22),sx=(.36,1.0,.12),testa=(.02,.10,0),**PIEDI))
    else: salva_eroe(P,'fuochista%d'%v,pal)
