"""Le Cantine (piani 1-10 della prima torre): cinque stanze diverse sotto le stesse volte, e i pezzi con cui si scrive il numero del piano.
Misure del gioco (un eroe è alto 1,9), il muro sta a z=0 e la stanza è verso +z. Stessi nomi di colore di cantina.py."""
from lib import *
from cantina import B,asse,pietra,slp,candela,arcopietre,R_
def cil(a,b,r,n=8): return tubo([a,b],[r,r],n,2)
def cranio(P,c,k=1.,R=None,mandibola=.0,slot='osso'):
    R=np.eye(3) if R is None else R; q=lambda p:muovi(p,R,c,k)
    P.add(q(rumore(sfera((0,.06,-.01),(.115,.12,.135),14,10),.006,6)),slot); P.add(q(rumore(scatola((0,-.035,.055),(.13,.10,.11),.03,2),.005,8)),slot)
    for s in(-1,1): P.add(q(sfera((s*.046,.035,.105),(.032,.034,.03),8,6)),'scuro',ol=False); P.add(q(sfera((s*.088,-.005,.06),(.03,.022,.05),8,5)),slot)
    P.add(q(muovi(piastra([(-.014,0),(.014,0),(0,.034)],.02,.002,'xy'),None,(0,-.022,.112))),'scuro',ol=False)
    P.add(q(scatola((0,-.108-mandibola,.045),(.112,.036,.10),.014,2)),slot)
    for i in range(4): P.add(q(B((-.036+i*.024,-.083,.108),(.017,.022,.012),.003)),'lana',ol=False)
def osso(P,a,b,r=.028):
    a,b=np.array(a,float),np.array(b,float); P.add(tubo([a,lerp(a,b,.18),lerp(a,b,.5),lerp(a,b,.82),b],[r*1.25,r*.8,r*.72,r*.8,r*1.25],7,7),'osso')
    for p in(a,b): P.add(sfera(p,r*1.45,7,5),'osso')
def anello(c,r,s,asse_='z',slot='acciaio2'): return toro(c,r,s,asse_,14,5)
def catena(P,a,b,n,r=.05):
    a,b=np.array(a,float),np.array(b,float)
    for i in range(n): P.add(muovi(toro((0,0,0),r,r*.28,'z',10,5,sx=1,sz=1.5),euler(0,PI/2*(i%2),0),lerp(a,b,(i+.5)/n)),'acciaio2',ol=i%2==0)
# ------------------------------------------------------------ la stanza
def pilastro():
    """lesena alta con mensola: da qui partono gli archi"""
    P=Pezzo('pilastro'); pietra(P,(0,.16,.16),(1.12,.32,.66),'capelli'); pietra(P,(0,.42,.13),(.96,.20,.54),'pelo'); y=.53; k=0
    while y<6.55:
        h=min(R_.uniform(.50,.68),6.62-y)
        if k%2: pietra(P,(-.21,y+h/2,.10),(.42,h-.02,.42),slp()); pietra(P,(.22,y+h/2,.10),(.40,h-.02,.42),slp())
        else: pietra(P,(0,y+h/2,.10),(.84,h-.02,.44),slp())
        y+=h; k+=1
    pietra(P,(0,6.74,.14),(.94,.20,.54),'capelli'); pietra(P,(0,6.95,.19),(1.10,.22,.66),'pelo'); pietra(P,(0,7.16,.22),(1.24,.18,.74),'capelli'); return P,1050
def arcata():
    """arco fra due lesene: mezza larghezza 4,6, alto 3,2 sopra le mensole"""
    P=Pezzo('arcata'); arcopietre(P,0,0,.12,4.6,3.2,.50,.56,27); return P,1300
def finestra():
    """strombo di pietra con inferriata: si mette sopra la finestra che c'è già (2,6 x 4)"""
    P=Pezzo('finestra')
    for s in(-1,1):
        for k in range(6): pietra(P,(s*(1.40+(.05 if k%2 else 0)),-1.72+k*.50,.02),(.42 if k%2 else .34,.48,.36),slp(),.018)
    arcopietre(P,0,1.02,.02,1.42,1.16,.36,.36,11); pietra(P,(0,-2.06,.16),(3.4,.26,.62),'pelo')
    for x in(-.75,-.25,.25,.75): P.add(tubo([(x,-1.95,-.02),(x,2.05-.62*abs(x)**2,-.02)],[.040,.040],6,2),'acciaio2')
    for y in(-1.0,0,1.0): P.add(tubo([(-1.22,y,.02),(1.22,y,.02)],[.032,.032],6,2),'acciaio2')
    for x in(-.75,-.25,.25,.75):
        for y in(-1.0,0,1.0): P.add(sfera((x,y,.02),.058,6,4),'acciaio',ol=False)
    return P,1500
def nicchia():
    """rientranza ad arco nel muro, buia, col suo gradino: dentro ci sta una botte o un sacco"""
    P=Pezzo('nicchia'); P.add(piastra([(-1.05,0),(1.05,0),(1.05,1.75)]+[(math.cos(t)*1.05,1.75+math.sin(t)*1.0) for t in np.linspace(.15,PI-.15,12)]+[(-1.05,1.75)],.04,.0,'xy'),'scuro',ol=False)
    for s in(-1,1):
        for k in range(4): pietra(P,(s*(1.20+(.05 if k%2 else 0)),.24+k*.44,.10),(.44 if k%2 else .36,.42,.40),slp(),.02)
    arcopietre(P,0,1.78,.10,1.20,1.12,.40,.38,11); pietra(P,(0,.05,.18),(2.8,.12,.62),'capelli'); return P,1100
def grata():
    """scolo nel muro con le sbarre, il muschio e due occhietti che guardano"""
    P=Pezzo('grata'); P.add(piastra([(-.62,0),(.62,0),(.62,.34)]+[(math.cos(t)*.62,.34+math.sin(t)*.50) for t in np.linspace(.2,PI-.2,9)]+[(-.62,.34)],.04,0,'xy'),'scuro',ol=False)
    arcopietre(P,0,.34,.08,.74,.62,.30,.26,9); 
    for s in(-1,1): pietra(P,(s*.75,.17,.08),(.30,.36,.32),slp())
    for i in range(5): x=-.44+i*.22; P.add(tubo([(x,.0,.08),(x,.36+math.sqrt(max(0,.36-x*x))*.8,.08)],[.028,.028],6,2),'acciaio2')
    P.add(tubo([(-.60,.42,.10),(.60,.42,.10)],[.022,.022],6,2),'acciaio2')
    for s in(-1,1): P.add(sfera((.12+s*.055,.27,.03),(.026,.032,.02),6,5),'gemma',ol=False)
    for i in range(9): a=i*2.4; P.add(sfera((-.55+R_.random()*1.1,-.0+R_.random()*.04,.20+R_.random()*.14),(R_.uniform(.06,.13),.03,.07),7,4),'stoffa2',ol=False)
    return P,1100
