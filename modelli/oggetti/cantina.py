"""Il seminterrato della prima torre: la cantina del castello. Pietra, volte, botti, candele.
Misure del gioco (un eroe è alto 1,9), avanti è +z. pelo pietra, capelli pietra scura, cuoio legno scuro, cuoio2 legno chiaro, acciaio2 ferro battuto,
lana cera e panna, stoffa3 paglia, stoffa vino e stoffa rossa, stoffa2 erbe e bottiglie, iride bottiglie scure, gemma ciò che brilla."""
from lib import *
R_=random.Random(11)
def B(c,d,b=.02): return scatola(c,d,b,2)
def asse(P,c,d,slot='cuoio2',R=None,am=.010,sm=.018):
    P.add(muovi(rumore(scatola((0,0,0),d,min(sm,min(d)*.4),2),am,3.1,R_.randint(0,999)),R,c),slot)
def pietra(P,c,d,slot='pelo',am=.022,sm=.045,R=None):
    P.add(muovi(rumore(scatola((0,0,0),d,min(sm,min(d)*.35),2),am,2.6,R_.randint(0,999)),R,c),slot)
def slp(): return 'pelo' if R_.random()>.28 else 'capelli'
def candela(P,c,h=.22,r=.045,fi=True):
    x,y,z=c; P.add(rumore(tornio([(r*1.05,0),(r,h*.5),(r*.96,h),(r*.5,h-.012)],10,c=c),.006,7,R_.randint(0,99)),'lana'); P.add(tubo([(x+r*.8,y+h,z+r*.4),(x+r*1.02,y+h*.6,z+r*.5),(x+r*1.05,y+h*.3,z+r*.5)],[.012,.016,.010],5),'lana',ol=False)
    P.add(tubo([(x,y+h-.01,z),(x,y+h+.035,z)],[.006,.005],4),'scuro',ol=False)
def arcopietre(P,cx,cy,z,a,b,sp,w,n,slot=None,chiave=True,t0=0,t1=PI):
    """conci lungo un arco ellittico (a mezza larghezza, b altezza)"""
    for i in range(n):
        t=lerp(t0,t1,(i+.5)/n); k=1.25 if chiave and i==n//2 else 1; l=math.hypot(a*math.sin(t),b*math.cos(t))*(t1-t0)/n
        pietra(P,(cx+math.cos(t)*a,cy+math.sin(t)*b,z),(l*.965,w*k,sp*(1.14 if k>1 else 1)),slot or slp(),.014,.032,euler(0,0,math.atan2(math.cos(t)*b,-math.sin(t)*a)+PI))
# ------------------------------------------------------------ muri e volte
def colonna():
    """pilastro ottagonale addossato al muro: zoccolo, rocchi, capitello"""
    P=Pezzo('colonna'); pietra(P,(0,.10,0),(.98,.20,.86),'capelli'); pietra(P,(0,.27,0),(.82,.16,.74),'pelo')
    y=.35; k=0
    while y<2.98:
        h=min(R_.uniform(.36,.46),3.02-y); r=.315-.02*(y/3); P.add(muovi(rumore(tornio([(r-.025,0),(r,.025),(r,h-.03),(r-.025,h-.004)],8),.014,3,k),euler(0,PI/8,0),(0,y,0)),'pelo' if k%3 else 'capelli'); y+=h; k+=1
    P.add(muovi(tornio([(.30,0),(.36,.05),(.35,.10)],8),euler(0,PI/8,0),(0,2.98,0)),'capelli'); P.add(muovi(tornio([(.33,0),(.40,.10),(.50,.22)],8),euler(0,PI/8,0),(0,3.07,0)),'pelo'); pietra(P,(0,3.37,0),(1.02,.17,.90),'capelli'); return P,900
def arco():
    """arco cieco sul muro, mezza larghezza 2,4"""
    P=Pezzo('arco'); arcopietre(P,0,0,0,2.42,2.50,.34,.36,19); return P,1500
def arcone():
    """arco largo, sopra la scala: mezza larghezza 3,75"""
    P=Pezzo('arcone'); arcopietre(P,0,0,0,3.75,2.50,.34,.36,25); return P,1900
def costola():
    """nervatura della volta: parte dal capitello e viene avanti"""
    P=Pezzo('costola'); n=9
    for i in range(n):
        t=PI/2*(i+.5)/n; y=math.sin(t)*2.5; z=-math.cos(t)*2.9; l=math.hypot(2.9*math.sin(t),2.5*math.cos(t))*(PI/2)/n; pietra(P,(0,y,z),(.36,.32,l*.97),slp(),.014,.032,euler(-math.atan2(2.5*math.cos(t),2.9*math.sin(t)),0,0))
    for i in range(5): pietra(P,(0,2.5,.32+i*.63),(.36,.32,.61),slp(),.014,.032)
    return P,1100
