"""Arredi di fucina, officina, sala dei trofei e santuari. Misure del gioco (un eroe è alto 1,9), si appoggiano a y=0, guardano avanti (+z).
Materiali: cuoio legno scuro, cuoio2 legno chiaro, pelo pietra, capelli pietra scura, lana panna, osso carta, stoffa rosso, stoffa2 verde,
stoffa3 senape, iride blu, bocca rosa, gemma ciò che brilla. I colori veri li dà la tavolozza in fondo (o il gioco, caso per caso)."""
from lib import *
R_=random.Random(5)
def B(c,d,b=.02): return scatola(c,d,b,2)
def asse(P,c,d,slot='cuoio2',sm=.018,s=None,R=None,am=.010):
    """asse di legno: bordi consumati, mai perfettamente dritta"""
    s=R_.randint(0,999) if s is None else s; p=rumore(scatola((0,0,0),d,min(sm,min(d)*.4),2),am,3.1,s)
    P.add(muovi(p,R,c),slot)
def assi_x(P,x0,x1,y,z,h,sp,n,slot='cuoio2',vert=True):
    """parete di assi verticali tra x0 e x1"""
    w=(x1-x0)/n
    for i in range(n): asse(P,(x0+w*(i+.5),y,z),(w*.965,h,sp),slot)
def pietra(P,c,d,slot='pelo',am=.03,sm=.05,R=None,s=None):
    s=R_.randint(0,999) if s is None else s; P.add(muovi(rumore(scatola((0,0,0),d,min(sm,min(d)*.35),2),am,2.6,s),R,c),slot)
def muro(P,x0,x1,y0,y1,z,sp,h=.26,l=.5,slot='pelo',buco=None,slot2='capelli'):
    """muro di conci sfalsati; buco(x,y) dice dove non metterli"""
    P.add(B(((x0+x1)/2,(y0+y1)/2,z-sp*.18),(x1-x0-.06,y1-y0-.06,sp*.62),.01),slot2) if buco is None else None
    n=max(1,round((y1-y0)/h)); hh=(y1-y0)/n
    for r in range(n):
        x=x0-(l*.5 if r%2 else 0); y=y0+hh*(r+.5)
        while x<x1-1e-3:
            a=max(x,x0); b=min(x+l*R_.uniform(.9,1.15),x1); x=b if b>a else x+l
            if b-a<.10 or (buco and buco((a+b)/2,y)): continue
            pietra(P,((a+b)/2,y,z),(b-a-.022,hh-.022,sp*R_.uniform(.92,1.06)),slot if R_.random()>.18 else slot2,.016,.03)
def arco_pietre(P,cx,cy,z,r,sp,w,n=11,a0=0,a1=PI,slot='capelli',chiave=True):
    for i in range(n):
        a=lerp(a0,a1,(i+.5)/n); k=1.22 if chiave and i==n//2 else 1; l=(a1-a0)*r/n
        pietra(P,(cx+math.cos(a)*r,cy+math.sin(a)*r,z),(l*.97,w*k,sp*(1.12 if k>1 else 1)),slot,.012,.03,euler(0,0,a-PI/2))
def borchie(P,pts,r=.025,slot='oro',n=(0,0,1)):
    for c in pts: P.add(muovi(sfera((0,0,0),(r,r,r*.6),8,5),base(n),c),slot,ol=False)
def fiamma(P,c,h,r,slot='gemma',seme=0):
    q=tornio([(r*.5,0),(r,h*.22),(r*.82,h*.45),(r*.40,h*.74),(.004,h)],10); P.add(muovi(rumore(q,r*.35,7,seme),None,c),slot,ol=False)
def ceppo(P,a,b,r,slot='cuoio',teste='cuoio2',s=0):
    a=np.array(a,float); b=np.array(b,float); P.add(rumore(tubo([a,(a+b)/2,b],[r*1.04,r*.97,r],10,5),r*.13,5,s),slot); d=(b-a)/np.linalg.norm(b-a)
    for p,e in ((a,-d),(b,d)): P.add(muovi(tornio([(r*.82,0),(r*.80,.012)],12),base(e)@euler(PI/2),p),teste,ol=False)
def libro(P,c,d,slot,ry=0,rz=0):
    """libro in piedi: dorso verso +z"""
    R=euler(0,ry,rz); P.add(muovi(scatola((0,0,0),d,.008,1),R,c),slot); P.add(muovi(scatola((0,0,-.012),(d[0]*.72,d[1]*.93,d[2]*.98),.003,1),R,c),'osso',ol=False)
    for k in (-.30,.30): P.add(muovi(scatola((0,d[1]*k,d[2]*.5),(d[0]*1.04,.014,.012),.003,1),R,c),'oro',ol=False)
def stoffa_piega(x0,x1,y0,y1,z,amp,n,sp=.03,m=10,om=0,stretto=0):
    """telo che pende con le pieghe: n onde; stretto: quanto si raccoglie a metà altezza"""
    K=n*8; G=[]
    for s in (1,-1):
        for i in range(m+1):
            t=i/m; y=lerp(y1,y0,t); g=1-stretto*math.exp(-((t-.55)/.16)**2); r=[]
            for j in range(K+1):
                u=j/K; x=(x0+x1)/2+(u-.5)*(x1-x0)*g; r.append((x,y+(0 if i<m else .02*math.sin(u*n*TAU)),z+math.sin(u*n*TAU+om)*amp*(.45+.55*t)+s*sp/2))
            G.append(r)
    a,b=np.array(G[:m+1]),np.array(G[m+1:]); Q=np.concatenate([a,b[:,::-1]],1); W,F=griglia(Q,True); c=2*(K+1)
    F.append(tuple(range(c))[::-1]); F.append(tuple(m*c+j for j in range(c))); return W,F

# ================================================================ FUCINA
def fornace():
    """la grande forgia dei nani: un volto di pietra con la bocca di fuoco"""
    P=Pezzo('fornace'); bocca=lambda x,y: abs(x)<.98 and y<(1.02+math.sqrt(max(0,.98**2-x*x)) if abs(x)<.98 else 0)
    pietra(P,(0,.16,.06),(4.3,.32,1.75),'capelli',.02); muro(P,-1.95,1.95,.32,3.05,0,1.15,.34,.62,buco=lambda x,y:bocca(x,y-.34))
    P.add(B((0,1.6,-.50),(3.7,2.7,.10)),'scuro',ol=False)
    for s in (-1,1): pietra(P,(s*1.02,.68,.42),(.26,.72,.50),'capelli',.014)
    arco_pietre(P,0,1.04,.42,1.10,.56,.30,13)
    P.add(B((0,.38,.15),(1.8,.12,1.0)),'scuro',ol=False)
    for i in range(26): x=R_.uniform(-.78,.78); P.add(rumore(sfera((x,.46+R_.uniform(0,.16)*(1-abs(x)),R_.uniform(-.15,.55)),R_.uniform(.07,.14),8,6),.03,6,i),'gemma' if i%3 else 'scuro',ol=False)
    for x in np.linspace(-.8,.8,7): P.add(tubo([(x,.34,.66),(x,.74,.70)],[.028,.024],6),'acciaio2')
    P.add(tubo([(-.95,.70,.70),(.95,.70,.70)],[.032]*2,6),'acciaio2')
    # il volto: fronte, sopracciglia, naso, occhi accesi, barba intrecciata ai lati della bocca
    P.add(scolpisci([sfera((0,2.42,.50),(.30,.34,.34)),sfera((0,2.22,.66),(.22,.17,.20)),sfera((-.16,2.20,.60),(.12,.10,.12)),sfera((.16,2.20,.60),(.12,.10,.12)),tubo([(-.95,2.62,.46),(-.5,2.80,.62),(-.12,2.62,.66)],[.10,.14,.09],8,8),tubo([(.95,2.62,.46),(.5,2.80,.62),(.12,2.62,.66)],[.10,.14,.09],8,8)],.035,1500,3),'pelo')
    for s in (-1,1):
        P.add(muovi(gemma_((0,0,0),(.15,.085,.05),8),euler(0,s*.25,-s*.16),(s*.50,2.52,.58)),'gemma',ol=False)
        for k,(x,r) in enumerate(((1.30,.17),(1.66,.15))):
            for i in range(5): P.add(scolpisci([sfera((s*(x+(.05 if i%2 else -.05)),2.06-i*.36,.60),(r*1.1,.23,r*.9),12,8)],.04,170,2),'capelli')
            P.add(toro((s*x,.50,.60),r*.80,.035,'y',14,6),'oro')
    # cornice di bronzo e cappa
    P.add(B((0,3.16,.06),(4.25,.20,1.50),.04),'oro'); borchie(P,[(x,3.16,.83) for x in np.linspace(-1.9,1.9,9)],.05,'acciaio2')
    W,F=scatola((0,0,0),(3.8,1.5,1.25),.03,2); t=(W[:,1]+.75)/1.5; W=W*np.c_[1-.62*t,np.ones(len(t)),1-.42*t]; P.add((W+np.array((0,4.0,0)),F),'acciaio2')
    for s in (-1,1): P.add(tubo([(s*1.86,3.28,.62),(s*.72,4.74,.36)],[.05,.04],6),'oro')
    P.add(muovi(toro((0,0,0),.26,.05,'z',20,6),euler(-.2),(0,3.85,.56)),'oro'); P.add(muovi(gemma_((0,0,0),(.15,.20,.06),6),euler(-.2),(0,3.85,.57)),'gemma',ol=False)
    return P,15000
def crogiolo():
    P=Pezzo('crogiolo'); P.add(rumore(tornio([(.20,0),(.36,.05),(.46,.30),(.48,.62),(.54,.66),(.54,.74),(.44,.74),(.42,.62)],20),.012,5),'acciaio2'); P.add(tornio([(.43,.64),(.02,.66)],18),'gemma',ol=False)
    P.add(tubo([(0,.70,.46),(0,.73,.60),(0,.70,.70)],[.10,.08,.05],8,4,flat=1.5),'acciaio2'); P.add(toro((0,.34,0),.475,.035,'y',22,6),'oro')
    P.add(tubo([(-.50,.60,0),(-.46,1.10,0),(0,1.38,0),(.46,1.10,0),(.50,.60,0)],[.035]*5,7,14),'acciaio'); P.add(toro((0,1.48,0),.10,.03,'z',14,6),'acciaio')
    return P,2600
def vasca():
    P=Pezzo('vasca'); n=16
    for i in range(n): a=TAU*i/n; asse(P,(math.sin(a)*.70,.36,math.cos(a)*.48),(.27,.72,.06),'cuoio2',R=euler(0,a),am=.008)
    for y in (.16,.56): P.add(toro((0,y,0),1,.035,'y',30,6,sx=.745,sz=.525),'acciaio2')
    P.add(tornio([(.68,.60),(.01,.61)],22,sz=.68),'iride',ol=False); P.add(tubo([(-.30,.62,.05),(.20,1.15,.02)],[.028,.032],7),'cuoio'); P.add(tubo([(-.46,.46,.06),(-.30,.62,.05)],[.05,.04],7),'acciaio')
    return P,3600
def attrezzi():
    """pannello di attrezzi appesi"""
    P=Pezzo('attrezzi'); assi_x(P,-1.25,1.25,0,0,1.5,.07,7,'cuoio2')
    for y in (-.66,.66): asse(P,(0,y,.06),(2.62,.12,.07),'cuoio')
    for i,x in enumerate(np.linspace(-1.0,1.0,6)):
        P.add(tubo([(x,.45,.05),(x,.45,.15)],[.022]*2,6),'acciaio2',ol=False)
        if i in(0,3): P.add(tubo([(x,.50,.12),(x,-.30,.12)],[.028,.034],7),'cuoio'); P.add(B((x,.44,.13),(.34,.15,.15) if i else (.24,.19,.19),.03),'acciaio')
        elif i==1:
            for s in (-1,1): P.add(tubo([(x+s*.11,.42,.12),(x+s*.02,-.02,.12),(x-s*.09,-.22,.12),(x-s*.02,-.38,.12)],[.02,.026,.024,.016],6,8),'acciaio')
        elif i==2: P.add(piastra([(x-.05,.40),(x+.09,.40),(x+.17,-.40),(x+.02,-.44)],.016,.004,'xy'),'acciaio'); P.add(B((x+.02,.46,0),(.20,.14,.06),.03),'cuoio'); P.p[-2]=(P.p[-2][0]+np.array((0,0,.12)),)+P.p[-2][1:]; P.p[-1]=(P.p[-1][0]+np.array((0,0,.12)),)+P.p[-1][1:]
        elif i==4: P.add(tubo([(x,.42,.12),(x,-.05,.12)],[.030,.022],7),'cuoio'); P.add(tubo([(x,-.05,.12),(x,-.42,.12)],[.030,.012],7,flat=.4),'acciaio')
        else: P.add(toro((x,.28,.12),.17,.026,'z',20,6),'acciaio'); P.add(toro((x,.02,.12),.11,.022,'z',16,6),'oro')
    return P,5200
def lingotti():
    P=Pezzo('lingotti'); 
    def L(x,y,z,r,s): W,F=scatola((0,0,0),(.46,.13,.20),.015,1); k=1-.22*(W[:,1]>0); W=W*np.c_[k*.5+.5,np.ones(len(k)),k]; P.add(muovi((W,F),euler(0,r),(x,y,z)),s)
    for i in range(3): L(-.0,.065,(i-1)*.23,0,'oro' if i else 'acciaio')
    for i in range(2): L((i-.5)*.23,.195,0,PI/2,'acciaio' if i else 'oro')
    L(0,.325,0,.12,'oro'); return P,900
