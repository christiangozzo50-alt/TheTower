from abiti import *
# ================= ARMI
def frusta(P,G,v):
    h=mano(G,-1); q=Q(); d=V3(-.10,.16,.14); q.add(t([-d*.9,d*.9],[.020,.016],9),'cuoio2'); q.add(sf(-d*1.0,.028,8,6),'oro'); 
    for k in (-.5,0,.5): q.add(mv(tr((0,0,0),.021,.006,'y',10,5),base(d)@eu(PI/2),d*k),'oro',ol=False)
    a=d*.9; L=[a,a+V3(-.14,.22,.22),a+V3(-.34,.22,.36),a+V3(-.46,-.12,.40),a+V3(-.40,-.62,.40),a+V3(-.16,-.95-.0,.46),a+V3(.16,-1.0,.42),a+V3(.26,-.99,.24),a+V3(.08,-1.0,.16),a+V3(-.04,-1.0,.26),a+V3(.06,-.99,.34)]
    L=[V3(p[0],max(p[1],-h[1]+.02),p[2]) for p in L]; s=['acciaio','acciaio','osso'][v]; q.add(t(L,[.016,.015,.013,.011,.009,.006],7,90,bugna=lambda u,a:1+.22*math.sin(u*330+a)),s); q.add(sf(L[-1],.024,7,5),'gemma' if v==2 else 'oro'); appoggia(P,G,q,None,h,osso=5)
def pala(v):
    q=Q(); q.add(t([(0,-.62,0),(0,.62,0)],[.017],8),'cuoio' if v!=2 else 'acciaio2'); q.add(t([(-.06,-.66,0),(.06,-.66,0)],[.016],8),'cuoio2'); q.add(t([(-.05,-.66,0),(0,-.56,0),(.05,-.66,0)],[.012],6,12),'acciaio2',ol=False)
    q.add(to([(.024,0),(.028,.03),(.020,.12)],10,c=(0,.52,0)),'oro'); q.add(mv(pi([(-.13,.62),(-.15,.72),(-.145,.92),(-.09,1.03),(0,1.08),(.09,1.03),(.145,.92),(.15,.72),(.13,.62)],.022,.006,'xy',bomb=-.05),None,(0,0,.02)),'acciaio2'); q.add(mv(pi([(-.12,.86),(-.135,.93),(-.085,1.02),(0,1.065),(.085,1.02),(.135,.93),(.12,.86),(0,.90)],.027,.004,'xy',bomb=-.05),None,(0,0,.02)),'gemma',ol=False)
    for x,y,r in ((-.04,.74,.045),(.05,.78,.05),(0,.70,.04),(.0,.84,.04)): q.add(rumore(sf((x,y,.045),r,8,6),.012,18,x*9),'scuro'); q.add(rumore(sf((x+.015,y+.012,.065),r*.7,7,5),.01,18,x*5),'gemma',ol=False)
    return q
def rivoltella(v):
    q=Q(); q.add(t([(0,-.06,-.02),(0,.0,.0),(0,.03,.03)],[.019,.022,.020],8,8,flat=.7,su=(1,0,0)),'cuoio' if v!=2 else 'osso'); q.add(sc((0,.045,.06),(.034,.055,.10),.008),'acciaio2'); q.add(to([(.026,0),(.032,.008),(.032,.055),(.024,.065)],10,asse='z',c=(0,.05,.045)),'acciaio'); q.add(to([(.015,0),(.015,.24),(.019,.245),(.019,.265),(.010,.265)],9,asse='z',c=(0,.058,.11)),'acciaio2' if v!=1 else 'oro'); q.add(to([(.010,0),(.010,.20)],7,asse='z',c=(0,.034,.11)),'acciaio',ol=False); q.add(tr((0,.012,.065),.024,.005,'x',12,5),'oro',ol=False); q.add(t([(0,.07,.02),(0,.10,-.005)],[.008,.005],6),'acciaio',ol=False)
    if v==2: q.add(to([(.011,0),(.016,.01),(.004,.03)],8,asse='z',c=(0,.058,.375),tappi=False),'gemma',ol=False)
    return q
def piccone(v):
    q=Q(); q.add(t([(0,-.42,0),(0,.60,0)],[.020,.018],8),'cuoio'); q.add(sc((0,.55,0),(.07,.11,.07),.012),'acciaio2'); q.add(lama([(-.46,.36),(-.25,.53),(0,.575),(.25,.53),(.46,.36)],[.004,.026,.036,.026,.004],[.004,.026,.036,.026,.004],[.012,.045,.06,.045,.012],22),'acciaio')
    q.add(to([(.026,0),(.030,.01),(.026,.02)],10,c=(0,-.40,0)),'oro',ol=False)
    if v==2: q.add(t([(.04,.45,.03),(.07,.30,.04),(.03,.10,.03)],[.010],6,10),'oro',ol=False); q.add(to([(.03,-.06),(.034,0),(.03,.06)],10,c=(.045,.36,.03)),'oro'); q.add(sf((0,.55,.05),.026,8,6),'gemma',ol=False)
    return q
def dinamite(n=3):
    q=Q(); 
    for x,z in [(0,.024),(-.022,-.014),(.022,-.014)][:n]: q.add(t([(x,-.09,z),(x,.09,z)],[.021],9),'stoffa'); q.add(t([(x,.09,z),(x,.10,z)],[.014],7),'lana',ol=False)
    q.add(to([(.048,-.012),(.050,0),(.048,.012)],12,tappi=False),'cuoio2',ol=False); q.add(t([(0,.10,.0),(.01,.15,.01),(.04,.18,.0)],[.005],5,8),'lana'); q.add(sf((.04,.185,0),.020,7,5),'gemma',ol=False); return q
def arpione(v):
    q=Q(); q.add(t([(0,-.75,0),(0,.72,0)],[.020],9),'acciaio2'); q.add(to([(.03,0),(.036,.02),(.03,.16),(.018,.18)],12,c=(0,.62,0)),'oro'); q.add(lama([(0,.76),(0,1.0),(0,1.16)],[.02,.05,.002],[.02,.05,.002],[.03,.04,.004],14),'acciaio')
    for s in (-1,1): q.add(lama([(0,1.0),(s*.06,.90),(s*.12,.78)],[.016,.018,.002],[.016,.018,.002],[.03,.03,.004],10),'acciaio')
    for k in range(-2,3): q.add(mv(tr((0,0,0),.023,.006,'y',10,5),None,(0,k*.09,0)),'cuoio',ol=False)
    q.add(tr((0,-.80,0),.045,.011,'z',14,6),'oro'); return q
def catena(p,q_,n,r=.026,giu=.35,slot='acciaio'):
    q=Q(); p=V3(*p); q_=V3(*q_); L=cr([p,(p+q_)/2-V3(0,giu,0),q_],n)
    for i,c in enumerate(L): d=L[min(i+1,n-1)]-L[max(i-1,0)]; q.add(mv(tr((0,0,0),r,r*.28,'z',9,4,sx=.7,sz=1.15),base(d)@eu(PI/2,0,0)@eu(0,(i%2)*PI/2,0),c),slot,ol=i%2==0)
    return q
def fiala(col='gemma',s=1.,tappo=True):
    q=Q(); q.add(to([(.02,-.07),(.055,-.055),(.062,-.02),(.052,.006)],14),col); q.add(to([(.052,.006),(.045,.02),(.018,.045),(.018,.08),(.024,.085)],14),'iride'); 
    if tappo: q.add(to([(.016,.08),(.018,.105),(.012,.11)],8),'cuoio'); 
    for W,F,*r in [q.p[0]]: pass
    return q
def bobina(v):
    q=Q(); q.add(t([(0,-.45,0),(0,.42,0)],[.022],9),'acciaio2'); q.add(to([(.05,.40),(.06,.42),(.06,.45),(.04,.46),(.036,.80),(.05,.82),(.05,.85),(.02,.86)],14),'oro')
    for k in range(9): q.add(tr((0,.49+k*.036,0),.046,.010,'y',14,5),'stoffa3',ol=False)
    q.add(tr((0,.90,0),.075,.032,'y',20,8),'acciaio'); q.add(sf((0,.97,0),.048,12,8),'gemma',ol=False)
    for k in range(3): a=TAU*k/3; q.add(t([(0,.97,0),(math.sin(a)*.09,1.04,math.cos(a)*.09),(math.sin(a+.5)*.13,1.02,math.cos(a+.5)*.13),(math.sin(a+.2)*.19,1.12,math.cos(a+.2)*.19)],[.010,.008,.007,.002],4),'gemma',ol=False)
    q.add(to([(.026,0),(.03,.02),(.026,.04)],10,c=(0,-.47,0)),'oro'); return q
