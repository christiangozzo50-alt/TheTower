"""Prima torre: altri cinque modelli per ogni tipo d'arma (numeri da 7 a 11; 5 e 6 sono le esclusive), ognuno in 4 fatture come in armi.py.
python3 armi2.py <cartella> [tipi…]  → armipiu_<tipo>-3.json"""
import sys
from armi import *
def F_(t): return 'acciaio2' if t<2 else 'oro'
def guardia(P,t,y=-.118,l=.17,giu=.03,r=.022):
    P.add(tubo([(0,y-giu,-l),(0,y,-l*.5),(0,y+.004,0),(0,y,l*.5),(0,y-giu,l)],[r*.9,r*.8,r*1.15,r*.8,r*.9],9,18),T(t)); [P.add(sfera((0,y-giu,s*l),r*1.05,9,6),T(t)) for s in (-1,1)]
    P.add(sfera((0,y,0),(.034,.030,.042),12,8),T(t))
    if t>=2: P.due(sfera((.032,y,0),(.011,.019,.019),9,6),'gemma',ol=False)
def lancetta(P,y0,y1,w,sp=.034,slot='acciaio',z=0.): P.add(lama([(z,y0),(z,lerp(y0,y1,.35)),(z,lerp(y0,y1,.7)),(z,y1)],[w*.45,w,w*.72,0],[w*.45,w,w*.72,0],[sp,sp*.95,sp*.7,.004],18,'rombo'),slot)
def ghiera(P,y,r,t,h=.09): P.add(tornio([(r*.95,y+h/2),(r*1.4,y+h*.35),(r*1.2,y),(r*1.45,y-h*.35),(r*.9,y-h/2)],14),T(t) if t else 'acciaio2')
def gem_x(P,y,z,r,x): P.due(muovi(gemma_((0,0,0),(r,r*1.2,r*.6),8),euler(0,PI/2),(x,y,z)),'gemma',ol=False)
def ali_x(P,y,l,t,q=.9,z=.02):
    for s in (-1,1): metti(P,ala(5,1.,strati=1),(euler(PI-q) if s>0 else euler(PI-q)@np.diag([-1,1,1])),(s*.02,y,z),l)
# ================================================================ SPADE
def gladio(t):
    P=Pezzo('Gladio_%d'%t); P.add(lama([(0,-.13),(0,-.45),(0,-.82),(0,-1.10),(0,-1.30)],[.082,.070,.086,.062,0],[.082,.070,.086,.062,0],[.040,.036,.034,.024,.004],28,'sguscio',tacche=vecchia(t)),'acciaio')
    if t>=2: runa(P,[(0,-.24),(0,-.6),(0,-1.0)],.007,.012)
    P.add(sfera((0,-.115,0),(.044,.038,.120),16,9),'cuoio' if t<2 else 'oro'); P.add(toro((0,-.140,0),.098,.010,'y',20,6,sx=.40),T(t) if t else 'acciaio2')
    if t>=3: [P.add(stella((0,-.20-.30*k,0),.030,.013,4,.030,piano='yz'),'oro',ol=False) for k in range(3)]; ali_x(P,-.13,.17,t,.55)
    presa(P,-.085,.100,.031,giri=4); P.add(sfera((0,.140,0),(.044,.044,.044),14,9),T(t) if t else 'cuoio'); P.add(toro((0,.140,0),.045,.007,'y',18,5),'acciaio2'); 
    if t>=2: P.add(sfera((0,.180,0),(.018,.012,.018),8,5),'gemma',ol=False)
    return P
def flamberga(t):
    P=Pezzo('Flamberga_%d'%t); y=np.linspace(-.24,-1.40,40); A=[(0,q) for q in y]+[(0,-1.50)]; w=[.056*(1-.25*i/40) for i in range(40)]
    def f(u,l,r): k=np.sin(u*TAU*6.5)*.020*np.clip((1-u)*6,0,1); return np.maximum(l+k,.001),np.maximum(r-k,.001)
    P.add(lama(A[::4]+[A[-1]],[.056,.056,.055,.054,.052,.050,.048,.044,.036,.022,0],[.056,.056,.055,.054,.052,.050,.048,.044,.036,.022,0],[.036]*8+[.028,.018,.004],72,'rombo',tacche=f),'acciaio')
    P.add(lama([(0,-.12),(0,-.26)],[.046,.036],[.046,.036],[.042,.036],4,'piatta'),'acciaio2' if t<2 else 'oro'); [P.add(tubo([(0,-.215,s*.03),(0,-.235,s*.09),(0,-.285,s*.105)],[.020,.015,.002],7,7,flat=.6,su=(1,0,0)),'acciaio') for s in (-1,1)]
    if t>=2: runa(P,[(0,-.32),(0,-.7),(0,-1.18)],.006,.016)
    guardia(P,t,-.118,.205,.035,.021); 
    if t>=3: [P.add(tubo([(0,-.15,s*.205),(0,-.20,s*.235),(0,-.27,s*.215)],[.018,.014,.002],7,7),'oro') for s in (-1,1)]; [P.add(toro((0,-.125,s*.10),.040,.008,'x',16,5),'oro') for s in (-1,1)]
    presa(P,-.092,.150,.029); pomo(P,.165,.034,t); return P
def scimitarra(t):
    P=Pezzo('Scimitarra_%d'%t); A=[(0,-.13),(.030,-.45),(.030,-.80),(-.045,-1.12),(-.190,-1.38)]; P.add(lama(A,[.042,.046,.066,.090,0],[.034,.036,.040,.036,0],[.030,.028,.025,.019,.004],34,'mono',tacche=vecchia(t)),'acciaio')
    if t>=2: runa(P,[(.030,-.30),(.034,-.62),(.010,-.95),(-.070,-1.20)],.006,.013)
    P.add(tubo([(0,-.112,-.13),(0,-.128,-.06),(0,-.118,0),(0,-.108,.06),(0,-.128,.125)],[.018,.016,.028,.016,.018],9,16),T(t)); [P.add(sfera((0,-.120,s*.130),.024,10,7),T(t)) for s in (-1,1)]
    P.add(tubo([(0,-.115,-.10),(0,-.05,-.145),(0,.06,-.130),(0,.125,-.045)],[.012,.013,.012,.012],8,16),T(t))
    presa(P,-.095,.115,.029,'cuoio' if t<2 else 'stoffa'); P.add(tubo([(0,.11,0),(0,.150,-.004),(0,.170,-.035),(0,.150,-.060)],[.029,.034,.026,.006],10,9),T(t))
    if t>=1: [P.add(tubo([(0,.155,.01),(.012*q,.21,.035),(.018*q,.28,.030)],[.010,.014,.004],6,8),'stoffa') for q in (-1,1)]
    if t>=2: P.due(sfera((.031,-.118,0),(.011,.018,.018),9,6),'gemma',ol=False)
    if t>=3: metti(P,rapace(tri=360,becco='oro',cresta=False,corpo='oro'),euler(PI/2),(0,.175,-.01),.12); [P.add(stella((0,-.36-.24*k,.030),.024,.010,5,.026,piano='yz'),'oro',ol=False) for k in range(3)]
    return P
def claymore(t):
    P=Pezzo('Claymore_%d'%t); P.add(lama([(0,-.12),(0,-.5),(0,-1.0),(0,-1.36),(0,-1.54)],[.072,.072,.068,.058,0],[.072,.072,.068,.058,0],[.044,.040,.034,.026,.004],32,'sguscio',tacche=vecchia(t)),'acciaio')
    P.add(lama([(0,-.12),(0,-.34)],[.055,.030],[.055,.030],[.056,.046],5,'piatta'),'acciaio2' if t<2 else 'oro')
    for s in (-1,1):
        P.add(tubo([(0,-.115,0),(0,-.150,s*.11),(0,-.215,s*.215)],[.030,.022,.019],8,12),T(t)); [P.add(toro((0,-.230+dy,s*(.232+dz)),.021,.0085,'x',12,5),T(t)) for dy,dz in ((0,0),(-.032,.012),(-.010,.034),(.018,.022))]
    if t>=2: runa(P,[(0,-.40),(0,-.8),(0,-1.28)],.0075,.013); gem_x(P,-.125,0,.026,.036)
    if t>=3: [P.add(tubo([(0,-.36,s*.05),(0,-.44,s*.105),(0,-.53,s*.085)],[.020,.015,.002],7,7),'oro') for s in (-1,1)]
    presa(P,-.090,.185,.030); P.add(tornio([(.018,.185),(.052,.205),(.056,.230),(.030,.250),(.018,.262),(0,.268)],16,sx=.7),T(t)); P.add(sfera((0,.262,0),.016,8,6),'gemma' if t>=2 else T(t),ol=False) ; return P
def khopesh(t):
    P=Pezzo('Khopesh_%d'%t); A=[(0,-.12),(0,-.34),(.020,-.54),(.115,-.74),(.120,-.98),(.010,-1.18),(-.130,-1.27)]; P.add(lama(A,[.030,.030,.050,.090,.100,.075,0],[.030,.030,.034,.030,.028,.024,0],[.044,.044,.038,.032,.028,.022,.004],40,'mono',tacche=vecchia(t)),'acciaio')
    P.add(tubo([(0,-.12,0),(0,-.40,0)],[.034,.030],10,4,flat=.8,su=(1,0,0)),'acciaio2' if t<2 else 'oro'); [collare(P,q,.036,.026,T(t) if t else 'acciaio2') for q in (-.20,-.30,-.40)]
    if t>=2: runa(P,[(.030,-.56),(.110,-.76),(.112,-.97),(.020,-1.14)],.007,.016); gem_x(P,-.115,0,.022,.034)
    if t>=3: [P.add(tubo([(0,y,z),(0,y-.01,z+.055),(0,y+.03,z+.095)],[.022,.016,.002],7,6),'oro') for y,z in ((-.70,.115),(-.86,.140),(-1.01,.115))]
    P.add(tubo([(0,-.095,-.075),(0,-.120,0),(0,-.095,.075)],[.018,.028,.018],9,9),T(t)); presa(P,-.090,.115,.030); P.add(tornio([(.028,.110),(.034,.135),(.046,.165),(.040,.178),(0,.180)],14),T(t)); return P
