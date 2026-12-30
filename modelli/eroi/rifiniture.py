"""Pezzi nuovi per le skin che c'erano già: elmi rifatti (paladino0, paladino1, cavaliere2) e costumi arricchiti.
Il corpo resta quello scolpito: monta_skin.py toglie i pezzi vecchi, attacca questi e scrive il modello."""
import math,random,numpy as np
import elmi; from elmi import *
from mathutils.kdtree import KDTree
T2={2:1}
class Corpo:
    """raggi e pesi sul corpo scolpito"""
    def __init__(s,P,T,B,W): 
        D=B[np.arange(len(P)),W.argmax(1)]; tr=~np.isin(D,(4,5,6,7,14,15,16)); T=[t for t in T if tr[t].all()]   # senza braccia e mantello, se no le cinture ci saltano sopra
        s.P=P; s.bvh=BVHTree.FromPolygons([Vector(p) for p in P],[tuple(int(i) for i in t) for t in T]); s.kd=KDTree(len(P)); [s.kd.insert(Vector(p),i) for i,p in enumerate(P)]; s.kd.balance(); s.B=B; s.W=W
    def pesi(s,V):
        O=np.zeros((len(V),17))
        for i,v in enumerate(V):
            for _,j,d in s.kd.find_n(Vector(v),4):
                k=1/(d+.004)**2
                for b,w in zip(s.B[j],s.W[j]): O[i,b]+=k*w
        return O/O.sum(1)[:,None]
    def tocca(s,o,d,su=0.):
        h=s.bvh.ray_cast(Vector(o),Vector(d)); return (None,None) if h[0] is None else (np.array(h[0])+np.array(h[1])*su,np.array(h[1]))
    def davanti(s,x,y,su=0.,verso=1): return s.tocca((x,y,.9*verso),(0,0,-verso),su)
    def intorno(s,a,y,su=0.,cz=0.,r=.9): d=V3(math.sin(a),0,math.cos(a)); return s.tocca(V3(0,y,cz)+d*r,-d,su)
def posa(E,C,p,n,fig,slot,osso=None,ol=False,su=(0,1,0),k=1.):
    """appoggia una forma piatta (che guarda +z) sulla superficie"""
    if p is None: return
    E.add(muovi(fig,base(n,su),p,k),slot,osso=osso or C.pesi,ol=ol)
def fermaglio(E,C,y=1.500,r=.034,x=0.,catena=True,gem='gemma'):
    p,n=C.davanti(x,y,.004); n=n*.5+V3(0,0,1)*.5; posa(E,C,p,n,muovi(tornio([(r,0),(r,.006),(r*.80,.014),(r*.62,.012)],20),euler(PI/2,0,0)),'oro',ol=True); posa(E,C,p+n*.010,n,gemma_((0,0,0),(r*.60,r*.60,.013),8),gem,ol=False)
    for i in range(8): a=TAU*i/8; posa(E,C,p+base(n)@V3(math.cos(a)*r*.90,math.sin(a)*r*.90,.008),n,sfera((0,0,0),r*.13,6,4),'oro')
    if catena:
        for s in(-1,1):
            L=[]
            for t in np.linspace(0,1,11): q,_=C.davanti(x+s*(r+.115*t),y+.004-.050*math.sin(PI*t)+.022*t,.007); L.append(q) if q is not None else None
            if len(L)>4: E.add(tubo(np.array(L),[.0042],5,k=len(L)*2),'oro',osso=C.pesi,ol=False); [posa(E,C,L[i],V3(0,.3,1),sfera((0,0,0),.0075,6,4),'oro') for i in range(2,len(L)-1,2)]
def fregio(E,C,ys,fig,slot,x=0.,k=1.,su=.003,verso=1):
    for y in ys: p,n=C.davanti(x,y,su,verso); posa(E,C,p,n,fig,slot,k=k)