def catena():
    P=Pezzo('catena')
    for i in range(13): P.add(muovi(toro((0,0,0),.075,.020,'z',12,5,sx=.72,sz=1),euler(0,PI/2*(i%2)),(0,-.07-i*.118,0)),'acciaio2')
    P.add(tubo([(0,-1.60,0),(0,-1.78,0),(.02,-1.94,0),(.16,-2.02,0),(.27,-1.92,0),(.25,-1.80,0)],[.03,.035,.04,.04,.03,.008],7,16),'acciaio'); return P,1800
# ================================================================ OFFICINA
def bancone():
    P=Pezzo('bancone')
    for i in range(4): asse(P,(0,1.02,-.45+i*.30),(4.6,.12,.29),'cuoio2',am=.012)
    asse(P,(0,.90,.60),(4.5,.16,.08),'cuoio')
    for x in (-2.1,-.72,.72,2.1):
        for z in (-.46,.50): asse(P,(x,.47,z),(.18,.94,.18),'cuoio',.03)
    for x in (-1.41,1.41):      # cassettiere
        P.add(B((x,.50,.02),(1.16,.76,.92),.02),'cuoio')
        for k in range(2): asse(P,(x,.70-k*.36,.49),(1.04,.31,.06),'cuoio2'); P.add(toro((x,.66-k*.36,.54),.09,.018,'z',14,5,PI,PI/2+PI),'oro'); borchie(P,[(x-.09,.67-k*.36,.53),(x+.09,.67-k*.36,.53)],.025)
    asse(P,(0,.22,.0),(1.3,.07,.84),'cuoio2'); asse(P,(0,.30,-.02),(.62,.16,.5),'stoffa',.06)
    # morsa
    P.add(B((2.28,1.13,.46),(.20,.14,.30),.03),'acciaio2'); P.add(B((2.28,1.25,.56),(.34,.20,.09),.02),'acciaio'); P.add(B((2.28,1.25,.74),(.34,.20,.09),.02),'acciaio'); P.add(tubo([(2.28,1.18,.56),(2.28,1.18,.98)],[.035]*2,8),'acciaio'); P.add(tubo([(2.12,1.18,.95),(2.44,1.18,.95)],[.016]*2,6),'acciaio')
    return P,6500
def grammofono():
    """scatola sonora con la tromba d'ottone"""
    P=Pezzo('grammofono'); P.add(B((0,.16,0),(.86,.26,.72),.03),'cuoio'); P.add(B((0,.03,0),(.96,.07,.82),.02),'cuoio2'); P.add(B((0,.30,0),(.94,.05,.80),.02),'cuoio2')
    P.add(gemma_((0,.17,.365),(.10,.07,.02),6),'gemma',ol=False); borchie(P,[(x,.17,.365) for x in (-.32,-.20,.20,.32)],.022)
    P.add(tornio([(.30,.33),(.31,.35),(.02,.36)],26),'scuro'); P.add(tornio([(.09,.361),(.02,.368)],16),'stoffa',ol=False); P.add(toro((0,.357,0),.20,.004,'y',26,4),'oro',ol=False)
    pr=[(.030,0),(.034,.12),(.05,.24),(.09,.36),(.16,.46),(.27,.53),(.40,.565),(.47,.56),(.46,.575),(.38,.585),(.25,.55),(.14,.48),(.07,.36),(.02,.24)]
    W,F=tornio(pr,20,tappi=False); a=np.arctan2(W[:,0],W[:,2]); r=np.hypot(W[:,0],W[:,2]); W=W*np.c_[1+.10*np.cos(a*10)*sm(r,.2,.45),np.ones(len(r)),1+.10*np.cos(a*10)*sm(r,.2,.45)]
    P.add(muovi((W,F),euler(.95,-.30,0),(.02,.86,-.20),1.25),'oro'); P.add(tubo([(.02,.86,-.20),(-.02,.66,-.30),(.0,.44,-.30),(.0,.34,-.30)],[.040,.045,.035,.035],8,12),'oro')
    P.add(tubo([(.06,.60,-.28),(.22,.52,-.02),(.16,.42,.10)],[.022,.020,.016],6,8),'acciaio'); P.add(tornio([(.055,0),(.06,.03),(.02,.05)],12,(.16,.37,.10)),'acciaio')
    P.add(tubo([(.46,.17,.06),(.60,.17,.06),(.60,.36,.06)],[.018]*3,6),'acciaio'); P.add(tubo([(.60,.36,.06),(.72,.36,.06)],[.03]*2,8),'cuoio2'); return P,4200
def lente():
    """proiettore d'ottone con la lente: la grafica"""
    P=Pezzo('lente')
    for a in (0,TAU/3,2*TAU/3): P.add(tubo([(0,.46,0),(math.sin(a)*.20,.22,math.cos(a)*.20),(math.sin(a)*.36,.0,math.cos(a)*.36)],[.034,.028,.030],7,8),'cuoio'); P.add(sfera((math.sin(a)*.36,.02,math.cos(a)*.36),.045,8,5),'oro')
    P.add(tornio([(.08,.42),(.10,.46),(.07,.52),(.05,.60)],14),'oro'); R=euler(.06,-.35,0)
    C=[tornio([(.14,-.42),(.16,-.40),(.16,-.30),(.13,-.28),(.13,.02),(.18,.04),(.18,.26),(.23,.30),(.26,.46),(.29,.48),(.29,.53),(.25,.53)],22,asse='z')]; 
    for c in C: P.add(muovi(c,R,(0,.80,0)),'acciaio')
    for z,r in ((-.35,.175),(.04,.20),(.28,.235),(.50,.30)): P.add(muovi(toro((0,0,z),r,.022,'z',24,6),R,(0,.80,0)),'oro')
    P.add(muovi(sfera((0,0,.53),(.245,.245,.06),20,8),R,(0,.80,0)),'gemma',ol=False); P.add(muovi(tornio([(.06,0),(.07,.06),(.03,.08)],12,(0,.17,-.10)),R,(0,.80,0)),'oro')
    for i in range(3): P.add(muovi(toro((0,.205,.15),.035,.010,'y',10,4),R,(0,.80,0)),'stoffa',ol=False)
    return P,3600
def leve():
    """quadro con leve e tasti: i comandi"""
    P=Pezzo('leve'); W,F=scatola((0,0,0),(1.02,.46,.62),.03,2); W[:,1]+=np.where(W[:,1]>0,-.16*(W[:,2]/.31),0); P.add((W+np.array((0,.25,0)),F),'cuoio'); Rp=euler(.262)
    P.add(muovi(scatola((0,0,0),(.92,.03,.56),.01,1),Rp,(0,.495,.0)),'acciaio2'); q=lambda x,y,z:Rp@V3(x,y,z)+V3(0,.495,0)
    for i,x in enumerate((-.32,-.12,.08)):
        P.add(muovi(scatola((0,0,0),(.05,.03,.26),.008,1),Rp,q(x,.016,-.10)),'scuro',ol=False); a=(-.45,.15,-.1)[i]; b=q(x,.02,-.10); t=b+Rp@V3(0,.32*math.cos(a),.32*math.sin(a)); P.add(tubo([b,t],[.018,.015],7),'acciaio'); P.add(sfera(t,.052,10,7),('stoffa','stoffa3','iride')[i])
    for i in range(4):
        for k in range(2): P.add(muovi(scatola((0,0,0),(.075,.04,.075),.012,1),Rp,q(-.32+i*.10,.03,.10+k*.10)),'lana' if (i+k)%3 else 'stoffa3')
    P.add(muovi(toro((0,0,0),.11,.022,'y',18,6),Rp,q(.31,.03,-.06)),'oro'); P.add(muovi(tornio([(.10,0),(.01,.012)],18),Rp,q(.31,.022,-.06)),'lana',ol=False); P.add(tubo([q(.31,.04,-.06),q(.36,.04,-.12)],[.010,.004],5),'stoffa',ol=False)
    for i in range(3): P.add(muovi(sfera((0,0,0),(.035,.022,.035),10,5),Rp,q(.20+i*.10,.025,.17)),'gemma',ol=False)
    borchie(P,[(s*.45,.12+k*.20,.315) for s in (-1,1) for k in (0,1)],.024); return P,3600
def librone():
    """registro aperto sul leggio"""
    P=Pezzo('librone'); R=euler(.42); q=lambda p:muovi(p,R,(0,.36,0))
    P.add(B((0,.04,0),(.62,.08,.44),.02),'cuoio'); P.add(tubo([(0,.06,-.05),(0,.34,-.04)],[.07,.05],8),'cuoio'); P.add(q(scatola((0,0,0),(1.02,.05,.68),.015,1)),'stoffa'); P.add(q(scatola((0,-.02,.35),(1.0,.07,.04),.01,1)),'cuoio2')
    for s in (-1,1):
        G=[]; 
        for j in range(9): u=j/8; h=.10*math.sin(PI*min(1,u*1.15))**.8*(1-u*.45)+.02; G.append((s*u*.47,h))
        pts=[(x,h) for x,h in G]+[(s*.47,.0),(0,0)]; pts=pts if s>0 else pts[::-1]; W,F=piastra(pts,.60,.004,'xy'); P.add(q((W+np.array((0,.025,0)),F)),'osso')
        for k in range(6):
            x=s*.24; h=.10*math.sin(PI*min(1,.51*1.15))**.8*(1-.51*.45)+.02; P.add(q(scatola((x,.029+h,-.22+k*.085),(.30 if k%3 else .22,.004,.022),0,1)),'scuro' if k else 'stoffa',ol=False)
    P.add(q(tubo([(0,.06,-.30),(.01,.07,.1),(.03,.05,.36),(.05,-.06,.46)],[.016]*4,5,10,flat=2)),'stoffa',ol=False)
    P.add(tornio([(.05,0),(.06,.05),(.035,.09)],12,(.62,.0,.1)),'scuro'); P.add(tubo([(.62,.07,.1),(.70,.30,.02),(.82,.46,-.04)],[.008,.022,.004],6,8,flat=2.6),'lana'); return P,3000
def ingranaggio():
    P=Pezzo('ingranaggio'); n=14; pts=[]
    for i in range(n):
        for d,r in ((-.30,.80),(-.17,1.),(.17,1.),(.30,.80)): a=TAU*(i+d)/n; pts.append((math.cos(a)*r,math.sin(a)*r))
    bu=[]
    for k in range(5):
        a0=TAU*k/5; bu.append([(math.cos(a0+d)*r,math.sin(a0+d)*r) for d,r in ((-.42,.62),(0,.66),(.42,.62),(.30,.32),(0,.28),(-.30,.32))])
    P.add(piastra(pts,.16,.02,'xy',buchi=bu),'oro'); P.add(tornio([(.20,-.13),(.20,.13),(.10,.15)],16,asse='z'),'acciaio2'); P.add(toro((0,0,.085),.72,.02,'z',30,5),'acciaio2',ol=False); return P,1800
def progetti():
    P=Pezzo('progetti'); P.add(rumore(tornio([(.24,0),(.28,.04),(.30,.40),(.33,.52),(.30,.53),(.27,.40)],16),.01,9),'cuoio2')
    for y in (.12,.26,.40): P.add(toro((0,y,0),.30,.02,'y',20,5),'cuoio')
    for i in range(6): a=i*1.05; x,z=math.sin(a)*.13,math.cos(a)*.13; P.add(tubo([(x,.10,z),(x*2.0,.95+.10*(i%3),z*1.9)],[.045,.045],9),('osso','iride','osso')[i%3]); P.add(tubo([(x*1.45,.50,z*1.4),(x*1.5,.56,z*1.45)],[.05,.05],9),'stoffa',ol=False)
    return P,1800
def lampada():
    P=Pezzo('lampada'); P.add(tornio([(.17,0),(.18,.03),(.06,.06),(.03,.08)],16),'oro'); P.add(tubo([(0,.06,0),(-.12,.45,0),(.0,.80,0),(.26,.92,.02)],[.020,.020,.020,.018],7,16),'oro'); P.add(sfera((-.12,.45,0),.038,9,6),'acciaio')
    P.add(muovi(tornio([(.05,.10),(.10,.06),(.20,-.08),(.21,-.10),(.19,-.09)],18),euler(0,0,-.25),(.30,.90,.02)),'stoffa2'); P.add(sfera((.29,.82,.02),.075,10,7),'gemma',ol=False); return P,1500
def orologio():
    P=Pezzo('orologio'); P.add(B((0,0,0),(.92,1.5,.26),.03),'cuoio'); P.add(piastra([(-.56,.72),(.56,.72),(.34,.98),(0,1.12),(-.34,.98)],.34,.02,'xy'),'cuoio2'); P.add(toro((0,.30,.14),.35,.035,'z',28,6),'oro'); P.add(tornio([(.33,.12),(.33,.15),(.01,.152)],26,asse='z',c=(0,.30,0)),'lana',ol=False)
    for i in range(12): a=TAU*i/12; P.add(muovi(scatola((0,.27,.16),(.022,.06 if i%3 else .09,.012),0,1),euler(0,0,a),(0,.30,0)),'scuro',ol=False)
    P.add(B((0,-.42,.125),(.52,.50,.03),.01),'scuro'); P.add(B((0,-.42,.11),(.62,.60,.04),.02),'cuoio2'); return P,2000
# ================================================================ SALA DEI TROFEI
def podio():
    P=Pezzo('podio')
    for x,h,s in ((0,.80,'oro'),(-1.35,.52,'acciaio'),(1.35,.36,'cuoio2')):
        pietra(P,(x,h/2,0),(1.30,h,1.20),'pelo',.012,.03); P.add(B((x,h-.02,0),(1.36,.10,1.26),.02),s); P.add(B((x,.06,0),(1.36,.12,1.26),.02),'capelli'); P.add(muovi(piastra([(math.cos(a)*r,math.sin(a)*r) for i in range(10) for a,r in [(PI/2+i*PI/5,(.16 if i%2==0 else .07))]],.03,.004,'xy'),None,(x,h*.5+.02,.625)),s,ol=False)
    return P,2400
