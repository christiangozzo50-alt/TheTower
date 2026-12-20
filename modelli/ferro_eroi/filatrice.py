"""LA FILATRICE: tre aspetti (0 La vedova d'acciaio, 1 La capotelaio, 2 La cucitrice volante) e i pezzi che si muovono da soli (zampe meccaniche).
python3 filatrice.py <0|1|2> [--foto]"""
from esporta_eroe import *
from eroi_f import fuso
F_=lambda P,slot,osso=3: [p for p in P.p if not(SLOT[p[2]]==slot and isinstance(p[4],np.ndarray) and (p[4].argmax(1)==osso).mean()>.5)]
def rib(P,slot,a,y0,y1,off,r=.009,osso='petto',n=8):
    q=[(math.sin(a)*(rag(a,y)+off),y,math.cos(a)*(rag(a,y)+off)) for y in np.linspace(y0,y1,n)]; P.add(t(q,[r],6,n*2),slot,osso=osso,ol=False)
def vita(P,k=.22,y0=1.135,s=.15,petto=.07):
    """stringe la vita: solo i punti del busto"""
    for i,(W,Fa,sl,ol,osso,an) in enumerate(P.p):
        W=np.array(W,float); n=len(W)
        if callable(osso): b=osso(W)
        elif isinstance(osso,np.ndarray): b=osso
        else:
            b=np.zeros((n,17))
            for q,w in (osso.items() if isinstance(osso,dict) else [(osso,1.)]): b[:,O(q)]=w
        t=b[:,0]+b[:,1]+b[:,2]; y=W[:,1]; f=1-t*(k*np.exp(-((y-y0)/s)**2)+petto*sm(y,1.15,1.30)*(1-sm(y,1.40,1.50))); W[:,0]*=f; W[:,2]*=f; P.p[i]=(W,Fa,sl,ol,b,an)