def lancetta(l,w,v):
    q=Q(); q.add(t([(0,-.10,0),(0,.09,0)],[.016],8),'cuoio2'); q.add(tr((0,.14,0),.045,.011,'z',16,6),'oro'); s='oro' if v!=2 else 'acciaio'; q.add(mv(lama([(0,.18),(0,.18+l*.45),(0,.18+l*.62),(0,.18+l*.72),(0,.18+l)],[w*.5,w*.35,w*1.6,w*.5,.002],[w*.5,w*.35,w*1.6,w*.5,.002],[.016,.018,.022,.016,.003],30),eu(0,PI/2,0)),s); q.add(tr((0,.18+l*.62,0),w*.8,.005,'z',12,4),'acciaio',ol=False); q.add(sf((0,.18+l*.62,.0),w*.5,8,6),'gemma',ol=False); q.add(to([(.02,0),(.024,.012),(.01,.03)],8,c=(0,-.13,0)),'oro'); return q
def carta(s='stoffa'):
    q=Q(); q.add(pi([(-.042,-.062),(.042,-.062),(.042,.062),(-.042,.062)],.006,.002,'xy'),'bianco'); q.add(mv(pi([(0,-.030),(.020,0),(0,.030),(-.020,0)],.009,0,'xy'),None,(0,0,.0)),s,ol=False); return q
def ventaglio(n=5,s='stoffa'):
    q=Q()
    for i in range(n): a=(i-(n-1)/2)*.30; agg(q,carta(s if i%2 else 'scuro'),eu(0,0,-a),(math.sin(a)*.11,math.cos(a)*.11,.006*i))
    return q
def bastone_p(v):
    q=Q(); q.add(t([(0,-.80,0),(0,.06,0)],[.010,.015],8),'scuro'); q.add(sf((0,.085,0),.030,10,7),'oro' if v!=2 else 'gemma'); q.add(to([(.018,.02),(.022,.03),(.018,.05)],9),'oro',ol=False); return q
def pugno_p(v,slot='acciaio'):
    """guanto a pistone: origine al polso, la mano verso -y"""
    q=Q(); q.add(to([(.085,.28),(.115,.25),(.125,.05),(.105,-.02)],16),slot); 
    for y in (.22,.08): q.add(to([(.118,-.014),(.134,-.008),(.134,.008),(.118,.014)],16,c=(0,y,0),tappi=False),'oro',ol=False)
    q.add(to([(.075,-.02),(.075,-.14)],12),'acciaio2'); q.add(sc((0,-.25,.0),(.25,.22,.25),.045),slot)
    for x in (-.085,-.028,.028,.085): q.add(sc((x,-.355,.03),(.048,.09,.17),.018),'acciaio2' if slot!='acciaio2' else 'acciaio'); q.add(to([(.016,0),(.018,.01),(.006,.018)],7,c=(x,-.395,.03)),'oro',ol=False) if 0 else None
    q.add(sc((.14*0-.13,-.26,.08),(.055,.13,.10),.02),'acciaio2')
    for s in (-1,1): q.add(t([(s*.10,.18,-.08),(s*.13,.02,-.11),(s*.11,-.18,-.11)],[.020],7,10),'oro',ol=False)
    q.add(to([(.030,0),(.034,.02),(.026,.10),(.032,.11)],10,c=(0,.16,-.14)),'acciaio2'); q.add(to([(.05,0),(.004,.02)],12,asse='z',c=(0,.15,.11),tappi=False),'gemma',ol=False); return q
# ================= ZAINI E AGGIUNTE
def caldaia_z(s=1.,camini=2,slot='acciaio2'):
    q=Q(); q.add(to([(.08,-.27),(.15,-.24),(.165,-.18),(.165,.18),(.15,.24),(.06,.28)],18),slot)
    for y in (-.17,0,.17): q.add(to([(.166,-.012),(.176,-.006),(.176,.006),(.166,.012)],18,c=(0,y,0),tappi=False),'oro',ol=False)
    for k in range(camini): x=(k-(camini-1)/2)*.18; q.add(t([(x,.16,-.06),(x*1.2,.40,-.08),(x*1.2,.56,-.08)],[.038,.036,.038],10),slot); q.add(to([(.038,0),(.052,.01),(.052,.04),(.040,.05)],12,c=(x*1.2,.54,-.08)),'oro'); q.add(to([(.036,.046),(.004,.05)],10,c=(x*1.2,.54,-.08),tappi=False),'gemma',ol=False)
    oblo(q,(0,-.06,-.165),.07,None,eu(0,PI,0)); return q
def fuso(slot='stoffa'):
    q=Q(); q.add(to([(.11,-.20),(.12,-.19),(.12,-.165),(.05,-.15),(.05,.15),(.12,.165),(.12,.19),(.11,.20)],18),'cuoio'); q.add(to([(.05,-.15),(.095,-.13),(.105,0),(.095,.13),(.05,.15)],18),slot); 
    for k in range(7): q.add(tr((0,-.11+k*.037,0),.100 if 0<k<6 else .094,.008,'y',18,4),slot,ol=False)
    return q
# ================= 1 FILATRICE
def filatrice(v):
    P=Pezzo('e'); G=posa(dx=(-.34,1.26,.30),sx=(.40,.98,.10) if v!=0 else (.24,1.04,.16),testa=(.02,.10,0),**PIEDI)
    if v==0:
        corpo(P,'criomante1',via=('pelo','gemma','osso'),testa='paladino2'); P.p=[p for p in P.p if not(SLOT[p[2]]=='oro' and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==3).all())]
        W=[(math.sin(a)*.122,1.90+.035*math.cos(a),math.cos(a)*.125-.01) for a in np.linspace(0,TAU,24)[:-1]]; H(P,t(W,[.028],8,23,chiuso=True),'stoffa'); H(P,sf((0,1.90,-.02),(.122,.085,.130),16,10),'stoffa')
        for s in (-1,1): H(P,t([(0,1.955,.115),(s*.05,2.02,.12),(s*.085,1.99,.12)],[.022,.030,.006],7,8,flat=.5),'stoffa')
        grembiule(P,'lana',.52,1.36,.40); cintura(P,'cuoio'); su(P,'bacino',fuso('stoffa3'),eu(0,0,PI/2-.3),(.22,.02,.06),.62); arti(P,'cuoio','avamb',.060,.050,.55,.45,orlo='oro')
        pal=dict(stoffa=0xb23a34,stoffa2=0x33506a,cuoio=0x6a4630,stoffa3=0xc9973a,capelli=0x5a2f1c,cuoio2=0x33241c)
    elif v==1:
        corpo(P,'tempesta2',via=('oro','gemma'),testa='criomante0'); P.p=[p for p in P.p if not(SLOT[p[2]]=='oro')]
        cilindro(P,'stoffa','oro',.13,.085,.135,1.905,-.10); H(P,t([(.05,1.97,.08),(.16,2.10,.02),(.24,2.10,-.06)],[.006,.028,.004],6,10,flat=.25),'lana'); H(P,t([(-.14,1.96,.10),(.14,2.0,.06)],[.006],5),'acciaio'); colletto(P,'lana',.075,.075)
        veste(P,'cuoio',1.0,1.36,.016,svaso=0,k=8); [bull(P,[(math.sin(a)*(rag(a,y)+.020),y,math.cos(a)*(rag(a,y)+.020)) for y in np.linspace(1.04,1.33,6)],.009,osso='busto') for a in (-.35,.35)]
        for k,c in enumerate(('stoffa3','iride','stoffa3')): su(P,'petto',fuso(c),eu(0,0,PI/2),(0,-.02-.23*k+.10,-.24),.80)
        for s in (-1,1): P.add(t([(s*.18,1.2,-.16),(s*.19,1.45,-.22),(s*.19,1.75,-.25)],[.016],8),'oro',osso='petto')
        pal=dict(stoffa=0x23424a,stoffa2=0x2a2a34,cuoio=0x7a2f38,stoffa3=0xc9973a,iride=0x2f8a86,capelli=0x9a4a22,lana=0xeee2cc,cuoio2=0x3a2420)
    else:
        corpo(P,'assassino2',via=('gemma',)); 
        for s in (-1,1):
            for a,b,h in ((.55,.55,.10),(1.15,.0,-.25)): p0=V3(s*.06,1.40+h*.3,-.14); p1=p0+V3(s*.42,.45*a if h>0 else .12,-.20); p2=p1+V3(s*.36,-.10 if h>0 else -.55,.30); p3=p2+V3(s*.04,-.55,.22); P.add(t([p0,p1],[.030,.024],8),'acciaio2',osso='petto'); P.add(sf(p1,.040,9,6),'oro',osso='petto'); P.add(t([p1,p2],[.024,.018],8),'acciaio2',osso='petto'); P.add(sf(p2,.030,9,6),'oro',osso='petto'); P.add(t([p2,p3],[.018,.002],7),'acciaio',osso='petto')
        su(P,'petto',fuso('stoffa3'),eu(0,0,PI/2),(0,-.10,-.21),.85)
        for s in (-1,1): H(P,sf((s*.042,1.765,.118),(.020,.014,.012),8,6),'gemma',ol=False); H(P,sf((s*.075,1.80,.10),(.011,.009,.010),7,5),'gemma',ol=False)
        pal=dict(stoffa=0x2a2030,stoffa2=0x3a2c44,stoffa3=0x8a2a3a,pelle=0xcfc4bc,cuoio=0x241c22,cuoio2=0x18141a,gemma=0xff4a4a,acciaio2=0x4c5060)
    frusta(P,G,v); return P,pal,G
