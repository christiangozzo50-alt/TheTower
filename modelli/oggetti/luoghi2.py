"""Gli altri dodici luoghi del piedistallo (i primi tre e gli attrezzi comuni sono in luoghi.py)."""
from lib import *
from cantina import B,asse,pietra
from cantine import cranio,osso,catena
from zone_a import G,cil,pal,I_,fiamma,spada,ascia
from zone_b import cristallo
import luoghi as L1
from luoghi import r_,muro,merli,arcodi,sagarco
def E(x=0,y=0,z=0): return euler(x,y,z)
def poli(P,pts,sp,slot,c=(0,0,0),R=None,b=.02,ol=True): P.add(muovi(piastra(pts,sp,b,'xy'),R,c),slot,ol=ol)
def tetto(P,c,w,d,h,slot,su=.30):
    """tetto orientale a quattro falde con le punte all'insù"""
    Q=[]
    for r,yy in((1.0,0),(.80,.26),(.50,.72),(.22,1.0)):
        Q.append([(math.copysign(min(1,abs(math.cos(a))*1.42),math.cos(a))*w*r,yy*h+(su*r**6 if abs(abs(math.cos(a))-abs(math.sin(a)))<.2 else 0),math.copysign(min(1,abs(math.sin(a))*1.42),math.sin(a))*d*r) for a in np.linspace(0,TAU,17)[:-1]])
    W,F=griglia(np.array(Q),True); F+=[tuple(range(16)),tuple(48+j for j in range(16))]; P.add(muovi((W,F),None,c),slot)
def abete(neve=True,verde='stoffa2'):
    P=Pezzo('abete'); cil(P,(0,-.1,0),(0,1.3,0),.17,'cuoio',8)
    for i in range(5):
        r=1.42-i*.25; y=.75+i*.78; f=lambda W,k=i:rumore(W,.06,3,k); P.add(f(tornio([(r*.25,-.06),(r,-.18),(r*.62,.38),(r*.16,1.08)],13,c=(0,y,0))),verde)
        if neve: P.add(f(tornio([(r*.86,-.02),(r*.60,.42),(r*.12,1.12)],13,c=(0,y+.03,0),tappi=False)),'bianco',ol=False)
    return P,2200
def masso(P,c,r,s='pelo',cima=None,seme=1):
    r=np.array(r if not np.isscalar(r) else (r,r*.8,r),float); P.add(rumore(sfera(np.array(c)+(0,r[1]*.45,0),r,11,8),r[0]*.17,1.5/r[0],seme),s)
    if cima: P.add(rumore(sfera(np.array(c)+(0,r[1]*1.22,0),(r[0]*.68,r[1]*.22,r[2]*.62),9,5),r[0]*.05,2/r[0],seme),cima,ol=False)
def braciere(P,c,h=1.0,s='acciaio2',f=False):
    c=np.array(c,float); [cil(P,c+(math.sin(a)*.26,0,math.cos(a)*.26),c+(math.sin(a)*.10,h,math.cos(a)*.10),.035,s,6) for a in(0,2.1,4.2)]; P.add(tornio([(.12,h-.05),(.34,h+.10),(.38,h+.24),(.30,h+.20)],14,c=c),s); P.add(tornio([(.30,h+.17),(.01,h+.24)],10,c=c),'gemma',ol=False)
# ============================================================ BERSERKER: il villaggio fra le nevi
def b_casa():
    """la sala del capo: due falde fino a terra, teste di drago incrociate sul colmo, scudi e porta di quercia"""
    P=Pezzo('casa'); z=-7; poli(P,[(-2.7,0),(2.7,0),(.0,4.9)],.5,'cuoio2',(0,0,z))
    for i in range(13): x=-2.4+i*.4; h=max(.2,4.75*(1-abs(x)/2.75)); P.add(rumore(B((x,h/2,z+.27),(.34,h,.10),.02),.012,3,i),'cuoio2' if i%2 else 'cuoio')
    a=math.atan2(4.9,2.7)
    for s in(-1,1):
        R=E(0,0,-s*a); m=np.array((s*1.42,2.62,z-.2)); P.add(muovi(B((0,0,0),(6.3,.22,2.5),.04),R,m),'cuoio'); n=np.array((s*math.sin(a),math.cos(a),0)); P.add(muovi(rumore(scatola((0,0,0),(5.9,.20,2.35),.08,2),.05,1.6,3+s),R,m+n*.18),'bianco')
        P.add(muovi(B((0,0,0),(6.7,.30,.20),.03),R,m+np.array((0,0,1.36))),'cuoio2'); [P.add(muovi(toro((0,0,0),.10,.03,'z',10,4),None,m+np.array((-s*k*math.cos(a),k*math.sin(a),1.48))),'oro',ol=False) for k in(-2,-1,0,1,2)]
        # testa di drago in cima alla trave
        q=np.array((-s*.36,5.45,z+1.16)); P.add(tubo([q+(s*.3,-.6,0),q,q+(-s*.28,.50,0),q+(-s*.62,.72,0),q+(-s*1.0,.55,0)],[.15,.15,.16,.19,.06],9,12),'cuoio2'); pal(P,q+(-s*.62,.80,.15),.05,'gemma',6,False); [cil(P,q+(-s*(.45-.1*k),.80-.12*k,0),q+(-s*(.20-.12*k),1.10-.1*k,0),.05,'oro',5,.005) for k in range(2)]
    P.add(muovi(piastra(sagarco(.62,1.35),.14,.02,'xy'),None,(0,0,z+.36)),'cuoio'); arcodi(P,0,1.35,.72,z+.42,.16,'cuoio2',9,.18); [P.add(B((0,y,z+.46),(1.16,.10,.05),.01),'acciaio2') for y in(.45,1.25)]; pal(P,(.40,.85,z+.50),.06,'oro',7)
    for x,y,s in((-1.25,1.15,'stoffa'),(1.25,1.15,'stoffa'),(-.72,2.70,'oro'),(.72,2.70,'oro'),(0,3.35,'stoffa')): P.add(muovi(tornio([(.40,0),(.40,.05),(.16,.11),(.01,.15)],16),E(PI/2),(x,y,z+.38)),s); P.add(muovi(toro((0,.05,0),.39,.035,'y',18,5),E(PI/2),(x,y,z+.38)),'acciaio2'); P.add(muovi(tornio([(.11,.08),(.09,.17),(.01,.20)],9),E(PI/2),(x,y,z+.38)),'acciaio')
    P.add(rumore(sfera((0,0,z+.2),(4.2,.28,1.6),18,6),.06,1.2),'bianco',ol=False); return P,7000
def b_prua():
    """prua di drakkar che spunta dalla neve, col drago e gli scudi sul bordo"""
    P=Pezzo('prua'); P.add(tubo([(-2.0,.25,0),(-.8,.5,0),(.1,1.0,0),(.45,2.1,0),(.35,3.1,0),(.85,3.55,0),(1.35,3.3,0)],[.22,.24,.24,.20,.16,.20,.07],10,30),'cuoio'); P.add(tubo([(.75,3.45,0),(1.05,3.22,0),(1.32,3.05,0)],[.10,.09,.03],7,6),'cuoio'); [pal(P,(.92,3.66,s*.15),.055,'gemma',6,False) for s in(-1,1)]; [cil(P,(.55-.12*i,3.55-.32*i,0),(.25-.14*i,3.85-.34*i,0),.07,'stoffa',5,.006) for i in range(5)]
    for s in(-1,1):
        for i in range(4): P.add(tubo([(-2.6,.15+i*.27,s*(.85+.03*i)),(-1.2,.25+i*.27,s*(.68+.05*i)),(-.25+.13*i,.55+i*.24,s*.10)],[.17]*3,6,10,flat=.4,su=(0,1,0)),'cuoio2')
        [P.add(muovi(tornio([(.30,0),(.30,.05),(.10,.11),(.01,.13)],14),E(s*PI/2),(-2.2+i*.62,1.18,s*(.90-.09*i))),('stoffa','oro','stoffa')[i]) for i in range(3)]
    P.add(rumore(sfera((-1.2,0,0),(2.4,.32,1.5),14,6),.07,1.5),'bianco',ol=False); return P,2800
def b_pietra():
    """pietra delle rune col teschio di cervo e due asce"""
    P=Pezzo('pietra'); P.add(rumore(piastra([(-.55,0),(.55,0),(.58,1.4),(.30,2.05),(-.18,2.15),(-.52,1.55)],.36,.08,'xy'),.03,3),'pelo'); P.add(tubo([(-.30,.4,.20),(.22,.7,.20),(-.24,1.05,.20),(.24,1.4,.20),(-.05,1.75,.20)],[.045]*5,5,26),'gemma',ol=False); [P.add(B((-.38+.02*i,.5+i*.22,.20),(.12,.035,.03),.004),'gemma',ol=False) for i in range(5)]
    G(P,lambda Q:ascia(Q,1.25),E(.12,.2,-.45),(.62,.10,.30)); P.add(rumore(sfera((0,0,.1),(1.0,.18,.6),10,5),.04,3),'bianco',ol=False); P.add(rumore(sfera((.02,2.10,0),(.40,.10,.20),9,5),.02,4),'bianco',ol=False); return P,1300