# ================================================================ ASCE
def tomahawk(t):
    P=Pezzo('Tomahawk_%d'%t); r=.036; asta(P,-1.34,.19,r,t); c=-1.16
    P.add(lama([(-.03,c),(-.16,c),(-.30,c-.005),(-.385,c-.01)],[.050,.062,.120,.165],[.050,.062,.105,.130],[.070,.050,.030,.006],16,'piatta',tacche=None),'acciaio'); P.add(tubo([(0,c,.03),(0,c+.01,.14),(0,c+.06,.25)],[.040,.030,.003],8,9),'acciaio'); P.add(scatola((0,c,0),(.100,.165,.110),.022),'acciaio2' if t<1 else T(t))
    for q,(s,l) in enumerate(((.7,.22),(1.15,.27),(1.6,.20))): W,F=foglia_(); P.add(muovi((W,F),euler(0,PI/2,0)@euler(0,0,PI-s*.5+.4),(.0,c+.18+.03*q,.06+.03*q),l),('stoffa','bianco','stoffa2')[q])
    P.add(toro((0,c+.15,0),r*1.25,.014,'y',14,6),'stoffa'); [P.add(sfera((math.sin(a)*r*1.35,c+.125,math.cos(a)*r*1.35),.012,7,5),'gemma' if t>=2 else 'osso',ol=False) for a in (0,1.6,3.1,4.7)]
    if t>=2: gem_x(P,c,0,.030,.052); runa(P,[(-.12,c+.02),(-.24,c+.05),(-.31,c+.10)],.006,.020); runa(P,[(-.12,c-.02),(-.24,c-.05),(-.31,c-.10)],.006,.020)
    if t>=3: [P.add(tubo([(0,c+s*.075,-.05),(0,c+s*.16,-.10),(0,c+s*.20,-.18)],[.022,.017,.002],7,7),'oro') for s in (-1,1)]
    return P
def foglia_(): W,F=lama([(0,.5),(.03,.0),(0,-.75)],[.03,.15,0],[.03,.15,0],[.05,.05,.01],8,'rombo'); return np.c_[W[:,2],-W[:,1],W[:,0]],F
def boia(t):
    P=Pezzo('AsciaDaBoia_%d'%t); r=.040; asta(P,-1.42,.19,r,t); c=-1.12; W,F=piastra([(-.02,c+.09),(-.10,c+.10),(-.22,c+.26),(-.40,c+.30),(-.47,c+.05),(-.46,c-.22),(-.38,c-.31),(-.16,c-.27),(-.09,c-.12),(-.02,c-.10)],.050,.020,'yz'); P.add((W,F),'acciaio2' if t<2 else 'acciaio2'); P.add(lama([(-.385,c+.315),(-.455,c+.05),(-.445,c-.22),(-.365,c-.325)],[.0,.070,.070,.0],[.03,.040,.040,.03],[.030,.036,.036,.030],20,'mono',tacche=vecchia(t)),'acciaio')
    P.add(scatola((0,c,0),(.110,.24,.120),.024),T(t) if t else 'acciaio2'); P.add(scatola((0,c,.10),(.085,.13,.10),.020),'acciaio2'); [P.add(sfera((s*.030,c+y,-.19),.016,8,5),T(t),ol=False) for s in (-1,1) for y in (.09,-.03,-.15)]
    if t>=2: gem_x(P,c,0,.034,.056); runa(P,[(-.28,c+.18),(-.33,c),(-.31,c-.18)],.008,.027)
    if t>=3: metti(P,teschio(tri=380),euler(0,0,0),(0,c+.02,.13),.16); [P.add(tubo([(0,c+s*.13,.02),(0,c+s*.21,.07),(0,c+s*.28,.05)],[.024,.018,.002],7,7),'oro') for s in (-1,1)]
    return P
def asciapicca(t):
    P=Pezzo('AsciaPiccone_%d'%t); r=.037; asta(P,-1.36,.19,r,t); c=-1.18
    P.add(lama([(-.03,c),(-.15,c-.005),(-.27,c-.015),(-.34,c-.02)],[.055,.050,.100,.135],[.055,.045,.085,.115],[.072,.052,.030,.006],14,'piatta'),'acciaio'); P.add(tubo([(0,c,.02),(0,c-.03,.16),(0,c+.01,.32),(0,c+.12,.43)],[.050,.044,.030,.003],6,16,flat=.8,su=(1,0,0)),'acciaio'); P.add(scatola((0,c,0),(.110,.150,.125),.024),T(t) if t else 'acciaio2'); P.add(tubo([(0,-1.28,0),(0,-1.40,0),(0,-1.50,0)],[.032,.024,.003],6,6),F_(t)); collare(P,c+.11,.050,.04,T(t) if t else 'acciaio2')
    if t>=2: gem_x(P,c,0,.030,.056); runa(P,[(.09,c-.020),(.19,c-.022),(.30,c+.015)],.007,.030)
    if t>=3: [P.add(tubo([(0,c-.02+.02*k,.12+.10*k),(0,c-.09+.02*k,.14+.10*k),(0,c-.13+.03*k,.18+.10*k)],[.020,.014,.002],6,5),'oro') for k in range(2)]; [P.add(tubo([(0,c+s*.06,-.09),(0,c+s*.13,-.13),(0,c+s*.17,-.21)],[.018,.014,.002],6,6),'oro') for s in (-1,1)]
    return P
def bardica(t):
    P=Pezzo('Bardica_%d'%t); r=.037; asta(P,-1.34,.19,r,t); A=[(-.045,-.72),(-.190,-.86),(-.250,-1.10),(-.215,-1.36),(-.080,-1.60)]; P.add(lama(A,[.030,.085,.095,.085,0],[.060,.120,.150,.110,0],[.030,.036,.036,.030,.004],32,'mono',tacche=vecchia(t)),'acciaio')
    [P.add(scatola((0,y,-.030),(.085,.075,.130),.018),T(t) if t else 'acciaio2') for y in (-.86,-1.20)]; [P.add(sfera((s*.044,y,-.070),.013,8,5),'acciaio2' if t else T(t),ol=False) for s in (-1,1) for y in (-.86,-1.20)]
    if t>=2: runa(P,[(-.16,-.90),(-.21,-1.10),(-.18,-1.32),(-.10,-1.48)],.008,.020); [gem_x(P,y,0,.022,.044) for y in (-.86,-1.20)]
    if t>=3: [P.add(tubo([(0,y,.03),(0,y-.03,.10),(0,y+.01,.17)],[.024,.018,.002],7,7),'oro') for y in (-.86,-1.03,-1.20)]
    return P
def cornuta(t):
    P=Pezzo('AsciaCornuta_%d'%t); r=.039; asta(P,-1.36,.19,r,t); c=-1.13; a=np.linspace(-1.05,1.05,24); A=[(-.05-.33*math.cos(q),c+.33*math.sin(q)) for q in a][::-1]; P.add(lama(A,[0,.050,.066,.050,0],[0,.075,.150,.075,0],[.006,.034,.040,.034,.006],26,'mono',tacche=vecchia(t)),'acciaio')
    P.add(scatola((0,c,0),(.115,.18,.13),.026),'acciaio2' if t<2 else 'oro'); P.add(lama([(-.03,c),(-.14,c),(-.265,c)],[.060,.044,.085],[.060,.044,.085],[.075,.046,.038],10,'piatta'),'acciaio2' if t<2 else 'oro')
    for s in (-1,1): P.add(tubo([(0,c+s*.03,.05),(0,c+s*.05,.17),(0,c+s*.16,.27),(0,c+s*.30,.27)],[.046,.042,.028,.003],10,16,bugna=lambda u,b:1+.09*max(0,math.sin(u*6*TAU))*(1-u)),'osso'); P.add(tubo([(0,c+s*.03,.045),(0,c+s*.037,.085)],[.054,.052],12,3),T(t) if t else 'acciaio2')
    P.add(tubo([(0,-1.30,0),(0,-1.42,0),(0,-1.54,0)],[.034,.026,.003],7,6),'acciaio' if t<2 else 'oro')
    if t>=1: P.add(toro((0,c+.14,0),r*1.3,.013,'y',14,5),'stoffa')
    if t>=2: gem_x(P,c,0,.034,.058); runa(P,[(-.27,c+.18),(-.305,c),(-.27,c-.18)],.008,.021)
    if t>=3: metti(P,taurus(tri=520),euler(0,0,0),(0,c+.005,.035),.20)
    return P
# ================================================================ LANCE
def base_l(P,t,y1=-1.62,cima=-1.58): r=.034; asta(P,y1,.40,r,t,'pelo' if t%2 else 'capelli',5,(-.30,.16)); ghiera(P,cima,r,t,.13); return r
def partigiana(t):
    P=Pezzo('Partigiana_%d'%t); base_l(P,t); P.add(lama([(0,-1.64),(0,-1.78),(0,-2.00),(0,-2.27)],[.045,.105,.070,0],[.045,.105,.070,0],[.040,.034,.028,.004],24,'sguscio',tacche=vecchia(t)),'acciaio')
    for s in (-1,1): P.add(tubo([(0,-1.655,s*.03),(0,-1.68,s*.13),(0,-1.77,s*.205),(0,-1.88,s*.190)],[.028,.026,.019,.002],7,12,flat=.55,su=(1,0,0)),'acciaio' if t<2 else 'oro')
    if t>=1: [ciuffo(P,(math.sin(a)*.034,-1.53,math.cos(a)*.034),(math.sin(a)*.45,.9,math.cos(a)*.45),.16,.022,'stoffa',su=(math.cos(a),0,-math.sin(a))) for a in [TAU*i/7 for i in range(7)]]
    if t>=2: runa(P,[(0,-1.74),(0,-1.94),(0,-2.14)],.008,.010); gem_x(P,-1.665,0,.026,.028)
    if t>=3: metti(P,sole(12),euler(0,PI/2),(0,-1.70,0),.085)
    return P
def naginata(t):
    P=Pezzo('Naginata_%d'%t); r=base_l(P,t,-1.56,-1.52); P.add(lama([(0,-1.60),(-.020,-1.82),(.005,-2.04),(.085,-2.20),(.165,-2.27)],[.046,.052,.060,.052,0],[.038,.040,.038,.030,0],[.034,.030,.026,.020,.004],30,'mono',tacche=vecchia(t)),'acciaio'); P.add(tornio([(.020,-.012),(.075,-.010),(.080,0),(.075,.010),(.020,.012)],20,c=(0,-1.595,0),sx=.75),T(t) if t else 'acciaio2')
    [P.add(toro((0,y,0),r*1.10,.008,'y',14,5),'stoffa',ol=False) for y in np.linspace(-1.44,-1.24,7)]
    if t>=1: [P.add(tubo([(s*.03,-1.44,.01),(s*.05,-1.36,.05),(s*.045,-1.24,.055)],[.010,.015,.004],6,8),'stoffa') for s in (-1,1)]
    if t>=2: runa(P,[(-.005,-1.70),(-.012,-1.88),(.020,-2.06),(.085,-2.17)],.006,.013)
    if t>=3: P.add(tubo([(0,-1.64,-.05),(0,-1.70,-.11),(0,-1.80,-.115)],[.020,.015,.002],7,7),'oro'); P.add(tubo([(0,-1.64,.045),(0,-1.73,.105),(0,-1.84,.090)],[.020,.015,.002],7,7),'oro'); gem_x(P,-1.60,0,.020,.052)
    return P