def canna():
    """canna del camino, a conci"""
    P=Pezzo('canna')
    for i in range(9):
        w=.94-.012*i; x=R_.uniform(-.02,.02); pietra(P,(x-w*.26*(1 if i%2 else -1),.2+i*.40,0),(w*.46,.385,.74),slp(),.018); pietra(P,(x+w*.24*(1 if i%2 else -1),.2+i*.40,0),(w*.50,.385,.74),slp(),.018)
    return P,800
def scala():
    """scala di pietra piena con la nicchia ad arco sotto: 7 gradini da 0,52 x 0,48, poi il pianerottolo"""
    P=Pezzo('scala'); W,H,N=.52,.48,7; top=N*H; cx,r=3.95,.80
    def dentro(x,y): return (abs(x-cx)<r and y<1.35) or math.hypot(x-cx,y-1.35)<r+.10
    P.add(B((N*W/2+.9,.12,-.1),(N*W+1.7,.24,1.15)),'capelli')
    for i in range(N): pietra(P,(W*(i+.5),(i+1)*H-.07,0),(W+.07,.15,1.56),'pelo',.016,.04)
    for k in range(3): pietra(P,(N*W+.30+k*.56,top-.07,0),(.55,.15,1.56),'pelo',.016,.04)
    for r_ in range(N):                                      # fianco a conci
        y=H*(r_+.5)-.08; x=W*r_+.06; e=N*W+1.66; j=0
        while x<e-.05:
            l=min(R_.uniform(.46,.62),e-x); 
            if e-x-l<.16: l=e-x
            if not dentro(x+l/2,y): pietra(P,(x+l/2,y,.30),(l-.02,H-.03 if y>.3 else H-.10,.90),slp(),.016,.035)
            x+=l; j+=1
    arcopietre(P,cx,1.30,.40,r+.06,r+.02,.82,.22,9); P.add(B((cx,1.0,-.35),(1.7,2.0,.10)),'scuro',ol=False)
    for i in range(4): a=.35+i*.95; P.add(tubo([(a,(a/W)*H+.15,.68),(a,(a/W)*H+1.0,.68)],[.026,.022],6),'acciaio2'); P.add(sfera((a,(a/W)*H+1.03,.68),.045,7,5),'acciaio2',ol=False)
    P.add(tubo([(.35,.35/W*H+.98,.68),(1.8,1.8/W*H+.90,.68),(3.2,3.2/W*H+.98,.68)],[.030]*3,7,14),'cuoio2'); return P,5200
def uscio():
    """porta di quercia in cima alla scala, nel suo arco"""
    P=Pezzo('uscio'); P.add(piastra([(-.62,0),(.62,0),(.62,1.45)]+[(math.cos(t)*.62,1.45+math.sin(t)*.62) for t in np.linspace(.2,PI-.2,9)]+[(-.62,1.45)],.10,.01,'xy'),'cuoio')
    for i in range(5):
        x=-.48+i*.24; h=1.45+math.sqrt(max(0,.60**2-x*x)); asse(P,(x,h/2,.07),(.225,h,.06),'cuoio2')
    for y in (.45,1.45): P.add(piastra([(-.58,y-.05),(.30,y-.04),(.44,y),(.30,y+.04),(-.58,y+.05)],.03,.006,'xy'),'acciaio2'); P.p[-1]=(P.p[-1][0]+np.array((0,0,.12)),)+P.p[-1][1:]
    for y in (.45,1.45):
        for x in (-.45,-.15,.15): P.add(sfera((x,y,.14),(.028,.028,.016),6,4),'acciaio',ol=False)
    P.add(toro((.40,1.0,.15),.085,.018,'z',16,6),'acciaio2'); P.add(B((.40,1.09,.13),(.09,.09,.04)),'acciaio2')
    for s in (-1,1):
        for k in range(4): pietra(P,(s*(.80+(.03 if k%2 else 0)),.19+k*.37,0),(.34 if k%2 else .28,.35,.34),slp(),.016)
    arcopietre(P,0,1.46,0,.79,.79,.34,.27,9); return P,2300
