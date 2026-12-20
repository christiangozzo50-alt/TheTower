from eroi_f import *
rnd=random.Random
def A(P,p,s,ol=True,o=None): P.add(p,s,ol=ol,osso=o)
def arto(P,pts,r,s,sn='oro',rn=None,n=9):
    """zampa a segmenti con gli snodi"""
    for i in range(len(pts)-1): A(P,t([pts[i],pts[i+1]],[r[i],r[i+1]],n),s)
    for p,q in zip(pts[1:-1],r[1:-1]): A(P,sf(p,(rn or 1.35)*q,9,6),sn)
def ruota(P,c,r,s='acciaio2',asse='x',raggi=6,sp=.10):
    q=Q(); q.add(to([(r*.80,-sp/2),(r,-sp/2),(r,sp/2*.4),(r*1.08,sp/2*.5),(r*1.08,sp/2),(r*.80,sp/2)],24,asse='z',tappi=False),s); q.add(tr((0,0,0),r*.80,sp*.35,'z',22,5),s,ol=False)
    for k in range(raggi): a=PI*k/raggi*2; q.add(t([(0,0,0),(math.cos(a)*r*.82,math.sin(a)*r*.82,0)],[r*.09,r*.06],6),s)
    q.add(to([(r*.22,-sp*.6),(r*.22,sp*.7),(r*.1,sp*.9)],12,asse='z'),'oro'); agg(P,q,eu(0,PI/2*(1 if c[0]>0 else -1)) if asse=='x' else None,c)
def occhi(P,c,d,r,slot='gemma',b='acciaio2',v=(0,0,1)):
    for s in (-1,1): q=Q(); q.add(to([(r*1.25,-r*.4),(r*1.3,r*.1),(r*1.0,r*.35)],14,asse='z'),b); q.add(sf((0,0,r*.12),(r*.95,r*.95,r*.5),11,7),slot,ol=False); agg(P,q,base(V3(v[0]+s*.18,v[1],v[2])),(c[0]+s*d,c[1],c[2]))
def denti(P,c,R,n,h,r,arco=2.2,giu=1,slot='osso',incl=.25,sz=1):
    for a in np.linspace(-arco/2,arco/2,n): d=V3(math.sin(a),0,math.cos(a)*sz); p=V3(*c)+d*R; A(P,t([p,p+V3(0,-h*giu,0)+d*h*incl],[r,.002],6),slot)
def molla(P,a,b,r,giri,sp,slot='acciaio'):
    a,b=V3(*a),V3(*b); B=base(b-a,(0,1,0) if abs((b-a)[1])<.8*np.linalg.norm(b-a) else (1,0,0)); A(P,t([a+(b-a)*u+B@V3(math.cos(u*giri*TAU)*r,math.sin(u*giri*TAU)*r,0) for u in np.linspace(0,1,giri*10)],[sp],6,giri*10),slot)
def massa(pts,vox=.03,tri=2600,l=3,n=0,seme=0):
    p=scolpisci([sf(c,r,16,11) for c,r in pts],vox,tri,l); return rumore(p,n,6,seme) if n else p
def carbone(P,pts,seme=1,br=True):
    rr=rnd(seme)
    for c,r in pts:
        W,F=sf(c,r,8,6); W=W+np.array([[rr.uniform(-.13,.13)*(r if np.isscalar(r) else min(r)) for _ in range(3)] for _ in W]); P.add((W,F),'scuro',ang=12)
def chiave(P,c,s=1.,R=None,osso=None):
    q=Q(); q.add(t([(0,0,0),(0,0,-.18)],[.024],9),'oro'); [q.add(mv(tr((0,0,0),.080,.024,'z',18,7),None,(x*.09,0,-.22)),'oro') for x in (-1,1)]; agg(P,q,R,c,s,osso)
def robot(P,s='acciaio',s2='acciaio2',b='oro',testa=True,r=1.):
    """corpo di latta sullo scheletro degli eroi"""
    P.add(to([(.10,.98),(.16*r,1.04),(.215*r,1.28),(.22*r,1.44),(.15*r,1.55),(.07,1.57)],20,sz=.80),s,osso='busto'); P.add(to([(.12,.88),(.17*r,.92),(.16*r,1.02),(.11,1.05)],18,sz=.85),s2,osso='bacino'); P.add(to([(.218*r,1.40),(.232*r,1.41),(.232*r,1.43),(.218*r,1.44)],20,sz=.80,tappi=False),b,osso='busto',ol=False)
    for i,(bo,g) in enumerate(((4,5),(6,7))):
        su(P,bo,U(sf((0,0,0),.085*r,12,8),b)); su(P,bo,U(t([(0,-.04,0),(0,-.31,0)],[.052*r,.044*r],10),s2)); su(P,g,U(sf((0,0,0),.056,10,7),b)); su(P,g,U(to([(.040,0),(.062*r,-.05),(.060*r,-.26),(.045,-.31)][::-1],12),s)); su(P,g,U(sc((0,-.375,.01),(.075,.11,.09),.02),s2))
    for h,k,f in ((8,9,10),(11,12,13)):
        su(P,h,U(sf((0,-.01,0),.085,11,7),b)); su(P,h,U(t([(0,-.04,0),(0,-.45,0)],[.066*r,.054],10),s2)); su(P,k,U(sf((0,0,0),.066,10,7),b)); su(P,k,U(to([(.05,-.38),(.072*r,-.33),(.078*r,-.08),(.05,-.03)],12),s)); su(P,f,U(sc((0,0,.05),(.12,.09,.25),.03),s2))
    if testa: H(P,to([(.05,1.60),(.11,1.64),(.125,1.76),(.115,1.88),(.06,1.95),(.004,1.96)],20),s); H(P,tr((0,1.63,0),.09,.016,'y',18,6),b)
def N0(): return Pezzo('m')
MARC=dict(coscia_dx=(.30,0,-.10),gamba_dx=(.30,0,0),piede_dx=(-.1,0,0),coscia_sx=(-.35,0,.10),gamba_sx=(.25,0,0),piede_sx=(.05,0,0),giu=.05)
FP=dict(acciaio2=0x3c4048,acciaio=0x9aa0ac)
# ---------------- FONDERIA
def crogiolo(v):
    P=N0(); pal=dict(acciaio2=0x4a3a34,stoffa=0x6a4438,gemma=0xff8a2a,oro=0xb07a3a,acciaio=0x7a6a62)
    if v==0:
        A(P,to([(.20,.34),(.38,.42),(.47,.62),(.50,.86),(.46,1.02),(.52,1.06),(.52,1.14),(.42,1.15)],26),'acciaio2'); A(P,to([(.44,1.09),(.2,1.16),(.004,1.18)],22,tappi=False),'gemma',False); A(P,to([(.50,.70),(.525,.71),(.525,.78),(.505,.79)],26,tappi=False),'oro')
        for a,l in ((.1,.34),(.75,.22),(-.6,.28),(2.6,.36),(-2.2,.2)): d=V3(math.sin(a),0,math.cos(a)); A(P,t([d*.42+V3(0,1.12,0),d*.54+V3(0,1.08,0),d*.53+V3(0,1.10-l,0)],[.05,.048,.034],7,10),'gemma',False)
        occhi(P,(0,.86,.49),.17,.075); A(P,t([(-.20,.62,.47),(-.07,.56,.50),(.07,.60,.50),(.20,.55,.47)],[.022],6,14),'gemma',False)
        for a in (.6,-.6,2.5,-2.5): d=V3(math.sin(a),0,math.cos(a)); arto(P,[d*.34+V3(0,.48,0),d*.62+V3(0,.42,0),d*.60+V3(0,.06,0)],[.07,.065,.055],'acciaio'); A(P,to([(.11,0),(.12,.03),(.06,.10)],12,c=tuple(d*.60)),'acciaio2')
    elif v==1:
        A(P,to([(.16,.66),(.36,.72),(.40,1.20),(.46,1.22),(.46,1.30),(.36,1.31)],24),'acciaio'); A(P,to([(.38,1.26),(.004,1.34)],20,tappi=False),'gemma',False); A(P,t([(.40,1.26,.0),(.60,1.30,.0)],[.10,.06],8),'acciaio'); A(P,t([(.52,1.30,0),(.62,1.28,0),(.66,1.0,0),(.65,.74,0)],[.05,.05,.04,.01],7,14),'gemma',False)
        A(P,t([(-.45,1.05,0),(-.52,1.5,0),(-.30,1.82,0),(0,1.92,0),(.30,1.82,0),(.52,1.5,0),(.45,1.05,0)],[.035],8,30),'acciaio2'); A(P,tr((0,1.98,0),.08,.025,'z',16,6),'oro'); occhi(P,(0,1.04,.39),.15,.07); denti(P,(0,.94,.02),.40,6,.10,.028,1.5,1)
        for s in (-1,1): arto(P,[(s*.42,1.05,.05),(s*.74,.92,.20),(s*.66,.58,.46)],[.06,.055,.045],'acciaio2'); [A(P,t([(s*.66,.58,.46),(s*.66+.07*math.sin(k*2.1),.46,.50+.06*math.cos(k*2.1)),(s*.66+.03*math.sin(k*2.1),.36,.50)],[.028,.026,.004],6,8),'acciaio') for k in range(3)]; arto(P,[(s*.20,.70,0),(s*.26,.38,.10),(s*.24,.08,0)],[.07,.06,.055],'acciaio2'); A(P,sc((s*.24,.05,.08),(.18,.10,.34),.03),'acciaio')
        pal.update(stoffa=0x8a4a3a,acciaio=0x6a5048)
    else:
        carbone(P,[((0,1.02,0),(.40,.36,.32)),((-.34,1.22,.0),.24),((.36,1.20,.02),.24),((0,.68,0),(.28,.22,.24)),((-.20,.36,.02),(.14,.26,.15)),((.22,.36,-.02),(.14,.26,.15)),((-.22,.08,.08),(.16,.10,.22)),((.24,.08,.04),(.16,.10,.22)),((-.56,.92,.12),(.14,.24,.14)),((.60,.92,.12),(.14,.24,.14)),((-.62,.58,.24),(.20,.19,.20)),((.66,.58,.24),(.20,.19,.20))],4)
        for L in ([(-.1,1.3,.26),(.02,1.10,.34),(-.06,.96,.34),(.06,.80,.28)],[(.22,1.24,.24),(.28,1.04,.28),(.18,.94,.32)],[(-.36,1.30,.22),(-.46,1.14,.20)],[(.60,1.04,.26),(.66,.86,.26)],[(-.20,.54,.17),(-.24,.36,.17)]): A(P,t(L,[.026,.032,.022],6,12),'gemma',False)
        A(P,to([(.14,1.34),(.25,1.40),(.27,1.60),(.31,1.62),(.31,1.68),(.24,1.69)],22),'acciaio2'); A(P,to([(.26,1.65),(.004,1.71)],18,tappi=False),'gemma',False); [A(P,t([(math.sin(a)*.24,1.68,math.cos(a)*.24),(math.sin(a)*.32,1.64,math.cos(a)*.32),(math.sin(a)*.32,1.64-l,math.cos(a)*.32)],[.035,.035,.02],6,8),'gemma',False) for a,l in ((.9,.22),(-1.2,.18),(2.8,.25))]; occhi(P,(0,1.53,.255),.10,.05)
    return P,pal,None