BER={'casa':b_casa,'prua':b_prua,'pietra':b_pietra,'abete':abete}
PAL_BER=dict(cuoio=0x4a2f22,cuoio2=0x7d5236,bianco=0xe6ecf6,stoffa=0xb83428,stoffa2=0x35584c,pelo=0x767c8a,gemma=0xff7a3a,oro=0xd9a441)
# ============================================================ LANCIERE: l'arena
def l_arena():
    """la curva dell'arena: due ordini di archi, colonne e cornice, col portone delle belve in mezzo"""
    P=Pezzo('arena'); R=10.5; cz=1.0; N=13
    for i in range(N):
        a=(i-(N-1)/2)*.205; T=lambda x,y,z:(np.array(E(0,-a,0))@np.array((x,y,z-R))+np.array((0,0,cz))); M=E(0,-a,0); m=i==(N-1)//2
        def pz(p,s,**k): P.add(muovi(p,M,T(0,0,0)),s,**k)
        w=1.09
        for y0,h in((0,2.55),(2.95,2.0)):
            if m and y0==0: pz(muovi(piastra(sagarco(.86,1.55),.10,.01,'xy'),None,(0,0,.0)),'scuro',ol=False); [pz(muovi(tubo([(x,.0,.12),(x,2.35,.12)],[.045]*2,6,2)),'acciaio2') for x in(-.6,-.2,.2,.6)]; [pz(B((0,y,.12),(1.6,.08,.07),.01),'acciaio2') for y in(.6,1.4)]
            else: pz(muovi(piastra(sagarco(.60,h*.52),.10,.01,'xy'),None,(0,y0+.02,.0)),'scuro',ol=False)
            for s in(-1,1): pz(B((s*(w-.16),y0+h/2,.12),(.46,h,.50),.03),'lana')
            pz(B((0,y0+h-.12,.12),(2*w,.30,.50),.03),'lana'); [pz(muovi(B((0,0,0),(.24,.26,.42),.03),E(0,0,PI*(k+.5)/7-PI/2),(math.cos(PI*(k+.5)/7)*(.98 if m and y0==0 else .72),y0+(1.55 if m and y0==0 else h*.52)+math.sin(PI*(k+.5)/7)*(.98 if m and y0==0 else .78),.18)),'osso' if k%2 else 'lana') for k in range(7)]
            pz(tornio([(.17,y0),(.17,y0+.12),(.115,y0+.18),(.10,y0+h-.32),(.17,y0+h-.22),(.17,y0+h-.12)],9,c=(-w,0,.44)),'bianco')
            pz(B((0,y0+h+.15,.20),(2.2,.34,.78),.04),'osso')
        pz(B((0,5.42,.10),(2.2,.20,.5),.03),'lana'); 
        if i%2==0: pz(cil_((-w,5.2,.1),(-w,6.7,.1),.045),'cuoio2'); pz(muovi(piastra([(0,0),(1.0,-.18),(0,-.62)],.03,.004,'xy'),None,(-w+.03,6.68,.1)),'stoffa')
    # l'aquila sopra al portone
    z=cz-R+.65; P.add(B((0,3.35,z),(1.5,.9,.12),.03),'stoffa'); P.add(sfera((0,3.42,z+.12),(.14,.26,.10),9,7),'oro'); pal(P,(.03,3.72,z+.14),.09,'oro',8); [P.add(muovi(piastra([(0,-.12),(.0,.14),(.34,.34),(.64,.36),(.58,.12),(.40,-.02),(.22,-.16)],.06,.01,'xy'),None,(.08,3.42,z+.10),(s,1,1)),'oro') for s in(-1,1)]
    return P,11000
def cil_(a,b,r,n=6): return tubo([a,b],[r,r],n,2)
def l_insegna():
    """insegna della legione: asta, corona, drappo e aquila"""
    P=Pezzo('insegna'); cil(P,(0,0,0),(0,3.6,0),.045,'cuoio2',7); masso(P,(0,0,0),(.34,.20,.30),'osso'); P.add(tornio([(.10,3.55),(.16,3.62),(.05,3.70)],9),'oro'); P.add(sfera((0,3.92,0),(.12,.22,.10),8,6),'oro'); pal(P,(.05,4.17,.02),.075,'oro',7); [P.add(muovi(piastra([(0,-.08),(0,.12),(.26,.32),(.54,.40),(.46,.12),(.22,-.10)],.05,.01,'xy'),None,(.05,3.92,0),(s,1,1)),'oro') for s in(-1,1)]
    cil(P,(-.55,3.30,.02),(.55,3.30,.02),.035,'oro',6); poli(P,[(-.46,0),(.46,0),(.46,-1.15),(.23,-1.0),(0,-1.2),(-.23,-1.0),(-.46,-1.15)],.04,'stoffa',(0,3.28,.06)); P.add(muovi(toro((0,0,0),.24,.045,'z',18,5),None,(0,2.75,.11)),'oro'); [pal(P,(s*.55,3.30,.02),.06,'oro',6) for s in(-1,1)]; [P.add(muovi(tornio([(.15,0),(.15,.04),(.01,.07)],12),E(PI/2),(0,y,.06)),'oro') for y in(1.75,1.40,1.05)]; return P,1400
def l_colonna():
    """colonna spezzata, col capitello caduto accanto e una lancia appoggiata"""
    P=Pezzo('colonna'); P.add(B((0,.12,0),(1.05,.24,1.05),.04),'osso'); P.add(tornio([(.46,.24),(.46,.34),(.38,.44),(.34,.5),(.32,2.2),(.20,2.4)],16),'bianco'); [cil(P,(math.sin(a)*.34,.52,math.cos(a)*.34),(math.sin(a)*.32,2.1,math.cos(a)*.32),.045,'osso',5) for a in np.linspace(-1.5,1.5,6)]
    P.add(muovi(tornio([(.32,0),(.34,.7)],14),E(0,.3,1.45),(1.35,.32,.35)),'bianco'); P.add(muovi(B((0,0,0),(.8,.24,.8),.05),E(.2,.6,.5),(.75,.26,.80)),'osso'); cil(P,(-.75,0,.35),(-.25,2.9,.1),.035,'cuoio2',6); P.add(muovi(piastra([(-.08,0),(.08,0),(.05,.2),(0,.45),(-.05,.2)],.04,.012,'xy'),E(0,0,-.17),(-.25,2.88,.1)),'acciaio'); return P,1500
LAN={'arena':l_arena,'insegna':l_insegna,'colonna':l_colonna,'armi':L1.c_armi}
PAL_LAN=dict(lana=0xd8b98c,osso=0xc2a074,bianco=0xe8dcc6,stoffa=0x1f8f86,stoffa2=0x6a8a4a,cuoio=0x5a3a22,cuoio2=0x8a5c38,scuro=0x3a2822,gemma=0xffc05a)
# ============================================================ ARCIERE: il bosco degli elfi
def a_grande():
    """l'albero-casa: porta tonda accesa, finestre, scala a chiocciola di mensole e lanterne"""
    P=Pezzo('grande'); z=-7; bg=lambda t,a:1+.09*math.sin(a*7+t*3)+.05*math.sin(a*3); P.add(tubo([(0,-.2,z),(.1,1.2,z),(-.05,3.0,z),(.1,5.2,z),(0,7.6,z)],[2.35,1.75,1.45,1.35,1.6],22,26,bugna=bg),'cuoio2'); [P.add(tubo([(math.sin(a)*1.4,1.1,z+math.cos(a)*1.2),(math.sin(a)*2.5,.30,z+math.cos(a)*2.0),(math.sin(a)*3.7,-.08,z+math.cos(a)*2.7)],[.52,.34,.08],8,10),'cuoio2') for a in(-1.45,-.85,.85,1.45)]
    f=z+1.72; P.add(muovi(tornio([(.74,0),(.74,.06)],22),E(PI/2),(0,.98,f)),'cuoio'); P.add(muovi(tornio([(.56,.06),(.01,.07)],20),E(PI/2),(0,.98,f)),'gemma',ol=False); P.add(muovi(toro((0,0,0),.74,.11,'z',26,6),None,(0,.98,f+.06)),'oro'); [P.add(B((x,.98,f+.10),d,.01),'cuoio',ol=False) for x,d in((0,(.05,1.15,.05)),(0,(1.15,.05,.05)))]
    for x,y,r in((-.55,3.0,.30),(.60,3.9,.26),(-.35,4.9,.22)): zz=z+math.sqrt(max(.1,1.45**2-x*x))-.02; P.add(muovi(tornio([(r,0),(.01,.03)],14),E(PI/2),(x,y,zz)),'gemma',ol=False); P.add(muovi(toro((0,0,0),r,.06,'z',16,5),None,(x,y,zz+.02)),'oro')
    for i in range(13):
        a=-1.5+i*.26; y=1.75+i*.24; r=1.55; P.add(muovi(B((0,0,.32),(.52,.09,.75),.02),E(0,a,0),(math.sin(a)*r,y,z+math.cos(a)*r)),'cuoio'); P.add(sfera((math.sin(a)*r,y-.12,z+math.cos(a)*r),(.22,.10,.22),7,4),'stoffa2',ol=False)
    for a,y in((-1.2,2.55),(-.3,3.3),(1.1,4.4)): c=(math.sin(a)*2.1,y,z+math.cos(a)*2.1); cil(P,(c[0]*.7,y+.7,z+math.cos(a)*1.4),(c[0],y+.62,c[2]),.04,'cuoio',5); P.add(tornio([(.02,.55),(.13,.42),(.13,.38)],8,c=c),'oro'); P.add(tornio([(.09,.10),(.12,.38)],8,c=c),'gemma',ol=False)
    for i in range(26): a=r_(-1.5,1.5); y=r_(.2,6); r=1.5+max(0,1-y)*.6; P.add(sfera((math.sin(a)*r,y,z+math.cos(a)*r),(r_(.16,.34),r_(.10,.2),.14),7,4),'stoffa2',ol=i%2==0)
    for i in range(11): a=-1.7+i*.34; P.add(rumore(sfera((math.sin(a)*2.9,6.6+.5*math.cos(i*2),z+math.cos(a)*1.6),(1.25,.72,1.0),12,8),.18,1.8,i),'stoffa2' if i%2 else 'capelli')
    return P,9000
