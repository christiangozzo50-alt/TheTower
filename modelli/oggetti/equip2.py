"""Prima torre, altri 35 completi (5 per rarità, numeri da 5 a 9): stessi attrezzi e stessi punti d'appoggio di equip.py ed equip_ferro2.py.
MANI=<cartella coi guanti0…6 aperti da strumenti/apri-modello.mjs> python3 equip2.py <cartella> [temi…]  → elmo/fregio/corazza/guanti<rarità>_<n>-3.json"""
import sys,os,types,pickle,json,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
if 'CORPI' not in os.environ: _t=os.path.join(tempfile.gettempdir(),'corpi_vuoto.pkl'); pickle.dump({},open(_t,'wb')); os.environ['CORPI']=_t
from equip_ferro2 import *
def _mani(n):
    j=json.load(open(os.path.join(os.environ.get('MANI','/home/claude/ogg/mani'),n+'.json'))); return dict(P=np.array(j['q'],float).reshape(-1,3)/12000,S=np.array(j['slot']),I=np.array(j['idx']).reshape(-1,3))
sys.modules['leggi']=types.SimpleNamespace(load=_mani)
T_.clear()
from equip import _cf
# ---------------------------------------------------------------- attrezzi
def H(P,M,p,slot,ol=True): P.add(p,slot,ol=ol,osso=M.osso)
def H2(P,M,p,slot,ol=True): P.add(p,slot,ol=ol,osso=M.osso); P.add(specchia(p),slot,ol=ol,osso=M.osso)
def giroT(P,M,y,r,slot,o=.012,bugna=None,ol=True,k=40): H(P,M,tubo([M.p(q,y,o) for q in np.linspace(0,TAU,k,endpoint=False)],[r*M.k],7,k,chiuso=True,bugna=bugna),slot,ol)
def cresta_t(P,M,q0,q1,h,slot,n=9,flat=.35,ind=.25,r=.020,ol=True):
    """fila di punte dalla fronte alla nuca (solo elmo intero)"""
    for i in range(n):
        q=lerp(q0,q1,i/(n-1)); d=V3(0,math.cos(q),-math.sin(q)); p=TC+d*TR*1.0; l=h(i/(n-1)) if callable(h) else h; P.add(tubo([p-d*.01,p+d*l*.5+V3(0,0,-l*ind*.4),p+d*l+V3(0,0,-l*ind)],[r,r*.75,.0015],6,5,flat=flat,su=(1,0,0)),slot,ol=ol,osso=3)
def tc(y,z=0.): return V3(0,y,TC[2]+z)
def dietro(P,Q,s,y=1.60,z=-.215,R=None): metti(P,Q,R,(0,y,z),s,{2:.8,1:.2})
def dietro2(P,Q,s,y,x=.05,z=-.185,R=None):
    f=lambda p:muovi(p,R,(x,y,z),s); P.copia(Q,f,{2:.6,1:.4}); P.copia(Q,lambda p:specchia(f(p)),{2:.6,1:.4})
def sp(P,p,slot,ol=True): spalla(P,p,slot,ol=ol,mondo=True)
def A_(x,y,z=0.): return APICE+V3(x,y,z)
def ce(P,a,y,p,slot,ol=True,o=.0,s=1.): P.add(muovi(p,base(nb(a,y)),sulb(a,y,o),s),slot,ol=ol,osso=osso_busto)
def catena(P,pts,slot='acciaio2',r=.013,n=9,osso=osso_busto):
    C=cr(pts,n)
    for i,c in enumerate(C):
        t=C[min(i+1,n-1)]-C[max(i-1,0)]; t/=np.linalg.norm(t)+1e-9; B=base(np.cross(t,V3(0,.2,1) if i%2 else V3(0,1,.2))+1e-6,su=t); P.add(muovi(toro((0,0,0),r,r*.30,'z',10,5,sx=.72),B,c),slot,ol=False,osso=osso)
def falda_c(P,slot,y0=1.075,y1=.965,n=11,arco=1.35,w=.020,bordo=None,mat=None):
    """lembi sotto la cintura"""
    for i in range(n):
        a=lerp(-arco,arco,i/(n-1)); P.add(tubo([sulb(a,y0,.006),sulb(a,1.036,.018)+V3(0,(y1-y0)*.45,0),sulb(a,1.036,.022)+V3(0,y1-1.036,0)],[w,w*1.05,w*.8],7,5,flat=.32,su=nb(a,1.08)),(mat[i%len(mat)] if mat else slot),osso={0:.5,1:.5})
def g_ali(P,Q,l,z=-.35,y=-.155,x=.076,e=.2): gq(P,Q,euler(0,0,z)@euler(e),(x,y,.012),l)
def g_sp(P,p,slot,ol=True): g2(P,p,slot,ol=ol)
def corno_g(P,y,l,r,slot='osso',z=0.,su=.5,n=8): g2(P,tubo([(.070,y,z),(.070+l*.55,y+l*su*.35,z*1.2),(.070+l,y+l*su,z*1.3)],[r,r*.75,.0015],7,n),slot)
# ---------------------------------------------------------------- ornamenti (guardano +z, misura 1 circa)
@O_
def amo(P): P.add(tubo([(0,1,0),(0,.0,0),(.10,-.55,0),(.45,-.75,0),(.78,-.45,0),(.72,-.05,0)],[.10,.10,.11,.10,.08,.01],7,16),'acciaio'); P.add(toro((0,1.1,0),.16,.06,'z',10,5),'acciaio'); P.add(tubo([(.72,-.25,0),(.50,-.12,0)],[.06,.005],5),'acciaio')
@O_
def pesce(P,s='acciaio'): P.add(tubo([(0,1,0),(0,.55,0),(0,0,0),(0,-.55,0),(0,-.75,0)],[.04,.30,.42,.16,.12],10,10,flat=.5,su=(0,0,1)),s); P.add(piastra([(0,-.62),(-.38,-1.1),(0,-.95),(.38,-1.1)],.08,.02,'xy'),s); [P.add(sfera((q*.13,.62,.13),.07,7,5),'scuro',ol=False) for q in (-1,1)]
@O_
def paglia(P,n=9,s='pelo'):
    R=random.Random(7)
    for i in range(n): a=lerp(-1.1,1.1,i/(n-1)); l=.75+.35*R.random(); P.add(tubo([(math.sin(a)*.1,0,0),(math.sin(a)*l*.6,-math.cos(a)*l*.6,.12),(math.sin(a)*l,-math.cos(a)*l,.05)],[.10,.10,.02],5,4,flat=.5),s if i%2 else 'lana')
@O_
def toppa(P,s='stoffa'): P.add(piastra([(-.9,.8),(.85,.95),(.95,-.85),(-.8,-.9)],.12,.03,'xy'),s); [P.add(tubo([(x-.14*c,y-.14*q,.08),(x+.14*c,y+.14*q,.08)],[.05],4),'lana',ol=False) for x,y,c,q in ((-.85,.3,1,0),(-.8,-.4,1,0),(.9,.4,1,0),(.88,-.3,1,0),(-.3,.86,0,1),(.4,.9,0,1),(-.2,-.88,0,1),(.4,-.88,0,1))]
@O_
def boccale(P): P.add(tornio([(.62,-.8),(.66,-.6),(.60,0),(.64,.7),(.56,.72),(.52,.55)],14),'pelo'); [P.add(toro((0,y,0),.64,.07,'y',14,5),'acciaio2') for y in (-.55,.35)]; P.add(tubo([(.60,.45,0),(1.05,.35,0),(1.05,-.35,0),(.60,-.45,0)],[.11],7,10),'pelo'); [P.add(sfera((x,.78,z),.28,8,5),'bianco',ol=False) for x,z in ((0,0),(.3,.15),(-.3,.1),(.05,-.3),(-.1,.32))]
@O_
def accetta(P): P.add(tubo([(0,-1,0),(.06,0,0),(0,1,0)],[.11,.10,.11],8,6),'pelo'); P.add(piastra([(-.14,.95),(.30,.92),(.85,1.12),(.92,.55),(.80,.02),(.30,.48),(-.14,.45)],.16,.06,'xy'),'acciaio')
@O_
def candela(P): P.add(tornio([(.36,-.35),(.42,-.2),(.38,-.1),(.30,-.08)],12),'acciaio2'); P.add(tubo([(0,-.3,0),(0,.45,0)],[.24,.22],9,3,bugna=lambda u,a:1+.1*math.sin(a*3)*u),'bianco'); P.add(tubo([(0,.42,0),(.04,.72,0),(0,1.12,0)],[.12,.20,.01],8,7),'gemma',ol=False)
@O_
def piccone(P): P.add(tubo([(0,-1.2,0),(0,.8,0)],[.10,.11],8,3),'pelo'); P.add(tubo([(-.95,.38,0),(-.5,.74,0),(0,.86,0),(.5,.74,0),(.95,.38,0)],[.01,.12,.17,.12,.01],7,14),'acciaio'); P.add(toro((0,.80,0),.17,.05,'y',10,5),'acciaio2')
@O_
def sonaglio(P): P.add(sfera((0,0,0),(.8,.8,.8),14,9),'oro'); P.add(toro((0,0,0),.80,.12,'y',16,5),'oro'); P.add(scatola((0,-.55,.45),(.62,.10,.30),.02,1),'scuro',ol=False); P.add(sfera((0,-.42,.62),.12,7,5),'scuro',ol=False)
@O_
def rombi(P): 
    for x in range(-1,2):
        for y in range(-2,3): P.add(muovi(piastra([(0,.46),(-.32,0),(0,-.46),(.32,0)],.10,.02,'xy'),None,((x+(.5 if y%2 else 0))*.66,y*.48,0)),'stoffa' if (x+y)%2 else 'oro')
@O_
def ossa_x(P): P.copia(teschio(tri=420,mand=False),lambda p:muovi(p,None,(0,.15,.0),1.25)); [P.add(muovi(tubo([(-1,0,0),(-.85,.0,0),(.85,0,0),(1,0,0)],[.17,.09,.09,.17],7,8),euler(0,0,s*.6),(0,-.30,-.15)),'osso') for s in (-1,1)]
@O_
def tridente_(P): P.add(tubo([(0,-1.2,0),(0,.4,0)],[.10],8,3),'oro'); [P.add(tubo([(0,.25,0),(x*.8,.35,0),(x,.7,0),(x,1.15,0)],[.09,.10,.09,.005],6,9),'acciaio') for x in (-.45,.45)]; P.add(tubo([(0,.3,0),(0,1.35,0)],[.11,.005],6,4),'acciaio')
@O_
def cinghiale(P):
    P.add(scolpisci(coppia([E((.14,.02,-.02),(.17,.18,.20)),E((.10,.13,.12),(.08,.05,.11))])+[E((0,.05,-.05),(.24,.23,.24)),E((0,-.02,.24),(.12,.12,.24)),E((0,-.05,.44),(.085,.08,.10))],.03,700,3),'acciaio2'); P.add(sfera((0,-.045,.53),(.085,.07,.03),12,6),'stoffa'); [P.add(sfera((s*.03,-.045,.555),(.016,.024,.012),6,4),'scuro',ol=False) for s in (-1,1)]; occhio(P,(.13,.10,.20),(.04,.024,.03))
    P.due(tubo([(.08,-.12,.36),(.17,-.13,.44),(.21,-.02,.50),(.19,.10,.48)],[.035,.034,.026,.003],8,10),'osso'); P.due(tubo([(.15,.18,-.06),(.22,.30,-.06),(.24,.38,-.02)],[.075,.055,.004],7,6,flat=.5,su=(0,0,1)),'acciaio2')
    for i in range(5): ciuffo(P,(0,.24-.01*i,.12-.09*i),(0,1,-.55),.17,.05,'pelo',su=(1,0,0))