def tizzone(v):
    P=N0(); pal=dict(scuro=0x2a2426,gemma=0xff6a1a,acciaio2=0x3a3436)
    if v==0:
        carbone(P,[((0,.62,-.30),(.22,.22,.28)),((0,.66,.06),(.25,.25,.30)),((0,.74,.34),(.20,.21,.20)),((0,.90,.56),(.17,.17,.20)),((0,.84,.76),(.11,.09,.15)),((-.10,1.07,.50),(.05,.11,.04)),((.10,1.07,.50),(.05,.11,.04))]+[((s*.17,.34,z),(.08,.22,.09)) for s in (-1,1) for z in (-.38,.26)]+[((s*.17,.07,z+.05),(.09,.07,.12)) for s in (-1,1) for z in (-.38,.26)],3)
        A(P,t([(0,.72,-.54),(0,.95,-.72),(0,1.12,-.66),(0,1.30,-.78)],[.06,.07,.05,.004],7,14),'gemma',False); [A(P,t([(0,.86-.0*k,.22-.17*k),(0,1.06,.16-.17*k),(0,1.16,.06-.17*k)],[.07,.05,.004],6,8),'gemma',False) for k in range(4)]
        for s in (-1,1): A(P,sf((s*.085,.95,.70),(.035,.028,.03),8,6),'gemma',False); A(P,t([(s*.22,.78,.16),(s*.25,.64,.02),(s*.21,.58,-.20)],[.018,.024,.012],5,10),'gemma',False); A(P,t([(s*.05,.77,.87),(s*.05,.69,.88)],[.018,.002],5),'osso')
        A(P,t([(-.08,.79,.80),(0,.78,.90),(.08,.79,.80)],[.018],5,8),'gemma',False)
    elif v==1:
        A(P,massa([((0,.34,0),(.34,.24,.46)),((0,.40,-.16),(.30,.24,.30))],.03,1500),'scuro'); 
        for k in range(4): z=.30-.24*k; A(P,sc((0,.56-.03*abs(k-1.5),z),(.52-.06*abs(k-1.2),.13,.20),.03),'acciaio2'); A(P,sc((0,.50,z-.115),(.46,.05,.05),.01),'gemma',False)
        A(P,sf((0,.34,.52),(.20,.15,.16),14,9),'acciaio2'); occhi(P,(0,.40,.64),.09,.04)
        for s in (-1,1): A(P,t([(s*.07,.28,.64),(s*.18,.26,.82),(s*.06,.24,.94)],[.04,.035,.004],7,10),'osso'); [arto(P,[(s*.26,.32,z),(s*.52,.44,z*1.25),(s*.62,.02,z*1.45)],[.04,.034,.010],'acciaio2','gemma') for z in (-.30,.02,.32)]
        pal.update(acciaio2=0x54423c)
    else:
        rr=rnd(6); carbone(P,[((math.cos(a)*.40,.56+math.sin(a)*.40,rr.uniform(-.05,.05)),(.17,.17,.20)) for a in np.linspace(0,TAU,11)[:-1]]+[((0,.56,0),(.34,.34,.20))],6)
        for k in range(11): a=TAU*k/11+.2; d=V3(math.cos(a),math.sin(a),0); A(P,t([V3(0,.56,0)+d*.50,V3(0,.56,0)+d*.68+V3(-d[1],d[0],0)*.10,V3(0,.56,0)+d*.80+V3(-d[1],d[0],0)*.28],[.075,.05,.004],6,9),'gemma',False)
        occhi(P,(0,.66,.20),.13,.065,b='scuro'); A(P,t([(-.17,.46,.21),(-.06,.38,.24),(.06,.38,.24),(.17,.46,.21)],[.03,.045,.045,.03],6,12),'gemma',False); denti(P,(0,.47,.0),.24,5,.06,.02,1.1)
    return P,pal,None
# ---------------- STAZIONE
def locomostro(v):
    P=N0(); pal=dict(stoffa=0x7a2428,acciaio2=0x2e3238,gemma=0xffd88a)
    if v==0:
        A(P,to([(.30,-.55),(.34,-.52),(.34,.40),(.30,.46)],24,asse='z',c=(0,.78,0)),'acciaio2'); [A(P,to([(.34,-.02),(.36,-.015),(.36,.015),(.34,.02)],24,asse='z',c=(0,.78,z),tappi=False),'oro',False) for z in (-.3,0,.3)]; A(P,to([(.31,.44),(.29,.50),(.004,.51)],22,asse='z',c=(0,.78,0)),'acciaio2'); A(P,to([(.295,.45),(.31,.46),(.31,.50),(.285,.515)],24,asse='z',c=(0,.78,0),tappi=False),'oro'); A(P,to([(.10,0),(.125,.03),(.125,.16),(.10,.18),(.09,.1)],16,asse='z',c=(0,1.14,.40),tappi=False),'oro'); A(P,to([(.10,.12),(.004,.17)],14,asse='z',c=(0,1.14,.40),tappi=False),'gemma',False)
        A(P,to([(.08,0),(.07,.16),(.13,.30),(.12,.34),(.06,.34)],14,c=(0,1.08,.22)),'acciaio2'); A(P,to([(.11,0),(.12,.07),(.05,.14)],12,c=(0,1.08,-.08)),'oro'); A(P,sc((0,.98,-.50),(.62,.66,.40),.04),'stoffa'); A(P,sc((0,1.34,-.50),(.74,.06,.54),.02),'acciaio2')
        [A(P,mv(sc((0,0,0),(.15,.045,.04),.012),eu(0,0,s*.42),(s*.13,.90,.515)),'gemma',False) for s in (-1,1)]; A(P,sf((0,.68,.49),(.21,.12,.05),14,8),'gemma',False); denti(P,(0,.77,.30),.24,7,.11,.03,1.7,1,'acciaio'); denti(P,(0,.59,.30),.24,6,.09,.03,1.5,-1,'acciaio'); 
        for s in (-1,1): [ruota(P,(s*.36,.26,z),.24,'stoffa') for z in (-.38,.16)]; A(P,t([(s*.46,.24,-.40),(s*.46,.24,.30)],[.026],7),'acciaio')
        for x in np.linspace(-.28,.28,7): A(P,t([(x*.6,.42,.50),(x*1.2,.06,.74-abs(x)*.5)],[.022],6),'stoffa')
    elif v==1:
        A(P,sc((0,.46,0),(.80,.14,1.10),.04),'cuoio'); A(P,sc((0,.56,-.1),(.22,.34,.22),.03),'acciaio2'); A(P,t([(-.52,1.16,-.1),(0,.92,-.1),(.52,.68,-.1)],[.035],8),'acciaio'); [A(P,t([(s*.50,.92+s*-.24,-.26),(s*.50,.92+s*-.24,.06)],[.035],8),'cuoio2') for s in (-1,1)]
        for s in (-1,1): [ruota(P,(s*.42,.24,z),.23,'acciaio2') for z in (-.36,.36)]; arto(P,[(s*.36,.50,.40),(s*.66,.70,.62),(s*.40,.40,.98)],[.05,.045,.03],'acciaio2'); [A(P,t([(s*.40,.40,.98),(s*.40+(k-1)*.07,.30,1.10),(s*.40+(k-1)*.04,.18,1.08)],[.026,.022,.003],6,8),'acciaio') for k in range(3)]
        A(P,sc((0,.46,.60),(.70,.30,.12),.04),'acciaio2'); occhi(P,(0,.54,.66),.19,.075); denti(P,(0,.40,.40),.28,7,.14,.034,2.0); oblo(P,(0,1.0,.02),.10)
        pal.update(cuoio=0x6a4a32,stoffa=0x4a5a6a)
    else:
        A(P,sc((0,1.0,-.08),(.66,.74,.96),.12,3) if 0 else scatola((0,1.0,-.08),(.66,.74,.96),.12,3),'stoffa'); A(P,sc((0,1.40,-.08),(.74,.08,1.06),.03),'acciaio2'); [A(P,sc((s*.335,1.10,z),(.03,.30,.24),.02),'gemma',False) for s in (-1,1) for z in (-.28,.14)]; A(P,sc((0,.80,-.08),(.69,.05,.99),.01),'oro',False)
        [A(P,sc((x,1.12,.41),(.22,.28,.03),.02),'gemma',False) for x in (-.16,.16)]; [A(P,t([(-.28*s,1.28,.43),(-.05*s,1.21,.43)],[.025],6),'scuro') for s in (-1,1)]; denti(P,(0,.80,.28),.16,6,.12,.03,2.6,1,'osso'); denti(P,(0,.62,.28),.16,6,.10,.03,2.6,-1,'osso')
        for s in (-1,1): [ruota(P,(s*.38,.30,z),.28,'oro') for z in (-.40,.28)]; A(P,t([(s*.30,1.46,.36),(s*.34,1.62,.46),(s*.34,1.52,.52)],[.018],6,10),'acciaio2'); A(P,to([(.05,0),(.065,.02),(.065,.12),(.03,.16)],10,c=(s*.34,1.34,.52)),'gemma',False)
        rr=rnd(2); [A(P,t([(x,.64,-.50),(x*1.3,.40,-.78),(x*1.2+.1,.30,-1.0)],[.07,.05,.003],6,10),'lana') for x in (-.24,-.08,.08,.24)]
        pal.update(stoffa=0x3a5a5e,gemma=0x8affd8,lana=0x9ac8c0,oro=0xa89a5a)
    return P,pal,None
def baule(c,d,s='cuoio'):
    q=Q(); q.add(sc((0,0,0),d,.03),s); [q.add(sc((x*d[0]*.5,0,0),(d[0]*.07,d[1]*1.03,d[2]*1.03),.008),'cuoio2',ol=False) for x in (-.62,0,.62)]; q.add(sc((0,d[1]*.18,0),(d[0]*1.02,d[1]*.05,d[2]*1.02),.004),'scuro',ol=False); q.add(sc((0,d[1]*.14,d[2]*.52),(d[0]*.12,d[1]*.2,d[2]*.06),.006),'oro'); q.p=[(W+V3(*c),*r) for W,*r in q.p]; return q
def facchino(v):
    P=N0(); pal=dict(stoffa=0x8a2a32,acciaio=0xa8886a,acciaio2=0x4a4448,cuoio=0x7a5234,cuoio2=0x3c281c,gemma=0xffd27a)
    if v==0:
        G=posa(dx=(-.34,2.02,.10),sx=(.34,2.02,.10),**MARC); robot(P); veste(P,'stoffa',1.0,1.48,.045,svaso=0,k=8); bull(P,[(s*.07,y,rag(.3,y)+.055) for s in (-1,1) for y in (1.1,1.22,1.34)],.018,osso='petto'); H(P,to([(.126,1.86),(.130,1.96),(.12,1.975),(.004,1.98)],20),'stoffa'); H(P,tr((0,1.875,0),.130,.012,'y',20,5),'oro'); occhi(P,(0,1.775,.115),.048,.030); G_=G; appoggia(P,G,baule((0,0,0),(.92,.46,.50)),None,(0,2.30,.10),osso=2); appoggia(P,G,baule((0,0,0),(.56,.28,.36),'stoffa3'),eu(0,.3,0),(.08,2.67,.08),osso=2); pal.update(stoffa3=0x4a6a5a)
    elif v==1:
        G=posa(dx=(-.50,.92,.16),sx=(.50,.92,.16),**MARC); robot(P,r=1.12); veste(P,'stoffa',1.0,1.50,.075,svaso=0,k=8)
        for s in (-1,1):
            P.add(t([(s*.20,1.30,-.08),(s*.52,1.46,-.10),(s*.50,1.80,.22)],[.050,.045,.04],9,16),'acciaio2',osso='petto'); P.add(sf((s*.52,1.46,-.10),.07,9,6),'oro',osso='petto'); appoggia(P,G,baule((0,0,0),(.42,.34,.18),'cuoio' if s<0 else 'stoffa3'),eu(0,0,s*.14),(s*.54,.70,.16),osso=0); q=baule((0,0,0),(.36,.28,.22),'stoffa3' if s<0 else 'cuoio'); agg(P,q,eu(0,0,-s*.2),(s*.52,2.0,.24),1,'petto')
        H(P,sc((0,1.86,.0),(.34,.26,.28),.05),'acciaio'); H(P,sc((0,1.86,.145),(.24,.07,.03),.01),'gemma',ol=False); H(P,to([(.13,1.98),(.15,2.06),(.004,2.08)],18),'stoffa'); H(P,sc((0,1.99,.14),(.2,.02,.12),.008),'scuro'); pal.update(stoffa=0x2a4a6a,stoffa3=0x8a4a2a)
    else:
        G=None; rr=rnd(5); L=[((0,.98,0),(.74,.54,.44),0,'cuoio'),((.02,1.44,.02),(.60,.34,.40),.10,'stoffa3'),((-.02,1.80,.04),(.40,.34,.32),-.08,'cuoio')]
        for c,d,a,s in L: agg(P,baule((0,0,0),d,s),eu(0,a,a*.5),c)
        for s in (-1,1): agg(P,baule((0,0,0),(.24,.40,.24),'stoffa3'),eu(0,0,s*.35),(s*.54,1.32,.06)); agg(P,baule((0,0,0),(.30,.48,.28),'cuoio'),eu(-.5,0,s*.10),(s*.66,.86,.26)); agg(P,baule((0,0,0),(.28,.36,.28),'stoffa3'),None,(s*.22,.54,0)); agg(P,baule((0,0,0),(.34,.28,.46),'cuoio'),None,(s*.25,.16,.06)); A(P,t([(s*.14,1.66,.18),(s*.15,1.67,.21)],[.02],5),'gemma',False)
        A(P,sc((0,1.70,.215),(.30,.05,.02),.005),'scuro',False); denti(P,(0,1.73,.06),.16,6,.07,.018,1.5); occhi(P,(0,1.88,.21),.09,.042); A(P,t([(-.12,1.97,0),(-.10,2.07,0),(.10,2.07,0),(.12,1.97,0)],[.02],7,12),'cuoio2'); pal.update(stoffa3=0x5a6a4a)
    return P,pal,G