def portale():
    """arco di pietra antica con le rune: dentro gira la luce del gioco in rete"""
    P=Pezzo('portale')
    for s in (-1,1):
        pietra(P,(s*1.02,.12,0),(.62,.24,.72),'capelli')
        for k in range(4): pietra(P,(s*1.0,.43+k*.40,0),(.44+(.05 if k%2 else 0),.385,.52),slp(),.02)
        for k in range(4): runa(P,(s*1.0,.43+k*.40,.275),k+(4 if s>0 else 0))
    n=11
    arcopietre(P,0,1.86,0,1.0,1.0,.52,.42,n)
    for i in range(n):
        if i==n//2: continue
        t=PI*(i+.5)/n; runa(P,(math.cos(t)*1.0,1.86+math.sin(t)*1.0,.275),i+3,.8,t-PI/2)
    P.add(gemma_((0,2.88,.31),(.11,.13,.06),6),'gemma',ol=False); pietra(P,(0,.06,.10),(1.6,.13,.90),'pelo'); pietra(P,(0,.03,.62),(1.9,.08,.40),'capelli')
    for x,y,z,r in ((-1.18,.55,.22,.16),(1.15,1.9,.16,.13),(-.86,2.62,.2,.13),(1.22,.28,.28,.15)):   # muschio
        for j in range(4): a=j*2.4; P.add(sfera((x+math.cos(a)*r*.6,y+math.sin(a)*r*.35,z),(r*.55,r*.26,r*.4),7,4),'stoffa2',ol=False)
    return P,4200
def runa(P,c,k,s=1.,a=0):
    T=[[((-.5,-1),(-.5,1)),((-.5,1),(.5,.4)),((-.5,.2),(.5,-.4))],[((0,-1),(0,1)),((0,1),(.55,.4)),((0,1),(-.55,.4))],[((-.5,-1),(-.5,1)),((.5,-1),(.5,1)),((-.5,.5),(.5,-.3))],[((.4,1),(-.4,0)),((-.4,0),(.4,-1))],[((0,-1),(0,1)),((-.5,.3),(.5,-.3))],[((-.5,-1),(0,1)),((0,1),(.5,-1)),((-.28,-.1),(.28,-.1))],[((-.5,1),(.5,-1)),((.5,1),(-.5,-1))]][k%7]
    R=rotm((0,0,1),a)
    for p,q in T:
        A=R@np.array((p[0]*.10*s,p[1]*.11*s,0)); C=R@np.array((q[0]*.10*s,q[1]*.11*s,0)); P.add(tubo([np.array(c)+A,np.array(c)+C],[.016*s,.016*s],5),'gemma',ol=False)
# ------------------------------------------------------------ botti e provviste
def bottona():
    """botte grande coricata sulla sua sella, con la spina"""
    P=Pezzo('bottona'); n=20; L=.78; cy=1.02
    for i in range(n):
        a=TAU*i/n; w=TAU/n*.5*.95; G=[]
        for k in range(7):
            t=k/6*2-1; r=.88-.13*t*t; G.append([(math.sin(a+d)*(r+e),cy+math.cos(a+d)*(r+e),t*L) for d,e in ((-w,-.06),(-w,0),(0,.010),(w,0),(w,-.06))])
        W,F=griglia(np.array(G)); F=list(F)+[(0,1,2,3,4),(34,33,32,31,30)]; P.add(rumore((W,F),.008,5,i),'cuoio2' if i%4 else 'cuoio')
    P.add(tornio([(.70,-.66),(.01,-.665)],20,asse='z',c=(0,cy,0)),'cuoio')
    for i in range(7):                                       # fondo davanti, ad assi
        x=-.60+i*.20; h=math.sqrt(max(.02,.70**2-x*x)); P.add(rumore(B((x,cy,.66),(.19,h*2,.05),.012),.006,4,i),'cuoio2' if i%2 else 'cuoio',ol=True)
    P.add(toro((0,cy,.71),.725,.045,'z',28,6),'cuoio'); asse(P,(0,cy,.70),(1.32,.15,.05),'cuoio')
    for z,r in ((-.66,.80),(-.36,.865),(.36,.865),(.66,.80)): P.add(tornio([(r,z-.045),(r+.026,z-.045),(r+.026,z+.045),(r,z+.045)],28,asse='z',c=(0,cy,0),tappi=False),'acciaio2')
    for k in range(6): a=TAU*k/6+.3; P.add(sfera((math.sin(a)*.89,cy+math.cos(a)*.89,.36),.022,6,4),'acciaio',ol=False)
    P.add(tubo([(0,cy-.46,.66),(0,cy-.47,.92)],[.048,.036],8),'cuoio2'); P.add(tubo([(0,cy-.38,.84),(0,cy-.56,.84)],[.026,.022],6),'cuoio'); P.add(B((0,cy-.35,.84),(.14,.035,.04)),'cuoio')
    for z in (-.46,.46):
        asse(P,(0,.09,z),(1.75,.18,.18),'cuoio')
        for s in (-1,1): P.add(muovi(piastra([(0,0),(.46,0),(.46,.40),(.30,.36),(0,.04)],.15,.015,'xy'),None if s>0 else np.diag([-1.,1,1]),(s*.34,.16,z)),'cuoio')
    return P,3600