# ================= 2 FUOCHISTA
def fuochista(v):
    P=Pezzo('e'); G=posa(dx=(-.20,1.02,.30),sx=(.22,1.28,.34),busto=(0,-.15,0),testa=(.02,.16,0),**PIEDI)
    if v==0:
        corpo(P,'monaco2',via=('oro','gemma','stoffa3'),testa='arciere1',parte='su'); gambe(P,'stoffa2'); P.p=[p for p in P.p if not(SLOT[p[2]]=='stoffa' )]; corpo(P,'arciere1',solo=('stoffa',),via=()) if 0 else None
        coppola(P,'stoffa2',1.872); occhiali(P,su_=True); bretelle(P); cintura(P); guanti(P,'cuoio',.054); stivali(P); sciarpa(P,'stoffa',0); P.add(sc((.17,.86,.13),(.07,.12,.03),.01),'cuoio2',osso='coscia_sx')
        pal=dict(stoffa=0xb03a2a,stoffa2=0x3a4450,cuoio=0x7a5236,capelli=0x2a1c16,pelle=0xc98e6c)
    elif v==1:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa'},testa='monaco0'); grembiule(P,'cuoio',.42,1.46,.25); guanti(P,'cuoio',.062,svaso=.035); stivali(P,'cuoio2'); cintura(P,'cuoio2',off=.045)
        q=Q(); q.add(pi([(-.105,-.15),(-.12,.02),(-.10,.12),(.10,.12),(.12,.02),(.105,-.15),(0,-.19)],.018,.006,'xy',bomb=.05),'acciaio2'); q.add(sc((0,.01,.045),(.135,.055,.03),.008),'oro'); q.add(sc((0,.01,.058),(.11,.034,.02),.004),'gemma',ol=False); agg(P,q,eu(-.05),(0,1.765,.125),1,'testa'); H(P,tr((0,1.83,-.01),.120,.012,'y',24,6,sz=1.08),'cuoio2'); [H(P,sf((s*.124,1.82,.0),.024,9,6),'oro') for s in (-1,1)]
        for s in (-1,1): su(P,4 if s<0 else 6,U(to([(.115,-.05),(.12,.0),(.09,.07),(.02,.10)],16,sx=1,sz=1),'acciaio2'),eu(0,0,0),(s*.0,-.02,0)); su(P,4 if s<0 else 6,U(to([(.112,-.056),(.126,-.05),(.126,-.036),(.114,-.03)],16,tappi=False),'oro',False),None,(0,-.015,0))
        pal=dict(stoffa=0x4a4038,cuoio=0x8a5230,cuoio2=0x3a2418,pelle=0xd9a07a,acciaio2=0x3c4048)
    else:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa2'},testa='monaco0'); su(P,'petto',caldaia_z(1,2),None,(0,-.16,-.27),1.0)
        veste(P,'acciaio2',1.06,1.50,.035,svaso=0,k=10,n=40); veste(P,'oro',1.04,1.075,.045,svaso=0,k=3); veste(P,'oro',1.47,1.50,.040,svaso=0,k=3); oblo(P,(0,1.28,rag(0,1.28)+.045),.095,'petto'); [P.add(sc((x,1.28,rag(0,1.28)+.078),(.012,.15,.012),.004),'acciaio2',osso='petto',ol=False) for x in (-.045,0,.045)]
        H(P,to([(.145,0),(.155,.02),(.135,.12),(.125,.125)],20,c=(0,1.58,-.01),sz=1.05),'acciaio2'); H(P,tr((0,1.705,-.01),.132,.012,'y',22,6,sz=1.05),'oro'); maschera_gas(P,tubo_=False) if 0 else None; occhiali(P); H(P,sf((0,1.70,.085),(.06,.045,.05),12,8),'oro'); coppola(P,'cuoio',1.868)
        for s in (-1,1): b=4 if s<0 else 6; su(P,b,U(to([(.105,-.10),(.12,-.06),(.115,.02),(.07,.08),(.01,.10)],16),'acciaio2'),None,(0,0,0)); P.add(t([(s*.14,1.50,-.22),(s*.26,1.60,-.12),(s*.30,1.46,.02)],[.022],8,12),'oro',osso='petto')
        arti(P,'acciaio2','avamb',.075,.062,.2,.75,orlo='oro'); guanti(P,'cuoio'); arti(P,'acciaio2','gamba',.088,.070,.1,.8,orlo='oro'); stivali(P,'cuoio2',.3)
        pal=dict(stoffa2=0x3a3430,cuoio=0x6a4028,acciaio2=0x454a54,pelle=0xb98260)
    h=mano(G,-1); k=mano(G,1); d=(k-h)/np.linalg.norm(k-h); q=pala(v); B=base(V3(0,-.1,1),d); R=np.c_[np.cross(d,B[:,2]-d*d.dot(B[:,2])),d,B[:,2]-d*d.dot(B[:,2])]; R/=np.linalg.norm(R,axis=0); impugna(P,G,q,-1,R,d*.22); return P,pal,G
# ================= 3 PISTOLERO
def pistolero(v):
    P=Pezzo('e'); G=posa(dx=(-.30,1.36,.46),sx=(.34,1.06,.30),busto=(0,.12,0),testa=(.03,-.04,0),**PIEDI)
    if v==0:
        corpo(P,'tempesta2',via=('oro','gemma'),testa='monaco2'); larga(P,'cuoio','stoffa',1.868,.245); veste(P,'stoffa3',1.16,1.50,.030,svaso=0,k=8,strappi=0,n=48); veste(P,'stoffa',1.14,1.17,.034,svaso=0,k=2); sciarpa(P,'stoffa',0); bandoliera(P); cintura(P)
        pal=dict(stoffa=0xa8322a,stoffa2=0x5a4632,stoffa3=0xc9a064,cuoio=0x5a3822,cuoio2=0x33221a,capelli=0x2a1a14,pelle=0xcf9470)
    elif v==1:
        corpo(P,'arciere1',via=('osso','stoffa3'),testa='tempesta2',parte='su'); gambe(P,'stoffa2'); stivali(P,'cuoio2',.45); nudo_testa(P,('gemma','oro','cuoio','cuoio2','acciaio')); P.p=[p for p in P.p if not(SLOT[p[2]] in('gemma','oro') and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==3).mean()>.9)]
        bombetta(P,'scuro','oro'); baffi(P,'capelli',.10,.05,.018); colletto(P,'bianco',.045,.08); q=Q(); q.add(mv(pi([(math.sin(TAU*k/10)*(.045 if k%2==0 else .020),math.cos(TAU*k/10)*(.045 if k%2==0 else .020)) for k in range(10)],.012,.003,'xy'),None),'oro'); agg(P,q,eu(0,.45),(.095,1.40,rag(.5,1.4)*.9+.02),1,'petto')
        arti(P,'acciaio','braccio',.072,.060,.25,.75,lati=(1,),orlo='oro'); arti(P,'acciaio2','avamb',.062,.046,.0,.95,lati=(1,),orlo='oro'); su(P,7,U(sf((0,0,0),.062,12,8),'oro')); su(P,7,U(sf((0,-.385,.008),(.048,.068,.054),10,7),'acciaio')); su(P,7,U(t([(.055,-.02,.02),(.07,-.16,.02),(.045,-.30,.01)],[.012],6,9),'oro',False)); cintura(P); P.add(t([(.02,1.16,rag(0,1.16)+.03),(.07,1.11,rag(.3,1.1)+.03),(.13,1.17,rag(.7,1.16)+.0)],[.006],5,12),'oro',osso='busto',ol=False)
        pal=dict(stoffa=0xdcd2be,stoffa2=0x3a3a46,cuoio=0x4a2a3a,cuoio2=0x2a1c1c,capelli=0x6a4022,bianco=0xf2ecdc)
    else:
        corpo(P,'tempesta2',via=('gemma',),testa='negromante1'); P.p=[p for p in P.p if not(isinstance(p[4],np.ndarray) and SLOT[p[2]] in('oro','osso') and (p[4].argmax(1)==3).mean()>.5)]; larga(P,'stoffa2','scuro',1.868,.26,.15,.03); H(P,sf((0,1.70,.052),(.094,.075,.085),14,9),'osso'); 
        for s in (-1,1): H(P,sf((s*.045,1.768,.100),(.024,.020,.014),9,6),'scuro',ol=False); H(P,sf((s*.045,1.768,.111),(.011,.010,.008),7,5),'gemma',ol=False)
        for k in range(5): H(P,sc((-.05+.025*k,1.668,.128-.012*abs(k-2)),(.005,.040,.008),.001),'scuro',ol=False)
        veste(P,'stoffa2',.42,1.10,.022,.6,TAU-.6,.40,strappi=.22,seme=4); veste(P,'stoffa',1.22,1.50,.030,svaso=0,k=7,strappi=.10,n=48); colletto(P,'stoffa2',.10,.095,.6,.05); bandoliera(P,'scuro')
        pal=dict(stoffa=0x8a8f98,stoffa2=0x565c68,cuoio=0x3a3a44,cuoio2=0x22242c,stoffa3=0x6a7078,pelle=0xb8c4c4,capelli=0xd8dce0,gemma=0x6affd0,oro=0x8a9098,osso=0xe6e2d2)
    for l,r in ((-1,eu(-.10,0,0)),(1,eu(.12,.0,0))): impugna(P,G,rivoltella(v),l,r,(0,.01,.01),1.25)
    for b,s in ((8,-1),(11,1)): su(P,b,U(sc((s*.095,-.10,.0),(.035,.20,.10),.012),'cuoio2'))
    return P,pal,G