@O_
def squalo(P,tri=760):
    P.add(scolpisci([E((0,.05,-.10),(.22,.20,.30)),E((0,.07,.16),(.17,.13,.28)),E((0,.08,.38),(.09,.065,.14))],.03,tri,3),'acciaio'); P.add(scolpisci([E((0,-.10,-.06),(.17,.07,.24)),E((0,-.10,.12),(.12,.05,.14))],.03,tri//3,2),'bianco'); occhio(P,(.165,.09,.12),(.028,.026,.03),'gemma',0)
    for i in range(9): a=lerp(-1.25,1.25,i/8); c=V3(math.sin(a)*.145,-.035,.10+math.cos(a)*.20); P.add(tubo([c,c+V3(0,-.075,.01)],[.026,.002],4,3,tappi=False),'osso',ol=False)
    P.add(piastra([(-.10,.20),(-.24,.52),(-.32,.50),(-.34,.16)],.05,.018,'yz'),'acciaio'); [P.due(tubo([(.21,.06-.0*k,-.16-.06*k),(.20,-.08,-.14-.06*k)],[.010,.003],5,4),'scuro',ol=False) for k in range(3)]
@O_
def pinna(P,s='acciaio'): 
    P.add(piastra([(.42,0),(.16,.55),(-.38,1.02),(-.30,.50),(-.46,0)],.15,.06,'yz'),s); [P.add(tubo([(.085*q,.08,.18-.20*k),(.085*q,.50,.02-.17*k)],[.022,.006],4,3),'acciaio2',ol=False) for k in range(3) for q in (-1,1)]
@O_
def ala_f(P,s='stoffa',s2='gemma',b='scuro'):
    """ala di farfalla nel piano xy, verso +x"""
    a1=[(0,.0),(.18,.42),(.52,.86),(.88,.98),(1.02,.72),(.90,.34),(.52,.06)]; a2=[(0,-.02),(.48,-.02),(.72,-.26),(.70,-.58),(.46,-.80),(.30,-.62),(.12,-.32)]
    for A in (a1,a2):
        C=cr(A+[A[0]],26)[:-1]; W,F=piastra(C.tolist(),.05,.012,'xy'); P.add((W,F),b); c=C.mean(0); D=(c+(C-c)*.80).tolist(); W,F=piastra(D,.075,.010,'xy'); P.add((W,F),s,ol=False)
    for x,y,r in ((.74,.70,.105),(.48,.46,.075),(.52,-.42,.085)): P.add(sfera((x,y,.0),(r,r,.060),10,6),s2,ol=False)
@O_
def gufo(P):
    P.add(scolpisci([E((0,.04,-.05),(.27,.26,.24)),E((.12,.08,.12),(.14,.14,.10)),E((-.12,.08,.12),(.14,.14,.10))],.03,620,3),'acciaio')
    for s in (-1,1): P.add(muovi(tornio([(.150,-.02),(.155,.02),(.115,.045),(.095,.02)],18,asse='z',tappi=False),euler(0,s*.16),(s*.125,.09,.185)),'bianco'); P.add(sfera((s*.13,.09,.205),(.088,.088,.045),14,8),'gemma',ol=False); P.add(sfera((s*.134,.09,.245),(.038,.045,.02),10,6),'scuro',ol=False); P.add(tubo([(s*.10,.22,.08),(s*.21,.36,.04),(s*.32,.50,-.04)],[.055,.050,.004],6,6,flat=.5,su=(0,0,1)),'acciaio2'); P.add(tubo([(s*.03,.17,.24),(s*.15,.245,.20),(s*.27,.33,.10)],[.024,.030,.006],6,8),'acciaio2')
    P.add(tubo([(0,.09,.24),(0,.03,.31),(0,-.07,.30)],[.040,.036,.003],7,6),'oro')
    for i in range(7): a=lerp(-1.2,1.2,i/6); ciuffo(P,(math.sin(a)*.20,-.12,.05+math.cos(a)*.13),(math.sin(a)*.5,-1,.25),.13,.045,'bianco' if i%2 else 'acciaio2')
@O_
def pipi(P):
    """muso di pipistrello con le orecchie grandi"""
    P.add(scolpisci([E((0,.03,-.04),(.21,.20,.21)),E((0,-.04,.14),(.11,.09,.10))],.03,480,3),'acciaio2'); P.add(sfera((0,.0,.245),(.05,.035,.03),9,5),'stoffa',ol=False); occhio(P,(.09,.075,.155),(.045,.026,.03))
    for s in (-1,1): P.add(tubo([(s*.12,.12,-.03),(s*.22,.34,-.04),(s*.30,.60,-.10)],[.10,.105,.004],8,8,flat=.35,su=(0,0,1)),'acciaio2'); P.add(tubo([(s*.13,.15,.01),(s*.22,.34,.0),(s*.285,.53,-.06)],[.06,.065,.003],7,7,flat=.25,su=(0,0,1)),'stoffa',ol=False); P.add(tubo([(s*.045,-.09,.20),(s*.045,-.20,.205)],[.020,.002],5,3),'osso',ol=False)
@O_
def ala_p(P,s='stoffa',d='acciaio2'):
    """ala di pipistrello nel piano xy, verso +x"""
    pt=[(.42,1.0),(.86,.86),(1.10,.42),(1.0,-.08)]; o=V3(0,0,0); pol=V3(.26,.72,0)
    orl=[(0,0),(.10,.40),(.26,.72)]
    for i,p in enumerate(pt): orl.append(p); q=pt[i+1] if i<3 else (.30,-.22); m=((p[0]+q[0])/2*.80,(p[1]+q[1])/2*.80+(.02 if i<3 else .05)); orl.append(m)
    orl.append((.22,-.16)); W,F=piastra(orl,.035,.0,'xy'); P.add((W,F),s); P.add(tubo([o,V3(.10,.40,.01),pol],[.055,.045,.050],7,8),d); [P.add(tubo([pol,V3((pol[0]+p[0])/2+.03,(pol[1]+p[1])/2+.04,0),V3(*p,0)],[.046,.040,.012],6,8),d) for p in pt]; P.add(tubo([pol,pol+V3(-.02,.13,.02),pol+V3(.05,.22,.02)],[.036,.026,.002],6,5),'osso')
@O_
def lucchetto(P): P.add(scatola((0,-.25,0),(1.3,1.1,.55),.14),'oro'); P.add(tubo([(-.40,.2,0),(-.42,.75,0),(0,1.05,0),(.42,.75,0),(.40,.2,0)],[.14],8,14),'acciaio'); P.add(sfera((0,-.15,.28),(.17,.17,.05),9,5),'scuro',ol=False); P.add(scatola((0,-.42,.28),(.12,.34,.05),.01,1),'scuro',ol=False)
@O_
def totem(P):
    """maschera di pietra"""
    P.add(piastra([(-.80,1.0),(.80,1.0),(.92,.3),(.78,-.55),(.42,-1.1),(-.42,-1.1),(-.78,-.55),(-.92,.3)],.42,.12,'xy',bomb=.16),'acciaio')
    for s in (-1,1): P.add(muovi(scatola((0,0,0),(.46,.20,.14),.03,1),euler(0,0,-s*.25),(s*.38,.30,.34)),'gemma',ol=False); P.add(muovi(scatola((0,0,0),(.62,.17,.26),.04,1),euler(0,0,-s*.25),(s*.40,.52,.32)),'acciaio2'); P.add(tubo([(s*.60,.05,.32),(s*.66,-.30,.28),(s*.45,-.42,.32)],[.05],5,8),'gemma',ol=False)
    P.add(tubo([(0,.45,.30),(0,-.10,.52)],[.12,.20],4,3),'acciaio2'); P.add(scatola((0,-.62,.30),(.86,.30,.20),.05,1),'scuro',ol=False); [P.add(scatola((x,-.56 if i%2 else -.68,.38),(.16,.18,.12),.02,1),'osso',ol=False) for i,x in enumerate(np.linspace(-.30,.30,4))]
@O_
def cobra(P):
    P.add(tubo([(0,-.9,0),(0,-.4,.12),(0,.2,.05),(0,.75,.22)],[.18,.30,.42,.20],12,14,flat=.45,su=(0,0,1)),'oro'); P.add(sfera((0,.85,.38),(.20,.15,.28),12,7),'oro'); P.due(sfera((.12,.93,.50),.055,7,5),'gemma',ol=False); [P.add(scatola((0,-.35+.24*k,.20-.02*k),(.34+.12*k,.09,.06),.01,1),'stoffa',ol=False) for k in range(4)]; P.add(tubo([(0,.80,.62),(0,.76,.82)],[.03,.008],4),'stoffa',ol=False)
@O_
def occhio_e(P):
    """occhio egizio"""
    P.add(tubo([(-.9,.08,0),(-.3,.42,.05),(.35,.38,.05),(.95,.0,0)],[.05,.10,.10,.04],6,14),'oro'); P.add(tubo([(-.9,.08,0),(-.2,-.26,.05),(.4,-.22,.05),(.95,.0,0)],[.05,.07,.07,.04],6,14),'oro'); P.add(tubo([(-.8,.45,0),(-.1,.80,.04),(.9,.50,0)],[.03,.09,.04],6,12),'oro'); P.add(tubo([(-.1,-.25,.03),(-.15,-.80,0)],[.08,.04],5,4),'oro'); P.add(tubo([(.2,-.25,.03),(.5,-.75,0),(.85,-.70,0),(.80,-.48,0)],[.07,.06,.05,.04],5,10),'oro'); P.add(sfera((.02,.08,.02),(.25,.25,.12),12,7),'gemma',ol=False)
@O_
def penna(P,s='stoffa'): 
    """penna di pavone verso +y"""
    P.add(tubo([(0,0,0),(0,1,0)],[.035,.015],5,3),'oro'); W,F=lama([(0,-.52),(0,-.80),(0,-1.18)],[.10,.26,0],[.10,.26,0],[.05,.07,.02],9,'rombo'); P.add((np.c_[W[:,2],-W[:,1],W[:,0]],F),s); P.add(sfera((0,.86,.03),(.150,.175,.04),12,6),'oro',ol=False); P.add(sfera((0,.84,.05),(.095,.110,.04),10,6),'gemma',ol=False); [P.add(tubo([(q*.02,.22+.13*k,0),(q*.13,.33+.13*k,0)],[.035,.004],4,3),s,ol=False) for k in range(3) for q in (-1,1)]
@O_
def ventaglio(P,n=9,ap=1.25,s='stoffa'): 
    for i in range(n): a=lerp(-ap,ap,i/(n-1)); P.copia(penna(s),lambda p,a=a,i=i:muovi(p,euler(0,0,-a),(0,0,-.02*(i%2)),1-.14*abs(a)/ap-.10*(i%2)))
@O_
def favo(P,n=2):
    for x,y in [(0,0)]+[(math.sin(TAU*k/6+PI/6*0)*.90,math.cos(TAU*k/6)*.90) for k in range(6)][:6 if n>1 else 0]: P.add(muovi(tornio([(.50,-.10),(.52,.08),(.42,.16),(.36,.05)],6,asse='z',tappi=False),None,(x,y,0)),'oro'); P.add(muovi(tornio([(.40,.0),(.30,.08),(.003,.12)],6,asse='z',tappi=False),None,(x,y,0)),'gemma',ol=False)
@O_
def ape(P):
    P.add(tubo([(0,.30,0),(0,.05,.06),(0,-.45,.06),(0,-.95,0),(0,-1.20,-.05)],[.20,.36,.42,.22,.004],12,16),'oro'); [P.add(toro((0,y,.05),r,.075,'y',16,5),'scuro',ol=False) for y,r in ((-.22,.39),(-.52,.38),(-.80,.28))]; P.add(sfera((0,.50,.05),(.28,.25,.24),12,8),'scuro'); P.due(sfera((.17,.56,.18),(.10,.14,.10),9,6),'gemma',ol=False)
    for s in (-1,1): P.add(tubo([(s*.09,.70,.12),(s*.20,1.0,.20),(s*.38,1.10,.24)],[.035,.028,.04],5,7),'scuro'); [P.add(muovi(sfera((0,0,0),(l,w,.03),14,7),euler(0,0,s*q),(s*l*.95,y,-.06)),'bianco') for l,w,q,y in ((.62,.24,.42,.26),(.46,.19,-.22,-.10))]
@O_
def corona_r(P,n=8,s='oro'):
    """corona da re intorno all'origine, raggio 1"""
    P.add(tornio([(.96,-.28),(1.06,-.26),(1.06,.0),(1.0,.04),(.94,.0)],32,tappi=False),s); [P.add(toro((0,y,0),1.05,.06,'y',32,5),s) for y in (-.27,.02)]
    for i in range(n):
        a=TAU*i/n; d=V3(math.sin(a),0,math.cos(a)); h=.86 if i%2==0 else .52; P.add(muovi(piastra([(-.26,.0),(.26,.0),(.10,h*.55),(0,h),(-.10,h*.55)],.13,.04,'xy'),base(d),d*1.0),s); P.add(sfera(d*1.0+V3(0,h+.07,0),.105 if i%2==0 else .075,9,6),'bianco' if i%2 else 'gemma',ol=False); P.add(muovi(gemma_((0,0,0),(.12,.12,.08),8),base(d),d*1.07+V3(0,-.13,0)),'gemma' if i%2==0 else 'stoffa',ol=False)
@O_
def codasc(P,s='acciaio'):
    """coda di scorpione: parte dall'origine, sale e torna avanti"""
    C=cr([(0,0,0),(0,.42,-.30),(0,.88,-.28),(0,1.18,.06),(0,1.10,.42)],7)
    for i in range(6): d=C[i+1]-C[i]; P.add(tubo([C[i],C[i]+d*.5,C[i]+d*1.02],[.115-.010*i,.155-.013*i,.095-.010*i],10,6),s if i%2==0 else 'acciaio2')
    P.add(sfera(C[6],(.12,.12,.15),11,7),s); P.add(tubo([C[6]+V3(0,.02,.08),C[6]+V3(0,-.02,.24),C[6]+V3(0,-.20,.32)],[.060,.045,.003],7,7),'gemma',ol=False)
@O_
def chela(P,s='acciaio'):
    """chela che guarda +y"""
    P.add(sfera((0,0,0),(.34,.42,.20),14,9),s); P.add(tubo([(-.16,.22,0),(-.34,.62,0),(-.12,1.08,0)],[.19,.16,.005],8,9,flat=.8),s); P.add(tubo([(.18,.22,0),(.34,.56,0),(.16,.92,0)],[.14,.12,.005],8,8,flat=.8),'acciaio2'); [P.add(tubo([(-.20+.03*k,.45+.17*k,0),(-.06+.03*k,.45+.17*k,0)],[.05,.004],5,3),'osso',ol=False) for k in range(3)]
@O_
def oni(P):
    P.add(scolpisci([E((0,.05,-.05),(.30,.33,.18)),E((.14,.17,.08),(.13,.07,.08)),E((-.14,.17,.08),(.13,.07,.08)),E((.15,-.05,.08),(.10,.09,.08)),E((-.15,-.05,.08),(.10,.09,.08)),E((0,-.22,.07),(.16,.09,.10)),E((0,.0,.13),(.07,.08,.08))],.028,820,2),'acciaio'); occhio(P,(.115,.095,.145),(.062,.030,.03),rz=.30)
    P.add(sfera((0,-.155,.135),(.125,.040,.035),12,6),'scuro',ol=False); [P.add(tubo([(s*.085,-.17,.15),(s*.10,-.09,.185),(s*.105,.0,.17)],[.024,.020,.002],7,6),'osso') for s in (-1,1)]; [P.add(scatola((x,-.135,.165),(.026,.03,.015),.004,1),'osso',ol=False) for x in (-.045,-.015,.015,.045)]
    for s in (-1,1): P.add(tubo([(s*.13,.26,.06),(s*.17,.42,.10),(s*.15,.62,.06)],[.060,.045,.003],9,10,bugna=lambda u,a:1+.09*max(0,math.sin(u*5*TAU))*(1-u)),'osso'); P.add(tubo([(s*.03,.20,.155),(s*.13,.25,.16),(s*.25,.30,.07)],[.022,.030,.006],6,7),'pelo')
    for i in range(7): a=lerp(-1.3,1.3,i/6); ciuffo(P,(math.sin(a)*.24,-.22+.10*abs(math.sin(a)),.02),(math.sin(a)*.7,-1,.1),.17,.05,'pelo')
@O_
def mantide(P):
    P.add(scolpisci([E((0,.06,0),(.20,.13,.13)),E((0,-.07,.06),(.09,.13,.09)),E((.19,.13,.02),(.10,.12,.10)),E((-.19,.13,.02),(.10,.12,.10))],.028,560,2),'acciaio'); P.due(sfera((.225,.15,.07),(.085,.115,.075),12,8),'gemma',ol=False); P.due(tubo([(.05,.17,.06),(.12,.42,.14),(.26,.60,.10)],[.016,.012,.003],5,9),'acciaio2'); P.due(tubo([(.05,-.16,.11),(.07,-.24,.13),(.02,-.29,.13)],[.030,.022,.003],6,6),'acciaio2')
@O_
def falcemant(P,s='acciaio'):
    """zampa a falce verso +y"""
    P.add(tubo([(0,0,0),(0,.42,-.14),(0,.78,-.10)],[.10,.13,.09],9,9,flat=.6),s); C=cr([(0,.78,-.10),(0,.90,.10),(0,.62,.34),(0,.22,.46)],12); P.add(tubo(C,[.10,.085,.06,.004],8,14,flat=.5),'gemma' if 0 else 'acciaio2'); [P.add(tubo([C[i],C[i]+V3(0,-.03,-.12)],[.026,.002],5,3),'osso',ol=False) for i in range(3,10)]; [P.add(tubo([(0,.25+.12*k,-.02),(0,.27+.12*k,.12)],[.030,.002],5,3),'osso',ol=False) for k in range(4)]
@O_
def nasone(P):
    """testa di rinoceronte"""
    P.add(scolpisci(coppia([E((.13,.02,-.02),(.15,.17,.20)),E((.10,.10,.10),(.09,.05,.12))])+[E((0,.04,-.06),(.23,.21,.24)),E((0,-.03,.26),(.13,.12,.22)),E((0,-.05,.42),(.11,.10,.10))],.03,720,3),'acciaio'); P.add(tubo([(0,.06,.43),(0,.24,.52),(0,.50,.50)],[.085,.062,.004],10,11,bugna=lambda u,a:1+.06*max(0,math.sin(u*6*TAU))*(1-u)),'osso'); P.add(tubo([(0,.12,.26),(0,.22,.28),(0,.31,.26)],[.050,.036,.003],8,7),'osso'); occhio(P,(.13,.075,.17),(.036,.022,.03)); P.due(tubo([(.15,.17,-.08),(.21,.29,-.08),(.22,.38,-.06)],[.060,.055,.006],7,6,flat=.5,su=(0,0,1)),'acciaio2')
    for z in (-.02,-.14): P.add(tubo([(-.21,.05,z),(-.13,.21,z),(0,.27,z),(.13,.21,z),(.21,.05,z)],[.022],6,14),'oro')
@O_
def ottaedro(P,s='gemma'): W=np.array([(0,1,0),(.55,0,0),(0,0,.55),(-.55,0,0),(0,0,-.55),(0,-1,0)],float); P.add((W,[(0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)]),s,ol=True)
@O_
def ramo(P,s='pelo',f='stoffa2',g='gemma'):
    """ramo che sale verso +y e si allarga verso +x, con le foglie"""
    P.add(tubo([(0,-.05,0),(.12,.35,-.05),(.34,.70,-.02),(.42,1.05,.06)],[.085,.068,.048,.008],8,14,bugna=lambda u,a:1+.10*math.sin(u*20+a*2)),s); P.add(tubo([(.14,.38,-.05),(.36,.45,.06),(.62,.60,.10)],[.048,.036,.006],6,8),s); P.add(tubo([(.26,.58,-.03),(.18,.82,-.10),(.20,1.0,-.16)],[.040,.028,.005],6,7),s)
    for c,d,l in (((.42,1.05,.06),(.2,1,.2),.30),((.37,.84,.02),(-.7,.8,.3),.26),((.38,.80,.02),(.9,.5,.2),.28),((.62,.60,.10),(1,.4,.2),.30),((.50,.53,.09),(.4,1,.4),.24),((.20,1.0,-.16),(-.2,1,-.3),.28),((.19,.88,-.12),(-.9,.4,-.1),.24),((.22,.52,-.02),(-.8,.6,.2),.24)): d=V3(*d); d/=np.linalg.norm(d); P.add(muovi(foglia(),base(np.cross(d,(.3,.2,1))+V3(0,0,1.2),su=-d),V3(*c)+d*l*.5,l),f)
    [P.add(sfera(c,.055,8,5),g,ol=False) for c in ((.46,.94,.12),(.60,.52,.16),(.10,.55,.04))]
@O_
def cetra(P):
    for s in (-1,1): P.add(tubo([(0,-.85,0),(s*.52,-.62,0),(s*.62,.0,0),(s*.38,.55,0),(s*.60,1.0,0),(s*.80,.92,0)],[.13,.13,.10,.085,.08,.05],9,22),'oro'); P.add(sfera((s*.80,.90,0),.095,8,6),'gemma',ol=False)
    P.add(tubo([(-.50,.62,0),(.50,.62,0)],[.065],7,3),'oro'); [P.add(tubo([(x,-.72,.0),(x,.62,.0)],[.018],4,2),'gemma',ol=False) for x in (-.26,-.13,0,.13,.26)]; P.add(scatola((0,-.74,.02),(.62,.14,.22),.04,1),'acciaio')
@O_
def leviat(P):
    """testa di serpente marino con le pinne"""
    P.add(scolpisci(coppia([E((.10,.09,.10),(.09,.05,.14))])+[E((0,.04,-.05),(.19,.18,.24)),E((0,.03,.22),(.11,.09,.24)),E((0,.02,.40),(.08,.06,.09))],.028,680,3),'acciaio'); P.add(muovi(scolpisci([E((0,0,.18),(.09,.04,.24)),E((0,0,-.02),(.13,.06,.12))],.028,220,2),euler(.20),(0,-.09,-.02)),'acciaio2'); occhio(P,(.13,.09,.15),(.045,.026,.03))
    for s in (-1,1):
        for x,z in ((.075,.38),(.09,.28),(.095,.18)): P.add(tubo([(s*x,-.01,z),(s*x,-.075,z+.01)],[.018,.002],4,3),'osso',ol=False)
        for k in range(4): a=.25+.42*k; q=V3(s*math.cos(a-.5),math.sin(a-.2)*.9,-.35); P.add(tubo([(s*.15,.04,-.10),V3(s*.15,.04,-.10)+q*.22,V3(s*.15,.04,-.10)+q*(.46-.03*k)],[.022,.018,.002],5,5),'oro')
        P.add(piastra([(0,0),(.30,.06),(.40,.26),(.26,.30),(.22,.46),(.08,.36),(-.06,.46),(-.06,.2)] if s>0 else [(0,0),(-.30,.06),(-.40,.26),(-.26,.30),(-.22,.46),(-.08,.36),(.06,.46),(.06,.2)][::-1],.022,.0,'xy'),'stoffa'); w=P.p[-1]; P.p[-1]=(muovi((w[0],w[1]),euler(0,s*.45),(s*.13,.02,-.10))[0],w[1],*w[2:])
    for k in range(4): P.add(tubo([(0,.19-.0*k,.10-.11*k),(0,.36+.03*k,.02-.12*k),(0,.44+.03*k,-.08-.13*k)],[.040,.030,.003],6,5,flat=.4,su=(1,0,0)),'stoffa')
@O_
def ampolla(P,s='gemma'): P.add(tornio([(.02,-.72),(.42,-.66),(.60,-.34),(.52,.0),(.20,.24),(.18,.60),(.26,.64),(.24,.72)],14),s); P.add(tubo([(0,.68,0),(0,.95,0)],[.17,.15],8,2),'cuoio'); [P.add(sfera(c,r,7,5),'bianco',ol=False) for c,r in (((.18,-.30,.50),.08),((-.12,-.12,.48),.055))]
@O_
def velo(P,s='stoffa',n=4):
    """nastri di luce nel piano xy, verso +x"""
    for i in range(n): a=lerp(1.15,-.55,i/(n-1)); d=V3(math.cos(a),math.sin(a),0); t=V3(-d[1],d[0],0); L=1-.12*i; P.add(tubo([d*.02,d*.35*L+t*.13,d*.68*L-t*.07+V3(0,0,.05),d*1.0*L+t*.14],[.055,.095,.075,.004],7,16,flat=.28,su=(0,0,1)),(s,'gemma','stoffa2','bianco')[i%4])
# ================================================================ COMUNI
@tema('pescatore')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','stoffa',None,lambda a,u,y:.010+.004*math.sin(a*6)*u); tesa(P,1.50,'stoffa',1.826,.055,0,'cuoio',.10); P.add(tubo([sul(q,1.845,.014)[0] for q in np.linspace(-PI,PI,36,endpoint=False)],[.010],7,chiuso=True,k=36),'lana',osso=3); cinghia(P)
        else: cerchio(P,'stoffa','cuoio',.020); giroT(P,M,.0,.0065,'lana',.014)
        for a,y,s in ((.62,.030,.030),(.95,.022,.026),(-1.2,.026,.028)): M_(P,M,amo(),a,y if M.e else -.004,s,.026)
        M_(P,M,pesce('acciaio'),-.55,.034 if M.e else .006,.036,.030,euler(0,0,1.2))
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.007+.005*math.sin(a*5+y*18),bordo='cuoio',scollo=1.45); bretelle_(P,'cuoio',.013,.45); cintura(P,'cuoio2','acciaio2'); manica_l(P,'stoffa','cuoio')
        for i in range(7): striscia(P,[(-1.0+.22*i,1.12),(-.55+.22*i,1.24),(-.1+.16*i,1.40)],.0038,'lana',.018,ol=False); striscia(P,[(1.0-.22*i,1.12),(.55-.22*i,1.24),(.1-.16*i,1.40)],.0038,'lana',.020,ol=False)
        [emblema(P,pesce('acciaio'),.045,1.15,.040,a=a,R=euler(0,0,PI+q)) for a,q in ((-.62,.2),(-.86,-.15),(-1.08,.1))]; emblema(P,amo(),.040,1.41,.026,a=.42)
        sp(P,tubo([A_(-.10,.02,.02),A_(-.02,.045,.075),A_(.05,.0,.05),A_(.06,-.02,-.03),A_(.0,.03,-.08),A_(-.09,.03,-.04)],[.017],8,30,chiuso=False,bugna=lambda u,a:1+.18*math.sin(u*160+a)),'lana')
    def g(P): mano(P,0,{'acciaio':'cuoio2','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'stoffa','cuoio',bugna=lambda a,u:.005*math.sin(a*4+u*8),svaso=.020); polso(P,(-.20,),'lana',.008); lungo(P,amo(),-.115,.036,.010)
@tema('spaventapasseri')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','pelo',None,lambda a,u,y:.008+.010*math.sin(u*PI)); tesa(P,1.46,'pelo',1.828,-.004,.05,'cuoio'); P.add(tubo([tc(1.955),tc(2.03,-.02),tc(2.085,-.055),tc(2.075,-.105)],[.080,.056,.032,.004],10,10,bugna=lambda u,a:1+.05*math.sin(u*36)),'pelo',osso=3); P.add(tubo([sul(q,1.852,.012)[0] for q in np.linspace(-PI,PI,36,endpoint=False)],[.013],7,chiuso=True,k=36,flat=.6,su=(0,0,1)),'stoffa',osso=3)
        else: cerchio(P,'cuoio','pelo',.020); giroT(P,M,.0,.010,'stoffa',.012)
        for a in giro(12,.25): M_(P,M,paglia(7),a,-.012 if M.e else -.012,.066,.0)
        M_(P,M,toppa('stoffa2'),-.7,.065 if M.e else .008,.030,.012)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.010+.006*math.sin(a*4+y*24),bordo=None); P.add(tubo([sulb(a,1.555-.03*math.cos(a)**2*(math.cos(a)>0),.004) for a in np.linspace(0,TAU,40,endpoint=False)],[.012],6,40,chiuso=True,bugna=lambda u,a:1+.2*math.sin(u*200+a)),'lana',osso={2:.8,1:.2})
        [emblema(P,toppa(s),z,y,.016,a=a,R=euler(0,0,r)) for a,y,z,s,r in ((.40,1.39,.050,'stoffa',.2),(-.50,1.25,.058,'pelo',-.15),(.75,1.20,.040,'cuoio',.3),(2.6,1.35,.062,'stoffa',.1),(3.7,1.22,.05,'pelo',-.2))]
        [ce(P,a,1.565,q[:2],SLOT[q[2]],o=-.012,s=.085) for a in giro(11,.3) for q in paglia(5).p]; cintura(P,'lana','lana',h=.012); falda_c(P,'pelo',1.075,.985,17,2.4,.011,mat=('pelo','lana'))
        manica_l(P,'stoffa2',None,.112,-.095); [spalla_q(P,paglia(7),BR@euler(0,a,0),SP0+BR@V3(math.sin(a)*.085,-.085,math.cos(a)*.085),.075) for a in giro(9)]; bottoni(P,0,(1.44,1.34,1.24,1.15),.013,'cuoio')
    def g(P): mano(P,0,{'acciaio':'lana','acciaio2':'lana','oro':'lana','cuoio':'pelo'}); manica(P,'stoffa2',None,bugna=lambda a,u:.007*math.sin(a*4+u*9)); polso(P,(-.225,),'lana',.010); [gq(P,paglia(7),euler(0,a,0)@euler(PI),(math.sin(a)*.072,-.03,math.cos(a)*.072),.070) for a in giro(9)]; [gq(P,paglia(5),euler(0,a,0),(math.sin(a)*.056,-.245,math.cos(a)*.056),.045) for a in giro(7)]; lungo(P,toppa('stoffa'),-.12,.030,.006)
@tema('taverniere')
class _:
    def e(P,M):
        if M.e: P.add(tornio([(.139,-.018),(.1445,-.012),(.1445,.075),(.142,.128),(.128,.150),(.004,.156)],36,c=tc(1.842),sz=1.10),'acciaio',osso=3); P.add(toro(tc(1.832),.144,.0095,'y',36,7,sz=1.10),'acciaio2',osso=3); P.add(toro(tc(1.90),.146,.004,'y',36,5,sz=1.10),'acciaio2',osso=3); calotta(P,'cuffia','stoffa',None,lambda a,u,y:-.004); y=.030
        else: cerchio(P,'acciaio','acciaio2',.026); y=.0
        # manico della pentola, da una parte, e coperchio di lato
        d=M.p(-PI/2-.15,y,.0); H(P,M,tubo([d,d+V3(-.07,.012,0)*M.k,d+V3(-.19,.030,-.01)*M.k],[.012*M.k,.012*M.k,.017*M.k],9,8),'cuoio'); H(P,M,sfera(M.p(-PI/2-.15,y,.008),(.012*M.k,.026*M.k,.030*M.k),10,7),'acciaio2'); d=M.p(PI/2,y,.0); H(P,M,tubo([d+V3(0,0,.030),d+V3(.040,0,.026)*M.k,d+V3(.040,0,-.026)*M.k,d+V3(0,0,-.030)],[.0085*M.k],7,12),'acciaio2')
        [H(P,M,sfera(M.p(a,y,.010),.008*M.k,7,5),'acciaio2',False) for a in (-.5,0,.5,PI-.4,PI+.4)]
        if M.e: P.add(sfera(tc(2.008),(.022,.016,.022),10,7),'cuoio',osso=3)
    def c(P):
        # botte
        guscio(P,'pelo',lambda a,y,u:.012+.030*math.sin(min(1,u*1.12)*PI)*(1-.3*abs(math.cos(a)))-.0045*(abs(math.sin(a*8))<.13),bordo=None,scollo=1.47,ncol=96,nr=16); [P.add(tubo([sulb(a,y,o) for a in np.linspace(0,TAU,48,endpoint=False)],[.011],7,48,chiuso=True,flat=.55,su=(0,0,1)),'acciaio2',osso=osso_busto) for y,o in ((1.105,.030),(1.20,.043),(1.37,.046),(1.455,.034))]
        emblema(P,Q1(tornio([(.0,.5),(.45,.45),(.5,0)],12,asse='z'),'cuoio'),.032,1.285,.042); emblema(P,boccale(),.052,1.155,.055,a=.85); [striscia(P,[(s*.46,1.45),(s*.62,1.50),(s*1.15,1.558)],.015,'cuoio',.030) for s in (-1,1)]
        sp(P,muovi(tornio([(.0,.30),(.5,.26),(.95,.05),(1.04,.02),(1.02,-.06),(.9,-.02)],24,asse='z'),base(V3(.72,.66,.12)),A_(-.005,-.012),.125),'acciaio'); sp(P,muovi(tornio([(.0,.62),(.17,.58),(.20,.46),(.10,.36),(.12,.25)],12,asse='z'),base(V3(.72,.66,.12)),A_(-.005,-.012),.125),'cuoio'); sp(P,muovi(toro((0,0,0),1.03,.05,'z',26,6),base(V3(.72,.66,.12)),A_(-.005,-.012),.125),'acciaio2'); manica_l(P,'stoffa','cuoio',.108)
    def g(P): mano(P,0,{'acciaio':'cuoio2','acciaio2':'cuoio2','oro':'cuoio2','cuoio':'stoffa'}); manica(P,'pelo',None,bugna=lambda a,u:.007*math.sin(u*PI)-.0035*(abs(math.sin(a*5))<.16),n=60); polso(P,(-.235,-.125,-.03),'acciaio2',.0075); lungo(P,boccale(),-.080,.022,.018)
@tema('boscaiolo')
class _:
    def e(P,M):
        if M.e: calotta(P,'cuffia','stoffa',None,lambda a,u,y:.010+.004*math.sin(a*22),ncol=88); [P.add(tubo([sul(q,y,.018)[0] for q in np.linspace(-PI,PI,60,endpoint=False)],[.015],7,chiuso=True,k=60,bugna=lambda u,a:1+.10*math.sin(u*TAU*22)),'stoffa',osso=3) for y in (1.850,1.872)]; P.add(sfera(tc(1.998,-.01),(.038,.036,.038),12,8),'lana',osso=3); [ciuffo(P,tc(1.998,-.01),(math.sin(a)*math.cos(b),math.sin(b)+.3,math.cos(a)*math.cos(b)),.054,.014,'lana',n=5,k=4) or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for b in (.0,.7) for a in giro(8,b)]
        else: cerchio(P,'stoffa','lana',.022); [M_(P,M,Q1(sfera((0,0,0),1,10,7),'lana'),a,.012,.020,.010) for a in (1.9,-1.9)]
        M_(P,M,accetta(),1.05,.018 if M.e else .0,.055,.026,euler(0,0,.65))
        R=random.Random(5)
        for s in (-1,1): H(P,M,muovi(foglia(),base(M.n(s*2.0)+V3(0,.2,0))@euler(0,0,s*.6),M.p(s*2.0,.012,.020),.060*M.k),'stoffa2')
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.006+.004*(math.sin(a*14)>0),bordo='cuoio',ncol=84,scollo=1.47); [P.add(tubo([sulb(a,y,.010) for a in np.linspace(0,TAU,44,endpoint=False)],[.0055],5,44,chiuso=True),'scuro',ol=False,osso=osso_busto) for y in (1.14,1.21,1.28,1.35,1.42)]; [striscia(P,[(a,1.09),(a,1.30),(a,1.50)],.0055,'scuro',.010,ol=False) for a in giro(12,.26)]
        bretelle_(P,'cuoio2',.014,.40); cintura(P,'cuoio2','acciaio'); pelliccia(P,l=.060,spalle=False); manica_l(P,'stoffa','cuoio'); bottoni(P,0,(1.45,1.385,1.32,1.255,1.19,1.13),.0095,'osso')
        emblema(P,accetta(),.085,1.13,.040,a=-.95,R=euler(0,0,.15)); [sp(P,tubo([A_(-.055,.03,z),A_(.075,-.045,z*1.2)],[r,r*.95],10,3),'pelo') for z,r in ((-.040,.026),(.022,.028))]; [sp(P,sfera(A_(.077,-.046,z*1.2),(.008,r*.86,r*.86),10,6),'lana',ol=False) for z,r in ((-.040,.026),(.022,.028))]; sp(P,tubo([A_(-.050,.055,-.075),A_(.070,-.012,-.010)],[.026,.024],10,3),'capelli')
    def g(P): mano(P,0,{'acciaio':'cuoio2','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'stoffa',None,bugna=lambda a,u:.004*(math.sin(a*7)>0),n=42); polso(P,(-.225,-.03),'lana',.012); polso(P,(-.17,-.10),'scuro',.0045); lungo(P,accetta(),-.135,.050,.012,euler(0,0,PI+.35)); nocche(P,'cuoio2',.012)
@tema('minatore')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','acciaio2',lambda a,u,y:.008); costola(P,'acciaio2',r=.012); costola(P,'acciaio2',PI/2,-PI/2,r=.012); tesa(P,1.20,'acciaio',1.836,.014,0,None,.35); borchie(P,giro(12,.26),1.856,.0085); cinghia(P)
        else: cerchio(P,'acciaio','acciaio2',.022); borchie_f(P,M,10)
        M_(P,M,candela(),0,.050 if M.e else .004,.046,.026); M_(P,M,Q1(sfera((0,-.55,0),(.55,.22,.50),12,7),'bianco'),0,.050 if M.e else .004,.046,.026)
        due_lati(P,M,piccone(),1.35,.030 if M.e else .0,.050,.020,euler(0,0,.4))
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.007+.004*math.sin(a*3+y*26),bordo='cuoio2',scollo=1.44); G=[[sulb(a,lerp(1.12,1.42,v),.020+.010*math.sin(v*PI)) for a in np.linspace(-.72,.72,13)] for v in np.linspace(0,1,7)]; W,F=griglia(np.array(G)); m=len(W); P.add((np.vstack([W,W*V3(.94,1,.94)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'acciaio',osso=osso_busto); [ce(P,a,y,sfera((0,0,0),.0095,7,5),'acciaio2',False,.032) for a in (-.62,.62) for y in (1.15,1.27,1.39)]
        striscia(P,[(.95,1.54),(.45,1.45),(0,1.36),(-.5,1.25),(-1.1,1.14)],.020,'lana',.034,k=40); w=P.p[-1]; P.p[-1]=(*rumore((w[0],w[1]),.003,60),*w[2:]); cintura(P,'cuoio2','acciaio2'); emblema(P,piccone(),.080,1.29,.040,R=euler(0,0,.55)); emblema(P,candela(),.040,1.13,.040,a=-.85)
        cupola(P,'acciaio','acciaio2',1,.128); [spalla(P,sfera((math.sin(a)*.131,-.035,math.cos(a)*.131),.010,7,5),'acciaio2',ol=False) for a in giro(9)]; spalla(P,tornio([(.100,-.150),(.118,-.145),(.122,-.09),(.112,-.04)],22,tappi=False),'cuoio')
        [spalla_q(P,cristalli(5,k+2),base(V3(0,0,1),su=NAP),A_(-.02+.02*k,-.022,.04-.075*k),.075) for k in (0,1)]
    def g(P): mano(P,0,{'acciaio':'acciaio2'}); manica(P,'cuoio','cuoio2'); g2(P,muovi(piastra([(-.036,.085),(.036,.085),(.040,0),(.026,-.095),(-.026,-.095),(-.040,0)],.014,.005,'xy',bomb=.010),base(V3(1,.10,0)),(.080,-.130,0)),'acciaio'); lungo(P,piccone(),-.13,.052,.020); polso(P,(-.215,-.045),'lana',.008); nocche(P,'acciaio',.012)
# ================================================================ NON COMUNI
def cresta_c(P,M,slot='stoffa',l=.10,n=17):
    """cresta oplita, dritta come una spazzola"""
    if M.e:
        for i in range(n): q=lerp(-.80,1.95,i/(n-1)); d=V3(0,math.cos(q),-math.sin(q)); p=TC+d*TR*1.02; P.add(tubo([p,p+d*l*.6,p+d*l*(1.1-.2*abs(i/(n-1)-.4))+V3(0,0,-.012)],[.020,.021,.008],6,5,flat=.55,su=(1,0,0)),slot if i%4 else 'bianco',osso=3)
        P.add(tubo([TC+V3(0,math.cos(q),-math.sin(q))*TR*1.03 for q in np.linspace(-.95,2.05,20)],[.015],8,20),'oro',osso=3)
    else: [H(P,M,tubo([M.p(a,.0,.0),M.p(a,.055,.025),M.p(a,.095,.030)],[.020*M.k,.022*M.k,.010*M.k],6,5,flat=.5,su=np.cross(M.n(a),(0,1,0))),slot if i%4 else 'bianco') for i,a in enumerate(np.linspace(PI-1.2,PI+1.2,13))]
@tema('oplita')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'chiuso','acciaio','oro',lambda a,u,y:.006); P.add(muovi(piastra([(-.018,.050),(.018,.050),(.013,-.055),(0,-.075),(-.013,-.055)],.016,.006,'xy'),euler(-.06),(0,1.800,.152)),'acciaio',osso=3)
            [P.add(tubo([sul(s*q,y,.010)[0] for q,y in ((.10,1.846),(.35,1.858),(.62,1.846),(.80,1.815))],[.004,.010,.009,.003],7,14),'oro',osso=3) for s in (-1,1)]
        else: cerchio(P,'acciaio','oro',.022); [H(P,M,tubo([M.p(s*q,y,.013) for q,y in ((.05,-.004),(.35,.010),(.7,.0),(1.0,-.014))],[.003,.009,.008,.003],7,12),'oro') for s in (-1,1)]
        cresta_c(P,M)
    def c(P):
        guscio(P,'acciaio',r_muscoli,bordo='oro',ncol=72,nr=26); cintura(P,'cuoio','oro'); falda_c(P,'bianco',1.075,.950,15,1.75,.021); [P.add(sfera(sulb(a,1.036,.032)+V3(0,-.045,0),.0085,7,5),'oro',ol=False,osso={0:.5,1:.5}) for a in np.linspace(-1.5,1.5,11)]
        emblema(P,Q1(tornio([(0,.30),(.55,.24),(.95,.05),(1.1,.03),(1.08,-.05)],26,asse='z'),'oro'),.070,1.375,.014); emblema(P,Q1(piastra([(0,.75),(-.62,-.62),(-.40,-.62),(0,.28),(.40,-.62),(.62,-.62)],.18,.04,'xy'),'stoffa'),.066,1.378,.036)
        P.add(tubo([sulb(PI-1.2,1.55,.02),sulb(PI,1.52,.045),sulb(PI+1.2,1.55,.02)],[.020,.030,.020],8,14),'stoffa',osso={2:.8,1:.2}); G=[[V3(x*(1+.35*v),1.525-.44*v,-.195-.055*v-.012*math.sin(x*42)*v) for x in np.linspace(-.150,.150,17)] for v in np.linspace(0,1,8)]; W,F=griglia(np.array(G)); m=len(W); P.add((np.vstack([W,W-V3(0,0,.008)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'stoffa',osso={1:.7,2:.3})
        cupola(P,'acciaio','oro',1,.124); [spalla(P,tubo([(math.sin(a)*.112,-.05,math.cos(a)*.112),(math.sin(a)*.124,-.10,math.cos(a)*.124),(math.sin(a)*.122,-.155,math.cos(a)*.122)],[.018,.019,.015],6,4,flat=.35,su=(math.sin(a),0,math.cos(a))),'bianco') for a in giro(13)]
    def g(P): mano(P,1,{'stoffa':'cuoio'}); manica(P,'acciaio','oro',bugna=lambda a,u:.007*max(0,math.cos(a-PI/2))**3*math.sin(u*PI),n=24); [g2(P,tubo([(math.sin(PI/2+s*.5*q)*.0,0,0),(.0,0,0)] if 0 else [(.074,-.22,0),(.086,-.16,s*.020),(.090,-.09,s*.030),(.094,-.03,s*.012)],[.003,.006,.006,.003],6,12),'oro') for s in (-1,1)]; nocche(P,'oro',.011); polso(P,(-.238,),'stoffa',.010)
@tema('giullare')
class _:
    def e(P,M):
        if M.e: calotta(P,'cuffia','stoffa','oro',lambda a,u,y:.009+.004*math.sin(a*6)*u,rb=.008)
        else: cerchio(P,'stoffa','oro',.020)
        # tre corni molli con i sonagli
        for a,s in ((PI/2,'stoffa'),(-PI/2,'stoffa2'),(PI,'oro' if 0 else 'stoffa2')):
            n=M.n(a) if a!=PI else V3(0,0,-1); b=tc(1.935)+n*.055 if M.e else M.p(a,.0,-.012); k=M.k; pts=[b,b+(n*.06+V3(0,.085,0))*k,b+(n*.155+V3(0,.085,0))*k,b+(n*.200+V3(0,-.02,.012))*k]; H(P,M,tubo(pts,[.068*k,.052*k,.034*k,.010*k] if M.e else [.040*k,.044*k,.030*k,.010*k],11,16,bugna=lambda u,q:1+.05*math.sin(u*24)),s); metti(P,sonaglio(),None,b+(n*.203+V3(0,-.040,.012))*k,.024*k,M.osso); H(P,M,muovi(toro((0,0,0),.036*k,.007*k,'y',14,5),base(V3(0,1,0)) if 0 else None,b+(n*.170+V3(0,.055,.004))*k),'oro',False)
        for i,a in enumerate(giro(12)): M_(P,M,Q1(piastra([(-.8,.6),(.8,.6),(0,-1.1)],.14,.03,'xy'),'stoffa2' if i%2 else 'oro'),a,-.004 if M.e else -.026,.030,.010)
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.006,bordo='oro',ncol=64,quale=lambda a,y:'stoffa' if (a>0)==(y>1.27) else 'stoffa2'); cintura(P,'oro','oro',h=.014)
        for a in (-.42,.42,-1.15,1.15): [ce(P,a,y,piastra([(0,.042),(-.028,0),(0,-.042),(.028,0)],.010,.002,'xy'),'oro' if (a>0)==(y>1.27) else 'bianco',True,.010) for y in (1.16,1.245,1.33,1.415)]
        bottoni(P,0,(1.44,1.36,1.28,1.20,1.13),.014,'bianco')
        for i,a in enumerate(giro(10,.31)): w=tubo([sulb(a,1.560,-.012),sulb(a,1.535,.030),sulb(a,1.455,.040)],[.030,.034,.003],7,6,flat=.4,su=nb(a,1.5)); P.add(w,'oro' if i%2 else 'stoffa2',osso={2:.7,1:.3}); metti(P,sonaglio(),None,sulb(a,1.440,.042),.015,{2:.7,1:.3})
        for i in range(9): a=lerp(-1.4,1.4,i/8); P.add(tubo([sulb(a,1.08,.004),sulb(a,1.045,.020),sulb(a,1.036,.026)+V3(0,-.075,0)],[.030,.032,.003],7,6,flat=.35,su=nb(a,1.08)),'stoffa' if i%2 else 'stoffa2',osso={0:.5,1:.5})
        spalla(P,tornio([(.090,-.10),(.128,-.075),(.142,-.02),(.122,.045),(.070,.088),(.003,.100)],24),'stoffa2'); [spalla(P,tubo([(math.sin(a)*.045,.093,math.cos(a)*.045),(math.sin(a)*.128,.030,math.cos(a)*.128),(math.sin(a)*.146,-.03,math.cos(a)*.146),(math.sin(a)*.104,-.095,math.cos(a)*.104)],[.004,.013,.014,.006],5,9),'oro') for a in giro(8)]
    def g(P): mano(P,1,{'stoffa':'stoffa2','acciaio':'oro','cuoio':'stoffa'}); manica(P,'stoffa',None); [g2(P,tubo([(math.sin(a)*r0,y0,math.cos(a)*r0),(math.sin(a)*r0*1.25,y0+.035,math.cos(a)*r0*1.25),(math.sin(a)*r0*1.5,y0+.050,math.cos(a)*r0*1.5)],[.024,.022,.002],6,5,flat=.4,su=(math.sin(a),-1,math.cos(a))),'oro' if i%2 else 'stoffa2') for r0,y0 in ((.080,-.045),) for i,a in enumerate(giro(10))]; [lungo_a(P,Q1(piastra([(0,1),(-.65,0),(0,-1),(.65,0)],.2,.04,'xy'),'oro'),a,y,.024) for a in (PI/2,PI/2+1.1,PI/2-1.1) for y in (-.10,-.165)]; gq(P,sonaglio(),None,(.100,-.055,0),.016); polso(P,(-.235,),'oro',.007)
@tema('corsaro')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'corto','stoffa2',None,lambda a,u,y:.008+.010*math.sin(u*PI))
            # tricorno: tre falde rialzate
            R=[]
            f3=lambda a:(.5+.5*math.cos(3*(a-0)))   # 1 sulle punte
            for q,al in ((.98,0),(1.12,.004),(1.30,.030),(1.46,.085),(1.47,.095),(1.44,.090),(1.26,.030),(1.05,.0)): R.append([(math.sin(a)*TR[0]*(1+(q-1)*(.52+.78*f3(a))),1.836+al*(1.12-.62*f3(a)),TC[2]+math.cos(a)*TR[2]*(1+(q-1)*(.52+.78*f3(a)))) for a in np.linspace(0,TAU,48,endpoint=False)])
            W,F=griglia(np.array(R),True); P.add((W,[g[::-1] for g in F]),'stoffa2',osso=3); P.add(tubo(np.array(R[4]),[.0075],6,chiuso=True,k=48),'oro',osso=3); P.add(tubo([sul(q,1.838,.004)[0] for q in np.linspace(-PI,PI,36,endpoint=False)],[.012],7,chiuso=True,k=36),'stoffa',osso=3); yt=.030
            P.add(tubo([sul(PI-.3,1.83)[0],V3(.05,1.77,-.19),V3(.07,1.69,-.20)],[.020,.024,.004],7,8,flat=.5),'stoffa',osso=3)
        else: cerchio(P,'stoffa2','oro',.022); yt=.004
        M_(P,M,ossa_x(),.62 if M.e else 0,.045 if M.e else yt,.042 if M.e else .044,.052 if M.e else .016)
        for i,(l,s) in enumerate(((.20,'stoffa'),(.16,'bianco'))): p=M.p(-1.35,.05 if M.e else .01,.036 if M.e else .010); H(P,M,tubo([p,p+V3(-.02,.09,-.05)*M.k*(l/.16),p+V3(-.02,.13,-.14)*M.k*(l/.16),p+V3(.0,.10,-.22)*M.k*(l/.16)],[.010*M.k,.030*M.k,.028*M.k,.004],8,12,flat=.35,su=(1,.3,0)),s)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.012,bordo='oro',scollo=1.48,quale=lambda a,y:'bianco' if abs(a)<.34 else 'stoffa2',ncol=64); [striscia(P,[(s*.36,1.47),(s*.35,1.30),(s*.36,1.09)],.009,'oro',.018) for s in (-1,1)]; [bottoni(P,s*.55,(1.43,1.365,1.30,1.235,1.17),.0105) for s in (-1,1)]; cintura(P,'cuoio','oro',h=.026,orn=(ossa_x(),.044)); P.add(tubo([sulb(a,1.125,.022) for a in np.linspace(0,TAU,44,endpoint=False)],[.022],8,44,chiuso=True,bugna=lambda u,a:1+.08*math.sin(u*60+a*3)),'stoffa',osso=osso_busto)
        striscia(P,[(.95,1.54),(.45,1.44),(0,1.34),(-.5,1.23),(-1.0,1.13)],.017,'cuoio',.026); emblema(P,Q1(scatola((0,0,0),(1,.8,.2),.06),'oro'),.026,1.40,.040,a=.27); emblema(P,coltello(),.105,1.33,.038,a=-.04,R=euler(0,0,-.75)@euler(0,PI/2,0))
        colletto(P,'stoffa2','oro',.060,.100,.030,.5); P.add(rumore(sfera((0,1.53,.140),(.045,.042,.026),12,8),.008,30),'bianco',osso={2:.7,1:.3}); [P.add(tubo([(s*.012,1.52,.150),(s*.028,1.47,.172),(s*.034,1.43,.182)],[.018,.022,.003],7,6,flat=.4,su=(0,0,1)),'bianco',osso={2:.5,1:.5}) for s in (-1,1)]
        manica_l(P,'stoffa2','oro',.118); spalline(P,'oro','oro',.098,20)
    def g(P): mano(P,1,{'stoffa':'cuoio','acciaio':'cuoio','oro':'oro'}); manica(P,'stoffa2',None,y1=-.09); paramano(P,'stoffa2','oro',-.13,.100); [g2(P,sfera((math.sin(a)*.102,-.085,math.cos(a)*.102),.0095,8,5),'oro') for a in (PI/2,PI/2-.55,PI/2+.55)]; [g2(P,tubo([(math.sin(a)*.060,-.225,math.cos(a)*.060),(math.sin(a)*.076,-.255,math.cos(a)*.076),(math.sin(a)*.082,-.285,math.cos(a)*.082)],[.017,.018,.006],6,5,flat=.4,su=(math.sin(a),0,math.cos(a))),'bianco') for a in giro(11)]
@tema('gladiatore')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'aperto','acciaio','oro',lambda a,u,y:.006); tesa(P,1.38,'acciaio',1.838,.012,0,'oro',.10); costola(P,'oro',r=.010)
            # lama-cresta che piega avanti
            W,F=piastra([(.115,1.930),(.150,2.010),(.120,2.075),(.02,2.090),(-.10,2.060),(-.175,1.965),(-.185,1.900),(-.08,1.955),(.04,1.960)],.020,.007,'yz'); P.add((W,F),'acciaio2',osso=3); [ciuffo(P,(0,lerp(2.080,1.985,i/9)+.010*math.sin(i/9*PI),lerp(.09,-.17,i/9)),(0,1,-.6-.1*i),.070,.018,'stoffa',n=6,k=4,su=(1,0,0)) or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for i in range(10)]
            [P.add(sfera(sul(s*1.1,1.880,.010)[0],(.016,.024,.024),10,7),'oro',osso=3) for s in (-1,1)]
        else: cerchio(P,'acciaio','oro',.022); [ciuffo(P,M.p(a,.012,.0),M.n(a)*.4+V3(0,1,0),.10,.020,'stoffa',su=np.cross(M.n(a),(0,1,0))) for a in np.linspace(PI-1.1,PI+1.1,11)]; borchie_f(P,M,12)
        # grata sugli occhi, rialzata sulla fronte
        for i in range(5): a=lerp(-.42,.42,i/4); H(P,M,tubo([M.p(a,.020 if M.e else -.016,.046 if M.e else .014),M.p(a,.062 if M.e else .024,.028 if M.e else .016)],[.0055*M.k],5,3),'oro')
        for y,o in ((.022,.046),(.060,.030)) if M.e else ((-.014,.015),(.022,.017)): H(P,M,tubo([M.p(q,y,o) for q in np.linspace(-.5,.5,12)],[.0065*M.k],6,12),'oro')
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.005,bordo='cuoio2',scollo=1.40); [striscia(P,[(s*.85,1.545),(s*.38,1.42),(0,1.33)],.018,'cuoio2',.014) for s in (-1,1)]; [striscia(P,[(s*2.3,1.545),(s*2.75,1.42),(s*PI,1.33)],.018,'cuoio2',.014) for s in (-1,1)]; [striscia(P,[(0,1.33),(s*.6,1.27),(s*1.5,1.24),(s*2.5,1.27),(s*PI,1.33)],.018,'cuoio2',.014,k=26) for s in (-1,1)]
        emblema(P,Q1(tornio([(0,.42),(.4,.36),(.72,.16),(1.05,.06),(1.12,-.04),(1.0,-.08)],24,asse='z'),'acciaio'),.085,1.335,.020); [emblema(P,Q1(sfera((math.sin(a)*.86,math.cos(a)*.86,.14),.10,7,5),'oro',False),.085,1.335,.020) for a in giro(8)]; cintura(P,'acciaio','oro',h=.034); falda_c(P,'cuoio',1.065,.955,13,1.6,.020,mat=('cuoio','cuoio2'))
        # una spalla sola grande con lo scudo, l'altra a fasce
        cupola(P,'acciaio','oro',4,.132,lung=.034,slot2='cuoio2'); sp(P,muovi(piastra([(-.11,-.03),(.11,-.03),(.13,.06),(.07,.115),(-.07,.115),(-.13,.06)],.014,.005,'xy',bomb=.012),euler(0,PI/2-.25,0)@euler(-.10),(.222,1.590,0)),'acciaio'); [sp(P,tubo([A_(.01,.0,z),A_(.045,.05,z*1.2),A_(.075,.105,z*1.3)],[.018,.013,.0015],7,6),'oro') for z in (-.055,0,.055)]
        [ce(P,s*.62,1.45,sfera((0,0,0),.011,8,5),'oro',False,.030) for s in (-1,1)]
    def g(P): mano(P,1,{'stoffa':'cuoio'}); manica(P,'acciaio','oro',bugna=lambda a,u:.010*(1-(u*6)%1),k=31,r1=.090); [corno_g(P,y,.045,.012,'oro',0,.6) for y in (-.19,-.13,-.07)]; nocche(P,'oro',.012,punta=.022); [g2(P,tubo([(math.sin(a)*.064,-.232,math.cos(a)*.064),(math.sin(a+.7)*.070,-.262,math.cos(a+.7)*.070)],[.008],6,4),'stoffa') for a in giro(9)]
@tema('cinghiale')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','cuoio','oro',lambda a,u,y:.005); [ciuffo(P,sul(a,y,.0)[0],sul(a,y)[1]*.55+V3(0,-.85,-.15),.080,.026,'pelo' if (i+k)%2 else 'capelli') or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for k,y in enumerate((1.92,1.86,1.79,1.73)) for i,a in enumerate(np.linspace(1.15,TAU-1.15,9))]
        else: cerchio(P,'cuoio','oro',.020); [H(P,M,tubo([M.p(a,.012,0),M.p(a,-.02,.030),M.p(a+.05,-.075,.026)],[.020*M.k,.022*M.k,.003],6,6,flat=.5,su=np.cross(M.n(a),(0,1,0))),'pelo' if i%2 else 'capelli') for i,a in enumerate(np.linspace(1.1,TAU-1.1,13))]
        testa_bestia(P,M,cinghiale(),.235,.052 if M.e else .024,-.030 if M.e else -.004,.02)
        if M.e: cresta_t(P,M,.05,1.9,lambda u:.075*(1-.4*u),'capelli',11,.5,.8,.018)
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.005+.004*math.sin(a*7),bordo='cuoio2'); pelliccia(P,l=.085); cintura(P,'cuoio2','oro',h=.026,orn=(cinghiale(),.082,.004)); [striscia(P,[(s*.10,1.44),(s*.38,1.33),(s*.95,1.20)],.013,'cuoio2',.012) for s in (-1,1)]
        for i,(a,y) in enumerate(((.62,1.47),(.40,1.435),(.18,1.41),(-.18,1.41),(-.40,1.435),(-.62,1.47))): s=1 if a>0 else -1; P.add(tubo([sulb(a,y,.020),sulb(a,y-.030,.034),sulb(a-.05*s,y-.068,.024)],[.013,.011,.001],7,6),'osso',osso=osso_busto)
        emblema(P,nodo(),.055,1.315,.018); sp(P,tubo([A_(-.02,.0,.06),A_(.07,.01,.09),A_(.115,.085,.08),A_(.09,.150,.045)],[.026,.025,.018,.002],9,12),'osso'); sp(P,tubo([A_(-.02,.0,-.06),A_(.065,.0,-.09),A_(.105,.060,-.085),A_(.085,.110,-.055)],[.022,.021,.015,.002],9,12),'osso')
    def g(P): mano(P,1,{'stoffa':'cuoio'}); manica(P,'cuoio','cuoio2'); lungo(P,cinghiale(),-.125,.115,-.004,euler(0,0,PI)); [g2(P,*(lambda Q:(Q.p[0][:2],SLOT[Q.p[0][2]]))(_cf(a,q))) for q in range(2) for a in giro(13)]; nocche(P,'osso',.010,punta=.026)
# ================================================================ RARI
@tema('squalo')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.005); cima(P,M,pinna('acciaio'),.115,-.004,-.020)
        else: cerchio(P,'acciaio','oro',.018); metti(P,pinna('acciaio'),euler(0,PI,0)@euler(0,PI,0),M.p(PI,.0,-.03),.085,None)
        testa_bestia(P,M,squalo(),.225,.040 if M.e else .018,-.030 if M.e else -.004,.02)
        for s in (-1,1): [H(P,M,tubo([M.p(s*(1.55+.22*k),.018,.006),M.p(s*(1.62+.22*k),-.012,.012),M.p(s*(1.55+.22*k),-.040,.008)],[.003,.0075*M.k,.003],5,7),'gemma',False) for k in range(3)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.6+.004,bordo='oro',ncol=64,nr=26,quale=lambda a,y:'bianco' if abs(a)<.40-.5*(y-1.3) and y<1.47 else 'acciaio'); cintura(P,'cuoio','oro')
        for i in range(15): a=lerp(-1.30,1.30,i/14); y=1.475-.055*math.cos(a*1.1); P.add(tubo([sulb(a,y,.012),sulb(a,y-.030,.026),sulb(a,y-.056-.018*math.cos(a*1.2),.022)],[.0165,.012,.001],5,5,flat=.55,su=nb(a,y)),'osso',osso=osso_busto)
        striscia(P,[(-1.3,1.462),(-.6,1.432),(0,1.422),(.6,1.432),(1.3,1.462)],.007,'cuoio',.016,k=30); [striscia(P,[(s*(1.02+.13*k),1.385),(s*(.95+.13*k),1.33),(s*(1.02+.13*k),1.275)],.0065,'gemma',.010,ol=False) for s in (-1,1) for k in range(3)]
        cupola(P,'acciaio','oro',2,.126); spalla_q(P,pinna('acciaio'),base(V3(.0,.0,1),su=NAP),A_(-.012,-.020,.010),.135); dietro(P,pinna('acciaio'),.165,1.40,-.170,euler(-PI/2+.15)@euler(0,0,0)); emblema(P,gemmone(),.024,1.345,.012)
    def g(P): mano(P,3); manica(P,'acciaio','oro',bugna=lambda a,u:.005*math.sin(u*PI)); gq(P,pinna('acciaio'),euler(0,0,-PI/2+.42)@euler(0,PI/2*0,0),(.070,-.130,0),.105); [g2(P,tubo([(math.sin(a)*.066,-.225,math.cos(a)*.066),(math.sin(a)*.082,-.250,math.cos(a)*.082),(math.sin(a)*.074,-.280,math.cos(a)*.074)],[.012,.009,.001],5,5),'osso') for a in giro(9)]; artigli(P,'osso')