def vedova():
    P=Pezzo('e'); corpo(P,'criomante1',via=('pelo','gemma','osso'),testa='criomante0'); P.p=F_(P,'oro'); P.p=[p for p in P.p if SLOT[p[2]] not in('oro',)]
    # volto: labbra rosse, mascherina d'acciaio con quattro lenti
    q=Q(); W,Fa=pi([(-.098,.030),(-.060,.052),(0,.040),(.060,.052),(.098,.030),(.092,-.010),(.050,-.034),(.016,-.016),(0,-.052),(-.016,-.016),(-.050,-.034),(-.092,-.010)],.016,.004,'xy',seg=3); W=W.copy(); W[:,2]-=(W[:,0]**2)*5.4; q.add((W,Fa),'acciaio2')
    for s in (-1,1):
        for x,y,r in ((.040,.006,.024),(.078,.024,.013),(.019,.034,.011)): z=-(x*x)*5.4; q.add(to([(r*1.0,.004),(r*1.25,.008),(r*1.2,.016),(r*.9,.018)],14,asse='z',c=(s*x,y,z),tappi=False),'oro',ol=False); q.add(to([(r*.95,.010),(r*.6,.020),(.001,.023)],12,asse='z',c=(s*x,y,z),tappi=False),'gemma',ol=False)
    agg(P,q,eu(-.04),(0,1.768,.112),1,'testa')
    # cappello: cupola alta, tesa larga con il bordo d'acciaio, nastro rosso, spilli e un rocchetto
    q=Q(); Wc=to([(.104,0),(.17,-.006),(.232,.004),(.238,.012),(.17,.008),(.116,.016),(.112,.07),(.100,.15),(.074,.185),(.004,.192)],34,sz=1.08); W=Wc[0].copy(); rr=np.hypot(W[:,0],W[:,2]); g=np.clip((rr-.12)/.12,0,1); W[:,1]+=g*(.030*np.cos(2*np.arctan2(W[:,0],W[:,2]))-.012); q.add((W,Wc[1]),'stoffa2')
    q.add(to([(.115,.018),(.121,.022),(.119,.060),(.113,.064)],28,sz=1.08,tappi=False),'stoffa3',ol=False); R=.236; q.add(t([(math.sin(a)*R,.008+.030*math.cos(2*a)-.012,math.cos(a)*R*1.08) for a in np.linspace(0,TAU,37)[:-1]],[.0065],5,36,chiuso=True),'acciaio',ol=False)
    agg(q,fuso('stoffa3'),eu(0,0,PI/2-.25),(.112,.060,.04),.26); q.add(t([(-.13,.05,.09),(.02,.09,.135)],[.0045,.003],5),'acciaio',ol=False); q.add(sf((-.135,.048,.088),.012,7,5),'gemma',ol=False); q.add(t([(-.10,.10,.08),(.05,.055,.135)],[.0045,.003],5),'acciaio',ol=False); q.add(sf((-.105,.102,.078),.010,7,5),'oro',ol=False)
    agg(P,q,eu(-.13,0,.05),(0,1.872,-.012),1,'testa')
    # velo dietro la nuca
    A=np.linspace(PI*.58,PI*1.42,15); G_=np.array([[(math.sin(a)*(.150+.05*u),1.885-.36*u-.03*math.cos(a*9)*u,math.cos(a)*(.165+.035*u)-.01) for a in A] for u in np.linspace(0,1,6)]); W,Fa=griglia(G_); n=len(W); P.add((np.vstack([W,W*np.array([.985,1,.985])]),Fa+[tuple(i+n for i in f[::-1]) for f in Fa]),'stoffa2',osso=lambda W:(lambda b,k:(b.__setitem__((slice(None),3),1-k),b.__setitem__((slice(None),2),k),b)[2])(np.zeros((len(W),17)),np.clip((1.74-W[:,1])/.16,0,1)))
    # busto: corsetto d'acciaio con le stecche e la clessidra rossa
    veste(P,'acciaio2',1.035,1.36,.020,svaso=0,k=10,n=44); veste(P,'oro',1.350,1.372,.026,svaso=0,k=3); veste(P,'oro',1.028,1.050,.028,svaso=0,k=3)
    for a in (.52,.95,1.5,2.1,2.7): [rib(P,'acciaio',s*a,1.05,1.35,.024) for s in (-1,1)]
    z=lambda y:rag(0,y)+.030
    for sg in (1,-1): q=Q(); W,Fa=pi([(0,0),(.052,.092),(-.052,.092)] if sg>0 else [(0,0),(-.052,-.092),(.052,-.092)],.020,.004,'xy',seg=2); P.add((W+V3(0,1.215,z(1.215)),Fa),'gemma',osso='busto',ol=False)
    bull(P,[(s*.075,y,z(y)-.016) for s in (-1,1) for y in (1.10,1.16,1.27,1.33)],.009,osso='busto')
    cintura(P,'cuoio2',y=1.005,h=.05); su(P,'bacino',fuso('stoffa3'),eu(0,0,PI/2-.2),(.20,.00,.05),.50); su(P,'bacino',fuso('lana'),eu(0,0,PI/2+.25),(-.20,.00,.05),.42)
    # spalle: mantellina corta a punte con ragnatela, colletto alto
    A=np.linspace(0,TAU,33)[:-1]; G_=[]
    for u in np.linspace(0,1,6): G_.append([(math.sin(a)*(.092+.145*u**.8)*(1+.10*abs(math.sin(a))),1.590-.145*u**1.4-(.045*u*(.5+.5*math.cos(a*8)))-.02*abs(math.sin(a))*u,math.cos(a)*(.088+.085*u**.8)-.012) for a in A])
    W,Fa=griglia(np.array(G_),True); n=len(W); P.add((np.vstack([W,W-V3(0,.010,0)]),Fa+[tuple(i+n for i in f[::-1]) for f in Fa]),'stoffa2',osso='petto')
    for k in range(0,32,4): P.add(t([tuple(np.array(G_[i][k])+V3(0,.007,0)) for i in range(6)],[.0055],5,10),'acciaio',osso='petto',ol=False); P.add(sf(np.array(G_[5][k])+V3(0,-.004,0),.011,6,4),'acciaio',osso='petto',ol=False)
    for i in (2,4): P.add(t([tuple(np.array(G_[i][k])+V3(0,.008 if k%4==0 else -.001,0)) for k in range(0,32,2)],[.0045],5,32,chiuso=True),'acciaio',osso='petto',ol=False)
    colletto(P,'acciaio2',.115,.080,.62,.045,1.568)
    # gonna a strisce, pesi d'acciaio in fondo
    for k in range(9):
        a0=TAU*k/9+.10; a1=TAU*(k+1)/9-.02; L=.40+.10*math.sin(k*2.3)+.06*(k%2); veste(P,['stoffa','stoffa2'][k%2],L,1.02,.030+.006*(k%2),a0,a1,.36,n=7,k=8,onda=0); a=(a0+a1)/2; r=rag(a,1.0)+.036+(1.02-L)*.36; P.add(sf((math.sin(a)*r,L+.01,math.cos(a)*r),(.018,.028,.018),7,5),'acciaio',osso=pelle_vesti,ol=False)
    # braccia: guanti lunghi e polsiere con gli aghi
    arti(P,'cuoio2','avamb',.056,.046,.10,.95); arti(P,'acciaio2','avamb',.064,.054,.35,.45,orlo='oro')
    for b,s in ((5,-1),(7,1)):
        for k in range(3): su(P,b,U(t([(s*.058,-.14-.0*k,(k-1)*.026),(s*.066,-.34,(k-1)*.020)],[.005,.002],5),'acciaio',False))
    arti(P,'acciaio2','gamba',.074,.058,.22,.55,orlo='oro'); [su(P,b,U(sc((0,-.06,-.045),(.030,.075,.030),.006),'acciaio2')) for b in (10,13)]
    vita(P)
    # sella del rocchetto: le zampe si attaccano qui
    su(P,'petto',fuso('stoffa3'),eu(0,0,PI/2),(0,-.10,-.200),.80); su(P,'petto',U(sc((0,-.09,-.125),(.17,.24,.05),.015),'acciaio2'))
    for s in (-1,1): [su(P,'petto',U(sf((s*.085,y,-.15),.034,9,6),'oro')) for y in (-.02,-.19)]
    return P,dict(stoffa=0x3a2648,stoffa2=0x1f1828,stoffa3=0xa02434,pelle=0xd8c6bc,capelli=0x17121c,cuoio=0x2a2028,cuoio2=0x1c161e,acciaio=0xb4bcc8,acciaio2=0x565c6c,oro=0xb08a4a,gemma=0xff3a44,bocca=0xb0203a,lana=0xe6dcc8,iride=0xa83a4a)