# ================= 4 DINAMITARDA
def minatrice(v):
    P=Pezzo('e'); G=posa(dx=(-.30,1.30,.12),sx=(.36,1.22,.34),testa=(.02,.10,0),**PIEDI)
    if v==0:
        corpo(P,'arciere2',via=('acciaio','acciaio2','gemma','stoffa3','osso','oro','cuoio2')) if 0 else corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3'),cambia={'cuoio':'lana'},testa='paladino2',parte='su'); gambe(P,'stoffa2'); P.p=[p for p in P.p if SLOT[p[2]]!='oro' or not isinstance(p[4],np.ndarray)]
        casco(P,'oro'); veste(P,'stoffa2',.95,1.10,.016,svaso=.05,k=6); veste(P,'stoffa2',1.08,1.40,.018,-.72,.72,0,k=8,n=20); bretelle(P,'stoffa2'); bull(P,[(s*.10,1.39,rag(.6,1.39)*.84+.035) for s in (-1,1)],.015,osso='petto'); cintura(P,'cuoio2'); guanti(P,'cuoio'); stivali(P,'cuoio2',.55); sciarpa(P,'stoffa',0)
        pal=dict(lana=0xd8c8a8,stoffa2=0x3a5578,stoffa=0xc24a2a,capelli=0x8a3a1a,oro=0xd9a13a)
    elif v==1:
        corpo(P,'arciere1',via=('osso','stoffa3'),testa='criomante0',parte='su'); gambe(P,'stoffa2'); stivali(P,'cuoio2',.6); nudo_testa(P,('gemma',)); P.p=[p for p in P.p if not(SLOT[p[2]]=='oro' and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==3).any())]
        occhiali(P,su_=True); sciarpa(P,'stoffa3',1); q=Q(); q.add(sc((0,0,0),(.34,.42,.18),.05),'cuoio'); q.add(sc((0,.12,-.09),(.30,.16,.04),.02),'cuoio2'); q.add(t([(-.20,.27,0),(.20,.27,0)],[.075],12),'stoffa2'); q.add(to([(.07,0),(.075,.10)],10,c=(.22,-.16,0)),'acciaio2'); agg(P,q,None,(0,1.32,-.25),1,'petto'); [striscia(P,'cuoio2',[(s*.75,1.15),(s*.8,1.35),(s*1.1,1.53)],.014) for s in (-1,1)]; agg(P,U(tr((0,0,0),.10,.026,'x',18,7),'lana'),None,(.25,1.0,.0),1,'bacino'); bandoliera(P,'cuoio2',1,'stoffa'); cintura(P)
        pal=dict(stoffa=0xd9c9a4,stoffa2=0x6a5a3a,stoffa3=0xc8602a,cuoio=0x6a4428,cuoio2=0x38261a,capelli=0x241a1a,pelle=0xa8714c)
    else:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa2'},testa='monaco0'); casco(P,'acciaio2'); maschera_gas(P); veste(P,'acciaio2',1.08,1.50,.030,svaso=0,k=10); veste(P,'stoffa',1.20,1.235,.042,svaso=0,k=3); veste(P,'oro',1.07,1.095,.042,svaso=0,k=3); veste(P,'stoffa',1.40,1.43,.040,svaso=0,k=3)
        for s in (-1,1): b=4 if s<0 else 6; [su(P,b,U(to([(.10+.012*k,-.05),(.12+.010*k,-.03),(.10,.05),(.04,.09)],16),'acciaio2' if k%2 else 'stoffa'),None,(0,-.11*k+.02,0),.96) for k in (1,0)]; su(P,8 if s<0 else 11,U(to([(.11,-.30),(.12,-.26),(.12,-.04),(.10,.02)],14),'acciaio2'))
        arti(P,'acciaio2','avamb',.070,.058,.2,.7,orlo='oro'); arti(P,'acciaio2','gamba',.090,.074,.05,.8,orlo='stoffa'); guanti(P,'cuoio2'); stivali(P,'cuoio2',.3); cintura(P,off=.045)
        pal=dict(stoffa=0xe0a02a,stoffa2=0x2e2a28,acciaio2=0x5a5f68,cuoio2=0x28221e,gemma=0xffe08a)
    impugna(P,G,piccone(v),-1,eu(-.55,0,.42),(0,.05,0),1.1); impugna(P,G,dinamite(),1,eu(.1,0,-.15)); 
    for a in (-2.3,2.4): r=rag(a,1.02)+.05; agg(P,dinamite(),None,(math.sin(a)*r,1.0,math.cos(a)*r),.8,'bacino')
    return P,pal,G
# ================= 5 PALOMBARO
def palombaro(v):
    P=Pezzo('e'); G=posa(dx=(-.34,1.18,.28),sx=(.42,1.00,.16),testa=(0,.06,0),**PIEDI)
    tuta=lambda c:corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':c},testa='monaco0')
    if v in(0,2):
        tuta('stoffa'); arti(P,'stoffa','braccio',.085,.078,.0,1.05); arti(P,'stoffa','avamb',.075,.066,0,.85,orlo='cuoio2'); arti(P,'stoffa','coscia',.115,.10,-.05,1.05); arti(P,'stoffa','gamba',.10,.092,0,.85); veste(P,'stoffa',.92,1.40,.040,svaso=.05,k=10)
        P.add(to([(.30,1.39),(.285,1.43),(.21,1.52),(.16,1.56),(.15,1.60)],26,sz=.82),'stoffa3' if v==0 else 'acciaio2',osso='petto'); bull(P,[(math.sin(a)*.285,1.415,math.cos(a)*.285*.82) for a in np.linspace(0,TAU,12,endpoint=False)],.018,osso='petto')
        c='stoffa3' if v==0 else 'acciaio2'; R=.20 if v==0 else .215; H(P,to([(.150,1.585),(.172,1.60),(R,1.70),(R*1.02,1.80),(R*.88,1.93),(R*.5,2.02),(.004,2.04)],26),c); H(P,tr((0,1.605,0),.165,.020,'y',26,7),'oro')
        if v==0:
            oblo(P,(0,1.80,.185),.088,'testa',None,'iride'); [oblo(P,(s*.180,1.82,.02),.055,'testa',eu(0,s*PI/2,0),'iride') for s in (-1,1)]; oblo(P,(0,1.955,.125),.042,'testa',eu(-.75,0,0),'iride',sb=False); [H(P,sc((x,1.80,.225),(.008,.16,.010),.002),'oro',ol=False) for x in (-.035,.035)]; H(P,t([(-.08,1.95,-.14),(-.10,1.8,-.30),(.05,1.5,-.34),(.15,1.2,-.30)],[.024],8,26,bugna=lambda u,a:1+.12*math.sin(u*90)),'cuoio')
            pal=dict(stoffa=0x8a7a56,stoffa3=0xc07a3e,cuoio=0x4a3226,cuoio2=0x3a281e,iride=0x9ad8e0)
        else:
            oblo(P,(0,1.80,.185),.125,'testa',None,'gemma'); [H(P,t([(s*.17,1.92,-.02),(s*.26,2.05,-.04),(s*.24,2.20,.02)],[.030,.022,.003],7,10),'osso') for s in (-1,1)]
            rr=random.Random(3)
            for k in range(16): a=rr.uniform(0,TAU); y=rr.uniform(1.42,1.9); r=(.215 if y>1.6 else .25); P.add(to([(.026,0),(.018,.022),(.008,.024)],7,c=(0,0,0)) if 0 else mv(to([(.028,0),(.019,.024),(.008,.026)],7),base((math.sin(a),.2,math.cos(a)))@eu(PI/2),(math.sin(a)*r,y,math.cos(a)*r*.95)),'osso',osso='testa' if y>1.6 else 'petto') if math.cos(a)<.35 else None
            for s in (-1,1): su(P,4 if s<0 else 6,U(to([(.13,-.14),(.15,-.10),(.14,.02),(.07,.10),(.01,.12)],18),'acciaio2')); su(P,4 if s<0 else 6,U(to([(.135,-.15),(.16,-.14),(.16,-.12),(.145,-.11)],18,tappi=False),'oro',False))
            arti(P,'acciaio2','gamba',.115,.10,.1,.7,orlo='oro'); pal=dict(stoffa=0x2a3a44,acciaio2=0x3c5a5e,osso=0xb8c0a0,gemma=0x6affe0,oro=0x8a9a5a,cuoio2=0x20282a)
        for b in (10,13): su(P,b,U(sc((0,-.01,.05),(.15,.09,.30),.03),'acciaio2')); su(P,b,U(sc((0,0,.17),(.155,.06,.07),.02),'oro',False))
    else:
        corpo(P,'tempesta2',via=('oro','gemma'),testa='mago0'); P.p=[p for p in P.p if not(SLOT[p[2]] in('stoffa','oro','cuoio') and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==3).mean()>.9)]
        visiera(P,'bianco'); veste(P,'stoffa',.48,1.50,.024,.22,TAU-.22,.30,k=16); colletto(P,'stoffa',.10,.09,.5,.035); [bull(P,[(s*.075,y,rag(.4,y)*.92+.035) for y in (1.15,1.25,1.35,1.44)],.014,osso='petto') for s in (-1,1)]; cintura(P,'cuoio2',off=.032)
        for s in (-1,1): q=Q(); q.add(sc((0,.04,0),(.16,.022,.12),.010),'oro'); [q.add(t([(s*.06+(-.05+.025*k)*0,.035,-.05+.025*k),(s*.10,.0,-.05+.025*k),(s*.105,-.06,-.05+.025*k)],[.010],5,6),'oro',ol=False) for k in range(5)]; agg(P,q,None,(s*.205,1.53,-.005),1,'petto'); veste(P,'stoffa',0,0,0) if 0 else None
        q=Q(); [q.add(to([(.06,-.20),(.075,-.17),(.075,.17),(.05,.21)],14,c=(x,0,0)),'stoffa3') for x in (-.085,.085)]; q.add(t([(-.085,.22,0),(0,.28,0),(.085,.22,0)],[.018],7,10),'oro'); agg(P,q,None,(0,1.28,-.24),1,'petto'); guanti(P,'bianco',.050)
        pal=dict(stoffa=0x24365a,stoffa2=0x1e2638,stoffa3=0xc07a3e,bianco=0xf0ece0,capelli=0xd8d4cc,cuoio=0x2a2a3a,cuoio2=0x2a1e1a)
    impugna(P,G,arpione(v),-1,eu(.10,0,.10),(0,0,0),1.05); h=mano(G,-1); k=mano(G,1); c=catena(h+V3(.0,-.80,-.08),k,20); appoggia(P,G,c,osso=7); q=Q(); [q.add(tr((0,-.05*i,0),.085-.006*i,.016,'y',16,6),'acciaio') for i in range(3)]; impugna(P,G,q,1,eu(0,0,.3),(.02,-.04,0)); return P,pal,G