@tema('daimyo')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'corto','acciaio','oro',lambda a,u,y:.006+.004*abs(math.cos(a*6)),ncol=72)
            for k in range(4):      # paranuca a lamelle
                R=[[(math.sin(a)*TR[0]*(1.03+.10*k+.10*v),1.832-.032*k-.034*v,TC[2]+math.cos(a)*TR[2]*(1.03+.10*k+.10*v)) for a in np.linspace(.92,TAU-.92,30)] for v in (0,1)]; R+=[[tuple(V3(*q)-V3(0,.006,0)) for q in r] for r in R[::-1]]; W,F=griglia(np.array(R),False,True); P.add((W,F),'acciaio' if k%2==0 else 'acciaio2',osso={3:.85,2:.15}); P.add(tubo(np.array(R[1]),[.0055],5,30),'stoffa',osso={3:.85,2:.15})
            for s in (-1,1): p=sul(s*.95,1.835,.012)[0]; P.add(tubo([p,p+V3(s*.040,.035,.012),p+V3(s*.055,.085,-.012)],[.026,.024,.004],8,8,flat=.35,su=(0,0,1)),'oro',osso=3)
            P.add(sfera(tc(1.985),(.020,.014,.020),10,7),'oro',osso=3); visiera(P,'acciaio2',1.840,.150,.105,.052,.30)
        else: cerchio(P,'acciaio','oro',.022); [H(P,M,muovi(scatola((0,0,0),(.030,.050,.010),.003,1),base(M.n(a)+V3(0,.25,0)),M.p(a,-.034,.016)),'acciaio2' if i%2 else 'acciaio') for i,a in enumerate(np.linspace(1.1,TAU-1.1,13))]
        # grandi corna piatte e disco sulla fronte
        for s in (-1,1): p=M.p(0,.050 if M.e else .010,.018); H(P,M,tubo([p,p+V3(s*.055,.030,.004)*M.k,p+V3(s*.120,.110,-.004)*M.k,p+V3(s*.135,.215,-.02)*M.k],[.013*M.k,.018*M.k,.019*M.k,.002],7,14,flat=.35,su=(0,0,1)),'oro')
        M_(P,M,Q1(tornio([(0,.25),(.6,.2),(1,.02),(.95,-.1)],20,asse='z'),'stoffa'),0,.050 if M.e else .010,.030,.022); M_(P,M,Q1(stella((0,0,.15),.75,.34,8,.18),'gemma',False),0,.050 if M.e else .010,.030,.024)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.005+.010*(1-(u*8)%1),bordo='oro',ncol=52,nr=49); [ce(P,a,y,scatola((0,0,0),(.007,.030,.008),.001,1),'stoffa',False,.018) for y in (1.115,1.18,1.245,1.31,1.375,1.44) for a in giro(18,.17)]; cintura(P,'stoffa2','oro',h=.026); P.add(tubo([sulb(0,1.085,.030),sulb(.12,1.045,.040),sulb(.18,1.036,.034)+V3(0,-.075,0)],[.018,.022,.012],7,8,flat=.5),'stoffa',osso={0:.5,1:.5})
        for a0 in (-1.05,-.35,.35,1.05):
            for k in range(3): ce(P,a0,1.036,scatola((0,.018-.034*k,.018+.010*k),(.115+.006*k,.036,.010),.003,1),'acciaio' if k%2==0 else 'acciaio2',True,.0); [setattr(P,'p',P.p[:-1]+[(*P.p[-1][:4],{0:.5,1:.5},40)])]
        emblema(P,Q1(tornio([(0,.12),(.9,.10),(1,.0),(.95,-.05)],26,asse='z'),'oro'),.058,1.385,.020); emblema(P,mezzaluna(),.050,1.385,.030)
        # sode: grandi scudi rettangolari sulle spalle
        for k in range(5): sp(P,muovi(scatola((0,0,0),(.180+.006*k,.046,.014),.004,1),euler(0,PI/2,0)@euler(-.30),(.300+.018*k,1.600-.040*k,-.003)),'acciaio' if k%2==0 else 'acciaio2'); [sp(P,muovi(scatola((0,0,.010),(.008,.030,.006),.001,1),euler(0,PI/2,0)@euler(-.30),(.300+.018*k,1.600-.040*k,z)),'stoffa',ol=False) for z in (-.065,-.022,.022,.065)]
        spalla(P,sfera((0,.0,0),(.112,.100,.112),16,9),'acciaio2'); sp(P,tubo([(.292,1.628,-.096),(.292,1.632,0),(.292,1.628,.096)],[.010],7,7),'oro')
    def g(P): mano(P,3,{'gemma':'stoffa'}); manica(P,'stoffa2','oro'); [g2(P,muovi(scatola((0,0,0),(.020,.170,.012),.004,1),euler(0,a,0),(math.sin(a)*(.078),-.125,math.cos(a)*(.078))),'acciaio') for a in np.linspace(PI/2-1.1,PI/2+1.1,6)]; polso(P,(-.19,-.125,-.06),'stoffa',.0055); lungo(P,Q1(tornio([(0,.25),(.6,.2),(1,.02),(.95,-.1)],18,asse='z'),'oro'),-.09,.022,.020); nocche(P,'oro',.011)