def corsesca(t):
    P=Pezzo('Corsesca_%d'%t); base_l(P,t); lancetta(P,-1.64,-2.28,.060,.040)
    for s in (-1,1): P.add(lama([(s*.02,-1.68),(s*.15,-1.72),(s*.27,-1.84),(s*.315,-2.00)],[.040,.034,.028,0],[.040,.034,.028,0],[.036,.030,.024,.004],18,'rombo'),'acciaio' if t<3 else 'oro'); P.add(tubo([(0,-1.66,s*.05),(0,-1.60,s*.13),(0,-1.52,s*.15)],[.020,.016,.002],7,7),F_(t))
    P.add(sfera((0,-1.68,0),(.045,.060,.060),12,8),T(t) if t else 'acciaio2')
    if t>=2: gem_x(P,-1.68,0,.030,.040); runa(P,[(0,-1.80),(0,-2.0),(0,-2.16)],.006,.018)
    if t>=3: ali_x(P,-1.62,.20,t,.5)
    return P
def giavellotto(t):
    P=Pezzo('Giavellotto_%d'%t); r=base_l(P,t,-1.68,-1.66); P.add(tubo([(0,-1.68,0),(0,-1.84,0),(0,-2.10,0),(0,-2.30,0)],[.030,.022,.018,.014],8,8),'acciaio2' if t<2 else 'oro'); P.add(tubo([(0,-2.02,0),(0,-2.10,0),(0,-2.32,0)],[.012,.050,.002],4,8),'acciaio'); [P.add(tubo([(0,-2.10,s*.028),(0,-2.04,s*.060),(0,-1.98,s*.062)],[.016,.011,.0015],5,5),'acciaio') for s in (-1,1)]
    [P.add(tubo([(math.sin(q*TAU*4)*r*1.05,lerp(-1.60,-1.20,q),math.cos(q*TAU*4)*r*1.05) for q in np.linspace(0,1,30)],[.008],5,44),'stoffa',ol=False)]
    for s in range(3): a=TAU*s/3; d=V3(math.sin(a),0,math.cos(a)); W,F=lama([(0,.0),(-.075,-.06),(-.075,-.22),(0,-.27)],[.0,.03,.03,0],[.0,.045,.045,0],[.008,.008,.008,.004],10,'rombo'); P.add(muovi((W,F),euler(0,a,0),(0,.40,0)),'bianco' if s else 'stoffa')
    if t>=2: runa(P,[(0,-1.76),(0,-1.88),(0,-2.0)],.006,.020); gem_x(P,-1.66,0,.022,.036)
    if t>=3: [P.add(tubo([(math.sin(a)*.03,-1.68,math.cos(a)*.03),(math.sin(a)*.085,-1.76,math.cos(a)*.085),(math.sin(a)*.060,-1.88,math.cos(a)*.060)],[.018,.014,.002],7,8),'oro') for a in [TAU*(i+.5)/4 for i in range(4)]]
    return P
def giostra(t):
    P=Pezzo('LanciaDaGiostra_%d'%t); r=.034; asta(P,-.52,.40,r,t,'pelo' if t%2 else 'capelli',2,(-.30,.16)); C=[(.060,-.50),(.115,-.60),(.105,-.70),(.082,-1.2),(.052,-1.8),(.030,-2.15)]
    P.add(tornio(C,18),'stoffa' if t else 'pelo'); [P.add(tubo([(math.sin(a+q*TAU*1.3)*(np.interp(-lerp(-.66,-2.12,q),[.60,.70,1.2,1.8,2.15],[.115,.105,.082,.052,.030])+.003),lerp(-.66,-2.12,q),math.cos(a+q*TAU*1.3)*(np.interp(-lerp(-.66,-2.12,q),[.60,.70,1.2,1.8,2.15],[.115,.105,.082,.052,.030])+.003)) for q in np.linspace(0,1,34)],[.022,.016,.009],6,40,flat=.45),'bianco') for a in (0,PI)]
    P.add(tornio([(.045,-.40),(.150,-.47),(.165,-.52),(.155,-.545),(.070,-.52)],22,tappi=False),T(t) if t else 'acciaio2'); P.add(tubo([(0,-2.10,0),(0,-2.18,0),(0,-2.32,0)],[.036,.034,.003],8,6),'acciaio'); collare(P,-2.12,.038,.04,T(t) if t else 'acciaio2')
    if t>=2: [P.add(sfera((math.sin(a)*.150,-.500,math.cos(a)*.150),(.016),8,5),'gemma',ol=False) for a in [TAU*i/6 for i in range(6)]]
    if t>=3: [P.add(tubo([(math.sin(a)*.055,-1.86,math.cos(a)*.055),(math.sin(a)*.105,-1.95,math.cos(a)*.105),(math.sin(a)*.085,-2.08,math.cos(a)*.085)],[.020,.015,.002],7,7),'oro') for a in [TAU*(i+.5)/4 for i in range(4)]]
    return P
# ================================================================ PUGNALI
def finale(P,t,y=.085,r=.026): P.add(tornio([(r*.8,y-.012),(r*1.15,y),(r*1.2,y+.018),(r*.6,y+.034),(0,y+.038)],12),T(t)); P.add(sfera((0,y+.032,0),r*.45,8,5),'gemma',ol=False) if t>=2 else None
def sai(t):
    P=Pezzo('Sai_%d'%t); P.add(tubo([(0,-.10,0),(0,-.35,0),(0,-.63,0)],[.022,.018,.003],8,10,bugna=lambda u,a:1+.05*math.sin(a*4)),'acciaio')
    for s in (-1,1): P.add(tubo([(0,-.115,0),(0,-.108,s*.055),(0,-.150,s*.095),(0,-.255,s*.090),(0,-.320,s*.105)],[.020,.017,.015,.013,.002],8,16),'acciaio' if t<3 else 'oro')
    P.add(sfera((0,-.115,0),(.030,.028,.034),11,7),T(t) if t else 'acciaio2'); presa(P,-.095,.075,.022,'cuoio' if t<2 else 'stoffa'); finale(P,t,.085,.024)
    if t>=1: [P.add(tubo([(0,.11,0),(q*.012,.16,.02),(q*.016,.22,.012)],[.008,.012,.003],6,7),'stoffa') for q in (-1,1)]
    if t>=2: P.due(sfera((.028,-.115,0),(.010,.015,.015),8,6),'gemma',ol=False); runa(P,[(0,-.18),(0,-.32),(0,-.46)],.004,.017)
    return P
def karambit(t):
    P=Pezzo('Karambit_%d'%t); P.add(lama([(0,-.10),(.040,-.24),(.030,-.40),(-.060,-.53),(-.185,-.57)],[.036,.042,.044,.034,0],[.030,.034,.032,.022,0],[.028,.026,.023,.018,.003],28,'mono',tacche=vecchia(t)),'acciaio'); P.add(scatola((0,-.095,0),(.046,.036,.090),.012),T(t) if t else 'acciaio2')
    presa(P,-.075,.070,.024,'cuoio' if t<3 else 'stoffa'); P.add(toro((0,.115,0),.036,.012,'x',18,7),T(t) if t else 'acciaio2')
    if t>=2: runa(P,[(.030,-.20),(.036,-.32),(.0,-.45),(-.075,-.52)],.0048,.011); P.due(sfera((.024,-.095,0),(.009,.014,.014),8,6),'gemma',ol=False)
    if t>=3: [P.add(tubo([(0,y,z),(0,y-.005,z+.035),(0,y+.02,z+.058)],[.014,.010,.0015],6,5),'oro') for y,z in ((-.18,.055),(-.28,.068),(-.37,.055))]
    return P
def katar(t):
    P=Pezzo('Katar_%d'%t); P.add(lama([(0,-.13),(0,-.22),(0,-.42),(0,-.63)],[.070,.066,.044,0],[.070,.066,.044,0],[.036,.032,.024,.003],22,'sguscio',tacche=vecchia(t)),'acciaio'); P.add(scatola((0,-.125,0),(.050,.040,.165),.014),T(t) if t else 'acciaio2')
    for s in (-1,1): P.add(tubo([(0,-.125,s*.070),(0,.0,s*.075),(0,.145,s*.066)],[.015,.013,.012],8,8,flat=.7,su=(1,0,0)),T(t) if t else 'acciaio2')
    for y in (-.030,.018): P.add(tubo([(0,y,-.074),(0,y,.074)],[.0165],9,6,bugna=lambda u,a:1+.08*math.sin(u*40)),'cuoio' if t<2 else 'stoffa')
    if t>=2: gem_x(P,-.125,0,.020,.026); runa(P,[(0,-.19),(0,-.34),(0,-.50)],.0055,.010)
    if t>=3: [P.add(lama([(s*.080,-.13),(s*.110,-.22),(s*.090,-.36)],[.020,.018,0],[.020,.018,0],[.020,.016,.003],10,'rombo'),'oro') for s in (-1,1)]
    return P
def kukri(t):
    P=Pezzo('Kukri_%d'%t); P.add(lama([(0,-.10),(.012,-.22),(.030,-.33),(-.030,-.48),(-.105,-.63)],[.034,.030,.062,.078,0],[.030,.028,.030,.026,0],[.032,.030,.028,.022,.003],28,'mono',tacche=vecchia(t)),'acciaio'); P.add(tubo([(0,-.095,-.050),(0,-.105,0),(0,-.095,.050)],[.014,.022,.014],9,7),T(t) if t else 'acciaio2')
    presa(P,-.080,.080,.025); P.add(tornio([(.024,.075),(.036,.095),(.040,.115),(.024,.125),(0,.127)],12,sx=.75),T(t) if t else 'pelo')
    if t>=1: collare(P,-.01,.026,.018,T(t))
    if t>=2: runa(P,[(.006,-.16),(.026,-.30),(-.018,-.44),(-.070,-.56)],.005,.012); P.due(sfera((.022,-.105,0),(.009,.014,.014),8,6),'gemma',ol=False)
    if t>=3: metti(P,lupo(tri=300),euler(PI/2,0,0)@euler(0,0,0),(0,.110,0),.095); [P.add(stella((0,-.20-.10*k,.020),.016,.007,4,.018,piano='yz'),'oro',ol=False) for k in range(2)]
    return P
