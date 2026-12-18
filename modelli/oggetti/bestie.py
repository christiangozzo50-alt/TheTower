"""Teste di creature e ornamenti, tutti in misura 1 circa: guardano avanti (+z), in alto (+y). Ogni funzione dà un Pezzo."""
from lib import *
_C={}
def memo(f):
    def g(*a,**k):
        K=(f.__name__,a,tuple(sorted(k.items())))
        if K not in _C: _C[K]=f(*a,**k)
        return _C[K]
    return g
E=lambda c,r: sfera(c,r,16,10)
def coppia(L):
    return L+[specchia(p) for p in L]
def dente(P,c,d,l=.09,r=.022,slot='osso'):
    d=np.array(d,float); d/=np.linalg.norm(d); c=np.array(c,float); P.add(tubo([c,c+d*l*.5,c+d*l],[r,r*.7,.002],6,3,tappi=False),slot,ol=False)
def corno(P,pts,r,slot='osso',n=9,k=14,anelli=0,due=True,ol=True):
    f=(lambda t,a:1+.10*max(0,math.sin(t*anelli*TAU))*(1-t)) if anelli else None
    p=tubo(pts,[r,r*.93,r*.74,r*.45,.004],n,k,bugna=f,tappi=True)
    P.due(p,slot,ol=ol) if due else P.add(p,slot,ol=ol)
def occhio(P,c,r=(.05,.028,.03),slot='gemma',rz=.35):
    P.due(muovi(sfera((0,0,0),r,10,6),euler(0,.5,rz),c),slot,ol=False)