@tema('farfalla')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.015)
        for s in (-1,1):
            f=lambda p:muovi(p,euler(0,.55,0)@euler(-.12),M.p(1.05,.022 if M.e else .004,-.004),.165*M.k); P.copia(ala_f(),f if s>0 else (lambda p:specchia(f(p))),M.osso); p=M.p(s*.16,.040 if M.e else .010,.010); H(P,M,tubo([p,p+V3(s*.025,.07,.030)*M.k,p+V3(s*.075,.13,.030)*M.k,p+V3(s*.105,.120,.030)*M.k],[.006*M.k,.0045*M.k,.004*M.k,.003*M.k],5,14),'oro'); H(P,M,sfera(p+V3(s*.105,.118,.030)*M.k,.010*M.k,8,6),'gemma',False)
        gem(P,M,0,.012 if M.e else 0,.020); [H(P,M,tubo([M.p(s*.12,.0,.012),M.p(s*.45,.022,.014),M.p(s*.85,.002,.012)],[.004,.007*M.k,.003],6,10),'oro') for s in (-1,1)]
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.004+.004*math.cos(a*8)*(1-u),bordo='oro',ncol=64); cintura(P,'stoffa','oro',orn=(gemmone(),.022)); cupola(P,'acciaio','oro',1,.122)
        for s in (-1,1): f=lambda p:muovi(p,euler(0,-.42,0),(.045,1.375,-.190),.40); P.copia(ala_f(),f if s>0 else (lambda p:specchia(f(p))),{2:.5,1:.5}); g=lambda p:muovi(p,base(nb(.06,1.385)),sulb(.05,1.385,.016),.115); P.copia(ala_f('acciaio'),g if s>0 else (lambda p:specchia(g(p))),osso_busto)
        P.add(tubo([sulb(0,1.46,.022),sulb(0,1.39,.030),sulb(0,1.30,.020)],[.006,.013,.003],8,8),'oro',osso=osso_busto); spalla_q(P,ala_f(),euler(0,.2,0)@euler(0,0,-.35),A_(-.02,.0,.0),.135); falda_c(P,'stoffa',1.075,.955,11,1.6,.026,mat=('stoffa','stoffa2'))
    def g(P): mano(P,3); manica(P,'stoffa2','oro',svaso=.020); gq(P,ala_f(),euler(0,-PI/2,0)@euler(0,0,1.25)@euler(0,.0,0) if 0 else euler(0,0,.12)@euler(0,.0,0),(.070,-.125,0),.120); lungo(P,gemmone(),-.13,.018,.006); nocche(P,'oro',.010); polso(P,(-.21,),'oro')
