from mostri_f import *
def torso_r(P,c,r,h,s,s2='acciaio2',n=30,sz=.85,fasce=3):
    A(P,to([(r*.55,0),(r*.80,h*.05),(r,h*.35),(r*1.04,h*.65),(r*.82,h*.92),(r*.40,h)],n,c=c,sz=sz),s)
    for k in range(fasce): y=h*(.25+.28*k); q=1.02+.03*(k==1); A(P,to([(r*q*.97,y-.05),(r*q*1.04,y-.04),(r*q*1.04,y+.04),(r*q*.97,y+.05)],n,c=c,sz=sz,tappi=False),s2); bull(P,[(c[0]+math.sin(a)*r*q*1.05,c[1]+y,c[2]+math.cos(a)*r*q*1.05*sz) for a in np.linspace(0,TAU,19)[:-1]],r*.035)
def pistone(P,a,b,r,s='acciaio2',s2='acciaio'):
    a,b=V3(*a),V3(*b); A(P,t([a,a+(b-a)*.55],[r,r],12),s); A(P,t([a+(b-a)*.5,b],[r*.62,r*.62],10),s2); d=(b-a)/np.linalg.norm(b-a); A(P,mv(to([(r*.98,-r*.2),(r*1.2,-r*.1),(r*1.2,r*.1),(r*.98,r*.2)],14,tappi=False),base(d)@eu(PI/2),a+(b-a)*.52),'oro')
def fumaiolo(P,c,r,h,s='acciaio2',inc=0,fuoco=True):
    q=Q(); q.add(to([(r*1.15,0),(r,h*.1),(r*.85,h*.85),(r*1.1,h*.87),(r*1.15,h),(r*.8,h),(r*.75,h*.9)],18,tappi=False),s); q.add(to([(r*1.12,h*.80),(r*1.16,h*.82),(r*1.12,h*.84)],18,tappi=False),'oro'); 
    if fuoco: q.add(to([(r*.78,h*.94),(.004,h*.95)],14,tappi=False),'gemma',ol=False)
    agg(P,q,eu(0,0,inc),c)
def nuvola(P,c,r,seme=0,s='pelo',n=6):
    rr=rnd(seme); A(P,massa([((c[0]+rr.uniform(-.6,.6)*r,c[1]+rr.uniform(-.3,.5)*r,c[2]+rr.uniform(-.4,.4)*r),r*rr.uniform(.45,.75)) for _ in range(n)],r*.11,700,2,r*.04,seme),s)
def corona(P,c,r,h,n=8,s='oro',sz=1):
    A(P,to([(r*.97,0),(r*1.03,.01),(r*1.05,h*.35),(r*.99,h*.36)],28,c=c,sz=sz,tappi=False),s)
    for k in range(n): a=TAU*k/n; d=V3(math.sin(a),0,math.cos(a)*sz); A(P,t([V3(*c)+d*r+V3(0,h*.3,0),V3(*c)+d*r*1.12+V3(0,h,0)],[r*.14,.004],6),s); A(P,sf(tuple(V3(*c)+d*r*1.04+V3(0,h*.17,0)),r*.08,7,5),'gemma',False)
def mano_g(P,c,s,r=.30,slot='acciaio2',chiusa=False,giu=V3(0,-1,0)):
    A(P,sc(c,(r*1.5,r*1.3,r*1.3),r*.3),slot)
    for k in range(4): x=c[0]+(k-1.5)*r*.40; A(P,t([(x,c[1]-r*.5,c[2]+r*.3),(x+(k-1.5)*r*.1,c[1]-r*1.2,c[2]+r*.75),(x,c[1]-r*1.75,c[2]+r*.45)],[r*.20,r*.18,r*.10],8,10),'acciaio')
    A(P,t([(c[0]-s*r*.75,c[1],c[2]+r*.4),(c[0]-s*r*1.0,c[1]-r*.6,c[2]+r*.8),(c[0]-s*r*.6,c[1]-r*1.1,c[2]+r*.9)],[r*.20,r*.17,r*.10],8,10),'acciaio')
# ---------------- 120
def g_crogiolo(v):
    P=N0(); pal=dict(acciaio2=0x42343a,acciaio=0x7a6860,gemma=0xff8a2a,oro=0xc08a3a,stoffa=0x6a3a30,scuro=0x2a2224,pelo=0x5a5058)
    if v==0:
        A(P,to([(.60,1.30),(1.10,1.50),(1.42,2.05),(1.48,2.70),(1.38,3.10),(1.56,3.18),(1.56,3.42),(1.30,3.44)],36),'acciaio2'); A(P,to([(1.36,3.34),(.6,3.50),(.004,3.54)],30,tappi=False),'gemma',False); [A(P,to([(1.45,y-.07),(1.55,y-.05),(1.55,y+.05),(1.45,y+.07)],36,tappi=False),'oro') for y in (2.05,2.86)]; bull(P,[(math.sin(a)*1.56,2.05,math.cos(a)*1.56) for a in np.linspace(0,TAU,21)[:-1]],.06)
        for a,l in ((.25,.9),(.75,.5),(-.45,.7),(-1.1,.5),(2.2,.9),(-2.4,.7),(1.5,.6)): d=V3(math.sin(a),0,math.cos(a)); A(P,t([d*1.28+V3(0,3.40,0),d*1.62+V3(0,3.30,0),d*1.60+V3(0,3.2-l,0)],[.15,.14,.10],8,12),'gemma',False)
        occhi(P,(0,2.48,1.52),.46,.24); A(P,t([(-.62,1.82,1.34),(-.3,1.68,1.44),(0,1.80,1.50),(.3,1.66,1.44),(.62,1.84,1.34)],[.08],8,20),'gemma',False); denti(P,(0,1.96,.0),1.46,8,.26,.07,.95); corona(P,(0,3.42,0),1.34,.75,9)
        for a in (.75,-.75,2.4,-2.4): d=V3(math.sin(a),0,math.cos(a)); pistone(P,d*.95+V3(0,1.55,0),d*1.75+V3(0,1.15,0),.20); pistone(P,d*1.75+V3(0,1.15,0),d*1.80+V3(0,.2,0),.18); A(P,sf(tuple(d*1.75+V3(0,1.15,0)),.26,12,8),'oro'); A(P,to([(.42,0),(.44,.08),(.24,.30)],16,c=tuple(d*1.80)),'acciaio2')
        A(P,t([(1.45,2.5,0),(2.2,2.9,.3),(2.5,2.3,1.0)],[.16,.14,.12],10,16),'acciaio'); A(P,to([(.16,-.40),(.36,-.30),(.44,.0),(.48,.02),(.40,.04)],20,c=(2.5,2.1,1.15)),'acciaio2'); A(P,to([(.40,.0),(.004,.03)],16,c=(2.5,2.1,1.15),tappi=False),'gemma',False)
    elif v==1:
        carbone(P,[((0,2.5,0),(1.15,1.0,.85)),((-1.0,3.0,0),.62),((1.0,3.0,0),.62),((0,1.6,0),(.80,.55,.62)),((-1.55,2.2,.2),(.36,.65,.38)),((1.55,2.2,.2),(.36,.65,.38)),((-.5,.9,0),(.36,.62,.40)),((.5,.9,0),(.36,.62,.40)),((-.55,.22,.2),(.45,.24,.60)),((.55,.22,.2),(.45,.24,.60))],2)
        for L in ([(-.3,3.2,.72),(.1,2.8,.92),(-.15,2.4,.95),(.2,1.9,.80)],[(.6,3.1,.62),(.8,2.6,.70),(.5,2.2,.80)],[(-.9,3.2,.5),(-1.1,2.8,.55),(-.8,2.5,.72)],[(1.6,2.6,.5),(1.7,2.2,.55),(1.5,1.8,.5)],[(-1.6,2.6,.5),(-1.5,2.1,.58)],[(-.5,1.3,.40),(-.6,.8,.42)]): A(P,t(L,[.07,.09,.05],7,14),'gemma',False)
        carbone(P,[((0,3.75,.12),(.46,.46,.44))],7); occhi(P,(0,3.82,.50),.18,.10,'gemma','scuro'); A(P,t([(-.22,3.54,.50),(0,3.46,.58),(.22,3.54,.50)],[.05,.08,.05],7,10),'gemma',False); corona(P,(0,4.05,.10),.42,.45,7)
        for s in (-1,1): carbone(P,[((s*1.85,1.35,.55),(.46,.44,.46))],9); A(P,to([(.34,-.1),(.66,0),(.72,.25),(.62,.45),(.2,.60)],18,c=(s*1.12,3.1,0)),'acciaio2'); A(P,to([(.64,-.05),(.74,0),(.74,.08),(.68,.12)],18,c=(s*1.12,3.1,0),tappi=False),'oro'); [A(P,to([(.16,0),(.14,.4)],10,c=(s*(1.0+.28*k),3.55-.08*k,-.1)),'acciaio') for k in (0,1)]
        A(P,t([(1.95,.35,1.0),(1.9,2.6,.9)],[.08],9),'acciaio'); A(P,sc((1.9,2.8,.9),(1.1,.55,.60),.08),'acciaio2'); A(P,sc((2.46,2.8,.9),(.06,.42,.46),.02),'gemma',False)
    else:
        prof=[(1.10,.75),(1.25,1.0),(1.20,1.9),(.95,3.1),(.70,4.0),(.74,4.15),(.56,4.16)]; A(P,to(prof,34),'stoffa'); [A(P,to([(r-.03,y-.07),(r+.07,y-.05),(r+.07,y+.05),(r-.03,y+.07)],34,tappi=False),'acciaio2') for r,y in ((1.24,1.05),(1.15,2.15),(.95,3.10),(.76,3.80))]; bull(P,[(math.sin(a)*1.24,2.15,math.cos(a)*1.24) for a in np.linspace(0,TAU,19)[:-1]],.055)
        A(P,sf((0,1.45,.95),(.66,.46,.42),20,12),'scuro'); A(P,sf((0,1.40,1.06),(.56,.36,.36),18,11),'gemma',False); denti(P,(0,1.86,.55),.84,7,.42,.10,1.3,1,'acciaio'); denti(P,(0,1.06,.55),.84,6,.36,.10,1.2,-1,'acciaio'); occhi(P,(0,2.66,1.02),.36,.20); [A(P,mv(sc((0,0,0),(.55,.11,.16),.03),eu(0,0,s*.35),(s*.38,2.95,1.06)),'acciaio2') for s in (-1,1)]; A(P,to([(.60,4.10),(.004,4.22)],18,tappi=False),'gemma',False); nuvola(P,(.1,4.75,-.1),.55,3); 
        for s in (-1,1): A(P,t([(s*.75,3.5,-.5),(s*1.35,3.2,-.4),(s*1.45,2.2,-.2)],[.15],10,18),'oro'); pistone(P,(s*1.15,2.3,.1),(s*2.0,1.9,.5),.22); pistone(P,(s*2.0,1.9,.5),(s*1.9,1.1,1.3),.20); A(P,sf((s*2.0,1.9,.5),.30,12,8),'oro'); mano_g(P,(s*1.9,.95,1.4),s,.30); pistone(P,(s*.6,.85,0),(s*.75,.25,.1),.28); A(P,sc((s*.8,.14,.25),(.75,.28,1.1),.08),'acciaio2')
        pal.update(stoffa=0x7a4438)
    return P,pal,None