def coppa():
    P=Pezzo('coppa'); P.add(tornio([(.34,0),(.35,.05),(.30,.10),(.27,.13)],22),'capelli'); P.add(tornio([(.22,.13),(.20,.18),(.07,.26),(.055,.42),(.09,.46),(.06,.50),(.16,.58),(.32,.76),(.39,1.02),(.41,1.20),(.44,1.24),(.43,1.27),(.38,1.24),(.35,1.0),(.02,.70)],26,tappi=False),'oro')
    for s in (-1,1): P.add(tubo([(s*.39,1.14,0),(s*.62,1.18,0),(s*.66,.96,0),(s*.48,.76,0),(s*.30,.72,0)],[.030,.034,.036,.030,.022],7,16),'oro')
    P.add(muovi(piastra([(math.cos(a)*r,math.sin(a)*r) for i in range(10) for a,r in [(PI/2+i*PI/5,(.17 if i%2==0 else .075))]],.05,.008,'xy',bomb=.02),euler(-.12),(0,1.0,.39)),'gemma',ol=False); P.add(toro((0,.46,0),.085,.02,'y',16,5),'stoffa'); return P,2600
def cornice():
    """cornice dorata per i ritratti dei guardiani: luce interna 1,0 x 1,2"""
    P=Pezzo('cornice')
    for s in (-1,1):
        P.add(B((s*.58,0,0),(.17,1.42,.12),.03),'oro'); P.add(B((s*.505,0,.05),(.03,1.26,.05),.01),'cuoio'); P.add(B((0,s*.68,0),(1.33,.17,.12),.03),'oro'); P.add(B((0,s*.605,.05),(1.04,.03,.05),.01),'cuoio')
        for t in (-1,1): P.add(tornio([(.13,.0),(.14,.06),(.08,.10),(.01,.11)],12,asse='z',c=(s*.60,t*.70,.02)),'oro')
    P.add(muovi(piastra([(-.22,0),(-.16,.14),(-.08,.07),(0,.20),(.08,.07),(.16,.14),(.22,0)],.07,.01,'xy'),None,(0,.75,.02)),'oro'); P.add(gemma_((0,.76,.06),(.05,.05,.03),6),'gemma',ol=False); P.add(B((0,-.70,.07),(.46,.12,.03),.01),'cuoio'); return P,2200
def scudo():
    P=Pezzo('scudo'); pts=[(-.46,.50),(0,.60),(.46,.50),(.46,.0),(.30,-.36),(0,-.62),(-.30,-.36),(-.46,.0)]
    for s in (-1,1):
        R=euler(0,0,s*.72); P.add(muovi(scatola((0,.20,-.05),(.10,1.5,.025),.01,1),R),'acciaio'); P.add(muovi(scatola((0,-.60,-.05),(.40,.06,.05),.015,1),R),'oro'); P.add(muovi(tubo([(0,-.62,-.05),(0,-.86,-.05)],[.03]*2,7),R),'cuoio'); P.add(muovi(sfera((0,-.90,-.05),.05,8,6),R),'oro')
    P.add(piastra(pts,.09,.02,'xy',bomb=.07),'stoffa'); P.add(muovi(piastra(pts,.05,.01,'xy',bomb=.02),None,(0,0,-.03),1.10),'oro'); P.add(sfera((0,.02,.12),(.14,.14,.06),14,8),'oro')
    for i in range(6): a=TAU*i/6; P.add(tubo([(math.sin(a)*.12,.02+math.cos(a)*.12,.11),(math.sin(a)*.34,.02+math.cos(a)*.34,.07)],[.03,.012],6),'oro',ol=False)
    return P,3000
def tabellone():
    """tabellone delle missioni: assi, cornice, fogli appuntati"""
    P=Pezzo('tabellone'); assi_x(P,-2.1,2.1,0,0,2.3,.08,9,'cuoio2')
    for s in (-1,1): asse(P,(s*2.18,0,.05),(.20,2.75,.20),'cuoio',.03); asse(P,(0,s*1.22,.06),(4.7,.20,.18),'cuoio',.03); P.add(tornio([(.13,0),(.15,.06),(.02,.22)],12,(s*2.18,1.36,.05)),'oro'); borchie(P,[(s*2.18,k*1.22,.17) for k in (-1,1)],.05)
    P.add(muovi(piastra([(-.9,0),(.9,0),(.62,.34),(0,.50),(-.62,.34)],.16,.03,'xy'),None,(0,1.30,.04)),'cuoio'); P.add(muovi(piastra([(math.cos(a)*r,math.sin(a)*r) for i in range(10) for a,r in [(PI/2+i*PI/5,(.17 if i%2==0 else .075))]],.05,.008,'xy'),None,(0,1.50,.14)),'oro')
    k=0
    for x,y,w,h,r in ((-1.55,.50,.66,.80,.05),(-.78,.62,.60,.62,-.07),(0,.42,.70,.92,.02),(.82,.60,.62,.66,.06),(1.56,.46,.62,.84,-.05),(-1.45,-.58,.74,.66,-.04),(-.62,-.42,.58,.78,.06),(.22,-.66,.72,.56,-.03),(.98,-.46,.60,.80,.04),(1.66,-.62,.50,.60,-.07)):
        R=euler(0,0,r); G=[(-w/2,-h/2),(w/2,-h/2+.02),(w/2-.01,h/2),(-w/2+.01,h/2-.01)]; P.add(muovi(piastra(G,.015,.002,'xy',bomb=.03),R,(x,y,.07)),'osso' if k%3 else 'lana'); k+=1
        P.add(muovi(sfera((0,h/2-.07,.045),(.04,.04,.03),8,6),R,(x,y,.07)),('stoffa','iride','stoffa3','stoffa2')[k%4],ol=False); n=int(h/.13)-2
        for i in range(n): P.add(muovi(scatola((-.02 if i%2 else 0,h/2-.20-i*.11,.032),(w*(.66 if i%3 else .46),.028,.006),0,1),R,(x,y,.07)),'scuro' if i else 'stoffa',ol=False)
    return P,7000
SALE=dict(fornace=fornace,crogiolo=crogiolo,vasca=vasca,attrezzi=attrezzi,lingotti=lingotti,catena=catena,bancone=bancone,grammofono=grammofono,lente=lente,leve=leve,librone=librone,ingranaggio=ingranaggio,progetti=progetti,lampada=lampada,orologio=orologio,podio=podio,coppa=coppa,cornice=cornice,scudo=scudo,tabellone=tabellone)

# ================================================================ SANTUARIO: RIFUGIO COL CAMINO
def camino():
    P=Pezzo('camino'); buco=lambda x,y: abs(x)<.86 and y<.98
    pietra(P,(0,.10,.22),(3.3,.20,1.75),'capelli',.03); muro(P,-1.42,1.42,.20,1.62,0,1.0,.28,.50,buco=lambda x,y:buco(x,y-.20)); P.add(B((0,.75,-.42),(2.6,1.2,.08)),'scuro',ol=False); P.add(B((0,.24,.05),(1.7,.08,.9)),'scuro',ol=False)
    for s in (-1,1): pietra(P,(s*.97,.62,.50),(.28,.86,.24),'capelli',.02); asse(P,(s*1.22,1.42,.60),(.20,.34,.30),'cuoio',.04)
    arco_pietre(P,0,.86,.50,.98,.26,.24,11,PI*.06,PI*.94)
    asse(P,(0,1.74,.22),(3.35,.20,1.05),'cuoio',.04,am=.02); W,F=scatola((0,0,0),(2.35,1.95,.82),.03,2); t=(W[:,1]+.97)/1.95; W=W*np.c_[1-.34*t,np.ones(len(t)),1-.22*t]; P.add(rumore((W+np.array((0,2.80,-.05)),F),.02,3),'pelo')
    for k,(x,y,w,h) in enumerate(((-.62,2.2,.5,.26),(.35,2.35,.56,.26),(-.2,2.75,.48,.24),(.48,3.0,.4,.22),(-.45,3.2,.42,.24),(.1,3.45,.4,.22))): t=(y-1.83)/1.95; pietra(P,(x,y,.41*(1-.22*t)-.05),(w,h,.10),'capelli' if k%2 else 'pelo',.015,.04)
    for a,b,r in (((-.52,.36,.12),(.50,.38,.02),.095),((-.46,.36,.34),(.48,.35,.40),.085),((-.36,.52,.30),(.34,.54,.08),.085)): ceppo(P,a,b,r,s=int(r*1000)+int(a[2]*100))
    for i in range(14): P.add(rumore(sfera((R_.uniform(-.55,.55),.31,R_.uniform(0,.5)),R_.uniform(.05,.09),7,5),.02,7,i),'gemma' if i%2 else 'scuro',ol=False)
    # sulla mensola: candele, un vasetto, un teschietto-portafortuna di legno, l'orologino
    for x,h in ((-1.30,.26),(-1.12,.16),(1.30,.20)): P.add(tornio([(.055,0),(.06,.02),(.050,h),(.012,h+.01)],10,(x,1.84,.36)),'lana'); P.add(sfera((x,1.84+h+.06,.36),(.026,.055,.026),8,6),'gemma',ol=False)
    P.add(tornio([(.07,0),(.11,.10),(.07,.22),(.09,.27)],14,(.95,1.84,.30)),'iride'); 
    for i in range(5): a=i*1.3; P.add(tubo([(.95,2.06,.30),(.95+math.sin(a)*.10,2.26,.30+math.cos(a)*.08),(.95+math.sin(a)*.20,2.36,.30+math.cos(a)*.14)],[.010,.008,.004],5),'stoffa2',ol=False); P.add(sfera((.95+math.sin(a)*.21,2.37,.30+math.cos(a)*.15),.045,7,5),('stoffa','stoffa3','lana')[i%3],ol=False)
    P.add(B((.52,2.02,.30),(.34,.36,.16),.05),'cuoio2'); P.add(tornio([(.12,.08),(.12,.095),(.01,.10)],18,asse='z',c=(.52,2.03,.30)),'lana',ol=False); P.add(B((.52,2.07,.405),(.012,.08,.006),0),'scuro',ol=False); P.add(B((.55,2.03,.405),(.06,.012,.006),0),'scuro',ol=False)
    # calze di lana appese
    for x,c in ((-.62,'stoffa'),(-.18,'stoffa2')): P.add(tubo([(x,1.64,.76),(x,1.44,.77),(x+.02,1.32,.79),(x+.14,1.27,.82)],[.065,.065,.07,.045],9,10,flat=.6,su=(0,0,1)),c); P.add(tubo([(x,1.66,.76),(x,1.58,.76)],[.078]*2,9,flat=.6,su=(0,0,1)),'lana')
    return P,15000
def poltrona():
    P=Pezzo('poltrona'); C='stoffa'
    P.add(rumore(scatola((0,.34,0),(1.02,.30,.94),.08,3),.012,4),C); P.add(rumore(scatola((0,.55,.07),(.80,.20,.80),.085,3),.015,4,2),'stoffa3'); P.add(muovi(rumore(scatola((0,.46,0),(1.0,1.06,.24),.11,3),.014,3,4),euler(-.14),(0,.50,-.38)),C)
    for s in (-1,1): P.add(rumore(scatola((s*.50,.58,.04),(.22,.42,.92),.10,3),.012,4,s),C); P.add(tornio([(.04,0),(.055,.10),(.05,.20)],10,(s*.40,0,.38)),'cuoio'); P.add(tornio([(.04,0),(.055,.10),(.05,.20)],10,(s*.40,0,-.36)),'cuoio'); P.add(muovi(scatola((s*.44,1.12,.06),(.22,.34,.22),.09,3),euler(-.14),(0,-.04,-.40)),C)
    for x in (-.26,0,.26): P.add(muovi(sfera((x,.62,.125),(.03,.03,.016),8,5),euler(-.14),(0,.50,-.38)),'oro',ol=False)
    P.add(muovi(rumore(scatola((0,0,0),(.46,.42,.16),.075,3),.02,5),euler(-.35,.2,.15),(.16,.82,-.12)),'lana'); P.add(rumore(stoffa_piega(-.66,-.30,.22,.80,.30,.02,2,.05),.01,6),'stoffa2')
    return P,4200
def cuscino():
    P=Pezzo('cuscino'); W,F=scatola((0,0,0),(1,.34,1),.16,4); r=np.abs(W[:,[0,2]]).max(1)*2; W=W*np.c_[1+.04*(r>.9),1-.35*sm(r,.5,1),1+.04*(r>.9)]; P.add((W+np.array((0,.15,0)),F),'stoffa')
    for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)): P.add(sfera((a*.50,.14,b*.50),.055,7,5),'stoffa3'); 
    for s in (-1,1): P.add(tubo([(s*.16,.31,-.40),(s*.16,.325,0),(s*.16,.31,.40)],[.014]*3,5),'stoffa3',ol=False)
    return P,1500