@tema('istrice')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.018)
        R=random.Random(12)
        L=[(a,y,l) for y,l,n in (((.055,.150,9),(.095,.165,7),(.010,.125,10),(.128,.150,4)) if M.e else ((.004,.125,12),(.012,.150,9))) for a in np.linspace(PI-1.65,PI+1.65,n)]
        for i,(a,y,l) in enumerate(L):
            d=M.n(a+R.random()*.16-.08)*.75+V3(0,.80,-.30); d/=np.linalg.norm(d); p=M.p(a,y,-.004); l*=M.k*(.9+.25*R.random()); H(P,M,tubo([p,p+d*l*.45],[.0085*M.k,.0095*M.k],5,2),'bianco' if i%2 else 'acciaio'); H(P,M,tubo([p+d*l*.45,p+d*l*.62],[.0095*M.k,.0085*M.k],5,2),'acciaio2'); H(P,M,tubo([p+d*l*.62,p+d*l],[.0085*M.k,.0008],5,2),'bianco')
        H(P,M,tubo([M.p(q,.004,.014) for q in np.linspace(-1.1,1.1,16)],[.004,.012*M.k,.004],7,16),'oro'); gem(P,M,0,.006,.019,o=.020)
    def c(P):
        guscio(P,'cuoio',lambda a,y,u:.004,bordo='oro'); [ce(P,a+(.13 if k%2 else 0),y,tubo([(0,.022,.004),(0,-.012,.016),(0,-.052,.012)],[.022,.024,.002],5,5,flat=.45,su=(0,0,1)),'acciaio' if (i+k)%3 else 'acciaio2',True) for k,y in enumerate((1.17,1.23,1.29,1.35,1.41,1.47)) for i,a in enumerate(giro(20))]; cintura(P,'cuoio2','oro'); cupola(P,'acciaio','oro',1,.124); R=random.Random(3)
        def aculeo(p,d,l,k):
            d=V3(*d); d/=np.linalg.norm(d); return [(tubo([p,p+d*l*.5],[.0095,.0105],5,2),'bianco' if k%2 else 'acciaio'),(tubo([p+d*l*.5,p+d*l*.66],[.0105,.0095],5,2),'acciaio2'),(tubo([p+d*l*.66,p+d*l],[.0095,.0008],5,2),'bianco')]
        for k in range(15): z=lerp(-.085,.085,(k%5)/4); r=k//5; p=A_(-.055+.045*r,.010-.022*r,z*(1-.15*r)); [sp(P,g,s) for g,s in aculeo(p,(.25+.42*r+R.random()*.2,1-.22*r,z*4-.25),.150+.03*R.random()-.01*r,k)]
        for k in range(18): x=lerp(-.13,.13,(k%6)/5); y=1.52-.075*(k//6); [P.add(g,s,osso=osso_busto) for g,s in aculeo(V3(x,y,-.150),(x*3.5,.75,-1),.150+.03*R.random(),k)]
        emblema(P,gemmone(),.028,1.40,.024)
    def g(P):
        mano(P,3); manica(P,'acciaio','oro'); R=random.Random(4)
        for k in range(15): a=PI/2+lerp(-.95,.95,(k%5)/4); y=-.205+.060*(k//5)+.012*((k%5)%2); r=lerp(.085,.061,(-.015-y)/.24); d=V3(math.sin(a)*.8,.75,math.cos(a)*.8); d/=np.linalg.norm(d); p=V3(math.sin(a)*r,y,math.cos(a)*r); l=.085+.03*R.random(); g2(P,tubo([p,p+d*l*.55],[.0075,.008],5,2),'bianco'); g2(P,tubo([p+d*l*.55,p+d*l*.7],[.008,.007],5,2),'acciaio2'); g2(P,tubo([p+d*l*.7,p+d*l],[.007,.0008],5,2),'bianco')
        artigli(P,'acciaio2')
@tema('gufo')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.004); [ciuffo(P,sul(a,y,.0)[0],sul(a,y)[1]*.45+V3(0,-.9,0),.066,.024,('acciaio2','acciaio','bianco')[(i+k)%3]) or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for k,y in enumerate((1.93,1.88,1.82,1.76)) for i,a in enumerate(np.linspace(.95,TAU-.95,11))]
        else: cerchio(P,'acciaio','oro',.018)
        testa_bestia(P,M,gufo(),.225,.060 if M.e else .030,-.030 if M.e else -.004,.06)
        for s in (-1,1): [H(P,M,tubo([M.p(s*(1.25+.24*i),.004,.004),M.p(s*(1.35+.24*i),.035-.01*i,.030),M.p(s*(1.55+.24*i),.045-.022*i,.060)],[.018*M.k,.022*M.k,.003],6,7,flat=.4,su=np.cross(M.n(s*1.4),(0,1,0))),('acciaio2','bianco','acciaio')[i]) for i in range(3)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004,bordo='oro'); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',1,.122)
        for k,y in enumerate((1.150,1.205,1.260,1.315,1.370,1.425)): n=13; [ce(P,lerp(-1.05,1.05,(i+.5*(k%2))/n),y,tubo([(0,.026,.004),(0,-.008,.016),(0,-.040,.010)],[.022,.025,.004],6,5,flat=.4,su=(0,0,1)),('bianco','acciaio2','acciaio')[(i+k)%3],True) for i in range(n)]
        emblema(P,gufo(),.120,1.425,.0,R=euler(.10)); dietro2(P,ala(6,1.,1.1,'acciaio','bianco',2),.32,1.42,.055,-.180,euler(0,-1.05,0)@euler(-.15))
        for q in range(3): [spalla(P,tubo([(math.sin(a)*(.118-.02*q),-.035+.045*q,math.cos(a)*(.118-.02*q)),(math.sin(a)*(.150-.02*q),-.075+.045*q,math.cos(a)*(.150-.02*q)),(math.sin(a)*(.150-.02*q),-.135+.045*q,math.cos(a)*(.150-.02*q))],[.024,.028,.004],6,5,flat=.4,su=(math.sin(a),0,math.cos(a))),('acciaio2','bianco','acciaio')[(i+q)%3]) for i,a in enumerate(giro(11-2*q,.3*q))]
    def g(P): mano(P,3); manica(P,'acciaio','oro'); [piuma_g(P,PI/2+q,y,.105,('acciaio2','bianco','acciaio')[i%3]) for i,(y,q) in enumerate([(yy,qq) for yy in (-.195,-.145,-.095,-.050) for qq in (-.75,-.25,.25,.75)])]; lungo(P,Q1(sfera((0,0,0),(1,1,.45),14,8),'gemma',False),-.20,.017,.004); artigli(P,'oro')
# ================================================================ EPICI
@tema('pipistrello')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.015)
        testa_bestia(P,M,pipi(),.250,.050 if M.e else .026,-.026 if M.e else -.004,.0)
        f=lambda p:muovi(p,euler(0,.75,0)@euler(-.15,0,-.10),M.p(1.35,.010,.0),.165*M.k); P.copia(ala_p(),f,M.osso); P.copia(ala_p(),lambda p:specchia(f(p)),M.osso)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.6+.004,bordo='oro',ncol=64,nr=24); cintura(P,'cuoio','oro',orn=(gemmone(),.024)); cupola(P,'acciaio','oro',2,.125,slot2='acciaio2')
        for s in (-1,1): f=lambda p:muovi(p,euler(0,-.35,0)@euler(0,0,.10),(.050,1.36,-.190),.46); P.copia(ala_p(),f if s>0 else (lambda p:specchia(f(p))),{2:.6,1:.4}); g=lambda p:muovi(p,base(nb(.10,1.385)),sulb(.08,1.375,.014),.115); P.copia(ala_p('oro','oro'),g if s>0 else (lambda p:specchia(g(p))),osso_busto)
        emblema(P,gemmone(),.022,1.405,.020); spalla_q(P,pipi(),base(V3(.75,.28,.55)),A_(-.010,-.034,.028),.170); colletto(P,'stoffa','oro',.075,.100,.032,.75)
    def g(P): mano(P,3); manica(P,'acciaio','oro'); f=euler(0,0,.20); gq(P,ala_p(),f,(.066,-.165,0),.125); lungo(P,pipi(),-.095,.095,-.004) if 0 else lungo(P,gemmone(),-.205,.015,.004); artigli(P,'osso'); polso(P,(-.13,),'oro')
@tema('alchimista')
class _:
    def e(P,M):
        if M.e: calotta(P,'cappuccio','cuoio','oro',lambda a,u,y:.010+.005*math.sin(a*5)*u); costola(P,'oro',r=.008)
        else: cerchio(P,'cuoio','oro',.020)
        occhialoni(P,M,.046 if M.e else .004,.038); R=random.Random(1)
        due_lati(P,M,ampolla('gemma'),1.25,.022 if M.e else .010,.040,.036)
        for i in range(4): a=PI+lerp(-.75,.75,i/3); H(P,M,tubo([M.p(a,-.01,.010),M.p(a,.05,.030),M.p(a,.115-.02*abs(i-1.5),.018)],[.010*M.k,.010*M.k,.008*M.k],8,6),'oro'); [H(P,M,sfera(M.p(a+.08*math.sin(k*2.),.125-.02*abs(i-1.5)+.026*k,.018),(.016-.0035*k)*M.k,8,6),'gemma',False) for k in range(3)]
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.006+.004*math.sin(a*4+y*20),bordo='oro',scollo=1.48); cintura(P,'cuoio','oro',h=.026); striscia(P,[(1.0,1.54),(.45,1.43),(0,1.33),(-.5,1.22),(-1.1,1.12)],.024,'cuoio',.012); striscia(P,[(2.1,1.54),(2.7,1.42),(PI,1.32),(3.9,1.22),(TAU-1.1,1.12)],.024,'cuoio',.012)
        for i,q in enumerate(np.linspace(.12,.88,5)): a,y=lerp(.90,-.95,q),lerp(1.515,1.145,q); emblema(P,ampolla(('gemma','stoffa','oro')[i%3]),.030,y,.050,a=a,R=euler(0,0,-.55)); emblema(P,Q1(scatola((0,0,0),(1.25,.45,.30),.05,1),'cuoio2'),.030,y,.055,a=a,R=euler(0,0,-.55))
        [emblema(P,ampolla(s),.036,1.075,.052,a=a) for a,s in ((.62,'stoffa'),(1.0,'gemma'))]; colletto(P,'cuoio','oro',.060,.099,.020,.45); cupola(P,'cuoio','oro',2,.124,slot2='stoffa2')
        sp(P,tubo([A_(-.02,.0,-.05),A_(-.02,.07,-.06),A_(.03,.11,-.03),A_(.07,.07,.02),A_(.06,.02,.05)],[.012],8,18),'oro'); spalla_q(P,ampolla('gemma'),euler(0,0,-.35),A_(.012,.060,.012),.068)
    def g(P):
        mano(P,3,{'acciaio':'cuoio2','acciaio2':'cuoio'}); manica(P,'cuoio','oro',svaso=.025); [lungo_a(P,ampolla(s),a,-.110,.030) for a,s in ((PI/2-.55,'stoffa'),(PI/2+.05,'gemma'),(PI/2+.65,'oro'))]; g2(P,tubo([(math.sin(q*TAU)*.079,-.108,math.cos(q*TAU)*.079) for q in np.linspace(0,1,20)],[.0085],6,20,flat=1),'cuoio2'); polso(P,(-.20,),'oro',.007); nocche(P,'oro',.010)
def serpi(P,M,L,r=.020):
    for i,(a,y,l,s) in enumerate(L):
        n=M.n(a); t=np.cross((0,1,0),n); b=M.p(a,y,-.006); k=M.k; pts=[b,b+(n*.030+V3(0,.045,0)+t*.022*s)*k*l,b+(n*.060+V3(0,.095,0)-t*.026*s)*k*l,b+(n*.105+V3(0,.120,0)+t*.010*s)*k*l,b+(n*.150+V3(0,.110,0)+t*.026*s)*k*l]; H(P,M,tubo(pts,[r*k*.95,r*k,r*.92*k,r*.75*k,r*.70*k],7,12),'acciaio' if i%2 else 'acciaio2'); d=pts[-1]-pts[-2]; d/=np.linalg.norm(d); B=base(d); q=lambda p:muovi(p,B,pts[-1]+d*.012*k,k); H(P,M,q(sfera((0,0,.004),(.0225,.0155,.0310),9,6)),'acciaio' if i%2 else 'acciaio2'); [H(P,M,q(sfera((x*.0125,.0085,.012),.0052,6,4)),'gemma',False) for x in (-1,1)]; H(P,M,q(tubo([(0,-.002,.026),(0,.000,.046)],[.0024,.001],4)),'stoffa',False)
@tema('medusa')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.004*abs(math.sin(a*8+(round(u*8)%2)*PI/2)),ncol=60)
        else: cerchio(P,'acciaio','oro',.016)
        L=[(a,.040 if M.e else .0,1.0+.12*math.sin(i*2.3),1 if i%2 else -1) for i,a in enumerate(giro(8,.39))]
        if M.e: L+=[(a,.095,.90+.1*math.sin(i*1.7),1 if i%2 else -1) for i,a in enumerate(giro(4,.0))]
        serpi(P,M,L); gem(P,M,0,.004,.022,o=.014)
    def c(P):
        guscio(P,'acciaio',r_scaglie(20,14,.009),bordo='oro',ncol=66,nr=37); cintura(P,'cuoio','oro',orn=(serpe(),.034,.004)); cupola(P,'acciaio','oro',2,.126,rilievo=lambda a,y:.005*abs(math.sin(a*6+y*60)))
        # medaglione col volto e le serpi intorno
        emblema(P,Q1(tornio([(0,.10),(.9,.10),(1.05,.02),(1,-.08)],26,asse='z'),'oro'),.072,1.385,.014); emblema(P,Q1(sfera((0,0,.10),(.46,.60,.28),14,10),'bianco'),.072,1.385,.018); [emblema(P,Q1(sfera((x*.18,.08,.34),(.11,.07,.05),8,5),'gemma',False),.072,1.385,.018) for x in (-1,1)]; [emblema(P,Q1(tubo([(math.sin(a)*.4,math.cos(a)*.5,.1),(math.sin(a+.25)*.75,math.cos(a+.25)*.8,.22),(math.sin(a-.1)*1.12,math.cos(a-.1)*1.12,.12)],[.12,.11,.06],7,8),'acciaio2' if i%2 else 'stoffa'),.072,1.385,.018) for i,a in enumerate(giro(9))]
        for k,(z,s) in enumerate(((-.045,1),(.035,-1))): pts=[A_(-.05,-.02,z),A_(-.01,.055,z+.02*s),A_(.055,.075,z-.03*s),A_(.095,.135,z+.02*s),A_(.155,.140,z+.03*s)]; sp(P,tubo(pts,[.030,.029,.026,.022,.021],9,18,bugna=lambda u,q:1+.05*math.sin(u*50)),'acciaio' if k else 'acciaio2'); d=V3(.9,-.05,.25*s); d/=np.linalg.norm(d); sp(P,muovi(sfera((0,0,0),(.032,.023,.046),12,8),base(d),pts[-1]+d*.022),'acciaio' if k else 'acciaio2'); [sp(P,muovi(sfera((x*.020,.014,.020),.0085,7,5),base(d),pts[-1]+d*.022),'gemma',ol=False) for x in (-1,1)]
        striscia(P,[(1.9,1.55),(1.2,1.50),(.95,1.40),(1.15,1.28),(.90,1.18),(1.15,1.10)],.017,'acciaio2',.014,k=36)
    def g(P):
        mano(P,3); manica(P,'acciaio','oro',bugna=lambda a,u:.005*abs(math.sin(a*4+(math.floor(u*8)%2)*PI/2)),n=30,k=25)
        C=[(math.sin(.8+q*TAU*1.7)*lerp(.074,.094,q),lerp(-.235,-.035,q),math.cos(.8+q*TAU*1.7)*lerp(.074,.094,q)) for q in np.linspace(0,1,18)]; g2(P,tubo(C,[.008,.016,.018,.018],8,44,bugna=lambda u,a:1+.05*math.sin(u*90)),'stoffa'); p=V3(*C[-1]); d=V3(.6,.55,.6); d/=np.linalg.norm(d); g2(P,muovi(sfera((0,0,.02),(.026,.019,.036),11,7),base(d),p),'stoffa'); [g2(P,muovi(sfera((x*.017,.012,.032),.0065,6,4),base(d),p),'gemma',False) for x in (-1,1)]; artigli(P,'osso')