def a_betulla():
    P=Pezzo('betulla'); C=[(0,-.1,0),(.10,1.6,0),(-.05,3.4,0),(.12,5.4,0)]; P.add(tubo(C,[.26,.20,.16,.06],10,20),'bianco'); K=cr(C,40); [P.add(sfera(K[i]+np.array((math.sin(i)*.13,0,.15)),(.10,.035,.06),6,4),'scuro',ol=False) for i in range(3,34,3)]
    for i,(x,y,z,r) in enumerate(((.9,3.3,.2,.75),(-1.0,3.8,.0,.85),(.7,4.5,-.1,.9),(-.5,5.0,.2,.9),(.3,5.6,0,.8),(1.5,4.0,0,.5))): P.add(tubo([K[min(39,int((y-.5)*7))],(x*.6,y-.2,z),(x,y,z)],[.07,.05,.02],6,6),'bianco'); P.add(rumore(sfera((x,y,z),(r,r*.62,r*.8),14,9),r*.16,2.2,i),'stoffa3' if i%2 else 'stoffa2')
    return P,3200
def a_bersaglio():
    """bersaglio di paglia pieno di frecce, faretra e funghi luminosi"""
    P=Pezzo('bersaglio'); R=E(-.14); c=np.array((0,1.25,0)); [cil(P,(s*.62,0,.12),(s*.30,1.9,-.18),.05,'cuoio',6) for s in(-1,1)]; cil(P,(0,0,-.75),(0,1.7,-.14),.05,'cuoio',6)
    P.add(muovi(tornio([(.72,-.14),(.76,0),(.72,.14)],24),E(PI/2-.14),c),'lana'); [P.add(muovi(tornio([(r,.14+k*.012),(.01,.145+k*.012)],22),E(PI/2-.14),c),s,ol=False) for k,(r,s) in enumerate(((.62,'bianco'),(.47,'iride'),(.31,'bocca'),(.13,'oro')))]
    for x,y in((.04,.05),(-.16,.20),(.25,-.18)): p=c+(x,y,.18); cil(P,p,p+(.04,.10,.62),.016,'cuoio2',5); [P.add(muovi(piastra([(0,0),(.07,.03),(.07,.16),(0,.14)],.01,.001,'xy'),E(-PI/2+.2,0,a),p+(.036,.09,.50)),'stoffa') for a in(0,2.1,4.2)]
    for x,z,h in((-.95,.35,.34),(-1.20,.10,.52),(-.80,.62,.22),(1.0,.35,.42)): P.add(tornio([(.07,0),(.05,h)],7,c=(x,0,z)),'osso'); P.add(tornio([(.02,h-.03),(.22,h-.02),(.17,h+.12),(.01,h+.20)],11,c=(x,0,z)),'gemma',ol=False)
    return P,2200
ARC={'grande':a_grande,'betulla':a_betulla,'bersaglio':a_bersaglio}
PAL_ARC=dict(cuoio=0x3f2b22,cuoio2=0x72523a,stoffa=0xe8e0c8,stoffa2=0x4f8f42,stoffa3=0x8fb848,capelli=0x35703f,bianco=0xe4e2d4,scuro=0x2a2428,iride=0x3a78a8,bocca=0xc8443a,lana=0xd8b765,osso=0xe6dcc0,gemma=0xffe07a,oro=0xd9b04a)
# ============================================================ ASSASSINO: i tetti della città
def tettuccio(P,c,w,h,d,ht,s='stoffa3',m='pelo',fin=2,seme=0):
    """casa stretta col tetto a punta, vista di fronte"""
    x,y,z=c; P.add(B((x,y+h/2,z),(w,h,d),.03),m); poli(P,[(-w/2,0),(w/2,0),(0,ht)],d,m,(x,y+h,z)); a=math.atan2(ht,w/2); l=math.hypot(ht,w/2)+.35
    for s_ in(-1,1): P.add(muovi(B((0,0,0),(l,.14,d+.35),.03),E(0,0,-s_*a),(x+s_*w/4,y+h+ht/2+.06,z)),s)
    for i in range(fin): fx=x+(i-(fin-1)/2)*w*.42; acc=(i+seme)%3!=1; P.add(muovi(piastra(sagarco(.13,.36),.05,.005,'xy'),None,(fx,y+h*.50,z+d/2+.02)),'gemma' if acc else 'scuro',ol=False); P.add(B((fx,y+h*.50-.05,z+d/2+.05),(.38,.07,.12),.01),'cuoio2'); P.add(B((fx,y+h*.5+.22,z+d/2+.05),(.03,.5,.03),.004),'cuoio2',ol=False)
    P.add(muovi(tornio([(.13,0),(.01,.03)],10),E(PI/2),(x,y+h+ht*.36,z+d/2)),'gemma' if seme%2 else 'scuro',ol=False)
def t_torre():
    """la torre dell'orologio col quadrante acceso"""
    P=Pezzo('torre'); z=-7.4; muro(P,-1.25,1.25,0,5.2,z,2.2,26,'pelo','capelli'); [P.add(B((s*1.25,2.6,z+1.1),(.30,5.2,.30),.03),'capelli') for s in(-1,1)]; [P.add(B((0,y,z),(2.95,.22,2.7),.04),'capelli') for y in(2.55,5.2)]
    f=z+1.13; P.add(muovi(tornio([(.98,0),(.98,.10),(.90,.10)],30),E(PI/2),(0,3.95,f)),'oro'); P.add(muovi(tornio([(.86,.08),(.01,.09)],28),E(PI/2),(0,3.95,f)),'gemma',ol=False); [P.add(muovi(B((0,.70,0),(.05 if i%3 else .10,.18,.04),.005),E(0,0,TAU*i/12),(0,3.95,f+.12)),'scuro',ol=False) for i in range(12)]; [P.add(muovi(piastra([(-w,-.12),(w,-.12),(w*.6,l*.8),(0,l),(-w*.6,l*.8)],.04,.005,'xy'),E(0,0,a),(0,3.95,f+.16)),'scuro',ol=False) for w,l,a in((.06,.68,-.35),(.08,.46,1.15))]; pal(P,(0,3.95,f+.18),.09,'oro',8)
    [P.add(muovi(piastra(sagarco(.24,.62),.05,.005,'xy'),None,(x,1.0,f-.02)),'gemma',ol=False) for x in(-.5,.5)]
    P.add(tornio([(2.05,5.30),(1.55,5.65),(.95,6.6),(.30,7.9),(.02,8.5)],4,c=(0,0,0)),'stoffa3'); W,F,*_=P.p.pop()[:2]+(0,); P.add(muovi((W,F),E(0,PI/4,0),(0,0,z)),'stoffa3'); cil(P,(0,8.4,z),(0,9.0,z),.03,'acciaio2',5); return P,4500
def t_case():
    P=Pezzo('case')
    for i,(x,w,h,ht,z) in enumerate(((-9.6,2.4,2.4,1.9,-7.6),(-7.2,2.1,3.1,1.7,-7.2),(-5.0,2.2,2.2,2.0,-7.8),(-3.0,1.7,2.9,1.5,-8.4),(3.0,1.8,2.5,1.7,-8.2),(5.0,2.1,3.2,1.8,-7.6),(7.3,2.3,2.3,2.0,-7.2),(9.7,2.2,3.0,1.7,-7.7))): tettuccio(P,(x,-.4,z),w,h,1.8,ht,'stoffa3' if i%2 else 'stoffa','pelo' if i%2 else 'capelli',2,i); P.add(B((x+w*.28,h+ht*.62,z-.2),(.34,1.1,.34),.03),'capelli'); P.add(B((x+w*.28,h+ht*.62+.58,z-.2),(.44,.12,.44),.02),'pelo')
    return P,7000