def scaffale():
    """scaffale a muro con forme di formaggio, brocche e bottiglie"""
    P=Pezzo('scaffale')
    for s in (-1,1): asse(P,(s*1.02,.68,0),(.10,1.46,.42),'cuoio')
    for y in (.05,.70,1.34): asse(P,(0,y,.0),(2.1,.075,.46),'cuoio2')
    def bott(x,y,c,h=.40): P.add(tornio([(.075,0),(.085,.03),(.085,h*.52),(.035,h*.74),(.030,h*.94),(.038,h*.95),(.036,h)],10,c=(x,y,.03)),c); P.add(tornio([(.026,h),(.024,h+.04)],7,c=(x,y,.03)),'cuoio2',ol=False)
    def forma(x,y,r,h,c='stoffa3'): P.add(rumore(tornio([(r-.03,0),(r,.04),(r,h-.04),(r-.03,h)],18,c=(x,y,.02)),.008,4),c)
    def broc(x,y,k,c): P.add(rumore(tornio([(.08*k,0),(.14*k,.10*k),(.15*k,.20*k),(.08*k,.34*k),(.07*k,.40*k),(.10*k,.46*k),(.075*k,.44*k)],14,c=(x,y,.02)),.006,5),c); P.add(tubo([(x+.08*k,y+.40*k,.02),(x+.22*k,y+.36*k,.02),(x+.21*k,y+.20*k,.02),(x+.14*k,y+.16*k,.02)],[.020*k]*4,6,10),c)
    forma(-.72,.09,.21,.17); forma(-.70,.26,.19,.15,'lana'); forma(-.24,.09,.20,.18); broc(.24,.09,1.0,'bocca'); broc(.70,.09,1.15,'pelle')
    for i,c in enumerate(('stoffa2','iride','stoffa2','stoffa','iride')): bott(-.82+i*.21,.74,c,R_.uniform(.36,.46))
    P.add(muovi(tornio([(.17,0),(.17,.02),(.02,.02)],16),None,(.36,.74,.02)),'pelle'); P.add(rumore(sfera((.36,.85,.03),(.15,.10,.13),12,8),.02,5),'stoffa3'); forma(.78,.74,.17,.14)
    broc(-.70,1.38,.9,'pelle'); candela(P,(-.30,1.38,.05),.24,.05); libro(P,(.16,1.50,.02),(.09,.25,.20),'stoffa'); libro(P,(.27,1.49,.02),(.10,.23,.20),'stoffa2'); P.add(rumore(tornio([(.14,0),(.17,.06),(.18,.20),(.15,.22)],14,c=(.72,1.38,0)),.01,5),'cuoio2')
    return P,4200
def libro(P,c,d,slot):
    P.add(scatola(c,d,.010,1),slot); P.add(scatola((c[0],c[1],c[2]-.012),(d[0]*.72,d[1]*.93,d[2]*.98),.003,1),'osso',ol=False)
    for k in (-.30,.30): P.add(scatola((c[0],c[1]+d[1]*k,c[2]+d[2]*.5),(d[0]*1.04,.014,.012),.003,1),'oro',ol=False)
def sacchi():
    """due sacchi di grano, uno aperto"""
    P=Pezzo('sacchi')
    def sac(x,z,k,ap,s): 
        pr=[(.20,0),(.34,.06),(.38,.26),(.33,.50),(.20,.66)]+([(.235,.70)] if ap else [(.08,.72),(.07,.77),(.14,.86),(.10,.90)])
        P.add(rumore(tornio([(r*k,y*k) for r,y in pr],16,c=(x,0,z)),.045,3.2,s),'osso')
        if ap: P.add(rumore(toro((x,.70*k,z),.25*k,.052*k,'y',16,7),.02,6,s),'osso')
        if ap: P.add(rumore(sfera((x,.69*k,z),(.23*k,.10*k,.23*k),12,6),.02,9,s),'stoffa3')
        else: P.add(toro((x,.745*k,z),.075*k,.022*k,'y',12,5),'cuoio')
    sac(-.30,0,1.0,True,1); sac(.36,.06,.92,False,4); P.add(muovi(tornio([(.05,0),(.13,.05),(.14,.14)],10),euler(.9,0,.5),(-.22,.74,.14)),'cuoio2'); P.add(tubo([(-.22,.80,.16),(-.02,.98,.22)],[.022,.018],6),'cuoio2')
    return P,1700
def paglia():
    """mucchio di paglia con la forca"""
    P=Pezzo('paglia'); P.add(rumore(sfera((0,.12,0),(.72,.42,.46),18,10),.10,3.2,2),'stoffa3'); P.p[-1]=(np.where(P.p[-1][0][:,[1]]<0,P.p[-1][0]*(1,0,1),P.p[-1][0]),)+P.p[-1][1:]
    for i in range(46):
        a=i*2.4; u=R_.random()**.6; x,z=math.cos(a)*u*.70,math.sin(a)*u*.44; y=.12+.42*math.sqrt(max(0,1-u*u))*.98; d=np.array((math.cos(a*1.7)*.26,R_.uniform(-.03,.12),math.sin(a*1.3)*.22)); P.add(tubo([np.array((x,y,z))-d*.5,np.array((x,y+.035,z)),np.array((x,y,z))+d*.5],[.014,.016,.006],4),'oro' if i%3 else 'lana',ol=False)
    P.add(tubo([(.15,.35,.05),(.62,1.75,-.22)],[.024,.026],7),'cuoio2'); return P,1500