# ================= 6 SPEZIALE
def speziale(v):
    P=Pezzo('e'); G=posa(dx=(-.36,1.42,.26),sx=(.30,1.12,.30),testa=(.02,.08,0),**PIEDI)
    if v==0:
        corpo(P,'criomante1',via=('pelo','gemma','osso'),testa='criomante0'); P.p=[p for p in P.p if not(SLOT[p[2]]=='oro' and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==3).any())]
        larga(P,'osso','stoffa3',1.872,.24,.09,-.03); 
        for k in range(5): a=.2+k*.33; H(P,sf((math.sin(a)*.125,1.905,math.cos(a)*.125),(.024,.022,.022),7,5),['stoffa','bianco','stoffa3'][k%3],ol=False)
        grembiule(P,'lana',.60,1.34,.36); cintura(P,'cuoio'); striscia(P,'cuoio2',[(-1.25,1.54),(-.7,1.40),(0,1.25),(.9,1.05)],.016)
        pal=dict(stoffa=0x3f7a4a,stoffa2=0x6a4a30,stoffa3=0xd98aa0,capelli=0xc98a3a,osso=0xe0c88a,cuoio=0x7a5032,lana=0xf0e8d4,gemma=0x9ae83a,iride=0xbfe6d0)
    elif v==1:
        corpo(P,'negromante0',via=('osso','gemma')) ; P.p=[p for p in P.p if not((p[4].argmax(1)==3).mean()>.5)]; H(P,sf((0,1.775,-.005),(.115,.145,.125),16,11),'scuro'); larga(P,'scuro','cuoio',1.868,.25,.11,.0)
        H(P,t([(0,1.745,.08),(0,1.735,.20),(0,1.70,.32),(0,1.63,.41)],[.070,.052,.030,.006],10,16),'lana'); [oblo(P,(s*.052,1.79,.098),.030,'testa',eu(0,s*.35,0),'gemma',sb=False) for s in (-1,1)]; colletto(P,'cuoio',.09,.095,.4,.03); veste(P,'stoffa',1.26,1.50,.040,svaso=0,k=7,n=48); guanti(P,'cuoio',.052); cintura(P,'cuoio')
        pal=dict(stoffa=0x2a2a32,stoffa2=0x22222a,stoffa3=0x4a3a30,cuoio=0x4a3426,cuoio2=0x2a1e18,scuro=0x18181e,gemma=0xe8382a,iride=0xd8e6d0,lana=0xd8ccb0)
    else:
        corpo(P,'mago1',via=('oro','gemma','stoffa3'),testa='paladino2'); P.p=[p for p in P.p if SLOT[p[2]]!='oro']; P.p=[p for p in P.p if SLOT[p[2]]!='capelli']
        rr=random.Random(5)
        for k in range(15): a=k*TAU/15+.2; 
        for k in range(17):
            a=.75+k*(TAU-1.5)/16; y=1.90; c=V3(math.sin(a)*.10,y,math.cos(a)*.11-.01); d=V3(math.sin(a),0,math.cos(a)); H(P,t([c,c+d*.05+V3(0,.03,0),c+d*.08+V3(0,-.12,0),c+d*(.10+.04*rr.random())+V3(0,-.26-.1*rr.random(),0)],[.030,.028,.020,.004],6,10),'pelo')
        H(P,sf((0,1.885,-.015),(.118,.085,.122),14,9),'pelo'); [H(P,mv(sf((0,0,0),(.05,.014,.026),8,5),eu(.3,a,.5),(math.sin(a)*.10,1.965,math.cos(a)*.09)),'stoffa' if k%2 else 'pelo') for k,a in enumerate(np.linspace(0,TAU,7)[:-1])]; H(P,sf((.07,1.965,.08),.032,8,6),'stoffa3')
        veste(P,'stoffa',1.0,1.42,.014,svaso=0,k=9); veste(P,'stoffa',.50,1.02,.03,.5,TAU-.5,.45,strappi=.16,seme=2)
        q=Q(); q.add(to([(.10,-.26),(.135,-.24),(.135,-.18),(.12,-.17)],16),'oro'); q.add(to([(.12,-.18),(.125,0),(.12,.18),(.06,.24)],16),'iride'); q.add(to([(.10,.18),(.135,.19),(.12,.24),(.03,.30)],16),'oro'); [q.add(mv(sf((0,0,0),(.07,.018,.035),8,5),eu(.4*k,k*1.3,.4),(0,-.10+.06*k,-.08)),'pelo') for k in range(5)]; q.add(sf((0,-.02,-.09),.05,9,6),'stoffa3',ol=False); agg(P,q,None,(0,1.30,-.24),1,'petto')
        for b,s in ((5,-1),(7,1)): su(P,b,U(t([(math.sin(u*14)*.060,-.02-.32*u,math.cos(u*14)*.060) for u in np.linspace(0,1,22)],[.012],6,44),'pelo'))
        pal=dict(pelle=0x9ac088,pelo=0x3f8a3a,stoffa=0x5a2f4a,stoffa3=0xff7ab0,stoffa2=0x3a4a30,iride=0x9adfc0,gemma=0xd0ff5a,cuoio=0x4a3a26,bocca=0x6a2a4a)
    impugna(P,G,fiala(),-1,eu(0,0,.2),(0,.05,.02),1.5); impugna(P,G,fiala('stoffa3' if v!=1 else 'gemma'),1,eu(0,0,-.1),(0,.05,.02),1.3)
    for k,a in enumerate((-.75,-.45,.45,.75,1.05)): r=rag(a,1.0)+.065; agg(P,fiala(['gemma','stoffa3','stoffa'][k%3] if v!=1 else 'gemma'),None,(math.sin(a)*r,.985,math.cos(a)*r),.75,'bacino')
    return P,pal,G