def spallina(E,C,strati,slot,orlo_='oro',gem=None,largh=1.):
    """lamelle a petalo sopra la spalla, dall'alto verso il braccio"""
    SP=V3(.2,1.505,-.005); D=V3(math.sin(.6),-math.cos(.6),0); U=V3(math.cos(.6),math.sin(.6),0)
    for i in range(strati):
        t=-.010+i*.052; R=.100-.004*i; G=[]; n=17
        for v in np.linspace(0,1,6):
            riga=[]
            for u in np.linspace(-1,1,n):
                a=u*1.62*largh; punta=.030*(1-abs(u))**.8; q=SP+D*(t+v*(.062+punta)); rr=R*(1+.10*v)+.004*(strati-i)
                riga.append(q+U*math.cos(a)*rr+V3(0,0,1)*math.sin(a)*rr)
            G.append(riga)
        G=np.array(G); W,F=griglia(G); F=[f[::-1] for f in F] if np.cross(W[F[0][1]]-W[F[0][0]],W[F[0][2]]-W[F[0][0]])@(W[F[0][0]]-SP)<0 else F; F=np.array([t_ for a,b,c,d in F for t_ in((a,b,c),(a,c,d))])
        w=lambda V,i=i: np.array([[0]*2+[.55-.12*i]+[0]*3+[.45+.12*i]+[0]*10]*len(V),float); w2=lambda V,i=i: np.array([[0]*2+[.55-.12*i]+[0]+[.45+.12*i]+[0]*12]*len(V),float)
        W2,F2=lastra(W,F,.007); E.add(gia((W2,F2)),slot,osso=w); m=specchia((W2,F2)); E.add(gia((m[0],m[1])),slot,osso=w2)
        if orlo_: o=tubo(G[-1],[.0052],5,k=n); E.add(o,orlo_,osso=w,ol=False); E.add(specchia(o),orlo_,osso=w2,ol=False)
    if gem: q=SP+U*(R+.030)+D*.035; g=muovi(gemma_((0,0,0),(.020,.024,.012),7),base(U),q); E.add(g,gem,osso=w,ol=False); E.add(specchia(g),gem,osso=w2,ol=False); g=muovi(toro((0,0,0),.022,.005,'z',14,5),base(U),q); E.add(g,'oro',osso=w); E.add(specchia(g),'oro',osso=w2)
def giro_(E,C,y,r,slot,su=.004,da=-PI,a=PI,n=48,onda=None,cz=0.,ol=False):
    ch=a-da>TAU-.01; L=[]
    for t in np.linspace(da,a,n,endpoint=not ch): q,_=C.intorno(t,y+(onda(t) if onda else 0),su,cz); L.append(q) if q is not None else None
    if len(L)>5: E.add(tubo(np.array(L),[r],6,chiuso=ch,k=len(L)),slot,osso=C.pesi,ol=ol)
    return L
def ciondoli(E,C,y,ang,fig,slot,su=.012,k=1.):
    for a in ang:
        p,n=C.intorno(a,y,su); n is not None and posa(E,C,p,V3(n[0],0,n[2]),fig,slot,k=k,ol=True)
STELLA=piastra([(math.sin(PI*i/5)*(1 if i%2==0 else .42),math.cos(PI*i/5)*(1 if i%2==0 else .42)) for i in range(10)],.35,.05,'xy')
ROMBO=piastra([(0,1.3),(.62,0),(0,-1.3),(-.62,0)],.4,.08,'xy'); LUNA=piastra([(math.cos(a),math.sin(a)) for a in np.linspace(-2.2,2.2,14)]+[(.42+.78*math.cos(a),.78*math.sin(a)) for a in np.linspace(2.0,-2.0,12)],.35,.05,'xy')
FOGLIA=piastra([(0,1.4),(.48,.55),(.52,-.1),(.22,-.9),(0,-1.1),(-.22,-.9),(-.52,-.1),(-.48,.55)],.35,.06,'xy',bomb=.12); FIAMMA=piastra([(0,1.5),(.30,.75),(.62,.25),(.50,-.55),(0,-.95),(-.50,-.55),(-.60,.05),(-.22,.45)],.4,.06,'xy')
FIOCCO=[(muovi(scatola((0,0,0),(.20,2.0,.35),.05),euler(0,0,PI*i/3)),) for i in range(3)]
def in_uno(L):
    W=[];F=[];o=0
    for (w,f) in L: W.append(w); F+=[tuple(i+o for i in q) for q in f]; o+=len(w)
    return np.vstack(W),F