@tema('idolo')
class _:
    def e(P,M):
        if M.e: calotta(P,'chiuso','acciaio','acciaio2',lambda a,u,y:.008+.004*(math.sin(a*8)>0)*(u>.35),ncol=64); k=.105; y=.060
        else: cerchio(P,'acciaio','acciaio2',.024); k=.080; y=.030
        M_(P,M,totem(),0,y,k*.92,.020,euler(-.20) if M.e else None); due_lati(P,M,totem(),1.75,.030 if M.e else .010,k*.42,.018)
        # penne di pietra a raggiera
        for i in range(9): a=lerp(-1.15,1.15,i/8); l=(.155-.030*abs(a))*M.k; b=tc(1.935,-.075) if M.e else V3(0,.02,-.115); d=V3(math.sin(a),math.cos(a),-.18); W,F=piastra([(-.018,.02),(.018,.02),(.026,l*.75),(0,l+.02),(-.026,l*.75)],.014,.004,'xy'); H(P,M,muovi((W,F),euler(-.15)@euler(0,0,-a),b+d*.055*M.k),'acciaio2' if i%2 else 'stoffa'); H(P,M,muovi(piastra([(0,l*.86),(-.010,l*.72),(0,l*.58),(.010,l*.72)],.020,.0,'xy'),euler(-.15)@euler(0,0,-a),b+d*.055*M.k),'gemma',False)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.010+.007*(math.floor(u*6)%2),bordo='acciaio2',ncol=52,nr=38); cintura(P,'acciaio2','oro',h=.026,orn=(totem(),.036,.004)); emblema(P,totem(),.098,1.355,.014)
        for s in (-1,1): [striscia(P,L,.0065,'gemma',.024,ol=False,k=14) for L in ([(s*.52,1.45),(s*.52,1.38),(s*.80,1.38),(s*.80,1.31),(s*.58,1.31)],[(s*.55,1.24),(s*.95,1.24),(s*.95,1.17),(s*.65,1.17)],[(s*2.6,1.45),(s*2.6,1.35),(s*2.9,1.35),(s*2.9,1.22)])]
        spalla(P,scatola((0,.012,0),(.235,.150,.235),.030),'acciaio'); spalla(P,scatola((0,-.082,0),(.215,.040,.215),.012),'acciaio2'); spalla(P,scatola((0,.098,0),(.180,.040,.180),.012),'acciaio2'); spalla(P,scatola((.119,.010,0),(.010,.060,.120),.004,1),'gemma',ol=False); spalla(P,scatola((.122,.010,0),(.012,.022,.070),.004,1),'acciaio2')
        [spalla(P,scatola((0,.0,z),(.110,.050,.010),.003,1),'gemma',ol=False) for z in (.119,-.119)]
    def g(P): mano(P,2,{'gemma':'gemma','cuoio':'acciaio2'}); g2(P,scatola((0,-.130,0),(.158,.200,.158),.022),'acciaio'); [g2(P,scatola((0,y,0),(.176,.030,.176),.010),'acciaio2') for y in (-.222,-.045)]; gq(P,totem(),euler(0,PI/2,0),(.080,-.130,0),.052); [g2(P,scatola((x,-.130,s*.079),(.022,.090,.008),.002,1),'gemma',False) for s in (-1,1) for x in (-.036,.0,.036)]; nocche(P,'acciaio',.014)
@tema('carceriere')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'chiuso','acciaio','acciaio2',lambda a,u,y:.008); [P.add(tubo([sul(a,y,.014)[0] for y in np.linspace(1.74 if abs(a)>.9 else 1.845,1.965,8)],[.011],7,10,flat=.6),'acciaio2',osso=3) for a in giro(8,.39)]; P.add(tubo([sul(q,1.858,.018)[0] for q in np.linspace(-PI,PI,44,endpoint=False)],[.015],7,chiuso=True,k=44),'acciaio2',osso=3); borchie(P,giro(8,.39),1.858,.012,'oro'); P.add(tornio([(.030,0),(.034,.012),(.010,.022),(.008,.05)],12,c=tc(1.980)),'acciaio2',osso=3); [P.add(tubo([p,p+V3(0,.045,0),p+V3(0,.075,0)],[.010,.009,.001],5,4),'acciaio',osso=3) for p in [tc(1.955)+V3(math.sin(a)*.060,-.004,math.cos(a)*.066) for a in giro(6)]]
        else: cerchio(P,'acciaio','acciaio2',.026); [H(P,M,sfera(M.p(a,0,.012),.011*M.k,8,5),'oro',False) for a in giro(10,.31)]; [H(P,M,tubo([M.p(a,.02,.002),M.p(a,.06,.004),M.p(a,.085,.004)],[.010*M.k,.009*M.k,.001],5,4),'acciaio') for a in giro(10)]
        M_(P,M,lucchetto(),0,.046 if M.e else .004,.036,.034 if M.e else .018)
        for s in (-1,1): catena(P,[M.p(s*.25,.030 if M.e else .0,.030),M.p(s*.8,-.012,.034),M.p(s*1.5,.012,.030)],'oro',.015*M.k,9,M.osso); catena(P,[M.p(s*1.6,.0,.026),M.p(s*1.65,-.07,.034),M.p(s*1.6,-.14,.030)],'acciaio2',.015*M.k,7,M.osso)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.005,bordo='acciaio2'); cintura(P,'cuoio','oro',h=.024,orn=(lucchetto(),.036,-.004)); [P.add(tubo([sulb(a,y,.014) for y in np.linspace(1.10,1.50 if abs(ang(a))<.6 else 1.545,10)],[.0125],7,12),'acciaio2',osso=osso_busto) for a in giro(12,.26)]; [P.add(tubo([sulb(a,y,.018) for a in giro(44)],[.011],6,44,chiuso=True),'acciaio2',osso=osso_busto) for y in (1.20,1.42)]
        for s in (-1,1): catena(P,[sulb(s*1.05,1.535,.030),sulb(s*.5,1.42,.044),sulb(s*.02,1.32,.044)],'oro',.021,12); catena(P,[sulb(s*.02,1.32,.044),sulb(s*.6,1.22,.042),sulb(s*1.2,1.16,.036)],'oro',.021,12)
        emblema(P,lucchetto(),.066,1.335,.050); cupola(P,'acciaio','acciaio2',2,.128); [sp(P,tubo([A_(-.01,.0,z),A_(.035,.055,z*1.3),A_(.050,.115,z*1.4)],[.017,.013,.0015],6,6),'acciaio') for z in (-.055,0,.055)]
        for s,b in ((1,OS),(-1,OS2)): sg=V3(s,1,1); catena(P,[A_(.02,.0,.085)*sg,A_(.080,-.075,.070)*sg,A_(.085,-.085,-.050)*sg,A_(.02,.0,-.085)*sg],'oro',.020,14,b)
    def g(P):
        mano(P,3); manica(P,'acciaio','acciaio2'); [g2(P,tornio([(.064+.1*(y+.25),y-.022),(.080+.1*(y+.25),y-.018),(.080+.1*(y+.25),y+.018),(.064+.1*(y+.25),y+.022)],20,tappi=False),'acciaio2') for y in (-.215,-.055)]
        for i in range(9): a=lerp(-.2,PI+.2,i/8); B=euler(0,a-PI/2,0)@euler(0,0,PI/2 if 0 else 0)@euler(0 if i%2 else PI/2); g2(P,muovi(toro((0,0,0),.017,.005,'z',10,5,sx=1.25),euler(0,a,0)@euler(0,(0 if i%2 else 1.2),0),(math.sin(a)*.094,-.135+.025*math.sin(i*1.1),math.cos(a)*.094)),'oro',False)
        lungo(P,lucchetto(),-.135,.032,.020); nocche(P,'acciaio2',.013)
# ================================================================ LEGGENDARI
@tema('faraone')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'corto','oro',None,lambda a,u,y:.008); P.add(tubo([sul(q,1.838,.014)[0] for q in np.linspace(-1.5,1.5,24)],[.012],8,24,flat=.6,su=(0,0,1)),'oro',osso=3)
            # nemes: due falde a righe che scendono sulle spalle
            for k in range(11):
                v0,v1=k/11,(k+1)/11; R=[]
                for v in (v0,v1):
                    y=lerp(1.865,1.560,v); w=lerp(1.04,1.52,math.sin(min(1,v*1.25)*PI/2)); aa=lerp(1.02,.93,v); R.append([(math.sin(a)*TR[0]*w,y,TC[2]+math.cos(a)*TR[2]*lerp(1.05,1.02 if math.cos(a)>0 else 1.10,v)) for a in np.linspace(aa,TAU-aa,34)])
                R+=[[(x*.95,y_-.002,TC[2]+(z-TC[2])*.95) for x,y_,z in r] for r in R[::-1]]; W,F=griglia(np.array(R),False,True); P.add((W,F),'oro' if k%2==0 else 'stoffa',osso={3:lerp(1,.6,v0),2:1-lerp(1,.6,v0)} if k else 3)
            [P.add(tubo([TC+V3(math.sin(a)*math.sin(q)*TR[0],math.cos(q)*TR[1],math.cos(a)*math.sin(q)*TR[2])*1.0+V3(math.sin(a)*math.sin(q),math.cos(q),math.cos(a)*math.sin(q))*.010 for q in np.linspace(.30,1.30,8)],[.0075],5,10,flat=.6),'stoffa',osso=3) for a in np.linspace(1.0,TAU-1.0,11)]
        else: cerchio(P,'oro','stoffa',.022); [H(P,M,tubo([M.p(a,.0,.002),M.p(a,-.06,.030),M.p(a,-.13,.034)],[.018*M.k,.022*M.k,.018*M.k],6,5,flat=.35,su=M.n(a)),'oro' if i%2 else 'stoffa') for i,a in enumerate(np.linspace(1.25,TAU-1.25,15))]
        M_(P,M,cobra(),0,.055 if M.e else .038,.052,.018); [M_(P,M,Q1(gemma_((0,0,0),(1,1.2,.6),8),'gemma',False),a,.002 if M.e else -.002,.013,.016) for a in (-.75,-.42,.42,.75)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.6+.003,bordo='oro',ncol=64,nr=24); cintura(P,'stoffa','oro',h=.024,orn=(occhio_e(),.036))
        # gran collare a fasce
        for k,(y0,y1,s) in enumerate(((1.565,1.535,'oro'),(1.535,1.500,'stoffa'),(1.500,1.465,'oro'),(1.465,1.428,'stoffa2'),(1.428,1.395,'oro'))): f=lambda a,y:sulb(a,y-.055*max(0,math.cos(a))+.015,.026+.004*k); L=[[f(a,y0) for a in giro(48)],[f(a,y1) for a in giro(48)],[f(a,y1)*V3(.95,1,.95) for a in giro(48)]]; P.add(griglia(np.array(L),True),s,osso={2:.75-.1*k,1:.25+.1*k}); [P.add(sfera(f(a,(y0+y1)/2),(.0095),6,4),'gemma' if s!='oro' else 'stoffa',ol=False,osso={2:.75-.1*k,1:.25+.1*k}) for a in giro(26,.05*k)] if k in (1,3) else None
        G=[[V3(x*(1+.15*v),1.070-.155*v,campo(math.atan2(x,.17),1.05)*math.cos(math.atan2(x,.17))+.014+.012*v) for x in np.linspace(-.050,.050,5)] for v in np.linspace(0,1,7)]; W,F=griglia(np.array(G)); m=len(W); P.add((np.vstack([W,W-V3(0,0,.010)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'bianco',osso={0:.6,1:.4}); [P.add(scatola((0,1.045-.032*k,.196+.003*k),(.098+.004*k,.011,.012),.002,1),'oro',osso={0:.6,1:.4}) for k in range(4)]
        cupola(P,'acciaio','oro',2,.125,slot2='stoffa'); spalla_q(P,cobra(),base(V3(.70,.10,.70)),A_(.000,.020,.010),.090); emblema(P,due_ali(5,'oro','stoffa',.8),.105,1.330,.014); emblema(P,Q1(sfera((0,.2,.1),(.34,.34,.22),12,8),'gemma',False),.060,1.330,.024)
    def g(P): mano(P,4); manica(P,'oro','oro',bugna=lambda a,u:.002); [g2(P,tornio([(.058+.1*(y+.25)*1.0,y-.013),(.072+.1*(y+.25),y-.011),(.072+.1*(y+.25),y+.011),(.058+.1*(y+.25),y+.013)],20,tappi=False),'stoffa') for y in (-.215,-.165,-.055)]; lungo(P,occhio_e(),-.110,.036,.006); nocche(P,'gemma',.010)
@tema('pavone')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.004); b=tc(1.905,-.110); s_=.235
        else: cerchio(P,'acciaio','oro',.016); b=V3(0,-.010,-.100); s_=.215
        metti(P,ventaglio(9,1.15),euler(-.20),b,s_*M.k,M.osso); testa_bestia(P,M,rapace(tri=420,becco='oro',cresta=False),.165,.045 if M.e else .022,-.016 if M.e else 0,.0); p=M.p(0,.075 if M.e else .050,-.004); [H(P,M,tubo([p,p+V3(x*.5,.045,.010)*M.k,p+V3(x,.085,.014)*M.k],[.0035*M.k],4,5),'oro') for x in (-.035,0,.035)]; [H(P,M,sfera(p+V3(x,.088,.014)*M.k,.0095*M.k,7,5),'gemma',False) for x in (-.035,0,.035)]
    def c(P):
        guscio(P,'acciaio',r_scaglie(16,11,.010),bordo='oro',ncol=60,nr=30); cintura(P,'stoffa','oro',orn=(gemmone(),.024)); cupola(P,'acciaio','oro',2,.126,slot2='stoffa'); emblema(P,ventaglio(7,1.05),.120,1.325,.018); emblema(P,rapace(tri=360,becco='oro',cresta=False),.075,1.335,.014,R=euler(.1))
        for i in range(9): a=lerp(-1.25,1.25,i/8); metti(P,penna(),euler(.18)@euler(0,0,PI-a*.62),V3(math.sin(a)*.09,1.42,-.200),.44-.05*abs(a),{1:.7,2:.3})
        [spalla_q(P,penna(),euler(0,q*.5,0)@euler(.0,0,-.85-.28*k),A_(-.03,-.005,q*.055),.165) for k,q in enumerate((-1,0,1))]; colletto(P,'stoffa','oro',.055,.098,.018,.45)
    def g(P): mano(P,4); manica(P,'acciaio','oro'); [gq(P,penna(),euler(0,-q,0)@euler(0,0,-.35),(.072*math.cos(q),-.185,.072*math.sin(q)),.175) for q in (-.65,0,.65)]; lungo(P,gemmone(),-.205,.016,.006); nocche(P,'gemma',.010)
@tema('ape')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.006,quale=None) if 0 else calotta(P,'aperto','acciaio','oro',lambda a,u,y:.006); [P.add(tubo([TC+(V3(math.sin(q),0,0)*math.cos(p)+V3(0,math.cos(q),0)*math.cos(p)+V3(0,0,-1)*math.sin(p))*TR*1.05 for q in np.linspace(-1.25,1.25,16)],[.015],7,18,flat=.5),'scuro',osso=3) for p in (-.35,.15,.65,1.15)]
        else: cerchio(P,'acciaio','oro',.018); [H(P,M,muovi(scatola((0,0,0),(.022,.036,.010),.003,1),base(M.n(a)),M.p(a,0,.010)),'scuro',False) for a in giro(10,.31)]
        y=.040 if M.e else .008; H2(P,M,sfera(M.p(.62,y,.004),(.036*M.k,.046*M.k,.030*M.k),14,9),'gemma',False); b=M.p(.30,y+.020,.004); H2(P,M,tubo([b,b+V3(.012,.075,.020)*M.k,b+V3(.045,.125,.055)*M.k,b+V3(.075,.115,.095)*M.k],[.0085*M.k,.007*M.k,.007*M.k,.007*M.k],6,12),'scuro'); H2(P,M,sfera(b+V3(.078,.113,.099)*M.k,.014*M.k,8,6),'gemma',False)
        M_(P,M,favo(),0,.0 if M.e else -.002,.0165,.014); f=lambda p:muovi(p,euler(0,0,.55),M.p(1.55,.022,.004),.155*M.k); w=muovi(sfera((0,0,0),(.62,.24,.03),16,7),None,(.62,.1,0)); w2=muovi(sfera((0,0,0),(.44,.18,.03),14,7),euler(0,0,-.55),(.42,-.14,-.03)); [H2(P,M,f(q),'bianco') for q in (w,w2)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.005+.006*math.sin(min(1,u*1.1)*PI),bordo='oro',ncol=52,nr=16); [P.add(tubo([sulb(a,y,.010) for a in giro(48)],[.020],6,48,chiuso=True),'scuro',osso=osso_busto) for y in (1.135,1.215,1.295,1.475)]; cintura(P,'cuoio','oro',h=.018); pelliccia(P,'lana','oro',.050,spalle=False); emblema(P,favo(),.040,1.405,.020); cupola(P,'acciaio','oro',2,.127,slot2='scuro')
        [spalla_q(P,Q1(muovi(tornio([(.52,-.10),(.54,.08),(.42,.16),(.36,.05)],6,asse='z',tappi=False),None,(x,y,0)),'oro'),base(V3(.80,.55,.05)),A_(.022,-.028,.0),.062) for x,y in ((0,0),(.0,.94),(0,-.94),(.81,.47),(-.81,.47),(.81,-.47),(-.81,-.47))]; [spalla_q(P,Q1(muovi(tornio([(.44,.0),(.32,.10),(.003,.16)],6,asse='z',tappi=False),None,(x,y,0)),'gemma',False),base(V3(.80,.55,.05)),A_(.022,-.028,.0),.062) for x,y in ((0,0),(.0,.94),(0,-.94),(.81,.47),(-.81,.47))]
        for l,q,y in ((.30,.42,1.44),(.22,-.10,1.36)): f=lambda p:muovi(p,euler(0,.45,0)@euler(0,0,q),(.045,y,-.190)); w=f(muovi(sfera((0,0,0),(l*.62,l*.24,.007),18,7),None,(l*.60,0,0))); P.add(w,'bianco',osso={2:.6,1:.4}); P.add(specchia(w),'bianco',osso={2:.6,1:.4}); v=f(tubo([(0,0,0),(l*.6,.02,.006),(l*1.15,.0,.004)],[.006,.004,.001],5,8)); P.add(v,'oro',osso={2:.6,1:.4}); P.add(specchia(v),'oro',osso={2:.6,1:.4})
        P.add(tubo([sulb(PI,1.12,.0),sulb(PI,1.06,.055),sulb(PI,1.036,.075)+V3(0,-.075,0),sulb(PI,1.036,.055)+V3(0,-.140,0)],[.055,.060,.042,.003],10,12),'scuro',osso={0:.7,1:.3})
    def g(P): mano(P,4,{'cuoio':'scuro'}); manica(P,'acciaio','oro'); polso(P,(-.185,-.11),'scuro',.010); lungo(P,ape(),-.115,.052,.014,euler(0,0,PI)); g2(P,tubo([(.072,-.245,0),(.082,-.300,0),(.070,-.385,0)] if 0 else [(.086,-.04,0),(.120,.02,0),(.118,.085,0)],[.018,.014,.001],8,8),'gemma',False); [g2(P,sfera((math.sin(a)*.086,-.020,math.cos(a)*.086),(.018,.020,.018),7,5),'lana') for a in giro(12)]; nocche(P,'oro',.011)
@tema('monarca')
class _:
    def e(P,M):
        if M.e: P.add(sfera(tc(1.880),(.128,.112,.140),20,12),'stoffa',osso=3); metti(P,corona_r(10),np.diag([1.0,1,1.10]),tc(1.872),.136,3); [P.add(tubo([tc(1.905)+V3(math.sin(a)*.128,.0,math.cos(a)*.142),tc(1.985)+V3(math.sin(a)*.100,0,math.cos(a)*.108),tc(2.018)+V3(math.sin(a)*.040,0,math.cos(a)*.042),tc(2.012)],[.011,.010,.010,.012],7,12),'oro',osso=3) for a in giro(4,PI/4)]; P.add(sfera(tc(2.035),.022,12,8),'gemma',ol=False,osso=3); P.add(tubo([sul(q,1.838,.006)[0] for q in giro(40)],[.018],8,40,chiuso=True),'lana',osso=3); [P.add(sfera(sul(a,1.838,.024)[0],(.006,.010,.006),6,4),'scuro',ol=False,osso=3) for a in giro(14)]
        else: metti(P,corona_r(10),None,(0,.012,0),.124,None)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.8,bordo='oro',ncol=64,nr=24); cintura(P,'stoffa','oro',orn=(gemmone(),.028))
        # mantello d'ermellino
        for q in range(2): [P.add(sfera(sulb(a,1.545-.035*q,.020+.012*q),(.036,.026,.036),9,6),'lana',osso={2:.85-.2*q,1:.15+.2*q}) for a in giro(20,.15*q)]; [P.add(sfera(sulb(a,1.535-.035*q,.050+.014*q),(.007,.013,.007),6,4),'scuro',ol=False,osso={2:.85-.2*q,1:.15+.2*q}) for a in giro(13,.2*q)]
        G=[[V3(x*(1+.55*v),1.525-.50*v,-.195-.075*v-.016*math.sin(x*36)*v) for x in np.linspace(-.175,.175,21)] for v in np.linspace(0,1,9)]; G=np.array(G); W,F=griglia(G); m=len(W); P.add((np.vstack([W,W-V3(0,0,.010)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'stoffa',osso={1:.7,2:.3}); P.add(tubo(np.array([*G[1:,0],*G[-1][1:-1],*G[1:,-1][::-1]]),[.019],7,40),'lana',osso={1:.7,2:.3})
        for s in (-1,1): catena(P,[sulb(s*.85,1.47,.040),sulb(s*.40,1.40,.030),sulb(0,1.345,.028)],'oro',.017,9)
        emblema(P,Q1(stella((0,0,0),1.,.48,8,.22),'oro'),.052,1.320,.022); emblema(P,gemmone(),.026,1.320,.034); cupola(P,'acciaio','oro',3,.128,slot2='stoffa'); spalla_q(P,corona_r(8),euler(0,0,-.50),A_(-.012,.020,.0),.056)
    def g(P): mano(P,4); manica(P,'acciaio','oro'); [g2(P,sfera((math.sin(a)*.086,-.022,math.cos(a)*.086),(.023,.020,.023),8,6),'lana') for a in giro(12)]; [g2(P,sfera((math.sin(a)*.106,-.026,math.cos(a)*.106),(.005,.009,.005),6,4),'scuro',False) for a in giro(8)]; gq(P,corona_r(8),None,(0,-.205,0),.074); lungo(P,gemmone(),-.120,.021,.006); [lungo_a(P,Q1(gemma_((0,0,.1),(1,1.2,.6),8),'stoffa',False),a,-.120,.012) for a in (PI/2-.75,PI/2+.75)]; nocche(P,'gemma',.010)
@tema('scorpione')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.004+.007*(1-(u*6)%1),nr=25); metti(P,codasc(),euler(.25),tc(1.955,-.070),.165,3)
        else: cerchio(P,'acciaio','oro',.018); metti(P,codasc(),euler(.10),M.p(PI,.004,-.004),.175,None)
        due_lati(P,M,chela(),.80,.012 if M.e else .0,.090,.012,euler(-.35)@euler(0,0,.55)); [H2(P,M,sfera(M.p(.16+.14*k,.018 if M.e else .004,.012),(.0125-.002*k)*M.k,8,5),'gemma',False) for k in range(3)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004+.013*(1-(u*7)%1),bordo='oro',ncol=56,nr=43); cintura(P,'cuoio','oro',orn=(gemmone(),.026)); cupola(P,'acciaio','oro',3,.129,lung=.042,slot2='acciaio2'); dietro(P,codasc(),.36,1.36,-.175,euler(.05)); spalla_q(P,chela(),euler(0,-.35,0)@euler(.35,0,-.35),A_(-.005,.020,.020),.130)
        for s in (-1,1): [P.add(tubo([sulb(s*(.30+.05*k),1.42-.068*k,.022),sulb(s*(.75+.05*k),1.445-.075*k,.055),sulb(s*(1.18),1.375-.080*k,.022)],[.012,.013,.003],7,10),'acciaio2',osso=osso_busto) for k in range(4)]
        emblema(P,Q1(sfera((0,0,0),(.62,1.0,.30),14,9),'acciaio2'),.070,1.345,.026); emblema(P,Q1(tubo([(0,-.9,.1),(.25,-1.35,.2),(.62,-1.25,.25),(.68,-.85,.2)],[.16,.14,.11,.01],7,12),'oro'),.070,1.345,.026); [emblema(P,Q1(sfera((x,.55,.28),.10,7,5),'gemma',False),.070,1.345,.026) for x in (-.2,.2)]
    def g(P): mano(P,4); manica(P,'acciaio','oro',bugna=lambda a,u:.008*(1-(u*6)%1),k=31); gq(P,chela(),euler(0,-.0,0)@euler(0,PI/2,0)@euler(0,0,PI),(.092,-.150,0),.110); [corno_g(P,y,.032,.010,'gemma') for y in (-.05,)]; nocche(P,'acciaio2',.011,punta=.024)
# ================================================================ MITICI
@tema('oni')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio2','oro',lambda a,u,y:.004); [ciuffo(P,sul(a,y,.0)[0],sul(a,y)[1]*.8+V3(0,.35 if k==0 else -.35,-.35),.105,.026,'pelo') or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for k,y in enumerate((1.93,1.87,1.80)) for i,a in enumerate(np.linspace(1.05,TAU-1.05,10))]
        else: cerchio(P,'acciaio2','oro',.018); [H(P,M,tubo([M.p(a,.0,.0),M.p(a,.03,.045),M.p(a,.055,.095)],[.020*M.k,.020*M.k,.003],6,5,flat=.5,su=np.cross(M.n(a),(0,1,0))),'pelo') for a in np.linspace(1.15,TAU-1.15,12)]
        testa_bestia(P,M,oni(),.265,.050 if M.e else .018,-.034 if M.e else -.016,-.05)
    def c(P):
        guscio(P,'acciaio2',lambda a,y,u:r_muscoli(a,y,u)*1.1+.003,bordo='oro',ncol=64,nr=24); P.add(tubo([sulb(a,1.085,.020) for a in giro(48)],[.030],9,48,chiuso=True,bugna=lambda u,a:1+.13*math.sin(u*TAU*24+a*2)),'lana',osso=osso_busto); [P.add(muovi(piastra([(0,.0),(.040,-.018),(.010,-.040),(.036,-.060),(-.010,-.105),(.004,-.062),(-.026,-.045)],.006,.001,'xy'),None,sulb(a,1.065,.060)),'bianco',osso={0:.5,1:.5}) for a in (-.55,0,.55)]; emblema(P,oni(),.165,1.385,-.006)
        # collana di grani e spalle con la clava chiodata
        [P.add(sfera(sulb(a,1.53-.085*max(0,math.cos(a)),.026),.0215,9,6),'gemma' if i%5==0 else 'oro',ol=True,osso={2:.6,1:.4}) for i,a in enumerate(giro(25))]; cupola(P,'acciaio','oro',2,.130); [sp(P,tubo([A_(x,y,z),A_(x*1.6+.018,y+.055,z*1.35),A_(x*1.9+.026,y+.100,z*1.5)],[.020,.014,.0015],7,6,bugna=None),'osso') for x,y,z in ((-.02,.004,0),(.028,-.030,.048),(.028,-.030,-.048),(-.045,.0,.062),(-.045,.0,-.062))]
    def g(P): mano(P,5,{'osso':'osso'}); manica(P,'acciaio','oro',r1=.092,r0=.066); lungo(P,oni(),-.130,.130,-.016,euler(0,0,PI)); g2(P,tubo([(math.sin(q*TAU)*.078,-.225,math.cos(q*TAU)*.078) for q in np.linspace(0,1,28,endpoint=False)],[.015],8,28,chiuso=True,bugna=lambda u,a:1+.14*math.sin(u*TAU*12+a*2)),'lana'); nocche(P,'osso',.013,punta=.030)
@tema('cerbero')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004); [ciuffo(P,sul(a,y,.0)[0],sul(a,y)[1]*.6+V3(0,-.6,-.2),.085,.026,'acciaio2' if (i+k)%2 else 'pelo') or P.p.__setitem__(-1,(*P.p[-1][:4],3,40)) for k,y in enumerate((1.90,1.83,1.76)) for i,a in enumerate(np.linspace(1.35,TAU-1.35,8))]
        else: cerchio(P,'acciaio','oro',.018)
        testa_bestia(P,M,lupo(tri=560),.215,.066 if M.e else .038,-.030 if M.e else -.004,.0); L=lupo(tri=460); f=lambda p:muovi(p,base(M.n(1.0)+V3(0,.12,0))@euler(0,0,-.10),M.p(1.0,.040 if M.e else .014,-.012),.170*M.k); P.copia(L,f,M.osso); P.copia(L,lambda p:specchia(f(p)),M.osso); giroT(P,M,-.006 if M.e else -.020,.010,'oro',.012); [H(P,M,tubo([M.p(a,-.006 if M.e else -.020,.014),M.p(a,-.006 if M.e else -.020,.045)],[.010*M.k,.001],5,3),'osso') for a in giro(12,.26)]
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.8+.003,bordo='oro',ncol=64,nr=24); pelliccia(P,'acciaio2','pelo',.070,spalle=False); cintura(P,'cuoio','oro',h=.026,orn=(gemmone(),.028)); cupola(P,'acciaio','oro',2,.128); spalla_q(P,lupo(tri=560),base(V3(.72,.24,.64)),A_(-.012,-.036,.036),.185); emblema(P,lupo(tri=520),.150,1.375,-.008,R=euler(.12))
        for s in (-1,1): catena(P,[A_(-.055,-.055,.095)*V3(s,1,1),sulb(s*.55,1.36,.040),sulb(s*.16,1.30,.050)],'oro',.021,10); [striscia(P,[(s*(.55+.12*k),1.26),(s*(.47+.12*k),1.20),(s*(.45+.12*k),1.14)],.0060,'gemma',.012,ol=False) for k in range(3)]
    def g(P): mano(P,5,{'osso':'osso'}); manica(P,'acciaio','oro',r1=.092,r0=.066); lungo(P,lupo(tri=480),-.125,.135,-.010,euler(0,0,PI)); catena_g(P,-.045); [g2(P,*(lambda Q:(Q.p[0][:2],'acciaio2'))(_cf(a,0))) for a in giro(12)]; nocche(P,'osso',.012,punta=.032)