# ------------------------------------------------------------ 1 · le botti
def bottegigante():
    """la botte del castellano: il fondo sporge dal muro, con la spina, la data e la scaletta"""
    P=Pezzo('bottegigante'); cy=2.05; R=1.86
    for i in range(30):
        a=TAU*i/30; w=TAU/30*.5*.96; G=[]
        for k in range(5): t=k/4; r=R+.10*math.sin(t*PI*.6); G.append([(math.sin(a+d)*(r+e),cy+math.cos(a+d)*(r+e),1.05-t*1.0) for d,e in((-w,-.10),(-w,0),(0,.012),(w,0),(w,-.10))])
        W,F=griglia(np.array(G)); P.add(rumore((W,F+[(0,1,2,3,4)]),.012,4,i),'cuoio2' if i%5 else 'cuoio')
    P.add(tornio([(1.76,.86),(.01,.86)],28,asse='z',c=(0,cy,0)),'cuoio')
    for i in range(11):
        x=-1.50+i*.30; h=math.sqrt(max(.03,1.72**2-x*x)); P.add(rumore(B((x,cy,.90),(.285,h*2,.08),.016),.010,3,i),'cuoio2' if i%3 else 'cuoio')
    P.add(toro((0,cy,.98),1.76,.070,'z',34,6),'cuoio'); asse(P,(0,cy+.72,.97),(2.9,.24,.09),'cuoio'); asse(P,(0,cy-.72,.97),(2.9,.24,.09),'cuoio')
    for z,r in((.94,1.88),(.42,1.955)): P.add(tornio([(r,z-.07),(r+.035,z-.07),(r+.035,z+.07),(r,z+.07)],34,asse='z',c=(0,cy,0),tappi=False),'acciaio2')
    for k in range(12): a=TAU*k/12; P.add(sfera((math.sin(a)*1.925,cy+math.cos(a)*1.925,.94),.038,6,4),'acciaio',ol=False)
    P.add(muovi(tornio([(.46,0),(.46,.05),(.40,.08)],20,asse='z'),None,(0,cy,.96)),'cuoio')
    # grappolo inciso, dorato
    for r,n in((0,4),(1,3),(2,2),(3,1)):
        for j in range(n): P.add(sfera(((j-(n-1)/2)*.15,cy+.13-r*.125,1.07),(.074,.074,.05),9,6),'stoffa',ol=False)
    P.add(tubo([(0,cy+.20,1.06),(.03,cy+.33,1.08)],[.022,.018],6),'stoffa2'); P.add(muovi(sfera((0,0,0),(.13,.06,.025),8,5),euler(0,0,.6),(.14,cy+.27,1.06)),'stoffa2')
    P.add(tubo([(0,cy-1.12,.92),(0,cy-1.14,1.28)],[.075,.055],8),'oro'); P.add(tubo([(0,cy-1.04,1.20),(0,cy-1.32,1.20)],[.040,.034],7),'oro'); P.add(B((0,cy-.99,1.20),(.24,.05,.06)),'oro')
    P.add(sfera((0,cy-1.40,1.20),(.03,.05,.03),7,5),'stoffa',ol=False)
    for s in(-1,1): P.add(muovi(piastra([(0,0),(.9,0),(.9,.95),(.62,.80),(0,.14)],.7,.03,'xy'),None if s>0 else np.diag([-1.,1,1]),(s*.72,0,.50)),'cuoio')
    # secchio sotto la spina
    P.add(rumore(tornio([(.19,0),(.25,.34),(.22,.34),(.17,.05)],14,c=(0,0,1.24)),.006,5),'cuoio2'); P.add(toro((0,.24,1.24),.236,.016,'y',16,5),'acciaio2'); P.add(tornio([(.215,.27),(.01,.275)],14,c=(0,0,1.24)),'stoffa',ol=False)
    return P,3600
def scaletta():
    """scala a pioli appoggiata al muro"""
    P=Pezzo('scaletta')
    for s in(-1,1): P.add(tubo([(s*.30,0,.75),(s*.27,3.5,.10)],[.05,.045],7,5),'cuoio')
    for i in range(8): t=(i+.7)/8.4; P.add(tubo([(-.32,t*3.5,lerp(.75,.10,t)+.02),(.32,t*3.5+R_.uniform(-.02,.02),lerp(.75,.10,t)+.02)],[.034,.034],6,3),'cuoio2')
    return P,620
def cantinetta():
    """scaffale a losanghe pieno di bottiglie viste dal fondo"""
    P=Pezzo('cantinetta'); w,h=2.5,2.3
    P.add(B((0,h/2,.04),(w,h,.06)),'scuro',ol=False)
    for s in(-1,1): asse(P,(s*(w/2),h/2,.26),(.12,h+.10,.56),'cuoio')
    for y in(.06,h): asse(P,(0,y,.26),(w+.12,.12,.58),'cuoio')
    d=.58; 
    for s in(-1,1):
        for k in range(-5,10):
            pts=[]                                             # assicelle diagonali tagliate al bordo
            for t in np.linspace(-3,3,121):
                x,y=k*d/ math.sqrt(2)*1.0+s*t*.7071-w/2+.55,t*.7071+h/2
                if abs(x)<w/2-.07 and .12<y<h-.06: pts.append((x,y))
            if len(pts)>6: a,b=pts[0],pts[-1]; L=math.dist(a,b); P.add(muovi(scatola((0,0,0),(L,.035,.40),.006,1),euler(0,0,math.atan2(b[1]-a[1],b[0]-a[0])),((a[0]+b[0])/2,(a[1]+b[1])/2,.26)),'cuoio2',ol=False)
    for r in range(9):
        for c in range(6):
            x,y=-w/2+.27+c*.41+(.205 if r%2 else 0),.27+r*.225
            if abs(x)<w/2-.16 and y<h-.14 and R_.random()<.80:
                s=R_.choice(('stoffa2','stoffa2','iride','stoffa')); P.add(tornio([(.085,.40),(.092,.42),(.085,.445),(.045,.42),(.01,.43)],10,asse='z',c=(x,y,.05)),s); P.add(tornio([(.092,.10),(.092,.42)],10,asse='z',c=(x,y,.05),tappi=False),s,ol=False)
    return P,3700