def zanne(t):
    P=Pezzo('Zanne_%d'%t); P.add(tubo([(0,-.10,0),(0,-.26,.030),(0,-.44,.018),(0,-.62,-.075)],[.044,.040,.028,.002],10,20,flat=.75,su=(1,0,0),bugna=lambda u,a:1+.05*max(0,math.sin(u*7*TAU))*(1-u)),'osso' if t<3 else 'osso'); P.add(lama([(-.030,-.16),(-.014,-.30),(-.022,-.46),(-.085,-.60)],[.026,.030,.024,0],[.010,.010,.010,0],[.016,.014,.012,.003],20,'mono'),'acciaio')
    P.add(tornio([(.028,-.085),(.050,-.095),(.052,-.125),(.040,-.150)],14),T(t) if t else 'acciaio2'); presa(P,-.080,.075,.025); finale(P,t,.085,.027)
    if t>=1: [P.add(tubo([(math.sin(a)*.046,-.110,math.cos(a)*.046),(math.sin(a)*.052,-.165,math.cos(a)*.052),(math.sin(a)*.040,-.205,math.cos(a)*.040)],[.010,.009,.0015],6,5),T(t)) for a in [TAU*(i+.5)/5 for i in range(5)]]
    if t>=2: P.add(tubo([(.022,-.20,.024),(.024,-.34,.026),(.016,-.48,.004)],[.003,.006,.002],5,10),'gemma',ol=False); P.add(tubo([(-.022,-.20,.024),(-.024,-.34,.026),(-.016,-.48,.004)],[.003,.006,.002],5,10),'gemma',ol=False)
    if t>=3: [ciuffo(P,(math.sin(a)*.036,-.075,math.cos(a)*.036),(math.sin(a)*.6,.8,math.cos(a)*.6),.060,.016,'stoffa',su=(math.cos(a),0,-math.sin(a))) for a in [TAU*i/8 for i in range(8)]]
    return P
# ================================================================ MARTELLI
def puntale(P,t,y=-1.30): P.add(tubo([(0,y,0),(0,y-.11,0),(0,y-.22,0)],[.036,.027,.003],7,6),'acciaio' if t<2 else 'oro')
def flangiata(t):
    P=Pezzo('MazzaFlangiata_%d'%t); r=.037; asta(P,-1.32,.19,r,t); c=-1.17; n=6 if t<2 else 8
    P.add(tornio([(.045,.20),(.066,.14),(.066,-.16),(.045,-.21)],14,c=(0,c,0)) if 0 else tornio([(.040,-.21),(.064,-.15),(.064,.14),(.040,.20)],14,c=(0,c,0)),'acciaio2')
    for i in range(n): a=TAU*i/n; W,F=piastra([(.045,.18),(.105,.13),(.175,.0),(.150,-.06),(.120,-.10),(.045,-.19)],.028,.010,'yz'); P.add(muovi((W,F),euler(0,a,0),(0,c,0)),'acciaio'); P.add(sfera((math.sin(a)*.172,c-.005,math.cos(a)*.172),(.016),7,5),T(t),ol=False) if t>=1 else None
    puntale(P,t,-1.34); collare(P,c+.21,.052,.045,T(t) if t else 'acciaio2')
    if t>=2: [P.add(sfera((math.sin(a)*.066,c+.02,math.cos(a)*.066),(.017,.040,.017),8,6),'gemma',ol=False) for a in [TAU*(i+.5)/n for i in range(n)]]
    if t>=3: [P.add(tubo([(math.sin(a)*.05,c+.20,math.cos(a)*.05),(math.sin(a)*.115,c+.23,math.cos(a)*.115),(math.sin(a)*.130,c+.30,math.cos(a)*.130)],[.018,.014,.002],7,7),'oro') for a in [TAU*(i+.5)/4 for i in range(4)]]
    return P
def pietra(t):
    P=Pezzo('MartelloDiPietra_%d'%t); r=.040; asta(P,-1.36,.19,r,t); c=-1.17; P.add(rumore(scatola((0,c,-.01),(.21,.27,.50),.055,3),.022,7,3),'acciaio2' if t<3 else 'acciaio'); P.add(rumore(scatola((0,c,-.245),(.235,.295,.060),.022,2),.010,9,1),'acciaio' if t<3 else 'oro')
    for z in (-.09,.10): P.add(scatola((0,c,z),(.235,.295,.042),.012),'cuoio' if t<1 else T(t))
    [P.add(tubo([(s*.112,c-.12,-.07),(s*.120,c,.01),(s*.112,c+.12,.08)],[.016],7,8),'pelo' if t<2 else 'oro') for s in (-1,1)] ; [P.add(tubo([(s*.112,c+.12,-.07),(s*.120,c,.01),(s*.112,c-.12,.08)],[.016],7,8),'pelo' if t<2 else 'oro') for s in (-1,1)]
    if t>=2:
        for s in (-1,1): [P.add(tubo([(s*.122,c+y0,z0),(s*.126,c+y1,z1),(s*.122,c+y2,z2)],[.004,.009,.004],5,8),'gemma',ol=False) for y0,z0,y1,z1,y2,z2 in ((.10,-.20,.03,-.17,-.09,-.20),(.10,.17,.0,.20,-.10,.15))]
        gem_x(P,c,.005,.034,.122)
    if t>=3: metti(P,cristalli(6,4),euler(PI/2,0,0) if 0 else euler(-PI/2+PI,0,0)@euler(0),(0,c,.22),.16); puntale(P,t,-1.32)
    return P
def campana(t):
    P=Pezzo('Campana_%d'%t); r=.038; asta(P,-1.36,.19,r,t); c=-1.20; pr=[(.030,.215),(.075,.205),(.105,.165),(.115,.08),(.125,-.02),(.150,-.10),(.190,-.150),(.182,-.165),(.150,-.150),(.10,-.05)]
    for s in (-1,1): P.add(muovi(tornio(pr[::-1],24,tappi=False),euler(s*PI/2),(0,c,s*.225)) if 0 else muovi(tornio([(q,-y) for q,y in pr],24,tappi=False),euler(PI/2 if s>0 else -PI/2),(0,c,s*.205)),T(t) if t>=1 else 'acciaio'); [P.add(toro((0,c,s*z),q,.0095,'z',24,6),'acciaio2' if t<2 else 'acciaio') for z,q in ((.115,.121),(.345,.186))]; P.add(sfera((0,c,s*.345),(.060,.060,.060),12,8),'acciaio2'); P.add(tubo([(0,c,s*.20),(0,c,s*.33)],[.018],7,3),'acciaio2')
    P.add(scatola((0,c,0),(.115,.150,.115),.024),'acciaio2' if t<2 else 'oro'); collare(P,c+.11,.052,.04,T(t) if t else 'acciaio2')
    if t>=2: gem_x(P,c,0,.034,.058); [P.add(sfera((math.sin(a)*.128,c+math.cos(a)*.128,s*.17),.013,7,5),'gemma',ol=False) for s in (-1,1) for a in [TAU*i/8 for i in range(8)]]
    if t>=3: puntale(P,t,-1.32); ali_x(P,c+.10,.20,t,.4)
    return P
def incudine(t):
    P=Pezzo('Incudine_%d'%t); r=.041; asta(P,-1.34,.19,r,t); c=-1.17
    P.add(scatola((0,c-.080,-.02),(.190,.115,.40),.018),'acciaio'); P.add(tubo([(0,c-.075,.17),(0,c-.085,.30),(0,c-.110,.43)],[.082,.055,.004],10,10,flat=1.),'acciaio'); P.add(scatola((0,c+.010,-.01),(.120,.120,.170),.030),'acciaio2'); P.add(scatola((0,c+.095,-.01),(.180,.060,.270),.016),'acciaio2'); P.add(scatola((0,c-.080,-.235),(.205,.130,.040),.012),'acciaio2' if t<1 else T(t))
    if t>=1: [P.add(sfera((s*.092,c+.095,z),.013,8,5),T(t),ol=False) for s in (-1,1) for z in (-.11,.09)]; P.add(scatola((0,c-.145,-.02),(.200,.020,.36),.006),T(t))
    if t>=2: gem_x(P,c+.010,-.01,.030,.062); [P.add(tubo([(s*.097,c-.05,-.16),(s*.097,c-.10,-.09),(s*.097,c-.05,-.02),(s*.097,c-.10,.06),(s*.097,c-.05,.13)],[.007],5,16),'gemma',ol=False) for s in (-1,1)]
    if t>=3: [P.add(tubo([(s*.06,c+.12,0),(s*.13,c+.17,0),(s*.12,c+.26,0)],[.022,.017,.002],7,7),'oro') for s in (-1,1)]; [P.add(tubo([(0,c-.14,z),(0,c-.19,z),(0,c-.24,z)],[.026,.018,.002],6,5),'oro') for z in (-.14,-.02,.10)]
    return P
def stellamattino(t):
    P=Pezzo('StellaDelMattino_%d'%t); r=.037; asta(P,-1.30,.19,r,t); c=V3(0,-1.21,0); R=.135; P.add(sfera(c,R,20,13),'acciaio2'); P.add(toro(c,R*1.01,.013,'y',26,6),T(t) if t else 'acciaio2')
    n=14 if t<2 else 20
    for i in range(n): y=1-2*(i+.5)/n; a=i*2.39996; q=math.sqrt(1-y*y); d=V3(math.cos(a)*q,y,math.sin(a)*q)
    D=[]; 
    for i in range(n):
        y=1-2*(i+.5)/n; a=i*2.39996; q=math.sqrt(1-y*y); d=V3(math.cos(a)*q,y,math.sin(a)*q)
        if y>.86: continue
        P.add(tubo([c+d*R*.92,c+d*R*1.30,c+d*R*(1.85 if i%2 else 1.65)],[.030,.021,.002],6,5),'acciaio'); D.append(d)
    if t>=2: [P.add(sfera(c+V3(math.sin(a)*R,0,math.cos(a)*R),.021,9,6),'gemma',ol=False) for a in [TAU*i/6 for i in range(6)]]
    if t>=3: P.add(muovi(toro((0,0,0),R*2.05,.011,'y',36,6),euler(.42),c),'oro'); P.add(muovi(toro((0,0,0),R*2.05,.011,'y',36,6),euler(-.42),c),'oro')
    collare(P,-1.05,.050,.05,T(t) if t else 'acciaio2'); return P