# ================= 7 GALVANISTA
def galvanista(v):
    P=Pezzo('e'); G=posa(dx=(-.36,1.20,.26),sx=(.42,1.36,.30),testa=(.02,.10,0),**PIEDI)
    if v==0:
        corpo(P,'tempesta2',via=('gemma',),testa='mago1'); P.p=[p for p in P.p if SLOT[p[2]]!='oro']; veste(P,'bianco',.42,1.50,.022,.20,TAU-.20,.28,k=16); colletto(P,'bianco',.06,.09,.5,.04); occhiali(P,r=.038); cintura(P,'cuoio2',off=.03); arti(P,'bianco','braccio',.078,.070,-.02,1.05); arti(P,'bianco','avamb',.070,.066,0,.62); guanti(P,'cuoio',.056,svaso=.03)
        rr=random.Random(2); [H(P,t([(math.sin(a)*.08,1.91,math.cos(a)*.08-.02),(math.sin(a)*.15,1.97+.05*rr.random(),math.cos(a)*.15-.02),(math.sin(a+.2)*.20,2.0+.10*rr.random(),math.cos(a+.2)*.18-.03)],[.034,.026,.003],6,8),'capelli') for a in np.linspace(.9,TAU-.9,15)]
        pal=dict(bianco=0xe8e6de,capelli=0xdcdce4,stoffa=0x3a4a6a,stoffa2=0x2e3240,cuoio=0x2a2a34,cuoio2=0x3a2a20,gemma=0x7adfff)
    elif v==1:
        corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa2'},testa='monaco0'); veste(P,'stoffa3',1.06,1.50,.030,svaso=0,k=10); veste(P,'oro',1.05,1.08,.040,svaso=0,k=3); [veste(P,'cuoio2',y,y+.022,.038,svaso=0,k=2) for y in (1.16,1.26,1.36)]; oblo(P,(0,1.40,rag(0,1.40)+.045),.06,'petto')
        H(P,to([(.120,1.60),(.142,1.66),(.146,1.80),(.125,1.92),(.06,1.985),(.004,1.99)],22,sz=1.06),'stoffa3'); H(P,sc((0,1.785,.140),(.17,.060,.04),.015),'oro'); H(P,sc((0,1.785,.152),(.145,.036,.035),.008),'gemma',ol=False); [H(P,tr((0,1.99+.035*k,-.01),.045-.006*k,.012,'y',14,6),'stoffa' if 0 else 'oro') for k in range(4)]; H(P,sf((0,2.14,-.01),.035,10,7),'gemma',ol=False)
        for s in (-1,1):
            q=Q(); q.add(to([(.125,-.10),(.14,-.06),(.12,.04),(.05,.09)],16),'stoffa3'); q.add(t([(0,.06,0),(0,.28,0)],[.018],8),'acciaio2'); [q.add(tr((0,.10+.034*k,0),.040,.010,'y',14,5),'oro',ol=False) for k in range(5)]; q.add(sf((0,.31,0),.042,10,7),'gemma',ol=False); P_=RIP[4 if s<0 else 6]; su(P,4 if s<0 else 6,q,eu(0,0,-s*.3),(0,0,0))
        arti(P,'cuoio2','avamb',.074,.062,.1,.8,orlo='oro'); guanti(P,'cuoio2',.056); arti(P,'stoffa3','gamba',.092,.078,.05,.8,orlo='oro'); stivali(P,'cuoio2',.3); cintura(P,off=.045)
        pal=dict(stoffa3=0x3a6a9a,stoffa2=0x23283a,cuoio2=0x1c1e28,oro=0xd9a544,gemma=0x9aefff)
    else:
        corpo(P,'monaco2',via=('oro','gemma','stoffa3'),testa='mago1',parte='su'); gambe(P,'stoffa2'); P.p=[p for p in P.p if SLOT[p[2]]!='stoffa']; veste(P,'stoffa',1.0,1.50,.020,.35,TAU-.35,0,strappi=.10,seme=6); arti(P,'stoffa','braccio',.085,.080,-.04,.62)
        for s in (-1,1): H(P,t([(s*.10,1.66,-.0),(s*.165,1.66,.0)],[.018],8),'acciaio'); H(P,to([(.028,-.012),(.030,0),(.028,.012)],10,asse='x',c=(s*.168,1.66,0)),'acciaio'); su(P,4 if s<0 else 6,U(to([(.010,0),(.026,.02),(.026,.05),(.008,.06)],8),'oro'),eu(0,0,-s*.4),(s*.03,.09,0)); su(P,4 if s<0 else 6,U(sf((0,.165,0),.022,7,5),'gemma',False),eu(0,0,-s*.4),(s*.03,0,0)) 
        for (x,y,z,a) in ((.045,1.86,.103,.4),(-.05,1.70,.105,-.5)): H(P,mv(sc((0,0,0),(.065,.006,.010),.002),eu(0,0,a),(x,y,z)),'scuro',ol=False); [H(P,mv(sc((k*.016,0,0),(.005,.026,.011),.001),eu(0,0,a),(x,y,z)),'scuro',ol=False) for k in (-1,0,1)]
        arti(P,'acciaio2','avamb',.068,.058,.45,.5,orlo='oro'); stivali(P,'cuoio2'); cintura(P,'cuoio')
        for b,s in ((4,-1),(6,1)): su(P,b,U(t([(0,.02,-.09),(s*.06,-.18,-.10),(0,-.40,-.07)],[.014],6,12),'stoffa3'))
        pal=dict(pelle=0x9ab0a4,capelli=0x1c1c24,stoffa=0x3a2f3a,stoffa2=0x4a4438,stoffa3=0xc0703a,cuoio=0x4a3a2c,cuoio2=0x262020,gemma=0x9affc8,bocca=0x5a4a50)
    impugna(P,G,bobina(v),-1,eu(.08,0,.12),(0,.02,0)); q=Q(); rr=random.Random(7)
    for k in range(4): a=k*1.6; L=[V3(0,0,.05)]; [L.append(L[-1]+V3(math.sin(a+rr.uniform(-.8,.8))*.07,math.cos(a+rr.uniform(-.8,.8))*.07,.04)) for _ in range(4)]; q.add(t(L,[.012,.009,.007,.002],4,len(L)),'gemma',ol=False)
    q.add(sf((0,0,.05),.035,9,6),'gemma',ol=False); impugna(P,G,q,1); return P,pal,G
# ================= 8 OROLOGIAIA
def orologiaia(v):
    P=Pezzo('e'); G=posa(dx=(-.36,1.34,.30),sx=(.36,1.02,.26),testa=(.02,.06,0),**PIEDI)
    qd=lambda r:quadrante(r)
    if v==0:
        corpo(P,'arciere1',via=('osso','stoffa3'),testa='paladino2',parte='su'); gambe(P,'stoffa2'); stivali(P,'cuoio2',.6); P.p=[p for p in P.p if not(SLOT[p[2]]=='oro' and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==3).any())]; coppola(P,'stoffa2',1.872,1.12); oblo(P,(.042,1.768,.108),.030,'testa',eu(0,.2,0),'iride',sb=False); H(P,t([(.07,1.755,.10),(.10,1.66,.08),(.09,1.55,.12)],[.004],4,10),'oro',ol=False); colletto(P,'bianco',.04,.075); cintura(P); agg(P,quadrante(.085),eu(0,.5),(.17,1.0,.16),1,'bacino'); P.add(to([(.0,0)],3)if 0 else sf((0,1.555,.095),(.045,.022,.02),9,6),'stoffa3',osso='petto')
        pal=dict(stoffa=0xe6dcc8,stoffa2=0x5a4a3a,stoffa3=0xb23a3a,cuoio=0x3a5a58,cuoio2=0x4a3020,capelli=0xd9b060,iride=0xbfe6f0)
    elif v==1:
        corpo(P,'criomante0',via=('gemma','pelo')); P.p=[p for p in P.p if not(SLOT[p[2]]=='oro' and (p[4].argmax(1)==3).any())]; P.p=[p for p in P.p if not (p[4][:,14:].sum(1).mean()>.5)]
        H(P,sf((0,1.96,-.06),(.07,.055,.065),12,8),'capelli'); [H(P,t([(0,1.97,-.05),(s*.16,2.04,-.06)],[.006,.003],5),'oro') for s in (-1,1)]; colletto(P,'stoffa2',.13,.085,.55,.05); agg(P,quadrante(.40,True),eu(-.08),(0,1.62,-.30),1,'petto'); veste(P,'stoffa2',1.04,1.34,.014,svaso=0,k=8); cintura(P,'oro'); agg(P,quadrante(.05),None,(0,1.44,rag(0,1.44)+.02),1,'petto')
        pal=dict(stoffa=0x4a2f5a,stoffa2=0x2a2038,cuoio=0x8a6a3a,capelli=0xe8e2e0,lana=0xf4ecd8,stoffa3=0xc9a0d0,bocca=0xa83a4a)
    else:
        corpo(P,'criomante1',via=('pelo','gemma','osso','capelli'),testa='paladino2'); P.p=[p for p in P.p if not(isinstance(p[4],np.ndarray) and SLOT[p[2]]=='oro')]
        for b,s in ((4,-1),(6,1)): su(P,b,U(sf((0,0,0),.078,14,9),'oro')); arti(P,'bianco','braccio',.052,.046,.15,.8,lati=(s,),orlo='oro'); 
        for s in (-1,1): arti(P,'bianco','avamb',.056,.044,.05,.85,lati=(s,),orlo='oro'); su(P,5 if s<0 else 7,U(sf((0,0,0),.054,12,8),'oro'))
        for k in range(7): [H(P,tr((s*(.115+.012*math.sin(k)),1.90-.045*k,.02-.012*k),.026,.016,'y',10,6),'capelli') for s in (-1,1)]
        H(P,sf((0,1.895,-.02),(.122,.080,.125),16,10),'capelli'); H(P,t([(.02,1.99,0),(.10,2.06,.02),(.14,1.99,.03)],[.02,.034,.006],7,8,flat=.4),'stoffa3'); H(P,t([(-.02,1.99,0),(-.10,2.06,.02),(-.14,1.99,.03)],[.02,.034,.006],7,8,flat=.4),'stoffa3')
        for s in (-1,1): H(P,sf((s*.062,1.722,.085),(.018,.010,.010),8,5),'stoffa3',ol=False)
        H(P,t([(.03,1.84,.102),(.045,1.80,.103),(.035,1.77,.108),(.06,1.73,.095)],[.003],4,10),'scuro',ol=False)
        q=Q(); q.add(t([(0,0,0),(0,0,-.16)],[.022],9),'oro'); [q.add(mv(tr((0,0,0),.075,.022,'z',18,7),None,(s*.085,0,-.20)),'oro') for s in (-1,1)]; agg(P,q,None,(0,1.30,-.12),1.25,'petto'); veste(P,'stoffa',.60,1.0,.05,svaso=.75,onda=.10,k=8,n=60,orlo='bianco'); oblo(P,(0,1.30,rag(0,1.3)+.018),.052,'petto',None,'gemma'); sciarpa(P,'stoffa3',0) if 0 else colletto(P,'bianco',.05,.075)
        pal=dict(pelle=0xf0e8e0,stoffa=0x3a5a8a,stoffa2=0x2a3a5a,stoffa3=0xd05a6a,capelli=0xc9853a,bianco=0xf4f0e8,bocca=0xc03a4a,gemma=0xffc85a)
    impugna(P,G,lancetta(.85,.026,v),-1,eu(.55,0,.25)); impugna(P,G,lancetta(.52,.034,v),1,eu(1.15,0,-.35)); return P,pal,G