def t_gargolla():
    """doccione alato accovacciato sul cornicione"""
    P=Pezzo('gargolla'); pietra(P,(0,.35,0),(1.2,.7,1.0),'capelli',.02,.05); pietra(P,(0,.78,0),(1.4,.18,1.2),'pelo',.012,.04); P.add(rumore(sfera((0,1.28,-.08),(.30,.42,.32),11,8),.03,4),'acciaio2'); P.add(rumore(sfera((0,1.78,.16),(.20,.19,.22),11,8),.02,6),'acciaio2'); P.add(sfera((0,1.70,.34),(.11,.08,.12),8,5),'acciaio2')
    for s in(-1,1): pal(P,(s*.08,1.83,.35),.032,'gemma',6,False); cil(P,(s*.12,1.93,.10),(s*.24,2.20,-.02),.055,'acciaio2',6,.006); P.add(tubo([(s*.24,1.45,.05),(s*.40,1.15,.30),(s*.26,.90,.45)],[.10,.08,.07],7,8),'acciaio2'); P.add(tubo([(s*.22,1.0,-.05),(s*.48,1.25,.20),(s*.38,.90,.30)],[.16,.13,.08],7,8),'acciaio2'); P.add(muovi(piastra([(0,-.1),(.10,.55),(.55,1.05),(1.05,.90),(.88,.55),(.82,.20),(.58,.25),(.46,-.10),(.26,.05)],.05,.01,'xy'),E(0,-s*.35,0),(s*.16,1.45,-.24),(s,1,1)),'acciaio2')
    return P,1500
def t_comignolo():
    """comignoli, abbaino e una corda tesa col rampino"""
    P=Pezzo('comignolo'); muro(P,-.45,.45,0,1.7,0,.8,5,'pelo','capelli'); P.add(B((0,1.75,0),(1.1,.16,1.0),.03),'capelli'); [P.add(tornio([(.14,1.8),(.12,2.25),(.16,2.28),(.16,2.34)],9,c=(x,0,0)),'bocca') for x in(-.22,.22)]; P.add(tubo([(.3,1.5,.42),(.7,.9,.5),(1.3,.35,.4),(1.9,.05,.3)],[.03]*4,5,16),'lana'); [P.add(tubo([(.3,1.5,.42),(.3+.18*math.cos(a),1.72,.42+.18*math.sin(a)),(.3+.26*math.cos(a),1.55,.42+.26*math.sin(a))],[.03,.028,.008],5,6),'acciaio') for a in(0,2.1,4.2)]
    # un gatto nero
    P.add(sfera((-.95,.24,.2),(.16,.24,.20),9,6),'scuro'); pal(P,(-.95,.53,.27),.12,'scuro',8); [P.add(tornio([(.045,0),(.003,.12)],5,c=(-.95+s*.07,.60,.27)),'scuro') for s in(-1,1)]; [pal(P,(-.95+s*.045,.55,.375),.022,'gemma',5,False) for s in(-1,1)]; P.add(tubo([(-1.05,.08,.1),(-1.3,.12,.15),(-1.35,.40,.1),(-1.22,.52,.1)],[.04,.04,.035,.02],6,10),'scuro'); return P,1700
ASS={'torre':t_torre,'case':t_case,'gargolla':t_gargolla,'comignolo':t_comignolo}
PAL_ASS=dict(pelo=0x6a6480,capelli=0x4c4862,stoffa=0x4a3a78,stoffa3=0x35305c,cuoio2=0x54405c,gemma=0xffcf6a,acciaio2=0x6c6a82,scuro=0x18141f,bocca=0x9a5a58,lana=0xb8a484,oro=0xc99a4a)
# ============================================================ MONACO: il tempio fra le nuvole
def m_tempio():
    P=Pezzo('tempio'); z=-7
    for i in range(7): P.add(rumore(B((0,.12+i*.22,z+2.9-i*.34),(4.6-i*.10,.24,.60),.03),.012,2,i),'pelo' if i%2 else 'capelli')
    P.add(B((0,.78,z-.6),(7.0,1.56,2.8),.05),'capelli'); y=1.56
    for x in(-2.7,-1.35,1.35,2.7): P.add(tornio([(.26,y),(.26,y+.14),(.19,y+.2),(.18,y+2.35),(.26,y+2.5)],12,c=(x,0,z+.55)),'stoffa'); P.add(tornio([(.195,y+1.9),(.195,y+2.1)],12,c=(x,0,z+.55),tappi=False),'oro',ol=False)
    P.add(B((0,y+1.25,z-.5),(5.6,2.5,.3),.02),'lana'); P.add(muovi(piastra(sagarco(.78,1.2),.08,.01,'xy'),None,(0,y,z-.28)),'gemma',ol=False); P.add(muovi(toro((0,0,0),.86,.09,'z',26,6,arco=PI,da=-PI/2),None,(0,y+1.2,z-.24)),'oro'); [P.add(B((x,y+1.3,z-.32),(.9,1.3,.06),.01),'gemma',ol=False) for x in(-2.05,2.05)]; [P.add(B((x+q,y+1.3,z-.27),(.06,1.3,.05),.01),'cuoio') for x in(-2.05,2.05) for q in(-.25,0,.25)]
    P.add(B((0,y+2.55,z+.5),(6.2,.26,.34),.03),'cuoio'); tetto(P,(0,y+2.65,z-.1),4.2,2.4,1.25,'stoffa3',.55); P.add(B((0,y+4.15,z-.1),(2.2,.55,1.1),.03),'lana'); tetto(P,(0,y+4.35,z-.1),2.3,1.4,1.0,'stoffa3',.42); P.add(tornio([(.16,0),(.22,.14),(.08,.3),(.13,.5),(.01,.85)],10,c=(0,y+5.3,z-.1)),'oro'); return P,5500
def m_gong():
    P=Pezzo('gong'); [cil(P,(s*.85,0,0),(s*.85,2.35,0),.09,'stoffa',9) for s in(-1,1)]; [P.add(B((s*.85,.08,0),(.30,.16,.9),.03),'cuoio') for s in(-1,1)]; P.add(tubo([(-1.25,2.42,0),(-.6,2.32,0),(.6,2.32,0),(1.25,2.42,0)],[.10]*4,8,12),'stoffa'); [cil(P,(s*.35,2.3,0),(s*.35,1.85,0),.018,'lana',4) for s in(-1,1)]
    P.add(muovi(tornio([(.66,-.03),(.68,.05),(.56,.07),(.52,.04),(.20,.05),(.16,.12),(.01,.14)],28),E(PI/2),(0,1.32,0)),'oro'); cil(P,(1.10,.02,.35),(.88,1.25,.12),.03,'cuoio2',5); pal(P,(.86,1.36,.10),.12,'lana',8); return P,1100
def m_pino():
    """pino dei monti a nuvolette, su una roccia"""
    P=Pezzo('pino'); masso(P,(0,0,0),(1.1,.75,.85),'pelo','stoffa2',4); K=[(-.1,.7,0),(.25,1.5,0),(-.15,2.4,.1),(.35,3.3,0),(.2,4.1,0)]; P.add(tubo(K,[.26,.20,.17,.12,.06],9,20,bugna=lambda t,a:1+.1*math.sin(a*3+t*15)),'cuoio')
    for i,(x,y,z,r) in enumerate(((1.35,2.0,.1,.75),(-1.25,2.75,.1,.85),(1.3,3.4,0,.80),(-.55,3.95,.1,.70),(.35,4.55,0,.78))): P.add(tubo([(0,y-.45,0),(x*.55,y-.25,z),(x,y-.05,z)],[.10,.07,.03],6,7),'cuoio'); P.add(rumore(sfera((x,y+.05,z),(r,r*.34,r*.74),14,7),r*.10,3,i),'stoffa2'); P.add(rumore(sfera((x*.92,y+.26,z),(r*.62,r*.26,r*.5),11,6),r*.08,3,i+9),'capelli' if False else 'iride')
    return P,2600
def m_bandiere():
    """filo di bandierine di preghiera, da un lato all'altro (mezza larghezza 5)"""
    P=Pezzo('bandiere'); y=lambda x:-1.25*(1-(x/5)**2); P.add(tubo([(x,y(x),0) for x in np.linspace(-5,5,31)],[.022]*31,5,50),'lana')
    for i in range(19): x=-4.5+i*.5; a=math.atan2(2.5*x/25,1); P.add(muovi(piastra([(-.19,0),(.19,0),(.17,-.46),(-.16,-.44)],.02,.003,'xy'),E(.1*math.sin(i*2),0,a),(x,y(x)-.01,.02)),('stoffa','bianco','bocca','oro','stoffa2')[i%5])
    return P,700
def m_incenso():
    P=Pezzo('incenso'); [P.add(tubo([(math.sin(a)*.30,.55,math.cos(a)*.30),(math.sin(a)*.44,.30,math.cos(a)*.44),(math.sin(a)*.36,0,math.cos(a)*.36)],[.08,.07,.05],7,7),'oro') for a in(0,2.1,4.2)]; P.add(tornio([(.20,.45),(.46,.58),(.52,.85),(.44,1.05),(.50,1.12),(.50,1.18),(.40,1.16)],18),'oro'); P.add(tornio([(.42,1.10),(.01,1.14)],14),'pelo',ol=False); [P.add(muovi(toro((0,0,0),.17,.045,'z',14,5),None,(s*.60,1.15,0)),'oro') for s in(-1,1)]; [(cil(P,(x,1.1,z),(x*1.2,1.75+.1*i,z),.018,'bocca',4),pal(P,(x*1.2,1.77+.1*i,z),.035,'gemma',5,False)) for i,(x,z) in enumerate(((-.12,.05),(.02,-.06),(.14,.06)))]; return P,1100