@memo
def drago(tri=900,fauci=.28,corna=True):
    """testa di drago a fauci aperte"""
    P=Pezzo('drago'); a=fauci
    cr_=coppia([E((.15,.10,-.10),(.17,.17,.22)),E((.13,.16,.14),(.10,.07,.15)),E((.20,-.04,-.12),(.12,.14,.16)),E((.085,.07,.60),(.075,.065,.10)),E((.07,.115,.63),(.045,.04,.05))])+[E((0,.10,-.05),(.24,.20,.30)),E((0,.08,.30),(.15,.11,.30)),E((0,.06,.52),(.13,.085,.17)),E((0,.17,.20),(.06,.06,.30)),E((0,.0,-.30),(.20,.20,.20))]
    P.add(scolpisci(cr_,.03,tri,4),'acciaio')
    R=euler(a); j=[E((0,-.02,.28),(.12,.05,.30)),E((0,-.01,.50),(.095,.045,.10)),E((.12,.0,.02),(.06,.07,.16)),E((-.12,.0,.02),(.06,.07,.16))]
    P.add(muovi(scolpisci(j,.03,tri//3,3),R,(0,-.07,-.02)),'acciaio2')
    occhio(P,(.175,.155,.16),(.055,.028,.04),rz=.35)
    for x,z,l in ((.10,.62,.13),(.12,.48,.07),(.125,.38,.06),(.13,.28,.05)): 
        for s in (-1,1): dente(P,(s*x,.02,z),(0,-1,.05),l,.022)
    for x,z,l in ((.075,.56,.10),(.095,.42,.06),(.10,.30,.05)):
        for s in (-1,1): q=R@V3(s*x,.02,z)+V3(0,-.07,-.02); dente(P,q,(0,1,.05),l,.018)
    if corna:
        corno(P,[(.13,.22,-.08),(.22,.36,-.30),(.26,.42,-.60),(.20,.60,-.88)],.065,anelli=6)
        corno(P,[(.24,.02,-.16),(.36,.05,-.34),(.42,.12,-.55)],.045,k=9)
        for i,(y,z) in enumerate(((.27,.16),(.31,.0),(.32,-.17))): P.add(tubo([(0,y-.05,z),(0,y+.04,z-.05),(0,y+.10,z-.15)],[.04,.028,.003],7,5),'oro')
    return P
@memo
def lupo(tri=900,fauci=False):
    P=Pezzo('lupo')
    L=coppia([E((.14,.02,.0),(.16,.17,.20)),E((.11,.12,.14),(.085,.05,.11)),E((.07,-.06,.44),(.06,.06,.10)),E((.20,-.08,-.10),(.11,.17,.14))])+[E((0,.05,-.04),(.23,.22,.26)),E((0,.0,.28),(.10,.09,.26)),E((0,.08,.15),(.07,.08,.22)),E((0,.0,.50),(.055,.05,.06))]
    P.add(scolpisci(L,.028,tri,3),'acciaio'); P.add(sfera((0,.03,.56),(.05,.036,.035),10,6),'scuro',ol=False); occhio(P,(.125,.085,.205),(.05,.024,.03),rz=.35)
    for s in (-1,1):
        e=tubo([(0,0,0),(0,.13,-.01),(0,.30,-.05)],[.105,.085,.004],8,7,flat=.45,su=(0,0,1)); Re=euler(-.12,0,-s*.30); P.add(muovi(e,Re,(s*.145,.16,-.06)),'acciaio')
        e=tubo([(0,.02,.035),(0,.12,.03),(0,.23,-.01)],[.062,.05,.003],7,6,flat=.3,su=(0,0,1)); P.add(muovi(e,Re,(s*.145,.16,-.05)),'stoffa',ol=False)
        for z,l in ((.46,.10),(.36,.05),(.28,.045)): dente(P,(s*(.075 if z>.4 else .085),-.085,z),(0,-1,.04),l,.02)
    return P
def ciuffo(P,c,d,l,r,slot,n=6,k=5,su=(0,1,0),piega=.25,ol=True):
    d=np.array(d,float); d/=np.linalg.norm(d); c=np.array(c,float); g=np.array(su,float); P.add(tubo([c-d*l*.12,c+d*l*.45+g*l*piega*.15,c+d*l+g*l*piega*-.35],[r,r*.95,.003],n,k,flat=.5,su=su),slot,ol=ol)
@memo
def leone(tri=950,criniera=True):
    P=Pezzo('leone')
    L=coppia([E((.10,-.05,.26),(.095,.075,.12)),E((.13,.10,.12),(.10,.06,.12)),E((.17,-.06,.02),(.10,.15,.15))])+[E((0,.05,-.04),(.24,.25,.24)),E((0,.06,.20),(.085,.12,.18)),E((0,-.16,.18),(.09,.07,.12)),E((0,.02,.32),(.07,.06,.06))]
    P.add(scolpisci(L,.028,tri,3),'oro'); P.add(gemma_((0,.035,.385),(.055,.036,.03)),'scuro',ol=False); occhio(P,(.11,.095,.232),(.042,.022,.03),rz=.25)
    for s in (-1,1): P.add(sfera((s*.21,.26,-.03),(.075,.08,.045),10,7),'oro'); dente(P,(s*.065,-.11,.33),(0,-1,.05),.09,.018)
    if criniera:
        for q,(n,r0,z,l,w) in enumerate(((17,.23,.02,.24,.075),(15,.21,-.12,.34,.085))):
            for i in range(n):
                a=TAU*(i+.5*q)/n; d=V3(math.sin(a),math.cos(a),-.30-.25*q); ciuffo(P,(math.sin(a)*r0,math.cos(a)*r0+.02,z),d,l*(1+.12*math.sin(i*2.3)),w,'acciaio2' if q else 'stoffa',su=np.cross(d,(0,0,1)))
    return P
@memo
def rapace(tri=750,becco='oro',cresta=True,corpo='acciaio'):
    """corvo, aquila, grifone"""
    P=Pezzo('rapace')
    L=coppia([E((.12,.10,.10),(.08,.04,.14))])+[E((0,.03,-.06),(.19,.20,.24)),E((0,.0,.10),(.12,.13,.14))]
    P.add(scolpisci(L,.028,tri,3),corpo)
    P.add(tubo([(0,.04,.14),(0,.06,.30),(0,.01,.46),(0,-.13,.53)],[.105,.095,.065,.004],10,10,flat=.72),becco); P.add(tubo([(0,-.06,.14),(0,-.075,.28),(0,-.09,.38)],[.065,.05,.004],8,6,flat=.9),becco)
    occhio(P,(.135,.075,.155),(.038,.026,.03),rz=.15)
    if cresta:
        for s in (-1,0,1):
            for i in range(3): P.add(tubo([(s*.09,.14-i*.02,-.05-i*.07),(s*.13,.25-i*.03,-.24-i*.08),(s*.15,.27-i*.07,-.46-i*.07)],[.05,.045,.004],6,6,flat=.4,su=(1,0,0) if s==0 else (s*.6,-.8,0)),corpo if i else 'acciaio2')
    return P
@memo
def taurus(tri=900):
    P=Pezzo("taurus")
    L=coppia([E((.12,.10,.10),(.12,.07,.12)),E((.07,-.16,.36),(.085,.075,.09)),E((.16,-.02,-.02),(.11,.17,.16))])+[E((0,.06,-.04),(.23,.23,.22)),E((0,-.03,.18),(.13,.15,.20)),E((0,-.13,.32),(.12,.10,.10)),E((0,.18,.08),(.12,.08,.10))]
    P.add(scolpisci(L,.028,tri,3),'acciaio'); occhio(P,(.155,.06,.185),(.04,.024,.03),rz=.35); P.add(muovi(toro_anello(),None,(0,-.245,.42)),'oro',ol=False)
    for s in (-1,1): P.add(tubo([(s*.20,.06,-.05),(s*.34,.03,-.07),(s*.42,-.04,-.06)],[.05,.06,.004],7,6,flat=.45,su=(0,0,1)),'acciaio2')
    corno(P,[(.15,.18,-.02),(.38,.22,.0),(.54,.36,.08),(.50,.60,.20)],.085,n=10,k=16,anelli=5); P.due(tubo([(.16,.18,-.02),(.215,.20,-.015)],[.10,.10],12,3),'oro')
    return P
def toro_anello(): return toro_((0,0,0),.075,.016)
toro_=lambda c,R,r: toro(c,R,r,"z",16,6)
@memo
def teschio(tri=900,mand=True):
    P=Pezzo('teschio')
    L=coppia([E((.13,-.04,.13),(.07,.05,.10)),E((.11,.07,.17),(.10,.03,.06))])+[E((0,.12,-.04),(.22,.21,.25)),E((0,-.08,.12),(.11,.12,.12)),E((0,-.03,.17),(.035,.07,.06))]
    P.add(scolpisci(L,.026,tri,2),'osso')
    for s in (-1,1): P.add(sfera((s*.085,.01,.185),(.062,.055,.05),12,7),'scuro',ol=False); P.add(sfera((s*.083,.005,.225),(.026,.026,.018),8,5),'gemma',ol=False)
    P.add(piastra([(0,.04),(-.03,-.03),(.03,-.03)],.04,0,'xy'),'scuro',ol=False); w,f,*_=P.p[-1]; P.p[-1]=(w+V3(0,-.075,.225),f,*P.p[-1][2:])
    for i in range(6): x=(i-2.5)*.032; P.add(scatola((x,-.165,.205-abs(x)*.35),(.027,.05,.03),.006,1),'osso',ol=False)
    if mand:
        P.add(scolpisci([E((0,-.25,.11),(.10,.045,.10)),E((.10,-.20,.03),(.04,.07,.10)),E((-.10,-.20,.03),(.04,.07,.10))],.026,tri//3,2),'osso')
        for i in range(6): x=(i-2.5)*.030; P.add(scatola((x,-.212,.195-abs(x)*.35),(.025,.04,.025),.005,1),'osso',ol=False)
    return P
# ---------------------------------------------------------------- ornamenti
@memo
def ala(n=6,l=1.,apre=1.25,slot='acciaio',slot2='oro',strati=2):
    """ala nel piano yz: parte dall'origine, sale verso +y e si apre all'indietro (-z); la faccia guarda +x"""
    P=Pezzo('ala')
    for q in range(strati):
        m=n-q*2; L=l*(1-.38*q)
        for i in range(max(2,m)):
            t=i/max(1,m-1); a=.12+apre*t; le=L*(1-.50*t); d=V3(0,math.cos(a),-math.sin(a)); w=.085*l*(1.05-.25*t)
            A=[(0,0),(.35*le,.02),(.72*le,.015),(le,-.03*l)]; p=lama([(0,0),(0,-le*.5),(-.05*l,-le)],[w*.45,w*.9,w,w*.7,0],[w*.45,w*.75,w*.8,w*.5,0],[.03*l,.045*l,.035*l,.012*l],9,'rombo')
            W,F=p; W=W.copy(); W=np.c_[W[:,0],-W[:,1],W[:,2]]; F=[f[::-1] for f in F]; c,s=math.cos(a),math.sin(a); W=np.c_[W[:,0]+.028*l*(q+.35*(i%2)),W[:,1]*c+W[:,2]*s,-W[:,1]*s+W[:,2]*c]; W[:,1]+=.05*l*(1-t)-.02*l; W[:,2]-=.10*l*t; P.add((W,F),slot if q<strati-1 or strati==1 else slot2)
    P.add(sfera((.03*l,.02*l,-.05*l),(.06*l,.085*l,.11*l),12,8),slot2); return P
@memo
def palco(slot='osso'):
    """corna di cervo (metà destra): si allarga verso +x e sale"""
    P=Pezzo('palco'); t=lambda p,r,k=8:P.add(tubo(p,r,7,k),slot)
    t([(0,0,0),(.16,.18,-.06),(.30,.45,-.08),(.28,.78,.02),(.16,1.0,.10)],[.055,.05,.042,.032,.005],14); t([(.11,.12,-.04),(.16,.22,.12),(.13,.36,.24)],[.036,.028,.004]); t([(.27,.38,-.08),(.46,.50,-.02),(.58,.70,.06)],[.034,.028,.004]); t([(.30,.62,-.04),(.44,.78,-.06),(.50,.96,-.02)],[.030,.022,.004]); t([(.29,.50,-.08),(.24,.66,-.20),(.20,.78,-.30)],[.028,.02,.004]); t([(-.005,-.03,0),(.02,.03,-.01)],[.075,.07],3); return P
@memo
def cristalli(n=7,seme=1,slot='gemma',slot2='acciaio',ap=.9):
    """grappolo di cristalli che cresce verso +y"""
    P=Pezzo('cristalli'); R=random.Random(seme)
    for i in range(n):
        a=TAU*i/n+R.random()*.6; q=0 if i==0 else .25+R.random()*.35; l=1. if i==0 else .45+R.random()*.35; d=V3(math.sin(a)*q*ap,1,math.cos(a)*q*ap); d/=np.linalg.norm(d); c=V3(math.sin(a)*q*.4,-.05,math.cos(a)*q*.4); r=.13*(1-.35*(i>0))
        P.add(tubo([c,c+d*l*.15,c+d*l*.72,c+d*l],[r*.75,r,r*.85,.004],6,4) if 0 else prisma(c,d,l,r),slot if i%3==0 else slot2)
    return P
def prisma(c,d,l,r,n=6):
    B=base(d,(1,0,.2)); G=[]
    for q,h in ((.7,0),(1,.12),(.9,.72),(.02,1)): G.append([c+B@V3(math.cos(TAU*j/n)*r*q,math.sin(TAU*j/n)*r*q,l*h) for j in range(n)])
    W,F=griglia(np.array(G),True); F.append(tuple(range(n-1,-1,-1))); return W,F
@memo
def fiamma(n=5,seme=2,slot='gemma',slot2='oro',l=1.):
    """lingue di fuoco nel piano yz: salgono e vanno indietro"""
    P=Pezzo('fiamma'); R=random.Random(seme)
    for i in range(n):
        t=i/max(1,n-1); h=l*(1-.45*t)*(.9+.2*R.random()); z=-.16*l*i; b=.11*l
        P.add(tubo([(0,-.05*l,z),(0,h*.35,z+.04*l),(0,h*.7,z-.10*l),(0,h,z-.02*l)],[b*.8,b,b*.55,.004],7,9,flat=.5,su=(1,0,0)),slot if i%2 else slot2)
    return P
def stella(c,R,r,n=5,sp=.03,slot=None,piano='xy',rot=0):
    pts=[((R if i%2==0 else r)*math.sin(PI*i/n+rot),(R if i%2==0 else r)*math.cos(PI*i/n+rot)) for i in range(2*n)]
    # piramide sfaccettata
    z=sp; W=[(x,y,0) for x,y in pts]+[(0,0,z),(0,0,-z*.4)]; F=[(i,(i+1)%(2*n),2*n) for i in range(2*n)]+[((i+1)%(2*n),i,2*n+1) for i in range(2*n)]; F=[f[::-1] for f in F]; W=np.array(W,float)
    if piano=='yz': W=np.c_[W[:,2],W[:,1],W[:,0]]; F=[f[::-1] for f in F]
    return W+np.array(c),F
@memo
def sole(n=12,slot='oro',slot2='gemma',r=.30,R=1.):
    """disco raggiato nel piano xy"""
    P=Pezzo('sole')
    for i in range(n):
        a=TAU*i/n; l=R*(1 if i%2==0 else .72); d=V3(math.sin(a),math.cos(a),0); p=lama([(0,-r*.8),(0,-(r+l)*.55),(0,-l)],[.07,.06,0],[.07,.06,0],[.05,.045,.01],5,'rombo'); W,F=p; W=np.c_[W[:,2],-W[:,1],W[:,0]]; F=F if 1 else F; W=W@euler(0,0,-a).T; P.add((W,[f for f in F]),slot)
    P.add(tornio([(r*1.12,-.04),(r*1.12,.02),(r,.05),(r*.9,.02),(0,.015)],28,asse='z'),slot); P.add(sfera((0,0,.015),(r*.72,r*.72,.07),18,8),slot2,ol=False); return P
def luna(R=.5,r=.42,off=.2,sp=.05,n=18):
    """falce di luna nel piano xy, aperta verso +x"""
    a0=math.acos(max(-1,min(1,(R*R-r*r+off*off)/(2*R*off)))) if off else 1; pts=[]
    for i in range(n+1): a=lerp(a0,TAU-a0,i/n); pts.append((R*math.cos(a),R*math.sin(a)))
    p0=pts[-1]; b0=math.atan2(p0[1],p0[0]-off); b1=-b0
    for i in range(1,n): a=lerp(b0%TAU,(b1)%TAU,i/n); pts.append((off+r*math.cos(a),r*math.sin(a)))
    return piastra(pts,sp,sp*.35,'xy')
def ingranaggio(R=.5,n=12,sp=.08,foro=.55):
    pts=[]
    for i in range(n):
        for da,q in ((-.28,.84),(-.18,1),(.18,1),(.28,.84)): a=TAU*(i+da)/n; pts.append((R*q*math.sin(a),R*q*math.cos(a)))
    return piastra(pts,sp,sp*.2,'xy',buchi=([(R*foro*math.sin(-TAU*i/20),R*foro*math.cos(-TAU*i/20)) for i in range(20)],))
@memo
def tentacoli(n=4,seme=3,slot='stoffa',slot2='gemma'):
    P=Pezzo('tentacoli'); R=random.Random(seme)
    for i in range(n):
        a=lerp(-.7,.7,i/max(1,n-1)); s=1 if i%2 else -1; pts=[(0,-.05,0),(math.sin(a)*.25,.28,-.04),(math.sin(a)*.5,.55,-.16*s),(math.sin(a)*.55+.12*s,.80,-.02),(math.sin(a)*.5+.02*s,.88,.12)]
        P.add(tubo(pts,[.085,.075,.055,.035,.006],8,16),slot); C=cr(pts,9)
        for k in range(1,7): P.add(sfera(C[k]+V3(0,0,.075*(1-k/9)),.022*(1.2-k*.1),6,4),slot2,ol=False)
    return P