def tavolaccio():
    """tavolo da osteria con lo scheletro che si è addormentato sul boccale"""
    P=Pezzo('tavolaccio')
    for i in range(4): asse(P,(R_.uniform(-.02,.02),.92,-.33+i*.22),(2.3,.085,.21),'cuoio2')
    for s in(-1,1):
        for z in(-.26,.26): P.add(tubo([(s*1.02,0,z*1.15),(s*.88,.90,z)],[.055,.055],7,4),'cuoio')
        asse(P,(s*.94,.34,0),(.09,.09,.62),'cuoio')
    asse(P,(0,.34,0),(1.8,.08,.08),'cuoio'); asse(P,(0,.50,-.62),(1.9,.09,.32),'cuoio')
    for s in(-1,1): asse(P,(s*.75,.24,-.62),(.10,.46,.28),'cuoio')
    # lui: seduto dietro, busto piegato, testa sulle braccia
    for i in range(6): t=i/5; P.add(sfera((-.30+.02*t,.62+t*.62,-.62+t*t*.34),(.05,.045,.05),7,5),'osso')
    for i in range(4): t=.45+i*.15; c=(-.29,.62+t*.62,-.60+t*t*.34); P.add(muovi(toro((0,0,0),.19-.012*i,.020,'y',16,5,sz=.68),euler(.45,0,0),c),'osso')
    P.add(muovi(toro((0,0,0),.15,.045,'y',14,6,sz=.62),None,(-.30,.60,-.60)),'osso')
    for s in(-1,1): osso(P,(-.28+s*.24,1.22,-.36),(-.28+s*.38,1.01,-.10)); osso(P,(-.28+s*.38,1.01,-.10),(-.28+s*.06,1.0,.10),.024)
    cranio(P,(-.26,1.14,-.02),1.18,euler(.25,.35,.30))
    P.add(rumore(tornio([(.10,.96),(.115,1.0),(.10,1.20),(.085,1.20),(.08,1.02)],12,c=(.32,0,.12)),.004,6),'cuoio2'); 
    for y in(1.0,1.15): P.add(toro((.32,y,.12),.112,.012,'y',14,4),'acciaio2')
    P.add(tubo([(.42,1.16,.12),(.52,1.15,.12),(.52,1.04,.12),(.42,1.03,.12)],[.018]*4,6,9),'cuoio2'); P.add(rumore(sfera((.32,1.20,.12),(.10,.05,.10),10,5),.02,8),'lana',ol=False)
    P.add(muovi(rumore(tornio([(.10,0),(.115,.04),(.10,.24),(.085,.24),(.08,.06)],12),.004,6),euler(PI/2-.05,0,.5),(.66,1.07,-.12)),'cuoio2'); P.add(sfera((.80,.968,.12),(.16,.012,.10),12,4),'stoffa',ol=False)
    candela(P,(.92,.965,-.20),.20,.05); candela(P,(-.86,.965,.05),.14,.055)
    for i in range(3): P.add(muovi(B((0,0,0),(.13,.008,.18),.002),euler(0,.4*i-.3,0),(-.62+i*.07,.972+i*.006,.22)),'lana',ol=False)
    return P,4300
# ------------------------------------------------------------ 2 · la dispensa
def formaggi():
    """ripiani di forme di formaggio, una già tagliata, col topo che ci ha provato"""
    P=Pezzo('formaggi'); w=2.5
    for s in(-1,1): asse(P,(s*w/2,1.45,.26),(.12,2.9,.50),'cuoio')
    for y in(.10,.82,1.54,2.26,2.90): asse(P,(0,y,.26),(w,.08,.54),'cuoio2')
    def forma(x,y,r,h,c): P.add(rumore(tornio([(r-.03,0),(r,.04),(r+.008,h*.5),(r,h-.04),(r-.03,h)],18,c=(x,y,.28)),.010,4,int(x*9+y*7)),c)
    for y,L in((.14,[(-.82,.27,.24,'stoffa3'),(-.20,.26,.20,'oro'),(.42,.25,.24,'stoffa3'),(.95,.20,.18,'lana')]),(.86,[(-.88,.23,.18,'lana'),(-.36,.24,.20,'stoffa3'),(.86,.27,.22,'oro')]),(1.58,[(-.80,.28,.24,'oro'),(-.18,.24,.18,'stoffa3'),(.40,.23,.20,'lana'),(.93,.21,.18,'stoffa3')]),(2.30,[(-.84,.23,.20,'stoffa3'),(-.30,.22,.18,'lana'),(.72,.27,.22,'stoffa3')])):
        for x,r,h,c in L: forma(x,y,r,h,c)
    for x,y,r,c in((-.82,.38,.24,'oro'),(-.80,1.82,.23,'lana'),(.86,1.08,.22,'stoffa3')): forma(x,y,r,.17,c)
    # quella tagliata, coi buchi
    P.add(piastra([(0,0)]+[(math.cos(t)*.27,math.sin(t)*.27) for t in np.linspace(-.3,PI+1.0,18)],.20,.01,'xy'),'oro'); w_,f_=P.p[-1][:2]; P.p[-1]=(np.c_[w_[:,0]+.28,w_[:,2]+.97,-w_[:,1]+.26],[q[::-1] for q in f_])+P.p[-1][2:]
    for x,y,z in((.36,1.0,.44),(.22,.94,.47),(.44,.92,.38)): P.add(sfera((x,y,z),.030,7,5),'cuoio2',ol=False)
    P.add(tubo([(.10,2.36,.42),(.16,2.42,.50),(.30,2.36,.55)],[.10,.10,.04],9,7),'capelli'); 
    for s in(-1,1): P.add(sfera((.20+s*.05,2.49,.47),(.045,.050,.018),8,6),'bocca')
    P.add(sfera((.315,2.36,.56),.018,6,4),'scuro',ol=False); P.add(tubo([(.05,2.34,.40),(-.02,2.24,.56),(-.05,2.05,.58),(.0,1.92,.57)],[.016,.013,.010,.005],5,10),'bocca')
    return P,4200