MON={'tempio':m_tempio,'gong':m_gong,'pino':m_pino,'bandiere':m_bandiere,'incenso':m_incenso}
PAL_MON=dict(pelo=0x9a96a2,capelli=0x716e80,stoffa=0xb8392c,stoffa3=0x2f6a78,lana=0xe8d6b0,cuoio=0x4e3428,cuoio2=0x7a5236,stoffa2=0x3f7452,iride=0x5f9a62,bocca=0xe88a3a,bianco=0xf2eee2,gemma=0xffc665,oro=0xe0ab48)
# ============================================================ DRUIDO: il cerchio di pietre
def d_cerchio():
    """tre portali di pietra con le rune accese; quello di mezzo incornicia l'eroe"""
    P=Pezzo('cerchio')
    for x,z,ry,h,w in((0,-7.4,0,4.6,1.75),(-4.5,-6.4,.55,3.5,1.25),(4.5,-6.4,-.55,3.6,1.25),(-8.3,-5.4,.9,3.1,1.1),(8.3,-5.4,-.9,3.0,1.1)):
        def f(Q,h=h,w=w,k=int(abs(x)*3+x)):
            for s in(-1,1): Q.add(rumore(muovi(scatola((0,h/2,0),(1.05,h,.85),.14,3),E(0,0,-s*.035),(s*w,0,0)),.09,1.1,k+s),'pelo'); Q.add(rumore(sfera((s*w,.1,.1),(.85,.22,.70),9,5),.05,2,k),'stoffa2')
            Q.add(rumore(muovi(scatola((0,h+.36,0),(w*2+1.5,.78,.95),.14,3),E(0,0,.02),None or (0,0,0)),.09,1.1,k+5),'pelo'); Q.add(rumore(sfera((-.2,h+.76,0),(w+.45,.12,.46),12,5),.05,2,k),'stoffa2',ol=False)
            for s in(-1,1):
                for i in range(4): y=h*.28+i*.55; p=(s*w,y,.47); [Q.add(muovi(B((0,0,0),(.06,.30,.05),.006),E(0,0,a),(p[0]+d,y,p[2])),'gemma',ol=False) for a,d in(((0,-.06),(.8,.08)) if i%2 else ((.5,0),(-.5,0)))]
                for j in range(5): Q.add(tubo([(s*(w-.3+j*.16),h-.02,.50),(s*(w-.28+j*.16),h-.4-.12*(j%3),.55),(s*(w-.32+j*.16),h-.7-.25*(j%2),.52)],[.035,.03,.01],5,5),'stoffa2',ol=False)
            Q.add(muovi(toro((0,0,0),.24,.045,'z',18,5),None,(0,h+.36,.50)),'gemma',ol=False); pal(Q,(0,h+.36,.50),.07,'gemma',6,False)
        G(P,f,E(0,ry,0),(x,0,z))
    return P,8500
def d_quercia():
    P=Pezzo('quercia'); bg=lambda t,a:1+.12*math.sin(a*4+t*7); P.add(tubo([(0,-.1,0),(-.15,1.1,0),(.15,2.2,0),(.0,3.4,0)],[.85,.55,.46,.36],13,20,bugna=bg),'cuoio2'); [P.add(tubo([(0,.4,0),(math.sin(a)*.9,.12,math.cos(a)*.9),(math.sin(a)*1.7,-.08,math.cos(a)*1.6)],[.36,.20,.03],7,9),'cuoio2') for a in(.3,1.4,2.7,3.9,5.2)]
    N=((1.9,3.6,.2,1.15),(-1.8,3.7,.1,1.2),(.2,4.9,0,1.5),(1.3,4.7,.3,1.0),(-1.2,4.8,.2,1.05),(0,4.0,.7,1.0))
    for i,(x,y,z,r) in enumerate(N): P.add(tubo([(0,2.6,0),(x*.5,y-.6,z),(x*.9,y-.1,z)],[.24,.16,.07],7,8),'cuoio2'); P.add(rumore(sfera((x,y,z),(r,r*.68,r*.85),16,10),r*.17,1.9,i),'stoffa2' if i%2 else 'iride')
    [P.add(tubo([(x,3.4,.6),(x+.05,2.7,.65),(x-.03,2.2-.1*k,.62)],[.04,.035,.01],5,6),'iride',ol=False) for k,x in enumerate((-1.9,-1.3,1.2,1.7,2.2))]; pal(P,(-.05,1.55,.50),(.20,.28,.08),'scuro',10,False); [pal(P,(-.05+s*.07,1.60,.57),.03,'gemma',5,False) for s in(-1,1)]; return P,4200
def d_totem():
    """totem col teschio di cervo, piume e funghi"""
    P=Pezzo('totem'); masso(P,(0,0,0),(.55,.34,.48),'pelo','stoffa2',2); cil(P,(0,.1,0),(.04,2.0,0),.08,'cuoio',7); P.add(rumore(tornio([(.03,-.42),(.10,-.36),(.13,-.05),(.21,.16),(.16,.32),(.02,.36)],11,c=(.04,2.05,.14),sz=.8),.01,5),'osso'); [pal(P,(.04+s*.12,2.14,.29),(.055,.06,.03),'gemma',7,False) for s in(-1,1)]
    for s in(-1,1):
        K=[(.04+s*.12,2.34,.1),(.04+s*.45,2.62,.05),(.04+s*.62,3.05,.08),(.04+s*.50,3.50,.12)]; P.add(tubo(K,[.055,.05,.04,.008],7,14),'osso'); C=cr(K,8); [P.add(tubo([C[k],C[k]+np.array((s*.16,.16,.08)),C[k]+np.array((s*.22,.42,.10))],[.035,.028,.006],5,6),'osso') for k in(2,4)]; [P.add(muovi(piastra([(-.05,0),(.05,0),(.07,-.30),(0,-.48),(-.07,-.30)],.015,.002,'xy'),E(0,0,s*.25),(.04+s*(.18+.10*j),1.78-.05*j,.12)),('stoffa3','bianco')[j]) for j in range(2)]
    for x,z,h in((.55,.35,.36),(.78,.10,.22),(-.60,.38,.46),(-.85,.20,.28)): P.add(tornio([(.07,0),(.05,h)],7,c=(x,0,z)),'osso'); P.add(tornio([(.02,h-.03),(.22,h-.02),(.17,h+.12),(.01,h+.20)],11,c=(x,0,z)),'gemma',ol=False)
    return P,2000
DRU={'cerchio':d_cerchio,'quercia':d_quercia,'totem':d_totem}
PAL_DRU=dict(pelo=0x7f8a8c,stoffa2=0x4c8048,iride=0x376a4a,cuoio=0x46342a,cuoio2=0x5d4636,osso=0xe2d8bc,stoffa3=0xd8823a,bianco=0xeae6da,gemma=0x9dffb0,scuro=0x18181a)
# ============================================================ STREGA DEL GELO: il palazzo di ghiaccio
def g_palazzo():
    P=Pezzo('palazzo'); z=-7.4
    for x,h,r,dz in((0,8.2,1.05,-1.0),(-1.75,6.3,.72,-.5),(1.75,6.5,.72,-.5),(-3.0,4.7,.58,.0),(3.0,4.6,.58,.0),(-4.2,3.2,.48,.3),(4.2,3.3,.48,.3)):
        P.add(tornio([(r*1.25,0),(r*1.05,.4),(r*.82,h*.52),(r*1.12,h*.60),(r*1.12,h*.64),(r*.75,h*.70),(.01,h)],8,c=(x,0,z+dz)),'iride'); P.add(tornio([(r*1.16,h*.60),(r*1.20,h*.62),(r*1.16,h*.645)],8,c=(x,0,z+dz)),'bianco'); [cristallo(P,(x+math.sin(a)*r*1.05,h*.63,z+dz+math.cos(a)*r*1.05),h*.13,r*.17,'bianco',E(math.cos(a)*.25,0,-math.sin(a)*.25)) for a in(-1.2,0,1.2)]; [P.add(muovi(piastra(sagarco(r*.17,h*.07),.06,.005,'xy'),None,(x,h*q,z+dz+r*.93)),'gemma',ol=False) for q in((.36,.47) if abs(x)>.1 else (.50,))]
    P.add(B((0,1.6,z+.2),(5.4,3.2,1.0),.06),'stoffa'); [cristallo(P,(x,3.15,z+.4),.9-.10*abs(i-4),.20,'bianco') for i,x in enumerate(np.linspace(-2.5,2.5,9))]
    P.add(muovi(piastra([(-1.05,0),(1.05,0),(1.05,1.7),(0,3.15),(-1.05,1.7)],.12,.02,'xy'),None,(0,0,z+.72)),'bianco'); P.add(muovi(piastra([(-.80,0),(.80,0),(.80,1.6),(0,2.72),(-.80,1.6)],.12,.02,'xy'),None,(0,0,z+.80)),'gemma',ol=False)
    for k in range(6): a=TAU*k/6; c=np.array((0,3.75,z+.78)); d=np.array((math.sin(a),math.cos(a),0)); cil(P,c,c+d*.52,.035,'gemma',5,ol=False); [cil(P,c+d*.32,c+d*.32+np.array((math.sin(a+q),math.cos(a+q),0))*.18,.025,'gemma',4,ol=False) for q in(-.8,.8)]
    P.add(rumore(sfera((0,0,z+.7),(5.6,.32,1.7),18,6),.07,1.2),'bianco',ol=False); return P,6500