# ================================================================ FALCI
def base_f(P,t,y1=-1.80): r=.034; asta(P,y1,.36,r,t,'capelli' if t%2 else 'pelo',5,(-.26,.16)); P.add(tubo([(0,-.62,0),(0,-.63,.07),(0,-.66,.12)],[.018,.020,.018],8,6),'cuoio'); return r
CF=[(-.01,-1.74),(-.30,-1.82),(-.66,-1.69),(-.92,-1.40),(-1.02,-1.08)]
def dentata(t):
    P=Pezzo('FalceDentata_%d'%t); base_f(P,t)
    def f(u,l,r): k=(u*11)%1; return np.where((u>.06)&(u<.93),l*(1+.42*(1-k)),l),r
    P.add(lama(CF,[.080,.105,.085,.050,0],[.065,.072,.055,.030,0],[.038,.034,.028,.020,.004],78,'mono',tacche=f),'acciaio'); P.add(scatola((0,-1.74,0),(.095,.19,.12),.022),T(t) if t else 'acciaio2'); P.add(tubo([(0,-1.74,.05),(0,-1.76,.14),(0,-1.70,.21)],[.036,.026,.003],7,7),'acciaio' if t<2 else 'oro')
    if t>=2: gem_x(P,-1.74,0,.030,.049); runa(P,[(-.12,-1.785),(-.42,-1.78),(-.74,-1.61),(-.91,-1.34)],.008,.015)
    if t>=3: [P.add(tubo([(0,y+.02,z),(0,y-.05,z+.01),(0,y-.12,z+.05)],[.022,.016,.002],6,5,flat=.6,su=(1,0,0)),'oro') for z,y in ((-.20,-1.86),(-.42,-1.85),(-.63,-1.76))]
    return P
def falceossa(t):
    P=Pezzo('FalceDOssa_%d'%t); base_f(P,t); C=cr(CF,9)
    for i in range(8): a,b=C[i],C[i+1]; w=.066*(1-i/8*.65); P.add(sfera((0,(a[1]+b[1])/2,(a[0]+b[0])/2) if 0 else (0,a[1],a[0]),(.030,w*.95,w*.95),10,7),'osso')
    P.add(tubo([(0,q[1],q[0]) for q in C],[.040,.036,.026,.010],8,20,flat=.7,su=(1,0,0)),'osso'); P.add(lama([(q[0]+.0,q[1]+.0) for q in CF],[.120,.125,.095,.055,0],[.0,.0,.0,.0,0],[.024,.022,.018,.012,.003],36,'mono',tacche=vecchia(t)),'acciaio')
    [P.add(tubo([(0,C[i][1]-.02,C[i][0]),(0,C[i][1]-.075,C[i][0]+.01),(0,C[i][1]-.12+.01*i,C[i][0]+.04)],[.022,.015,.002],6,5),'osso') for i in range(1,6)]
    metti(P,teschio(tri=520),euler(0,0,0),(0,-1.73,.030),.21); collare(P,-1.60,.044,.05,T(t) if t else 'acciaio2')
    if t>=2: runa(P,[(-.20,-1.735),(-.45,-1.70),(-.72,-1.52)],.008,.012)
    if t>=3: [P.add(tubo([(s*.03,-1.66,.02),(s*.12,-1.70,.05),(s*.17,-1.82,.05)],[.024,.019,.002],8,9),'oro') for s in (-1,1)]
    return P
def falceluna(t):
    P=Pezzo('FalceLunare_%d'%t); base_f(P,t,-1.60); c=(-.34,-1.70); R=.44; a=np.linspace(.35,TAU-1.30,40); A=[(c[0]+R*math.cos(q),c[1]+R*math.sin(q)) for q in a]; A=A[::-1]
    P.add(lama(A,[0,.050,.085,.105,.100,.075,.040],[0,.030,.045,.052,.050,.045,.030],[.004,.024,.034,.038,.038,.034,.030],48,'mono',tacche=vecchia(t)) if 0 else lama(A,[.036,.075,.100,.105,.085,.050,0],[.034,.045,.050,.052,.045,.030,0],[.034,.036,.038,.038,.034,.024,.004],48,'mono',tacche=vecchia(t)),'acciaio')
    P.add(scatola((0,-1.60,.03),(.090,.17,.12),.022),T(t) if t else 'acciaio2')
    P.add(tubo([(0,-1.66,.01),(0,-1.70,-.15),(0,-1.70,-.26)],[.024,.017,.015],7,6),T(t) if t else 'acciaio2')
    P.add(sfera((0,-1.70,-.31),(.040,.060,.060),14,9),'gemma' if t>=1 else 'acciaio2',ol=t<1); P.add(toro((0,-1.70,-.31),.072,.013,'x',20,6),T(t) if t else 'acciaio2')
    if t>=2: runa(P,[(c[0]+R*math.cos(q)*.99,c[1]+R*math.sin(q)*.99) for q in np.linspace(1.0,4.2,9)],.008,.018); gem_x(P,-1.60,.03,.026,.046)
    if t>=3: [P.add(stella((0,c[1]+R*1.27*math.sin(q),c[0]+R*1.27*math.cos(q)),.050,.020,5,.022,piano='yz'),'oro',ol=True) for q in (2.0,2.7,3.4)]
    return P
def falceganci(t):
    P=Pezzo('FalceAGanci_%d'%t); base_f(P,t)
    for k,(y,l) in enumerate(((-1.76,1.0),(-1.52,.74),(-1.30,.52))): P.add(lama([(-.01*l,y),(-.30*l,y-.075*l),(-.62*l,y+.03*l),(-.84*l,y+.30*l),(-.88*l,y+.56*l)],[.075*l,.090*l,.075*l,.045*l,0],[.060*l,.064*l,.048*l,.028*l,0],[.036,.032,.026,.018,.004],32,'mono',tacche=vecchia(t) if k==0 else None),'acciaio'); P.add(scatola((0,y,0),(.088,.115*(.6+.4*l),.105),.018),T(t) if t else 'acciaio2'); gem_x(P,y,0,.022,.045) if t>=2 else None; runa(P,[(-.10*l,y-.035*l),(-.40*l,y-.045*l),(-.70*l,y+.13*l)],.007,.015) if t>=2 else None
    P.add(tubo([(0,-1.82,0),(0,-1.92,0),(0,-2.03,0)],[.036,.026,.003],7,6),F_(t))
    if t>=3: [P.add(tubo([(0,y,.05),(0,y-.02,.13),(0,y+.03,.20)],[.026,.019,.002],7,7),'oro') for y in (-1.76,-1.52,-1.30)]
    return P
def falcealata(t):
    P=Pezzo('FalceAlata_%d'%t); base_f(P,t); lama_falce(P,CF,.135,.036,t=t); P.add(scatola((0,-1.74,0),(.095,.18,.12),.022),T(t) if t else 'acciaio2')
    for q in range(5 if t<2 else 7): a=lerp(-.35,1.25,q/(4 if t<2 else 6)); l=.40-.035*q; P.add(muovi(lama([(.03,0),(.45*l,.01),(l,.06)],[.020,.048,0],[.020,.040,0],[.018,.016,.003],10,'rombo'),euler(-a+.2),(0,-1.72+.02*q,.02)),'acciaio' if q%2 else F_(t) if t else 'acciaio2')
    P.add(sfera((0,-1.72,.05),(.052,.075,.075),12,8),T(t) if t else 'acciaio2')
    if t>=2: gem_x(P,-1.73,.03,.034,.050); runa(P,[(-.12,-1.795),(-.42,-1.785),(-.72,-1.61),(-.90,-1.36)],.008,.015)
    if t>=3: metti(P,rapace(tri=420,becco='oro',corpo='bianco'),euler(0,PI,0)@euler(-.2),(0,-1.86,.02),.20)
    return P
# ================================================================ KATANE
def tsuba(P,t,R=.095,y=-.175,n=4,k=.10,sp=.018): pts=[(math.sin(a)*R*(1+k*math.cos(n*a)),math.cos(a)*R*(1+k*math.cos(n*a))) for a in [TAU*i/28 for i in range(28)]]; W,F=piastra(pts,sp,.005,'xy'); P.add((W[:,[0,2,1]]+V3(0,y,0),[f[::-1] for f in F]),T(t) if t else 'acciaio2')
def tsuka(P,t,y1=.125,slot=None):
    presa(P,-.160,y1,.030,slot or ('stoffa' if t!=1 else 'stoffa2'),n=10,sch=.8)
    for i in range(6): y=-.135+i*(y1+.10)/5; P.due(muovi(piastra([(0,.013),(.011,0),(0,-.013),(-.011,0)],.006,0),None,(.0245,y,0)),'bianco' if t<3 else 'oro',ol=False)
    P.add(tornio([(.028,y1-.01),(.033,y1),(.031,y1+.03),(.018,y1+.04)],12,sx=.82),T(t) if t else 'acciaio2')
def nastri(P,y=.15): [P.add(tubo([(0,y,.012*q),(.01,y+.06,.03*q),(0,y+.13,.02*q+.02)],[.010,.013,.004],6,8),'stoffa') for q in (-1,1)]
def zanbato(t):
    P=Pezzo('Zanbato_%d'%t); P.add(lama([(0,-.20),(-.012,-.55),(-.010,-1.05),(.010,-1.42),(.075,-1.60)],[.062,.070,.080,.082,0],[.050,.052,.052,.044,0],[.034,.032,.028,.022,.004],36,'mono',tacche=vecchia(t)),'acciaio'); P.add(lama([(.032,-.20),(.030,-.6),(.030,-1.05),(.034,-1.36)],[.014,.014,.012,.0],[.022,.022,.020,0],[.040,.038,.034,.010],20,'piatta'),'acciaio2' if t<2 else 'oro')
    tsuba(P,t,.105,-.175,4,.12); tsuka(P,t,.165); nastri(P,.20) if t>=1 else None; [P.add(toro((0,y,.012),.024,.007,'x',12,5),T(t) if t else 'acciaio2') for y in (-.30,-.38)]
    if t>=2: runa(P,[(-.020,-.48),(-.030,-.85),(-.022,-1.25)],.008,.014)
    if t>=3: metti(P,drago(tri=460,fauci=.2),euler(PI/2),(0,-.215,.0),.17)
    return P
def shikomi(t):
    P=Pezzo('Shikomizue_%d'%t); P.add(lama([(0,-.16),(0,-.6),(.004,-1.10),(.02,-1.52)],[.024,.024,.022,0],[.019,.019,.017,0],[.019,.018,.015,.003],30,'mono',tacche=vecchia(t)),'acciaio'); P.add(tubo([(0,-.185,0),(0,.0,.002),(0,.20,0)],[.033,.034,.035],10,22,bugna=lambda u,a:1+.10*max(0,math.sin(u*4*TAU-.8))**6),'pelo' if t<2 else 'capelli')
    [collare(P,y,.036,.026,T(t) if t else 'acciaio2') for y in (-.180,.195)]; [P.add(toro((0,y,0),.036,.006,'y',14,5),'stoffa',ol=False) for y in np.linspace(-.07,.07,8)]; nastri(P,.10) if t>=1 else None
    if t>=2: runa(P,[(-.002,-.26),(-.002,-.65),(.002,-1.15)],.0045,.0095); P.add(sfera((0,.215,0),(.024,.016,.024),9,6),'gemma',ol=False)
    if t>=3: P.add(tubo([(math.sin(q*TAU*1.6)*.040,lerp(-.17,.17,q),math.cos(q*TAU*1.6)*.040) for q in np.linspace(0,1,18)],[.004,.011,.012,.013],7,34),'oro'); metti(P,drago(tri=260,fauci=.2),base(V3(.0,-1,.3),su=(0,0,1)),(0,-.200,.030),.060)
    return P