FIOCCO=in_uno([q[0] for q in FIOCCO]+[muovi(scatola((0,.72,0),(.62,.16,.33),.04),euler(0,0,PI*i/3)) for i in range(6)]); PUGNALE=in_uno([piastra([(-.12,.1),(.12,.1),(.10,1.0),(0,1.35),(-.10,1.0)],.10,.02,'xy'),scatola((0,.06,0),(.46,.09,.14),.03),scatola((0,-.22,0),(.11,.46,.11),.03)])
# ============================================================ elmi rifatti
def ala_(E,x,y,z,k=1.,n=6,ap=.0):
    """ala alzata sulla tempia: piume lunghe, più corte sotto"""
    for i in range(n):
        a=1.38-i*.24+ap; l=(.205-.018*i)*k; b=V3(x,y+.012*(n/2-i),z-.010*i); d=V3(.16,math.sin(a),-math.cos(a)); d/=np.linalg.norm(d); N=np.cross(d,(1,0,0)); N/=np.linalg.norm(N)
        P=[b,b+d*l*.45+N*.006,b+d*l*.80,b+d*l]; E.due(tubo(P,[.012*k,.022*k,.019*k,.003],7,k=8,flat=.34,su=(1,0,0)),'bianco' if i%2==0 else 'lana',osso=T3)
    for i in range(4): a=.9-i*.30; E.due(tubo([(x+.006,y-.004*i,z+.004),(x+.012,y+math.sin(a)*.05*k,z-math.cos(a)*.052*k)],[.012,.004],6,k=4,flat=.5,su=(1,0,0)),'bianco',osso=T3,ol=False)
def paladino0(C):
    E=elmo_B(False,False); W=None
    # sole sulla fronte, spina dorata sulla calotta, ali alte
    p=V3(0,1.882,.128); E.add(muovi(tornio([(.0,.010),(.020,.010),(.026,.002),(.026,-.006)],20),euler(PI/2,0,0),p),'oro',osso=T3); E.add(muovi(gemma_((0,0,0),(.013,.013,.010),8),None,p+V3(0,0,.012)),'gemma',osso=T3,ol=False)
    for i in range(12): a=TAU*i/12; l=.060 if i%3==0 else .042; E.add(muovi(piastra([(-.0085,.024),(.0085,.024),(0,l)],.009,.002,'xy'),euler(0,0,a),p+V3(0,0,-.003-.012*(1-math.cos(a))/2)),'oro',osso=T3)
    c=V3(0,1.850,-.012); S=[]
    for t in np.linspace(.70,2.95,20): d=V3(0,math.sin(t),math.cos(t)); S.append(c+V3(0,d[1]*.127,d[2]*.140))
    E.filo(S,[.004,.0095,.0110,.0095,.004],'oro',6,chiuso=False,su=(1,0,0),ol=True); ala_(E,.122,1.845,-.010,1.18,7); E.due(muovi(tornio([(.0,-.004),(.022,-.004),(.022,.006),(.012,.013),(.0,.015)],14,asse='x'),None,(.121,1.838,.0)),'oro',osso=T3)
    spallina(E,C,2,'acciaio','oro','gemma'); fermaglio(E,C,1.525,.030,catena=False); return E