def g_cristalli():
    P=Pezzo('cristalli')
    for x,zz,h,r,ax,az in((0,0,2.7,.34,0,.05),(.50,.10,1.9,.27,.05,-.32),(-.48,.05,1.7,.26,.05,.36),(.18,.42,1.1,.20,.35,-.1),(-.25,.40,.85,.17,.30,.25),(.95,.05,1.0,.18,0,-.60),(-.95,.10,.9,.17,0,.62)): cristallo(P,(x,-.05,zz),h,r,'iride' if h>1.2 else 'gemma',E(ax,.3,az)); 
    P.add(rumore(sfera((0,0,.1),(1.4,.22,.8),12,5),.05,2),'bianco',ol=False); return P,700
def g_statua():
    """cavaliere rimasto nel blocco di ghiaccio"""
    P=Pezzo('statua'); P.add(tornio([(.20,.35),(.30,.5),(.24,1.0),(.34,1.45),(.16,1.62)],11,c=(0,0,-.02),sz=.7),'acciaio2'); P.add(sfera((0,1.82,.04),(.19,.22,.19),10,7),'acciaio2'); P.add(B((0,1.82,.21),(.24,.05,.05),.01),'scuro',ol=False); [P.add(tubo([(s*.32,1.42,0),(s*.45,1.1,.18),(s*.10,.95,.36)],[.10,.09,.08],7,7),'acciaio2') for s in(-1,1)]; G(P,lambda Q:spada(Q,1.0,.12),E(PI),(0,1.15,.40))
    for x,zz,h,r,ax,az in((0,-.35,2.5,.62,0,.04),(-.52,.0,2.0,.32,0,.12),(.55,-.05,2.2,.34,0,-.10),(-.40,.45,.95,.24,.2,.2),(.42,.48,.8,.22,.2,-.2)): cristallo(P,(x,-.05,zz),h,r,'iride',E(ax,.5,az))
    P.add(rumore(sfera((0,0,.1),(1.2,.22,.9),12,5),.05,2),'bianco',ol=False); return P,1500
GEL={'palazzo':g_palazzo,'cristalli':g_cristalli,'statua':g_statua,'abete':abete}
PAL_GEL=dict(iride=0x6fb6e6,stoffa=0x4a86c4,bianco=0xe4f2ff,gemma=0xb8f0ff,stoffa2=0x3a6878,cuoio=0x3e3644,acciaio2=0x5a6a88,scuro=0x141a2a,acciaio=0xa8b8d0,oro=0xb8c8e0)
# ============================================================ MAGO DEL FUOCO: nel cuore del vulcano
def basalto(P,x,z,h,r,s='pelo',k=0): P.add(tornio([(r,-.1),(r,h-.05),(r*.88,h)],6,c=(x,0,z)),s)
def f_porta():
    """portale di basalto con la cascata di lava e il volto di pietra"""
    P=Pezzo('porta'); z=-7.4; R=random.Random(8)
    for i in range(46):
        x=-7.4+i*.33; 
        if abs(x)<1.25: continue
        h=2.0+2.9*math.exp(-((abs(x)-1.9)/1.7)**2)+R.uniform(-.35,.45); basalto(P,x,z+R.uniform(-.4,.4),h,.27,'pelo' if i%3 else 'capelli')
    for i in range(9): a=PI*(i+.5)/9; pietra(P,(math.cos(a)*1.65,3.1+math.sin(a)*1.65,z+.25),(.72,.62,1.0),'capelli' if i%2 else 'pelo',.05,.08,E(0,0,a))
    P.add(tubo([(0,4.55,z-.3),(.05,3.4,z-.15),(-.05,1.6,z-.1),(0,0,z+.1)],[.70,.80,.95,1.25],12,20,flat=.35,su=(0,0,1),bugna=lambda t,a:1+.12*math.sin(a*4+t*9)),'gemma',ol=False); [P.add(tubo([(x,4.4,z+.12),(x*1.1,2.6,z+.22),(x*1.3,.3,z+.42)],[.06,.08,.05],5,9),'oro',ol=False) for x in(-.55,-.15,.35,.62)]
    # il volto sopra l'arco
    P.add(rumore(sfera((0,5.35,z+.45),(1.05,.85,.55),14,9),.10,1.6),'pelo'); [P.add(muovi(piastra([(-.30,-.04),(.26,.14),(.28,.0),(-.10,-.20)],.10,.02,'xy'),None,(s*.44,5.45,z+.96),(-s,1,1)),'gemma',ol=False) for s in(-1,1)]; P.add(B((0,4.98,z+.92),(1.0,.14,.12),.02),'gemma',ol=False); [P.add(tornio([(.07,0),(.01,-.20)],5,c=(-.4+i*.2,5.07,z+.98)),'capelli') for i in range(5)]; [P.add(tubo([(s*.75,5.8,z+.3),(s*1.35,6.35,z+.3),(s*1.15,7.05,z+.35)],[.26,.18,.02],8,10),'capelli') for s in(-1,1)]
    return P,6500
def f_guglia():
    """guglia di ossidiana crepata di lava"""
    P=Pezzo('guglia'); [cristallo(P,(x,-.1,zz),h,r,'capelli',E(ax,.4,az)) for x,zz,h,r,ax,az in((0,0,4.3,.62,0,.06),(.75,.1,2.7,.42,.05,-.22),(-.72,.15,2.3,.40,.05,.26),(.35,.6,1.2,.28,.3,-.1),(-.35,.65,.95,.24,.3,.2))]; P.add(tubo([(.05,.1,.60),(-.10,.9,.58),(.12,1.7,.55),(-.02,2.6,.46)],[.07,.06,.05,.01],5,12),'gemma',ol=False); P.add(tubo([(.85,.1,.48),(.98,.8,.44),(1.02,1.5,.30)],[.05,.04,.01],5,8),'gemma',ol=False); masso(P,(0,0,.3),(1.2,.35,.8),'pelo',None,5); P.add(rumore(sfera((0,.02,.75),(1.1,.09,.5),12,5),.03,3),'gemma',ol=False); return P,900
def f_braciere():
    P=Pezzo('braciere'); braciere(P,(0,0,0),1.15,'acciaio2'); [P.add(tubo([(math.sin(a)*.36,1.35,math.cos(a)*.36),(math.sin(a)*.55,1.55,math.cos(a)*.55),(math.sin(a)*.48,1.85,math.cos(a)*.48)],[.06,.05,.008],6,7),'acciaio2') for a in(0,1.57,3.14,4.71)]; cranio(P,(0,.72,.22),1.0); return P,1300
FUO={'porta':f_porta,'guglia':f_guglia,'braciere':f_braciere}
PAL_FUO=dict(pelo=0x5a4a52,capelli=0x382e3a,gemma=0xff8a2a,oro=0xffd05a,acciaio2=0x4a4048,osso=0xd8c8a8,scuro=0x140e12,lana=0xd8c8a8)
# ============================================================ EVOCATORE: la torre nella tempesta
def e_torre():
    """la torre dei fulmini: anelli di rame, quattro bracci e la sfera carica in cima"""
    P=Pezzo('torre'); z=-7.4; P.add(tornio([(2.0,0),(1.9,.5),(1.45,.75),(1.15,3.2),(1.05,4.2),(1.6,4.5),(1.6,4.8)],16,c=(0,0,z)),'pelo')
    for i in range(30): a=r_(-1.45,1.45); y=.95+round(r_(0,9))*.34; r=1.45-(y-.75)*.12; pietra(P,(math.sin(a)*r,y,z+math.cos(a)*r),(.42,.26,.14),'capelli' if i%3 else 'pelo',.01,.03,E(0,a,0))
    P.add(muovi(piastra(sagarco(.42,.95),.12,.01,'xy'),None,(0,.75,z+1.40)),'gemma',ol=False); arcodi(P,0,1.70,.50,z+1.44,.16,'capelli',7,.18); [P.add(muovi(piastra(sagarco(.15,.42),.10,.01,'xy'),None,(x,2.9,z+1.13)),'gemma',ol=False) for x in(-.4,.4)]
    for i in range(10): a=TAU*i/10; pietra(P,(math.sin(a)*1.5,5.0,z+math.cos(a)*1.5),(.42,.40,.24),'pelo',.01,.03,E(0,a,0))
    cil(P,(0,4.7,z),(0,6.6,z),.16,'acciaio2',9); [P.add(toro((0,5.05+i*.26,z),.50-.05*i,.075,'y',22,6),'oro') for i in range(5)]; pal(P,(0,6.95,z),.48,'gemma',14,False)
    for a in(PI/4,PI*3/4,PI*5/4,PI*7/4): d=np.array((math.sin(a),0,math.cos(a))); P.add(tubo([np.array((0,4.8,z))+d*1.3,np.array((0,5.9,z))+d*1.65,np.array((0,7.0,z))+d*1.1,np.array((0,7.45,z))+d*.45],[.13,.11,.09,.02],7,14),'oro')
    return P,6000