def libreria():
    P=Pezzo('libreria'); H=3.0
    for s in (-1,1): asse(P,(s*1.0,H/2,0),(.14,H,.56),'cuoio',.03)
    asse(P,(0,H+.04,.02),(2.30,.16,.68),'cuoio',.03); P.add(B((0,H/2,-.24),(1.95,H-.1,.05)),'cuoio')
    col=['stoffa','iride','stoffa2','stoffa3','lana','cuoio2','bocca']
    for r in range(5):
        y=.10+r*.57; asse(P,(0,y,0),(1.90,.08,.54),'cuoio2'); x=-.86
        if r==4: continue
        while x<.82:
            if R_.random()<.10 and x<.45:
                q=R_.randint(0,2)
                if q==0: P.add(tornio([(.06,0),(.10,.08),(.05,.18),(.07,.22)],12,(x+.12,y+.04,.05)),'iride')
                elif q==1: P.add(sfera((x+.13,y+.18,.06),.12,12,8),'stoffa2'); P.add(tornio([(.07,0),(.02,.06)],10,(x+.13,y+.04,.06)),'oro')
                else:
                    for i in range(3): P.add(B((x+.15,y+.07+i*.065,.05),(.28-.03*i,.055,.24),.006),col[(r+i)%7])
                x+=.32; continue
            w=R_.uniform(.055,.11); h=R_.uniform(.30,.43); rz=-.20 if R_.random()<.08 else 0; libro(P,(x+w/2,y+.04+h/2,.08),(w,h,.30),R_.choice(col),0,rz); x+=w+.008+(.07 if rz else 0)
    for x,c in ((-.6,'lana'),(.55,'cuoio2')): P.add(B((x,H+.20,.05),(.44,.16,.34),.02),c); P.add(B((x+.02,H+.32,.05),(.36,.09,.30),.02),'stoffa')
    return P,9000
def tappetone():
    """tappeto tondo intrecciato"""
    P=Pezzo('tappetone')
    for i,c in enumerate(('stoffa','lana','stoffa3','stoffa','cuoio2','lana','stoffa')): P.add(toro((0,.018,0),.14+i*.235,.118,'y',40,5,flat=1),c,ol=i==6)
    for i,q in enumerate(P.p): q[0][:,1]=.012+q[0][:,1]*.24
    P.add((lambda p:(p[0]*np.array((1,.2,1))+np.array((0,.01,0)),p[1]))(sfera((0,0,0),.10,14,6)),'stoffa3',ol=False); return P,2800
def lettone():
    P=Pezzo('lettone')
    for x,h in ((-1.42,1.45),(1.42,.86)):
        for z in (-.72,.72): P.add(tornio([(.09,0),(.10,.08),(.07,.16),(.08,h*.6),(.10,h*.66),(.07,h*.72),(.08,h)],12,(x,0,z)),'cuoio'); P.add(sfera((x,h+.08,z),.11,12,8),'cuoio2')
        asse(P,(x,h*.62,0),(.09,h*.58,1.36),'cuoio2',.03); asse(P,(x,h*.93,0),(.13,.13,1.42),'cuoio',.04)
    asse(P,(0,.36,.72),(2.80,.24,.10),'cuoio',.03); asse(P,(0,.36,-.72),(2.80,.24,.10),'cuoio',.03); P.add(rumore(scatola((0,.52,0),(2.72,.26,1.40),.09,3),.01,3),'lana')
    # trapunta a quadri, con i bordi che cadono
    G=[]; nx,nz=28,18
    for i in range(nx+1):
        r=[]
        for j in range(nz+1):
            x=lerp(-.62,1.36,i/nx); z=lerp(-.98,.98,j/nz); e=max(0,abs(z)-.74); y=.70+.035*math.sin(x*5.2)*math.sin(z*4.6)-e*1.55+.03*abs(math.sin((x+.62)/1.98*PI*7))*abs(math.sin((z+.98)/1.96*PI*7)); r.append((x,y,math.copysign(min(abs(z),.74+e*.35),z) if z else 0))
        G.append(r)
    G=np.array(G); W,F=griglia(G); n=len(W); W2=W-np.array((0,.05,0)); F2=[f[::-1] for f in F]
    cols=['stoffa','stoffa3','iride','stoffa2','lana']; fx={}
    for k,f in enumerate(F): i=k//nz; j=k%nz; fx.setdefault(cols[((i//4)+(j//3)*2)%5],[]).append(f)
    for c,q in fx.items():
        idx=sorted({v for f in q for v in f}); m={v:t for t,v in enumerate(idx)}; P.p.append((np.vstack([W[idx],W2[idx]]),[tuple(m[v] for v in f) for f in q]+[tuple(m[v]+len(idx) for v in f)[::-1] for f in q],SI[c],True,None,40))
    P.add(rumore(scatola((-.66,.75,0),(.30,.09,1.52),.04,2),.012,4),'lana')
    for z in (-.34,.36): P.add(muovi(rumore(scatola((0,0,0),(.50,.22,.62),.10,3),.02,4,int(z*9)),euler(0,z*.2,.28),(-1.08,.80,z)),'bianco')
    P.add(muovi(rumore(scatola((0,0,0),(.36,.18,.40),.08,3),.015,5),euler(0,.3,.5),(-.82,.93,.05)),'stoffa'); return P,9000
def gattocorpo():
    """gatto acciambellato: corpo con le zampe raccolte, pancia chiara"""
    P=Pezzo('gattocorpo'); P.add(scolpisci([sfera((0,.17,0),(.34,.17,.25),18,10),sfera((-.20,.18,-.03),(.18,.17,.20),14,9),sfera((.20,.15,.05),(.17,.14,.17),14,9),sfera((.26,.06,.17),(.12,.055,.06),10,7),sfera((.10,.06,.22),(.13,.055,.06),10,7)],.018,1500,4),'stoffa3')
    P.add(scolpisci([sfera((.24,.11,.13),(.12,.09,.11),12,8)],.02,160,2),'lana',ol=False)
    for i,x in enumerate((-.24,-.12,.0,.11)): P.add(tubo([(x,.315-.02*abs(i-1.5),-.10),(x-.01,.345-.02*abs(i-1.5),.02),(x,.25,.17)],[.012,.026,.008],6,8,flat=1.2),'cuoio2',ol=False)
    for x,z in ((.33,.20),(.19,.265)): P.add(sfera((x,.05,z),(.052,.040,.045),9,6),'lana')
    return P,2400
def gattotesta():
    P=Pezzo('gattotesta'); P.add(scolpisci([sfera((0,0,0),(.145,.125,.125),16,10),sfera((-.055,-.045,.085),(.06,.045,.05),10,7),sfera((.055,-.045,.085),(.06,.045,.05),10,7)],.013,800,3),'stoffa3')
    for s in (-1,1):
        P.add(piastra([(s*.135,.04),(s*.125,.205),(s*.025,.115)][::(1 if s<0 else -1)],.05,.008,'xy'),'stoffa3'); P.add(muovi(piastra([(s*.118,.07),(s*.114,.165),(s*.052,.115)][::(1 if s<0 else -1)],.012,.002,'xy'),None,(0,0,.028)),'bocca',ol=False)
        P.add(tubo([(s*.085,.012,.112),(s*.058,-.002,.125),(s*.030,.010,.123)],[.007,.010,.007],5,8),'scuro',ol=False); P.add(sfera((s*.042,-.048,.118),(.045,.034,.030),9,6),'lana',ol=False)
        for k in (-1,1): P.add(tubo([(s*.07,-.045+k*.012,.13),(s*.20,-.035+k*.035,.12)],[.005,.002],4),'bianco',ol=False)
    P.add(muovi(sfera((0,-.018,.138),(.020,.014,.012),8,5)),'bocca',ol=False); P.add(tubo([(0,.12,.045),(0,.085,.105),(0,.04,.125)],[.008,.018,.006],6,8,flat=1.5),'cuoio2',ol=False)
    return P,1500
def gattocoda():
    """coda: parte dall'origine e si avvolge in avanti"""
    P=Pezzo('gattocoda'); pts=[(0,0,0),(-.14,.0,.10),(-.17,-.01,.26),(-.06,-.02,.38),(.10,-.02,.42)]; P.add(tubo(pts,[.055,.058,.055,.050,.030],10,16),'stoffa3'); P.add(sfera((.11,-.02,.42),(.045,.036,.036),9,6),'lana')
    for a,b in ((4,5),(7,8),(10,11)): 
        q=cr(pts,16); P.add(tubo([q[a],q[b]],[.062]*2,10),'cuoio2',ol=False)
    return P,800
def ciotola():
    P=Pezzo('ciotola'); P.add(tornio([(.13,0),(.17,.03),(.19,.11),(.17,.12),(.14,.06),(.01,.055)],18),'iride'); P.add(sfera((0,.065,0),(.135,.03,.135),12,6),'cuoio2',ol=False); return P,500
def pianta():
    P=Pezzo('pianta'); P.add(rumore(tornio([(.20,0),(.27,.36),(.31,.38),(.31,.46),(.26,.46),(.24,.40)],18),.008,5),'pelle'); P.add(tornio([(.25,.40),(.01,.42)],14),'cuoio',ol=False); P.add(toro((0,.22,0),.245,.018,'y',18,5),'lana',ol=False)
    for i in range(15):
        a=i*2.4; l=.62+.5*((i*7)%5)/5; h=.65+.55*((i*3)%5)/5; pts=[(0,.42,0),(math.sin(a)*l*.35,.42+h*.75,math.cos(a)*l*.35),(math.sin(a)*l*.8,.42+h*.92,math.cos(a)*l*.8),(math.sin(a)*l*1.05,.42+h*.62,math.cos(a)*l*1.05)]
        P.add(tubo(pts,[.016,.075,.085,.006],6,12,flat=.18,su=(math.sin(a),0,math.cos(a))),'stoffa2' if i%3 else 'stoffa3')
        if i%3==0: P.p[-1]=P.p[-1][:2]+(SI['stoffa2'],)+P.p[-1][3:]
    return P,2600
def finestra():
    """finestra ad arco con le tende: il vetro lo mette il gioco (apertura 1,5 x 2,2)"""
    P=Pezzo('finestra'); w=.82
    for s in (-1,1): asse(P,(s*w,1.05,0),(.17,2.1,.28),'cuoio',.03)
    asse(P,(0,-.06,.10),(2.05,.16,.52),'cuoio',.04); n=9
    for i in range(n): a=lerp(0,PI,(i+.5)/n); asse(P,(math.cos(a)*w,2.1+math.sin(a)*w*.72,0),(PI*w/n*1.02,.17,.28),'cuoio',.02,R=euler(0,0,math.atan2(math.cos(a)*.72,-math.sin(a))))
    P.add(B((0,1.22,0),(.06,2.5,.08),.015),'cuoio2'); 
    for y in (.72,1.42,2.1): P.add(B((0,y,0),(1.56,.06,.08),.015),'cuoio2')
    P.add(tubo([(-1.35,2.86,.22),(1.35,2.86,.22)],[.035]*2,8),'oro')
    for s in (-1,1): P.add(sfera((s*1.38,2.86,.22),.07,9,6),'oro'); P.add(stoffa_piega(s*1.30,s*.62,.05,2.84,.22,.05,4,.04,14,s,.42) if s>0 else stoffa_piega(-1.30,-.62,.05,2.84,.22,.05,4,.04,14,s,.42),'stoffa'); P.add(muovi(toro((0,0,0),.19,.035,'y',14,5,sz=.5),None,(s*.96,1.32,.22)),'oro')
    P.add(stoffa_piega(-1.32,1.32,2.52,2.92,.27,.05,8,.04,4),'stoffa'); return P,6500
def tavolino():
    P=Pezzo('tavolino'); P.add(rumore(tornio([(.40,.46),(.42,.48),(.42,.54),(.40,.56)],22),.006,4),'cuoio2')
    for i in range(3): a=TAU*i/3; P.add(tubo([(math.sin(a)*.18,.48,math.cos(a)*.18),(math.sin(a)*.32,0,math.cos(a)*.32)],[.035,.03],7),'cuoio')
    P.add(tornio([(.07,0),(.15,.05),(.17,.14),(.13,.24),(.06,.27),(.05,.29)],18,(-.06,.56,-.06)),'iride'); P.add(sfera((-.06,.865,-.06),.028,8,5),'oro'); P.add(tubo([(.09,.66,-.06),(.17,.72,-.06),(.20,.82,-.06)],[.035,.024,.016],7,8),'iride'); P.add(toro((-.23,.70,-.06),.07,.015,'z',14,5),'iride')
    for x,z in ((.16,.18),(-.20,.20)): P.add(tornio([(.04,0),(.06,.03),(.068,.10),(.058,.10),(.05,.07),(.01,.075)],14,(x,.565,z)),'lana'); P.add(toro((x+.075,.62,z),.028,.008,'z',10,4),'lana',ol=False)
    P.add(rumore(sfera((.02,.585,.24),(.09,.03,.06),9,6),.01,9),'pelle'); return P,2400
def catasta():
    P=Pezzo('catasta'); k=0
    for r,n in enumerate((5,4,3,2)):
        for i in range(n): ceppo(P,((i-(n-1)/2)*.235,.115+r*.20,-.34+.02*(k%3)),((i-(n-1)/2)*.235,.115+r*.20,.34-.02*(k%2)),.108,s=k); k+=1
    for s in (-1,1): P.add(tubo([(s*.68,0,0),(s*.70,.62,0)],[.03]*2,6),'acciaio2')
    return P,3600
def quadro():
    P=Pezzo('quadro'); 
    for s in (-1,1): asse(P,(s*.50,0,0),(.10,.86,.07),'cuoio2'); asse(P,(0,s*.38,0),(1.08,.10,.07),'cuoio2')
    P.add(B((0,0,-.01),(.92,.68,.03),0),'iride'); P.add(muovi(piastra([(-.45,-.33),(.45,-.33),(.45,-.10),(.20,.04),(-.05,-.08),(-.28,.06),(-.45,-.04)],.02,0,'xy'),None,(0,0,.01)),'stoffa2',ol=False); P.add(B((.10,.06,.02),(.14,.34,.02),0),'pelo',ol=False); P.add(sfera((-.25,.20,.01),(.07,.07,.015),10,5),'lana',ol=False); return P,900