def ciuffo():
    """fili di paglia per terra"""
    P=Pezzo('ciuffo')
    for i in range(15):
        a=i*2.4; u=(i/15)**.5*.46; x,z=math.cos(a)*u,math.sin(a)*u*.6; b=R_.uniform(0,PI); l=R_.uniform(.12,.24); P.add(tubo([(x-math.cos(b)*l/2,.012,z-math.sin(b)*l/2),(x,.03,z),(x+math.cos(b)*l/2,.012,z+math.sin(b)*l/2)],[.010,.012,.006],4),'oro' if i%3 else 'stoffa3',ol=False)
    return P,240
def appesi():
    """trave con prosciutti, trecce d'aglio, erbe e salsicce"""
    P=Pezzo('appesi'); asse(P,(0,0,0),(2.3,.11,.11),'cuoio')
    for s in (-1,1): P.add(tubo([(s*1.0,.02,0),(s*1.0,1.2,0)],[.014,.014],5),'lana',ol=False)
    def corda(x,l): P.add(tubo([(x,-.03,0),(x,-l,0)],[.010,.010],4),'lana',ol=False)
    for x,k,s in ((-.86,1.,1),(.52,.88,5)):
        corda(x,.16); P.add(rumore(tornio([(.035,-.14),(.05,-.24),(.13,-.42),(.17,-.60),(.13,-.74),(.02,-.80)][::-1],12,c=(0,0,0)),.02,4,s),'bocca'); P.p[-1]=(P.p[-1][0]*(k,k,k*.72)+np.array((x,0,0)),)+P.p[-1][1:]; P.add(toro((x,-.21*k,0),.05*k,.014,'y',10,5),'lana',ol=False)
    corda(-.42,.12)
    for i in range(9): a=i*2.1; P.add(rumore(sfera((-.42+math.sin(a)*.055,-.15-i*.062,math.cos(a)*.055),(.058,.052,.058),8,6),.01,7,i),'lana')
    corda(.06,.14)
    for i in range(9): a=i*2.4; P.add(tubo([(.06,-.12,0),(.06+math.cos(a)*.06,-.34,math.sin(a)*.06),(.06+math.cos(a)*.15,-.58-.02*(i%3),math.sin(a)*.12)],[.014,.038,.006],5,6),'stoffa2',ol=i%2==0)
    corda(.92,.10); P.add(toro((.92,-.32,0),.16,.040,'z',18,7),'stoffa'); P.add(toro((.95,-.36,.06),.14,.036,'z',18,7),'bocca'); return P,2600
def torcia():
    """torcia al muro nel suo anello di ferro; la fiamma la fa il gioco (0,.52,.34)"""
    P=Pezzo('torcia'); P.add(piastra([(-.09,-.22),(.09,-.22),(.11,.16),(0,.28),(-.11,.16)],.05,.012,'xy'),'acciaio2'); 
    for y in (-.12,.12): P.add(sfera((0,y,.03),(.026,.026,.016),6,4),'acciaio',ol=False)
    P.add(tubo([(0,-.06,.02),(0,-.12,.16),(0,-.02,.26)],[.024]*3,6,8),'acciaio2'); P.add(tubo([(0,-.26,.16),(0,.30,.32)],[.034,.052],8),'cuoio2'); P.add(muovi(toro((0,0,0),.062,.018,'y',12,5),euler(.28,0,0),(0,.03,.245)),'acciaio2')
    P.add(muovi(rumore(tornio([(.055,0),(.095,.06),(.10,.15),(.07,.21)],10),.012,7),euler(.28,0,0),(0,.28,.315)),'scuro')
    for q in range(5): a=TAU*q/5; P.add(muovi(tubo([(math.sin(a)*.07,0,math.cos(a)*.07),(math.sin(a)*.125,.09,math.cos(a)*.125),(math.sin(a)*.115,.20,math.cos(a)*.115)],[.012]*3,5),euler(.28,0,0),(0,.26,.31)),'acciaio2',ol=False)
    return P,900