def e_palo():
    """parafulmine di rame con le spire e la sfera"""
    P=Pezzo('palo'); masso(P,(0,0,0),(.62,.34,.52),'pelo',None,3); P.add(tornio([(.30,.2),(.24,.5),(.10,.62),(.07,2.6)],10),'acciaio2'); [P.add(toro((0,.80+i*.17,0),.24-.012*i,.05,'y',16,5),'oro') for i in range(8)]; P.add(tornio([(.16,2.5),(.22,2.6),(.06,2.7)],10),'oro'); pal(P,(0,2.98,0),.27,'gemma',12,False); [P.add(tubo([(s*.12,2.62,0),(s*.42,2.85,0),(s*.34,3.25,0)],[.04,.035,.008],6,7),'oro') for s in(-1,1)]; catena(P,(.1,.45,.2),(1.0,.05,.55),8,.06); return P,1300
def e_rovina():
    """muro diroccato con un arco spezzato"""
    P=Pezzo('rovina'); muro(P,-1.6,-.75,0,2.9,0,.7,7); muro(P,.75,1.4,0,1.7,0,.7,4); [pietra(P,(math.cos(a)*1.15,2.4+math.sin(a)*1.15,0),(.50,.46,.66),'capelli',.03,.05,E(0,0,a)) for a in(PI,PI*.87,PI*.74,PI*.61,PI*.48)]; [pietra(P,(x,y,zz),(.5,.34,.42),'pelo',.03,.05,E(.2,x,.2)) for x,y,zz in((.35,.16,.4),(.95,.15,.7),(-.35,.14,.6),(1.75,.2,.2))]; [P.add(sfera((x,y,.36),(.22,.10,.10),6,4),'stoffa2',ol=False) for x,y in((-1.4,2.0),(-1.0,2.7),(1.2,1.5))]; return P,1700
TEM={'torre':e_torre,'palo':e_palo,'rovina':e_rovina}
PAL_TEM=dict(pelo=0x6e7690,capelli=0x4c526c,acciaio2=0x3c4258,oro=0xc87f4a,gemma=0xc9e4ff,stoffa2=0x46606a,scuro=0x141620)
# ============================================================ NINJA: il villaggio nel bambù
def j_casa():
    P=Pezzo('casa'); z=-7.2; [cil(P,(x,-.1,z+q),(x,1.2,z+q),.13,'cuoio',8) for x in(-2.4,-.8,.8,2.4) for q in(.9,-.6)]; P.add(B((0,1.22,z+.2),(6.0,.20,2.9),.03),'cuoio2'); P.add(B((0,2.45,z-.3),(4.8,2.3,1.6),.03),'cuoio')
    for x in(-1.65,0,1.65): P.add(B((x,2.35,z+.53),(1.25,1.85,.06),.01),'gemma',ol=False); [P.add(B((x+q,2.35,z+.58),(.05,1.85,.05),.005),'cuoio',ol=False) for q in(-.31,0,.31)]; [P.add(B((x,1.75+k*.6,z+.58),(1.25,.05,.05),.005),'cuoio',ol=False) for k in range(3)]
    P.add(muovi(sfera((0,0,0),(.24,.36,.04),10,7),None,(-1.65,2.35,z+.60)),'scuro',ol=False); pal(P,(-1.65,2.82,z+.60),(.15,.16,.04),'scuro',9,False)      # un'ombra dietro la carta
    P.add(B((0,1.62,z+1.55),(5.9,.08,.08),.01),'stoffa'); [P.add(B((-2.85+i*.95,1.45,z+1.55),(.09,.5,.09),.01),'stoffa') for i in range(7)]; tetto(P,(0,3.55,z),3.9,2.3,1.35,'stoffa3',.40); P.add(B((0,5.15,z),(1.9,.7,1.0),.03),'cuoio'); P.add(B((0,5.15,z+.52),(1.3,.40,.05),.01),'gemma',ol=False); tetto(P,(0,5.45,z),2.0,1.3,.95,'stoffa3',.34); P.add(B((0,6.45,z),(1.0,.16,.2),.03),'oro')
    for x in(-2.75,2.75): cil(P,(x,3.5,z+1.6),(x,3.2,z+1.6),.02,'scuro',4); P.add(tornio([(.12,2.45),(.25,2.60),(.27,2.85),(.25,3.05),(.12,3.2)],12,c=(x,0,z+1.6)),'bocca',ol=False); [P.add(tornio([(.13,y),(.13,y+.06)],10,c=(x,0,z+1.6)),'scuro') for y in(2.40,3.18)]
    return P,5000
def j_bambu():
    P=Pezzo('bambu'); R=random.Random(6)
    for i in range(11):
        x=-1.5+i*.30+R.uniform(-.1,.1); z=R.uniform(-.7,.5); h=R.uniform(4.2,6.6); t=R.uniform(-.35,.35); r=R.uniform(.065,.10); P.add(tubo([(x,-.1,z),(x+t*.3,h*.5,z),(x+t,h,z)],[r,r*.9,r*.5],7,8),'stoffa2' if i%3 else 'iride'); [P.add(toro((x+t*(q/h)**2,q,z),r*1.02,.018,'y',8,4),'iride' if i%3 else 'stoffa2',ol=False) for q in np.arange(.55,h*.92,.62)]
        for k in range(8): q=h-.15-k*.36; s=1 if k%2 else -1; P.add(muovi(piastra([(0,0),(.24,.08),(.66,-.06),(.24,-.06)],.014,.002,'xy'),E(0,(0 if s>0 else PI)+.5*(k%3-1),-.45),(x+t*(q/h)**2,q,z)),'stoffa2' if k%2 else 'iride')
    return P,4200
def j_palo():
    """palo d'allenamento con kunai e shuriken piantati"""
    P=Pezzo('palo'); masso(P,(0,0,0),(.42,.16,.38),'pelo'); cil(P,(0,0,0),(0,1.95,0),.21,'cuoio2',11); [P.add(tornio([(.235,y),(.235,y+.20)],12,tappi=False),'lana') for y in(.62,1.25)]; [cil(P,(.15*math.cos(a),y,.15*math.sin(a)),(.72*math.cos(a),y+.05,.72*math.sin(a)),.05,'cuoio',6) for y,a in((1.62,.25),(1.05,2.8),(1.05,.9))]
    for x,y,a in((.05,1.50,.3),(-.08,.95,-.4)): P.add(muovi(piastra([(math.cos(TAU*k/8)*(.17 if k%2==0 else .055),math.sin(TAU*k/8)*(.17 if k%2==0 else .055)) for k in range(8)],.03,.006,'xy'),E(0,PI/2-.3,a),(x,y,.27)),'acciaio')
    p=np.array((.02,1.78,.20)); P.add(tubo([p,p+(.03,.04,.24)],[.045,.03],5,2),'acciaio'); cil(P,p+(.03,.04,.24),p+(.05,.07,.42),.025,'stoffa',5); P.add(muovi(toro((0,0,0),.05,.014,'z',10,4),None,p+(.055,.08,.47)),'acciaio'); return P,1100
NIN={'casa':j_casa,'bambu':j_bambu,'palo':j_palo,'lanterna':L1.s_lanterna}
PAL_NIN=dict(cuoio=0x3a2a2c,cuoio2=0x6a4a3a,stoffa=0xa8302c,stoffa2=0x4c8a58,stoffa3=0x263a4c,iride=0x347050,gemma=0xffc468,bocca=0xff6a3a,lana=0xcdb68a,pelo=0x6c7484,scuro=0x17131c,oro=0xc99a4a,acciaio=0xb0bccc)
# ============================================================ PALADINO: la cattedrale di luce
def p_abside():
    """l'abside: tre finestroni accesi, colonne d'oro e bianco, il sole in alto"""
    P=Pezzo('abside'); z=-7.6
    def ogiva(w,h,n=8): r=w*2; return [(-w,0),(w,0)]+[(-w+r*math.cos(a),h+r*math.sin(a)) for a in np.linspace(0,PI/3,n)]+[(w-r*math.cos(a),h+r*math.sin(a)) for a in np.linspace(PI/3,0,n)[1:]]
    for x,w,h,y0 in((0,1.15,3.1,.9),(-3.0,.80,2.4,.9),(3.0,.80,2.4,.9),(-5.6,.70,2.0,.9),(5.6,.70,2.0,.9)):
        poli(P,ogiva(w+.30,h),.40,'bianco',(x,y0-.15,z)); poli(P,ogiva(w,h),.14,'gemma',(x,y0,z+.18),ol=False)
        poli(P,ogiva(w*.80,h*.92),.05,'iride',(x,y0+.10,z+.26),ol=False); poli(P,ogiva(w*.42,h*.80),.05,'bocca',(x,y0+.35,z+.30),ol=False); P.add(B((x,y0+h*.55,z+.34),(.08,h*1.15,.06),.01),'oro'); [P.add(B((x,y0+h*q,z+.34),(w*2,.07,.06),.01),'oro') for q in(.30,.62,.94)]
        P.add(muovi(tornio([(w*.30,0),(.01,.03)],14),E(PI/2),(x,y0+h+w*.52,z+.32)),'gemma',ol=False); P.add(muovi(toro((0,0,0),w*.32,.05,'z',16,5),None,(x,y0+h+w*.52,z+.34)),'oro')
    P.add(B((0,.42,z+.1),(13.5,.86,.9),.05),'lana'); P.add(B((0,.90,z+.15),(13.6,.12,1.0),.03),'oro')
    for x in(-6.8,-4.3,-1.75,1.75,4.3,6.8): c=(x,0,z+.55); P.add(tornio([(.42,0),(.42,.35),(.30,.5),(.24,.7),(.23,5.0),(.32,5.2),(.46,5.55),(.46,5.75)],14,c=c),'bianco'); [P.add(toro((x,y,z+.55),r,.045,'y',16,5),'oro') for y,r in((.62,.29),(3.0,.25),(5.08,.28))]
    # il sole
    c=np.array((0,6.2,z+.45)); P.add(muovi(tornio([(.42,0),(.40,.10),(.01,.16)],20),E(PI/2),c),'oro'); [P.add(muovi(piastra([(-.07,.50),(.07,.50),(0,1.05 if i%2 else .82)],.06,.01,'xy'),E(0,0,TAU*i/16),c+(0,0,.03)),'oro') for i in range(16)]; return P,7000