RIFUGIO=dict(camino=camino,poltrona=poltrona,cuscino=cuscino,libreria=libreria,tappetone=tappetone,lettone=lettone,gattocorpo=gattocorpo,gattotesta=gattotesta,gattocoda=gattocoda,ciotola=ciotola,pianta=pianta,finestra=finestra,tavolino=tavolino,catasta=catasta,quadro=quadro)
# ================================================================ GIARDINO SEGRETO
def chioma(P,c,r,n,slot,seme=0,tri=900):
    rr=random.Random(seme); L=[sfera(c,(r,r*.8,r*.9),14,9)]
    for i in range(n): a=i*2.4; q=rr.uniform(.55,.95)*r; h=rr.uniform(-.45,.7)*r; L.append(sfera((c[0]+math.sin(a)*q,c[1]+h,c[2]+math.cos(a)*q*.8),rr.uniform(.34,.55)*r,10,7))
    P.add(rumore(scolpisci(L,r*.085,tri,2),r*.10,3.2/r,seme),slot)
def fiore(P,c,r,slot,d=(0,0,1)):
    R=base(d)
    for i in range(5): a=TAU*i/5; P.add(muovi(sfera((math.cos(a)*r*.62,math.sin(a)*r*.62,0),(r*.46,r*.46,r*.18),6,3),R@euler(0,0,0),c),slot,ol=False)
    P.add(muovi(sfera((0,0,r*.10),r*.30,7,4),R,c),'stoffa3',ol=False)
def albero():
    P=Pezzo('albero'); P.add(rumore(scolpisci([tubo([(0,0,0),(.10,.7,.02),(-.06,1.5,0),(.08,2.3,0)],[.34,.22,.19,.15],12,16),tubo([(-.04,1.45,0),(-.5,2.0,.05),(-.95,2.55,.1)],[.15,.11,.07],9,10),tubo([(.06,1.9,0),(.55,2.4,-.05),(.95,2.85,0)],[.13,.09,.06],9,10)]+[tubo([(0,.12,0),(math.sin(a)*.4,.10,math.cos(a)*.3),(math.sin(a)*.72,-.02,math.cos(a)*.5)],[.16,.10,.03],7,8) for a in (0,1.3,2.5,3.9,5.1)],.055,1500,3),.03,4),'cuoio')
    for i,(x,y,r) in enumerate(((0,3.05,.82),(-1.05,2.85,.62),(1.08,3.10,.66),(-.45,3.55,.60),(.55,3.62,.58))): chioma(P,(x,y,.05*(i%3)),r,7,'stoffa2' if i%2 else 'capelli',i,700)
    for i in range(22): a=i*2.4; r=.75+.5*(i%3); P.add(sfera((math.sin(a)*r*1.05,3.1+.6*math.cos(i*1.7),.35+.35*abs(math.cos(a))),.055,6,4),'bocca' if i%3 else 'lana',ol=False)
    return P,7000
def cespuglio():
    P=Pezzo('cespuglio'); chioma(P,(0,.36,0),.44,7,'stoffa2',3,900); chioma(P,(.42,.26,.10),.30,6,'capelli',5,500)
    for i in range(13): a=i*2.4; u=.25+.6*((i*5)%7)/7; c=(math.sin(a)*.46*math.sin(u*PI*.5+.3),.34+.40*math.cos(u*1.6),.30+.18*abs(math.cos(a))); fiore(P,c,.075,('bocca','lana','stoffa')[i%3],(c[0],.5,1))
    return P,9000
def fontana():
    P=Pezzo('fontana'); P.add(rumore(tornio([(1.06,0),(1.10,.10),(.98,.16),(1.0,.46),(1.10,.50),(1.10,.58),(.96,.58),(.94,.40)],30),.012,3),'pelo'); P.add(tornio([(.95,.48),(.01,.50)],26),'iride',ol=False)
    P.add(rumore(tornio([(.20,.40),(.16,.70),(.12,.98),(.20,1.06),(.52,1.16),(.58,1.24),(.54,1.27),(.46,1.22),(.10,1.20)],24),.008,4),'pelo'); P.add(tornio([(.47,1.235),(.01,1.245)],20),'iride',ol=False); P.add(tornio([(.09,1.2),(.06,1.40),(.10,1.46),(.20,1.52),(.22,1.56),(.04,1.56)],16),'pelo'); P.add(sfera((0,1.66,0),.10,10,7),'oro')
    for i in range(6): a=TAU*i/6; P.add(tubo([(math.sin(a)*.54,1.23,math.cos(a)*.54),(math.sin(a)*.66,1.12,math.cos(a)*.66),(math.sin(a)*.70,.50,math.cos(a)*.70)],[.030,.034,.020],6,10),'gemma',ol=False)
    for i in range(5): a=i*1.9; P.add((lambda p:(p[0]*np.array((1,.15,1))+np.array((math.sin(a)*.72,.505,math.cos(a)*.72)),p[1]))(sfera((0,0,0),.12,9,5)),'stoffa2',ol=False)
    fiore(P,(.45,.55,.62),.09,'bocca',(0,1,.3)); return P,4200
def panchina():
    P=Pezzo('panchina')
    for x in (-.75,.75): pietra(P,(x,.20,0),(.26,.40,.52),'pelo',.02)
    for z in (-.18,0,.18): asse(P,(0,.45,z),(1.95,.09,.17),'cuoio2')
    for s in (-1,1): P.add(tubo([(s*.82,.42,-.24),(s*.84,.90,-.34),(s*.78,1.10,-.36)],[.04,.035,.03],7),'cuoio')
    for y in (.72,.94): asse(P,(0,y,-.31),(1.80,.13,.06),'cuoio2')
    P.add(muovi(rumore(scatola((0,0,0),(.42,.40,.14),.06,3),.015,5),euler(-.25,0,.12),(-.48,.72,-.18)),'stoffa'); return P,2200
def pergola():
    P=Pezzo('pergola')
    for s in (-1,1):
        for z in (-.16,.16): P.add(rumore(tubo([(s*.95,0,z),(s*.93,1.4,z)],[.055,.05],7,6),.012,5),'cuoio2')
        for y in (.35,.75,1.15): P.add(tubo([(s*.94,y,-.18),(s*.94,y,.18)],[.028]*2,6),'cuoio2')
    for z in (-.16,.16): P.add(tubo([(-.93,1.4,z),(-.78,2.0,z),(0,2.38,z),(.78,2.0,z),(.93,1.4,z)],[.05]*5,7,18),'cuoio2')
    q=cr([(-.98,.05,0),(-.97,1.35,.05),(-.80,2.05,.02),(0,2.46,.06),(.82,2.02,.02),(.98,1.3,.05),(.97,.10,0)],30)
    for k in range(2): P.add(rumore(tubo([p+np.array((math.sin(i*1.1+k*3)*.06,math.cos(i*.9+k)*.05,.10*math.sin(i*.8+k*3))) for i,p in enumerate(q)],[.022]*3,5,60),.01,6),'cuoio',ol=False)
    for i,p in enumerate(q): chioma(P,tuple(p+np.array((.05*math.sin(i*2.1),.04*math.cos(i*3),.05))),.15+.04*(i%3),3,'stoffa2' if i%2 else 'capelli',i,90)
    for i,p in enumerate(q[::2]): fiore(P,tuple(p+np.array((.07*math.sin(i*2.3),.06*math.cos(i*1.7),.24))),.085,('bocca','stoffa','lana')[i%3])
    return P,7500
def felce():
    P=Pezzo('felce')
    for i in range(11):
        a=i*2.4; l=.55+.25*((i*3)%4)/4; pts=cr([(0,0,0),(math.sin(a)*l*.4,l*.75,math.cos(a)*l*.4),(math.sin(a)*l*1.05,l*.62,math.cos(a)*l*1.05)],8); P.add(tubo(pts,[.012,.010,.004],5),'capelli',ol=False)
        for k in range(1,8):
            w=.17*math.sin(PI*k/8.2)+.02; t=pts[min(7,k)]-pts[k-1]; t/=np.linalg.norm(t); side=np.cross(t,(0,1,0)); side/=np.linalg.norm(side)+1e-9
            for s in (-1,1): P.add(tubo([pts[k],pts[k]+side*s*w*.6+t*.04,pts[k]+side*s*w+t*.06-np.array((0,.03,0))],[.010,.026,.004],4,5,flat=.3,su=(0,1,0)),'stoffa2',ol=k%2==0)
    return P,2600