def paladino1(C):
    E=elmo_B(False,False); p=V3(0,1.885,.130)
    for i in range(9):   # corona di raggi bassa davanti
        a=-1.0+i*.25; l=.090-.030*abs(a); b=V3(math.sin(a)*.121,1.872,math.cos(a)*.128-.012); n=V3(math.sin(a),0,math.cos(a)); E.add(muovi(piastra([(-.011,0),(.011,0),(.006,l*.6),(0,l),(-.006,l*.6)],.008,.002,'xy'),base(n),b+n*.006),'bianco' if i%2 else 'oro',osso=T3)
    E.add(muovi(gemma_((0,0,0),(.017,.021,.012),8),None,(0,1.862,.139)),'gemma',osso=T3,ol=False)
    spallina(E,C,2,'acciaio','bianco','gemma'); return E
def cavaliere2(C):
    E=elmo_A(False,True)
    # spine sulla cresta e catene ai lati
    for i,t in enumerate(np.linspace(.75,2.55,6)): d=V3(0,math.sin(t),math.cos(t)); b=V3(0,1.848,-.012)+V3(0,d[1]*.137,d[2]*.136); E.add(muovi(tornio([(.013,0),(.010,.018),(.001,.052-.004*abs(i-2.5))],6),base(d)@euler(PI/2,0,0),b),'acciaio2',osso=T3)
    spallina(E,C,3,'acciaio','oro',None); return E
# ============================================================ costumi arricchiti
def assassino0(C):
    E=Elmo('x'); spallina(E,C,3,'cuoio','oro',None); fermaglio(E,C,1.470,.026)
    for s in(-1,1):   # pugnali sulla cintura, dietro ai fianchi
        for a in(.62,.86): p,n=C.intorno(s*a,1.005,.014); posa(E,C,p,V3(n[0],0,n[2]),muovi(PUGNALE,euler(0,0,PI+s*.18)),'acciaio',k=.105,ol=True)
    giro_(E,C,1.075,.0060,'oro',.006); fregio(E,C,(1.36,1.29,1.22),ROMBO,'stoffa3' if 0 else 'oro',k=.016); [giro_(E,C,y,.0050,'cuoio2',.004,.0,0) for y in()]; return E
def astromante0(C):
    E=Elmo('x'); spallina(E,C,2,'stoffa2','oro','gemma'); fermaglio(E,C,1.495,.034); fregio(E,C,(1.30,1.16,.86,.70,.54,.38),STELLA,'oro',k=.021); 
    for s in(-1,1): fregio(E,C,(.78,.60,.42),STELLA,'bianco',x=s*.115,k=.013); fregio(E,C,(.69,.50),LUNA,'oro',x=s*.155,k=.017)
    giro_(E,C,1.075,.0060,'oro',.006); ciondoli(E,C,.955,(.55,-.55),LUNA,'oro',.016,.030); return E
def astromante1(C):
    E=Elmo('x'); fermaglio(E,C,1.470,.030); fregio(E,C,(.86,.70,.54,.38),LUNA,'oro',k=.021)
    for s in(-1,1): fregio(E,C,(.80,.62,.44),STELLA,'oro',x=s*.115,k=.016)
    spallina(E,C,2,'stoffa','oro','gemma'); return E
def negromante0(C):
    E=Elmo('x'); fermaglio(E,C,1.470,.030,catena=True)
    for i in range(7):   # vertebre lungo la veste
        p,n=C.davanti(0,1.33-i*.042 if i<4 else 1.33-i*.042,.006); posa(E,C,p,n,scatola((0,0,0),(.052,.022,.020),.006),'osso',ol=True); [posa(E,C,p+V3(s*.030,-.004,0),n,sfera((0,0,0),(.014,.007,.009),6,4),'osso') for s in(-1,1)]
    for a in(.60,-.60,.95,-.95):   # teschietti alla cintura
        p,n=C.intorno(a,.965,.022)
        if p is None: continue
        R=base(V3(n[0],0,n[2])); E.add(muovi(sfera((0,0,0),(.026,.028,.026),10,7),R,p),'osso',osso=C.pesi); E.add(muovi(scatola((0,-.026,.008),(.026,.018,.024),.005),R,p),'osso',osso=C.pesi); [E.add(muovi(sfera((s*.010,.002,.023),(.0075,.0085,.005),6,4),R,p),'gemma',osso=C.pesi,ol=False) for s in(-1,1)]
    giro_(E,C,1.075,.0060,'osso',.006); fregio(E,C,(.80,.64,.48,.32),ROMBO,'gemma',k=.013); return E