def kogarasu(t):
    P=Pezzo('Kogarasu_%d'%t); P.add(lama([(0,-.20),(-.014,-.55),(-.006,-.95),(.020,-1.28),(.050,-1.55)],[.030,.032,.033,.034,0],[.022,.024,.032,.034,0],[.022,.022,.021,.017,.004],36,'rombo',tacche=vecchia(t)),'acciaio'); [P.add(tubo([(s*.0115,-.24,.004),(s*.0115,-.55,-.008),(s*.010,-.86,-.002)],[.004,.005,.002],5,10),'acciaio2',ol=False) for s in (-1,1)]
    tsuba(P,t,.090,-.175,2,.18); tsuka(P,t); P.add(toro((0,.185,0),.026,.008,'x',14,6,sz=1.2),T(t) if t else 'acciaio2'); nastri(P,.18) if t>=1 else None
    if t>=2: runa(P,[(-.004,-.90),(.010,-1.15),(.032,-1.38)],.0055,.011)
    if t>=3:
        for s in (-1,1): metti(P,ala(5,1.,strati=1,slot='acciaio2',slot2='oro'),(euler(PI-.45) if s>0 else euler(PI-.45)@np.diag([-1,1,1])),(s*.012,-.185,.015),.19)
        P.due(sfera((.020,-.205,0),(.010,.015,.015),8,6),'gemma',ol=False)
    return P
def nami(t):
    P=Pezzo('Nami_%d'%t); y=np.linspace(-.20,-1.30,26); A=[(.022*math.sin((q+.2)*9.5)*min(1,(-.2-q)*4),q) for q in y]+[(.045,-1.44),(.085,-1.55)]
    P.add(lama(A[::3]+[A[-1]],[.028,.029,.030,.030,.029,.029,.028,.026]+[.022,.014,.008][:len(A[::3])-8]+[0],[.021]*(len(A[::3])-1)+[.014,0],[.021]*(len(A[::3])-1)+[.014,.004],54,'mono',tacche=vecchia(t)),'acciaio')
    P.add(tornio([(.026,-.235),(.034,-.225),(.030,-.185)],12,sx=.7,sz=1),T(t) if t else 'acciaio2'); tsuba(P,t,.094,-.175,6,.07); tsuka(P,t); nastri(P) if t>=1 else None
    if t>=2: runa(P,[A[i] for i in range(3,24,3)],.0050,.0108)
    if t>=3: [P.add(tubo([(0,-.185,s*.06),(0,-.235,s*.115),(0,-.215,s*.165),(0,-.180,s*.140)],[.016,.015,.011,.003],7,12),'oro') for s in (-1,1)]; P.due(sfera((.018,-.21,0),(.010,.014,.014),8,6),'gemma',ol=False)
    return P
def noveanelli(t):
    P=Pezzo('NoveAnelli_%d'%t); P.add(lama([(0,-.18),(-.010,-.55),(-.012,-.95),(.010,-1.30),(.090,-1.50)],[.036,.050,.070,.088,0],[.030,.032,.036,.036,0],[.026,.024,.022,.018,.004],36,'mono',tacche=vecchia(t)),'acciaio')
    n=6 if t<2 else 9
    for i in range(n): u=lerp(.10,.86,i/(n-1)); y=lerp(-.30,-1.30,i/(n-1)); z=np.interp(-y,[.18,.55,.95,1.30],[.030,.024,.026,.044]); P.add(toro((0,y,z+.010),.021,.006,'x' if 0 else 'y',12,5),T(t) if t else 'acciaio2',ol=i%2==0)
    P.add(tubo([(0,-.165,-.085),(0,-.180,0),(0,-.165,.085)],[.018,.032,.018],9,9),T(t) if t else 'acciaio2'); tsuka(P,t,.125,'cuoio' if t<2 else 'stoffa'); P.add(toro((0,.205,0),.040,.011,'x',18,6),T(t) if t else 'acciaio2')
    if t>=1: P.add(tubo([(0,.24,0),(.01,.30,.05),(-.01,.39,.04),(.0,.47,.08)],[.012,.030,.030,.004],7,12,flat=.3,su=(0,.3,1)),'stoffa')
    if t>=2: runa(P,[(-.012,-.42),(-.024,-.80),(-.020,-1.16)],.007,.012); P.due(sfera((.030,-.178,0),(.010,.017,.017),8,6),'gemma',ol=False)
    if t>=3: [P.add(tubo([(0,-.20,s*.06),(0,-.27,s*.10),(0,-.35,s*.085)],[.018,.014,.002],7,7),'oro') for s in (-1,1)]
    return P
# ================================================================ PUGNI
def barra(P,t): P.add(tubo([(0,-.035,-.085),(0,-.035,.085)],[.021],10,8),'cuoio')
def ariete(t):
    P=Pezzo('TesteDAriete_%d'%t); fascia_polso(P,t); barra(P,t)
    L=[E((.0,-.045,.0),(.062,.070,.066)),E((0,-.120,.0),(.050,.060,.052)),E((0,-.165,-.002),(.042,.036,.044))]; P.add(scolpisci(L,.009,520,2),'acciaio' if t<3 else 'oro'); [P.add(sfera((.040,-.120,s*.034),(.012,.011,.012),7,5),'gemma' if t>=2 else 'scuro',ol=False) for s in (-1,1)]
    for s in (-1,1): C=[(.012+.012*q,-.050+math.sin(q*3.9+2.4)*(.062-.012*q)-.01,s*(.062+.026*q)+0) for q in np.linspace(0,1.25,16)]; P.add(tubo([(.0,-.040,s*.055),(.0,.010,s*.095),(.012,-.030,s*.140),(.020,-.095,s*.130),(.026,-.105,s*.092),(.028,-.070,s*.088)],[.030,.029,.026,.020,.012,.002],9,24,bugna=lambda u,a:1+.10*max(0,math.sin(u*10*TAU))*(1-u)),'osso')
    if t>=1: P.add(toro((0,-.010,0),.066,.010,'y',18,6),T(t))
    if t>=3: P.add(tubo([(.02,-.185,0),(.02,-.235,0),(.02,-.285,0)],[.026,.018,.002],6,5),'acciaio')
    return P
def pugnopietra(t):
    P=Pezzo('PugniDiPietra_%d'%t); fascia_polso(P,t); barra(P,t); P.add(rumore(scatola((.004,-.070,0),(.120,.155,.180),.030,3),.010,16,2),'acciaio2'); [P.add(rumore(scatola((.020,-.150,z),(.085,.045,.038),.012,2),.004,30,i),'acciaio') for i,z in enumerate((-.063,-.021,.021,.063))]
    if t>=1: [P.add(scatola((.004,y,0),(.130,.018,.190),.006,1),T(t)) for y in (-.005,)]
    if t>=2: [P.due(tubo([(.066,-.03,-.05),(.070,-.07,-.01),(.066,-.055,.03),(.066,-.11,.06)],[.004,.007,.007,.003],5,10),'gemma',ol=False)]
    if t>=3: metti(P,cristalli(6,5),euler(PI),(.02,-.150,0),.12)
    return P
def lamepolso(t):
    P=Pezzo('LameDaPolso_%d'%t); fascia_polso(P,t); barra(P,t); P.add(scatola((.058,.085,0),(.032,.150,.092),.012),T(t) if t else 'acciaio2'); w=P.p[-1]
    for z in ((0,) if t<1 else (-.024,.024)): W,F=lama([(z,.04),(z,-.10),(z*1.4,-.24),(z*2.,-.37)],[.024,.026,.022,0],[.024,.026,.022,0],[.016,.015,.012,.003],20,'rombo',tacche=vecchia(t)); W=np.c_[W[:,0]+.064,W[:,1],W[:,2]]; P.add((W,F),'acciaio')
    [P.add(tubo([(.040,y,-.052),(.086,y,0),(.040,y,.052)],[.009],7,8),'cuoio' if t<2 else 'oro') for y in (.03,.14)]
    if t>=2: P.add(muovi(gemma_((0,0,0),(.020,.025,.014),8),euler(0,PI/2),(.078,.085,0)),'gemma',ol=False)
    if t>=3: [P.add(tubo([(.055,.15,s*.04),(.065,.21,s*.075),(.055,.28,s*.070)],[.016,.012,.002],7,7),'oro') for s in (-1,1)]
    return P
def puntali(t):
    P=Pezzo('Puntali_%d'%t); fascia_polso(P,t); barra(P,t); P.add(tornio([(.030,-.060),(.074,-.070),(.082,-.095),(.066,-.120),(.050,-.140)],18,sz=1.12),T(t) if t else 'acciaio2'); P.add(tubo([(0,-.12,0),(0,-.24,0),(0,-.39,0)],[.052,.034,.002],5,8,bugna=None),'acciaio'); P.add(tubo([(math.sin(q*TAU*2)*lerp(.052,.014,q),lerp(-.14,-.33,q),math.cos(q*TAU*2)*lerp(.052,.014,q)) for q in np.linspace(0,1,24)],[.009,.007,.003],5,34),'acciaio2' if t<2 else 'oro')
    if t>=1: [P.add(sfera((math.sin(a)*.080,-.094,math.cos(a)*.088),.011,7,5),'gemma' if t>=2 else T(t),ol=False) for a in [TAU*i/8 for i in range(8)]]
    if t>=3: [P.add(tubo([(math.sin(a)*.070,-.105,math.cos(a)*.078),(math.sin(a)*.100,-.165,math.cos(a)*.110),(math.sin(a)*.070,-.235,math.cos(a)*.078)],[.015,.012,.002],7,8),'oro') for a in [TAU*(i+.5)/4 for i in range(4)]]
    return P