def quadrante(r,aperto=False):
    q=Q(); q.add(to([(r*.94,-r*.10),(r*1.06,-r*.06),(r*1.06,r*.08),(r*.94,r*.12)],30,asse='z',tappi=False) if aperto else to([(.004,-r*.11),(r*.94,-r*.10),(r*1.06,-r*.06),(r*1.06,r*.10),(r*.94,r*.16),(r*.92,r*.08)],28,asse='z',tappi=False),'oro'); z=r*.10
    if not aperto: q.add(to([(r*.94,z),(.004,z+.002)],28,asse='z',tappi=False),'lana',ol=False)
    else: q.add(tr((0,0,0),r*.66,r*.03,'z',30,5),'oro')
    for k in range(12): a=TAU*k/12; q.add(mv(sc((0,r*.80,z*.9),(r*(.07 if k%3 else .11),r*.20,r*.07),.002),eu(0,0,-a)),'scuro' if not aperto else 'oro',ol=aperto)
    for a,l,w in ((.9,.48,.07),(-.6,.68,.05)): q.add(mv(sc((0,r*l/2,z+r*.05),(r*w,r*l,r*.04),.002),eu(0,0,-a)),'scuro' if not aperto else 'acciaio',ol=aperto)
    q.add(sf((0,0,z+r*.05),r*.08,9,6),'oro',ol=False); return q
# ================= 9 ILLUSIONISTA
def illusionista(v):
    P=Pezzo('e'); G=posa(dx=(-.40,1.40,.30),sx=(.36,.92,.22),testa=(.0,.06,.04),**FERMO)
    if v==0:
        corpo(P,'arciere1',via=('osso','stoffa3','cuoio2'),testa='monaco1',cambia={'stoffa':'bianco'},parte='su'); gambe(P,'scuro'); stivali(P,'cuoio2',.3); cilindro(P,'scuro','stoffa',.24,.104,.17); veste(P,'scuro',.50,1.06,.024,1.5,TAU-1.5,.22,k=10); veste(P,'scuro',1.02,1.50,.022,.42,TAU-.42,0,k=9); arti(P,'scuro','braccio',.074,.064,-.04,1.05); arti(P,'scuro','avamb',.064,.056,0,.80,orlo='bianco'); colletto(P,'bianco',.05,.078); P.add(sf((-.035,1.55,.100),(.036,.024,.016),9,6),'stoffa',osso='petto'); P.add(sf((.035,1.55,.100),(.036,.024,.016),9,6),'stoffa',osso='petto')
        veste(P,'stoffa',.30,1.52,.055,1.35,TAU-1.35,.22,k=16,onda=.05); colletto(P,'stoffa',.14,.115,.8,.05); [su(P,b,U(sf((0,-.385,.008),(.044,.064,.050),10,7),'bianco')) for b in (5,7)]
        pal=dict(stoffa=0x9a2038,stoffa2=0x2a2a34,scuro=0x2a2a36,cuoio=0x9a2038,cuoio2=0x1c1820,bianco=0xf0ece0,capelli=0x1e1a1e)
    elif v==1:
        corpo(P,'monaco2',via=('oro','gemma','stoffa3'),testa='monaco0',parte='su'); gambe(P,'stoffa2'); P.p=[p for p in P.p if SLOT[p[2]]!='stoffa']; veste(P,'stoffa',.98,1.50,.012,0,PI,0,k=10,n=26); veste(P,'stoffa2',.98,1.50,.012,PI,TAU,0,k=10,n=26)
        for k in range(10): a=TAU*k/10; y=.96; r=rag(a,1.0)+.03; P.add(mv(pi([(-.055,.06),(.055,.06),(0,-.12)],.014,.004,'xy'),base((math.sin(a),.25,math.cos(a))),(math.sin(a)*r,y,math.cos(a)*r)),'stoffa' if k%2 else 'stoffa3',osso='bacino')
        for k in range(9): a=TAU*k/9; P.add(mv(pi([(-.05,.03),(.05,.03),(0,-.10)],.012,.004,'xy'),base((math.sin(a),.8,math.cos(a))),(math.sin(a)*.135,1.535,math.cos(a)*.12)),'stoffa3' if k%2 else 'bianco',osso='petto')
        arti(P,'stoffa2','braccio',.072,.064,-.04,1.05,lati=(-1,)); arti(P,'stoffa','braccio',.072,.064,-.04,1.05,lati=(1,)); arti(P,'stoffa','avamb',.064,.056,0,.85,lati=(-1,),orlo='stoffa3'); arti(P,'stoffa2','avamb',.064,.056,0,.85,lati=(1,),orlo='stoffa3'); arti(P,'stoffa','coscia',.108,.092,-.02,1.05,lati=(-1,)); arti(P,'stoffa','gamba',.09,.07,0,.8,lati=(-1,)); stivali(P,'scuro',.3)
        H(P,sf((0,1.80,-.015),(.122,.135,.128),16,11),'stoffa2'); H(P,sf((0,1.765,.030),(.095,.115,.095),16,11),'bianco')
        for s in (-1,1): H(P,sf((s*.040,1.782,.112),(.018,.024,.014),8,6),'scuro',ol=False); H(P,t([(s*.04,1.90,-.02),(s*.16,2.02,-.02),(s*.27,1.93,.0),(s*.29,1.82,.02)],[.085,.070,.040,.012],9,14),'stoffa' if s<0 else 'stoffa2'); H(P,sf((s*.29,1.80,.02),.028,8,6),'oro'); H(P,mv(pi([(0,-.03),(.012,0),(0,.03),(-.012,0)],.008,0,'xy'),None,(s*.040,1.735,.118)),'stoffa',ol=False)
        H(P,t([(-.035,1.715,.112),(0,1.700,.124),(.035,1.715,.112)],[.006],5,8),'stoffa',ol=False); cintura(P,'oro',fib='oro')
        pal=dict(stoffa=0xb5263a,stoffa2=0x2a2a44,stoffa3=0xe0b040,bianco=0xf4f0e6,scuro=0x1a1a24,cuoio=0x2a2030)
    else:
        corpo(P,'astromante2',via=('gemma','oro')); P.p=[p for p in P.p if not((p[4].argmax(1)==3).mean()>.5)]; H(P,sf((0,1.77,0),(.11,.145,.12),16,11),'scuro'); H(P,sf((0,1.765,.038),(.088,.122,.090),16,11),'bianco'); cilindro(P,'scuro','gemma',.30,.098,.185,1.89,-.10); H(P,t([(-.045,1.80,.118),(-.02,1.775,.127)],[.005],4),'scuro',ol=False); colletto(P,'stoffa2',.19,.11,.6,.07); veste(P,'stoffa2',.16,1.50,.050,.50,TAU-.50,.34,k=18,strappi=.12,seme=9)
        for k in range(7): a=TAU*k/7; appoggia(P,G,carta('gemma'),eu(.2,a,.3*math.sin(k*2)),(math.sin(a)*.62,1.15+.22*math.sin(k*1.9),math.cos(a)*.55),1.35)
        pal=dict(stoffa=0x2a1c3a,stoffa2=0x1c1628,stoffa3=0x3a2a5a,scuro=0x121018,gemma=0xb87aff,bianco=0xf2eef6,pelle=0xe8e4ee,cuoio=0x2a2238,oro=0x8a7ab0)
    impugna(P,G,ventaglio(5,'stoffa' if v<2 else 'gemma'),-1,eu(0,.2,.15),(0,.05,.02),1.25); impugna(P,G,bastone_p(v),1,eu(.05,0,-.04),(0,.02,.0),1.04); return P,pal,G