def arciere0(C):
    E=Elmo('x'); spallina(E,C,3,'cuoio2','oro',None); fermaglio(E,C,1.475,.026,catena=False)
    for s in(-1,1): fregio(E,C,(1.40,1.33),FOGLIA,'oro',x=s*.060,k=.017)
    ciondoli(E,C,.960,(.72,1.02,-.72),FOGLIA,'stoffa',.016,.032); giro_(E,C,1.075,.0058,'oro',.006); return E
def criomante2(C):
    E=Elmo('x'); fermaglio(E,C,1.475,.030); fregio(E,C,(1.26,.84,.62,.40),FIOCCO,'bianco',k=.024); [fregio(E,C,(.72,.50),FIOCCO,'bianco',x=s*.120,k=.015) for s in(-1,1)]
    for i in range(9): a=-1.2+i*.30; p,n=C.intorno(a,1.045,.004); posa(E,C,p,V3(n[0],0,n[2]),muovi(tornio([(.011,0),(.009,-.03),(.001,-.055-.02*(i%2))],6),None),'bianco',ol=True)
    return E
def mago0(C):
    E=Elmo('x'); fermaglio(E,C,1.310,.026,catena=False); fregio(E,C,(1.20,.84,.68,.52,.36),FIAMMA,'oro',k=.021); [fregio(E,C,(.76,.56,.36),FIAMMA,'stoffa3' if 0 else 'oro',x=s*.125,k=.014) for s in(-1,1)]; spallina(E,C,2,'stoffa2','oro','gemma')
    p,n=C.intorno(-.75,.985,.020); R=base(V3(n[0],0,n[2])); E.add(muovi(tornio([(.0,-.045),(.022,-.040),(.026,-.012),(.012,.010),(.012,.024)],12),R,p),'gemma',osso=C.pesi); E.add(muovi(tornio([(.0135,.018),(.0135,.032),(.0,.034)],10),R,p),'cuoio2',osso=C.pesi); return E
def druido0(C):
    E=Elmo('x'); fregio(E,C,(1.12,.88,.74,.60,.46),FOGLIA,'oro',k=.020)
    for s in(-1,1): fregio(E,C,(.80,.66,.52),FOGLIA,'stoffa3',x=s*.070,k=.017)
    for a,sl in((.62,'osso'),(-.62,'osso'),(.90,'stoffa3'),(-.90,'stoffa3')): p,n=C.intorno(a,.965,.016); posa(E,C,p,V3(n[0],0,n[2]),muovi(FOGLIA,euler(0,0,PI)),sl,k=.030,ol=True)
    # collana di zanne e ghiande sopra il mantello
    L=giro_(E,C,1.395,.0055,'cuoio2',.010,-.85,.85,22,lambda t:-.055*math.cos(t*1.8))
    for i in range(2,len(L)-2,3): E.add(muovi(tornio([(.009,0),(.007,-.018),(.001,-.042)],7),None,L[i]),'osso',osso=C.pesi)
    return E
TOGLI={'paladino0':lambda s,lo,hi,b:b and lo[1]<2.0,'paladino1':lambda s,lo,hi,b:b and hi[2]>-.05 and lo[1]>1.60 or b and hi[1]<1.63,'cavaliere2':lambda s,lo,hi,b:b and not(s==8 and hi[1]>2.0)}