def ruotona():
    """lampadario: ruota di carro con le candele, appesa a tre corde. Le candele stanno a raggio .78"""
    P=Pezzo('ruotona'); P.add(rumore(tornio([(.70,-.06),(.86,-.06),(.87,.06),(.70,.06),(.70,-.06)],30,tappi=False),.008,5),'cuoio2'); P.add(tornio([(.868,-.035),(.888,-.035),(.888,.035),(.868,.035)],30,tappi=False),'acciaio2'); P.add(tornio([(.12,-.09),(.15,0),(.12,.09)],14),'cuoio')
    for k in range(4): a=PI*k/4; asse(P,(0,0,0),(1.5,.07,.085),'cuoio2',euler(0,a,0))
    for k in range(8): a=TAU*(k+.5)/8; x,z=math.sin(a)*.78,math.cos(a)*.78; P.add(tornio([(.04,.05),(.085,.08),(.09,.10),(.04,.09)],10,c=(x,0,z)),'acciaio2'); candela(P,(x,.09,z),.17+.03*(k%3),.042)
    for k in range(4): a=TAU*k/4; P.add(tubo([(math.sin(a)*.78,.05,math.cos(a)*.78),(math.sin(a)*.40,.55,math.cos(a)*.40),(0,1.05,0)],[.014]*3,5),'lana',ol=False)
    P.add(toro((0,1.10,0),.06,.018,'z',12,5),'acciaio2'); return P,2400
def insegna():
    """insegna di legno appesa a due corde: la scritta la mette il gioco"""
    P=Pezzo('insegna')
    for i in range(3): asse(P,(R_.uniform(-.03,.03),.22-i*.22,0),(1.95+R_.uniform(-.06,.06),.215,.08),'cuoio2',am=.016)
    for s in (-1,1): asse(P,(s*.80,0,.0),(.11,.72,.12),'cuoio'); P.add(sfera((s*.80,.22,.07),(.03,.03,.02),6,4),'acciaio2',ol=False); P.add(sfera((s*.80,-.22,.07),(.03,.03,.02),6,4),'acciaio2',ol=False); P.add(tubo([(s*.80,.32,0),(s*.80,1.0,0),(s*.80,2.0,0)],[.018]*3,6),'lana',ol=False)
    return P,800
def stemma():
    """gonfalone rosso con la torre d'oro"""
    P=Pezzo('stemma'); P.add(tubo([(-.62,0,.02),(.62,0,.02)],[.032,.032],8),'cuoio')
    for s in (-1,1): P.add(sfera((s*.65,0,.02),.055,8,6),'oro')
    for i in range(5):                                        # il telo, a strisce appena mosse
        x=-.44+i*.22; f=lambda u: -1.52-.36*(1-abs(u)/.55); P.add(muovi(piastra([(-.112,0),(.112,0),(.112,f(x+.112)),(0,f(x)),(-.112,f(x-.112))],.045,.008,'xy'),euler(0,.10*(1 if i%2 else -1),0),(x,.0,.03)),'stoffa')
    T=[(-.24,-1.18),(.24,-1.18),(.19,-1.06),(.19,-.68),(.27,-.62),(.27,-.42),(.16,-.42),(.16,-.52),(.06,-.52),(.06,-.42),(-.06,-.42),(-.06,-.52),(-.16,-.52),(-.16,-.42),(-.27,-.42),(-.27,-.62),(-.19,-.68),(-.19,-1.06)]
    P.add(piastra(T,.02,.004,'xy',buchi=[[(-.06,-1.12),(.06,-1.12),(.06,-.94),(0,-.87),(-.06,-.94)]]),'oro',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,.085)),)+P.p[-1][1:]
    for s in (-1,1): P.add(B((s*.49,-.74,.085),(.035,1.40,.015),.004),'oro',ol=False)
    return P,2400
# ------------------------------------------------------------ cose sul banco
def liuto():
    """liuto appoggiato al suo cavalletto"""
    P=Pezzo('liuto'); Q=[]
    def q(p,s,**k): Q.append((p,s,k))
    w,f=tornio([(.01,-.30),(.14,-.26),(.215,-.14),(.225,-.02),(.17,.12),(.08,.24),(.04,.30)],18,sz=.55); w[:,2]=np.where(w[:,2]>0,w[:,2]*.04,w[:,2]); q((w,f),'cuoio2'); q(piastra([(math.sin(a)*.215*(1-.35*max(0,math.cos(a))**1.5),-.06+math.cos(a)*.25) for a in np.linspace(0,TAU,26)[:-1]],.02,.004,'xy'),'stoffa3')
    q(toro((0,-.02,.018),.062,.010,'z',16,5),'cuoio',ol=False); q(tornio([(.058,.012),(.01,.013)],14,asse='z',c=(0,-.02,0)),'scuro',ol=False); q(B((0,.44,0),(.065,.46,.04),.010),'cuoio'); q(muovi(B((0,.10,0),(.085,.22,.04),.010),euler(-.9,0,0),(0,.66,0)),'cuoio'); q(B((0,-.20,.022),(.14,.022,.022),.005),'cuoio',ol=False)
    for k in range(5): x=-.022+k*.011; q(tubo([(x*1.8,-.20,.036),(x,.66,.026)],[.0035,.0030],4),'lana',ol=False)
    for k in range(3):
        for s in (-1,1): q(tubo([(s*.035,.68+k*.045,-.04-k*.055),(s*.09,.68+k*.045,-.04-k*.055)],[.009,.013],5),'osso',ol=False)
    for p,s,k in Q: P.add(muovi(p,euler(-.16,0,.10),(0,.40,0)),s,**k)
    for s in (-1,1): P.add(tubo([(s*.17,0,.14),(s*.13,.16,.06),(s*.04,.52,-.16)],[.018]*3,6),'cuoio')
    P.add(tubo([(0,0,-.30),(0,.52,-.16)],[.016,.016],6),'cuoio'); P.add(tubo([(-.16,.10,.13),(.16,.10,.13)],[.018]*2,6),'cuoio'); return P,2200