# ---------------- 130
def loco_muso(P,c,r,l,s='acciaio2',b='oro',R=None):
    q=Q(); q.add(to([(r*.9,-l),(r,-l*.97),(r,-.06),(r*.94,.02)],30,asse='z'),s); [q.add(to([(r*.99,z-.04),(r*1.05,z-.03),(r*1.05,z+.03),(r*.99,z+.04)],30,asse='z',tappi=False),b,ol=False) for z in np.linspace(-l*.88,-.18,4)]; q.add(to([(r*.92,0),(r*.96,.05),(r*.90,.10),(.004,.14)],30,asse='z'),s); bull(q,[(math.sin(a)*r*.85,math.cos(a)*r*.85,.10) for a in np.linspace(0,TAU,17)[:-1]],r*.045); agg(P,q,R,c)
def g_loco(v):
    P=N0(); pal=dict(acciaio2=0x2c3038,stoffa=0x8a2228,gemma=0xffc85a,oro=0xd9a13a,acciaio=0x8a929e)
    if v==0:
        torso_r(P,(0,1.5,-.2),1.05,1.7,'acciaio2'); loco_muso(P,(0,2.75,.75),.82,1.9); A(P,to([(.28,0),(.36,.05),(.36,.30),(.28,.36),(.26,.2)],20,asse='z',c=(0,3.12,.80),tappi=False),'oro'); A(P,to([(.28,.22),(.004,.32)],18,asse='z',c=(0,3.12,.80),tappi=False),'gemma',False)
        [A(P,mv(sc((0,0,0),(.36,.10,.08),.03),eu(0,0,s*.4),(s*.36,2.88,.90)),'gemma',False) for s in (-1,1)]; A(P,sf((0,2.36,.84),(.52,.20,.10),16,9),'gemma',False); denti(P,(0,2.56,.40),.56,8,.22,.06,1.8,1,'acciaio'); denti(P,(0,2.16,.40),.56,7,.18,.06,1.6,-1,'acciaio'); fumaiolo(P,(0,3.45,.30),.24,1.0); fumaiolo(P,(-.55,3.3,-.6),.15,.8,inc=.15); fumaiolo(P,(.55,3.3,-.6),.15,.8,inc=-.15)
        for x in np.linspace(-.75,.75,9): A(P,t([(x*.8,1.95,.75),(x*1.2,1.35,1.35-abs(x)*.5)],[.05],7),'stoffa')
        for s in (-1,1):
            ruota(P,(s*1.28,2.75,-.2),.62,'stoffa',raggi=8,sp=.22); pistone(P,(s*1.45,2.75,-.2),(s*2.05,2.0,.2),.20); pistone(P,(s*2.05,2.0,.2),(s*1.95,1.2,1.2),.18); A(P,sf((s*2.05,2.0,.2),.28,12,8),'oro'); mano_g(P,(s*1.95,1.05,1.3),s,.32); [ruota(P,(s*.70,.48,z),.46,'stoffa',raggi=8,sp=.18) for z in (-.75,.55)]; A(P,t([(s*.86,.44,-.8),(s*.86,.44,.6)],[.05],8),'acciaio')
        A(P,sc((0,.95,-.1),(1.2,.55,1.9),.08),'acciaio2'); A(P,sc((0,1.35,-.15),(.9,.5,1.2),.08),'acciaio')
    elif v==1:
        for k in range(3): z=-1.0-1.15*k; y=[.95,.9,.85][k]; A(P,sc((.45*math.sin(k*1.3),y+.15,z),(1.0-.1*k,.95-.1*k,1.0),.08),'stoffa' if k%2==0 else 'acciaio2'); A(P,sc((.45*math.sin(k*1.3),y+.68-.05*k,z),(1.12-.1*k,.10,1.1),.03),'acciaio'); [ruota(P,(.45*math.sin(k*1.3)+s*(.52-.05*k),.34,z),.32,'acciaio',sp=.14) for s in (-1,1)]
        loco_muso(P,(0,1.25,.35),.70,1.3,'acciaio2'); A(P,t([(0,1.5,.1),(0,2.4,.2),(0,3.2,.15)],[.45,.40,.30],14,16,bugna=lambda u,a:1+.08*math.sin(u*60)),'acciaio2'); [A(P,t([(0,1.9+.28*k,.02),(s*.42,1.95+.28*k,.18),(s*.30,1.86+.28*k,.52),(s*.06,1.84+.28*k,.60)],[.07,.06,.05,.04],7,14),'osso') for k in range(4) for s in (-1,1)]
        A(P,massa([((0,3.55,.35),(.42,.42,.46)),((0,3.25,.62),(.26,.24,.26))],.05,1600,3),'osso'); [A(P,sf((s*.17,3.55,.72),(.13,.12,.08),10,7),'scuro',False) for s in (-1,1)]; [A(P,sf((s*.17,3.55,.78),.055,8,6),'gemma',False) for s in (-1,1)]; A(P,sf((0,3.36,.84),(.05,.08,.04),7,5),'scuro',False); denti(P,(0,3.24,.62),.22,8,.16,.04,2.4); q=Q(); visiera(q,'stoffa'); P.p+=[((W-V3(0,1.87,0))*3.6+V3(0,3.68,.28),F,sl,ol,None,an) for W,F,sl,ol,_,an in q.p]; fumaiolo(P,(0,1.9,-.35),.18,1.0)
        for s in (-1,1): arto(P,[(s*.45,2.9,.15),(s*1.35,3.0,.2),(s*1.45,2.1,.95)],[.15,.13,.10],'osso','acciaio2'); mano_g(P,(s*1.45,1.95,1.05),s,.20,'osso'); [ruota(P,(s*.62,.40,z),.38,'stoffa',sp=.16) for z in (.1,-.45)]
        l=Q(); l.add(t([(0,-.3,0),(0,1.5,0)],[.05],8),'acciaio2'); l.add(to([(.16,1.5),(.22,1.55),(.22,2.0),(.12,2.15)],14),'gemma',ol=False); l.add(to([(.24,1.46),(.26,1.5),(.24,1.54)],14),'oro'); l.add(to([(.26,2.0),(.14,2.2),(.05,2.3)],14),'oro'); agg(P,l,eu(.2),(1.45,1.5,1.2))
        for x in np.linspace(-.6,.6,8): A(P,t([(x*.7,.75,.40),(x*1.25,.1,1.05-abs(x)*.5)],[.04],6),'stoffa')
        pal.update(gemma=0x8affd8,stoffa=0x2a4a52,oro=0xa8904a)
    else:
        G=posa(dx=(-.46,1.34,.30),sx=(.44,1.10,.30),testa=(.06,.08,0),**PIEDI); corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'stoffa'},testa='monaco0'); P.p=[p for p in P.p if not((p[4].argmax(1)==3).mean()>.5)]; veste(P,'stoffa',.40,1.50,.06,.18,TAU-.18,.35,k=16,orlo='oro'); colletto(P,'stoffa',.14,.12,.5,.05); [bull(P,[(s*.085,y,rag(.4,y)*.92+.075) for y in (1.1,1.2,1.3,1.4)],.02,osso='petto') for s in (-1,1)]; H(P,to([(.13,-.10),(.16,-.08),(.17,.12),(.15,.14),(.14,.05)],26,asse='z',c=(0,1.83,.02),tappi=False),'oro'); H(P,to([(.16,-.09),(.004,-.10)],20,asse='z',c=(0,1.83,.02),tappi=False),'acciaio2'); q=quadrante(.15); agg(P,q,None,(0,1.83,.10),1,'testa'); [H(P,sf((s*.055,1.86,.135),(.028,.022,.012),8,6),'gemma',ol=False) for s in (-1,1)]
        q=Q(); visiera(q,'stoffa'); P.p+=[((W-V3(0,1.87,0))*1.38+V3(0,1.965,0),*k) for W,*k in q.p]
        for s in (-1,1): su(P,4 if s<0 else 6,U(to([(.14,-.06),(.18,-.04),(.16,.05),(.05,.12)],18),'oro'),None,(s*.02,.02,0)); [P.add(t([(s*(.20+.03*k),1.52,-.10+.05*k),(s*(.27+.03*k),1.42,-.10+.05*k)],[.010],5),'oro',osso='petto',ol=False) for k in range(5)]
        ba=Q(); ba.add(t([(0,-.12,0),(0,.75,0)],[.022],8),'cuoio'); ba.add(to([(.14,-.02),(.15,0),(.14,.02)],22,asse='z',c=(0,.88,0)),'stoffa3'); ba.add(to([(.10,.022),(.004,.024)],18,asse='z',c=(0,.88,0),tappi=False),'bianco',ol=False); impugna(P,G,ba,-1,eu(.15,0,.2)); l=Q(); l.add(tr((0,0,0),.06,.012,'z',14,5),'oro'); l.add(to([(.08,-.10),(.10,-.12),(.10,-.36),(.08,-.38)][::-1],14),'acciaio2'); l.add(sf((0,-.24,.07),(.07,.08,.05),10,7),'gemma',ol=False); impugna(P,G,l,1)
        su(P,'petto',caldaia_z(1,2),None,(0,-.16,-.32),1.25); guanti(P,'bianco',.06); stivali(P,'scuro',.6); pal=dict(stoffa=0x1e2a4a,stoffa3=0xc03a2a,bianco=0xf0ece0,gemma=0xffc85a,cuoio2=0x1a1a22,acciaio2=0x2c3038); P.p=[(W*1.0,*k) for W,*k in P.p]; return P,pal,G,2.15
    return P,pal,None