def p_angelo():
    """angelo di marmo con le ali aperte e la spada"""
    P=Pezzo('angelo'); P.add(tornio([(.62,0),(.62,.22),(.50,.30),(.46,.75),(.56,.85),(.56,.95)],8),'lana'); P.add(tubo([(0,.92,0),(0,1.7,0),(0,2.3,0),(0,2.75,0)],[.42,.27,.22,.24],14,14,bugna=lambda t,a:1+.09*(1-t)*math.sin(a*8)),'bianco'); P.add(sfera((0,2.72,0),(.29,.15,.17),10,6),'bianco'); P.add(sfera((0,3.08,.03),(.15,.19,.16),11,8),'bianco'); P.add(muovi(toro((0,0,0),.24,.028,'y',20,5),E(.25),(0,3.36,-.03)),'oro')
    for s in(-1,1):
        P.add(tubo([(s*.26,2.70,0),(s*.36,2.30,.20),(s*.05,2.10,.36)],[.09,.08,.06],7,7),'bianco')
        for k in range(8): a=.10+k*.20; l=1.75-.10*k; P.add(muovi(piastra([(-.10,0),(.10,0),(.13,l*.7),(0,l),(-.13,l*.7)],.045,.01,'xy'),E(0,0,-s*a)@E(-.10),(s*(.16+.03*k),2.52-.03*k,-.16-.012*k)),'bianco')
        P.add(tubo([(s*.14,2.45,-.12),(s*.42,3.05,-.14),(s*.35,3.6,-.16)],[.09,.10,.04],7,8),'oro' if False else 'lana')
    G(P,lambda Q:spada(Q,1.25,.12),E(PI),(0,2.18,.40)); return P,2200
def p_candelabro():
    P=Pezzo('candelabro'); P.add(tornio([(.34,0),(.30,.08),(.08,.16),(.06,.7),(.10,.78),(.05,.86),(.05,1.7),(.12,1.78),(.12,1.84)],12),'oro')
    for s in(-1,1):
        for r,y in((.34,1.62),(.64,1.50)): P.add(tubo([(0,1.35,0),(s*r*.7,1.22,0),(s*r,y,0)],[.035]*3,6,10),'oro')
    for x,y in((0,1.84),(-.34,1.62),(.34,1.62),(-.64,1.50),(.64,1.50)): P.add(tornio([(.04,y),(.11,y+.05),(.11,y+.08)],9),'oro'); w=P.p.pop(); P.p.append((w[0]+np.array((x,0,0)),)+tuple(w[1:])); P.add(tornio([(.055,y+.08),(.05,y+.40)],8,c=(x,0,0)),'bianco'); fiamma(P,(x,y+.41,0),1.0)
    return P,1300
PALA={'abside':p_abside,'angelo':p_angelo,'candelabro':p_candelabro}
PAL_PALA=dict(bianco=0xe6e0d6,lana=0xc8bcae,oro=0xe2b24c,gemma=0xffe08a,iride=0x5a9ade,bocca=0xffb45a,acciaio=0xb8c4d8,cuoio=0x6a4a38,scuro=0x2a2430)
# ============================================================ ASTROMANTE: l'osservatorio
def o_cupola():
    """la cupola spaccata in due col grande cannocchiale"""
    P=Pezzo('cupola'); z=-7.6; P.add(tornio([(3.3,0),(3.3,.3),(3.05,.4),(3.0,2.3),(3.25,2.45),(3.25,2.7)],30,c=(0,0,z)),'pelo')
    for i in range(9): a=-1.4+i*.35; c=np.array((math.sin(a)*3.03,0,z+math.cos(a)*3.03)); P.add(muovi(piastra(sagarco(.26,.85),.10,.01,'xy'),E(0,a,0),c+(0,.70,0)),'gemma' if i!=4 else 'iride',ol=False); [P.add(muovi(tornio([(.13,.35),(.09,.5),(.09,2.2),(.14,2.35)],8),E(0,a+q,0),(math.sin(a+q)*3.12,0,z+math.cos(a+q)*3.12)),'bianco') for q in(-.175,)]
    P.add(toro((0,2.72,z),3.2,.09,'y',44,6),'oro')
    for s in(-1,1):       # i due spicchi della cupola, aperti nel mezzo
        g=[]
        for i in range(9): f=PI/2*i/8; g.append([(s*max(.55 if f<1.4 else .0,math.sin(a)*3.05*math.cos(f)),2.7+3.0*math.sin(f),z+math.cos(a)*3.05*math.cos(f)) for a in np.linspace(.0,PI,15)])
        W,F=griglia(np.array(g)); P.add((W,F),'stoffa'); [P.add(tubo([(s*max(.55,math.sin(a)*3.09*math.cos(f)),2.7+3.04*math.sin(f),z+math.cos(a)*3.09*math.cos(f)) for f in np.linspace(0,1.35,9)],[.05]*9,5,16),'oro') for a in(.18,.75,1.35)]
    P.add(tubo([(0,2.6,z),(.0,3.9,z+.7),(0,5.2,z+1.5)],[.55,.52,.62],16,12),'oro'); d=np.array((0,1.3,.8))/math.hypot(1.3,.8); [P.add(muovi(tornio([(r,0),(r,.14)],18),base(d)@E(PI/2),np.array((0,3.9,z+.7))+d*q),'cuoio') for r,q in((.60,-.7),(.60,.4),(.70,1.35))]; P.add(muovi(tornio([(.56,.10),(.01,.16)],16),base(d)@E(PI/2),np.array((0,3.9,z+.7))+d*1.42),'gemma',ol=False); return P,7000
def o_isola():
    """isolotto sospeso con un cristallo (si fa galleggiare nel gioco)"""
    P=Pezzo('isola'); P.add(rumore(tornio([(.02,-1.5),(.30,-1.0),(.70,-.45),(1.0,-.05),(.92,.08),(.01,.12)],11),.08,1.6,3),'pelo'); P.add(rumore(tornio([(.95,.02),(.80,.14),(.01,.18)],11),.04,2,3),'stoffa2',ol=False); [cristallo(P,(x,.10,zz),h,r,'iride',E(0,.2,az),ol=True) for x,zz,h,r,az in((0,0,1.15,.20,.05),(.30,.1,.75,.14,-.3),(-.28,.05,.62,.13,.35))]; return P,700
def o_sfera():
    """sfera armillare su colonnina: anelli, pianeta in mezzo"""
    P=Pezzo('sfera'); P.add(tornio([(.50,0),(.50,.14),(.30,.24),(.18,.5),(.16,1.1),(.34,1.25),(.34,1.34)],12),'pelo'); P.add(toro((0,1.36,0),.34,.04,'y',18,5),'oro'); c=(0,2.12,0); [P.add(muovi(toro((0,0,0),r,.035,'z',30,5),R,c),'oro') for r,R in((.76,E(0,.3,0)),(.70,E(1.2,.2,0)),(.64,E(.5,1.3,0)))]; pal(P,c,.24,'gemma',12,False); cil(P,(0,1.3,0),(0,1.38,0),.08,'oro',7); [pal(P,(math.cos(a)*r,2.12+math.sin(a)*r,.1),.07,s,7) for a,r,s in((.6,.72,'bocca'),(2.6,.70,'iride'),(4.4,.66,'bianco'))]; return P,1500
def o_pianeta():
    P=Pezzo('pianeta'); P.add(sfera((0,0,0),1.0,26,16),'bocca'); [P.add(tornio([(math.cos(a-.05)*1.012,math.sin(a-.05)*1.012),(math.cos(a+.05)*1.012,math.sin(a+.05)*1.012)],26,tappi=False),'stoffa3',ol=False) for a in(-.5,-.15,.28,.62)]; W,F=griglia(np.array([[(math.sin(a)*r,y,math.cos(a)*r) for a in np.linspace(0,TAU,41)[:-1]] for r,y in((1.35,0),(1.95,.02),(1.95,-.02),(1.35,-.02))]),True,True); P.add((W,F),'oro'); return P,1600
AST={'cupola':o_cupola,'isola':o_isola,'sfera':o_sfera,'pianeta':o_pianeta}
PAL_AST=dict(pelo=0x75708f,bianco=0xd8d2ea,stoffa=0x3e3a86,stoffa2=0x6a5ab0,stoffa3=0xa85a9a,bocca=0xe08ab0,iride=0x7ab8ff,gemma=0xffe9a0,cuoio=0x4a3258,oro=0xdcae52)