def trave():
    """trave lunga con prosciutti, salami, trecce d'aglio e peperoncini"""
    P=Pezzo('trave'); asse(P,(0,0,0),(5.0,.16,.16),'cuoio'); 
    for s in(-1,1): asse(P,(s*2.2,.30,-.10),(.10,.75,.10),'cuoio',euler(-.45,0,0))
    def corda(x,l): P.add(tubo([(x,-.05,0),(x,-l,0)],[.012,.012],4,2),'lana',ol=False)
    def pro(x,k,s): corda(x,.22); P.add(muovi(rumore(tornio([(.02,-.92),(.15,-.84),(.20,-.66),(.15,-.46),(.055,-.28),(.04,-.16)],13),.022,4,s),None,(x,0,0),(k,k,k*.72)),'bocca'); P.add(sfera((x,-.17*k,0),.055*k,7,5),'osso')
    def sal(x,l,c): corda(x,.14); P.add(rumore(tubo([(x,-.14,0),(x+.02,-.14-l/2,.02),(x,-.14-l,0)],[.05,.085,.05],9,8),.008,9),c); [P.add(toro((x+.01,-.14-l*t,.01),.085,.009,'y',10,4),'lana',ol=False) for t in(.25,.5,.75)]
    pro(-2.1,1.05,1); pro(1.25,.95,5); pro(2.12,1.1,8); sal(-1.42,.62,'stoffa'); sal(-1.14,.50,'stoffa'); sal(.42,.70,'stoffa'); sal(.72,.55,'cuoio')
    for x in(-.58,1.72):
        corda(x,.10)
        for i in range(12): a=i*2.1; P.add(rumore(sfera((x+math.sin(a)*.065,-.14-i*.062,math.cos(a)*.065),(.066,.058,.066),7,5),.01,7,i),'lana',ol=i%2==0)
    for x in(-.12,):
        corda(x,.10)
        for i in range(14): a=i*2.4; y=-.12-i*.045; P.add(tubo([(x,y,0),(x+math.sin(a)*.09,y-.05,math.cos(a)*.09),(x+math.sin(a)*.11,y-.15,math.cos(a)*.11)],[.018,.022,.004],5,5),'stoffa',ol=False)
    return P,3600
def mensola():
    """mensola a muro con vasi, conserve e una lanterna"""
    P=Pezzo('mensola'); asse(P,(0,0,.24),(2.4,.09,.46),'cuoio2')
    for s in(-1,1): P.add(piastra([(0,0),(0,-.42),(.08,-.40),(.36,-.06),(.36,0)],.08,.01,'yz'),'cuoio'); P.p[-1]=(P.p[-1][0]*(1,1,1)+np.array((s*.88,-.04,.02)),)+P.p[-1][1:]
    def vaso(x,r,h,c,t='cuoio'): P.add(tornio([(r*.9,.045),(r,.08),(r,h*.78),(r*.72,h*.90),(r*.72,h)],12,c=(x,0,.25)),c); P.add(tornio([(r*.80,h),(r*.82,h+.05),(r*.4,h+.06)],12,c=(x,0,.25)),t)
    for x,r,h,c in((-1.02,.11,.36,'stoffa'),(-.76,.12,.44,'oro'),(-.48,.10,.30,'stoffa2'),(.30,.13,.40,'pelle'),(.60,.10,.34,'stoffa'),(.86,.12,.30,'oro'),(1.08,.09,.42,'iride')): vaso(x,r,h,c,'stoffa' if c=='oro' else 'cuoio')
    P.add(muovi(rumore(sfera((0,0,0),(.17,.11,.13),12,8),.02,5),None,(-.12,.15,.26)),'stoffa3'); return P,1700
def farina():
    """sacchi impilati, uno è caduto e ha perso la farina"""
    P=Pezzo('farina')
    def sac(c,R,k,s): P.add(muovi(rumore(sfera((0,0,0),(.46,.24,.32),14,10),.045,3.4,s),R,c,k),'osso' if s%3 else 'lana'); P.add(muovi(rumore(tubo([(.42,0,0),(.52,.02,0),(.62,.03,0)],[.08,.05,.10],8,6),.02,6,s),R,c,k),'osso' if s%3 else 'lana'); P.add(muovi(toro((.52,.02,0),.055,.018,'x',10,5),R,c,k),'cuoio')
    sac((-.50,.22,.0),euler(0,.1,0),1,1); sac((.48,.22,-.04),euler(0,PI-.2,0),1,2); sac((-.02,.60,-.04),euler(0,.35,.04),1,3); sac((-.52,.24,.55),euler(0,-.4,0),.9,4); sac((1.30,.22,.30),euler(0,2.6,.1),.95,5); sac((.10,.97,-.06),euler(0,-.25,-.06),.88,7)
    P.add(rumore(sfera((.62,.02,.62),(.42,.10,.26),16,5),.03,5),'lana',ol=False); return P,2300
# ------------------------------------------------------------ 3 · torchio e alambicco
def torchio():
    """torchio da vino con la vite di legno e la vasca"""
    P=Pezzo('torchio')
    for s in(-1,1): asse(P,(s*1.02,1.35,0),(.24,2.7,.28),'cuoio'); asse(P,(s*1.02,.10,0),(.40,.20,.95),'cuoio')
    asse(P,(0,2.62,0),(2.5,.36,.36),'cuoio'); asse(P,(0,.40,0),(2.1,.20,.90),'cuoio2')
    for i in range(18):
        a=TAU*i/18; P.add(muovi(rumore(scatola((0,0,0),(.175,.92,.055),.012,1),.006,5,i),euler(0,a,0),(math.sin(a)*.60,1.02,math.cos(a)*.60)),'cuoio2' if i%4 else 'cuoio',ol=i%2==0)
    for y in(.72,1.02,1.32): P.add(tornio([(.628,y-.035),(.655,y-.035),(.655,y+.035),(.628,y+.035)],24,tappi=False),'acciaio2')
    P.add(rumore(sfera((0,1.44,0),(.55,.12,.55),16,6),.05,7),'stoffa'); P.add(tornio([(.54,1.52),(.56,1.56),(.56,1.66),(.50,1.70)],20),'cuoio')
    n=70; P.add(tubo([(0,1.68,0),(0,3.05,0)],[.095,.095],10,2),'cuoio2')
    P.add(tubo([(math.sin(i*.62)*.105,1.74+i*.0185,math.cos(i*.62)*.105) for i in range(n)],[.030],5,n),'cuoio2',ol=False)
    P.add(tubo([(-.85,2.22,.18),(.85,2.22,-.18)],[.055,.055],8,3),'cuoio')
    for s in(-1,1): P.add(sfera((s*.86,2.22,-s*.18),.085,8,6),'cuoio')
    P.add(tubo([(0,.46,.42),(0,.36,.72)],[.075,.06],7,3),'cuoio'); P.add(sfera((0,.24,.74),(.035,.10,.03),7,5),'stoffa',ol=False)
    P.add(rumore(tornio([(.25,0),(.32,.24),(.29,.24),(.23,.05)],14,c=(0,0,.82)),.006,5),'cuoio2'); P.add(toro((0,.15,.82),.30,.016,'y',16,4),'acciaio2'); P.add(tornio([(.28,.18),(.01,.185)],14,c=(0,0,.82)),'stoffa',ol=False)
    return P,4300