# ---------------- 140
def trivella(P,c,R,l,r,slot='acciaio',giri=26):
    q=Q(); q.add(t([(0,0,l*k/24) for k in range(25)],[r*(1-k/24)**.85+.006 for k in range(25)],18,80,bugna=lambda u,a:1+.16*math.cos(a-u*giri)),slot); q.add(to([(r*1.02,-r*.35),(r*1.2,-r*.22),(r*1.2,r*.1),(r*1.0,r*.2)],22,asse='z'),'oro'); bull(q,[(math.sin(a)*r*1.2,math.cos(a)*r*1.2,-r*.06) for a in np.linspace(0,TAU,13)[:-1]],r*.07); agg(P,q,R,c)
def cingolo(P,x,y,z,l,h,w,s='acciaio2'):
    pts=[]
    for k in range(26): a=TAU*k/26; pts.append((x,y+h*math.sin(a),z+(l if math.cos(a)>0 else -l)+h*math.cos(a)))
    A(P,t(pts,[w*.42],8,26,chiuso=True,flat=1.6,su=(1,0,0),bugna=lambda u,a:1+.10*math.sin(u*TAU*26)),s); [A(P,to([(h*.72,-w*.4),(h*.72,w*.4)],16,asse='x',c=(x,y,q)),'acciaio') for q in np.linspace(z-l,z+l,4)]
def g_talpa(v):
    P=N0(); pal=dict(stoffa=0xc8922a,acciaio2=0x343840,pelo=0x3e3034,pelle=0xd8988a,gemma=0xffc45a,osso=0xe0d4b4)
    if v==0:
        A(P,sc((0,1.55,-.5),(2.0,1.4,2.5),.28),'stoffa'); A(P,sc((0,2.45,-.8),(1.4,.6,1.4),.14),'acciaio2'); trivella(P,(0,1.6,.95),None,2.0,.95); occhi(P,(0,2.55,-.05),.42,.20); [A(P,sc((x,1.55+y,.78),(.10,1.3,.04),.01),'scuro',False) for x,y in ((-.85,0),(.85,0))]; [fumaiolo(P,(s*.45,2.7,-1.1),.17,.9,inc=-s*.12) for s in (-1,1)]; A(P,tr((0,2.2,-.5),.62,.05,'y',26,6),'oro')
        for s in (-1,1): cingolo(P,s*1.22,.62,-.5,.95,.52,.42); pistone(P,(s*1.0,2.1,.2),(s*1.95,2.5,.6),.17); pistone(P,(s*1.95,2.5,.6),(s*1.85,1.7,1.5),.15); A(P,sf((s*1.95,2.5,.6),.24,12,8),'oro'); trivella(P,(s*1.85,1.62,1.6),eu(.35,-s*.15,0),.9,.26)
    elif v==1:
        A(P,massa([((0,1.35,-.4),(1.15,1.2,1.1)),((0,2.3,.0),(.85,.8,.75)),((0,2.75,.45),(.55,.5,.55)),((0,2.55,.95),(.30,.26,.35))],.08,4200,3),'pelo'); A(P,massa([((0,1.45,.45),(.75,.9,.45))],.07,700,2),'lana'); trivella(P,(0,2.55,1.15),eu(.1),.95,.30); occhi(P,(0,2.98,.90),.26,.13); corona(P,(0,3.08,.30),.46,.60,7,sz=1)
        for s in (-1,1):
            A(P,t([(s*.85,2.2,.1),(s*1.5,1.9,.5),(s*1.4,1.5,1.2)],[.36,.32,.26],12,16),'pelo'); A(P,to([(.28,-.10),(.36,0),(.30,.12)],16,asse='z',c=(s*1.4,1.48,1.15)),'oro'); [A(P,t([(s*1.4+(k-1.5)*.17,1.48,1.25),(s*1.4+(k-1.5)*.22,1.42,1.75),(s*1.4+(k-1.5)*.20,1.0,2.05)],[.10,.09,.006],8,12),'acciaio') for k in range(4)]; A(P,sf((s*.75,.30,.3),(.36,.28,.62),14,9),'pelle'); [A(P,t([(s*.75+(k-1)*.2,.28,.8),(s*.75+(k-1)*.22,.08,1.12)],[.08,.006],6),'osso') for k in range(3)]
        for k in range(9): rr=rnd(k); a=PI+(k-4)*.32; d=V3(math.sin(a),.55,math.cos(a)); d/=np.linalg.norm(d); p=V3(0,1.9,-.3)+d*V3(1.0,1.1,1.0); A(P,mv(to([(.14,-.1),(.16,.5+.3*rr.random()),(.004,.9+.3*rr.random())],6),base(d)@eu(PI/2),p),'gemma',True)
        A(P,tr((0,2.0,.15),.82,.07,'y',26,7,sz=.95),'oro'); oblo(P,(0,2.0,.98),.14); pal.update(gemma=0x9a7aff,lana=0x6a5654)
    else:
        L=[(0,.3,-2.2),(1.0,.5,-1.6),(.9,1.1,-.6),(-.5,1.4,-.5),(-.8,2.2,-.3),(0,3.1,.1),(.1,3.5,.8)]; A(P,t(L,[.10,.45,.60,.66,.68,.64,.56],20,110,bugna=lambda u,a:1+.10*math.sin(u*150)),'pelle'); pts=cr(L,40)
        for k in range(8,38,4): d=pts[min(k+1,39)]-pts[k-1]; d/=np.linalg.norm(d); B=base(d); r=np.interp(k/39,np.linspace(0,1,7),[.10,.45,.60,.66,.68,.64,.56]); A(P,mv(to([(r*.98,-.08),(r*1.10,-.05),(r*1.10,.05),(r*.98,.08)],22,asse='z',tappi=False),B,pts[k]),'acciaio2'); [A(P,mv(t([(0,r*1.05,0),(0,r*1.45,-.12)],[.09,.006],6),B@eu(0,0,q),pts[k]),'osso') for q in (-.7,0,.7)]
        d=pts[39]-pts[38]; d/=np.linalg.norm(d); B=base(d); c=pts[39]; A(P,sf(tuple(c),(.55,.55,.40),18,11),'stoffa2'); [A(P,mv(t([(math.cos(a)*.40,math.sin(a)*.40,.0),(math.cos(a)*.82,math.sin(a)*.82,.42),(math.cos(a)*.34,math.sin(a)*.34,1.25)],[.20,.17,.01],9,16),B,c),'acciaio2') for a in np.linspace(0,TAU,6)[:-1]]; trivella(P,tuple(c+d*.15),B,1.1,.32); [A(P,sf(tuple(c+B@V3(s*(.30+.12*k),.52-.12*k,.05-.15*k)),.10-.02*k,9,6),'gemma',False) for s in (-1,1) for k in range(3)]
        rr=rnd(3); [carbone(P,[((math.cos(a)*rr.uniform(.9,1.6),.18,-.8+math.sin(a)*rr.uniform(.9,1.5)),(rr.uniform(.2,.45),.28,.35))],k) for k,a in enumerate(np.linspace(0,TAU,13)[:-1])]; pal.update(pelle=0x7a4a56,stoffa2=0x3a1a24,gemma=0xffe06a,scuro=0x4a4440)
    return P,pal,None
# ---------------- 150
def torretta(P,c,s=1.,n=2,R=None):
    q=Q(); q.add(to([(.62,0),(.66,.05),(.60,.38),(.40,.50),(.10,.52)],24),'acciaio2'); q.add(to([(.64,.04),(.69,.06),(.69,.12),(.64,.14)],24,tappi=False),'oro'); 
    for k in range(n): canna(q,((k-(n-1)/2)*.36,.26,.46),eu(-.08),1.15,.14,fuoco=True)
    agg(P,q,R,c,s)