# ================= 10 CORAZZIERA
def corazziera(v):
    P=Pezzo('e'); K=dict(PIEDI); G=posa(dx=(-.44,1.08,.30),sx=(.46,1.30,.36),busto=(.06,0,0),testa=(-.02,.06,0),**K); sl=['oro','acciaio','acciaio2'][v]
    corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3'),cambia={'cuoio':'stoffa2'},testa='paladino2' if v<2 else 'monaco0'); P.p=[p for p in P.p if not(isinstance(p[4],np.ndarray) and SLOT[p[2]]=='oro')]
    su(P,'petto',caldaia_z(1,1 if v==0 else 2,'acciaio2' if v else 'stoffa3'),None,(0,-.18,-.29),1. if v<2 else 1.15); cintura(P,'cuoio2',off=.03)
    for s in (-1,1):
        b=4 if s<0 else 6; q=Q()
        if v==0: q.add(to([(.10,-.02),(.11,0),(.10,.02)],14,asse='x'),'oro'); P.add(t([(s*.10,1.42,-.18),(s*.24,1.60,-.12),(s*.27,1.52,0)],[.022],8,12),'acciaio2',osso='petto'); su(P,b,U(t([(s*.085,0,0),(s*.085,-.34,0)],[.022],8),'acciaio2')); su(P,b+1,U(to([(.055,-.03),(.06,0),(.055,.03)],12,asse='x',c=(s*.085,0,0)),'oro')); su(P,b+1,U(t([(s*.085,0,0),(s*.09,-.24,0)],[.020],8),'acciaio2')); su(P,b,q,None,(s*.085,0,0),.7)
        else:
            for k in (2,1,0): q.add(to([(.135+.015*(2-k),-.07),(.16+.012*(2-k),-.05),(.14,.03),(.06,.10+.02*(2-k)),(.01,.11+.02*(2-k))],20),sl if k%2==0 else 'acciaio2') ; q.p[-1]=(q.p[-1][0]+V3(0,-.075*k+.02,0),*q.p[-1][1:])
            q.add(to([(.17,-.06),(.184,-.05),(.184,-.035),(.17,-.025)],20,tappi=False),'oro',ol=False); su(P,b,q,None,(s*.02,0,0),.95 if v==1 else 1.12)
            if v==2: P.add(t([(s*.26,1.60,-.05),(s*.30,1.82,-.08),(s*.30,1.98,-.08)],[.042,.038,.046],10),'acciaio2',osso='petto'); P.add(to([(.040,0),(.004,.004)],10,c=(s*.30,1.985,-.08),tappi=False),'gemma',osso='petto',ol=False)
        impugna_g(P,G,pugno_p(v,sl if v else 'acciaio'),s,1.05 if v<2 else 1.22)
    if v==0:
        occhiali(P,su_=True); veste(P,'cuoio',1.0,1.46,.014,svaso=0,k=8); sciarpa(P,'stoffa',1); [P.add(t([(s*.12,1.50,.10),(s*.13,1.25,.145),(s*.12,1.03,.14)],[.016],7,10),'oro',osso='petto') for s in (-1,1)]; P.add(sc((0,1.30,.165),(.24,.035,.03),.01),'oro',osso='petto'); mano_metro(P,(.0,1.30,.175),.045,'petto'); arti(P,'acciaio2','coscia',.03,.03,0,1) if 0 else None
        for b,s in ((8,-1),(11,1)): su(P,b,U(t([(s*.105,0,0),(s*.10,-.48,0)],[.020],8),'acciaio2')); su(P,b+1,U(to([(.05,-.025),(.055,0),(.05,.025)],12,asse='x',c=(s*.10,0,0)),'oro')); su(P,b+1,U(t([(s*.10,0,0),(s*.09,-.42,0)],[.018],8),'acciaio2'))
        stivali(P,'cuoio2'); pal=dict(stoffa=0xd0552a,stoffa2=0x4a4a3a,cuoio=0x6a4a30,cuoio2=0x32241c,capelli=0xb0502a,stoffa3=0xb86a3a)
    else:
        veste(P,sl,1.05,1.50,.040,svaso=0,k=10,n=44); veste(P,'oro',1.03,1.06,.050,svaso=0,k=3); oblo(P,(0,1.34,rag(0,1.34)+.050),.075 if v==1 else .105,'petto'); veste(P,sl,.82,1.03,.045,.35,TAU-.35,.55,k=6,orlo='oro')
        arti(P,sl,'coscia',.126,.108,.10,.8,orlo='oro'); arti(P,sl,'gamba',.098,.080,.05,.88,orlo='oro')
        for b in (9,12): su(P,b,U(sf((0,.01,.05),(.075,.08,.06),12,8),'oro' if v==1 else 'acciaio'))
        for b in (10,13): su(P,b,U(sc((0,0,.05),(.15,.11,.29),.035),sl)); su(P,b,U(sc((0,0,.165),(.154,.07,.06),.02),'oro',False))
        if v==1:
            P.p=[p for p in P.p if not(isinstance(p[4],np.ndarray) and SLOT[p[2]]=='capelli' and 0)]; H(P,to([(.125,1.86),(.135,1.88),(.13,1.94),(.085,2.01),(.004,2.03)],22,sz=1.12),'acciaio'); H(P,to([(.130,1.872),(.142,1.880),(.140,1.900),(.130,1.905)],22,sz=1.12,tappi=False),'oro',ol=False); [H(P,mv(pi([(-.02,.09),(.03,.07),(.025,-.09),(-.03,-.12)],.014,.004,'yz'),None,(s*.122,1.78,.0)),'acciaio') for s in (-1,1)]; [H(P,t([(0,2.0,.08-.06*k),(0,2.16+.03*math.sin(k),.04-.09*k),(0,2.12-.04*k,-.05-.11*k)],[.018,.040,.006],7,10,flat=.5,su=(1,0,0)),'stoffa') for k in range(4)]; colletto(P,'acciaio',.07,.10,.5,.02)
            pal=dict(stoffa=0x2a6a8a,stoffa2=0x2a2e3a,capelli=0xe0c080,acciaio=0xc0c6d0)
        else:
            H(P,to([(.16,1.56),(.175,1.60),(.165,1.78),(.13,1.90),(.05,1.96),(.004,1.965)],22,sz=1.05),'acciaio2'); H(P,tr((0,1.60,0),.172,.018,'y',24,7,sz=1.05),'oro'); [H(P,sc((0,1.70+.034*k,.165),(.13-.01*k,.013,.03),.004),'gemma',ol=False) for k in range(4)]; [H(P,mv(sc((0,0,0),(.06,.02,.03),.005),eu(0,s*.35,s*.30),(s*.052,1.862,.135)),'gemma',ol=False) for s in (-1,1)]
            pal=dict(stoffa2=0x1e1c20,acciaio2=0x34363e,acciaio=0x6a6e78,oro=0xa8702a,gemma=0xff6a2a,cuoio2=0x1c1818)
    return P,pal,G
def impugna_g(P,G,q,lato,s): su(P,5 if lato<0 else 7,q,None,(0,-.24,0),s)
EROI=dict(filatrice=filatrice,fuochista=fuochista,pistolero=pistolero,minatrice=minatrice,palombaro=palombaro,speziale=speziale,galvanista=galvanista,orologiaia=orologiaia,illusionista=illusionista,corazziera=corazziera)
def piume_via(P): P.p=[p for p in P.p if not(isinstance(p[4],np.ndarray) and SLOT[p[2]]=='bianco' and (p[4].argmax(1)==2).mean()>.5)]
if __name__=='__main__':
    import traceback
    for n in (sys.argv[1:] or EROI):
        for v in range(3):
            try:
                P,pal,G=EROI[n](v); piume_via(P); print(n,v,salva(f'e_{n}{v}',P,pal,G))
            except Exception as e: print('ERR',n,v,repr(e)); traceback.print_exc(limit=-3)