def tino():
    """tino basso pieno d'uva, con le impronte di chi la pesta"""
    P=Pezzo('tino')
    for i in range(20):
        a=TAU*i/20; P.add(muovi(rumore(scatola((0,0,0),(.27,.78+(.06 if i%5==0 else 0),.07),.014,1),.008,4,i),euler(0,a,0)@euler(.10,0,0),(math.sin(a)*.86,.40,math.cos(a)*.86)),'cuoio2' if i%4 else 'cuoio',ol=i%2==0)
    for y,r in((.18,.875),(.60,.93)): P.add(tornio([(r-.01,y-.04),(r+.022,y-.04),(r+.026,y+.04),(r,y+.04)],26,tappi=False),'acciaio2')
    P.add(tornio([(.84,.60),(.01,.62)],20),'stoffa',ol=False)
    for i in range(52): u=(i/52)**.5*.78; a=i*2.39996; P.add(sfera((math.cos(a)*u,.64+R_.uniform(0,.09)+.06*(1-u),math.sin(a)*u),R_.uniform(.065,.088),6,4),('stoffa','stoffa','iride','stoffa2')[i%9%4] if i%9<4 else 'stoffa',ol=False)
    for x,z,a in((.62,.62,.4),(-.72,.5,2.)): P.add(muovi(sfera((0,0,0),(.13,.05,.10),8,5),euler(0,a,.7),(x,.74,z)),'stoffa2')
    return P,6400
def alambicco():
    """alambicco di rame sul suo fornello, col serpentino e la goccia"""
    P=Pezzo('alambicco')
    for k in range(3):
        for i in range(8): a=TAU*(i+.5*(k%2))/8; pietra(P,(math.sin(a)*.42-.55,.13+k*.23,math.cos(a)*.42),(.33,.22,.20),slp(),.012,.03,euler(0,a,0))
    P.add(B((-.55,.20,.52),(.34,.30,.10)),'scuro',ol=False); P.add(rumore(sfera((-.55,.12,.54),(.15,.07,.06),8,5),.03,9),'gemma',ol=False)
    P.add(tornio([(.30,.70),(.46,.82),(.50,1.02),(.42,1.24),(.22,1.36),(.17,1.44),(.24,1.54),(.27,1.68),(.18,1.82),(.05,1.88)],22,c=(-.55,0,0)),'pelle')
    for y,r in((1.36,.225),(1.02,.505)): P.add(toro((-.55,y,0),r,.024,'y',22,5),'oro')
    P.add(tubo([(-.55,1.84,0),(-.30,2.02,0),(.20,1.92,0),(.58,1.62,0),(.62,1.44,0)],[.10,.085,.065,.050,.045],9,16),'pelle')
    P.add(rumore(tornio([(.34,.0),(.38,.10),(.38,1.22),(.34,1.26),(.32,1.20)],18,c=(.62,0,0)),.006,4),'cuoio2')
    for y in(.18,.62,1.08): P.add(tornio([(.385,y-.035),(.405,y-.035),(.405,y+.035),(.385,y+.035)],20,c=(.62,0,0),tappi=False),'acciaio2')
    P.add(tornio([(.33,1.17),(.01,1.18)],16,c=(.62,0,0)),'iride',ol=False); P.add(tubo([(.62,.30,.36),(.62,.28,.56),(.62,.20,.60)],[.035,.030,.026],7,6),'pelle')
    P.add(tornio([(.09,0),(.13,.03),(.13,.12),(.05,.19),(.05,.24)],12,c=(.62,0,.66)),'stoffa2'); return P,3400