def bende(t):
    P=Pezzo('BendeFerrate_%d'%t); P.add(tubo([(0,-.10,0),(0,-.02,0),(0,.06,0),(0,.215,0)],[.054,.060,.058,.066],14,28,bugna=lambda q,a:1+.055*math.sin(q*9*TAU+a)),'stoffa' if t else 'bianco'); P.add(tubo([(0,.20,.05),(.02,.17,.10),(.0,.09,.13),(.02,.02,.16)],[.016,.022,.020,.003],6,12,flat=.3,su=(1,0,0)),'stoffa' if t else 'bianco')
    P.add(scatola((.012,-.110,0),(.075,.034,.165),.012),T(t) if t else 'acciaio2')
    for i,z in enumerate((-.060,-.020,.020,.060)): P.add(tubo([(.014,-.115,z),(.014,-.155,z*1.05),(.014,-.195 if t<2 else -.215,z*1.1)],[.017,.013,.0015],6,5),'acciaio')
    [P.add(tubo([(math.sin(a)*.058,y,math.cos(a)*.058),(math.sin(a)*.092,y-.012,math.cos(a)*.092)],[.012,.0015],6,3),'acciaio') for y,n in ((.05,4),(.13,5)) for a in [TAU*(i+.3)/n for i in range(n)]] if t>=1 else None
    if t>=2: P.due(muovi(gemma_((0,0,0),(.018,.022,.012),7),euler(0,PI/2),(.062,.0,0)),'gemma',ol=False)
    if t>=3: [P.add(tornio([(.056,y-.012),(.074,y),(.056,y+.012)],16),'oro') for y in (.02,.20)]
    return P
# ================================================================ ARCHI
def impugn(P,z=.012,slot='cuoio'): presa(P,-.105,.105,.033,slot,n=10,sch=.85); W,F=P.p[-1][:2]; P.p[-1]=(W+V3(0,0,z),F,*P.p[-1][2:])
def arcocorna(t):
    P=Pezzo('ArcoDiCorna_%d'%t); L=[(.020,.05),(.045,.22),(-.02,.44),(-.18,.60),(-.36,.66),(-.46,.75)]; arco_lati(P,L,[.040,.042,.034,.024,.015,.004],'osso',34,bugna=lambda q,a:1+.10*max(0,math.sin(q*13*TAU))*(1-q)); corda(P,.665,-.375); impugn(P,.016)
    for s in (1,-1): P.add(tubo([(0,s*.095,.018),(0,s*.150,.028)],[.048,.050],12,3),T(t) if t else 'acciaio2'); P.add(tubo([(0,s*.66,-.36),(0,s*.68,-.40)],[.020,.018],8,3),T(t) if t else 'acciaio2')
    if t>=1: P.add(sfera((0,.02,.045),(.030,.045,.030),10,7),T(t))
    if t>=2: P.due(sfera((.030,.02,.045),(.010,.020,.018),8,6),'gemma',ol=False); [P.add(tubo([(x*.030,s*.24,.040),(x*.026,s*.40,.0),(x*.020,s*.54,-.11)],[.003,.006,.002],5,10),'gemma',ol=False) for x in (-1,1) for s in (-1,1)]
    if t>=3: metti(P,taurus(tri=460),None,(0,.03,.055),.17); [P.add(tubo([(0,s*.30,.035),(0,s*.33,.10),(0,s*.41,.135)],[.022,.016,.002],7,7),'oro') for s in (-1,1)]
    return P
def arcoalato(t):
    P=Pezzo('ArcoAlato_%d'%t); L=[(.015,.04),(.030,.20),(-.04,.42),(-.20,.62),(-.40,.72)]; arco_lati(P,L,[.030,.027,.022,.017,.009],'capelli' if t%2 else 'pelo'); corda(P,.705,-.385); impugn(P)
    n=4 if t<2 else 6
    for s in (1,-1):
        for i in range(n): q=lerp(.16,.60,i/(n-1)); z=float(np.interp(q,[.04,.20,.42,.62],[.015,.030,-.04,-.20])); l=(.27-.020*i)*(.8+.07*t); W,F=lama([(.0,0),(.40*l,.10*l),(l,.55*l)],[.012,.032,0],[.012,.030,0],[.012,.012,.003],9,'rombo'); W=W*V3(1,1,1); P.add(muovi((W if s>0 else W*V3(1,-1,1),F if s>0 else [f[::-1] for f in F]),None,(0,s*q,z)),('bianco','acciaio')[i%2] if t else ('osso','acciaio')[i%2])
        P.add(tubo([(0,s*.70,-.385),(0,s*.755,-.42),(0,s*.775,-.47)],[.014,.012,.003],7,6),T(t) if t else 'osso')
    [P.add(tubo([(0,s*.12,.018),(0,s*.165,.026)],[.034,.034],10,3),T(t) if t else 'acciaio2') for s in (-1,1)]
    if t>=2: P.due(sfera((.030,.0,.020),(.010,.022,.018),8,6),'gemma',ol=False)
    if t>=3: metti(P,rapace(tri=420,becco='oro',corpo='bianco'),None,(0,.02,.05),.16)
    return P
def doppiacorda(t):
    P=Pezzo('ArcoADoppiaCorda_%d'%t); L=[(.02,.04),(.02,.25),(-.09,.48),(-.28,.66),(-.42,.72)]
    for x in (-.046,.046): [P.add(tubo([(x,s*y,z) for z,y in L],[.022,.021,.018,.014,.008],8,24),'pelo' if t!=1 else 'capelli') for s in (1,-1)]; P.add(tubo([(x,-.70,-.405),(x,.70,-.405)],[.0042],5,2),'bianco',ol=False)
    for s in (1,-1): [P.add(tubo([(-.064,s*y,z),(.064,s*y,z)],[.018],8,3),T(t) if t else 'acciaio2') for z,y in ((.022,.17),(-.065,.44),(-.40,.715))]; P.add(tubo([(0,s*.715,-.40),(0,s*.78,-.44),(0,s*.81,-.50)],[.018,.014,.002],7,6),T(t) if t else 'acciaio2')
    presa(P,-.110,.110,.036,'cuoio',n=12,sch=1.15); W,F=P.p[-1][:2]; P.p[-1]=(W+V3(0,0,.015),F,*P.p[-1][2:])
    if t>=2: [P.add(sfera((0,s*y,z),(.024,.024,.020),10,7),'gemma',ol=False) for s in (-1,1) for z,y in ((.030,.17),(-.055,.44))]
    if t>=3: [P.add(tubo([(0,s*.17,.03),(0,s*.17,.11),(0,s*.24,.16)],[.022,.017,.002],7,7),'oro') for s in (-1,1)]; [P.add(tubo([(0,s*.44,-.05),(0,s*.47,.02),(0,s*.55,.05)],[.020,.015,.002],7,7),'oro') for s in (-1,1)]
    return P
def arcoserpe(t):
    P=Pezzo('ArcoSerpente_%d'%t); L=[(.015,.05),(.065,.18),(.0,.32),(-.055,.44),(-.17,.55),(-.33,.62),(-.42,.71)]; s1='acciaio2' if t<1 else 'acciaio'; arco_lati(P,L,[.030,.034,.033,.030,.026,.022,.018],s1,36,bugna=lambda q,a:1+.06*abs(math.sin(q*30+a*2))); corda(P,.70,-.405); impugn(P,.012,'cuoio' if t<2 else 'stoffa')
    for s in (1,-1):
        P.add(muovi(sfera((0,0,0),(.030,.026,.050),11,7),euler(-s*.9),(0,s*.735,-.440)),s1); P.due(sfera((.020,s*.755,-.440),(.008,.009,.009),7,5),'gemma',ol=False); [P.add(tubo([(x*.012,s*.755,-.485),(x*.012,s*.735,-.515)],[.006,.001],4,3),'osso',ol=False) for x in (-1,1)]
        P.add(tubo([(0,s*.10,.015),(0,s*.135,.035)],[.036,.038],10,3),T(t) if t else 'cuoio')
        if t>=2: [P.add(sfera((x*.026,s*y,z),(.010,.016,.016),7,5),'gemma',ol=False) for x in (-1,1) for z,y in ((.055,.20),(-.015,.34),(-.10,.48))]
        if t>=3: [P.add(tubo([(0,s*y,z+.02),(0,s*(y+.01),z+.065),(0,s*(y+.045),z+.095)],[.018,.013,.0015],6,5),'oro') for z,y in ((.060,.18),(.0,.31),(-.05,.43),(-.16,.54))]
    return P
def arcorami(t):
    P=Pezzo('ArcoDiRami_%d'%t); L=[(.015,.04),(.0,.22),(-.09,.46),(-.26,.64),(-.43,.73)]
    for q in (0,2.1,4.2): [P.add(tubo([(math.sin(u*12+q)*.017*(1-u*.6),s*float(np.interp(u,np.linspace(0,1,5),[p[1] for p in L])),float(np.interp(u,np.linspace(0,1,5),[p[0] for p in L]))+math.cos(u*12+q)*.017*(1-u*.6)) for u in np.linspace(0,1,14)],[.018,.016,.013,.006],6,26),'pelo' if q else 'capelli') for s in (1,-1)]
    corda(P,.715,-.415); impugn(P)
    for s in (1,-1):
        for i,(z,y,a) in enumerate(((.02,.20,.6),(-.02,.33,1.1),(-.10,.47,.4),(-.24,.62,.9),(-.36,.70,1.3))): 
            if i<2+t: W,F=foglia_(); l=.085 if t<3 else .105; P.add(muovi((W*V3(1.6,1,1),F),euler(0,PI/2,0)@euler(0,0,PI/2*0),(0,0,0),l),'x') if 0 else P.add(tubo([(0,s*y,z+.01),(.02*(-1)**i,s*(y+.045),z+.055),(.03*(-1)**i,s*(y+.10),z+.075)],[.008,.030,.002],6,6,flat=.3,su=(1,0,0)),'stoffa2' if i%2 else 'stoffa')
    if t>=2: [P.add(sfera((.018*x,s*y,z+.022),(.013),8,5),'gemma',ol=False) for s in (-1,1) for x,(z,y) in zip((1,-1,1),((.012,.26),(-.05,.40),(-.17,.55)))]
    if t>=3: [P.copia(palco('oro'),(lambda p,s=s:muovi(p,euler(0,-PI/2,0)@euler(0,0,0),(0,.13,.03),.22)) if s>0 else (lambda p:muovi(muovi(p,euler(0,-PI/2,0),(0,.13,.03),.22),s=(1,-1,1)))) for s in (1,-1)]
    return P
# ================================================================ CATALIZZATORI: bracciale e nucleo
def bracciale_(nome,t,sig,cor=None):
    P=Pezzo('Bracciale%s_%d'%(nome,t)); r=.060; P.add(tubo([(0,.055,0),(0,.175,0)],[r,r*1.06],16,9,bugna=cor or (lambda q,a:1)),'cuoio' if t<2 else 'acciaio'); [P.add(tornio([(r*.97,y-.010),(r*1.15,y),(r*.97,y+.010)],18),T(t) if t else 'acciaio2') for y in (.055,.175)]
    for i in range(3): a=TAU*i/3; d=V3(math.sin(a),0,math.cos(a)); metti(P,sig,base(d),d*r*1.04+V3(0,.115,0),.036 if t else .030)
    if t>=2: [P.add(tubo([(math.sin(a)*r,.06,math.cos(a)*r),(math.sin(a)*r*1.35,-.02,math.cos(a)*r*1.35),(math.sin(a)*r*1.15,-.10,math.cos(a)*r*1.15)],[.012,.010,.002],6,8),'oro') for a in [TAU*(i+.5)/4 for i in range(4)]]
    if t>=3: [P.add(tubo([(math.sin(a)*r,.175,math.cos(a)*r),(math.sin(a)*r*1.5,.205,math.cos(a)*r*1.5),(math.sin(a)*r*1.6,.26,math.cos(a)*r*1.6)],[.010,.008,.002],6,6),'oro') for a in [TAU*i/6 for i in range(6)]]
    return P