def g_corazzata(v):
    P=N0(); pal=dict(stoffa=0x2a4a6a,acciaio2=0x3c4854,acciaio=0x8a96a2,gemma=0xffa84a,stoffa3=0x9a2e2a,bianco=0xf0ece0)
    if v==0:
        prua=np.array([[(x*math.sin(u),y,z) for u in (0,1)] for x,y,z in ((0,0,0),)]) if 0 else None
        G_=np.array([[((1 if j<9 else -1)*w*abs(math.cos(PI*(j%9)/8))**.6*(1) if 0 else math.cos(TAU*j/18)*w,y,(math.sin(TAU*j/18)*d+(max(0,math.sin(TAU*j/18))**3)*p)) for j in range(18)] for w,y,d,p in ((.55,1.35,.45,.10),(.85,1.7,.60,.35),(1.05,2.3,.72,.60),(1.18,2.9,.78,.80),(1.22,3.15,.80,.88),(1.1,3.18,.72,.80))]); W,F=griglia(G_,True); F.append(tuple(5*18+j for j in range(18))); A(P,(W,F),'acciaio2'); A(P,(W[:54]*V3(1.015,1,1.015),[f for f in F if max(f)<54]),'stoffa3'); A(P,(W[54:90]*V3(1.03,1,1.03),[tuple(i-54 for i in f) for f in F if min(f)>=54 and max(f)<90]),'stoffa')
        [oblo(P,(s*.98,2.65,.42),.11,None,eu(0,s*1.0,0)) for s in (-1,1)]; A(P,t([(0,3.2,1.7),(0,2.2,1.38),(0,1.6,.98)],[.07],8,14),'oro'); A(P,sc((0,3.5,-.1),(.95,.65,.8),.06),'bianco'); occhi(P,(0,3.55,.32),.22,.13); A(P,sc((0,3.88,-.1),(1.15,.10,1.0),.03),'acciaio2'); q=Q(); visiera(q,'bianco'); P.p+=[((W-V3(0,1.87,0))*3.4+V3(0,4.0,-.05),F,sl,ol,None,an) for W,F,sl,ol,_,an in q.p]; [fumaiolo(P,(s*.36,3.3,-.65),.17,1.2,inc=-s*.06) for s in (-1,1)]; denti(P,(0,3.28,-.1),.44,6,.12,.04,1.4,1,'acciaio2')
        for s in (-1,1): torretta(P,(s*1.55,3.05,0),.82); pistone(P,(s*1.55,3.0,0),(s*1.75,1.9,.2),.20); A(P,sf((s*1.75,1.9,.2),.26,12,8),'oro'); pistone(P,(s*1.75,1.9,.2),(s*1.7,1.2,.9),.18); pistone(P,(s*.45,1.4,0),(s*.6,.35,.05),.28); A(P,sc((s*.62,.18,.25),(.75,.36,1.25),.10),'acciaio2')
        mano_g(P,(-1.7,1.05,1.0),-1,.28); A(P,t([(1.7,1.1,1.0),(1.7,.2,1.1)],[.08],8),'acciaio'); A(P,t([(1.1,.75,1.1),(1.25,.25,1.1),(1.7,.08,1.1),(2.15,.25,1.1),(2.3,.75,1.1)],[.03,.10,.13,.10,.03],9,22),'acciaio'); A(P,t([(1.4,1.0,1.05),(2.0,1.0,1.05)],[.07],8),'acciaio')
    elif v==1:
        A(P,massa([((0,2.5,-.1),(.95,1.05,.90)),((0,3.2,-.35),(.75,.8,.8)),((0,1.75,.1),(.75,.55,.7))],.08,2800,3),'stoffa'); torretta(P,(0,3.55,-.15),1.15,3); A(P,tr((0,1.95,.05),.86,.09,'y',28,8),'oro'); occhi(P,(0,2.35,.78),.42,.22); [A(P,sf((s*.42,2.36,.98),(.04,.15,.05),8,6),'scuro',False) for s in (-1,1)]
        for k in range(8):
            a=TAU*k/8+.39; d=V3(math.sin(a),0,math.cos(a)); n=V3(d[2],0,-d[0]); w=.45*math.sin(k*2.3); su_=k in(0,7); L=[d*.5+V3(0,1.6,0),d*1.1+V3(0,1.0 if not su_ else 1.5,0),d*1.8+V3(0,.35 if not su_ else 2.2,0)+n*w,d*2.4+V3(0,.45 if not su_ else 3.0,0)+n*w*1.6,d*2.3+V3(0,.95 if not su_ else 3.5,0)+n*w*2.6]; A(P,t(L,[.34,.28,.20,.13,.03],12,50,bugna=lambda u,a:1+.07*math.sin(u*110)),'acciaio2'); pts=cr(L,14); [A(P,sf(tuple(p-V3(0,np.interp(i,[0,13],[.26,.05]),0)),.07,7,5),'gemma',False) for i,p in enumerate(pts[2:12])]
        pal.update(stoffa=0x2e4a5a,gemma=0x6affe0,oro=0xa88a4a)
    else:
        A(P,to([(1.0,1.0),(1.55,1.15),(1.65,1.45),(1.35,1.85),(.8,2.05)],32,sz=.80),'acciaio2'); A(P,to([(1.58,1.28),(1.72,1.32),(1.72,1.44),(1.60,1.50)],32,sz=.80,tappi=False),'oro'); bull(P,[(math.sin(a)*1.72,1.38,math.cos(a)*1.72*.8) for a in np.linspace(0,TAU,25)[:-1]],.06); torretta(P,(0,2.0,-.1),1.35,2); torretta(P,(0,2.65,-.35),.75,1); [fumaiolo(P,(s*.9,1.8,-.6),.16,1.1,inc=-s*.15) for s in (-1,1)]
        for s in (-1,1): A(P,t([(s*.40,1.5,1.15),(s*.45,1.85,1.45)],[.07,.06],8),'acciaio2'); oblo(P,(s*.45,1.95,1.5),.16)
        for s in (-1,1):
            [arto(P,[(s*1.3,1.3,z),(s*2.1,1.8,z*1.6),(s*2.5,.05,z*2.0)],[.16,.13,.03],'acciaio') for z in (-.7,-.1,.45)]; pistone(P,(s*1.0,1.4,.9),(s*1.75,1.2,1.5),.22); A(P,sf((s*1.75,1.2,1.5),.28,12,8),'oro'); c=V3(s*1.6,1.3,2.05); A(P,sf(tuple(c),(.42,.36,.48),16,10),'stoffa3'); [A(P,t([c+V3(x*.22,0,.3),c+V3(x*.48,.05,.75),c+V3(x*.10,.05,1.25)],[.20,.17,.01],9,14,flat=1),'stoffa3' if x<0 else 'acciaio2') for x in (-1,1)]
        denti(P,(0,1.12,.35),1.0,7,.28,.08,.9,1,'acciaio'); pal.update(stoffa3=0xb04a2e)
    return P,pal,None
# ---------------- 160
def g_dionea(v):
    P=N0(); pal=dict(pelo=0x3f7a34,stoffa=0xc83a5a,cuoio=0x5a4630,osso=0xe8f0c0,gemma=0xfff08a,oro=0xc09a3a,iride=0xa8e0d8,stoffa3=0xff8ab8,scuro=0x1e1a16)
    def radici(n,r,y=.9,s='cuoio',w=.26): [A(P,t([V3(0,y,0),V3(math.sin(a),0,math.cos(a))*r*.45+V3(0,y*.9,0),V3(math.sin(a+.15),0,math.cos(a+.15))*r*.8+V3(0,.3,0),V3(math.sin(a),0,math.cos(a))*r*1.15+V3(0,.03,0)],[w,w*.8,w*.5,.02],9,26,bugna=lambda u,q:1+.12*math.sin(q*3+u*20)),s) for a in np.linspace(0,TAU,n+1)[:-1]+.2]
    if v==0:
        radici(9,1.6); A(P,t([(0,.7,0),(-.35,1.6,-.45),(.25,2.5,-.4),(0,3.1,.05)],[.52,.42,.38,.42],16,50,bugna=lambda u,a:1+.07*math.sin(a*4+u*18)),'pelo'); trappola(P,(0,3.25,.85),(0,.05,1),1.0,1.0,n=13); [A(P,sf((s*.50,3.95,.75),.14,10,7),'gemma',False) for s in (-1,1)]
        for k in range(11): a=TAU*k/11; d=V3(math.sin(a),math.cos(a),0); A(P,t([V3(0,3.3,-.1)+d*.75,V3(0,3.3,-.25)+d*1.35,V3(0,3.3,-.15)+d*1.75],[.08,.30,.01],8,14,flat=.16,su=(0,0,1)),'stoffa3')
        for s in (-1,1): A(P,t([(s*.2,1.5,-.3),(s*1.2,2.1,-.1),(s*1.7,1.6,.6)],[.18,.15,.14],10,24),'pelo'); trappola(P,(s*1.7,1.62,.95),(s*.2,.1,1),.42,1.0,n=7); [A(P,t([(s*(.2+.2*k),1.7+.12*k,-.2),(s*(.25+.2*k),1.95+.12*k,-.25)],[.04,.004],5),'osso') for k in range(5)]
        [foglia_(P,a,1.5,.30,(0,.9,0),.35) for a in (.9,-.9,2.2,-2.2)]; A(P,tr((0,3.0,-.05),.48,.07,'y',22,7),'oro')
    elif v==1:
        G=posa(dx=(-.48,1.30,.30),sx=(.50,1.0,.36),busto=(.16,0,0),testa=(-.05,.1,0),**MARC); corpo(P,'druido2',via=('stoffa','stoffa2','stoffa3','capelli'),cambia={'cuoio':'cuoio','pelle':'pelo'},testa='mago0'); nudo_testa(P,('stoffa','oro')); larga(P,'osso','stoffa',1.872,.28,.10,.0); grembiule(P,'stoffa2',.45,1.40,.3); rr=rnd(4)
        for k in range(9): a=TAU*k/9; H(P,t([(math.sin(a)*.10,1.90,math.cos(a)*.10),(math.sin(a)*.18,1.86,math.cos(a)*.18),(math.sin(a)*.20,1.66,math.cos(a)*.18)],[.018,.016,.003],5,10),'pelo') if math.cos(a)<.5 else None
        for x,y,z in ((-.10,0,0),): 
            q=Q(); q.add(sc((0,.05,0),(.56,.06,.30),.01),'oro'); [q.add(t([(sx*.27,.05,sz*.14),(sx*.27,.55,sz*.14),(sx*.10 if 0 else 0,.75,sz*.14)],[.010],5,12),'oro') for sx in (-1,1) for sz in (-1,1)]; q.add(t([(0,.75,-.14),(0,.75,.14)],[.012],5),'oro'); [q.add(mv(pi([(-.24,.08),(.24,.08),(.24,.50),(0,.70),(-.24,.50)],.008,0,'xy'),None,(0,0,zz)),'iride',ol=False) for zz in (-.15,)]; agg(P,q,eu(-.1),(0,1.20,-.28),1,'petto')
        for x,h,r in ((-.20,.62,.10),(.04,.92,.13),(.24,.66,.10)): q=Q(); q.add(t([(x*.6,0,0),(x*1.3,h*.6,-.05),(x*1.2,h,.04)],[.03],7,12),'pelo'); trappola(q,(x*1.2,h+.02,.12),(x,.1,1),r,.95,n=6); agg(P,q,None,(0,1.28,-.28),1,'petto')
        for s in (-1,1): su(P,4 if s<0 else 6,U(massa([((0,.02,0),(.13,.11,.12)),((s*.05,.08,-.02),.08)],.03,300,2),'pelo')); arti(P,'cuoio','avamb',.085,.07,.1,.8)
        fo=Q(); fo.add(t([(0,-.75,0),(0,.75,0)],[.022],8),'cuoio'); fo.add(t([(-.14,1.12,0),(-.14,.84,0),(0,.76,0),(.14,.84,0),(.14,1.12,0)],[.005,.016,.02,.016,.005],6,20),'acciaio'); fo.add(t([(0,.74,0),(0,1.16,0)],[.016,.003],6),'acciaio'); impugna(P,G,fo,-1,eu(.1,0,.08)); ce=Q(); [ce.add(mv(lama([(0,0),(.05,.28),(0,.55)],[.015,.045,.002],[.015,.045,.002],[.016,.012,.003],12,'mono'),eu(1.2,0,s*.22)),'acciaio') for s in (-1,1)]; impugna(P,G,ce,1); pal.update(stoffa2=0x4a5a3a,cuoio2=0x3a2c20,capelli=0x5a7a3a,pelle=0x7a9a5a); return P,pal,G,2.15
    else:
        A(P,to([(1.35,.0),(1.45,.10),(1.45,.55),(1.55,.60),(1.55,.75),(1.35,.78)],34),'acciaio2'); A(P,tr((0,.72,0),1.50,.07,'y',34,7),'oro'); A(P,to([(1.32,.72),(.004,.85)],24,tappi=False),'scuro',False)
        for k in range(10):
            a=TAU*k/10; h=3.2 if k%3 else 1.6; L=[(math.sin(a)*1.44,.75+(h-.75)*u if u<.6 else .75+(h-.75)*u,math.cos(a)*1.44*1) for u in np.linspace(0,1,4)]; L=[(x*(1-.45*max(0,(y-1.9)/1.4)**2),y,z*(1-.45*max(0,(y-1.9)/1.4)**2)) for x,y,z in L]; A(P,t(L,[.04],6,14),'oro'); 
            if k%3: A(P,mv(pi([(-.35,0),(.35,0),(.30,.7+.3*(k%2)),(.05,1.25),(-.30,.6)],.014,0,'xy'),base((math.sin(a+.31),0,math.cos(a+.31))),(math.sin(a+.31)*1.40,.85,math.cos(a+.31)*1.40)),'iride',False) if math.cos(a+.31)<.2 else None
        A(P,tr((0,1.75,0),1.44,.035,'y',34,5),'oro')
        for k,(x,y,z,r) in enumerate(((0,3.5,.5,.52),(-1.25,2.75,.7,.40),(1.3,2.9,.6,.42),(-.65,1.9,1.5,.34),(.80,1.75,1.5,.32))): A(P,t([(x*.2,.8,0),(x*.5+.25*math.sin(k*2),y*.5+.3,-.25),(x*.95,y-.1,z-.35)],[.20,.15,.14],10,30,bugna=lambda u,a:1+.08*math.sin(u*40)),'pelo'); trappola(P,(x,y,z),(x*.35,.05,1),r,1.0,n=9); [A(P,sf((x+s*r*.5,y+r*.62,z-.12),r*.14,8,6),'gemma',False) for s in (-1,1)]
        for a in (.4,-.5,1.9,-2.0,2.9): d=V3(math.sin(a),0,math.cos(a)); A(P,t([d*1.2+V3(0,.8,0),d*1.75+V3(0,.95,0),d*1.95+V3(0,.2,0),d*2.4+V3(0,.05,0)],[.12,.11,.08,.01],8,22),'pelo')
        pal.update(stoffa=0x8a3ac0,osso=0xf0e8ff)
    return P,pal,None