def catena_g(P,y,r=.098,n=14,slot='oro'):
    for i in range(n): a=TAU*i/n; g2(P,muovi(toro((0,0,0),.0165,.0050,'z',9,5,sx=1.25),euler(0,a,0)@euler(PI/2 if i%2 else .25),(math.sin(a)*r,y,math.cos(a)*r)),slot,False)
@tema('mantide')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.006*(1-(u*5)%1),nr=21)
        else: cerchio(P,'acciaio','oro',.018)
        testa_bestia(P,M,mantide(),.255,.044 if M.e else .020,-.020 if M.e else -.004,-.02); f=lambda p:muovi(p,euler(0,.55,0)@euler(-.30)@euler(0,0,-.45),M.p(1.55,.010,-.004),.170*M.k); P.copia(falcemant(),f,M.osso); P.copia(falcemant(),lambda p:specchia(f(p)),M.osso)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004+.012*(1-(u*6)%1)*(1-.5*abs(math.sin(a))),bordo='oro',ncol=56,nr=37); cintura(P,'cuoio','oro',orn=(gemmone(),.026)); cupola(P,'acciaio','oro',2,.127,slot2='acciaio2'); emblema(P,mantide(),.150,1.385,.006,R=euler(.12))
        spalla_q(P,falcemant(),euler(0,.65,0)@euler(-.05,0,-.42),A_(-.015,-.020,.010),.275)
        for l,q,y in ((.36,-.62,1.43),(.30,-.95,1.38)): f=lambda p:muovi(p,euler(0,.70,0)@euler(0,0,q),(.045,y,-.190)); w=f(muovi(sfera((0,0,0),(l*.60,l*.17,.008),18,7),None,(l*.58,0,0))); P.add(w,'stoffa' if l>.33 else 'bianco',osso={2:.5,1:.5}); P.add(specchia(w),'stoffa' if l>.33 else 'bianco',osso={2:.5,1:.5}); [(P.add(v,'oro',osso={2:.5,1:.5},ol=False),P.add(specchia(v),'oro',osso={2:.5,1:.5},ol=False)) for v in [f(tubo([(0,0,.004),(l*.6,l*.05*g,.009),(l*1.12,l*.02*g,.006)],[.005,.004,.001],5,8)) for g in (-1,1)]]
        [ce(P,s*(.62+.06*k),1.36-.07*k,tubo([(0,0,0),(s*.020,.012,.030),(s*.036,.036,.042)],[.013,.010,.001],6,6),'osso',True,.014) for s in (-1,1) for k in range(3)]
    def g(P): mano(P,5,{'osso':'acciaio2'}); manica(P,'acciaio','oro',bugna=lambda a,u:.008*(1-(u*5)%1),k=26); gq(P,falcemant(),euler(0,PI/2+.0,0)@euler(PI)@euler(.10),(.080,-.030,0),.185); lungo(P,gemmone(),-.05,.018,.012); [corno_g(P,y,.032,.009,'osso',-.03) for y in (-.19,-.14,-.09)]; artigli(P,'gemma')