def amaca():
    """amaca di stoffa tra due pali fioriti (il letto del giardino)"""
    P=Pezzo('amaca')
    for s in (-1,1): P.add(rumore(tubo([(s*1.75,0,0),(s*1.80,.9,0),(s*1.88,1.75,0)],[.10,.085,.07],9,10),.02,4),'cuoio'); chioma(P,(s*1.86,1.85,.02),.26,6,'stoffa2',s+3,400); fiore(P,(s*1.80,1.78,.26),.09,'bocca'); P.add(tubo([(s*1.84,1.45,0),(s*1.30,1.05,0)],[.022,.018],6),'osso')
    G=[]
    for i in range(21):
        u=i/20*2-1; y=.62+.46*u*u; w=.62*(1-.72*abs(u)**3); r=[]
        for j in range(13): v=j/12*2-1; r.append((u*1.32,y+.34*(1-abs(u)**2)*v*v*.9,v*w))
        G.append(r)
    W,F=griglia(np.array(G)); n=len(W); 
    for k,c in enumerate(('stoffa','lana','stoffa3')):
        q=[f for i,f in enumerate(F) if (i//12)%3==k]; idx=sorted({v for f in q for v in f}); m={v:t for t,v in enumerate(idx)}; P.p.append((np.vstack([W[idx],W[idx]-np.array((0,.035,0))]),[tuple(m[v] for v in f) for f in q]+[tuple(m[v]+len(idx) for v in f)[::-1] for f in q],SI[c],True,None,40))
    P.add(muovi(rumore(scatola((0,0,0),(.42,.18,.66),.08,3),.015,4),euler(0,0,-.45),(-.86,.98,0)),'bianco'); P.add(rumore(scatola((.35,.70,0),(1.0,.08,.98),.035,2),.03,3),'stoffa2'); return P,4600
GIARDINO=dict(albero=albero,cespuglio=cespuglio,fontana=fontana,panchina=panchina,pergola=pergola,felce=felce,amaca=amaca)
# ================================================================ TAVERNA
def pentolone():
    P=Pezzo('pentolone'); n=10
    for i in range(n): a=TAU*i/n; P.add(rumore(sfera((math.sin(a)*.62,.10,math.cos(a)*.50),(.17,.13,.14),8,6),.03,5,i),'pelo' if i%3 else 'capelli')
    for i in range(4): a=i*PI/4; ceppo(P,(math.sin(a)*-.42,.12,math.cos(a)*-.34),(math.sin(a)*.42,.16,math.cos(a)*.34),.07,s=i)
    for i in range(9): P.add(sfera((R_.uniform(-.3,.3),.16,R_.uniform(-.25,.25)),.07,7,5),'gemma',ol=False)
    P.add(rumore(tornio([(.10,.38),(.36,.44),(.50,.66),(.47,.90),(.42,.98),(.47,1.03),(.47,1.07),(.38,1.07),(.38,1.0)],22),.008,4),'acciaio2'); P.add(tornio([(.39,1.0),(.01,1.01)],18),'stoffa3',ol=False)
    for i,c in enumerate(('stoffa','stoffa2','lana','stoffa','pelle')): a=i*1.7; P.add(sfera((math.sin(a)*.22,1.02,math.cos(a)*.20),(.075,.04,.06),8,5),c,ol=False)
    for s in (-1,1): P.add(tubo([(s*.95,0,.1),(s*.80,1.95,0)],[.05,.045],8),'cuoio'); P.add(tubo([(s*.66,0,-.3),(s*.80,1.95,0)],[.045,.04],8),'cuoio')
    P.add(tubo([(-.98,1.92,0),(.98,1.92,0)],[.05]*2,8),'cuoio'); P.add(tubo([(-.46,1.0,0),(-.38,1.35,0),(0,1.56,0),(.38,1.35,0),(.46,1.0,0)],[.022]*5,6,14),'acciaio'); P.add(tubo([(0,1.55,0),(0,1.92,0)],[.018]*2,6),'acciaio'); P.add(tubo([(.12,1.02,.10),(.34,1.42,.30)],[.022,.026],7),'cuoio2'); return P,5200
def tavola():
    P=Pezzo('tavola')
    for i in range(3): asse(P,(0,.78,-.32+i*.32),(2.5,.10,.31),'cuoio2',am=.014)
    for s in (-1,1): asse(P,(s*.95,.38,0),(.14,.74,.62),'cuoio',.03); asse(P,(s*.95,.05,0),(.18,.10,.90),'cuoio',.03)
    asse(P,(0,.34,0),(1.9,.10,.10),'cuoio'); 
    def boccale(x,z): P.add(tornio([(.085,0),(.095,.03),(.085,.20),(.092,.22)],14,(x,.83,z)),'cuoio2'); P.add(toro((x,.89,z),.092,.010,'y',14,4),'acciaio',ol=False); P.add(toro((x,1.0,z),.09,.010,'y',14,4),'acciaio',ol=False); P.add(toro((x+.12,.94,z),.055,.014,'z',12,5),'cuoio'); P.add(scolpisci([sfera((x,1.06,z),(.085,.045,.085)),sfera((x+.05,1.08,z+.03),.04),sfera((x-.04,1.085,z-.02),.045)],.02,110,2),'bianco',ol=False)
    boccale(-.70,.16); boccale(.82,-.10); P.add(tornio([(.22,0),(.26,.03),(.25,.035),(.01,.02)],20,(.05,.83,.10)),'pelo'); P.add(rumore(sfera((.02,.92,.08),(.17,.09,.11),14,8),.012,6),'pelle'); 
    for k in (-.08,.0,.08): P.add(muovi(scatola((0,0,0),(.02,.016,.13),.004,1),euler(0,.4),(.02+k,1.005-.4*k*k*8,.08)),'osso',ol=False)
    P.add(piastra([(0,0),(.26,0),(.26,.13),(0,.17)],.16,.01,'xy'),'stoffa3'); P.p[-1]=(P.p[-1][0]+np.array((.40,.83,.12)),)+P.p[-1][1:]
    P.add(tornio([(.05,0),(.055,.02),(.045,.16),(.01,.17)],10,(-.28,.83,-.12)),'lana'); P.add(sfera((-.28,1.04,-.12),(.022,.048,.022),7,5),'gemma',ol=False); return P,4200
def sgabello():
    P=Pezzo('sgabello'); P.add(rumore(tornio([(.25,.44),(.27,.46),(.27,.51),(.24,.53)],18),.006,5),'cuoio2')
    for i in range(3): a=TAU*i/3+.4; P.add(tubo([(math.sin(a)*.13,.46,math.cos(a)*.13),(math.sin(a)*.25,0,math.cos(a)*.25)],[.034,.028],7),'cuoio')
    P.add(toro((0,.20,0),.195,.014,'y',14,4),'cuoio',ol=False); return P,700
def bancobar():
    P=Pezzo('bancobar'); assi_x(P,-1.75,1.75,.50,.36,.94,.07,10,'cuoio2'); asse(P,(0,1.02,.10),(3.75,.12,.86),'cuoio',.04); asse(P,(0,.08,.40),(3.6,.16,.10),'cuoio')
    for s in (-1,1): asse(P,(s*1.74,.5,.02),(.16,1.0,.74),'cuoio',.03)
    # botti sullo scaffale dietro
    for s in (-1,1): asse(P,(s*1.70,1.55,-.95),(.16,3.1,.20),'cuoio',.03)
    for y in (1.28,2.22): asse(P,(0,y,-.95),(3.5,.10,.62),'cuoio',.03)
    for i,x in enumerate((-1.05,0,1.05)): 
        c=tornio([(.26,-.36),(.33,-.18),(.35,0),(.33,.18),(.26,.36)],16,asse='z'); P.add((rumore(c,.01,5,i)[0]+np.array((x,1.70,-.90)),c[1]),'cuoio2')
        for z in (-.24,.24): P.add(toro((x,1.70,-.90+z),.315,.022,'z',18,5),'acciaio2'); 
        P.add(tubo([(x,1.50,-.54),(x,1.50,-.42),(x,1.44,-.40)],[.026,.026,.020],7),'oro')
    for i in range(9): x=-1.45+i*.36; c=('stoffa2','stoffa','iride','stoffa3')[i%4]; P.add(tornio([(.075,0),(.08,.03),(.08,.24),(.03,.34),(.03,.46),(.038,.47)],12,(x,2.27,-.90)),c); P.add(tornio([(.028,0),(.024,.05)],8,(x,2.74,-.90)),'cuoio2',ol=False)
    for x in (-1.2,-.9,.95): P.add(tornio([(.07,0),(.08,.03),(.07,.17),(.078,.19)],12,(x,1.08,.12)),'cuoio2'); P.add(toro((x+.10,1.17,.12),.045,.012,'z',10,5),'cuoio',ol=False)
    P.add(tornio([(.05,0),(.055,.02),(.045,.20),(.01,.21)],10,(.35,1.08,.10)),'lana'); P.add(sfera((.35,1.34,.10),(.024,.052,.024),7,5),'gemma',ol=False); return P,9000
def dispensa():
    """prosciutti, agli e pentole appesi a una trave"""
    P=Pezzo('dispensa'); asse(P,(0,0,0),(3.2,.18,.18),'cuoio',.03,am=.02)
    for i,x in enumerate((-1.3,-.82,-.35,.15,.66,1.2)):
        P.add(tubo([(x,-.05,0),(x,-.36,0)],[.012]*2,5),'osso',ol=False)
        if i in(0,4): P.add(rumore(scolpisci([sfera((x,-.68,0),(.16,.24,.13)),sfera((x,-.48,0),(.07,.14,.06))],.03,360,3),.012,5),'bocca'); P.add(tubo([(x,-.44,0),(x,-.34,0)],[.03,.035],7),'osso')
        elif i in(1,5):
            for k in range(8): a=k*2.4; P.add(sfera((x+math.sin(a)*.07,-.42-k*.065,math.cos(a)*.06),(.055,.05,.055),8,5),'lana')
        elif i==2: P.add(tornio([(.14,-.62),(.17,-.60),(.18,-.46),(.165,-.46),(.15,-.58),(.01,-.59)],16,(x,0,0)),'oro'); P.add(toro((x,-.42,0),.15,.012,'z',12,4),'oro',ol=False)
        else:
            for k in range(5): P.add(tubo([(x,-.36,0),(x+.10*math.sin(k*1.3),-.60,.06*math.cos(k*1.3)),(x+.16*math.sin(k*1.3),-.78,.10*math.cos(k*1.3))],[.012,.03,.006],5,7,flat=.4),'stoffa2',ol=False)
    return P,3200
TAVERNA=dict(pentolone=pentolone,tavola=tavola,sgabello=sgabello,bancobar=bancobar,dispensa=dispensa)
# ================================================================ ACCAMPAMENTO
def tenda():
    P=Pezzo('tenda'); 
    for k,(z,o) in enumerate(((0,0),)):
        for s in (-1,1):
            G=[]
            for i in range(11):
                t=i/10; r=[]
                for j in range(9): u=j/8; r.append((s*(1.55*(1-t)**1.12+.02),2.28*t-.0+.03*math.sin(u*9+t*4)-.10*math.sin(PI*u)*math.sin(PI*t),lerp(-1.15,1.05,u)+.05*math.sin(t*7)))
                G.append(r)
            W,F=griglia(np.array(G)); n=len(W)
            for q,c in (([f for i,f in enumerate(F) if (i%8)//2%2==0],'stoffa3'),([f for i,f in enumerate(F) if (i%8)//2%2==1],'lana')): idx=sorted({v for f in q for v in f}); m={v:t for t,v in enumerate(idx)}; P.p.append((np.vstack([W[idx],W[idx]-np.array((s*.05,.03,0))]),[tuple(m[v] for v in f) for f in q]+[tuple(m[v]+len(idx) for v in f)[::-1] for f in q],SI[c],True,None,40))
    P.add(piastra([(-1.5,0),(1.5,0),(0,2.2)],.03,0,'xy'),'scuro',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,-1.12)),)+P.p[-1][1:]
    for s in (-1,1): P.add(piastra([(s*1.45,0),(s*.62,0),(s*.05,2.10),(s*.10,2.15)][::s],.05,.01,'xy',bomb=.05),'stoffa3'); P.p[-1]=(P.p[-1][0]+np.array((0,0,1.02)),)+P.p[-1][1:]; P.add(tubo([(s*.06,2.20,1.0),(s*1.95,.02,1.35)],[.012]*2,5),'osso',ol=False); P.add(tubo([(s*1.92,.16,1.33),(s*1.98,-.02,1.37)],[.03,.02],6),'cuoio')
    for z in (-1.1,1.02): P.add(tubo([(0,0,z),(0,2.42,z)],[.04,.035],7),'cuoio'); P.add(sfera((0,2.46,z),.06,8,6),'oro')
    P.add(tubo([(0,2.27,-1.2),(0,2.27,1.1)],[.035]*2,7),'cuoio'); P.add(rumore(scatola((0,.06,.1),(1.9,.10,1.9),.04,2),.02,3),'stoffa'); return P,4200
def falo():
    P=Pezzo('falo'); n=11
    for i in range(n): a=TAU*i/n; P.add(rumore(sfera((math.sin(a)*.62,.11,math.cos(a)*.58),(.17,.14,.15),9,6),.035,5,i),'pelo' if i%3 else 'capelli')
    P.add(tornio([(.58,.03),(.01,.05)],16),'scuro',ol=False)
    for i in range(6): a=TAU*i/6; ceppo(P,(math.sin(a)*.44,.09,math.cos(a)*.42),(math.sin(a)*.06,.46,math.cos(a)*.06),.062,s=i)
    for i in range(16): a=i*2.4; P.add(rumore(sfera((math.sin(a)*.32*(i%4)/3,.10,math.cos(a)*.32*(i%4)/3),.06,7,5),.02,7,i),'gemma' if i%2 else 'scuro',ol=False)
    return P,3600
def tronco():
    P=Pezzo('tronco'); ceppo(P,(-.95,.24,0),(.95,.25,.03),.245,s=3); P.add(tubo([(-.40,.40,.10),(-.52,.60,.18)],[.06,.045],7),'cuoio'); 
    for i in range(5): P.add((lambda p:(p[0]*np.array((1,.4,1))+np.array((-.6+i*.32,.46,-.08+.06*(i%2))),p[1]))(sfera((0,0,0),.13,8,5)),'stoffa2',ol=False)
    P.add(rumore(stoffa_piega(.12,.72,.08,.50,.24,.015,2,.04),.01,5),'stoffa'); P.add(rumore(scatola((.42,.50,.0),(.60,.04,.50),.015,2),.02,4),'stoffa'); return P,2000
def zaino():
    P=Pezzo('zaino'); P.add(rumore(scatola((0,.34,0),(.56,.64,.36),.13,3),.02,4),'cuoio2'); P.add(rumore(scatola((0,.62,.05),(.58,.18,.40),.08,3),.015,4,2),'cuoio'); P.add(rumore(scatola((0,.26,.22),(.36,.28,.14),.06,3),.01,4,3),'cuoio')
    for s in (-1,1): P.add(B((s*.14,.46,.255),(.05,.40,.02),.006),'cuoio'); P.add(B((s*.14,.40,.27),(.07,.06,.02),.008),'oro',ol=False)
    P.add(tubo([(-.36,.80,0),(.36,.80,0)],[.125]*2,12),'stoffa2'); 
    for s in (-1,1): P.add(toro((s*.18,.80,0),.13,.014,'x',14,4),'cuoio',ol=False)
    P.add(tubo([(.32,.60,.10),(.36,.20,.12)],[.02,.02],6),'osso',ol=False); P.add(tornio([(.07,0),(.09,.06),(.06,.14),(.03,.16)],12,(.36,.06,.12)),'acciaio'); return P,1800
def giaciglio():
    P=Pezzo('giaciglio'); P.add(rumore(scatola((0,.10,0),(2.5,.20,1.10),.09,3),.03,3),'stoffa2'); P.add(rumore(scatola((.28,.20,.02),(1.75,.14,1.12),.06,3),.035,3,4),'stoffa'); P.add(rumore(scatola((-.55,.28,.02),(.18,.08,1.14),.035,2),.015,4),'lana'); P.add(muovi(rumore(scatola((0,0,0),(.46,.20,.72),.09,3),.02,4),euler(0,0,.12),(-.96,.28,0)),'lana')
    P.add(rumore(scatola((0,.02,0),(2.8,.04,1.36),.015,2),.02,3),'cuoio2'); return P,2400
def rovina():
    P=Pezzo('rovina'); 
    for i in range(5): P.add(rumore(tornio([(.34,0),(.35,.04),(.35,.40),(.34,.44)],14),.018,4,i)if 0 else muovi(rumore(tornio([(.34,0),(.355,.04),(.355,.40),(.34,.44)],14),.018,4,i),euler(.02*math.sin(i*3),i*.3,.02*math.cos(i*2)),(0,.30+i*.45,0)),'pelo' if i%2 else 'capelli')
    pietra(P,(0,.15,0),(1.05,.30,1.05),'capelli',.03); P.add(rumore(tornio([(.35,0),(.32,.12),(.18,.22),(.02,.16)],12,(0,2.54,0)),.05,5,9),'pelo'); P.add(muovi(rumore(tornio([(.33,-.3),(.34,0),(.33,.3)],14,asse='x'),.03,4,3),euler(0,.5,0),(1.15,.33,.35)),'pelo'); pietra(P,(.62,.12,.72),(.40,.24,.34),'pelo',.04,R=euler(.2,.6,.1)); pietra(P,(-.80,.10,.45),(.34,.20,.30),'capelli',.04,R=euler(0,.3,.2))
    for i in range(16): t=i/15; a=t*7; chioma(P,(math.sin(a)*.38,.25+t*2.1,math.cos(a)*.38),.12+.03*(i%3),2,'stoffa2',i,70)
    return P,4200
def stendardo():
    P=Pezzo('stendardo'); P.add(rumore(tubo([(0,0,0),(.02,3.3,0)],[.05,.04],8,8),.01,3),'cuoio'); P.add(tornio([(.02,0),(.07,.06),(.05,.12),(.005,.30)],10,(.02,3.3,0)),'oro'); P.add(tubo([(-.08,3.0,.03),(1.0,3.02,.03)],[.026]*2,7),'cuoio'); P.add(stoffa_piega(.04,.96,1.35,3.0,.05,.04,3,.03,12),'stoffa'); P.add(muovi(tornio([(.20,0),(.20,.015),(.01,.02)],18,asse='z'),None,(.50,2.25,.10)),'oro',ol=False)
    for i in range(3): a=TAU*i/3; pietra(P,(math.sin(a)*.20,.08,math.cos(a)*.20),(.24,.18,.22),'pelo',.03)
    return P,1800
CAMPO=dict(tenda=tenda,falo=falo,tronco=tronco,zaino=zaino,giaciglio=giaciglio,rovina=rovina,stendardo=stendardo)
PAL_RIFUGIO=dict(stoffa2=0x4a7a4e); PAL_GIARDINO=dict(stoffa2=0x58a052,capelli=0x3a7a48,bocca=0xff9ab8,gemma=0xa8e8ff,iride=0x4aa8d8,pelo=0x8a8794); PAL_TAVERNA=dict(bocca=0xc86a5a); PAL_CAMPO=dict(stoffa3=0xc98a3a,stoffa2=0x5a7a42)
# ================================================================ BARILE ESPLOSIVO E SCOPPIO
def barile():
    """barile rosso panciuto: doghe, cerchi di ferro, teschio d'avviso, miccia arrotolata sul coperchio"""
    P=Pezzo('barile'); n=14; pro=[(.36,.02),(.43,.22),(.47,.48),(.43,.76),(.36,.98)]
    for i in range(n):
        a=TAU*i/n; w=TAU/n*.5*.94; G=[]
        for k in range(9):
            t=k/8*(len(pro)-1); j=min(len(pro)-2,int(t)); f=t-j; f=f*f*(3-2*f); r=lerp(pro[j][0],pro[j+1][0],f); y=lerp(pro[j][1],pro[j+1][1],t-j); riga=[]
            for da,dr in ((-w,-.05),(-w,.0),(-w*.55,.016),(w*.55,.016),(w,.0),(w,-.05)): riga.append((math.sin(a+da)*(r+dr),y+.012*math.sin(i*2.7),math.cos(a+da)*(r+dr)))
            G.append(riga)
        W,F=griglia(np.array(G)); F=list(F); F.append(tuple(range(6))); F.append(tuple(8*6+q for q in range(6))[::-1]); P.add(rumore((W,F),.008,6,i),'stoffa' if i%3 else 'bocca')
    P.add(tornio([(.335,.93),(.01,.94)],20),'cuoio',ol=False); P.add(tornio([(.335,.07),(.01,.06)],20),'cuoio',ol=False)
    for y,r in ((.16,.425),(.34,.468),(.64,.468),(.83,.425)): P.add(tornio([(r,y-.038),(r+.022,y-.038),(r+.022,y+.038),(r,y+.038)],28),'acciaio2'); borchie(P,[(math.sin(b)*(r+.022),y,math.cos(b)*(r+.022)) for b in np.linspace(-1.2,1.2,4)],.017,'acciaio')
    # teschio dipinto in rilievo
    T=scolpisci([sfera((0,.53,.475),(.115,.10,.05),14,9),sfera((0,.445,.482),(.068,.045,.04),12,8)],.012,520,3); P.add(T,'osso')
    for s_ in (-1,1): P.add(sfera((s_*.045,.525,.518),(.028,.032,.014),9,6),'scuro',ol=False); P.add(muovi(scatola((0,0,0),(.30,.036,.03),.012,2),euler(0,0,s_*.62),(0,.44,.462)),'osso')
    P.add(piastra([(-.014,.478),(.014,.478),(0,.502)],.02,.002,'xy'),'scuro',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,.515)),)+P.p[-1][1:]
    # tappo e miccia
    P.add(tornio([(.10,.94),(.11,.97),(.085,1.02),(.05,1.03)],14),'oro'); P.add(tubo([(0,1.0,0),(.03,1.10,.01),(.11,1.16,.03),(.17,1.12,.06),(.15,1.05,.10),(.20,1.16,.10),(.24,1.27,.08)],[.022]*7,7,30),'lana')
    return P,4200
def doga():
    P=Pezzo('doga'); G=[]
    for k in range(7):
        t=k/6-.5; z=-.10*(t*2)**2; G.append([(-.07,t*.86,z-.02),(-.07,t*.86,z+.02),(.07,t*.86,z+.02),(.07,t*.86,z-.02)])
    W,F=griglia(np.array(G),True); F=list(F)+[(0,1,2,3),(27,26,25,24)]; P.add(rumore((W,F),.02,6,3),'stoffa'); P.add(scatola((0,.18,-.005),(.155,.05,.055),.008,1),'scuro'); return P,180
def doga2():
    """doga spezzata, con la punta scheggiata"""
    P=Pezzo('doga2'); P.add(piastra([(-.08,-.26),(.08,-.26),(.08,.10),(.035,.02),(.02,.28),(-.03,.08),(-.08,.18)],.045,.006,'xy'),'stoffa'); P.add(piastra([(-.078,.02),(.078,.02),(.08,.08),(.035,.0),(.02,.26),(-.03,.07),(-.078,.16)],.052,.002,'xy'),'cuoio2',ol=False); return P,160
def cerchio():
    P=Pezzo('cerchio'); P.add(toro((0,0,0),.40,.032,'z',24,5,arco=TAU*.86,flat=1),'acciaio2'); return P,260
def nuvola(nome='nuvola',seme=1,n=11):
    """sbuffo di fuoco: un ciuffo di bolle fuse tra loro"""
    P=Pezzo(nome); r=random.Random(seme); L=[sfera((0,0,0),.62,16,10)]
    for i in range(n): y=1-2*(i+.5)/n; a=i*2.39996+seme; q=math.sqrt(1-y*y); d=r.uniform(.46,.62); L.append(sfera((math.cos(a)*q*d,y*d*.95,math.sin(a)*q*d),r.uniform(.30,.46),12,8))
    P.add(scolpisci(L,.05,620,3),'bianco'); return P,620
def nuvola2(): return nuvola('nuvola2',7,8)
def lingua():
    """lingua di fuoco ricurva, punta in alto"""
    P=Pezzo('lingua'); P.add(rumore(tubo([(0,0,0),(.05,.35,0),(-.04,.75,.03),(.08,1.15,.0),(.02,1.5,.02)],[.20,.27,.20,.10,.004],9,12),.05,4,2),'bianco'); return P,260
SCOPPIO=dict(barile=barile,doga=doga,doga2=doga2,cerchio=cerchio,nuvola=nuvola,nuvola2=nuvola2,lingua=lingua); PAL_SCOPPIO=dict(stoffa=0xc2342a,bocca=0xa8281f,oro=0xe8b23a)
# ================================================================ AVVENIMENTI DEI PIANI
def clessidra():
    """telaio della clessidra gigante (i vetri e la sabbia li fa il gioco): base e tetto di pietra, quattro colonne tornite, teste di leone d'oro"""
    P=Pezzo('clessidra')
    for y,v in ((0,1),(4.2,-1)):
        P.add(rumore(tornio([(1.42,y),(1.42,y+v*.16),(1.30,y+v*.20),(1.30,y+v*.34),(1.36,y+v*.38),(1.36,y+v*.46),(.02,y+v*.46)] if v>0 else [(.02,y+v*.46),(1.36,y+v*.46),(1.36,y+v*.38),(1.30,y+v*.34),(1.30,y+v*.20),(1.42,y+v*.16),(1.42,y)],30),.012,4),'cuoio')
        P.add(tornio([(1.37,y+v*.23-.035),(1.40,y+v*.23),(1.37,y+v*.23+.035)],30),'oro')
        for k in range(8): a=TAU*k/8; P.add(muovi(sfera((0,0,0),(.07,.07,.04),8,5),base((math.sin(a),0,math.cos(a))),(math.sin(a)*1.40,y+v*.08,math.cos(a)*1.40)),'gemma' if k%2==0 else 'oro',ol=False)
    for k in range(4):
        a=TAU*k/4+PI/4; c=(math.sin(a)*1.14,0,math.cos(a)*1.14); pr=[(.13,.44),(.13,.56),(.08,.62),(.10,.9),(.075,1.3),(.11,1.75),(.06,1.95),(.14,2.1),(.06,2.25),(.11,2.45),(.075,2.9),(.10,3.3),(.08,3.58),(.13,3.64),(.13,3.76)]
        P.add(tornio(pr,12,c),'cuoio2'); P.add(toro((c[0],2.1,c[2]),.13,.028,'y',14,5),'oro',ol=False)
    P.add(tornio([(.20,2.02),(.24,2.06),(.24,2.14),(.20,2.18)],18),'oro'); return P,5200
def l_corpo():
    """ladro folletto: corpo tozzo, gilet, cintura con borchia"""
    P=Pezzo('l_corpo'); P.add(scolpisci([sfera((0,.62,0),(.25,.23,.21)),sfera((0,.88,-.01),(.24,.22,.19)),sfera((0,1.04,0),(.15,.10,.13)),sfera((-.20,1.0,0),.085),sfera((.20,1.0,0),.085)],.02,700,3),'stoffa2')
    P.add(scolpisci([sfera((-.13,.86,.05),(.15,.25,.18)),sfera((.13,.86,.05),(.15,.25,.18)),sfera((0,.86,-.06),(.25,.25,.17))],.02,700,2),'stoffa'); P.add(sfera((0,.86,.165),(.075,.17,.05),10,7),'lana',ol=False)
    P.add(tornio([(.235,.60),(.262,.62),(.262,.70),(.24,.72)],20,sz=.86),'cuoio'); P.add(scatola((0,.66,.222),(.11,.10,.03),.012,1),'oro'); P.add(tubo([(-.20,1.05,.10),(0,.98,.19),(.20,1.05,.10),(.16,1.08,-.10),(-.16,1.08,-.10)],[.045]*5,8,20,chiuso=True),'bocca')
    P.add(scatola((-.22,.60,.10),(.10,.14,.10),.03,2),'cuoio2'); return P,2300
def l_testa():
    """testa: muso a punta, orecchione, mascherina nera, ghigno, cappuccio"""
    P=Pezzo('l_testa'); P.add(scolpisci([sfera((0,.16,0),(.21,.19,.19),16,10),sfera((0,.08,.10),(.13,.09,.12)),sfera((0,.13,.24),(.05,.045,.10)),sfera((-.10,.10,.11),(.06,.05,.05)),sfera((.10,.10,.11),(.06,.05,.05))],.015,800,3),'stoffa2')
    for s_ in (-1,1):
        P.add(rumore(tubo([(s_*.16,.17,-.02),(s_*.34,.24,-.05),(s_*.54,.35,-.10)],[.085,.065,.006],8,10,flat=.42,su=(0,.4,1)),.006,9),'stoffa2'); P.add(tubo([(s_*.20,.185,.015),(s_*.34,.245,-.005),(s_*.46,.31,-.05)],[.035,.030,.004],6,8,flat=.3,su=(0,.4,1)),'bocca',ol=False)
        P.add(sfera((s_*.082,.185,.172),(.050,.044,.026),10,7),'bianco',ol=False); P.add(sfera((s_*.074,.180,.196),(.018,.022,.010),8,5),'scuro',ol=False); P.add(toro((s_*.43,.265,-.05),.035,.010,'x',12,4),'oro',ol=False)
    P.add(scolpisci([sfera((-.085,.19,.10),(.105,.066,.085)),sfera((.085,.19,.10),(.105,.066,.085)),sfera((0,.195,.0),(.222,.045,.20))],.014,460,2),'scuro')
    P.add(tubo([(-.10,.055,.195),(-.04,.030,.225),(.05,.032,.225),(.115,.075,.185)],[.010,.016,.016,.006],6,10),'scuro',ol=False)
    for x in (-.055,-.015,.028,.066): P.add(piastra([(x-.014,.050),(x+.014,.050),(x,.018)],.012,.002,'xy'),'bianco',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,.226)),)+P.p[-1][1:]
    P.add(scolpisci([sfera((0,.24,-.05),(.215,.17,.19)),sfera((0,.36,-.14),(.11,.10,.12)),sfera((0,.42,-.26),(.055,.055,.09))],.016,560,3),'stoffa'); P.add(tubo([(-.20,.22,.06),(0,.30,.145),(.20,.22,.06)],[.026]*3,7,12),'stoffa3'); P.add(sfera((0,.44,-.36),.05,9,6),'oro'); return P,3000