# ---------------- MINIERA
def talpa(v):
    P=N0(); pal=dict(pelo=0x4a3a36,pelle=0xd8988a,acciaio2=0x3c4048,gemma=0xffc45a,stoffa=0xd0922a)
    def punta(P,c,R,l,r,slot='acciaio'):
        q=Q(); q.add(t([(0,0,l*k/22) for k in range(23)],[r*(1-k/22)**.85+.004 for k in range(23)],14,60,bugna=lambda u,a:1+.16*math.cos(a-u*26)),slot); q.add(to([(r*1.05,-.06),(r*1.2,-.03),(r*1.2,.03),(r*1.0,.05)],18,asse='z'),'oro'); agg(P,q,R,c)
    if v==0:
        A(P,massa([((0,.46,-.12),(.40,.38,.46)),((0,.52,.26),(.30,.28,.30)),((0,.50,.46),(.20,.19,.20))],.03,2400),'pelo'); punta(P,(0,.50,.60),None,.46,.15); occhi(P,(0,.68,.46),.12,.07); A(P,tr((0,.62,.30),.28,.022,'z',22,6),'cuoio2',False)
        for s in (-1,1): A(P,sf((s*.38,.28,.30),(.12,.10,.16),10,7),'pelo'); [A(P,t([(s*.44+(k-1.5)*.05,.24,.40),(s*.46+(k-1.5)*.07,.20,.56),(s*.46+(k-1.5)*.07,.06,.64)],[.030,.026,.003],6,9),'osso') for k in range(4)]; A(P,sf((s*.26,.08,-.34),(.10,.07,.18),9,6),'pelle')
        q=Q(); agg(P,q); A(P,to([(.30,.0),(.34,.02),(.26,.10),(.04,.17)],18,c=(0,.74,.14),sz=.85),'stoffa'); A(P,to([(.05,0),(.065,.04),(.004,.05)],12,asse='z',c=(0,.82,.36)),'gemma',False); A(P,t([(0,.42,-.54),(.04,.40,-.72),(.10,.50,-.84)],[.03,.02,.004],6,8),'pelle')
    elif v==1:
        A(P,sc((0,.52,-.10),(.62,.50,.80),.12),'stoffa'); A(P,sc((0,.80,-.16),(.46,.14,.48),.05),'acciaio2'); punta(P,(0,.52,.34),None,.72,.28); occhi(P,(0,.86,.16),.15,.06)
        for s in (-1,1):
            pts=[]; n=18
            for k in range(n): a=TAU*k/n; pts.append((s*.42,.22+.19*math.sin(a),-.10+(.36 if math.cos(a)>0 else -.36)+.19*math.cos(a)))
            A(P,t(pts,[.055],8,n,chiuso=True,flat=1.5,su=(1,0,0)),'acciaio2'); [A(P,to([(.13,-.05),(.13,.05)],14,asse='x',c=(s*.42,.22,z)),'acciaio') for z in (-.44,-.10,.24)]; A(P,t([(s*.16,.84,-.40),(s*.17,1.15,-.46)],[.05,.06],9),'acciaio2'); arto(P,[(s*.32,.66,.14),(s*.64,.74,.34),(s*.56,.44,.62)],[.06,.05,.04],'acciaio'); punta(P,(s*.56,.42,.64),eu(.5,0,0),.30,.07)
        [A(P,sc((0,.52,-.10+.18*k),(.64,.03,.05),.004),'scuro',False) for k in (-1.6,-.6,.4,1.4)]; pal.update(stoffa=0xc8922a)
    else:
        L=[(.0,.30,-1.0),(.10,.22,-.62),(-.06,.30,-.22),(.0,.66,.02),(.0,1.14,.06),(.0,1.48,.30)]; q=t(L,[.06,.16,.22,.25,.25,.22],16,70,bugna=lambda u,a:1+.10*math.sin(u*95)); A(P,q,'pelle'); d=V3(0,.45,1.); d/=np.linalg.norm(d); B=base(d); c=V3(0,1.50,.34); punta(P,c+d*.06,B,.50,.17)
        for k in range(5): a=TAU*k/5+.3; o=B@V3(math.cos(a),math.sin(a),0); A(P,t([c+o*.18,c+o*.36+d*.16,c+o*.20+d*.46],[.07,.055,.005],8,12),'acciaio2')
        for k in range(4): s=1 if k%2 else -1; A(P,sf(c+B@V3(s*.17,.14-.10*(k//2),-.06),.035,8,6),'gemma',False)
        rr=rnd(4); [carbone(P,[((math.cos(a)*.42,.06,math.sin(a)*.40),(rr.uniform(.09,.17),.10,.12))],k) for k,a in enumerate(np.linspace(0,TAU,9)[:-1])]; [A(P,mv(tr((0,0,0),r*1.02,.022,'y',20,6),base(V3(0,.0,1))@eu(PI/2) if 0 else None,(0,y,z)),'acciaio2') for y,z,r in ((.86,.03,.25),(1.10,.05,.25))]; pal.update(pelle=0x8a5a62)
    return P,pal,None
def minatore_s(v):
    P=N0(); G=posa(dx=(-.34,1.20,.20),sx=(.36,1.02,.36) if v!=2 else (.40,1.40,.34),busto=(.18,0,0),testa=(-.10,.1,.12),**MARC); pal=dict(osso=0xd8ccb0,stoffa=0x5a4638,stoffa2=0x3a3a42,gemma=0x9affc8,acciaio2=0x4a4c52,oro=0x8a7a4a)
    if v==0:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa'},testa='negromante0'); nudo_testa(P,('stoffa','stoffa2','gemma')); gambe(P,'stoffa2'); veste(P,'stoffa2',1.0,1.36,.018,-.72,.72,0,k=8,n=20); stivali(P,'cuoio2',.4); H(P,sf((0,1.80,-.025),(.098,.115,.105),14,9),'osso'); H(P,t([(0,1.54,-.01),(0,1.68,-.01)],[.032],8),'osso'); cintura(P); casco(P,'stoffa3',True,1.865); [H(P,sf((s*.04,1.775,.092),(.022,.020,.014),8,6),'gemma',ol=False) for s in (-1,1)]; bretelle(P); impugna(P,G,piccone(0),-1,eu(-.5,0,.25),(0,.05,0),1.05); pal.update(stoffa3=0xa08a3a)
    elif v==1:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa','pelle':'stoffa2'},testa='monaco0'); casco(P,'acciaio2',True); rr=rnd(7); [H(P,sf((s*.042,1.765,.098),(.022,.016,.014),8,6),'gemma',ol=False) for s in (-1,1)]
        for b,c,n,s in ((4,(0,-.02,0),5,1.),(6,(0,-.05,0),4,.9),(2,(-.06,-.06,-.12),6,1.1),(7,(0,-.2,0),4,.8),(3,(.06,.10,-.06),3,.8)):
            q=Q()
            for k in range(n): d=V3(rr.uniform(-1,1),rr.uniform(.2,1),rr.uniform(-1,.5)); d/=np.linalg.norm(d); l=rr.uniform(.14,.32)*s; w=.035*s; q.add(mv(to([(w*.8,0),(w,l*.65),(.002,l)],6),base(d)@eu(PI/2)),'gemma',ol=True)
            su(P,b,q,None,c)
        impugna(P,G,piccone(0),-1,eu(-.5,0,.25),(0,.05,0),1.05); pal.update(gemma=0x8a7aff,stoffa=0x5a5a62,stoffa2=0x7a7a84)
    else:
        corpo(P,'negromante0',via=('gemma','oro'),parte='su'); q=Q(); W=veste(P,'stoffa',.22,1.06,.03,svaso=.10,strappi=.30,seme=5,k=12); H(P,sf((0,1.77,.065),(.075,.10,.06),12,8),'scuro',ol=False); [H(P,sf((s*.035,1.785,.118),(.018,.018,.012),7,5),'gemma',ol=False) for s in (-1,1)]
        l=Q(); l.add(tr((0,.0,0),.05,.010,'z',14,5),'oro'); l.add(to([(.03,-.05),(.09,-.09),(.09,-.11)],12),'oro'); l.add(to([(.075,-.11),(.08,-.28)],12),'gemma',ol=False); l.add(to([(.09,-.28),(.10,-.32),(.07,-.34)][::-1],12),'oro'); [l.add(t([(math.sin(a)*.088,-.10,math.cos(a)*.088),(math.sin(a)*.088,-.29,math.cos(a)*.088)],[.008],5),'oro',ol=False) for a in np.linspace(0,TAU,5)[:-1]]; impugna(P,G,l,1,None,(0,-.05,0),1.35); impugna(P,G,piccone(0),-1,eu(.5,0,-.2),(0,-.1,0),1.); pal.update(stoffa=0x3a4450,gemma=0x8affea)
    return P,pal,G
# ---------------- ARSENALE
def canna(P,c,R,l,r,slot='acciaio2',b='oro',fuoco=False):
    q=Q(); q.add(to([(r*.4,-l*.16),(r*.5,-l*.12),(r*1.12,-l*.08),(r*1.15,.0),(r*.95,l*.5),(r*.85,l*.90),(r*1.1,l*.93),(r*1.1,l),(r*.66,l),(r*.62,l*.9)],22,asse='z',tappi=False),slot); q.add(to([(r*.64,l*.92),(.004,l*.92)],16,asse='z',tappi=False),'gemma' if fuoco else 'scuro',ol=False); q.add(sf((0,0,-l*.18),r*.3,9,6),b); [q.add(to([(r*k1,z*l-.012),(r*k1*1.06,z*l),(r*k1,z*l+.012)],22,asse='z',tappi=False),b,ol=False) for z,k1 in ((.12,1.12),(.45,.98))]; agg(P,q,R,c)
def cannoniere(v):
    P=N0(); pal=dict(acciaio2=0x3a4654,acciaio=0x8a94a0,stoffa=0x2a4a6a,gemma=0xffa84a)
    if v==0:
        A(P,sf((0,.62,0),(.36,.22,.36),20,12),'stoffa'); A(P,to([(.35,-.03),(.385,0),(.35,.03)],24,c=(0,.62,0),tappi=False),'oro'); canna(P,(0,.86,.0),eu(-.28),.82,.19,fuoco=True); occhi(P,(0,.66,.36),.13,.055)
        for a in (.6,-.6,1.5,-1.5,2.5,-2.5): d=V3(math.sin(a),0,math.cos(a)); arto(P,[d*.30+V3(0,.58,0),d*.66+V3(0,.80,0),d*.88+V3(0,.02,0)],[.05,.045,.012],'acciaio')
    elif v==1:
        canna(P,(0,.74,-.2),eu(-.12),1.0,.24); A(P,sc((0,.46,-.24),(.40,.22,.80),.05),'cuoio'); [ruota(P,(s*.38,.36,-.06),.33,'cuoio') for s in (-1,1)]; occhi(P,(0,1.04,.14),.14,.07); 
        for s in (-1,1): arto(P,[(s*.26,.70,-.2),(s*.62,.94,-.05),(s*.66,.60,.34)],[.06,.052,.045],'acciaio'); A(P,sf((s*.66,.56,.38),.085,9,7),'acciaio2')
        A(P,sf((.66,.74,.42),.13,12,8),'scuro'); A(P,t([(.66,.86,.42),(.70,.95,.44)],[.014],5),'lana'); A(P,sf((.70,.97,.44),.03,7,5),'gemma',False); q=Q(); q.add(to([(.22,0),(.24,.02),(.18,.10),(.004,.14)],16,sz=.7),'stoffa'); agg(P,q,eu(0,PI/2),(0,.99,-.12)); A(P,to([(.0,0),(.03,.0)],4) if 0 else sf((0,1.14,-.12),.03,7,5),'oro'); pal.update(cuoio=0x6a4a34,stoffa=0x24344e)
    else:
        A(P,to([(.50,.30),(.56,.36),(.50,.58),(.32,.76),(.20,.80)],24,sz=1.12),'acciaio2'); [A(P,t([(math.sin(a)*.52,.40,math.cos(a)*.58),(math.sin(a)*.40,.68,math.cos(a)*.44),(math.sin(a)*.2,.80,math.cos(a)*.22)],[.018],5,9),'oro',False) for a in np.linspace(0,TAU,9)[:-1]]; canna(P,(0,.80,-.02),eu(-1.0),.46,.21,'acciaio',fuoco=True); A(P,sf((0,.36,.70),(.18,.16,.20),14,9),'stoffa3'); A(P,to([(.18,-.03),(.20,0),(.15,.12),(.004,.15)],16,c=(0,.42,.70)),'acciaio2'); occhi(P,(0,.42,.86),.085,.04); A(P,t([(-.09,.29,.86),(0,.27,.90),(.09,.29,.86)],[.014],5,8),'scuro',False)
        for s in (-1,1): [(A(P,t([(s*.36,.30,z),(s*.56,.22,z*1.1),(s*.58,.06,z*1.15)],[.10,.10,.10],9,10),'stoffa3')) for z in (-.36,.36)]
        pal.update(stoffa3=0x6a7a5a,stoffa=0x4a5a3a)
    return P,pal,None
def mina(v):
    P=N0(); pal=dict(acciaio2=0x3a4450,gemma=0xff4a3a,acciaio=0x7a8490,oro=0xb08a3a)
    def spine(c,r,n,l,seme=0,salta=.75,slot='oro'):
        for i in range(n):
            y=1-2*(i+.5)/n; a=i*2.39996+seme; q=math.sqrt(1-y*y); d=V3(math.cos(a)*q,y,math.sin(a)*q)
            if d[2]>salta: continue
            p=V3(*c)+d*r; agg(P,U(to([(.055,-.02),(.055,.02),(.030,.03),(.026,l),(.034,l+.01),(.02,l+.04)],9),slot),base(d)@eu(PI/2),p)
    if v==0:
        A(P,sf((0,.95,0),.44,24,15),'acciaio2'); A(P,to([(.437,-.03),(.46,-.02),(.46,.02),(.437,.03)],28,c=(0,.95,0),tappi=False),'acciaio'); spine((0,.95,0),.44,18,.12); oblo(P,(0,1.0,.40),.17); A(P,sf((0,1.0,.47),(.05,.09,.03),8,6),'scuro',False); L=[(0,.52,0),(.05,.36,.0),(-.02,.18,.03),(.06,.04,.0)]; agg(P,catena(L[0],L[-1],8,.05,0)) 
    elif v==1:
        for x,y,r in ((-.34,1.12,.30),(.36,.82,.26)): A(P,sf((x,y,0),r,20,13),'acciaio2'); spine((x,y,0),r,14,.09,x); q=Q(); occhi(P,(x,y+.04,r*.93),.09,.045); A(P,t([(x-.10,y-.10,r*.92),(x,y-.13,r*.98),(x+.10,y-.10,r*.92)],[.014],5,8),'gemma',False)
        agg(P,catena((-.10,.98,0),(.14,.92,0),7,.05,.10)); agg(P,catena((-.34,.82,0),(-.28,.10,.0),9,.045,0)); agg(P,catena((.36,.56,0),(.40,.06,0),7,.045,0))
    else:
        W,F=sf((0,.95,0),(.44,.40,.44),24,16); A(P,(W,F),'stoffa3'); spine((0,.95,0),.42,26,.07,1,.8,'acciaio'); occhi(P,(0,1.10,.36),.19,.085,'lana','oro'); [A(P,sf((s*.20,1.10,.445),.035,7,5),'scuro',False) for s in (-1,1)]; A(P,to([(.10,-.02),(.12,.02),(.07,.04)],14,asse='z',c=(0,.86,.42)),'oro'); A(P,to([(.07,.03),(.004,.03)],10,asse='z',c=(0,.86,.42),tappi=False),'gemma',False)
        for s in (-1,1): A(P,mv(pi([(0,.10),(.22,.20),(.27,.04),(.20,-.12),(0,-.08)],.025,.006,'xy'),eu(0,-.5*s if s>0 else PI+.5,0),(s*.40,.94,.0)),'oro')
        A(P,mv(pi([(0,.06),(.24,.24),(.18,0),(.24,-.24),(0,-.06)],.025,.006,'xy'),eu(0,PI/2,0),(0,.95,-.42)),'oro'); A(P,t([(0,1.32,0),(0,1.48,.06),(0,1.50,.20)],[.014],5,8),'acciaio'); A(P,sf((0,1.49,.23),.05,9,6),'gemma',False); pal.update(stoffa3=0xc87a3a)
    return P,pal,None
# ---------------- SERRA
def trappola(P,c,d,r,su_=.7,slot='stoffa',n=9):
    """bocca di dionea rivolta verso d"""
    B=base(V3(*d))
    for s in (1,-1):
        q=Q(); G_=np.array([[(math.sin(a)*r*(math.sin(u*PI/2)**.8),(1-math.cos(u*PI/2))*-.0+r*.42*math.cos(u*PI/2)*(1 if b else .72),r*.15+math.cos(a)*r*math.sin(u*PI/2)**.8) for a in (np.linspace(0,TAU,21)[:-1])] for b in (1,) for u in np.linspace(0.02,1,6)]+[[(math.sin(a)*r*.97*math.sin(u*PI/2)**.8,r*.42*math.cos(u*PI/2)*.74-.01,r*.15+math.cos(a)*r*.97*math.sin(u*PI/2)**.8) for a in np.linspace(0,TAU,21)[:-1]] for u in np.linspace(1,.02,6)])
        W,F=griglia(G_,True); m=20; q.p.append((W[:6*m+m],[f for f in F if max(f)<7*m],SI['pelo'],True,None,50)); q.p.append((W,[f for f in F if min(f)>=6*m],SI[slot],False,None,50))
        for a in np.linspace(-2.0,2.0,n): p=V3(math.sin(a)*r,0,r*.15+math.cos(a)*r); q.add(t([p,p+V3(math.sin(a)*.05,-r*.16,.04*math.cos(a)),p+V3(math.sin(a)*.02,-r*.34,0)],[r*.045,r*.035,.002],5,7),'osso')
        q.copia([ (W@eu(-su_/2,0,0).T,*k) for W,*k in q.p[:0]]); R=eu(-su_*.5,0,0)
        for W,F,*k in q.p:
            W=(W-V3(0,0,-r*.75))@R.T+V3(0,0,-r*.75); 
            if s<0: W=W*V3(1,-1,1); F=[f[::-1] for f in F]
            P.p.append((W@B.T+V3(*c),F,*k))
def vaso(P,c,r,h,slot='stoffa3'): A(P,to([(r*.62,0),(r*.68,.02),(r*.92,h*.78),(r*1.08,h*.80),(r*1.08,h),(r*.92,h),(r*.88,h*.9)],24,c=c),slot); A(P,to([(r*.9,h*.9),(.004,h*.93)],18,c=c,tappi=False),'scuro',False)
def foglia_(P,a,l,w,c,alza=.3,slot='pelo'):
    d=V3(math.sin(a),0,math.cos(a)); A(P,t([V3(*c),V3(*c)+d*l*.5+V3(0,l*alza,0),V3(*c)+d*l+V3(0,l*alza*.2,0)],[.02,w,.004],7,12,flat=.16,su=(0,1,0)),slot)
def dionea(v):
    P=N0(); pal=dict(pelo=0x4a8a3a,stoffa=0xd0405a,stoffa3=0xb0603a,scuro=0x2a1e16,osso=0xe8f0c0,gemma=0xfff08a,oro=0xb8923a)
    if v==0:
        vaso(P,(0,0,0),.34,.46); A(P,t([(0,.42,0),(-.10,.78,-.12),(.02,1.08,-.06),(0,1.26,.12)],[.08,.065,.06,.07],10,24),'pelo'); trappola(P,(0,1.34,.34),(0,.10,1),.36,.95); [foglia_(P,a,.50,.10,(0,.44,0)) for a in (.8,-.8,2.2,-2.2,3.1)]; [A(P,sf((s*.19,1.56,.30),.05,9,6),'gemma',False) for s in (-1,1)]
    elif v==1:
        vaso(P,(0,0,0),.40,.40); 
        for x,y,z,r,q in ((-.36,1.02,.22,.21,-.35),(.38,.86,.28,.20,.4),(0,1.44,.10,.27,0)): A(P,t([(x*.2,.38,0),(x*.7+.06,y*.6,-.10),(x*.95,y-.04,z-.14)],[.06,.05,.05],9,18),'pelo'); trappola(P,(x,y,z+r*.6),(q,.05,1),r,.95,n=7); [A(P,sf((x+s*r*.5,y+r*.55,z+r*.4),r*.15,8,6),'gemma',False) for s in (-1,1)]
        [foglia_(P,a,.44,.08,(0,.38,0)) for a in np.linspace(.5,5.8,6)]
    else:
        for a in (.5,-.5,1.5,-1.5,2.6,-2.6): d=V3(math.sin(a),0,math.cos(a)); A(P,t([V3(0,.52,0),d*.34+V3(0,.56,0),d*.52+V3(0,.26,0),d*.74+V3(0,.02,0)],[.10,.075,.05,.008],8,18,bugna=lambda u,a:1+.1*math.sin(u*30)),'cuoio')
        A(P,massa([((0,.58,0),(.28,.20,.28)),((0,.74,0),(.20,.16,.20))],.03,900,2,.02),'cuoio'); A(P,t([(0,.8,0),(0,1.0,-.05),(0,1.14,.0)],[.07,.055,.06],9,12),'pelo'); trappola(P,(0,1.20,.16),(0,.12,1),.27,.85); [A(P,sf((s*.14,1.36,.14),.04,8,6),'gemma',False) for s in (-1,1)]
        for k in range(8): a=TAU*k/8; A(P,t([(math.sin(a)*.46,.72,math.cos(a)*.46),(math.sin(a)*.47,1.25,math.cos(a)*.47),(math.sin(a)*.34,1.62,math.cos(a)*.34),(0,1.80,0)],[.014],5,16),'oro')
        A(P,tr((0,.72,0),.465,.026,'y',32,7),'oro'); A(P,tr((0,1.25,0),.468,.014,'y',32,5),'oro'); A(P,sf((0,1.83,0),.05,9,6),'oro'); [A(P,mv(pi([(0,0),(.16,.04),(.10,.22)],.012,0,'xy'),base((math.sin(a),.1,math.cos(a))),(math.sin(a)*.465,.80,math.cos(a)*.465)),'iride') for a in (1.4,2.2,-2.0,-1.1)]; pal.update(cuoio=0x5a4630,iride=0xa8e0d8)
    return P,pal,None
def calabrone(v):
    P=N0(); pal=dict(oro=0xd9a13a,acciaio2=0x2e2a30,iride=0xbfe8f0,gemma=0xff5a3a,acciaio=0xa8b0bc); y=1.05
    def ali_(c,l,w,n=2,apre=.5):
        for s in (-1,1):
            for k in range(n): a=.35-.45*k; d=V3(s*math.cos(a),math.sin(a)+.25,-.35-.3*k); d/=np.linalg.norm(d); p=V3(*c); A(P,t([p,p+d*l*.55,p+d*l],[.02,w,.01],8,12,flat=.10,su=tuple(np.cross(d,V3(0,0,1)))),'iride'); A(P,t([p,p+d*l*.5+V3(0,w*.6,0),p+d*l],[.014,.011,.005],5,10),'oro',False)
    if v==0:
        A(P,sf((0,y,.02),(.21,.20,.24),16,11),'acciaio2'); A(P,sf((0,y+.02,.34),(.18,.17,.16),16,10),'oro'); occhi(P,(0,y+.06,.44),.11,.07)
        for k in range(6): z=-.22-.12*k; r=[.19,.23,.22,.18,.12,.06][k]; A(P,to([(r*.8,-.065),(r,-.04),(r,.04),(r*.8,.065)],18,asse='z',c=(0,y-.03-.035*k*k*.35,z)),'oro' if k%2==0 else 'acciaio2')
        A(P,t([(0,y-.30,-.88),(0,y-.40,-1.06),(0,y-.46,-1.22)],[.045,.026,.002],7,9),'acciaio'); ali_((0,y+.16,.0),.78,.13); chiave(P,(0,y+.20,-.10),.9,eu(PI/2)); 
        for s in (-1,1): [arto(P,[(s*.14,y-.12,.12-.14*k),(s*.32,y-.24,.18-.18*k),(s*.28,y-.50,.20-.2*k)],[.022,.020,.006],'acciaio') for k in range(3)]; A(P,t([(s*.06,y-.04,.48),(s*.12,y-.10,.60),(s*.03,y-.14,.66)],[.028,.024,.003],6,8),'acciaio'); A(P,t([(s*.06,y+.18,.40),(s*.12,y+.34,.52),(s*.16,y+.32,.62)],[.012,.010,.014],5,9),'oro')
    elif v==1:
        A(P,sf((0,y,.30),(.20,.20,.20),16,11),'iride'); A(P,sf((0,y,.30),.09,9,6),'gemma',False); A(P,to([(.12,-.06),(.14,0),(.12,.06)],16,asse='z',c=(0,y,.10)),'oro'); [A(P,to([(.085-.008*k,-.07),(.09-.008*k,0),(.085-.008*k,.07)],12,asse='z',c=(0,y+.012*k,-.04-.15*k)),'oro' if k%2 else 'stoffa3') for k in range(8)]; A(P,sf((0,y+.10,-1.22),.07,10,7),'gemma',False); ali_((0,y+.10,.08),.95,.085,2); ali_((0,y+.08,-.08),.80,.08,1); [arto(P,[(s*.08,y-.10,.16-.08*k),(s*.18,y-.28,.24-.10*k),(s*.12,y-.44,.28-.1*k)],[.016,.014,.005],'oro') for s in (-1,1) for k in range(3)]; pal.update(stoffa3=0x3a8a7a,gemma=0xc8ff5a)
    else:
        A(P,sf((0,y-.30,-.10),(.34,.28,.42),20,13),'stoffa'); A(P,sc((0,y-.06,-.12),(.02,.10,.72),.005),'oro'); A(P,to([(.30,-.04),(.33,0),(.28,.05)],20,asse='z',c=(0,y-.30,.22)),'oro'); A(P,sf((0,y-.30,.36),(.22,.19,.16),14,9),'acciaio2'); occhi(P,(0,y-.22,.48),.11,.05)
        q=Q(); q.add(to([(.075,-.10),(.075,.22)],14,asse='z'),'iride'); q.add(to([(.085,.20),(.095,.22),(.085,.25),(.03,.28)],14,asse='z'),'oro'); q.add(t([(0,0,.26),(0,0,.60)],[.014,.002],6),'acciaio'); q.add(to([(.055,-.09),(.055,.12)],12,asse='z'),'gemma',ol=False); agg(P,q,eu(.18),(0,y-.36,.46))
        for s in (-1,1): [arto(P,[(s*.26,y-.42,.16-.24*k),(s*.56,y-.46,.24-.3*k),(s*.64,y-1.02,.30-.36*k)],[.04,.034,.010],'acciaio2') for k in range(3)]; A(P,mv(sf((0,0,0),(.20,.035,.46),12,7),eu(.35,s*.25,s*.65),(s*.34,y+.08,-.30)),'stoffa')
        pal.update(stoffa=0x2f7a4a,gemma=0xb8ff3a)
    return P,pal,None
# ---------------- CENTRALE
def saette(P,c,n,l,seme=0,r=.013,su_=.4):
    rr=rnd(seme)
    for k in range(n):
        a=TAU*k/n+rr.random(); L=[V3(*c)]; d=V3(math.cos(a),su_,math.sin(a)); [L.append(L[-1]+(d+V3(rr.uniform(-.9,.9),rr.uniform(-.9,.9),rr.uniform(-.9,.9)))*l/5) for _ in range(5)]; A(P,t(L,[r,r,r*.7,.002],4,len(L)),'gemma',False)
def coil(P,c,r,h,n,slot='stoffa3',R=None,nucleo='acciaio2'):
    q=Q(); q.add(to([(r*.85,0),(r*.85,h)],14),nucleo); [q.add(tr((0,h*(k+.5)/n,0),r,h/n*.46,'y',18,6),slot,ol=k%2==0) for k in range(n)]; [q.add(to([(r*1.25,y-.02),(r*1.3,y),(r*1.25,y+.02)],18),'oro') for y in (0,h)]; agg(P,q,R,c)
def isol(P,c,r,n,R=None,slot='lana'):
    q=Q(); [q.add(to([(r*.5,k*r*.7),(r*(1-.06*k),k*r*.7+r*.08),(r*(1-.06*k),k*r*.7+r*.22),(r*.5,k*r*.7+r*.5)],14),slot) for k in range(n)]; agg(P,q,R,c)
def bobinante(v):
    P=N0(); pal=dict(stoffa3=0xc8783a,gemma=0x9ae8ff,lana=0xe8e4d8,acciaio2=0x343846,oro=0xc8983a)
    if v==0:
        coil(P,(0,.62,0),.19,.62,9); A(P,tr((0,1.40,0),.26,.10,'y',28,10),'acciaio'); A(P,sf((0,1.46,0),.14,12,8),'gemma',False); A(P,to([(.26,0),(.30,.03),(.22,.10)],18,c=(0,.52,0)),'acciaio2'); occhi(P,(0,.94,.21),.09,.055); saette(P,(0,1.52,0),6,.36,2)
        for a in (0,TAU/3,-TAU/3): d=V3(math.sin(a),0,math.cos(a)); arto(P,[d*.22+V3(0,.56,0),d*.52+V3(0,.62,0),d*.60+V3(0,.10,0)],[.055,.05,.04],'acciaio2'); isol(P,tuple(d*.60),.10,2)
    elif v==1:
        G=posa(dx=(-.42,1.16,.30),sx=(.42,1.16,.30),**MARC); robot(P,'acciaio2','acciaio',testa=False)
        for b,s in ((4,-1),(6,1)): su(P,b,(lambda q:(coil(q,(0,-.30,0),.075,.24,6),q)[1])(Q())); su(P,b,(lambda q:(isol(q,(0,.02,0),.11,3),q)[1])(Q())); su(P,b+1,(lambda q:(saette(q,(0,-.40,0),4,.22,b,.010,-.6),q)[1])(Q())); su(P,b+1,U(sf((0,-.38,.0),.07,10,7),'gemma',False))
        q=Q(); isol(q,(0,1.58,0),.155,4); agg(P,q,None,(0,0,0),1,'testa'); H(P,sf((0,2.06,0),.10,14,9),'gemma',ol=False); [H(P,sf((s*.055,1.83,.135),(.026,.034,.018),8,6),'gemma',ol=False) for s in (-1,1)]; oblo(P,(0,1.30,.18),.075,'petto'); pal.update(acciaio2=0x3a5a7a); return P,pal,G
    else:
        y=1.1; A(P,tr((0,y,0),.46,.085,'z',40,10),'acciaio2'); [A(P,mv(tr((0,0,0),.105,.026,'y',14,6),eu(0,0,a),(math.cos(a)*.46,y+math.sin(a)*.46,0)),'stoffa3') for a in np.linspace(0,TAU,17)[:-1]]; A(P,sf((0,y,0),.19,16,11),'lana'); A(P,sf((0,y,.12),(.11,.11,.09),12,8),'gemma',False); A(P,sf((0,y,.20),(.035,.06,.02),7,5),'scuro',False); saette(P,(0,y,0),7,.50,5,.014,0); [A(P,t([(x,y-.50,0),(x*1.2,y-.72,.05),(x*.8,y-.94,-.04)],[.026,.02,.004],6,9),'scuro') for x in (-.18,0,.18)]
    return P,pal,None
def anguilla(v):
    P=N0(); pal=dict(scuro=0x23242e,gemma=0xffe87a,iride=0xd8eef4,oro=0xc8983a,stoffa3=0xc8783a)
    if v==0:
        L=[(0,.70,-1.0),(.28,.86,-.66),(-.10,1.02,-.34),(-.22,.92,.0),(.10,1.0,.26),(.04,1.18,.46)]; A(P,t(L,[.02,.07,.10,.12,.12,.10],12,70,bugna=lambda u,a:1+.06*math.sin(u*150)),'scuro'); pts=cr(L,9); [A(P,sf(p+V3(0,.0,0),(.135,.13,.05),12,7),'oro') for p in pts[2:8:1]]
        c=(.04,1.24,.54); A(P,to([(.085,-.10),(.10,-.08),(.10,.04),(.085,.06)],14,asse='z',c=c),'oro'); A(P,to([(.085,.05),(.12,.12),(.18,.26),(.15,.40),(.05,.46),(.004,.465)],18,asse='z',c=c),'iride'); A(P,t([(c[0]-.05,c[1],c[2]+.08),(c[0]-.06,c[1]+.06,c[2]+.22),(c[0],c[1]-.04,c[2]+.26),(c[0]+.06,c[1]+.06,c[2]+.22),(c[0]+.05,c[1],c[2]+.08)],[.016],6,18),'gemma',False)
        [A(P,t([(p[0],p[1]+.10,p[2]),(p[0],p[1]+.26,p[2]-.06)],[.03,.003],5),'gemma',False) for p in pts[1:7]]; saette(P,(c[0],c[1],c[2]+.40),5,.22,3,.010,0)
    elif v==1:
        y=1.25; A(P,to([(.16,y-.20),(.20,y-.14),(.34,y+.04),(.36,y+.22),(.26,y+.42),(.10,y+.50),(.004,y+.51)],24),'iride'); A(P,to([(.16,y-.30),(.20,y-.28),(.20,y-.18),(.16,y-.14)],18),'oro'); [A(P,tr((0,y-.27+.05*k,0),.20,.014,'y',18,5),'oro',False) for k in range(3)]; A(P,t([(-.08,y-.14,0),(-.14,y+.16,0),(-.05,y+.06,.04),(0,y+.22,0),(.05,y+.06,-.04),(.14,y+.16,0),(.08,y-.14,0)],[.018],6,30),'gemma',False); occhi(P,(0,y+.02,.33),.12,.05,'scuro','oro')
        rr=rnd(3); [A(P,t([(math.sin(a)*.14,y-.28,math.cos(a)*.14),(math.sin(a)*.26+.06*math.sin(k),y-.56,math.cos(a)*.22),(math.sin(a)*.18,y-.82,math.cos(a)*.18),(math.sin(a)*.28,y-1.06-.08*(k%3),math.cos(a)*.24)],[.026,.022,.018,.004],6,18),'scuro' if k%2 else 'stoffa3') for k,a in enumerate(np.linspace(0,TAU,10)[:-1])]; [A(P,sf((math.sin(a)*.28,y-1.08-.08*(k%3),math.cos(a)*.24),.026,6,5),'gemma',False) for k,a in enumerate(np.linspace(0,TAU,10)[:-1])]
    else:
        y=1.0; G_=[]
        pts=[(0,.46),(.20,.36),(.62,.06),(.74,-.12),(.40,-.16),(.16,-.34),(0,-.38),(-.16,-.34),(-.40,-.16),(-.74,-.12),(-.62,.06),(-.20,.36)]; W,F=pi(pts,.10,.02,'xy',bomb=.0); W=np.c_[W[:,0],W[:,2]+.16*np.abs(W[:,0])**1.2,W[:,1]]; A(P,(W+V3(0,y,0),F),'acciaio2'); A(P,sf((0,y+.05,.06),(.24,.13,.34),16,10),'acciaio2'); A(P,t([(0,y,-.34),(.05,y+.04,-.66),(-.05,y+.12,-.98),(.04,y+.06,-1.24)],[.05,.035,.025,.006],7,20),'scuro'); occhi(P,(0,y+.12,.32),.12,.045); [coil(P,(s*.30,y+.02,-.04),.06,.16,4) for s in (-1,1)]; [A(P,sf((s*.30,y+.24,-.04),.05,9,6),'gemma',False) for s in (-1,1)]; [A(P,t([(s*.24,y+.10,.10),(s*.48,y+.16,-.0),(s*.68,y+.18,-.10)],[.012],5,9),'gemma',False) for s in (-1,1)]; saette(P,(0,y+.1,0),5,.4,8,.011,.2); pal.update(acciaio2=0x3a4a6a); P.p=[((W-V3(0,y,0))@eu(.55,0,.12).T+V3(0,y,0),*k) for W,*k in P.p]
    return P,pal,None
# ---------------- OROLOGIO
def cucu_casa(P,c,s=1.,slot='cuoio'):
    q=Q(); q.add(sc((0,0,0),(.62,.60,.40),.02),slot); 
    for x in (-1,1): q.add(mv(sc((0,0,0),(.56,.07,.56),.015),eu(0,0,-x*.72),(x*.20,.43,0)),'cuoio2'); q.add(t([(x*.28,-.28,.21),(x*.33,.0,.22),(x*.24,.26,.22)],[.03,.022,.026],6,10),'pelo'); q.add(mv(sf((0,0,0),(.09,.035,.03),8,5),eu(0,0,x*.8),(x*.36,.30,.22)),'pelo')
    q.add(pi([(-.30,.28),(.30,.28),(0,.60)],.36,.01,'xy'),slot); agg(q,quadrante(.19),None,(0,-.06,.20)); q.add(sc((0,.36,.19),(.17,.17,.02),.01),'scuro',ol=False); agg(P,q,None,c,s)
def uccello(P,c,s=1.,R=None,slot='stoffa'):
    q=Q(); q.add(sf((0,0,0),(.13,.12,.18),14,9),slot); q.add(sf((0,.12,.14),(.10,.10,.10),12,8),slot); q.add(t([(0,.12,.22),(0,.10,.34),(0,.08,.38)],[.05,.026,.004],7),'oro'); q.add(t([(0,.05,.20),(0,.03,.30)],[.034,.004],7),'oro'); [q.add(sf((x*.062,.15,.20),.026,8,6),'gemma',ol=False) for x in (-1,1)]; [q.add(mv(sf((0,0,0),(.03,.09,.16),9,6),eu(.5,0,-x*.5),(x*.14,.05,-.06)),'oro') for x in (-1,1)]; [q.add(t([(0,.18,.10-.04*k),(0,.30,.04-.07*k)],[.022,.004],5),'stoffa3') for k in range(3)]; agg(P,q,R,c,s)
def cucu(v):
    P=N0(); pal=dict(cuoio=0x7a4a2a,cuoio2=0x4a2a1a,pelo=0x4a7a3a,stoffa=0x3a7aa8,stoffa3=0xc8382a,gemma=0xffd27a,scuro=0x241a18)
    if v==0:
        cucu_casa(P,(0,1.02,0),1.1); molla(P,(0,1.42,.20),(0,1.50,.62),.06,6,.014); uccello(P,(0,1.50,.70),1.1)
        for s in (-1,1): [arto(P,[(s*.24,.74,z),(s*.50,.86,z*1.8),(s*.60,.02,z*2.2)],[.045,.04,.012],'oro') for z in (-.12,.12)]; agg(P,catena((s*.12,.72,.10),(s*.12,.40,.10),6,.028,0)); A(P,t([(s*.12,.40,.10),(s*.12,.18,.10)],[.05,.035],8),'acciaio2')
    elif v==1:
        A(P,sc((0,.22,0),(.56,.36,.36),.03),'cuoio'); A(P,sc((0,.86,0),(.42,.98,.28),.02),'cuoio'); A(P,sc((0,.86,.135),(.28,.80,.03),.01),'scuro',False); A(P,sc((0,1.56,0),(.58,.50,.36),.03),'cuoio'); agg(P,quadrante(.21),None,(0,1.56,.18)); A(P,t([(-.32,1.80,.02),(-.14,1.90,.02),(0,2.04,.02),(.14,1.90,.02),(.32,1.80,.02)],[.045],8,20),'cuoio2'); A(P,sf((0,2.10,.02),.05,9,6),'oro'); A(P,t([(0,1.26,.17),(.06,.66,.18)],[.012],5),'oro'); A(P,to([(.095,-.015),(.10,0),(.004,.02)],18,asse='z',c=(.06,.62,.18)),'oro')
        for s in (-1,1): arto(P,[(s*.24,1.28,0),(s*.52,1.10,.14),(s*.50,.80,.40)],[.05,.045,.035],'cuoio2'); A(P,mv(lancetta(.40,.03,0).p[2][:2],eu(1.2,0,0),(s*.50,.80,.36)),'oro'); A(P,sc((s*.17,.06,.08),(.20,.12,.40),.04),'cuoio2'); A(P,sf((s*.10,1.62,.215),.026,7,5),'gemma',False)
        denti(P,(0,1.26,-.02),.20,5,.10,.024,1.4)
    else:
        agg(P,quadrante(.46),None,(0,.84,.06)); A(P,to([(.44,-.16),(.46,-.10),(.46,.10)],28,asse='z',c=(0,.84,0)),'stoffa3'); occhi(P,(0,.98,.14),.18,.06); A(P,t([(-.16,.62,.16),(0,.56,.17),(.16,.62,.16)],[.02],6,10),'scuro'); denti(P,(0,.60,-.08),.24,5,.07,.02,1.1)
        for s in (-1,1): A(P,to([(.004,.20),(.10,.17),(.17,.08),(.18,0),(.16,0)][::-1],18,c=(0,0,0)) if 0 else mv(to([(.18,0),(.18,.04),(.12,.14),(.004,.18)],18),eu(0,0,-s*.55),(s*.30,1.26,0)),'oro'); A(P,t([(s*.22,1.16,0),(s*.30,1.28,0)],[.03],7),'acciaio'); arto(P,[(s*.22,.46,0),(s*.32,.26,.04),(s*.34,.06,0)],[.055,.05,.05],'acciaio2'); A(P,sc((s*.34,.05,.08),(.18,.10,.34),.04),'stoffa3'); arto(P,[(s*.44,.80,0),(s*.72,.92,.10),(s*.80,1.18,.16)],[.045,.04,.04],'acciaio2'); A(P,sf((s*.80,1.22,.17),.085,10,7),'lana')
        A(P,t([(0,1.28,0),(0,1.46,0)],[.02],6),'acciaio'); A(P,sf((0,1.48,0),(.10,.05,.05),9,6),'acciaio'); chiave(P,(0,.84,-.14),1.2)
    return P,pal,None
def sentinella(v):
    P=N0(); G=posa(dx=(-.36,1.24,.28),sx=(.30,1.0,.34) if v!=1 else (.34,.96,.10),**MARC); pal=dict(stoffa=0xb52a2e,stoffa2=0x24304e,bianco=0xf0ece0,acciaio=0x9aa4b0,gemma=0xffd27a,oro=0xe0aa3a,cuoio=0x6a4226,pelle=0xe8b090)
    if v==0:
        robot(P,'stoffa','stoffa2','oro',testa=False); H(P,t([(0,1.55,0),(0,1.70,0)],[.05],9),'stoffa2'); H(P,sf((0,1.78,.02),(.115,.12,.11),14,9),'pelle'); [H(P,sf((s*.045,1.80,.118),(.016,.024,.010),7,5),'scuro',ol=False) for s in (-1,1)]; [H(P,sf((s*.07,1.745,.105),(.024,.018,.012),7,5),'stoffa',ol=False) for s in (-1,1)]; baffi(P,'scuro',.09,.04,.014); H(P,to([(.125,1.86),(.145,2.16),(.15,2.18),(.004,2.19)],20),'stoffa2'); H(P,sc((0,1.865,.12),(.19,.018,.11),.006),'scuro'); H(P,sf((0,2.22,.11),(.03,.08,.03),8,6),'stoffa'); H(P,sf((0,2.04,.145),(.035,.045,.012),8,6),'oro'); [striscia(P,'bianco',[(s*1.2,1.53),(s*.5,1.36),(-s*.5,1.10)],.016,.06) for s in (-1,1)]
        q=Q(); q.add(t([(0,-.50,0),(0,-.20,0),(0,.60,0)],[.038,.030,.016],8),'cuoio'); q.add(t([(0,-.1,.02),(0,.78,.02)],[.012],7),'acciaio'); q.add(lama([(0,.76),(0,1.16)],[.016,.002],[.016,.002],[.014,.003],8),'acciaio'); impugna(P,G,q,-1,eu(.5,0,-.35)); chiave(P,(0,1.30,-.17),1.5,None,'petto')
    elif v==1:
        robot(P,'acciaio','acciaio2','oro',r=1.15); H(P,to([(.13,1.84),(.22,1.85),(.22,1.865),(.135,1.88),(.10,1.98),(.004,2.02)],22,sz=1.2),'acciaio'); H(P,mv(pi([(-.18,0),(-.06,.11),(.10,.14),(.20,.02)],.018,.004,'yz'),None,(0,1.93,0)),'stoffa'); H(P,sc((0,1.775,.115),(.16,.035,.03),.008),'gemma',ol=False); veste(P,'stoffa',.72,1.04,.05,svaso=.35,k=6,onda=.06); chiave(P,(0,1.30,-.18),1.5,None,'petto')
        q=Q(); q.add(t([(0,-.85,0),(0,.95,0)],[.020],8),'cuoio'); q.add(mv(pi([(.02,.62),(.26,.54),(.32,.72),(.24,.90),(.02,.82)],.026,.008,'xy')),'acciaio'); q.add(mv(pi([(-.02,.68),(-.20,.64),(-.02,.78)],.022,.006,'xy')),'acciaio'); q.add(lama([(0,.92),(0,1.28)],[.028,.002],[.028,.002],[.02,.003],8),'acciaio'); q.add(tr((0,.60,0),.03,.012,'y',10,5),'oro'); impugna(P,G,q,-1,eu(.05,-.5,.06)); pal.update(stoffa=0x2a5a8a)
    else:
        robot(P,'stoffa','bianco','oro',testa=False,r=1.1); H(P,sc((0,1.80,0),(.28,.30,.26),.05),'pelle'); H(P,sc((0,1.66,.05),(.20,.10,.22),.02),'pelle'); H(P,sc((0,1.715,.135),(.18,.05,.02),.004),'bianco',ol=False); [H(P,sc((x,1.715,.146),(.006,.05,.006),0),'scuro',ol=False) for x in (-.06,-.02,.02,.06)]; baffi(P,'bianco',.10,.03,.022); barba(P,'bianco',.10,.07); [H(P,sf((s*.06,1.85,.13),(.026,.030,.012),8,6),'scuro',ol=False) for s in (-1,1)]; H(P,to([(.15,1.94),(.17,2.0),(.16,2.24),(.004,2.25)],20),'scuro'); H(P,tr((0,1.97,0),.162,.018,'y',22,6),'oro'); H(P,sf((0,2.12,.165),(.05,.06,.015),9,6),'oro'); veste(P,'stoffa',.80,1.03,.05,svaso=.25,k=5,orlo='oro')
        q=Q(); q.add(t([(0,-.10,0),(0,.02,0)],[.016],7),'cuoio'); q.add(t([(-.07,-.10,0),(-.08,-.02,0),(0,.04,0)],[.010],5,9),'oro'); q.add(lama([(0,.04),(.03,.40),(.11,.80)],[.02,.026,.002],[.02,.026,.002],[.016,.014,.003],16,'mono'),'acciaio'); impugna(P,G,q,-1,eu(.7,0,.1)); chiave(P,(0,1.30,-.17),1.6,None,'petto')
    return P,pal,G
# ---------------- ESPOSIZIONE
def manichino(v):
    P=N0(); pal=dict(lana=0xe8dcc4,cuoio=0x7a5236,stoffa=0x8a2a4a,acciaio=0xb8c0cc,gemma=0xff7aa8,bianco=0xf2eae2,oro=0xd9a544)
    if v==0:
        G=None; A(P,to([(.10,.72),(.17,.80),(.20,.96),(.145,1.10),(.19,1.30),(.205,1.42),(.12,1.54),(.06,1.58),(.055,1.64)],24,sz=.78),'lana'); A(P,to([(.06,0),(.065,.02),(.03,.07),(.004,.08)],12,c=(0,1.64,0)),'cuoio'); A(P,t([(0,.74,0),(0,.22,0)],[.030],9),'cuoio'); [A(P,t([(0,.26,0),(math.sin(a)*.24,.16,math.cos(a)*.24),(math.sin(a)*.36,.02,math.cos(a)*.36)],[.034,.030,.026],8,10),'cuoio') for a in (.5,2.6,-1.6)]; [A(P,t([(math.sin(a)*.21,1.40,math.cos(a)*.17),(math.sin(a)*.15,1.10,math.cos(a)*.12),(math.sin(a)*.205,.92,math.cos(a)*.165)],[.004],4,14),'scuro',False) for a in np.linspace(0,TAU,7)[:-1]]
        for s in (-1,1):
            arto(P,[(s*.20,1.42,0),(s*.48,1.30,.14),(s*.52,1.06,.48)],[.030,.028,.026],'acciaio2'); q=Q(); [(q.add(lama([(0,0),(0,.28),(0,.52)],[.020,.030,.002],[.020,.030,.002],[.014,.012,.003],12),'acciaio'),q.add(tr((0,-.12,0),.05,.012,'x',14,5),'oro')) for _ in (0,)]; agg(P,q,eu(1.1,0,-.22),(s*.52,1.06,.48)); agg(P,q,eu(1.5,0,.22),(s*.52,1.04,.48))
        A(P,mv(sc((0,0,0),(.05,.34,.012),.002),eu(0,0,.5),(.04,1.30,.17)),'gemma',False); [A(P,t([(x,1.46,.10),(x*1.3,1.52,.18)],[.004],4),'acciaio') for x in (-.08,-.05,-.02)]; pal.update(gemma=0xffd23a)
        return P,pal,None
    G=posa(dx=(-.44,1.36,.26),sx=(.46,.98,.18),busto=(0,0,.06),testa=(.1,.1,.22),**FERMO)
    if v==1:
        corpo(P,'criomante0',via=('gemma','pelo','capelli','bocca','bianco','iride'),cambia={'pelle':'bianco','oro':'oro'}); P.p=[p for p in P.p if not(p[4][:,14:].sum(1).mean()>.5) and not((p[4].argmax(1)==3).mean()>.5)]; H(P,sf((0,1.80,.0),(.095,.135,.110),18,12),'bianco'); H(P,t([(0,1.60,0),(0,1.72,0)],[.045],10),'bianco'); H(P,t([(.05,1.92,.07),(.02,1.83,.107),(.05,1.78,.10),(.01,1.70,.095)],[.0045],4,14),'scuro',ol=False); [H(P,mv(sc((0,0,0),(.045,.006,.006),0),eu(0,0,s*-.15),(s*.038,1.80,.107)),'scuro',ol=False) for s in (-1,1)]; H(P,sf((0,1.735,.098),(.020,.011,.010),7,5),'stoffa',ol=False)
        H(P,sf((0,1.93,-.03),(.12,.075,.12),14,9),'stoffa'); [H(P,t([(math.sin(a)*.10,1.95,math.cos(a)*.1-.03),(math.sin(a)*.22,2.10,math.cos(a)*.2-.05),(math.sin(a)*.30,2.02,math.cos(a)*.26-.06)],[.02,.045,.004],6,10,flat=.3),'stoffa3') for a in (-.9,-.4,.2)]; [su(P,b,U(sf((0,0,0),.05,10,7),'oro')) for b in (5,7)]; pal.update(stoffa=0x9a2a4e,stoffa2=0x3a1a2e,stoffa3=0xe0a0b8,cuoio=0xd9a544)
    else:
        for (b,L,r0,r1) in ((4,.34,.055,.045),(6,.34,.055,.045),(5,.30,.046,.034),(7,.30,.046,.034),(8,.46,.078,.055),(11,.46,.078,.055),(9,.41,.058,.038),(12,.41,.058,.038)): su(P,b,U(to([(r1*.6,-L+.02),(r1,-L+.06),(r0*1.1,-L*.45),(r0,-.05),(r0*.6,-.02)],14),'cuoio')); su(P,b,U(sf((0,0,0),r0*.95,11,7),'cuoio2'))
        P.add(to([(.10,1.16),(.17,1.22),(.21,1.40),(.15,1.54),(.06,1.58)],20,sz=.75),'cuoio',osso='petto'); P.add(sf((0,1.12,0),.105,12,8),'cuoio2',osso='busto'); P.add(to([(.10,.88),(.17,.93),(.155,1.03),(.09,1.08)],20,sz=.8),'cuoio',osso='bacino'); H(P,sf((0,1.80,.0),(.10,.145,.115),18,12),'cuoio'); H(P,sf((0,1.62,0),.05,10,7),'cuoio2'); [su(P,b,U(sc((0,-.375,.01),(.05,.13,.085),.02),'cuoio')) for b in (5,7)]; [su(P,b,U(sc((0,0,.05),(.09,.07,.24),.03),'cuoio')) for b in (10,13)]
        H(P,sc((0,1.80,.1),(.005,.26,.06),0),'cuoio2',ol=False); H(P,sc((0,1.82,.1),(.19,.005,.06),0),'cuoio2',ol=False); [P.add(t([(s*.18,1.5,-.02),(s*.30,2.1,-.08),(s*.22,2.7,-.1)],[.005],4,9),'lana',osso='petto') for s in (-1,1)]; sciarpa(P,'stoffa',1); pal.update(cuoio=0xc8935a,cuoio2=0x8a5a34,stoffa=0x2a6a7a)
    return P,pal,G
def corno(P,c,R,l,r,slot='oro',n=10):
    q=Q(); G_=np.array([[(math.sin(TAU*j/30)*(.03+(r-.03)*u**2.4)*(1+.05*math.cos(TAU*j/30*n)*u),math.cos(TAU*j/30)*(.03+(r-.03)*u**2.4)*(1+.05*math.cos(TAU*j/30*n)*u),l*u) for j in range(30)] for u in np.linspace(0,1,14)]+[[(math.sin(TAU*j/30)*(.015+(r-.05)*u**2.4),math.cos(TAU*j/30)*(.015+(r-.05)*u**2.4),l*u-.005) for j in range(30)] for u in np.linspace(1,0.15,10)]); W,F=griglia(G_,True); k=14*30; q.add((W,[f for f in F if min(f)<k]),slot); q.add((W,[f for f in F if min(f)>=k]),'stoffa',ol=False); q.add(tr((0,0,l),r,.018,'z',30,6),slot); agg(P,q,R,c)
def grammofono(v):
    P=N0(); pal=dict(cuoio=0x6a3a22,cuoio2=0x3a2016,oro=0xe0aa3a,stoffa=0x8a2032,scuro=0x1e1a20,gemma=0xffd27a); G=None
    if v==0:
        A(P,sc((0,.62,0),(.66,.34,.60),.03),'cuoio'); A(P,sc((0,.46,0),(.74,.06,.68),.015),'cuoio2'); A(P,to([(.27,0),(.275,.01),(.27,.025),(.05,.03)],26,c=(0,.80,.0)),'scuro'); A(P,to([(.08,0),(.004,.006)],14,c=(0,.83,.0)),'stoffa',False); A(P,t([(0,.80,-.30),(0,1.04,-.40),(0,1.26,-.28),(0,1.30,-.1)],[.035,.034,.034,.034],8,16),'acciaio'); corno(P,(0,1.28,-.14),eu(-.20),.66,.44); occhi(P,(0,.64,.31),.16,.05); A(P,t([(.34,.62,0),(.46,.62,0),(.46,.50,0),(.54,.50,0)],[.018],6,14),'acciaio')
        for s in (-1,1): [arto(P,[(s*.28,.46,z),(s*.44,.32,z*1.5),(s*.42,.03,z*1.6)],[.04,.036,.03],'oro') for z in (-.22,.22)]
    elif v==1:
        G=posa(dx=(-.46,1.52,.24),sx=(.46,1.24,.30),**PIEDI); corpo(P,'arciere1',via=('osso','stoffa3','bianco'),cambia={'stoffa':'lana','cuoio':'scuro','pelle':'lana'},parte='su'); P.p=[p for p in P.p if not((p[4].argmax(1)==3).mean()>.4)]; gambe(P,'scuro'); stivali(P,'cuoio2',.25); veste(P,'scuro',.46,1.06,.024,1.5,TAU-1.5,.20,k=10); veste(P,'scuro',1.02,1.50,.022,.42,TAU-.42,0,k=9); arti(P,'scuro','braccio',.074,.064,-.04,1.05); arti(P,'scuro','avamb',.064,.056,0,.8,orlo='lana'); colletto(P,'lana',.06,.08); H(P,t([(0,1.56,0),(0,1.72,-.04),(0,1.84,-.06),(0,1.88,.02)],[.04],9,14),'oro'); q=Q(); corno(q,(0,1.86,-.04),eu(-.15),.46,.33); agg(P,q,None,(0,0,0),1,'testa'); impugna(P,G,U(t([(0,-.05,0),(0,.42,0)],[.010,.004],6),'lana'),-1,eu(.5,0,.4)); 
    else:
        A(P,to([(.40,.10),(.44,.12),(.44,.40),(.47,.42),(.47,.48),(.1,.49)],28),'cuoio'); [A(P,sc((math.sin(a)*.44,.26,math.cos(a)*.44),(.05,.22,.05),.01),'oro') for a in np.linspace(0,TAU,9)[:-1]]; A(P,to([(.16,.48),(.18,.50),(.16,.54)],18),'oro'); molla(P,(0,.52,0),(0,.78,0),.07,4,.014); A(P,t([(0,.78,0),(.02,1.0,0),(0,1.20,0)],[.028,.05,.075],10,12),'lana'); A(P,to([(.10,1.06),(.44,1.10),(.46,1.12),(.40,1.15),(.09,1.17)],30),'stoffa3'); A(P,to([(.065,1.14),(.088,1.28),(.095,1.38),(.05,1.44),(.03,1.48)],16,sz=.8),'stoffa'); A(P,sf((0,1.57,0),(.075,.09,.080),14,9),'lana'); A(P,sf((0,1.62,-.02),(.085,.06,.085),12,8),'cuoio2'); A(P,sf((0,1.70,-.04),.04,9,6),'cuoio2'); [A(P,sf((s*.030,1.575,.072),(.016,.018,.01),7,5),'gemma',False) for s in (-1,1)]
        for s in (-1,1): A(P,t([(s*.08,1.40,0),(s*.24,1.52,.06),(s*.20,1.76,.04),(s*.03,1.90,.02)],[.026,.022,.018,.014],7,16),'lana')
        A(P,t([(0,1.10,.02),(.18,.94,.20),(.02,.82,.16)],[.04,.034,.02],7,12),'lana'); denti(P,(0,.40,0),.46,9,.10,.026,2.2); occhi(P,(0,.28,.43),.16,.05); pal.update(stoffa3=0xe8a8bc,stoffa=0xc85a7a,lana=0xf0e0d4)
    return P,pal,G
# ---------------- CIMINIERA
def scopa(P,G,lato,R,off=(0,0,0),l=1.):
    q=Q(); q.add(t([(0,-.7*l,0),(0,.62*l,0)],[.015],7),'cuoio'); rr=rnd(3)
    for k in range(26): a=TAU*k/26; e=.30+.10*(k%3-1); q.add(t([(0,.62*l,0),(math.sin(a)*.20,.62*l+e*.35+.02,math.cos(a)*.20),(math.sin(a)*.27,.62*l+e*.2-.04,math.cos(a)*.27)],[.010,.007,.003],4,7),'scuro',ol=k%2==0)
    q.add(sf((0,.64*l,0),.05,9,6),'oro'); impugna(P,G,q,lato,R,off)
def spazzacamino(v):
    P=N0(); pal=dict(stoffa=0x2e2a30,stoffa2=0x3a343a,scuro=0x18161a,pelle=0x5a4a48,gemma=0xff8a3a,cuoio=0x5a3c28,lana=0x8a7a70,stoffa3=0x8a2a22,oro=0x9a7a3a); K=dict(MARC)
    G=posa(dx=(-.38,1.30,.26),sx=(.30,1.0,.34),busto=(.22,0,0),testa=(-.16,.1,.1),**K)
    if v==0:
        corpo(P,'arciere1',via=('osso','stoffa3','bianco'),cambia={'cuoio':'stoffa2','iride':'gemma'},parte='su'); nudo_testa(P,('stoffa',)); gambe(P,'stoffa'); stivali(P,'scuro',.4); cilindro(P,'scuro','stoffa3',.22,.104,.16,1.885,-.16); sciarpa(P,'stoffa3',1); [H(P,sf((s*.043,1.767,.098),(.018,.014,.010),7,5),'gemma',ol=False) for s in (-1,1)]; veste(P,'stoffa2',.60,1.06,.024,1.3,TAU-1.3,.22,strappi=.15,k=8); scopa(P,G,-1,eu(.1,0,.12)); agg(P,U(tr((0,0,0),.13,.030,'x',20,7),'lana'),eu(0,0,.3),(.24,1.30,0),1,'petto')
    elif v==1:
        corpo(P,'assassino0',via=('gemma','iride','bianco'),cambia={'pelle':'scuro'}); [H(P,sf((s*.043,1.775,.105),(.024,.018,.012),7,5),'gemma',ol=False) for s in (-1,1)]; rr=rnd(2)
        for s in (-1,1): 
            for k,(a,b) in enumerate(((.62,.55),(.70,.05),(.55,-.45))): p0=V3(s*.08,1.36-.06*k,-.14); p1=p0+V3(s*a*.7,b*.6+.16,-.16); p2=p1+V3(s*.34,-.10+b*.4,.30); P.add(t([p0,p1,p2],[.020,.018,.014],7,14),'cuoio',osso='petto'); [P.add(t([p2,p2+V3(math.sin(q)*.13+s*.10,-.02+math.cos(q)*.13,.10)],[.008,.003],4),'scuro',osso='petto') for q in np.linspace(0,TAU,9)[:-1]]; P.add(sf(p2,.032,8,6),'oro',osso='petto')
    else:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa2'},testa='monaco0'); maschera_gas(P,'cuoio'); H(P,sf((0,1.86,-.02),(.125,.10,.130),14,9),'scuro'); veste(P,'stoffa',1.12,1.52,.030,svaso=0,k=8); cintura(P); guanti(P,'cuoio'); stivali(P,'scuro')
        for s in (-1,1):
            p=V3(s*.12,1.46,-.14)
            for k in range(6): a=.95-.36*k; d=V3(s*math.cos(a),math.sin(a),-.25); P.add(t([p,p+d*.45,p+d*(1.0-.07*k)],[.02,.055,.006],7,12,flat=.18,su=(0,0,1)),'scuro' if k%2 else 'acciaio2',osso='petto')
            P.add(t([p,p+V3(s*.35,.30,-.05),p+V3(s*.62,.62,-.14)],[.028,.022,.012],7,10),'oro',osso='petto')
        scopa(P,G,-1,eu(.9,0,.0),(0,0,0)); pal.update(cuoio=0x4a3424)
    return P,pal,G
def smog(v):
    P=N0(); pal=dict(lana=0x7a7078,pelo=0x4a4248,gemma=0xffb04a,acciaio2=0x34343c,cuoio=0x5a4030)
    if v==0:
        A(P,massa([((0,1.12,0),(.42,.34,.34)),((-.34,1.00,.04),.26),((.36,1.04,0),.28),((-.16,1.36,-.04),.26),((.20,1.38,0),.24),((0,.86,.06),(.34,.22,.28))],.035,2200,3,.04),'lana'); A(P,massa([((-.28,.62,-.02),.16),((.02,.56,.02),.18),((.26,.66,0),.14),((-.04,.32,0),.12),((.06,.14,.02),.08)],.03,900,2,.03),'pelo'); occhi(P,(0,1.20,.34),.15,.085); A(P,to([(.07,0),(.09,.03),(.09,.12),(.06,.14)],16,asse='z',c=(0,.96,.32)),'oro'); A(P,to([(.06,.13),(.004,.14)],12,asse='z',c=(0,.96,.32),tappi=False),'scuro',False); [A(P,massa([((s*.58,.94,.20),.14),((s*.68,.82,.36),.11),((s*.64,.74,.48),.075)],.03,500,2,.02),'pelo') for s in (-1,1)]
    elif v==1:
        A(P,to([(.24,0),(.30,.40),(.33,.42),(.33,.46),(.28,.46)],22),'acciaio2'); A(P,to([(.28,.42),(.004,.44)],16,tappi=False),'gemma',False); A(P,t([(0,.42,0),(.22,.70,-.06),(-.16,1.0,-.04),(.12,1.30,0),(0,1.56,.18),(0,1.60,.44)],[.22,.22,.21,.20,.19,.15],14,70,bugna=lambda u,a:1+.16*math.sin(a*3+u*28)+.08*math.sin(a*5-u*50)),'lana'); A(P,massa([((0,1.62,.42),(.20,.17,.24)),((0,1.58,.62),(.14,.10,.15))],.03,900,2,.02),'pelo'); occhi(P,(0,1.72,.54),.11,.05); denti(P,(0,1.56,.56),.16,7,.11,.026,2.2); [A(P,t([(s*.12,1.76,.34),(s*.24,1.96,.20),(s*.22,2.08,.04)],[.05,.035,.004],7,10),'pelo') for s in (-1,1)]
    else:
        A(P,t([(0,1.50,0),(0,1.10,-.02),(.06,.62,-.06),(-.06,.22,0)],[.28,.36,.26,.02],16,40,bugna=lambda u,a:1+.13*math.sin(a*5+u*14)),'pelo'); A(P,massa([((0,1.60,.02),(.24,.24,.24)),((0,1.80,-.06),(.18,.16,.20))],.03,1000,2,.02),'pelo'); A(P,sf((0,1.60,.14),(.16,.19,.12),12,8),'scuro',False); [A(P,sf((s*.07,1.64,.255),(.034,.028,.02),8,6),'gemma',False) for s in (-1,1)]
        for s in (-1,1): A(P,t([(s*.24,1.36,0),(s*.56,1.40,.16),(s*.66,1.16,.42)],[.13,.09,.06],10,20,bugna=lambda u,a:1+.12*math.sin(a*4+u*16)),'lana'); [A(P,t([(s*.66,1.16,.42),(s*(.66+(k-1.5)*.07),1.06,.54),(s*(.66+(k-1.5)*.08),.92,.56)],[.034,.026,.004],6,9),'lana') for k in range(4)]
        l=Q(); l.add(tr((0,0,0),.05,.010,'z',12,5),'oro'); l.add(to([(.03,-.05),(.10,-.10),(.10,-.12)],12),'oro'); l.add(to([(.08,-.12),(.085,-.32)],12),'gemma',ol=False); l.add(to([(.07,-.38),(.11,-.36),(.10,-.32)],12),'oro'); agg(P,l,None,(.66,.98,.54),1.2)
    return P,pal,None
MOSTRI=dict(crogiolo=crogiolo,tizzone=tizzone,locomostro=locomostro,facchino=facchino,talpa=talpa,minatore=minatore_s,cannoniere=cannoniere,mina=mina,dionea=dionea,calabrone=calabrone,bobinante=bobinante,anguilla=anguilla,cucu=cucu,sentinella=sentinella,manichino=manichino,grammofono=grammofono,spazzacamino=spazzacamino,smog=smog)
def fai(D,pre,L):
    import traceback
    for n in L or D:
        for v in range(3):
            try: P,pal,G=D[n](v); r=salva(f'{pre}_{n}{v}',P,pal,G); print(n,v,r)
            except Exception as e: print('ERR',n,v,repr(e)); traceback.print_exc(limit=-3)
if __name__=='__main__': fai(MOSTRI,'m',sys.argv[1:])