def capotelaio():
    import eroi_f; eroi_f.frusta=lambda *a:None; P,pal,_=eroi_f.filatrice(0); return P,pal
def cucitrice():
    import eroi_f; eroi_f.frusta=lambda *a:None; P,pal,_=eroi_f.filatrice(1); return P,pal
# ---------- pezzi a parte: zampe meccaniche (origine nell'articolazione, verso +y), fruste, ragnetto
def zampa1():
    P=Pezzo('z1'); P.add(sf((0,0,0),.042,12,8),'oro'); P.add(t([(0,.02,0),(0,.22,0),(0,.43,0)],[.030,.034,.022],9),'acciaio2'); P.add(t([(.030,.05,0),(.034,.22,.0),(.020,.40,0)],[.009]*3,6),'oro',ol=False); P.add(to([(.036,.20),(.042,.21),(.042,.25),(.036,.26)],12,tappi=False),'stoffa3',ol=False); return P,420
def zampa2():
    P=Pezzo('z2'); P.add(sf((0,0,0),.036,10,7),'oro'); P.add(t([(0,.02,0),(.0,.24,.0),(0,.46,0)],[.026,.022,.016],8),'acciaio2'); P.add(t([(-.022,.04,0),(-.022,.30,0)],[.007]*2,5),'acciaio',ol=False); return P,300
def zampa3():
    P=Pezzo('z3'); P.add(sf((0,0,0),.028,9,6),'oro'); P.add(lama([(0,.01),(0,.18),(0,.40),(0,.60)],[.016,.026,.018,.001],[.016,.014,.010,.001],[.020,.018,.012,.002],20),'acciaio'); return P,240