def l_braccio():
    """braccio dalla spalla in giù, mano a tre dita"""
    P=Pezzo('l_braccio'); P.add(tubo([(0,.02,0),(0,-.14,0),(0,-.26,.015)],[.070,.058,.048],9),'lana'); P.add(tubo([(0,-.24,.01),(0,-.38,.03)],[.044,.040],8),'stoffa2'); P.add(toro((0,-.245,.012),.052,.016,'y',12,5),'cuoio',ol=False)
    P.add(sfera((0,-.43,.035),(.060,.062,.052),9,7),'stoffa2')
    for x in (-.035,0,.035): P.add(tubo([(x,-.46,.04),(x*1.3,-.52,.06),(x*1.1,-.545,.09)],[.021,.019,.010],6),'stoffa2')
    return P,700
def l_gamba():
    P=Pezzo('l_gamba'); P.add(tubo([(0,.03,0),(0,-.16,.015),(0,-.30,0)],[.092,.070,.054],9),'cuoio2'); P.add(tubo([(0,-.28,0),(0,-.40,0)],[.062,.066],9),'cuoio'); P.add(toro((0,-.29,0),.066,.018,'y',12,5),'lana',ol=False)
    P.add(scolpisci([sfera((0,-.43,.02),(.075,.060,.09)),sfera((0,-.45,.13),(.066,.045,.10)),sfera((0,-.41,.23),(.034,.034,.045))],.014,280,2),'cuoio'); P.add(sfera((0,-.375,.262),.024,7,5),'oro',ol=False); return P,800