@tema('conte')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','capelli','oro',lambda a,u,y:.006+.004*abs(math.sin(a*7))*(u<.8),ncol=60); P.add(tubo([tc(1.955,.075),tc(1.915,.128),tc(1.862,.160)],[.042,.030,.003],8,8,flat=.45,su=(0,0,1)),'capelli',osso=3)
        else: cerchio(P,'acciaio2','oro',.014)
        y=.030 if M.e else .004
        for i in range(9): a=lerp(-1.45,1.45,i/8); h=(.135-.050*abs(a)/1.45 if i%2==0 else .070)*M.k; p=M.p(a,y,.006); d=M.n(a)*.16+V3(0,1,0); H(P,M,tubo([p-V3(0,.012,0),p+d*h*.45,p+d*h],[.011*M.k,.013*M.k,.001],5,5,flat=.5,su=M.n(a)),'oro' if i%2==0 else 'acciaio2'); H(P,M,sfera(p+d*h*.30+M.n(a)*.008,(.007*M.k,.012*M.k,.006*M.k),7,5),'gemma',False) if i%2==0 else None
        H(P,M,tubo([M.p(q,y,.010) for q in np.linspace(-1.9,1.9,28)],[.004,.013*M.k,.004],7,28),'oro'); P.copia(ala_p('stoffa','acciaio2'),(f:=lambda p:muovi(p,euler(0,.85,0)@euler(-.1,0,.15),M.p(1.55,.012,.0),.125*M.k)),M.osso); P.copia(ala_p('stoffa','acciaio2'),lambda p:specchia(f(p)),M.osso); gem(P,M,0,.004 if M.e else -.004,.021,o=.022)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.007,bordo='oro',scollo=1.47,quale=lambda a,y:'stoffa' if abs(a)<.40 else 'stoffa2',ncol=64); [striscia(P,[(s*.42,1.46),(s*.40,1.28),(s*.42,1.09)],.009,'oro',.012) for s in (-1,1)]; bottoni(P,0,(1.30,1.245,1.19,1.135),.011); cintura(P,'cuoio','oro',orn=(gemmone(),.022))
        # colletto altissimo, rosso dentro
        A=np.linspace(.62,TAU-.62,34)
        for o,s in ((0,'stoffa2'),(-.010,'stoffa')): L=[[(math.sin(a)*(.102+.075*v**1.3+o),1.545+(.05+.185*sm(abs(ang(a)),.62,1.5)*(1-.25*sm(abs(ang(a)),2.3,PI)))*v,-.012+math.cos(a)*(.102+.055*v**1.3+o)) for a in A] for v in np.linspace(0,1,7)]; W,F=griglia(np.array(L)); m=len(W); P.add((np.vstack([W,W*V3(.985,1,.985)]),F+[tuple(i+m for i in q[::-1]) for q in F]),s,osso={2:1.}); P.add(tubo(np.array(L[-1]),[.0065],6,34),'oro',osso={2:1.}) if o==0 else None
        emblema(P,Q1(rumore(sfera((0,.2,0),(.9,.7,.5),12,8),.08,4),'bianco'),.050,1.455,.012); [emblema(P,Q1(tubo([(0,0,.1),(x*.3,-.8,.3),(x*.35,-1.7,.2)],[.36,.42,.05],7,7,flat=.35,su=(0,0,1)),'bianco'),.050,1.455,.010) for x in (-1,1)]; emblema(P,gemmone(),.019,1.462,.044); cupola(P,'acciaio','oro',2,.124,slot2='stoffa2'); spalla_q(P,ala_p('stoffa','acciaio2'),euler(0,.3,0)@euler(0,0,-.30),A_(-.025,-.005,.0),.155)
        G=[[V3(x*(1+.60*v),1.52-.50*v,-.200-.070*v-.018*math.sin(x*36)*v) for x in np.linspace(-.165,.165,21)] for v in np.linspace(0,1,9)]; G=np.array(G); G[-1,::4,1]-=.045; W,F=griglia(G); m=len(W); P.add((np.vstack([W,W-V3(0,0,.009)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'stoffa2',osso={1:.7,2:.3})
    def g(P): mano(P,5,{'osso':'oro','acciaio':'acciaio2'}); manica(P,'stoffa2',None,y1=-.095); paramano(P,'stoffa2','oro',-.130,.104); [g2(P,tubo([(math.sin(a)*.062,-.225,math.cos(a)*.062),(math.sin(a)*.080,-.258,math.cos(a)*.080),(math.sin(a)*.084,-.292,math.cos(a)*.084)],[.017,.018,.006],6,5,flat=.4,su=(math.sin(a),0,math.cos(a))),'bianco') for a in giro(11)]; gq(P,ala_p('stoffa','oro'),euler(0,0,.30),(.080,-.120,0),.080); lungo(P,gemmone(),-.17,.018,.010); artigli(P,'gemma')
@tema('behemoth')
class _:
    def e(P,M):
        if M.e: calotta(P,'chiuso','acciaio','acciaio2',lambda a,u,y:.010+.004*noise.noise(Vector((math.sin(a)*4,u*6,math.cos(a)*4)))); [P.add(tubo([sul(s*a,y,.014)[0] for y in np.linspace(1.70,1.93,8)],[.013],7,8,flat=.5),'acciaio2',osso=3) for s in (-1,1) for a in (1.35,1.95,2.55)]
        else: cerchio(P,'acciaio','acciaio2',.024)
        testa_bestia(P,M,nasone(),.250,.040 if M.e else .016,-.022 if M.e else -.004,.0); [due_lati(P,M,Q1(tubo([(0,0,0),(.0,.35,.55),(0,1.0,.80)],[.30,.24,.01],8,8),'osso'),a,.020,.052,.004) for a in (1.45,2.10)]
    def c(P):
        guscio(P,'acciaio2',lambda a,y,u:.006,bordo=None); [P.add(griglia(np.array([[sulb(a,y+.040,.010) for a in giro(48)],[sulb(a,y+.010,.030) for a in giro(48)],[sulb(a,y-.050-.012*math.cos(a*2),.030) for a in giro(48)],[sulb(a,y-.054-.012*math.cos(a*2),.008) for a in giro(48)]]),True),'acciaio' ,osso=osso_busto) for y in (1.46,1.365,1.27,1.175)]; rivetti(P,(1.445,1.35,1.255,1.160),12,'oro',.010,.034); cintura(P,'cuoio','oro',h=.030,orn=(nasone(),.090,.004))
        cupola(P,'acciaio','acciaio2',4,.146,lung=.044,slot2='acciaio2',rilievo=lambda a,y:.005*noise.noise(Vector((math.sin(a)*4,y*30,math.cos(a)*4)))); sp(P,tubo([A_(-.01,-.010,0),A_(.070,.045,.010),A_(.105,.125,.030),A_(.085,.205,.050)],[.046,.040,.028,.002],11,16,bugna=lambda u,a:1+.07*max(0,math.sin(u*6*TAU))*(1-u)),'osso'); [sp(P,tubo([A_(-.055,.020,z),A_(-.040,.075,z*1.2),A_(-.045,.120,z*1.3)],[.024,.018,.002],8,7),'osso') for z in (-.070,.070)]; sp(P,muovi(toro((0,0,0),.050,.013,'y',16,6),euler(0,0,-.9),A_(.006,.002,.002)),'oro')
        [P.add(tubo([sulb(PI,y,.020),sulb(PI,y+.03,.075),sulb(PI,y+.075,.110-.010*i)],[.034,.024,.002],8,7),'osso',osso=osso_busto) for i,y in enumerate((1.48,1.39,1.29,1.19))]
    def g(P): mano(P,5,{'osso':'osso','oro':'acciaio2'}); manica(P,'acciaio2',None,r1=.090,r0=.068); [g2(P,tornio([(.070+.1*(y+.25),y-.030),(.090+.1*(y+.25),y-.026),(.094+.1*(y+.25),y+.018),(.074+.1*(y+.25),y+.030)],18,tappi=False),'acciaio') for y in (-.212,-.140,-.066)]; g2(P,tubo([(.095,-.090,0),(.150,-.075,0),(.180,-.010,0)],[.032,.024,.002],9,9),'osso'); g2(P,tubo([(.085,-.180,0),(.120,-.175,0),(.140,-.130,0)],[.022,.016,.002],8,8),'osso'); nocche(P,'osso',.015,punta=.030)
# ================================================================ DIVINI
@tema('aurora')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.014)
        for i,(s,h) in enumerate((('stoffa',.30),('gemma',.25),('stoffa2',.20))):      # veli di luce che salgono da dietro
            for q in range(3): a=PI+(q-1)*.75+.22*i-.2; n=M.n(a); t=np.cross((0,1,0),n); b=M.p(a,.0,.0); k=M.k; H(P,M,tubo([b,b+(n*.05+V3(0,h*.30,0)+t*.030)*k,b+(n*.03+V3(0,h*.62,0)-t*.030)*k,b+(n*.09+V3(0,h,0)+t*.040)*k],[.020*k,.036*k,.028*k,.002],7,16,flat=.16,su=n),s,i!=1)
        for i in range(7): a=lerp(-1.1,1.1,i/6); h=.070-.026*abs(a); H(P,M,prisma(M.p(a,-.004,.008),V3(0,1,0)+M.n(a)*.12,h*M.k*(1.2 if i%2==0 else .75),.0105*M.k),'gemma' if i%2==0 else 'oro',True)
        gem(P,M,0,.0,.018,o=.020)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:r_muscoli(a,y,u)*.6+.003,bordo='oro',ncol=64,nr=24); cintura(P,'stoffa','oro',orn=(gemmone(),.024)); cupola(P,'acciaio','oro',2,.125,slot2='bianco')
        for i,(s,o) in enumerate((('stoffa',.0),('gemma',.10),('stoffa2',.20),('bianco',.30))): striscia(P,[(-1.1,1.20+o*.55),(-.5,1.235+o*.55),(.1,1.195+o*.55),(.6,1.245+o*.55),(1.1,1.215+o*.55)],.0105,s,.012+.002*i,k=34,ol=i!=1)
        emblema(P,Q1(stella((0,0,0),1.,.32,4,.26),'gemma'),.078,1.440,.024)
        for s in (-1,1): f=lambda p:muovi(p,euler(0,.55,0)@euler(0,0,.12),(.045,1.40,-.190),.50); P.copia(velo('stoffa',4),f if s>0 else (lambda p:specchia(f(p))),{2:.6,1:.4})
        spalla_q(P,velo('stoffa',3),euler(0,.25,0)@euler(0,0,-.10),A_(-.02,-.004,.0),.185); spalla_q(P,gemmone(),base(V3(.80,.55,.15)),A_(.020,-.022,.004),.024)
    def g(P): mano(P,6); manica(P,'acciaio','oro'); gq(P,velo('stoffa',4),euler(0,0,.50),(.072,-.150,0),.160); [g2(P,tubo([(math.sin(s0+q*TAU)*lerp(.070,.092,q),lerp(-.225,-.045,q),math.cos(s0+q*TAU)*lerp(.070,.092,q)) for q in np.linspace(0,1,16)],[.004,.0085,.004],6,30),sl) for s0,sl in ((0,'stoffa'),(2.1,'gemma'),(4.2,'stoffa2'))]; lungo(P,gemmone(),-.205,.015,.004); nocche(P,'oro',.010)
@tema('prisma')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio2','oro',lambda a,u,y:.004+.012*abs(math.sin(a*3))*math.sin(u*PI),ncol=36)
        else: cerchio(P,'acciaio2','oro',.016)
        for i,a in enumerate(giro(8)): h=(.058,.034)[i%2]; c=M.p(a,.125 if M.e else .085,.035); s=.040*M.k*(1 if i%2==0 else .62); metti(P,ottaedro('gemma' if i%2==0 else 'acciaio'),euler(0,a,0),c+V3(0,.02*(i%2),0),(s*.62,s,s*.62),M.osso)
        metti(P,ottaedro('gemma'),None,tc(2.095) if M.e else V3(0,.205,0),.055*M.k,M.osso); H(P,M,muovi(toro((0,0,0),.158*M.k,.0050*M.k,'y',8,6),euler(0,PI/8,0),V3(0,(1.970 if M.e else .085),TC[2] if M.e else 0)),'oro'); M_(P,M,ottaedro('gemma'),0,.006,.026,.014); [H(P,M,muovi(piastra([(0,.030),(-.016,0),(0,-.030),(.016,0)],.012,.004,'xy'),base(M.n(a)),M.p(a,.004,.012),M.k),'bianco') for a in (-.9,-.45,.45,.9)]
    def c(P):
        guscio(P,'acciaio2',lambda a,y,u:.004+.016*abs(math.sin(a*2.5+math.floor(u*4)*1.3))*(.4+.6*abs(math.sin(u*4*PI))),bordo='oro',ncol=40,nr=17); cintura(P,'cuoio','oro',orn=(ottaedro('gemma'),.036)); cupola(P,'acciaio','oro',1,.125,n=8); emblema(P,ottaedro('gemma'),.074,1.385,.026); [emblema(P,Q1(muovi(toro((0,0,0),1,.055,'z',n,5),euler(0,0,q)),'oro'),r,1.385,.026) for r,n,q in ((.088,6,0),(.108,4,.4))]
        [P.due(muovi(muovi(ottaedro(s).p[0][:2],s=(.55,1,.55)),base(nb(a,y)),sulb(a,y,.026),l),s,osso=osso_busto) for a,y,l,s in ((.62,1.44,.030,'gemma'),(.78,1.33,.036,'acciaio'),(.60,1.22,.030,'gemma'))]
        for k,(x,y,z,l,s) in enumerate(((.0,.095,.0,.066,'gemma'),(.075,.050,.062,.044,'acciaio'),(.075,.050,-.062,.044,'acciaio'),(.115,-.030,.0,.040,'gemma'),(-.050,.085,-.060,.034,'bianco'))): spalla_q(P,ottaedro(s),euler(0,.5*k,-.35),A_(x,y,z),(l*.6,l,l*.6))
        for i,a in enumerate(giro(10)): c=V3(math.sin(a)*.215,1.53+math.cos(a)*.215,-.245); l=.042 if i%2==0 else .026; metti(P,ottaedro('gemma' if i%2==0 else 'acciaio'),euler(0,0,-a),c,(l*.55,l,l*.55),{2:.8,1:.2})
        P.add(muovi(toro((0,0,0),.176,.0055,'z',10,6),None,(0,1.53,-.240)),'oro',osso={2:.8,1:.2})
    def g(P): mano(P,6,{'bianco':'acciaio2'}); manica(P,'acciaio2','oro',bugna=lambda a,u:.010*abs(math.sin(a*2))*(.4+.6*abs(math.sin(u*3*PI))),n=16,k=13); [gq(P,ottaedro(s),euler(0,0,-.0),(math.sin(a)*r,y,math.cos(a)*r),(l*.55,l,l*.55)) for a,r,y,l,s in ((PI/2,.128,-.130,.050,'gemma'),(PI/2-.9,.122,-.080,.030,'acciaio'),(PI/2+.9,.122,-.080,.030,'acciaio'),(PI/2-.7,.116,-.185,.026,'bianco'),(PI/2+.7,.116,-.185,.026,'bianco'))]; nocche(P,'gemma',.010,punta=.020)
@tema('yggdrasil')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'pelo','oro',.016)
        for q in (0,2.1,4.2): H(P,M,tubo(np.array([M.p(a,.002+.014*math.sin(a*5+q),.010+.009*math.cos(a*5+q)) for a in giro(56)]),[.0085*M.k],7,56,chiuso=True),'pelo')
        for a,s,r in ((.95,.185,-.10),(1.75,.150,-.45),(2.55,.165,-.15)): f=lambda p,a=a,s=s,r=r:muovi(p,euler(0,a-PI/2,0)@euler(0,0,r),M.p(a,.012,-.002),s*M.k); P.copia(ramo(),f,M.osso); P.copia(ramo(),lambda p,f=f:specchia(f(p)),M.osso)
        [H(P,M,muovi(foglia(),base(M.n(a)+V3(0,.3,0),su=(math.sin(i)*.4,-1,0)),M.p(a,.012,.022),.040*M.k),'stoffa2' if i%2 else 'gemma') for i,a in enumerate(giro(11,.28))]; gem(P,M,0,.004,.020,o=.022)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004,bordo='pelo'); cintura(P,'pelo','oro',orn=(gemmone(),.026)); cupola(P,'acciaio','pelo',1,.124); R=random.Random(8)
        striscia(P,[(0,1.10),(.03,1.20),(-.02,1.30),(0,1.36)],.024,'pelo',.012,k=18)
        for s in (-1,1): [striscia(P,L,r,'pelo',.012,k=18) for L,r in (([(0,1.33),(s*.25,1.40),(s*.55,1.44),(s*.95,1.50)],.013),([(0,1.35),(s*.12,1.43),(s*.30,1.49)],.011),([(s*.02,1.28),(s*.35,1.32),(s*.75,1.35)],.011),([(0,1.12),(s*.30,1.11),(s*.65,1.13),(s*.95,1.10)],.012))]; [ce(P,s*a,y,muovi(foglia(),euler(0,0,s*q),(0,0,.018),.055),'stoffa2' if i%2 else 'gemma') for i,(a,y,q) in enumerate(((.42,1.445,.5),(.72,1.49,-.4),(.25,1.485,.2),(.58,1.36,.9),(.80,1.38,-.3),(.40,1.29,1.4),(.95,1.45,.8)))]
        emblema(P,gemmone(),.026,1.385,.030); [spalla_q(P,ramo(),euler(0,q,0)@euler(0,0,r),A_(-.030,-.012,z),l) for q,r,z,l in ((.0,-.25,.0,.200),(-.9,-.30,.045,.150),(.9,-.30,-.045,.150))]; [spalla(P,muovi(foglia(),base(V3(math.sin(a)*.8,.35,math.cos(a)*.8),su=(0,-1,0)),(math.sin(a)*.130,-.050,math.cos(a)*.130),.070),'stoffa2' if i%2 else 'stoffa') for i,a in enumerate(giro(11))]
    def g(P): mano(P,6); manica(P,'acciaio','pelo'); [g2(P,tubo([(math.sin(s0+q*TAU*.9)*lerp(.068,.092,q),lerp(-.240,-.030,q),math.cos(s0+q*TAU*.9)*lerp(.068,.092,q)) for q in np.linspace(0,1,14)],[.0095],7,26),'pelo') for s0 in (0,2.1,4.2)]; gq(P,ramo(),euler(0,0,.10),(.078,-.120,0),.115); [lungo_a(P,Q1(foglia(),'stoffa2' if i%2 else 'gemma'),a,y,.045) for i,(a,y) in enumerate(((PI/2-.7,-.07),(PI/2+.7,-.09),(PI/2-.5,-.18),(PI/2+.5,-.19)))]; lungo(P,gemmone(),-.125,.016,.010); nocche(P,'oro',.010)
@tema('leviatano')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.005*abs(math.sin(a*7+(round(u*8)%2)*PI/2))*math.sin(u*PI),ncol=60)
        else: cerchio(P,'acciaio','oro',.016)
        testa_bestia(P,M,leviat(),.235,.044 if M.e else .022,-.036 if M.e else -.008,-.02); W=[(0,0),(.40,.10),(.95,.42),(.62,.42),(.78,.78),(.42,.60),(.40,.98),(.16,.62),(.02,.66)]; w=piastra(W,.05,.012,'xy'); f=lambda p:muovi(p,euler(0,.80,0),M.p(1.55,.0,.0),.150*M.k); H2(P,M,f(w),'stoffa'); [H2(P,M,f(tubo([(0,.02,.03),(x*.55,y*.5+.03,.05),(x,y,.02)],[.045,.034,.004],6,7)),'oro') for x,y in ((.95,.42),(.78,.78),(.40,.98),(.02,.66))]
        if M.e: cresta_t(P,M,.35,1.85,lambda u:.095*(1-.5*u),'stoffa',7,.35,.6,.024)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:(r_scaglie(20,14,.010)(a,y,u) if abs(a)>.36 else .004+.009*(1-(u*10)%1)),bordo='oro',ncol=72,nr=41,quale=lambda a,y:'bianco' if abs(a)<.34 else 'acciaio'); cintura(P,'cuoio','oro',orn=(gemmone(),.026)); cupola(P,'acciaio','oro',2,.127,rilievo=lambda a,y:.005*abs(math.sin(a*6+y*60))); spalla_q(P,leviat(),base(V3(.74,.24,.60)),A_(-.012,-.034,.034),.185); emblema(P,gemmone(),.032,1.43,.020)
        W=[(0,0),(.40,.10),(.95,.42),(.62,.42),(.78,.78),(.42,.60),(.40,.98),(.16,.62),(.02,.66)]; w=piastra(W,.04,.010,'xy')
        for s in (-1,1): f=lambda p:muovi(p,euler(0,.55,0)@euler(0,0,-.15),(.045,1.32,-.185),.33); g=(lambda p:f(p)) if s>0 else (lambda p:specchia(f(p))); P.add(g(w),'stoffa',osso={2:.5,1:.5}); [P.add(g(tubo([(0,.02,.03),(x*.55,y*.5+.03,.05),(x,y,.02)],[.040,.030,.004],6,7)),'oro',osso={2:.5,1:.5}) for x,y in ((.95,.42),(.78,.78),(.40,.98),(.02,.66))]
    def g(P): mano(P,6); manica(P,'acciaio','oro',bugna=lambda a,u:.007*abs(math.sin(a*4+(math.floor(u*7)%2)*PI/2))*(1-(u*7)%1),n=34,k=29); w=piastra([(0,0),(.40,.10),(.95,.42),(.62,.42),(.78,.78),(.42,.60),(.40,.98),(.16,.62),(.02,.66)],.06,.014,'xy'); f=lambda p:muovi(p,euler(0,0,.0),(.070,-.185,0),.145); g2(P,f(w),'stoffa'); [g2(P,f(tubo([(0,.02,.03),(x*.55,y*.5+.03,.05),(x,y,.02)],[.045,.034,.004],6,7)),'oro') for x,y in ((.95,.42),(.78,.78),(.40,.98))]; lungo(P,gemmone(),-.205,.016,.006); artigli(P,'gemma')
@tema('musa')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.014)
        # corona d'alloro e cetra dietro la testa
        for s in (-1,1): [H(P,M,muovi(foglia(),base(M.n(s*a)+V3(0,.35*(1 if k%2 else -.6),0),su=(-s*math.cos(a)*1,-.55,s*math.sin(a)) if 0 else V3(-s*math.cos(a),-.35*(1 if k%2 else -1),math.sin(a))),M.p(s*a,.006+.016*(1 if k%2 else -1),.014),.058*M.k),'oro') for k,a in enumerate(np.linspace(.28,2.45,13))]
        metti(P,cetra(),euler(-.10),tc(2.010,-.115) if M.e else V3(0,.125,-.115),.165 if M.e else .150,M.osso); gem(P,M,0,.004,.021,o=.016); [M_(P,M,Q1(sfera((0,0,0),1,8,6),'gemma',False),a,-.004,.0085,.018) for a in (-.24,.24)]
    def c(P):
        guscio(P,'bianco',lambda a,y,u:.005+.006*abs(math.sin(a*9))*(1-sm(y,1.36,1.46)),bordo='oro',ncol=80,scollo=1.46); cintura(P,'oro','oro',h=.018,orn=(gemmone(),.024)); falda_c(P,'bianco',1.075,.935,15,1.7,.022); striscia(P,[(1.0,1.545),(.45,1.42),(0,1.33),(-.5,1.22),(-1.1,1.12)],.022,'stoffa',.016,k=30); striscia(P,[(1.03,1.52),(.48,1.395),(.03,1.305),(-.47,1.195),(-1.07,1.10)],.005,'oro',.034,k=30); emblema(P,cetra(),.076,1.405,.034)
        cupola(P,'acciaio','oro',1,.122); [spalla(P,muovi(foglia(),base(V3(math.sin(a)*.8,.45,math.cos(a)*.8),su=(0,-1,0)),(math.sin(a)*(.126-.026*q),-.045+.048*q,math.cos(a)*(.126-.026*q)),.075),'oro') for q in range(2) for a in giro(10-3*q,.3*q)]
        # spartito di luce che gira dietro
        for k in range(4): P.add(tubo([V3(math.sin(a)*(.265+.018*k),1.44+.13*math.sin(a*1.0+.6)+.022*k,-.10-.17*math.cos(a)*1.0) for a in np.linspace(-1.35,1.35,30)],[.0015,.0042,.0042,.0015],5,30),'gemma',ol=False,osso={2:.8,1:.2})
        for a,k in ((-1.0,1),(-.55,3),(-.1,0),(.4,2),(.95,1)): p=V3(math.sin(a)*(.270+.018*k),1.44+.13*math.sin(a+.6)+.022*k,-.10-.17*math.cos(a)); P.add(sfera(p,(.018,.014,.014),9,6),'oro',osso={2:.8,1:.2}); P.add(tubo([p+V3(.014,0,0),p+V3(.014,.062,0),p+V3(.036,.046,0)],[.004,.004,.003],5,6),'oro',osso={2:.8,1:.2})
        spalla_q(P,cetra(),base(V3(.55,.10,.83)),A_(-.004,.085,.0),.085)
    def g(P): mano(P,6,{'bianco':'bianco'}); manica(P,'acciaio','oro'); lungo(P,cetra(),-.115,.055,.016,euler(0,0,PI) if 0 else None); [lungo_a(P,Q1(foglia(),'oro'),a,y,.046) for y in (-.205,) for a in giro(8)]; g2(P,tornio([(.072,-.035),(.094,-.020),(.112,.030),(.108,.034),(.086,-.012)],24,tappi=False),'bianco'); nocche(P,'oro',.010)