def cassetta():
    """cassette d'uva e di mele una sull'altra"""
    P=Pezzo('cassetta')
    def cas(x,y,z,a,c,c2):
        R=euler(0,a,0)
        for s in(-1,1):
            for k in range(2): P.add(muovi(rumore(scatola((0,.10+k*.15,s*.25),(.86,.12,.035),.008,1),.005,5,k),R,(x,y,z)),'cuoio2'); 
            P.add(muovi(scatola((s*.42,.17,0),(.035,.32,.48),.008,1),R,(x,y,z)),'cuoio')
        P.add(muovi(scatola((0,.03,0),(.84,.04,.48),.006,1),R,(x,y,z)),'cuoio')
        for i in range(24): P.add(muovi(sfera((-.34+(i%6)*.135+R_.uniform(-.02,.02),.29+R_.uniform(0,.05)+(.05 if i>17 else 0),-.17+(i//6%3)*.16),R_.uniform(.080,.095),6,4),R,(x,y,z)),c if i%7 else c2,ol=False)
    cas(-.42,0,0,.08,'stoffa','stoffa2'); cas(.52,0,.05,-.12,'stoffa2','stoffa3'); cas(.02,.36,0,.22,'stoffa','iride'); return P,6000
# ------------------------------------------------------------ 4 · legna e carbone
def legnaia():
    """catasta alta fra due pali, con l'accetta dimenticata"""
    P=Pezzo('legnaia')
    for s in(-1,1): asse(P,(s*1.42,1.25,.40),(.13,2.5,.13),'cuoio')
    asse(P,(0,.06,.30),(2.9,.12,.70),'cuoio'); y=.28; r_=0
    while y<2.3:
        x=-1.26+(.14 if r_%2 else 0)
        while x<1.28:
            r=R_.uniform(.125,.165); z=R_.uniform(.60,.72); P.add(tornio([(r,.12),(r*1.02,z)],7,asse='z',c=(x,y,0),tappi=False),'cuoio'); P.add(tornio([(r*1.02,z),(r*.80,z+.012)],7,asse='z',c=(x,y,0),tappi=False),'cuoio',ol=False); P.add(tornio([(r*.80,z+.012),(r*.45,z+.016)],7,asse='z',c=(x,y,0),tappi=False),'stoffa3',ol=False); P.add(tornio([(r*.45,z+.016),(r*.30,z+.018)],7,asse='z',c=(x,y,0),tappi=False),'cuoio2',ol=False); P.add(tornio([(r*.30,z+.018),(.01,z+.02)],7,asse='z',c=(x,y,0),tappi=False),'stoffa3',ol=False); x+=.285
        y+=.262; r_+=1
    P.add(B((0,1.2,.20),(2.7,2.2,.05)),'scuro',ol=False); return P,7000
def ceppo():
    """ceppo da spaccalegna con l'ascia piantata e le schegge"""
    P=Pezzo('ceppo'); P.add(rumore(tornio([(.46,0),(.40,.08),(.38,.50),(.36,.54)],16),.02,4),'cuoio'); P.add(tornio([(.345,.545),(.01,.555)],16),'stoffa3',ol=False)
    for r in(.12,.22): P.add(toro((0,.555,0),r,.010,'y',14,3),'cuoio2',ol=False)
    R=euler(0,0,-.55); P.add(muovi(tubo([(0,0,0),(.03,.5,0),(-.02,1.05,0)],[.032,.030,.036],7,8),R,(.02,.68,0)),'cuoio2'); P.add(muovi(piastra([(-.05,-.10),(.05,-.12),(.13,-.30),(-.20,-.26),(-.09,-.02),(-.09,.06),(.05,.06)],.055,.012,'xy'),R,(.03,.74,0)),'acciaio')
    for i in range(7): a=i*2.4; r=R_.uniform(.5,.9); P.add(muovi(scatola((0,0,0),(R_.uniform(.16,.30),.06,.08),.01,1),euler(0,a,.1),(math.cos(a)*r,.04,math.sin(a)*r*.6)),'stoffa3' if i%2 else 'cuoio2')
    for x,z,a in((-.95,.05,.2),(-.80,.32,-.5)): P.add(muovi(rumore(piastra([(-.13,0),(.13,0),(0,.20)],.62,.01,'xy'),.008,6),euler(0,a+PI/2,0),(x,0,z)),'cuoio2')
    return P,1500
def carbone():
    """mucchio di carbone contro il muro, con la pala e qualche brace viva"""
    P=Pezzo('carbone'); w,f=rumore(sfera((0,.02,.25),(1.45,.95,.75),22,12),.16,2.2,3); w[:,1]=np.maximum(w[:,1],0); P.add((w,f),'scuro')
    for i in range(54):
        a=i*2.39996; u=(i/54)**.5; x,z=math.cos(a)*u*1.42,.25+abs(math.sin(a))*u*.72; y=.95*math.sqrt(max(0,1-u*u))*.98; P.add(muovi(rumore(scatola((0,0,0),(R_.uniform(.16,.30),R_.uniform(.13,.22),R_.uniform(.15,.26)),.03,1),.02,5,i),euler(a,a*2,a*.7),(x,max(.06,y),z)),'capelli' if i%3 else 'acciaio2')
    for x,y,z in((.35,.62,.86),(-.42,.42,.92),(.05,.34,1.0)): P.add(rumore(sfera((x,y,z),.055,7,5),.02,9),'gemma',ol=False)
    P.add(tubo([(.78,.55,.62),(1.20,1.95,.12)],[.030,.032],7,4),'cuoio2'); P.add(muovi(piastra([(-.17,0),(.17,0),(.19,.34),(.10,.42),(-.10,.42),(-.19,.34)],.03,.008,'xy',bomb=.03),euler(-.35,0,2.85),(.72,.62,.66)),'acciaio'); return P,3600
def carriola():
    """carriola di legno col carico"""
    P=Pezzo('carriola'); P.add(toro((.95,.28,0),.23,.045,'z',18,6),'cuoio'); P.add(tornio([(.07,-.08),(.07,.08)],10,asse='z',c=(.95,.28,0)),'acciaio2')
    for k in range(4): a=PI*k/4; P.add(tubo([(.95-math.cos(a)*.22,.28-math.sin(a)*.22,0),(.95+math.cos(a)*.22,.28+math.sin(a)*.22,0)],[.022,.022],5,2),'cuoio2')
    for s in(-1,1): P.add(tubo([(.98,.28,s*.12),(.2,.44,s*.30),(-1.0,.58,s*.32)],[.038,.040,.034],7,8),'cuoio'); P.add(tubo([(-.42,.50,s*.30),(-.50,0,s*.32)],[.036,.034],6,3),'cuoio')
    W=np.array([[-.52,.50,-.28],[.50,.46,-.24],[.50,.46,.24],[-.52,.50,.28],[-.70,.92,-.40],[.74,.86,-.34],[.74,.86,.34],[-.70,.92,.40]]); 
    for q in((0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7),(0,3,2,1)): a=W[list(q)]; n_=np.cross(a[1]-a[0],a[2]-a[0]); n_/=np.linalg.norm(n_); P.add((np.vstack([a,a+n_*.04]),[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]),'cuoio2')
    for i in range(18): a=i*2.4; u=(i/18)**.5; P.add(muovi(rumore(scatola((0,0,0),(.24,.18,.20),.03,1),.02,5,i),euler(a,a*2,a),(math.cos(a)*u*.52,.86+.20*(1-u),math.sin(a)*u*.26)),'capelli' if i%3 else 'acciaio2')
    return P,2000
# ------------------------------------------------------------ 5 · le segrete
def cella():
    """cella nel muro: sbarre, il buio dietro e un prigioniero che si è fatto le ossa"""
    P=Pezzo('cella'); w=1.55; P.add(piastra([(-w,0),(w,0),(w,2.1)]+[(math.cos(t)*w,2.1+math.sin(t)*.9) for t in np.linspace(.12,PI-.12,14)]+[(-w,2.1)],.04,0,'xy'),'scuro',ol=False)
    for s in(-1,1):
        for k in range(5): pietra(P,(s*(w+.18+(.05 if k%2 else 0)),.24+k*.42,.16),(.50 if k%2 else .42,.40,.60),slp(),.02)
    arcopietre(P,0,2.12,.16,w+.18,1.06,.60,.42,13); pietra(P,(0,.05,.26),(3.9,.12,.80),'capelli')
    for i in range(9):
        x=-w+.18+i*(2*w-.36)/8; h=2.1+.9*math.sqrt(max(0,1-(x/w)**2)); piega=.10 if i==5 else 0
        P.add(tubo([(x,.08,.34),(x+piega,h*.45,.34+piega*.6),(x,h,.34)],[.042]*3,7,8),'acciaio2')
    for y in(.62,1.75): P.add(tubo([(-w+.05,y,.36),(w-.05,y,.36)],[.036,.036],6,2),'acciaio2')
    P.add(B((.62,1.18,.42),(.26,.32,.10)),'acciaio2'); P.add(toro((.62,1.38,.42),.09,.022,'z',12,5,arco=PI,da=-PI/2),'acciaio'); P.add(sfera((.62,1.16,.475),(.028,.04,.01),6,4),'scuro',ol=False)
    # seduto, un braccio fuori dalle sbarre
    cranio(P,(-.72,1.02,.22),1.15,euler(.12,.30,-.16))
    for i in range(4): P.add(toro((-.72,.86-i*.11,.18),.17-.012*i,.020,'y',14,5,sz=.62),'osso')
    P.add(tubo([(-.72,.95,.12),(-.72,.30,.10)],[.035,.035],6,3),'osso'); osso(P,(-.95,.86,.24),(-1.0,.62,.50),.025); osso(P,(-1.0,.62,.50),(-.80,.42,.78),.022)
    for k in(-1,0,1): P.add(tubo([(-.80,.42,.78),(-.76+k*.035,.36,.86),(-.74+k*.05,.30,.88)],[.014,.012,.009],5,5),'osso')
    osso(P,(-.60,.20,.20),(-.30,.52,.24)); osso(P,(-.30,.52,.24),(-.18,.12,.26))
    for i in range(7): P.add(B((.95+ (i%5)*.07,1.55-(i//5)*.22,.07),(.016,.15,.01),.002),'lana',ol=False)
    P.add(muovi(B((1.09,1.55,.072),(.34,.016,.01),.002),euler(0,0,0),(0,0,0)),'lana',ol=False); return P,4600
def gabbia():
    """gabbia di ferro appesa al soffitto, con chi ci abita"""
    P=Pezzo('gabbia'); catena(P,(0,.10,0),(0,2.4,0),18,.065); P.add(toro((0,.02,0),.10,.026,'z',14,6),'acciaio2')
    for y,r in((-.18,.30),(-.40,.52),(-1.10,.60),(-1.78,.52)): P.add(toro((0,y,0),r,.030,'y',24,6),'acciaio2')
    for k in range(9): a=TAU*k/9; s,c=math.sin(a),math.cos(a); P.add(tubo([(0,-.06,0),(s*.30,-.18,c*.30),(s*.52,-.40,c*.52),(s*.60,-1.10,c*.60),(s*.52,-1.78,c*.52)],[.022]*5,6,12),'acciaio2')
    P.add(tornio([(.50,-1.80),(.54,-1.76),(.01,-1.76)],22),'cuoio'); cranio(P,(.02,-1.02,.10),1.15,euler(.05,-.2,.22))
    for i in range(4): P.add(toro((0,-1.17-i*.10,.04),.165-.012*i,.020,'y',14,5,sz=.65),'osso')
    P.add(tubo([(0,-1.05,0),(0,-1.66,0)],[.035,.035],6,3),'osso')
    for s in(-1,1): osso(P,(s*.10,-1.66,.04),(s*.26,-1.40,.30),.025); osso(P,(s*.26,-1.40,.30),(s*.20,-1.72,.40),.022); osso(P,(s*.20,-1.16,.04),(s*.34,-1.36,.16),.022)
    osso(P,(.34,-1.36,.16),(.46,-1.52,.60),.020); return P,3600
def ceppi():
    """catene al muro con un paio di polsi rimasti"""
    P=Pezzo('ceppi')
    for s in(-1,1):
        P.add(piastra([(-.13,-.16),(.13,-.16),(.13,.16),(-.13,.16)],.05,.012,'xy'),'acciaio2'); P.p[-1]=(P.p[-1][0]+np.array((s*.55,2.3,.03)),)+P.p[-1][1:]
        catena(P,(s*.55,2.22,.08),(s*.48,1.50,.12),8,.055); P.add(toro((s*.48,1.38,.13),.11,.030,'x',14,6),'acciaio')
    osso(P,(-.48,1.52,.13),(-.50,1.02,.14),.026)
    for k in(-1,0,1): P.add(tubo([(-.48,1.52,.13),(-.48+k*.04,1.62,.15),(-.48+k*.055,1.70,.16)],[.015,.012,.008],5,5),'osso')
    for x,z,a in((.10,.30,.3),(-.26,.42,1.4),(.40,.45,2.2)): osso(P,(x-math.cos(a)*.18,.04,z-math.sin(a)*.12),(x+math.cos(a)*.18,.05,z+math.sin(a)*.12),.026)
    cranio(P,(.62,.13,.36),1.1,euler(0,-.5,.35)); return P,2400
def palla():
    """palla al piede e secchio"""
    P=Pezzo('palla'); P.add(sfera((0,.24,0),.24,16,11),'acciaio2'); P.add(sfera((.06,.40,.10),(.07,.03,.05),7,4),'acciaio',ol=False); catena(P,(.20,.18,.06),(.72,.05,.22),8,.05); P.add(muovi(toro((0,0,0),.12,.030,'y',14,6),euler(.2,0,0),(.86,.06,.26)),'acciaio')
    P.add(muovi(rumore(tornio([(.18,0),(.24,.34),(.21,.34),(.16,.05)],14),.006,5),euler(0,0,1.45),(-.42,.22,.10)),'cuoio2'); return P,1000
# ------------------------------------------------------------ i pezzi con cui si scrive il numero (centro nell'origine, guardano +z)
def n_fondo():
    """fondo di botte appeso al muro (raggio .40)"""
    P=Pezzo('n_fondo')
    for i in range(5): x=-.30+i*.15; h=math.sqrt(max(.01,.37**2-x*x)); P.add(rumore(scatola((x,0,.05),(.142,h*2,.07),.012,1),.006,5,i),'cuoio2' if i%2 else 'cuoio',ol=False)
    P.add(tornio([(.36,0),(.405,0),(.405,.14),(.36,.14),(.36,0)],20,asse='z',tappi=False),'cuoio2'); P.add(tornio([(.405,.04),(.425,.04),(.425,.10),(.405,.10)],20,asse='z',tappi=False),'acciaio2'); P.add(scatola((0,0,.10),(.68,.09,.03),.008,1),'cuoio',ol=False); return P,420
def n_bottiglia():
    """bottiglia coricata vista dal fondo (raggio .17)"""
    P=Pezzo('n_bottiglia'); P.add(tornio([(.165,0),(.175,.03),(.175,.30),(.150,.34),(.07,.29),(.01,.31)],12,asse='z'),'stoffa2'); P.add(muovi(sfera((0,0,0),(.05,.018,.008),6,4),euler(0,0,.7),(-.08,.08,.325)),'lana',ol=False); return P,170
def n_salsiccia():
    """una salsiccia della fila: lunga .5 lungo x"""
    P=Pezzo('n_salsiccia'); P.add(rumore(tubo([(-.25,0,0),(-.16,-.015,.02),(0,-.03,.03),(.16,-.015,.02),(.25,0,0)],[.035,.115,.128,.115,.035],10,11),.006,8),'stoffa'); 
    for s in(-1,1): P.add(sfera((s*.255,0,0),(.030,.045,.045),6,4),'lana',ol=False)
    P.add(muovi(sfera((0,0,0),(.09,.016,.01),6,4),None,(-.02,.05,.135)),'bocca',ol=False); return P,230
def n_asse():
    """asse inchiodata: lunga 1 lungo x (si allunga in scala)"""
    P=Pezzo('n_asse'); P.add(rumore(scatola((0,0,.05),(1.0,.30,.09),.014,2),.012,4,3),'cuoio2')
    for y in(-.06,.07): P.add(scatola((.03,y,.097),(.86,.012,.006),.001,1),'cuoio',ol=False)
    for s in(-1,1): P.add(sfera((s*.42,.0,.10),(.035,.035,.02),7,4),'acciaio2',ol=False)
    return P,260
def n_candela():
    """candela sulla sua mensolina di ferro"""
    P=Pezzo('n_candela'); P.add(tornio([(.03,-.16),(.12,-.13),(.13,-.10),(.10,-.11)],10,c=(0,0,.16)),'acciaio2'); P.add(tubo([(0,-.14,0),(0,-.18,.10),(0,-.15,.16)],[.022]*3,5,6),'acciaio2'); candela(P,(0,-.12,.16),.24,.062); return P,260
def n_tronco():
    """testa di tronco (raggio .17)"""
    P=Pezzo('n_tronco'); P.add(tornio([(.165,0),(.176,.215)],10,asse='z',tappi=False),'cuoio'); P.add(tornio([(.176,.215),(.150,.222)],10,asse='z',tappi=False),'cuoio',ol=False); P.add(tornio([(.150,.222),(.01,.232)],10,asse='z',tappi=False),'stoffa3',ol=False)
    for r in(.07,): P.add(toro((0,0,.231),r,.010,'z',10,3),'cuoio2',ol=False)
    return P,190
def n_osso():
    """osso lungo .9 lungo x"""
    P=Pezzo('n_osso'); P.add(rumore(tubo([(-.40,0,.10),(-.25,.01,.11),(0,.015,.12),(.25,.01,.11),(.40,0,.10)],[.085,.060,.055,.060,.085],8,10),.006,6),'osso')
    for s in(-1,1):
        for y in(-.06,.065): P.add(sfera((s*.415,y,.10),(.075,.070,.075),8,6),'osso')
    return P,300
def n_teschio():
    """teschio appeso al muro"""
    P=Pezzo('n_teschio'); cranio(P,(0,-.02,.14),1.75); return P,700
def lampada():
    """lanterna di ferro sulla sua catena: si appende dall'origine"""
    P=Pezzo('lampada'); catena(P,(0,0,0),(0,-1.9,0),16,.055); P.add(toro((0,-1.96,0),.07,.018,'z',12,5),'acciaio2')
    P.add(tornio([(.05,-2.02),(.10,-2.06),(.27,-2.24),(.25,-2.27)],8),'acciaio2'); P.add(tornio([(.25,-2.72),(.27,-2.76),(.16,-2.84),(.03,-2.87)],8),'acciaio2'); P.add(tornio([(.19,-2.28),(.21,-2.50),(.19,-2.72)],8,tappi=False),'gemma',ol=False)
    for k in range(4): a=TAU*(k+.5)/4; P.add(tubo([(math.sin(a)*.24,-2.26,math.cos(a)*.24),(math.sin(a)*.24,-2.74,math.cos(a)*.24)],[.022,.022],5,2),'acciaio2')
    return P,900
CANTINE=dict(n_osso=n_osso,n_teschio=n_teschio,lampada=lampada,pilastro=pilastro,arcata=arcata,finestra=finestra,nicchia=nicchia,grata=grata,bottegigante=bottegigante,scaletta=scaletta,cantinetta=cantinetta,tavolaccio=tavolaccio,formaggi=formaggi,trave=trave,mensola=mensola,farina=farina,torchio=torchio,tino=tino,alambicco=alambicco,cassetta=cassetta,legnaia=legnaia,ceppo=ceppo,carbone=carbone,carriola=carriola,cella=cella,gabbia=gabbia,ceppi=ceppi,palla=palla,n_fondo=n_fondo,n_bottiglia=n_bottiglia,n_salsiccia=n_salsiccia,n_asse=n_asse,n_candela=n_candela,n_tronco=n_tronco)
PAL_CANTINE=dict(pelo=0x6f7482,capelli=0x4f535f,cuoio=0x523520,cuoio2=0x8a5c34,acciaio2=0x3c3e48,acciaio=0x7d808a,stoffa=0x9a2c3a,stoffa2=0x56703e,stoffa3=0xd2a24a,oro=0xd8a944,lana=0xece0c4,osso=0xd9cdb0,bocca=0xb8625a,pelle=0xc07a48,iride=0x4a3a6a,gemma=0xffa03a)