def sacco():
    """il sacco del bottino: origine alla bocca legata, pende in giù e dietro"""
    P=Pezzo('sacco'); P.add(rumore(scolpisci([sfera((0,-.46,0),(.44,.42,.40),16,10),sfera((.10,-.62,.06),(.34,.26,.32)),sfera((-.12,-.58,-.06),(.33,.26,.32)),sfera((0,-.10,0),(.17,.16,.16))],.03,900,3),.03,4),'osso')
    P.add(tornio([(.11,-.01),(.10,.03),(.17,.12),(.21,.16),(.15,.15),(.06,.05)],14),'osso'); P.add(toro((0,.0,0),.115,.028,'y',16,6),'cuoio'); P.add(tubo([(.10,0,.05),(.16,-.10,.10),(.13,-.20,.15)],[.018,.016,.010],6),'cuoio')
    P.add(muovi(rumore(scatola((0,0,0),(.20,.18,.03),.012,2),.01,5),euler(.15,.35,.1),(.20,-.50,.385)),'cuoio2',ol=False)
    for x,y,z in ((.0,.14,.02),(.07,.15,-.03),(-.07,.13,-.02),(.02,.17,-.07),(-.03,.16,.07)): P.add(muovi(tornio([(.055,-.011),(.06,0),(.055,.011)],14),euler(x*9,0,z*9),(x,y,z)),'oro')
    P.add(gemma_((.05,.20,.05),(.040,.045,.040),6),'gemma',ol=False); return P,2000
def moneta():
    P=Pezzo('moneta'); P.add(tornio([(.10,-.018),(.112,-.010),(.112,.010),(.10,.018)],18,asse='z'),'oro'); P.add(toro((0,0,.018),.074,.008,'z',16,4),'stoffa3',ol=False); P.add(piastra([(0,.045),(.035,0),(0,-.045),(-.035,0)],.046,.002,'xy'),'stoffa3',ol=False); return P,260
def totem():
    """totem maledetto: teschi impilati su pietra nera, corna, catene e occhi accesi"""
    P=Pezzo('totem'); pietra(P,(0,.14,0),(1.35,.28,1.15),'capelli',.03); pietra(P,(0,.38,0),(1.02,.24,.88),'pelo',.03)
    for k,(y,r) in enumerate(((.92,.46),(1.72,.40),(2.46,.36))):
        P.add(rumore(scolpisci([sfera((0,y+.06,0),(r,r*.86,r*.86),16,10),sfera((0,y-r*.62,r*.22),(r*.60,r*.36,r*.56)),sfera((-r*.62,y-r*.18,r*.42),(r*.26,r*.22,r*.22)),sfera((r*.62,y-r*.18,r*.42),(r*.26,r*.22,r*.22))],.03,760,2),.02,5,k),'osso' if k!=1 else 'lana')
        for s_ in (-1,1): P.add(muovi(sfera((0,0,0),(r*.25,r*.27,r*.16),10,7),euler(0,s_*.4,s_*.18),(s_*r*.40,y+.04,r*.74)),'scuro',ol=False); P.add(sfera((s_*r*.40,y+.03,r*.83),(r*.11,r*.12,r*.07),8,5),'gemma',ol=False)
        P.add(piastra([(-r*.10,y-r*.34),(r*.10,y-r*.34),(0,y-r*.12)],.06,.004,'xy'),'scuro',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,r*.88)),)+P.p[-1][1:]
        for i in range(5): x=(i-2)*r*.20; P.add(scatola((x,y-r*.72,r*.72),(r*.15,r*.24,.05),.012,1),'bianco',ol=False)
    for s_ in (-1,1): P.add(rumore(tubo([(s_*.26,2.62,0),(s_*.62,2.78,-.02),(s_*.84,3.14,.04),(s_*.72,3.46,.10)],[.13,.11,.07,.008],9,16),.012,7),'cuoio'); P.add(toro((s_*.48,2.72,-.01),.12,.03,'x',14,6),'oro')
    P.add(muovi(gemma_((0,0,0),(.15,.19,.10),6),None,(0,2.86,.24)),'gemma'); P.add(tornio([(.19,2.72),(.21,2.76),(.19,2.80)],16),'oro',ol=False)
    for a0 in (0,2.4): 
        for i in range(17): a=a0+i*.42; y=.62+i*.10; r=.50-.005*i; P.add(muovi(toro((0,0,0),.066,.018,'z' if i%2 else 'x',9,4,sx=1.25),euler(0,a,.3),(math.sin(a)*r,y,math.cos(a)*r*.92)),'acciaio2',ol=False)
    return P,7200
def meteorite():
    """cuore di meteora: roccia nera spaccata, lava nelle crepe, cristalli"""
    P=Pezzo('meteorite'); P.add(sfera((0,.62,0),(.80,.70,.72),18,12),'gemma',ol=False)
    for i in range(34): y=1-2*(i+.5)/34; a=i*2.39996; q=math.sqrt(1-y*y); n=np.array((math.cos(a)*q,y,math.sin(a)*q)); c=n*np.array((.80,.70,.72))+np.array((0,.62,0)); P.add(muovi(rumore(scatola((0,0,0),(.36,.36,.26),.07,2),.06,4,i),base(tuple(n))@euler(0,0,a),tuple(c)),'capelli' if i%4 else 'pelo')
    for x,y,z,h in ((.3,1.22,.2,.5),(-.25,1.30,.05,.62),(.02,1.32,-.2,.42),(-.5,1.05,.3,.36)): d=np.array((x,y-.62,z)); d/=np.linalg.norm(d); P.add(muovi(tornio([(.02,0),(.085,.05),(.075,h*.7),(.004,h)],6),base(tuple(d))@euler(PI/2),(x*.9,y-.06,z*.9)),'iride')
    return P,5200
def bracierone():
    """braciere alto di ferro e pietra, da accendere"""
    P=Pezzo('bracierone'); pietra(P,(0,.08,0),(.74,.16,.74),'capelli',.02); P.add(tornio([(.12,.16),(.15,.22),(.08,.32),(.07,.72),(.13,.80),(.10,.86)],14),'acciaio2'); P.add(rumore(tornio([(.10,.84),(.34,.94),(.48,1.14),(.52,1.24),(.48,1.27),(.43,1.16),(.05,1.04)],20),.008,5),'acciaio2'); P.add(tornio([(.50,1.10),(.535,1.13),(.50,1.16)],20),'oro',ol=False)
    for k in range(6): a=TAU*k/6; P.add(tubo([(math.sin(a)*.49,1.20,math.cos(a)*.49),(math.sin(a)*.58,1.34,math.cos(a)*.58),(math.sin(a)*.54,1.50,math.cos(a)*.54)],[.034,.028,.004],7),'acciaio')
    for i in range(9): a=i*2.4; r=.30*(i%3)/2; P.add(rumore(sfera((math.sin(a)*r,1.17,math.cos(a)*r),.10,7,5),.03,7,i),'scuro',ol=False)
    for k in range(3): a=TAU*k/3; P.add(tubo([(math.sin(a)*.09,.40,math.cos(a)*.09),(math.sin(a)*.24,.22,math.cos(a)*.24),(math.sin(a)*.30,.16,math.cos(a)*.30)],[.035,.03,.04],7),'acciaio')
    return P,2600
def gabbiabase():
    P=Pezzo('gabbiabase'); P.add(rumore(tornio([(1.14,0),(1.16,.10),(1.08,.14),(1.08,.22),(.02,.22)],26),.01,5),'cuoio'); P.add(tornio([(1.10,.14),(1.13,.18),(1.10,.22)],26),'acciaio2',ol=False); borchie(P,[(math.sin(a)*1.16,.06,math.cos(a)*1.16) for a in np.linspace(0,TAU,13)[:-1]],.045,'acciaio')
    for i in range(14): a=i*2.4; P.add(tubo([(math.sin(a)*.2,.23,math.cos(a)*.2),(math.sin(a)*.8,.25,math.cos(a+.3)*.8)],[.018,.010],5),'stoffa3',ol=False)
    return P,1500
def gabbiatetto():
    P=Pezzo('gabbiatetto'); P.add(tornio([(.02,.02),(1.06,.0),(1.12,.05),(1.12,.14),(1.04,.18),(.60,.46),(.22,.62),(.16,.66),(.02,.68)],26),'acciaio2'); P.add(tornio([(1.09,.07),(1.14,.10),(1.09,.13)],26),'oro',ol=False); P.add(toro((0,.84,0),.17,.045,'z',18,7),'acciaio')
    for k in range(8): a=TAU*k/8; P.add(tubo([(math.sin(a)*1.10,.10,math.cos(a)*1.10),(math.sin(a)*1.22,.22,math.cos(a)*1.22),(math.sin(a)*1.16,.36,math.cos(a)*1.16)],[.05,.035,.004],7),'acciaio')
    return P,1700
def sbarra():
    P=Pezzo('sbarra'); P.add(rumore(tubo([(0,0,0),(0,1.2,0),(0,2.4,0)],[.052,.046,.052],8,6),.006,4),'acciaio2'); P.add(tornio([(.05,1.14),(.085,1.2),(.05,1.26)],10),'acciaio',ol=False); return P,170
def corona():
    P=Pezzo('corona'); P.add(tornio([(.25,0),(.27,.03),(.27,.10),(.25,.13),(.23,.10),(.23,.03)],22),'oro')
    for k in range(6): a=TAU*k/6; P.add(muovi(piastra([(-.075,0),(.075,0),(0,.20)],.03,.004,'xy'),base((math.sin(a),0,math.cos(a))),(math.sin(a)*.25,.10,math.cos(a)*.25)),'oro'); P.add(sfera((math.sin(a)*.25,.315,math.cos(a)*.25),.028,7,5),'gemma',ol=False); P.add(muovi(gemma_((0,0,0),(.028,.03,.016),6),base((math.sin(a+.5),0,math.cos(a+.5))),(math.sin(a+.5)*.272,.065,math.cos(a+.5)*.272)),'gemma',ol=False)
    return P,1100
EVENTI=dict(clessidra=clessidra,l_corpo=l_corpo,l_testa=l_testa,l_braccio=l_braccio,l_gamba=l_gamba,sacco=sacco,moneta=moneta,totem=totem,meteorite=meteorite,bracierone=bracierone,gabbiabase=gabbiabase,gabbiatetto=gabbiatetto,sbarra=sbarra,corona=corona)
PAL_EVENTI=dict(stoffa2=0x6fa04a,stoffa=0x6a3a7c,bocca=0xc85a6a,osso=0xd8c49a,iride=0xffb04a)
PAL=dict(cuoio=0x5a3a22,cuoio2=0x8f6036,pelo=0x716c7a,capelli=0x4e4a58,lana=0xefe2c4,osso=0xe9d9b2,stoffa=0xa8323a,stoffa2=0x3f7a4a,stoffa3=0xd9a441,iride=0x3a6ea8,bocca=0xd07a86,pelle=0xd9915a,acciaio=0x9aa4b4,acciaio2=0x4c5262,oro=0xd9a441,scuro=0x17131a,bianco=0xf4f0e4,gemma=0xffa03a)

from famigli import FAMIGLI,PAL_FAMIGLI   # le creaturine che seguono gli eroi
from ferro import FERRO,PAL_FERRO,AUTOMI,PAL_AUTOMI   # la Torre di Ferro
from cantina import CANTINA,PAL_CANTINA   # il seminterrato medievale
from cantine import CANTINE,PAL_CANTINE   # le Cantine, piani 1-10
from zone_a import Z_ARMERIA,PAL_Z_ARMERIA,Z_BIBLIOTECA,PAL_Z_BIBLIOTECA,Z_SERRA,PAL_Z_SERRA   # piani 11-40
from zone_b import Z_CRIPTA,PAL_Z_CRIPTA,Z_FUCINA,PAL_Z_FUCINA,Z_GHIACCIO,PAL_Z_GHIACCIO   # piani 41-70
from zone_c import Z_OSSERVA,PAL_Z_OSSERVA,Z_TRONO,PAL_Z_TRONO,Z_VETTA,PAL_Z_VETTA   # piani 71-100
from feste import FESTE,PAL_FESTE   # feste del calendario
from ruota import RUOTA,PAL_RUOTA   # la ruota della fortuna del seminterrato
from sigillo import SIGILLO,PAL_SIGILLO   # l'altare del Sigillo, nei santuari
from luoghi import CAV as L_CAVALIERE,PAL_CAV as PAL_L_CAVALIERE,SAM as L_SAMURAI,PAL_SAM as PAL_L_SAMURAI,NEG as L_NEGROMANTE,PAL_NEG as PAL_L_NEGROMANTE   # sfondi del piedistallo
import stanze as _sz   # le stanze private dietro all'armadio
for _k,_v in (('CAVALIERE','CAV'),('ASSASSINO','ASS'),('MAGO','MAG')): globals()['S_'+_k]=getattr(_sz,_v); globals()['PAL_S_'+_k]=getattr(_sz,'PAL_'+_v)
import stanze2 as _s2   # le altre dodici stanze
for _k,_v in (('BERSERKER','BER'),('LANCIERE','LAN'),('ARCIERE','ARC'),('MONACO','MON'),('DRUIDO','DRU'),('CRIOMANTE','GEL'),('TEMPESTA','TEM'),('SAMURAI','SAM'),('NINJA','NIN'),('PALADINO','PALA'),('ASTROMANTE','AST'),('NEGROMANTE','NEG')): globals()['S_'+_k]=getattr(_s2,_v); globals()['PAL_S_'+_k]=getattr(_s2,'PAL_'+_v)
from arene import ARENE,PAL_ARENE   # le arene del PvP
import luoghi2 as _l2   # gli altri dodici
for _k,_v in (('BERSERKER','BER'),('LANCIERE','LAN'),('ARCIERE','ARC'),('ASSASSINO','ASS'),('MONACO','MON'),('DRUIDO','DRU'),('CRIOMANTE','GEL'),('MAGO','FUO'),('TEMPESTA','TEM'),('NINJA','NIN'),('PALADINO','PALA'),('ASTROMANTE','AST')): globals()['L_'+_k]=getattr(_l2,_v); globals()['PAL_L_'+_k]=getattr(_l2,'PAL_'+_v)