def Q_(p,s,ol=True): P=Pezzo('q'); P.add(p,s,ol=ol); return P
def b_teschio(t): return bracciale_('Teschio',t,Q_(sfera((0,0,.1),(.55,.65,.45),9,6),'osso'),lambda q,a:1+.06*abs(math.sin(q*3*PI)))
def b_stella(t): return bracciale_('Stella',t,Q_(stella((0,0,0),1.,.42,5,.45),'gemma' if t else 'acciaio2'))
def b_fiamma(t): return bracciale_('Fiamma',t,Q_(tubo([(0,-.7,.1),(.15,-.1,.2),(-.1,.4,.15),(.05,1.0,0)],[.30,.48,.30,.02],7,7,flat=.5,su=(0,0,1)),'gemma' if t else 'acciaio2'),lambda q,a:1+.05*math.sin(a*6+q*5))
def b_occhio(t): P=Pezzo('q'); P.add(sfera((0,0,0),(.95,.62,.35),12,7),'bianco'); P.add(sfera((0,0,.24),(.36,.42,.18),9,6),'gemma',ol=False); return bracciale_('Occhio',t,P)
def b_astro(t): P=Pezzo('q'); P.add(toro((0,0,0),.80,.14,'z',16,5),T(t) if t else 'acciaio2'); P.add(sfera((0,0,.05),(.34,.34,.30),9,6),'gemma' if t else 'acciaio2',ol=False); return bracciale_('Astrolabio',t,P,lambda q,a:1+.04*math.cos(a*8))
def n_teschio(t):
    P=Pezzo('NucleoTeschio_%d'%t); metti(P,teschio(tri=700),None,(0,.015,-.004),.27); P.add(tubo([(0,-.045,.0),(.012,.02,0),(-.008,.07,.0),(.0,.115,0)],[.02,.03,.02,.002],8,8),'gemma',ol=False)
    if t>=1: P.add(muovi(toro((0,0,0),.108,.006,'y',30,6),euler(.25)),T(t)); [P.add(sfera(euler(.25)@V3(math.sin(a)*.108,0,math.cos(a)*.108),.012,7,5),'osso' if t<2 else 'gemma',ol=False) for a in [TAU*i/6 for i in range(6)]]
    if t>=2: [P.add(tubo([(s*.050,.075,-.01),(s*.085,.115,-.015),(s*.080,.165,.0)],[.018,.014,.002],7,8),'oro') for s in (-1,1)]
    if t>=3: P.add(tornio([(.052,.082),(.058,.080),(.058,.100),(.052,.100)],16,tappi=False),'oro'); [P.add(tubo([(math.sin(a)*.055,.095,math.cos(a)*.055),(math.sin(a)*.062,.145,math.cos(a)*.062)],[.012,.002],5,3),'oro') for a in [TAU*(i+.5)/6 for i in range(6)]]
    return P
def n_stella(t):
    P=Pezzo('NucleoStella_%d'%t); D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; [P.add(tubo([V3(*d)*.018,V3(*d)*.045,V3(*d)*(.120 if t<2 else .135)],[.030,.026,.001],4,5),'gemma' if t else 'acciaio',ol=True) for d in D]
    if t>=1: [P.add(tubo([V3(*d)*.02,V3(*d)*.030,V3(*d)*.050],[.020,.017,.001],4,4),'oro') for d in [(x,y,z) for x in (-1,1) for y in (-1,1) for z in (-1,1)]]
    P.add(sfera((0,0,0),.036,12,8),'gemma',ol=False)
    if t>=2: P.add(muovi(toro((0,0,0),.105,.0055,'y',32,6),euler(.5)),'oro')
    if t>=3: P.add(muovi(toro((0,0,0),.125,.0055,'y',32,6),euler(-.5)),'oro'); [P.add(muovi(stella((0,0,0),.020,.008,5,.010),None,euler(.5)@V3(math.sin(a)*.105,0,math.cos(a)*.105)),'gemma',ol=False) for a in [TAU*i/5 for i in range(5)]]
    return P
def n_fiamma(t):
    P=Pezzo('NucleoFiamma_%d'%t); P.add(tubo([(0,-.085,0),(.010,-.03,0),(-.008,.04,.004),(.006,.10,0),(0,.150,0)],[.022,.056,.046,.022,.001],12,16),'gemma',ol=False); n=3+t
    for i in range(n): a=TAU*i/n; d=V3(math.sin(a),0,math.cos(a)); g=V3(d[2],0,-d[0]); P.add(tubo([d*.030+V3(0,-.075,0),d*.070+V3(0,-.03,0)+g*.015,d*.060+V3(0,.03,0)-g*.010,d*.072+V3(0,.090,0)+g*.012],[.014,.021,.015,.001],7,12),'stoffa' if i%2 else ('oro' if t else 'acciaio2'))
    P.add(tornio([(.010,-.115),(.040,-.105),(.052,-.085),(.044,-.070),(.020,-.075)],16),'oro' if t else 'acciaio2')
    if t>=2: P.add(toro((0,-.02,0),.098,.0055,'y',30,6),'oro')
    if t>=3: [P.add(sfera((math.sin(a)*.098,-.02,math.cos(a)*.098),.014,8,6),'gemma',ol=False) for a in [TAU*i/5 for i in range(5)]]
    return P
def n_occhio(t):
    P=Pezzo('NucleoOcchio_%d'%t); P.add(sfera((0,0,0),.068,20,13),'bianco'); P.add(sfera((0,0,.036),(.040,.040,.038),16,10),'gemma',ol=False); P.add(sfera((0,0,.062),(.015,.026,.014),10,7),'scuro',ol=False); fer='acciaio2' if t==0 else 'oro'
    for s in (-1,1): P.add(tubo([(-.090,0,.0),(-.045,s*.055,.042),(.045,s*.055,.042),(.090,0,.0)],[.006,.013,.013,.006],8,16),fer)
    if t>=1: [P.add(tubo([(x,.060-abs(x)*.25,.035),(x*1.25,.090-abs(x)*.2,.045),(x*1.4,.115-abs(x)*.2,.040)],[.007,.006,.001],5,5),fer) for x in (-.045,-.015,.015,.045)]
    if t>=2: P.add(toro((0,0,0),.112,.0055,'z',32,6),'oro'); [P.add(prisma((math.sin(a)*.112,math.cos(a)*.112-.018,0),(0,1,0),.036,.009,4),'gemma',ol=False) for a in [TAU*(i+.5)/4 for i in range(4)]]
    if t>=3: [P.add(muovi(lama([(0,-.112),(0,-.14),(0,-.175)],[.012,.012,0],[.012,.012,0],[.012,.010,.002],5,'rombo'),euler(0,0,a)@euler(0,PI/2,0)),'oro') for a in [TAU*i/8 for i in range(8)]]
    return P
def n_astro(t):
    P=Pezzo('NucleoAstrolabio_%d'%t); fer='acciaio2' if t==0 else 'oro'; P.add(sfera((0,0,0),.040,16,10),'gemma',ol=False); P.add(toro((0,0,0),.041,.006,'y',18,5),fer)
    for i,(R,q) in enumerate(((.072,(0,0,.4)),(.092,(1.2,0,.2)),(.112,(.4,0,1.3)),(.130,(-.7,0,.5)))[:2+min(t,2)]): B=euler(*q); P.add(muovi(toro((0,0,0),R,.0065,'y',32,6),B),fer if i%2==0 else ('acciaio' if t else 'acciaio2')); P.add(sfera(B@V3(R*.8,0,R*.6),.0155,9,6),'gemma' if i%2 else 'bianco',ol=False)
    if t>=3: [P.add(stella((math.sin(a)*.112,.0,math.cos(a)*.112),.018,.007,5,.010),'oro',ol=False) for a in [TAU*i/7 for i in range(7)]]
    return P
def gira(f,R):
    def g(t): P=f(t); P.p=[(muovi((q[0],q[1]),R)[0],*q[1:]) for q in P.p]; return P
    g.__name__=f.__name__; return g
_SU=euler(PI,0,0)
n_teschio,n_occhio,n_fiamma=gira(n_teschio,euler(0,0,PI)@euler(0,PI/2,0)),gira(n_occhio,euler(0,0,PI)@euler(0,PI/2,0)),gira(n_fiamma,_SU)
N7={'spada':[gladio,flamberga,scimitarra,claymore,khopesh],'ascia':[tomahawk,boia,asciapicca,bardica,cornuta],'lancia':[partigiana,naginata,corsesca,giavellotto,giostra],'pugnali':[sai,karambit,katar,kukri,zanne],'martello':[flangiata,pietra,campana,incudine,stellamattino],
 'falce':[dentata,falceossa,falceluna,falceganci,falcealata],'katana':[zanbato,shikomi,kogarasu,nami,noveanelli],'pugni':[ariete,pugnopietra,lamepolso,puntali,bende],'arco':[arcocorna,arcoalato,doppiacorda,arcoserpe,arcorami],'bastone':[b_teschio,b_stella,b_fiamma,b_occhio,b_astro],'nucleo':[n_teschio,n_stella,n_fiamma,n_occhio,n_astro]}
if __name__=='__main__':
    import traceback
    D=sys.argv[1]; solo=sys.argv[2:] or [k for k in N7 if k!='nucleo']
    for k in solo:
        R={}
        for kk in ((k,'nucleo') if k=='bastone' else (k,)):
            lim=2800 if kk in('pugnali','pugni','bastone','nucleo') else 4200; o=[]
            for i,f in enumerate(N7[kk]):
                for t in range(4):
                    try: pulisci(); P=f(t); ob=P.oggetto(tri=lim+t*250); j,nv,nt=esporta(ob,False,.14); R['%s%d_%d'%(kk,7+i,t)]=j; o.append(nt)
                    except Exception as e: print('ERR',kk,f.__name__,t,repr(e)[:160]); traceback.print_exc(limit=-2)
            print(kk,o,flush=True)
        json.dump({'r':R},open(os.path.join(D,'armipiu_%s-3.json'%k),'w'))