def manico(k):
    """manico della frusta: impugnatura al centro, la corda esce da +y 0,17. k = modello"""
    P=Pezzo('m%d'%k); L=[.17,.20,.15,.18,.17,.19,.19][k]
    if k==0: P.add(t([(0,-.13,0),(0,0,0),(0,L,0)],[.021,.024,.016],10),'cuoio'); [P.add(tr((0,y,0),.025,.0065,'y',12,5),'oro',ol=False) for y in (-.09,-.03,.03,.09)]; P.add(sf((0,-.155,0),.034,11,8),'oro'); P.add(to([(.020,L-.03),(.028,L-.02),(.026,L+.02),(.012,L+.04)],12),'acciaio')
    if k==1: P.add(t([(0,-.17,0),(0,L,0)],[.026,.020],9,30,bugna=lambda u,a:1+.10*math.sin(u*60+a*2)),'cuoio'); P.add(to([(.02,-.20),(.036,-.19),(.036,-.16),(.024,-.15)],12),'acciaio2'); P.add(to([(.022,L-.04),(.034,L-.03),(.030,L+.03),(.016,L+.05)],12),'acciaio2'); bull(P,giroton(6,.034,L-.01),.007,'oro')
    if k==2: P.add(t([(0,-.14,0),(0,L,0)],[.022,.022],6),'pelo'); P.add(to([(.02,-.17),(.030,-.16),(.024,-.12)],10),'oro'); P.add(to([(.024,L-.03),(.036,L),(.032,L+.03),(.010,L+.045)],12),'oro'); [P.add(sf(p,.013,7,5),'acciaio') for p in giroton(3,.018,L+.04)]
    if k==3: P.add(t([(0,-.15,0),(0,L,0)],[.020,.020],8),'cuoio'); [P.add(tr((0,-.11+i*.045,0),.022,.006,'y',10,4),'cuoio2',ol=False) for i in range(6)]; P.add(tr((0,-.185,0),.030,.010,'z',14,6),'acciaio2'); P.add(sc((0,L-.005,0),(.11,.030,.040),.008),'acciaio2'); P.add(tr((0,L+.035,0),.022,.009,'z',12,6),'acciaio')
    if k==4: P.add(t([(0,-.15,0),(0,.0,.006),(0,L-.02,0)],[.019,.023,.018],9),'stoffa'); [P.add(tr((0,-.12+i*.03,0),.021,.004,'y',10,4),'oro',ol=False) for i in range(8)]; P.add(sf((0,-.17,0),.024,9,6),'gemma'); P.add(lama([(-.09,L-.02),(0,L),(.09,L-.02)],[.004,.016,.004],[.004,.016,.004],[.012,.026,.012],12),'oro'); P.add(to([(.018,L-.02),(.026,L),(.014,L+.04)],10),'acciaio')
    if k==5:   # Colata: manico di ghisa con la grata accesa e due becchi da cui esce il metallo
        P.add(t([(0,-.15,0),(0,.04,0)],[.026,.024],8),'cuoio'); [P.add(tr((0,-.13+i*.036,0),.027,.005,'y',12,4),'oro',ol=False) for i in range(5)]; P.add(to([(.020,-.20),(.044,-.19),(.046,-.165),(.026,-.15)],12),'acciaio2'); P.add(sf((0,-.205,0),.022,9,6),'gemma',ol=False)
        P.add(to([(.026,.04),(.052,.055),(.056,.13),(.040,.17),(.030,.20)],14),'acciaio2'); P.add(to([(.0565,.070),(.0575,.075),(.0575,.112),(.0555,.117)],14,tappi=False),'gemma',ol=False); [P.add(t([(math.sin(a)*.060,.060,math.cos(a)*.060),(math.sin(a)*.060,.125,math.cos(a)*.060)],[.006],5,2),'acciaio') for a in np.linspace(0,TAU,8)[:-1]]; P.add(tr((0,.175,0),.040,.009,'y',16,6),'acciaio'); [P.add(lama([(s*.04,.06),(s*.11,.10),(s*.13,.19)],[.014,.020,.001],[.014,.016,.001],[.018,.016,.002],10),'acciaio') for s in (-1,1)]
    if k==6:   # Arco Voltaico: bobina di rame, anelli d'oro e punte che scintillano
        P.add(t([(0,-.14,0),(0,.03,0)],[.022,.022],8),'cuoio'); P.add(sf((0,-.165,0),.030,12,8),'gemma',ol=False); P.add(tr((0,-.142,0),.028,.007,'y',14,5),'oro'); P.add(t([(0,.03,0),(0,L,0)],[.026,.022],9),'acciaio2'); [P.add(tr((0,.055+i*.017,0),.034,.0085,'y',16,5),'oro') for i in range(6)]; [P.add(to([(.020,y-.008),(.054,y),(.020,y+.008)],16),'acciaio') for y in (.038,.160)]
        [P.add(t([(math.sin(a)*.050,.160,math.cos(a)*.050),(math.sin(a)*.074,.205,math.cos(a)*.074),(math.sin(a)*.046,.265,math.cos(a)*.046)],[.009,.008,.001],6,7),'oro') for a in (0,TAU/3,TAU*2/3)]; P.add(sf((0,L+.015,0),.022,12,8),'gemma',ol=False)
    return P,900