# ---------------- 170
def g_bobina(v):
    P=N0(); pal=dict(stoffa3=0xc8783a,gemma=0x9ae8ff,lana=0xe8e4d8,acciaio2=0x343846,oro=0xd0a040,stoffa=0x2a4a7a,acciaio=0x98a4b4)
    if v==0:
        A(P,to([(.95,-.55),(1.15,-.5),(1.15,.5),(.95,.55)],34,asse='z',c=(0,2.45,0)),'acciaio2'); [A(P,sc((math.sin(a)*1.12,2.45+math.cos(a)*1.12,0),(.34,.34,.9),.05),'stoffa3') for a in np.linspace(0,TAU,13)[:-1]]; A(P,tr((0,2.45,.52),.92,.09,'z',34,8),'oro'); A(P,ingr(14,.66,.22,.3),'oro') if 0 else A(P,mv(ingr(14,.66,.22,.3),None,(0,2.45,.55)),'oro'); A(P,sf((0,2.45,.62),.28,14,9),'gemma',False); saette(P,(0,2.45,.75),7,.75,3,.03,0)
        A(P,sc((0,3.95,0),(.85,.75,.75),.14),'stoffa'); occhi(P,(0,4.0,.38),.20,.13); A(P,sc((0,3.72,.36),(.50,.10,.08),.02),'gemma',False); [coil(P,(s*.45,4.0,0),.11,.5,6,R=eu(0,0,-s*1.1)) for s in (-1,1)]; [A(P,sf((s*1.0,4.28,0),.15,10,7),'gemma',False) for s in (-1,1)]; isol(P,(0,4.35,0),.22,3); A(P,sf((0,4.88,0),.16,10,7),'gemma',False)
        for s in (-1,1): isol(P,(s*1.45,2.95,0),.42,3); coil(P,(s*1.70,2.75,.05),.24,.85,7,R=eu(0,0,PI-s*.25)); A(P,sf((s*1.92,1.85,.1),.28,12,8),'oro'); pistone(P,(s*1.92,1.85,.1),(s*1.85,1.25,.9),.20); mano_g(P,(s*1.85,1.1,1.0),s,.28); saette(P,(s*1.85,.75,1.25),4,.4,s+3,.02,-.5); pistone(P,(s*.5,1.45,0),(s*.65,.4,.05),.26); isol(P,(s*.66,.0,.05),.46,2)
        A(P,sc((0,1.45,0),(1.2,.45,.8),.10),'acciaio2')
    elif v==1:
        G=posa(dx=(-.52,1.50,.20),sx=(.52,1.50,.20),testa=(.08,0,0),coscia_dx=(.10,0,-.04),gamba_dx=(.35,0,0),coscia_sx=(-.15,0,.04),gamba_sx=(.5,0,0),piede_dx=(.6,0,0),piede_sx=(.6,0,0),giu=-.45); corpo(P,'criomante0',via=('gemma','pelo','capelli','bocca','bianco','iride','oro'),cambia={'pelle':'stoffa3'}); P.p=[p for p in P.p if not(p[4][:,14:].sum(1).mean()>.5) and not((p[4].argmax(1)==3).mean()>.5)]; H(P,sf((0,1.80,.0),(.095,.135,.110),18,12),'stoffa3'); H(P,t([(0,1.60,0),(0,1.72,0)],[.045],10),'stoffa3'); [H(P,sf((s*.040,1.80,.100),(.026,.010,.012),8,5),'gemma',ol=False) for s in (-1,1)]; H(P,tr((0,2.12,-.04),.18,.014,'y',30,6),'gemma',ol=False); [H(P,t([(math.sin(a)*.09,1.90,math.cos(a)*.09-.02),(math.sin(a)*.14,2.02,math.cos(a)*.13-.05),(math.sin(a)*.15,1.86,math.cos(a)*.13-.12),(math.sin(a)*.13,1.62,math.cos(a)*.10-.14)],[.02,.022,.018,.006],6,14),'oro') for a in np.linspace(1.2,TAU-1.2,11)]
        for s in (-1,1):
            p=V3(s*.10,1.42,-.14); [P.add(t([p,p+V3(s*.35,.45-.12*k,-.12),p+V3(s*(.95-.08*k),.75-.32*k,-.06),p+V3(s*(1.15-.10*k),.30-.36*k,.02)],[.028,.026,.020,.004],7,24),'stoffa3' if k%2 else 'oro',osso='petto') for k in range(5)]; L=cr([p,p+V3(s*.35,.45,-.12),p+V3(s*.95,.75,-.06)],10); [P.add(mv(tr((0,0,0),.055,.014,'y',12,5),base(L[i+1]-L[i])@eu(PI/2),L[i]),'stoffa3',osso='petto',ol=False) for i in range(2,9)]; q=Q(); saette(q,(s*.95+s*.1,2.17,-.2),5,.35,s+4,.012,.2); P.copia(q,None,'petto'); q=Q(); saette(q,tuple(mano(G,s)),5,.22,s+9,.010,0); appoggia(P,G,q,osso=5 if s<0 else 7)
        coil_=Q(); coil(coil_,(0,1.10,0),.0,.0,1) if 0 else None; [veste(P,'stoffa3',1.02+.05*k,1.04+.05*k,.03,svaso=0,k=2) for k in range(5)]; pal.update(stoffa=0x2a3a6a,stoffa2=0x1e2a4a,stoffa3=0xd08850,cuoio=0xd0a040,gemma=0xb8f0ff); return P,pal,G,2.05
    else:
        y=3.0; A(P,to([(.95,y-.95),(1.12,y-.90),(1.12,y-.65),(.95,y-.60)],30),'oro'); bull(P,[(math.sin(a)*1.13,y-.78,math.cos(a)*1.13) for a in np.linspace(0,TAU,17)[:-1]],.05); W,F=scolpisci([sf((s*.36,y+.12,z),(.44,.50,.42),16,10) for s in (-1,1) for z in (-.22,.25)],.06,2600,1); W=W+np.array([noise.noise_vector(Vector(v*3.2))[:] for v in W])*.10; A(P,(W,F),'stoffa'); [A(P,t([(s*.12,y+.62,.4-.2*k),(s*.34,y+.60,.3-.2*k),(s*.55,y+.40,.4-.22*k),(s*.72,y+.12,.3-.2*k)],[.06,.07,.06,.04],7,14),'stoffa') for s in (-1,1) for k in range(4)]; A(P,t([(0,y-.2,0),(.1,y-.7,0),(0,y-1.4,0)],[.22,.18,.12],10,14),'stoffa')
        for k in range(8): a=TAU*k/8; A(P,t([(math.sin(a)*1.05*math.cos(q),y-.60+1.6*math.sin(q),math.cos(a)*1.05*math.cos(q)) for q in np.linspace(0,PI/2,8)],[.035],6,18),'oro')
        A(P,tr((0,y-.05,0),.99,.03,'y',34,5),'oro'); A(P,to([(.12,y+.98),(.2,y+1.0),(.1,y+1.12)],14),'oro'); A(P,sf((0,y+1.25,0),.15,10,7),'gemma',False); saette(P,(0,y+1.25,0),6,.7,2,.022,.4); occhi(P,(0,y-.78,1.12),.34,.17); torso_r(P,(0,1.55,0),.72,.6,'acciaio2',fasce=1)
        for a in (0.0,TAU/3,-TAU/3): d=V3(math.sin(a),0,math.cos(a)); arto(P,[d*.6+V3(0,1.8,0),d*1.6+V3(0,2.2,0),d*1.9+V3(0,.35,0)],[.20,.17,.12],'acciaio2'); isol(P,tuple(d*1.9),.36,2)
        for s in (-1,1): A(P,t([(s*.7,1.8,.2),(s*1.4,1.4,.8),(s*1.2,1.5,1.5)],[.12,.10,.09],9,18),'scuro'); coil(P,(s*1.2,1.5,1.5),.12,.5,5,R=eu(.9)); A(P,sf((s*1.2,1.85,1.95),.14,10,7),'gemma',False); saette(P,(s*1.2,1.85,1.95),5,.4,s+6,.016,.1)
        pal.update(stoffa=0xd87a8a,stoffa2=0x3a2a3a,scuro=0x2a2a34)
    return P,pal,None