def candeliere():
    P=Pezzo('candeliere'); P.add(tornio([(.17,0),(.19,.015),(.18,.035),(.05,.04),(.03,.07),(.035,.16),(.06,.18),(.06,.20),(.02,.19)],18),'oro'); P.add(tubo([(.16,.03,0),(.26,.05,0),(.25,.12,0),(.17,.06,0)],[.014]*4,6,10),'oro'); candela(P,(0,.18,0),.26,.042); return P,620
def calamaio():
    """calamaio con la penna, pergamena srotolata e sigillo"""
    P=Pezzo('calamaio'); P.add(tornio([(.07,0),(.085,.02),(.08,.09),(.04,.12),(.045,.14),(.025,.135)],12),'iride')
    P.add(lama([(0,0),(.04,.16),(.12,.36)],[(0,),(.035,),(.004,)],[(0,),(.045,),(.004,)],[(.010,),(.008,),(.003,)],10,'piatta'),'lana'); P.p[-1]=(P.p[-1][0][:,[2,1,0]]+np.array((.0,.11,0)),[f[::-1] for f in P.p[-1][1]])+P.p[-1][2:]
    G=np.array([[(.16+u*.46,.012+.05*max(0,abs(u-.5)*2-.75)*4*.5+s*.005,-.14+v*.30) for u in np.linspace(0,1,12)] for s in (1,-1) for v in (0,1)]); W,F=griglia(G[[0,1,3,2]],False,True); P.add((W,F),'osso')
    for s in (0,1): P.add(tubo([(.17+s*.44,.045,-.15),(.17+s*.44,.045,.17)],[.030,.030],8),'osso')
    for k in range(5): P.add(B((.36,.024,-.08+k*.045),(.22-.04*(k%2),.004,.008),.001),'cuoio',ol=False)
    P.add(tornio([(.032,.02),(.030,.034),(.01,.036)],10,c=(.52,0,.11)),'stoffa',ol=False); return P,760
def clessidra():
    P=Pezzo('clessidra')
    for y in (.02,.46): P.add(tornio([(.13,y-.02),(.15,y),(.13,y+.02)],16),'cuoio2')
    P.add(tornio([(.095,.04),(.105,.10),(.06,.19),(.016,.24),(.06,.29),(.105,.38),(.095,.44)],16),'iride'); P.add(tornio([(.09,.05),(.07,.10),(.01,.15)],12),'stoffa3',ol=False)
    for k in range(3): a=TAU*k/3+.5; P.add(tubo([(math.sin(a)*.125,.03,math.cos(a)*.125),(math.sin(a)*.125,.45,math.cos(a)*.125)],[.014]*2,6),'cuoio')
    return P,620
def topo():
    """un topolino che corre lungo il muro (guarda verso +x)"""
    P=Pezzo('topo'); P.add(scolpisci([sfera((0,.075,0),(.13,.075,.075),14,9),sfera((.12,.085,0),(.075,.055,.052),12,8),sfera((.19,.075,0),(.035,.026,.026),8,6)],.012,420,3),'capelli')
    for s in (-1,1): P.add(sfera((.10,.15,s*.045),(.014,.034,.034),8,6),'bocca'); P.add(sfera((.165,.105,s*.034),.011,6,4),'scuro',ol=False)
    P.add(sfera((.226,.078,0),.011,6,4),'bocca',ol=False); P.add(tubo([(-.12,.06,0),(-.24,.04,.03),(-.36,.07,-.02),(-.44,.05,.02)],[.014,.011,.008,.004],5,10),'bocca'); return P,620