def colata():
    """lingotto scuro spaccato, col metallo acceso dentro"""
    P=Pezzo('colata'); P.add(t([(0,-.08,0),(0,1.08,0)],[.62],7,5),'gemma',ol=False); P.add(pi([(-.95,.16),(-1.15,.5),(-.95,.84),(-.30,.96),(.15,.70),(-.10,.48),(.20,.22),(-.30,.06)],1.5,.16,'xy'),'acciaio2'); P.add(pi([(.98,.12),(.42,.10),(.55,.42),(.30,.60),(.52,.90),(.98,.88),(1.18,.5)],1.4,.16,'xy'),'acciaio'); return P,150
def elettro():
    P=Pezzo('elettro'); P.add(t([(0,-.10,0),(0,1.10,0)],[.48],7,4),'gemma',ol=False); P.add(to([(.5,.14),(1.1,.22),(1.1,.42),(.5,.50)],9),'oro'); P.add(to([(.5,.58),(.88,.64),(.88,.78),(.5,.84)],9),'acciaio'); return P,130
def cavo():
    """un tratto di cavo d'acciaio intrecciato, alto 1 (si accorcia in gioco)"""
    P=Pezzo('cavo'); P.add(t([(0,-.10,0),(0,1.10,0)],[1,1],8,12,bugna=lambda u,a:1+.16*math.sin(u*9+a*3)),'acciaio'); return P,110
def treccia():
    P=Pezzo('treccia'); P.add(t([(0,-.10,0),(0,1.10,0)],[1,1],7,12,bugna=lambda u,a:1+.20*abs(math.sin(u*6.28+a))),'cuoio'); return P,110
def anello():
    P=Pezzo('anello'); P.add(mv(tr((0,0,0),1.25,.42,'z',12,6,sx=.80,sz=1.),None,(0,.5,0)) if 0 else t([(math.cos(a)*1.05,.5+math.sin(a)*.66,0) for a in np.linspace(0,TAU,13)[:-1]],[.42],6,12,chiuso=True),'acciaio2'); return P,130
def lamella():
    P=Pezzo('lamella'); P.add(pi([(-.5,.05),(-1.5,.38),(-.9,1.0),(0,1.18),(.9,1.0),(1.5,.38),(.5,.05)],.75,.10,'xy'),'acciaio'); P.add(sf((0,.16,0),(.5,.10,.55),7,5),'oro',ol=False); return P,110