# ---------------- 180
def g_cucu(v):
    P=N0(); pal=dict(cuoio=0x7a4a2a,cuoio2=0x44281a,pelo=0x4a7a3a,stoffa=0x2f6aa0,stoffa3=0xc8382a,gemma=0xffd27a,scuro=0x201816,osso=0xece0c4,stoffa2=0x3a2a4a)
    if v==0:
        cucu_casa(P,(0,2.6,-.2),3.4); P.p=P.p; molla(P,(0,3.80,.4),(0,4.0,1.7),.22,7,.05); uccello(P,(0,4.0,2.0),3.6); [A(P,sc((s*.46,3.82,.52),(.40,.62,.06),.02),'cuoio2') for s in (-1,1)]
        for s in (-1,1): [arto(P,[(s*.9,1.75,z),(s*1.9,2.4,z*2.0),(s*2.2,.05,z*2.8)],[.16,.14,.03],'oro') for z in (-.45,.35)]; agg(P,catena((s*.45,1.6,.25),(s*.45,.85,.25),8,.08,0)); q=Q(); q.add(t([(0,.30,0),(0,.15,0),(0,-.25,0),(0,-.35,0)],[.05,.16,.12,.02],9,14,bugna=lambda u,a:1+.10*math.sin(a*8)*math.sin(u*30)),'acciaio2'); agg(P,q,None,(s*.45,.60,.25))
        denti(P,(0,1.60,-.2),.85,8,.28,.08,1.3); occhi(P,(0,2.70,.62),.36,.12)
    elif v==1:
        G=posa(dx=(-.50,1.44,.32),sx=(.48,1.10,.34),testa=(.04,.06,0),**FERMO); corpo(P,'negromante2',via=('gemma','osso')); P.p=[p for p in P.p if not((p[4].argmax(1)==3).mean()>.4)]; H(P,t([(0,1.5,0),(0,1.75,-.02)],[.06],10),'oro'); agg(P,quadrante(.22),None,(0,1.90,.02),1,'testa'); [H(P,sf((s*.085,1.955,.065),(.034,.026,.014),8,6),'gemma',ol=False) for s in (-1,1)]; [H(P,t([(math.sin(a)*.22,1.90+math.cos(a)*.22,-.02),(math.sin(a)*(.34 if k%3 else .42),1.90+math.cos(a)*(.34 if k%3 else .42),-.04)],[.016,.003],5),'oro') for k,a in enumerate(np.linspace(0,TAU,13)[:-1])]; barba(P,'lana',.30,.085); P.p[-1]=(P.p[-1][0]+V3(0,.02,.05),*P.p[-1][1:])
        veste(P,'stoffa2',.10,1.50,.06,.35,TAU-.35,.34,k=18,orlo='oro'); colletto(P,'stoffa2',.20,.13,.7,.09); [agg(P,mv_q(ingr(10,r,.02,.3),'oro'),eu(0,a),(math.sin(a)*(rag(a,y)+.085),y,math.cos(a)*(rag(a,y)+.085)),1,'busto') for a,y,r in ((-.7,1.30,.075),(-.55,1.17,.05),(.7,1.25,.06))]
        f=Q(); f.add(t([(0,-.95,0),(0,.85,0)],[.022],8),'cuoio2'); f.add(tr((0,.90,0),.07,.016,'z',18,6),'oro'); f.add(lama([(0,.88),(.28,1.0),(.58,.86),(.80,.48)],[.03,.06,.05,.003],[.03,.05,.03,.003],[.024,.022,.016,.004],26,'mono'),'acciaio'); f.p[-1]=(f.p[-1][0][:,[2,1,0]],[q[::-1] for q in f.p[-1][1]],*f.p[-1][2:]); f.add(mv(lama([(0,0),(0,.3)],[.03,.002],[.03,.002],[.02,.003],8),None,(0,.92,0)),'oro'); impugna(P,G,f,-1,eu(.05,-.4,.05)); pe=Q(); pe.add(t([(0,0,0),(0,-.55,0)],[.008],5),'oro'); pe.add(to([(.10,-.02),(.11,0),(.10,.02)],20,asse='z',c=(0,-.62,0)),'oro'); pe.add(sf((0,-.62,.02),.05,9,6),'gemma',ol=False); impugna(P,G,pe,1,eu(0,0,.25)); pal.update(stoffa=0x2a2038,stoffa3=0x4a3a6a,cuoio=0x3a2c3a,lana=0xece6da); return P,pal,G,2.2
    else:
        for y0,y1,w in ((.9,2.4,1.5),(2.4,3.7,1.2)): A(P,sc((0,(y0+y1)/2,0),(w,y1-y0,w*.8),.05),'osso'); [A(P,sc((sx*w*.5,(y0+y1)/2,sz*w*.4),(.16,y1-y0+.06,.16),.03),'cuoio2') for sx in (-1,1) for sz in (-1,1)]; A(P,sc((0,y1,0),(w*1.12,.12,w*.92),.03),'oro')
        agg(P,quadrante(.50),None,(0,3.05,.50)); A(P,to([(.82,3.76),(.50,4.2),(.12,5.0),(.004,5.3)],4) if 0 else mv(to([(.85,0),(.45,.55),(.10,1.35),(.004,1.6)],4),eu(0,PI/4),(0,3.76,0)),'stoffa'); [A(P,mv(to([(.16,0),(.08,.3),(.004,.7)],6),None,(sx*.55,3.75,sz*.42)),'stoffa') for sx in (-1,1) for sz in (-1,1)]; A(P,sf((0,5.35,0),.07,8,6),'oro')
        A(P,sf((0,1.75,.58),(.42,.50,.10),16,10),'scuro'); occhi(P,(0,1.98,.66),.18,.10); denti(P,(0,1.72,.30),.36,6,.24,.06,1.3); denti(P,(0,1.32,.30),.36,5,.22,.06,1.2,-1); [agg(P,quadrante(.24),eu(0,s*PI/2),(s*.64,3.05,0)) for s in (-1,1)]
        for s in (-1,1):
            q=Q(); q.add(to([(.05,0),(.10,-.02),(.16,-.22),(.26,-.36),(.28,-.40)][::-1],18),'oro'); q.add(sf((0,-.40,0),.07,8,6),'acciaio2'); agg(P,q,eu(0,0,s*.25),(s*1.0,2.4,.1),1.3); A(P,t([(s*.6,2.5,0),(s*1.0,2.55,.1)],[.07],7),'cuoio2'); pistone(P,(s*.7,2.15,.1),(s*1.6,1.9,.4),.16); A(P,sf((s*1.6,1.9,.4),.2,11,7),'oro'); agg(P,lancetta(1.5 if s<0 else 1.0,.08,0),eu(1.0,0,s*.15),(s*1.6,1.75,.5),1.15); [arto(P,[(s*.55,.95,z),(s*.95,.7,z*1.8),(s*1.0,.08,z*2.2)],[.16,.14,.12],'cuoio2') for z in (-.35,.35)]; [A(P,sc((s*1.0,.07,z*2.25),(.34,.14,.4),.05),'oro') for z in (-.35,.35)]
        pal.update(osso=0x9a8a78,stoffa=0x2a4a5a)
    return P,pal,None