def lentona():
    """lente da lettura nel suo cerchio d'ottone, sopra una pergamena miniata"""
    P=Pezzo('lentona'); P.add(tornio([(.24,0),(.26,.02),(.24,.06),(.10,.09),(.05,.14),(.045,.30),(.07,.34),(.045,.38),(.035,.52)],20),'cuoio2'); P.add(tornio([(.052,.31),(.082,.34),(.052,.37)],16),'oro',ol=False)
    P.add(tubo([(0,.50,0),(-.30,.62,0),(-.34,.84,0)],[.030,.028,.022],8,12),'oro'); P.add(tubo([(0,.50,0),(.30,.62,0),(.34,.84,0)],[.030,.028,.022],8,12),'oro')
    P.add(toro((0,.86,0),.31,.040,'z',32,8),'oro'); P.add(tornio([(.01,-.035),(.20,-.028),(.29,0),(.20,.028),(.01,.035)],28,asse='z',c=(0,.86,0)),'iride',ol=False); P.add(muovi(sfera((0,0,0),(.10,.030,.008),10,6),euler(0,0,.7),(-.11,.97,.030)),'lana',ol=False)
    for s in (-1,1): P.add(sfera((s*.355,.86,0),.045,9,7),'oro')
    P.add(scatola((.02,.006,.34),(.72,.012,.34),.004,1),'osso')
    for k in range(4): P.add(B((.10,.014,.24+k*.06),(.40-.06*(k%2),.004,.012),.001),'cuoio',ol=False)
    P.add(B((-.24,.014,.31),(.14,.004,.16),.001),'stoffa',ol=False); P.add(sfera((-.24,.016,.31),(.045,.006,.045),8,4),'oro',ol=False); return P,1700
def scacchi():
    """scacchiera con una partita a metà"""
    P=Pezzo('scacchi'); P.add(scatola((0,.04,0),(.92,.08,.70),.015,2),'cuoio'); q=.105; z0=.078
    for i in range(6):
        for j in range(6): P.add(B(((i-2.5)*q*1.22,.084,(j-2.5)*z0*1.28),(q*1.18,.012,z0*1.22),.002),'lana' if (i+j)%2 else 'cuoio2',ol=False)
    def pez(i,j,c,t):
        x,z=(i-2.5)*q*1.22,(j-2.5)*z0*1.28; h=(.15,.21,.26,.30)[t]; P.add(tornio([(.042,0),(.044,.02),(.022,.05),(.018,h*.62),(.034,h*.70),(.016,h*.75)],10,c=(x,.09,z)),c)
        if t==0: P.add(sfera((x,.09+h*.86,z),.030,9,7),c)
        elif t==1:
            P.add(tornio([(.034,h*.72),(.036,h*.98),(.02,h*.99)],10,c=(x,.09,z)),c)
            for k in range(4): a=TAU*k/4; P.add(B((x+math.sin(a)*.026,.09+h*1.02,z+math.cos(a)*.026),(.016,.026,.016),.003),c,ol=False)
        elif t==2: P.add(tornio([(.020,h*.72),(.032,h*.84),(.012,h*1.0),(.004,h*1.05)],10,c=(x,.09,z)),c); P.add(sfera((x,.09+h*1.07,z),.012,6,4),c,ol=False)
        else: P.add(tornio([(.022,h*.72),(.036,h*.90),(.018,h*.94)],10,c=(x,.09,z)),c); P.add(B((x,.09+h*1.02,z),(.014,.055,.014),.003),'oro',ol=False); P.add(B((x,.09+h*1.03,z),(.042,.014,.014),.003),'oro',ol=False)
    for i,j,c,t in ((0,0,'stoffa',1),(2,0,'stoffa',3),(3,1,'stoffa',2),(1,2,'stoffa',0),(4,2,'stoffa',0),(0,5,'osso',1),(3,5,'osso',3),(2,4,'osso',2),(4,3,'osso',0),(1,4,'osso',0),(5,4,'osso',0)): pez(i,j,c,t)
    for x,z in ((.56,.20),(.60,.06)): P.add(tornio([(.042,0),(.044,.02),(.022,.05),(.018,.093),(.034,.105),(.016,.112)],10,c=(x,0,z)),'stoffa'); P.add(sfera((x,.13,z),.030,9,7),'stoffa')
    return P,3400
CANTINA=dict(lentona=lentona,scacchi=scacchi,colonna=colonna,arco=arco,arcone=arcone,costola=costola,canna=canna,scala=scala,uscio=uscio,portale=portale,bottona=bottona,scaffale=scaffale,sacchi=sacchi,paglia=paglia,ciuffo=ciuffo,appesi=appesi,torcia=torcia,ruotona=ruotona,insegna=insegna,stemma=stemma,liuto=liuto,candeliere=candeliere,calamaio=calamaio,clessidra=clessidra,topo=topo)
PAL_CANTINA=dict(pelo=0x8c8478,capelli=0x6a6258,cuoio=0x523520,cuoio2=0x8a5c34,acciaio2=0x3c3a40,acciaio=0x77767c,stoffa=0x9a2c32,stoffa2=0x56703e,stoffa3=0xd2a24a,oro=0xd8a944,lana=0xece0c4,osso=0xcdb78c,bocca=0xb8625a,pelle=0xb8784a,iride=0x33506a,gemma=0x7ff0e4)