def punta(k):
    P=Pezzo('p%d'%k)
    if k==0: P.add(to([(.010,-.02),(.022,0),(.024,.03),(.014,.05)],9),'oro'); P.add(lama([(0,.03),(0,.09),(0,.19)],[.012,.026,.001],[.012,.026,.001],[.016,.018,.002],10),'acciaio')
    if k==1: P.add(sf((0,.045,0),.048,11,8),'acciaio2'); bull(P,[(math.sin(a)*c*.050,.045+.050*math.sin(b),math.cos(a)*c*.050) for b,c in ((.5,.88),(-.5,.88)) for a in np.linspace(0,TAU,6)[:-1]],.012,'acciaio')
    if k==2: P.add(sf((0,.025,0),.022,8,6),'acciaio'); P.add(lama([(0,.03),(0,.11)],[.012,.001],[.012,.001],[.012,.001],6),'acciaio')
    if k==3: P.add(lama([(0,.0),(0,.10),(0,.30)],[.012,.048,.001],[.012,.030,.001],[.018,.022,.002],14),'acciaio'); P.add(tr((0,.0,0),.020,.008,'z',10,5),'oro')
    if k==4: P.add(lama([(0,-.01),(.0,.08),(.05,.20),(.12,.26)],[.020,.030,.022,.001],[.020,.030,.022,.001],[.018,.018,.012,.002],16),'acciaio'); P.add(sf((0,.0,0),.018,8,6),'gemma',ol=False)
    if k==5: P.add(to([(.016,-.02),(.040,.0),(.046,.06),(.030,.10)],10),'acciaio2'); P.add(t([(0,.06,0),(0,.15,0),(.015,.24,0),(0,.36,0)],[.034,.036,.020,.001],9,14),'gemma',ol=False); [P.add(lama([(s*.034,.03),(s*.075,.13),(s*.045,.25)],[.012,.020,.001],[.012,.014,.001],[.016,.014,.002],10),'acciaio') for s in (-1,1)]
    if k==6: P.add(sf((0,.03,0),.034,11,8),'oro'); P.add(to([(.02,.05),(.046,.062),(.02,.074)],12),'acciaio'); P.add(pi([(.02,.36),(-.052,.19),(-.010,.20),(-.030,.07),(.052,.235),(.012,.228),(.058,.36)],.020,.005,'xy'),'gemma'); [P.add(t([(math.sin(a)*.030,.05,math.cos(a)*.030),(math.sin(a)*.060,.12,math.cos(a)*.060),(math.sin(a)*.030,.20,math.cos(a)*.030)],[.007,.006,.001],5,6),'oro') for a in (PI/2,-PI/2)]
    return P,330 if k>4 else 260
def rotolo(k):
    """frusta arrotolata: per le icone e la rastrelliera"""
    P=Pezzo('r%d'%k); A=np.linspace(0,TAU*2.6,64); P.add(t([(math.sin(a)*(.20+.012*a/TAU)+.0,.36-math.cos(a)*(.20+.012*a/TAU)+.0,.016*a/TAU-.02) for a in A],[.017,.016,.013],6,120),['acciaio','cuoio','cuoio','acciaio2','acciaio','gemma','oro'][k]); q,_=punta(k); agg(P,q,eu(0,0,-2.3),(math.sin(A[-1])*.232,.36-math.cos(A[-1])*.232,.03),1,None); return P,900
FRUSTE={**{'manico%d'%k:(lambda k=k:manico(k)) for k in range(7)},**{'punta%d'%k:(lambda k=k:punta(k)) for k in range(7)},**{'rotolo%d'%k:(lambda k=k:rotolo(k)) for k in range(7)},'cavo':cavo,'treccia':treccia,'anello':anello,'lamella':lamella,'colata':colata,'elettro':elettro}
ZAMPE=dict(zampa1=zampa1,zampa2=zampa2,zampa3=zampa3)
# ---------- ragnetto a molla (famiglio)
def rag_c():
    P=Pezzo('rag_c'); P.add(to([(.02,-.17),(.13,-.14),(.205,-.05),(.215,.04),(.17,.13),(.08,.185),(.01,.195)],20,c=(0,0,-.03)),'pelo'); P.add(tr((0,.0,-.03),.213,.016,'y',22,6),'capelli',ol=False); bull(P,[(math.sin(a)*.222,.0,math.cos(a)*.222-.03) for a in np.linspace(0,TAU,11)[:-1]],.014,'lana')
    for sg in (1,-1): P.add(mv(pi([(0,0),(.048,.070*sg),(-.048,.070*sg)][::sg],.022,.004,'xy'),eu(-.95),(0,.135,.085)),'stoffa',ol=False)
    P.add(to([(.05,-.17),(.06,-.19),(.035,-.21)],10),'capelli'); P.add(to([(.030,0),(.036,.01),(.030,.05)],10,asse='z',c=(0,.02,-.285)),'lana'); return P,900