def mv_q(p,s): return U(p,s)
# ---------------- 190
def g_manichino(v):
    P=N0(); pal=dict(bianco=0xf2eae2,stoffa=0x9a1f46,stoffa2=0x3a1428,stoffa3=0xe8a8bc,oro=0xe0b04a,cuoio=0xe0b04a,gemma=0xffe0a0,lana=0xf4ecdc,acciaio=0xb8c0cc,cuoio2=0x5a3a24,scuro=0x2a1a22)
    if v==0:
        G=posa(dx=(-.50,1.62,.14),sx=(.50,1.62,.14),testa=(-.06,0,.08),**FERMO); corpo(P,'criomante0',via=('gemma','pelo','capelli','bocca','bianco','iride'),cambia={'pelle':'bianco'}); P.p=[p for p in P.p if not(p[4][:,14:].sum(1).mean()>.5) and not((p[4].argmax(1)==3).mean()>.5)]; H(P,sf((0,1.80,0),(.095,.135,.110),18,12),'bianco'); H(P,t([(0,1.58,0),(0,1.72,0)],[.045],10),'bianco'); [H(P,sf((s*.040,1.805,.098),(.028,.018,.014),8,6),'scuro',ol=False) for s in (-1,1)]; [H(P,sf((s*.040,1.805,.110),(.009,.009,.006),6,4),'gemma',ol=False) for s in (-1,1)]; H(P,sf((0,1.735,.098),(.024,.014,.010),7,5),'stoffa',ol=False); H(P,t([(-.07,1.90,.07),(-.04,1.80,.107),(-.06,1.70,.085)],[.004],4,12),'scuro',ol=False)
        H(P,sf((0,1.94,-.03),(.13,.11,.13),16,10),'stoffa2'); H(P,sf((0,2.08,-.05),(.09,.08,.09),12,8),'stoffa2'); [H(P,t([(math.sin(a)*.10,1.98,-.06),(math.sin(a)*.36,2.30+.10*math.cos(a),-.12),(math.sin(a)*.52,2.32+.25*math.cos(a),-.10)],[.015,.06,.006],7,14,flat=.25,su=(0,0,1)),'stoffa' if k%2 else 'stoffa3') for k,a in enumerate(np.linspace(-1.4,1.4,9))]
        for k,(y0,y1,sv,c) in enumerate(((.62,1.02,.95,'stoffa'),(.36,.80,.85,'stoffa3'),(.06,.50,.80,'stoffa'))): veste(P,c,y0,y1,.05+.02*k,svaso=sv,onda=.07,k=9,n=72,orlo='oro')
        for s in (-1,1): 
            p=V3(s*.16,1.36,-.08); e=p+V3(s*.34,-.06,.10); m=e+V3(s*.10,-.12,.34); P.add(t([p,e],[.045,.04],9),'bianco',osso='petto'); P.add(sf(tuple(e),.05,9,6),'oro',osso='petto'); P.add(t([e,m],[.04,.03],9),'bianco',osso='petto'); P.add(sf(tuple(m),.045,9,6),'bianco',osso='petto')
            q=Q(); [q.add(mv(pi([(0,0),(.05,.30),(-.05,.30)],.006,0,'xy'),eu(0,0,a),(0,0,.004*k)),'stoffa3' if k%2 else 'oro') for k,a in enumerate(np.linspace(-.9,.9,7))]; agg(P,q,eu(0,s*.2,-s*.6),tuple(m+V3(0,.02,.02)),1,'petto')
        for s in (-1,1): impugna(P,G,(lambda q:([q.add(lama([(0,0),(0,.35),(0,.62)],[.014,.028,.002],[.014,.028,.002],[.016,.014,.003],12),'acciaio'),q.add(t([(0,-.12,0),(0,.02,0)],[.014],7),'oro'),q.add(sc((0,.01,0),(.11,.02,.03),.006),'oro')],q)[1])(Q()),s,eu(.2,0,-s*.5))
        agg(P,quadrante(.0001),None,(0,0,0)) if 0 else None; return P,pal,G,2.15
    if v==1:
        G=posa(dx=(-.50,1.70,.34),sx=(.50,1.70,.34),busto=(.12,0,0),testa=(.18,0,0),**FERMO); corpo(P,'tempesta2',via=('oro','gemma'),cambia={'stoffa':'scuro','cuoio':'stoffa'},testa='monaco1'); P.p=[p for p in P.p if not((p[4].argmax(1)==3).mean()>.5)]; H(P,sf((0,1.80,0),(.10,.14,.115),18,12),'bianco'); H(P,t([(0,1.58,0),(0,1.72,0)],[.045],10),'bianco'); [H(P,sf((s*.04,1.81,.102),(.022,.022,.014),8,6),'gemma',ol=False) for s in (-1,1)]; H(P,t([(-.07,1.76,.088),(-.035,1.725,.104),(0,1.715,.112),(.035,1.725,.104),(.07,1.76,.088)],[.007],5,12),'stoffa',ol=False); cilindro(P,'scuro','stoffa',.30,.104,.19,1.90); veste(P,'scuro',.20,1.06,.04,1.2,TAU-1.2,.35,k=12); colletto(P,'stoffa',.20,.12,.6,.08); guanti(P,'bianco',.05)
        for s in (-1,1):
            q=Q(); q.add(sc((0,0,0),(.62,.035,.05),.01),'cuoio2'); q.add(sc((0,.0,0),(.05,.035,.50),.01),'cuoio2'); impugna(P,G,q,s,eu(0,s*.2,0),(s*.12,.02,.06)); h=mano(G,s)+V3(s*.12,.02,.06); m=Q(); c=V3(h[0]+s*.15,.55,h[2]+.12)
            m.add(sf((0,.50,0),(.065,.08,.07),12,8),'cuoio2'); m.add(to([(.05,.14),(.085,.20),(.10,.34),(.04,.42)],14,sz=.8),'stoffa3'); [m.add(t([(x*.09,.36,0),(x*.20,.28,.08),(x*.24,.42,.12)],[.026,.022,.018],7,10),'cuoio2') for x in (-1,1)]; [m.add(t([(x*.04,.15,0),(x*.07,-.08,.06),(x*.06,-.30,.0)],[.030,.026,.020],7,10),'cuoio2') for x in (-1,1)]; appoggia(P,G,m,eu(0,-s*.2,s*.12),tuple(c)); w=Q(); [w.add(t([(h[0]+a,h[1],h[2]+b),(c[0]+x,c[1]+y,c[2]+z)],[.004],4),'lana',ol=False) for a,b,x,y,z in ((-.28,0,-.24,.42,.12),(.28,0,.24,.42,.12),(0,.22,0,.58,0),(0,-.22,.02,.3,-.05))]; appoggia(P,G,w)
        for s in (-1,1): [P.add(t([(s*.12,1.4-.1*k,-.12),(s*(.6-.08*k),1.75-.35*k,-.30),(s*(.85-.1*k),1.35-.45*k,-.05)],[.035,.030,.022],8,16),'cuoio2',osso='petto') for k in range(2)]; [P.add(sf((s*(.85-.1*k),1.35-.45*k,-.05),.05,9,6),'bianco',osso='petto') for k in range(2)]
        pal.update(stoffa=0x7a1a2e,stoffa2=0x1e1a24,scuro=0x241e2a,gemma=0xffd27a,cuoio2=0xa8703e); return P,pal,G,2.15
    A(P,to([(1.55,.0),(1.65,.08),(1.65,.40),(1.75,.45),(1.75,.60),(1.5,.62)],36),'stoffa'); [A(P,sc((math.sin(a)*1.66,.24,math.cos(a)*1.66),(.22,.24,.06),.02),'gemma',False) if 0 else A(P,sf((math.sin(a)*1.68,.24,math.cos(a)*1.68),.07,8,6),'gemma',False) for a in np.linspace(0,TAU,21)[:-1]]; A(P,to([(.42,.6),(.42,3.0)],20),'oro'); [A(P,mv(sc((0,0,0),(.20,2.0,.03),.01),base((math.sin(a),0,math.cos(a))),(math.sin(a)*.43,1.8,math.cos(a)*.43)),'bianco') for a in np.linspace(0,TAU,9)[:-1]]
    n=16; G_=np.array([[(math.sin(TAU*j/64)*r,y,math.cos(TAU*j/64)*r) for j in range(64)] for r,y in ((1.95,2.95),(1.98,3.10),(1.55,3.45),(.95,3.80),(.30,4.15),(.02,4.22))]); W,F=griglia(G_,True); A(P,(W,[f for f in F if ((min(f)%64)//4)%2==0]),'stoffa'); A(P,(W,[f for f in F if ((min(f)%64)//4)%2==1]),'bianco'); A(P,to([(1.94,2.92),(.1,3.0)],36,tappi=False),'scuro',False); A(P,tr((0,2.98,0),1.96,.06,'y',40,7),'oro'); [A(P,sf((math.sin(a)*2.0,2.86,math.cos(a)*2.0),.07,8,6),'gemma',False) for a in np.linspace(0,TAU,21)[:-1]]; A(P,sf((0,4.32,0),.14,10,7),'oro')
    H2=lambda c,R,s:None
    for k in range(6):
        a=TAU*k/6+.5; d=V3(math.sin(a),0,math.cos(a)); c=d*1.25; y=1.35+.22*math.sin(k*2); A(P,t([c+V3(0,.6,0),c+V3(0,2.95,0)],[.035],7),'oro'); B=eu(0,a+PI/2); q=Q(); q.add(sf((0,0,0),(.17,.19,.36),14,9),'bianco'); q.add(t([(0,.08,.26),(0,.36,.44),(0,.46,.48)],[.14,.10,.09],9,12),'bianco'); q.add(t([(0,.48,.44),(0,.42,.62),(0,.32,.74)],[.09,.075,.05],9,10),'bianco'); [q.add(t([(x*.10,-.10,z),(x*.11,-.30,z+.10*(1 if z>0 else -1)),(x*.10,-.46,z-.02)],[.06,.045,.03],7,10),'bianco') for x in (-1,1) for z in (-.22,.22)]; [q.add(sf((x*.07,.46,.52),.024,7,5),'stoffa',ol=False) for x in (-1,1)]; q.add(t([(0,.52,.38),(0,.34,.24),(0,.16,.16)],[.05,.07,.04],6,10,flat=.5,su=(1,0,0)),'stoffa3'); q.add(sf((0,.15,-.02),(.13,.06,.18),10,6),'stoffa'); denti(q,(0,.36,.60),.05,4,.07,.018,2.4); agg(P,q,B,tuple(c+V3(0,y,0)),1.1)
    A(P,sf((0,3.20,1.72),(.62,.50,.28),20,13),'bianco'); occhi(P,(0,3.28,1.92),.24,.10,'scuro','oro'); [A(P,sf((s*.24,3.28,2.0),.035,7,5),'gemma',False) for s in (-1,1)]; A(P,t([(-.34,3.06,1.92),(0,2.92,2.02),(.34,3.06,1.92)],[.05,.08,.05],7,14),'stoffa',False); denti(P,(0,3.04,1.62),.36,7,.10,.03,1.6); [A(P,sf((s*.42,3.10,1.88),(.10,.07,.05),8,5),'stoffa3',False) for s in (-1,1)]
    return P,pal,None
# ---------------- 200
def g_finale(v):
    P=N0(); pal=dict(acciaio2=0x2a2c34,acciaio=0x6a707c,stoffa=0x5a1a20,oro=0xe0aa3a,gemma=0xff7a2a,scuro=0x1c1a20,pelo=0x3a343c,lana=0x5a5058,cuoio=0x4a2a1c)
    if v==0:
        torso_r(P,(0,1.7,0),1.35,1.9,'acciaio2',sz=.85); A(P,sf((0,2.55,1.02),(.62,.62,.28),20,13),'gemma',False); [A(P,sc((x,2.55,1.26),(.07,1.15-abs(x)*.5,.07),.02),'acciaio') for x in (-.36,-.12,.12,.36)]; A(P,tr((0,2.55,1.10),.66,.10,'z',28,8),'oro')
        G=posa(dx=(-.40,1.22,.26),sx=(.40,1.22,.26),testa=(.10,0,0),coscia_dx=(-1.5,0,-.12),coscia_sx=(-1.5,0,.12),gamba_dx=(1.4,0,0),gamba_sx=(1.4,0,0)); q=Pezzo('u'); corpo(q,'tempesta2',via=('oro','gemma'),cambia={'stoffa':'scuro','cuoio':'stoffa'},testa='tempesta2'); nudo_testa(q,('cuoio','cuoio2','scuro')); cilindro(q,'scuro','stoffa',.30,.104,.18); baffi(q,'capelli',.12,.06,.022); oblo(q,(.042,1.768,.108),.030,'testa',eu(0,.2,0),'iride',sb=False); colletto(q,'lana',.08,.09); veste(q,'scuro',1.0,1.50,.025,.35,TAU-.35,0,k=9); M=[G[i]@RINV[i] for i in range(17)]
        for W,F,sl,ol,o,an in q.p:
            b=o(W) if callable(o) else o if isinstance(o,np.ndarray) else np.eye(17)[[O(o)]*len(W)]; W=np.einsum('vb,bij,vj->vi',b,np.array(M),np.c_[W,np.ones(len(W))])[:,:3]; P.p.append((W*1.25+V3(0,2.35,-.15),F,sl,ol,None,an))
        A(P,sc((0,3.75,-.62),(1.1,1.5,.22),.08),'stoffa'); A(P,tr((0,3.55,-.1),.80,.10,'y',28,7,sz=.85),'oro'); [fumaiolo(P,(s*(.75+.35*k),3.35-.15*k,-.65),.22-.03*k,1.9-.4*k,inc=-s*.08*(k+1)) for s in (-1,1) for k in range(2)]; [nuvola(P,(s*1.0,5.6,-.75),.42,s+3) for s in (-1,1)]
        for s in (-1,1): A(P,to([(.45,-.35),(.72,-.2),(.70,.15),(.40,.45),(.05,.52)],22,c=(s*1.6,3.15,0)),'acciaio2'); A(P,to([(.70,-.22),(.80,-.18),(.80,-.06),(.70,-.02)],22,c=(s*1.6,3.15,0),tappi=False),'oro'); pistone(P,(s*1.75,2.95,0),(s*2.25,2.0,.2),.26); A(P,sf((s*2.25,2.0,.2),.34,14,9),'oro'); pistone(P,(s*2.25,2.0,.2),(s*2.1,1.25,1.2),.24); pistone(P,(s*.65,1.75,0),(s*.85,.45,.1),.36); A(P,sc((s*.9,.24,.3),(1.0,.48,1.6),.12),'acciaio2'); A(P,sc((s*.9,.24,1.0),(1.04,.30,.3),.06),'oro')
        mano_g(P,(-2.1,1.05,1.35),-1,.40); A(P,sc((2.1,1.05,1.5),(1.0,.95,1.3),.10),'acciaio'); A(P,sc((2.1,1.05,2.2),(1.12,1.08,.16),.05),'oro'); pal.update(iride=0xbfe6f0,stoffa2=0x2a2a34,capelli=0xd8d4d0,cuoio2=0x1c1a20,lana=0xf0ece0,pelo=0x4a424a)
    elif v==1:
        A(P,massa([((0,2.6,0),(1.25,1.2,.95)),((-1.1,3.2,0),.75),((1.1,3.2,0),.75),((0,1.6,0),(1.0,.8,.8)),((.2,.9,0),(.9,.6,.8)),((-.4,.35,.1),(1.2,.4,1.0)),((.8,.3,-.2),(.9,.35,.8))],.10,5200,3,.09),'lana'); A(P,massa([((0,3.95,.25),(.62,.66,.60)),((0,3.6,.55),(.45,.36,.36))],.07,1800,3,.04),'pelo'); occhi(P,(0,4.05,.80),.24,.15,'gemma','scuro'); A(P,t([(-.32,3.62,.82),(0,3.52,.94),(.32,3.62,.82)],[.07,.13,.07],8,14),'gemma',False); denti(P,(0,3.70,.50),.42,7,.14,.04,1.6); [fumaiolo(P,(math.sin(a)*.50,4.35+.05*math.cos(a),math.cos(a)*.42+.18),.11,.65+.35*(k%2),inc=-math.sin(a)*.25) for k,a in enumerate(np.linspace(0,TAU,8)[:-1])]; A(P,tr((0,4.42,.18),.56,.09,'y',28,7,sz=.9),'oro')
        for s in (-1,1): A(P,massa([((s*1.7,2.7,.2),.50),((s*2.1,2.1,.5),.44),((s*2.2,1.6,1.0),.40),((s*2.15,1.3,1.4),.42)],.08,1500,3,.05),'lana'); [A(P,t([(s*2.15+(k-1.5)*.25,1.25,1.65),(s*2.15+(k-1.5)*.32,1.0,2.1),(s*2.15+(k-1.5)*.30,.55,2.2)],[.16,.13,.01],8,12),'pelo') for k in range(4)]; A(P,to([(.40,-.14),(.52,-.08),(.52,.08),(.40,.14)],18,c=(s*2.18,1.75,.85)),'acciaio2'); agg(P,catena((s*2.18,1.7,.9),(s*1.2,.15,.6),16,.11,.2))
        A(P,sf((0,2.65,.90),(.50,.50,.20),16,10),'gemma',False); A(P,tr((0,2.65,.95),.52,.07,'z',26,7),'acciaio2'); [A(P,t([(math.cos(a)*.52,2.65+math.sin(a)*.52,.95),(math.cos(a)*1.0,2.65+math.sin(a)*.9,.70)],[.05],7),'acciaio2') for a in np.linspace(0,TAU,7)[:-1]]
        pal.update(lana=0x4e464e,pelo=0x2e2a32)
    else:
        A(P,massa([((-.45,3.0,0),(.85,.95,.75)),((.50,3.1,0),(.80,.85,.75)),((0,2.2,.05),(.75,.85,.65)),((.1,1.6,.1),(.35,.5,.35))],.08,4200,3,.03),'stoffa'); [A(P,t(L,[r,r*.95,r*.8],12,22),'stoffa3') for L,r in (([(-.3,3.7,0),(-.5,4.4,-.1),(-1.1,4.8,-.2)],.28),([(.3,3.8,-.1),(.5,4.6,-.1),(.2,5.1,-.2)],.30),([(.8,3.6,0),(1.4,4.1,.0),(1.7,4.8,-.1)],.22))]; [A(P,tr(c,r,.06,'y',20,6),'oro') for c,r in (((-1.1,4.8,-.2),.26),((.2,5.1,-.2),.28),((1.7,4.8,-.1),.22))]
        for L in ([(-.9,3.5,.55),(-.5,3.0,.78),(-.6,2.4,.66),(-.2,1.8,.56)],[(.3,3.8,.6),(.4,3.2,.80),(.1,2.6,.80),(.2,2.0,.62)],[(1.1,3.4,.45),(.8,2.9,.68),(.6,2.4,.62)]): A(P,t(L,[.07,.09,.04],7,18),'gemma',False)
        A(P,tr((0,2.75,0),1.25,.11,'y',36,8,sz=.78),'acciaio2'); bull(P,[(math.sin(a)*1.34,2.75,math.cos(a)*1.34*.78) for a in np.linspace(0,TAU,17)[:-1]],.07); [A(P,t([(x*1.25,2.75,z),(x*1.1,1.6,z*1.0),(x*.7,.8,z*.8)],[.09,.08,.08],8,14),'acciaio2') for x in (-1,1) for z in (-.3,.4)]; occhi(P,(0,3.0,.80),.36,.22); [A(P,mv(sc((0,0,0),(.55,.12,.16),.03),eu(0,0,s*.4),(s*.38,3.34,.86)),'acciaio2') for s in (-1,1)]; A(P,sf((0,2.32,.66),(.42,.18,.16),14,9),'scuro',False); denti(P,(0,2.46,.36),.46,7,.22,.06,1.7); denti(P,(0,2.18,.36),.44,6,.18,.06,1.5,-1)
        A(P,to([(.9,0),(1.2,.10),(1.25,.40),(.9,.85),(.5,.95)],30),'acciaio2'); [A(P,mv(ingr(16,r,.14,.3),eu(0,q),c),'oro') for r,c,q in ((.7,(-1.2,.75,.55),.3),(.5,(1.25,.6,.6),-.3))]; [fumaiolo(P,(s*1.05,.7,-.75),.20,1.7,inc=-s*.1) for s in (-1,1)]
        for s in (-1,1): [(A(P,t([(s*1.2,2.75-.5*k,-.1),(s*2.1,3.3-1.1*k,.0),(s*2.5,2.4-1.0*k,.6),(s*2.2,1.9-.9*k,1.3)],[.14,.13,.12,.10],10,26,bugna=lambda u,a:1+.08*math.sin(u*90)),'acciaio'),trivella(P,(s*2.2,1.9-.9*k,1.35),eu(.3,-s*.25,0),.55,.17) if k else mano_g(P,(s*2.2,1.8,1.4),s,.24)) for k in range(2)]
        pal.update(stoffa=0x8a1f2a,stoffa3=0xa83a34,gemma=0xffa03a)
    return P,pal,None
GUARD=dict(crogiolo=g_crogiolo,loco=g_loco,talpa=g_talpa,corazzata=g_corazzata,dionea=g_dionea,bobina=g_bobina,cucu=g_cucu,manichino=g_manichino,finale=g_finale)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or GUARD:
        for v in range(3):
            try: r=GUARD[n](v); print(n,v,salva(f'g_{n}{v}',*r[:3],scala=r[3] if len(r)>3 else 1.))
            except Exception as e: print('ERR',n,v,repr(e)); traceback.print_exc(limit=-3)