def rag_t():
    P=Pezzo('rag_t'); P.add(to([(.02,-.10),(.13,-.075),(.175,.02),(.165,.10),(.10,.175),(.01,.195)],20),'pelo'); P.add(to([(.150,-.055),(.168,-.045),(.168,-.02),(.160,-.01)],20,tappi=False),'capelli',ol=False)
    for s in (-1,1):
        for x,y,z,r in ((.135,.135,.095,.022),(.065,.175,.085,.018)): P.add(sf((s*x,y,z),(r,r,r*.7),8,6),'gemma',ol=False); P.add(tr((s*x,y,z-.006),r*1.15,.006,'z',12,5),'capelli',ol=False)
        P.add(t([(s*.045,-.055,.145),(s*.065,-.12,.185),(s*.035,-.165,.175)],[.022,.017,.003],7,9),'capelli')
    return P,900
def rag_a():
    P=Pezzo('rag_a')
    for k,(a,l) in enumerate(((.95,.30),(.35,.34),(-.30,.34),(-.95,.30))):
        d=V3(math.cos(a),0,math.sin(a)); p1=d*l*.55+V3(0,.17,0); p2=d*l*1.15+V3(0,.05,0); p3=d*l*1.30+V3(0,-.24,0); P.add(t([(0,0,0),p1],[.022,.018],7),'capelli'); P.add(sf(p1,.028,8,6),'pelo'); P.add(t([p1,p2],[.018,.014],6),'capelli'); P.add(sf(p2,.020,7,5),'pelo',ol=False); P.add(t([p2,p3],[.014,.002],6),'lana')
    return P,620
def rag_k():
    """chiavetta: gira attorno a z"""
    P=Pezzo('rag_k'); P.add(t([(0,0,.06),(0,0,-.10)],[.016,.016],8),'lana'); 
    for s in (-1,1): P.add(tr((s*.062,0,-.13),.048,.017,'z',14,6),'stoffa')
    P.add(sf((0,0,-.12),.028,8,6),'lana'); return P,320
def rag_o():
    P=Pezzo('rag_o'); P.add(to([(.095,.165),(.155,.170),(.160,.182),(.098,.188),(.088,.30),(.095,.306),(.01,.31)],20,c=(.02,0,-.02)),'capelli'); P.add(to([(.099,.190),(.104,.194),(.102,.222),(.097,.226)],20,c=(.02,0,-.02),tappi=False),'stoffa',ol=False)
    P.add(t([(0,-.09,.10),(.0,-.11,.17)],[.02,.02],6),'stoffa'); [P.add(mv(sf((0,0,0),(.055,.034,.022),8,6),eu(0,0,s*.35),(s*.055,-.105,.165)),'stoffa') for s in (-1,1)]; return P,620
RAGNO=dict(rag_c=rag_c,rag_t=rag_t,rag_a=rag_a,rag_k=rag_k,rag_o=rag_o)
def capovolto(f):
    def g():
        P,n=f(); P.p=[(q[0]*np.array([1,-1,-1.]),)+tuple(q[1:]) for q in P.p]; return P,n
    return g
for _k in list(FRUSTE):
    if _k[:6] in('manico','rotolo'): FRUSTE[_k]=capovolto(FRUSTE[_k])   # in gioco le armi puntano verso -y
def cuoci(T,f,pal,D='/home/claude/cotti',chiave=None):
    r={}
    for k in T:
        pulisci(); P,tri=T[k](); mx=max(abs(q[0]).max() for q in P.p); sc_=1.; ob=P.oggetto(tri=tri); j,nv,nt=esporta(ob,False,.10 if mx<1 else .5); r[(chiave or f)+'.'+k]=j; print(k,ob['tri'],'->',nt,flush=True)
    json.dump({'c':dict(PAL0,**pal),'r':r},open(f'{D}/c_{f}-3.json','w'))
if __name__=='__main__' and sys.argv[1]=='pezzi':
    cuoci(ZAMPE,'filatrice',dict(acciaio2=0x565c6c,acciaio=0xb4bcc8,oro=0xb08a4a,stoffa3=0xa02434)); cuoci(FRUSTE,'fruste',{}); cuoci(RAGNO,'famiferro',{},chiave='famigli'); sys.exit()
if __name__=='__main__':
    v=int(sys.argv[1]); P,pal=[vedova,capotelaio,cucitrice][v]()
    if '--foto' in sys.argv: salva('p_filatrice%d'%v,P,pal,posa(dx=(-.34,1.16,.22),sx=(.36,1.0,.12),testa=(.02,.10,0),**PIEDI))
    else: salva_eroe(P,'filatrice%d'%v,pal)
