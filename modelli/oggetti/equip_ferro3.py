# Seconda metà dei completi della Torre di Ferro (epici, leggendari, mitici, divini). Si legge da equip_ferro2.py
def anello_q(P,M,c,R_,r,slot,q,ol=False,n=40): P.add(muovi(toro((0,0,0),R_,r*M.k,'y',n,6),euler(*q),c),slot,ol=ol,osso=M.osso)
def centro(M): return V3(0,1.90,TC[2]) if M.e else V3(0,.030,0)
def scosse(P,M,A,h,slot='gemma',y=.03):
    for i,a in enumerate(A): 
        l=h*(1 if i%2==0 else .68); n=M.n(a); tg=np.cross((0,1,0),n); p=M.p(a,y,.0); P.add(tubo([p,p+(V3(0,.30,0)*l+n*.10*l+tg*.16*l),p+(V3(0,.45,0)*l+n*.12*l-tg*.10*l),p+(V3(0,.80,0)*l+n*.20*l+tg*.10*l),p+(V3(0,1.,0)*l+n*.18*l)],[.0115*M.k,.010*M.k,.009*M.k,.006*M.k,.001],5,5),slot,osso=M.osso)
# ================================================================ EPICI
@tema('trivella')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.005+.006*((a*2.2+u*5)%1)*math.sin(u*PI)); cima(P,M,trivella('acciaio'),.115,-.022)
        else: cerchio(P,'acciaio','oro',.018); metti(P,trivella('acciaio'),euler(-.25),M.p(0,.040,-.010),.075*M.k,M.osso)
        due_lati(P,M,trivella('acciaio'),1.25,.020,.055,.012,euler(PI/2-.9)); M_(P,M,cristallo('gemma'),0,.035 if M.e else -.004,.019,.018)
    def c(P):
        guscio(P,'acciaio',r_spigolo,bordo='oro'); [striscia(P,[(s*q,1.50-.06*k),(s*(q*.35),1.40-.07*k),(0,1.37-.07*k)],.0085,'acciaio2',.030 if q<1 else .02,k=14) for s in (-1,1) for k,q in enumerate((.95,.9,.85,.8))]; cintura(P,'cuoio','oro',orn=(cristallo('gemma'),.022,0)); colletto(P,'acciaio2','oro',.070,.097,.022,.5)
        emblema(P,trivella('acciaio'),.052,1.40,.032,R=euler(0,0,PI)); cupola(P,'acciaio','oro',2,.130,slot2='acciaio2'); in_spalla(P,trivella('acciaio'),.092,.0,euler(0,0,-.75),.0); [in_spalla(P,cristallo('gemma'),.018,-.045,base(V3(.5,.4,s)),.01,s*.062) for s in (-1,1)]
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro',bugna=lambda a,u:.006*((a/TAU*3+u*4)%1),n=26,k=20); gq(P,trivella('acciaio'),euler(0,0,PI)@euler(0,0,-.10),(.100,-.135,0),.062); nocche(P,'acciaio',.0125,punta=.036); polso(P,(-.215,),'oro',.009)
@tema('palombaro')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'chiuso','oro',None,lambda a,u,y:.018+.014*math.sin(min(1,u*1.2)*PI),sp=.012); P.add(toro((0,1.655,-.018),.150,.015,'y',34,8,sz=1.05),'acciaio2',osso=3); P.add(tubo([sul(q,1.835,.016)[0] if abs(q)<.55 else sul(q,1.835-.10*(abs(q)-.55)/.35 if abs(q)<.9 else 1.735,.016)[0] for q in np.linspace(-.9,.9,20)],[.012],7,20),'acciaio2',osso=3)
            due_lati(P,M,oblo_(1.,'gemma','acciaio2'),1.45,.0,.044,.018); metti(P,oblo_(1.,'gemma','acciaio2'),euler(-1.0),(0,1.965,TC[2]+.075),.036,3); P.add(tubo([(0,1.975,TC[2]-.08),(0,2.03,TC[2]-.11),(.05,2.05,TC[2]-.16),(.11,1.98,TC[2]-.19),(.10,1.86,TC[2]-.19)],[.017],9,16,bugna=lambda u,a:1+.12*math.sin(u*70)),'cuoio',osso=3)
        else: cerchio(P,'oro','acciaio2',.022); borchie_f(P,M,12); M_(P,M,oblo_(1.,'gemma','acciaio2'),0,.012,.034,.014); due_lati(P,M,oblo_(1.,'gemma','acciaio2'),1.2,.006,.026,.014)
        due_lati(P,M,volantino('stoffa'),2.35,.02,.028,.026)
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.016+.005*math.sin(a*4+y*24),bordo='cuoio',ncol=60); P.add(tornio([(.205,-.10),(.212,-.085),(.185,-.02),(.130,.030),(.112,.060),(.104,.062)],40,c=(0,1.545,-.005),sz=.92,tappi=False),'oro',osso={2:.8,1:.2}); [P.add(sfera((math.sin(a)*.200,1.478,-.005+math.cos(a)*.185),.0115,8,5),'acciaio2',ol=False,osso={2:.8,1:.2}) for a in giro(14,.2)]; P.add(toro((0,1.605,-.005),.110,.012,'y',30,7,sz=.95),'acciaio2',osso={2:.9,1:.1})
        cintura(P,'cuoio','oro',h=.026); [P.add(muovi(scatola((0,0,0),(.052,.072,.034),.010),base(nb(a,1.085)),sulb(a,1.085,.026)),'acciaio2',osso=osso_busto) for a in (.55,-.55,1.25,-1.25)]; emblema(P,ancora('oro'),.050,1.32,.028); striscia(P,[(.95,1.42),(.90,1.25),(.70,1.12)],.014,'cuoio',.026); manica_l(P,'stoffa','cuoio',.124); cupola(P,'oro','acciaio2',1,.122)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio','oro':'cuoio'}); manica(P,'stoffa','cuoio',bugna=lambda a,u:.010+.004*math.sin(u*16+a*2)); g2(P,tornio([(.070,-.262),(.080,-.256),(.080,-.222),(.072,-.216)],22,tappi=False),'oro'); [g2(P,sfera((math.sin(a)*.082,-.239,math.cos(a)*.082),.0075,7,5),'acciaio2',ol=False) for a in giro(10)]; lungo(P,ancora('oro'),-.12,.034,.016)
@tema('artigliere')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.006); costola(P,'oro',r=.008); visiera(P,'cuoio',1.836,.180,.104,.060,.40); [P.add(tubo([sul(q,1.835,.004)[0] for q in np.linspace(PI-1.1,PI+1.1,14)]+[],[.016],8,14,flat=.6),'acciaio2',osso=3)]; P.add(tornio([(.044,-.012),(.046,.0),(.020,.018),(.017,.060),(.008,.085),(.001,.150)],14,c=(0,1.980,TC[2])),'oro',osso=3); cinghia(P,'cuoio')
        else: cerchio(P,'acciaio','oro',.020); [P.add(tornio([(.022,-.005),(.012,.02),(.009,.05),(.001,.105)],12,c=M.p(a,.018,-.006)),'oro') for a in (0,)]
        M_(P,M,due_ali(4,'oro','oro'),0,.045 if M.e else .006,.052,.018); M_(P,M,Q1(sfera((0,0,0),(.5,.5,.4),10,7),'gemma',False),0,.045 if M.e else .006,.030,.024); due_lati(P,M,cannone(1.2),1.55,.045 if M.e else .025,.030,.016,euler(0,-PI/2+.25))
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.006,bordo='oro'); P.add(tubo([sulb(a,1.50,.010) for a in np.linspace(0,TAU,40,endpoint=False)],[.008],6,40,chiuso=True),'stoffa',osso=osso_busto)
        G=[[sulb(a,lerp(1.16,1.475,v),.018+.012*math.cos(a*.9)*math.sin(v*PI)) for a in np.linspace(-1.05,1.05,19)] for v in np.linspace(0,1,9)]; G=np.array(G); W,F=griglia(G); m=len(W); P.add((np.vstack([W,W*V3(.93,1,.93)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'acciaio',osso=osso_busto); P.add(tubo([*G[0],*G[1:,-1],*G[-1][::-1][1:],*G[1:-1,0][::-1]],[.008],6,chiuso=True,k=18+1+8+18+7),'oro',osso=osso_busto); emblema(P,cannone(1.1),.034,1.37,.032,a=-.0,R=euler(0,0,0)); emblema(P,Q1(stella((0,0,0),1.,.5,8,.15),'oro'),.056,1.37,.030)
        for i,q in enumerate(np.linspace(.04,.96,11)): a=lerp(.85,-1.05,q); y=lerp(1.44,1.14,q); P.add(tubo([sulb(a,y,.046)+V3(0,-.020,0),sulb(a,y,.048)+V3(0,.010,0),sulb(a,y,.048)+V3(0,.030,0)],[.0095,.0095,.002],7,5),'oro' ,osso=osso_busto)
        striscia(P,[(1.0,1.50),(.85,1.44),(-.1,1.29),(-1.05,1.14)],.016,'cuoio',.030); cintura(P,'cuoio','oro'); cupola(P,'acciaio','oro',2,.130,slot2='acciaio2'); in_spalla(P,cannone(1.6),.040,.030,euler(-.10),-.015,-.010)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'acciaio2','oro':'oro'}); manica(P,'acciaio','oro'); [g2(P,tubo([(math.sin(a)*.088,-.14,math.cos(a)*.088),(math.sin(a)*.091,-.075,math.cos(a)*.091),(math.sin(a)*.089,-.050,math.cos(a)*.089)],[.0105,.0105,.002],7,5),'oro') for a in np.linspace(.35,2.8,8)]; polso(P,(-.115,),'cuoio',.0125); lungo(P,Q1(stella((0,0,0),1,.5,8,.3),'stoffa'),-.200,.026,.010); nocche(P,'acciaio',.0125)
@tema('serra')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.003); [costola(P,'oro',q,q+PI,r=.0065,y0=1.84) for q in (0,PI/3,2*PI/3)]
        else: cerchio(P,'acciaio2','oro',.014)
        if M.e: P.add(tornio([(.086,0),(.094,.012),(.086,.062),(.052,.098),(.004,.110)],16,c=(0,1.940,TC[2])),'bianco',osso=3); [P.add(tubo([(math.sin(a)*.094,1.952,TC[2]+math.cos(a)*.094),(math.sin(a)*.088,2.002,TC[2]+math.cos(a)*.088),(math.sin(a)*.053,2.040,TC[2]+math.cos(a)*.053),(0,2.054,TC[2])],[.0055],5,8),'oro',osso=3) for a in giro(8)]
        for i in range(13): a=lerp(-2.6,2.6,i/12); metti_w(P,foglia(),base(M.n(a)+V3(0,-.25,0))@euler(0,0,PI+(.35 if i%2 else -.35)),M.p(a,.030+.012*(i%2),.016),.062*M.k,'stoffa2' if i%2 else 'acciaio2',M.osso)
        for a,s in ((.55,.036),(-.85,.030),(1.7,.032),(-2.1,.030)): metti(P,rosa(),base(M.n(a)+V3(0,.25,0)),M.p(a,.034,.024),s*M.k,M.osso)
        for s in (-1,1): P.add(tubo([M.p(s*.9,.04,.01),M.p(s*1.05,.11,.045),M.p(s*.8,.17,.05),M.p(s*.85,.155,.075)],[.009*M.k,.007*M.k,.005*M.k,.003],7,14),'stoffa2',osso=M.osso)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004,bordo='oro'); [P.add(tubo([sulb(a+.12*math.sin(v*PI),lerp(1.07,1.52,v),.009) for v in np.linspace(0,1,10)],[.0055],5,12),'oro',osso=osso_busto) for a in giro(10,.31)]; anelli(P,(1.22,1.36),'oro',.0055,.009)
        for s in (-1,1):
            Q=[sulb(s*(.15+.75*q+.25*math.sin(q*9)),lerp(1.09,1.50,q),.022) for q in np.linspace(0,1,14)]; P.add(tubo(Q,[.011,.009,.005],7,26),'stoffa2',osso=osso_busto)
            for i in range(7): q=.1+.13*i; a=s*(.15+.75*q+.25*math.sin(q*9)); y=lerp(1.09,1.50,q); P.add(muovi(foglia(),base(nb(a,y)+V3(0,-.15,0))@euler(0,0,PI+s*(1.1 if i%2 else -1.1)),sulb(a,y,.030),.050),'stoffa2' if i%2 else 'acciaio2',osso=osso_busto)
        emblema(P,rosa(),.052,1.39,.026); emblema(P,rosa(),.034,1.27,.026,a=.42); cintura(P,'acciaio2','oro',orn=(rosa(),.026,0)); cupola(P,'acciaio','oro',1,.126)
        for i in range(7): a=TAU*i/7; spalla(P,muovi(foglia(),base(V3(math.sin(a),.55,math.cos(a)))@euler(0,0,PI*0),V3(math.sin(a)*.118,-.028,math.cos(a)*.118),.085),'stoffa2' if i%2 else 'acciaio2')
        in_spalla(P,rosa(),.046,.004,base(NAP),-.01)
    def g(P):
        mano(P,1,{'stoffa':'stoffa2'}); manica(P,'acciaio','oro'); [g2(P,tubo([(math.sin(s+q*TAU*1.3)*lerp(.068,.090,q),lerp(-.24,-.03,q),math.cos(s+q*TAU*1.3)*lerp(.068,.090,q)) for q in np.linspace(0,1,16)],[.0080],6,30),'stoffa2') for s in (0,PI)]; [g2(P,muovi(foglia(),base(V3(math.sin(a),.2,math.cos(a)))@euler(0,0,.8*(-1)**i),(math.sin(a)*.094,y,math.cos(a)*.094),.048),'stoffa2' if i%2 else 'acciaio2') for i,(a,y) in enumerate(((1.2,-.05),(2.0,-.09),(1.4,-.14),(2.4,-.18),(.6,-.11),(3.2,-.06)))]; lungo(P,rosa(),-.095,.034,.014); nocche(P,'osso',.008,punta=.030)
@tema('veleno')
class _:
    def e(P,M):
        if M.e: calotta(P,'cappuccio','stoffa2','cuoio',lambda a,u,y:.010+.006*math.sin(a*5+1)*u+.016*sm(abs(a),2.1,3.1)*math.sin(u*PI)); tesa(P,1.62,'cuoio',1.872,.004,.02,'cuoio2'); P.add(tornio([(.128,0),(.130,.030),(.124,.034)],30,c=(0,1.874,TC[2]),sz=1.1,tappi=False),'oro',osso=3)
        else: cerchio(P,'cuoio','oro',.018)
        # becco con le lenti e due fiale
        z=.014; b=M.p(0,-.055 if M.e else -.020,z); k=M.k; P.add(tubo([b+V3(0,.012,-.022)*k,b+V3(0,.006,.045)*k,b+V3(0,-.020,.110)*k,b+V3(0,-.062,.160)*k],[.040*k,.032*k,.020*k,.002],11,14),'osso',osso=M.osso); [P.add(toro((0,0,0),1,.14,'z',16,5),'cuoio') if 0 else metti(P,oblo_(1.,'gemma','oro'),base(M.n(s*.36)),M.p(s*.36,-.018 if M.e else .004,.012),.030*k,M.osso) for s in (-1,1)]; [P.add(tubo([b+V3(s*.033,.0,.02)*k,b+V3(s*.026,-.012,.072)*k,b+V3(s*.012,-.040,.130)*k],[.004*k],5,8),'cuoio2',ol=False,osso=M.osso) for s in (-1,1)]
        due_lati(P,M,fiala('gemma'),1.55,.040 if M.e else .014,.036,.026)
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.008+.007*abs(math.sin(a*6))*(1-u),bordo='cuoio',ncol=64,scollo=1.53); colletto(P,'stoffa2','oro',.085,.104,.030,.35); cintura(P,'cuoio','oro',h=.024); tracolla(P,'cuoio',.020,.016)
        for q in (.14,.36,.58,.80): a,y=lerp(.62,-.72,q),lerp(1.475,1.175,q); emblema(P,fiala('gemma' if q!=.36 else 'acciaio'),.030,y,.034,R=euler(0,0,.35),a=a)
        for k in range(3): P.add(tubo([sulb(-.95,1.10,.03)+V3(0,0,.0),sulb(-.95+.1*k,1.06,.05)],[.006],5,3),'cuoio2',osso=osso_busto)
        manica_l(P,'stoffa2','cuoio',.122,-.14); cupola(P,'cuoio','oro',1,.124); in_spalla(P,fiala('gemma'),.044,.022,euler(0,0,-.35),-.012,.028); in_spalla(P,fiala('gemma'),.034,.010,euler(0,0,-.75),.010,-.030)
    def g(P): mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'cuoio','oro',svaso=.02); [gq(P,fiala('gemma'),None,(math.sin(a)*.092,-.115,math.cos(a)*.092),.032) for a in (1.57,.85,2.3)]; polso(P,(-.135,-.095),'cuoio2',.011); g2(P,tubo([(.085,-.15,0),(.072,-.22,.02),(.058,-.30,.016)],[.0055],6,9),'gemma',ol=False); nocche(P,'osso',.008,punta=.032)
# ================================================================ LEGGENDARI
@tema('dinamo')
class _:
    def e(P,M):
        if M.e: calotta(P,'chiuso','acciaio','oro',lambda a,u,y:.005); costola(P,'oro',PI/2,-PI/2,r=.010)
        else: cerchio(P,'acciaio','oro',.018)
        for s in (-1,1): metti(P,bobina('oro'),euler(0,0,-s*.55),M.p(s*1.25,.085 if M.e else .050,.018),.058*M.k,M.osso); P.add(sfera(M.p(s*1.25,.085 if M.e else .05,.018)+euler(0,0,-s*.55)@V3(0,.082,0)*M.k,.022*M.k,10,7),'gemma',ol=False,osso=M.osso)
        a=M.p(1.25,.085 if M.e else .050,.018)+euler(0,0,-.55)@V3(0,.095,0)*M.k; b=a*V3(-1,1,1); R=random.Random(5); P.add(tubo([lerp(a,b,q)+V3(0,.05*math.sin(q*PI)+(R.random()-.5)*.045*(0<q<1),(R.random()-.5)*.04) for q in np.linspace(0,1,10)],[.0055*M.k],5,10),'gemma',ol=False,osso=M.osso); P.add(tubo([lerp(a,b,q)+V3(0,.09*math.sin(q*PI)+(R.random()-.5)*.05*(0<q<1),(R.random()-.5)*.05) for q in np.linspace(0,1,9)],[.0038*M.k],5,9),'gemma',ol=False,osso=M.osso); M_(P,M,saetta('gemma'),0,.030 if M.e else .002,.026,.020)
    def c(P):
        guscio(P,'acciaio',r_muscoli,bordo='oro',ncol=60,nr=26); cintura(P,'cuoio','oro'); colletto(P,'acciaio','oro',.065,.097,.020,.5)
        Q=Pezzo('d'); Q.add(tornio([(.30,-.1),(1.0,-.1),(1.08,.02),(1.0,.14),(.92,.14),(.88,.02),(.30,.02)],26,asse='z',tappi=False),'oro'); [Q.add(muovi(tubo([(0,.40,.10),(0,.84,.10)],[.14,.11],8,3),euler(0,0,a)),'acciaio2') for a in giro(8)]; Q.add(sfera((0,0,.08),(.34,.34,.22),12,8),'gemma',ol=False); emblema(P,Q,.072,1.375,.022)
        for s in (-1,1): [P.add(tubo([sulb(s*(.30+.02*k),1.36-.03*k,.030),sulb(s*(.8+.05*k),1.30-.045*k,.028),sulb(s*(1.6),1.22-.05*k,.018),sulb(s*2.6,1.24-.05*k,.018)],[.0085],7,18),['oro','cuoio','oro'][k],osso=osso_busto) for k in range(3)]
        cupola(P,'acciaio','oro',2,.130,slot2='acciaio2'); in_spalla(P,bobina('oro'),.062,.040,euler(0,0,-.45),-.01); in_spalla(P,Q1(sfera((0,0,0),(1,1,1),12,8),'gemma',False),.026,.108,None,.022); in_spalla(P,Q1(toro((0,0,0),1,.14,'y',18,6),'oro'),.034,.104,euler(0,0,-.45),.020)
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro'); [g2(P,toro((0,y,0),lerp(.085,.061,(-.015-y)/.24)+.008,.0095,'y',22,6),'oro' if i%2==0 else 'acciaio2',ol=i%2==0) for i,y in enumerate(np.linspace(-.185,-.075,7))]; [g2(P,sfera((.098,y,0),.013,9,6),'gemma',ol=False) for y in (-.215,-.045)]; R=random.Random(1); g2(P,tubo([(.100+.018*(R.random()-.3),lerp(-.045,-.215,q),(R.random()-.5)*.035) for q in np.linspace(0,1,9)],[.0040],5,9),'gemma',ol=False); nocche(P,'oro',.0125)
@tema('orologio')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003+.003*abs(math.sin(a*6))); costola(P,'oro',r=.008)
        else: cerchio(P,'acciaio','oro',.016)
        Q=Pezzo('q'); Q.add(tornio([(0,.02),(.90,.02),(.98,-.05)],30,asse='z'),'bianco'); Q.add(toro((0,0,0),1.,.10,'z',32,7),'oro'); [Q.add(muovi(scatola((0,.78,.05),(.06 if i%3 else .10,.17 if i%3 else .24,.05),.01,1),euler(0,0,TAU*i/12)),'acciaio2',ol=False) for i in range(12)]; [Q.add(muovi(piastra([(0,l),(-w,l*.62),(-w*.4,-.14),(w*.4,-.14),(w,l*.62)],.05,.0,'xy'),euler(0,0,-a),(0,0,.09)),'gemma',ol=False) for a,l,w in ((.50,.72,.07),(-.95,.48,.09))]; Q.add(sfera((0,0,.11),.10,9,6),'oro')
        metti(P,Q,euler(-.12),(0,1.990,TC[2]-.060) if M.e else (0,.125,-.085),.112 if M.e else .115,M.osso); due_lati(P,M,ruota('oro',12,.55,'gemma'),1.15,.025 if M.e else .012,.042,.018); due_lati(P,M,Q1(stella((0,0,0),1.,.18,4,.2),'oro'),.62,.030 if M.e else .010,.032,.016)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.006+.008*math.sin(min(1,u*1.2)*PI)*max(0,math.cos(a*.6)),bordo='oro'); cintura(P,'cuoio','oro',orn=(ruota('oro',12,.55,'gemma'),.026,0)); colletto(P,'acciaio','oro',.070,.097,.022,.5)
        # sportello aperto sugli ingranaggi
        emblema(P,Q1(tornio([(0,.0),(.98,.0),(1.0,-.1)],30,asse='z'),'acciaio2'),.092,1.35,.018); emblema(P,Q1(toro((0,0,.04),1.,.10,'z',32,7),'oro'),.092,1.35,.018)
        for dx,dy,s,q in ((-.40,.36,.46,0),(.34,.18,.40,1),(-.22,-.40,.36,1),(.38,-.46,.28,0)): Z=Pezzo('z'); Z.copia(ruota('oro' if q==0 else 'acciaio',12-2*q,.55,'gemma'),lambda p:muovi(p,None,(dx,dy,.10+.05*q),s)); emblema(P,Z,.092,1.35,.018)
        P.add(tubo([sulb(.20,1.265,.034),sulb(.34,1.17,.030),sulb(.46,1.12,.026)],[.0045],5,9),'oro',osso=osso_busto); cupola(P,'acciaio','oro',2,.130); in_spalla(P,orologio(),.056,.010,base(V3(.55,.9,.35)),-.004,.012)
    def g(P): mano(P,1,{'stoffa':'cuoio'}); manica(P,'acciaio','oro',bugna=lambda a,u:.004*abs(math.sin(a*6)),n=24); lungo(P,orologio(),-.115,.036,.012); polso(P,(-.205,-.185),'oro',.006); nocche(P,'oro',.012); [g2(P,muovi(piastra([(0,1.4),(-.22,.8),(-.10,-.3),(.10,-.3),(.22,.8)],.16,.03,'xy'),base(V3(math.sin(a),0,math.cos(a))),(math.sin(a)*.090,-.055,math.cos(a)*.090),.034),'oro') for a in (.2,2.9)]
@tema('corvomec')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.004)
        else: cerchio(P,'acciaio','oro',.015)
        k=M.k; b=M.p(0,.020 if M.e else .004,.006); P.add(tubo([b+V3(0,.022,-.02)*k,b+V3(0,.018,.045)*k,b+V3(0,-.004,.105)*k,b+V3(0,-.048,.145)*k],[.034*k,.028*k,.018*k,.002],9,14),'oro',osso=M.osso); P.add(tubo([b+V3(0,-.012,-.005)*k,b+V3(0,-.018,.045)*k,b+V3(0,-.040,.090)*k],[.022*k,.016*k,.002],8,8),'acciaio2',osso=M.osso)
        for s in (-1,1): metti(P,oblo_(1.,'gemma','oro'),base(M.n(s*.52)+V3(0,.1,0)),M.p(s*.52,.046 if M.e else .024,.012),.030*k,M.osso)
        for s in (-1,1):
            for i in range(6): a=s*(.95+.24*i); c=M.p(a,.035,.004); d=M.n(a)*.55+V3(0,.75-.10*i,-.75); d/=np.linalg.norm(d); W,F=lama([(0,0),(0,.5),(0,1)],[.10,.14,.0],[.10,.14,.0],[.05,.04,.01],6,'rombo'); W=np.c_[W[:,2],W[:,1],W[:,0]]; y_=d; z_=np.cross(M.n(a),y_); z_/=np.linalg.norm(z_); x_=np.cross(y_,z_); P.add(muovi((W,[f[::-1] for f in F]),np.c_[z_,y_,np.cross(z_,y_)],c,(.145-.010*i)*k),'acciaio2' if i%2 else 'acciaio',osso=M.osso); P.add(sfera(c,.0085*k,7,5),'oro',ol=False,osso=M.osso)
    def c(P):
        guscio(P,'acciaio',r_scaglie(16,10,.013),bordo='oro',ncol=64,nr=32); cintura(P,'cuoio','oro'); 
        for k in range(3):
            for s in (-1,1): [P.add(muovi(foglia(),base(nb(s*a,1.49-.052*k))@euler(0,0,PI+s*.35),sulb(s*a,1.475-.052*k,.022+.003*k),.085),'acciaio2' if (k+i)%2 else 'stoffa',osso=osso_busto) for i,a in enumerate((.18,.48,.80))]
        emblema(P,oblo_(1.,'gemma','oro'),.036,1.36,.034); colletto(P,'acciaio2','oro',.080,.098,.028,.6); in_spalla(P,ala(7,1.,1.1,'acciaio','oro',2),.235,.0,euler(0,0,-1.0)@euler(0,PI/2,0)@euler(.35),-.03,-.02); cupola(P,'acciaio2','oro',1,.128); in_spalla(P,ruota('oro',12,.55,'gemma'),.044,.006,base(NAP),-.006)
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro'); [piuma_g(P,a,y,l,'acciaio2' if i%2 else 'acciaio') for i,(a,y,l) in enumerate([(PI/2+q,yy,ll) for yy,ll in ((-.19,.12),(-.12,.13),(-.06,.14)) for q in (-.6,0,.6)])]; lungo(P,ruota('oro',12,.55,'gemma'),-.205,.026,.012); nocche(P,'oro',.010,punta=.048)
@tema('ammiraglio')
class _:
    def e(P,M):
        if M.e:
            calotta(P,'corto','stoffa',None,lambda a,u,y:.002); G=[]   # bicorno di traverso
            for v in np.linspace(0,1,7): G.append([(x*.235*(1-.05*v),1.835+.018*abs(x)**2+(.020+.150*(1-abs(x)**1.7))*v,TC[2]+.150*(1-.55*abs(x)**2)-.045*v) for x in np.linspace(-1,1,21)])
            G=np.array(G); Z=G.copy(); Z[:,:,2]=2*TC[2]-G[:,:,2]
            for H,f in ((G,1),(Z,-1)): W,F=griglia(H); F=[q[::f] for q in F]; m=len(W); P.add((np.vstack([W,W-V3(0,0,.012*f)]),F+[tuple(i+m for i in q[::-1]) for q in F]),'stoffa',osso=3); P.add(tubo(H[-1],[.0085],6,21),'oro',osso=3); P.add(tubo(H[0],[.0065],6,21),'oro',osso=3)
            p=V3(0,1.925,TC[2]+.128)
        else: cerchio(P,'stoffa','oro',.022); [P.add(piastra([(s*.02,0),(s*.11,.005),(s*.085,.075),(s*.0,.085)][::-s],.016,.005,'xy'),'stoffa') for s in (-1,1)]; [P.p.__setitem__(-1-i,(P.p[-1-i][0]+V3(0,.010,.118),*P.p[-1-i][1:])) for i in range(2)]; P.add(tubo([(-.11,.012,.130),(0,.095,.130),(.11,.012,.130)],[.0065],6,12),'oro'); p=V3(0,.045,.136)
        metti(P,ancora('oro'),None,p+V3(0,0,.004),.040,M.osso); P.add(sfera(p+V3(0,0,.004),.011,9,6),'gemma',ol=False,osso=M.osso)
        for i in range(7): a=lerp(-.55,.55,i/6); c=p+V3(0,.065,-.03); ciuffo(P,c,V3(math.sin(a),1.0,-.35),.105*M.k,.018,'bianco'); P.p[-1]=(*P.p[-1][:4],M.osso,40)
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.008+.012*max(0,1-abs(a)/.9)*math.sin(u*PI),bordo='oro',scollo=1.53,ncol=56); colletto(P,'stoffa2','oro',.072,.099,.016,.32); cintura(P,'bianco','oro',h=.026)
        for s in (-1,1): striscia(P,[(s*.15,1.50),(s*.33,1.38),(s*.36,1.24),(s*.28,1.12)],.0075,'oro',.020,k=20); bottoni(P,s*.23,(1.42,1.35,1.28,1.21,1.14),.0105)
        for k in range(5): [striscia(P,[(s*.22,1.42-.07*k),(s*.10,1.412-.07*k),(0,1.416-.07*k)],.0055,'oro',.022,k=8) for s in (-1,1)]
        striscia(P,[(-.85,1.535),(-.35,1.42),(.15,1.28),(.65,1.12)],.021,'stoffa2',.026); striscia(P,[(-.85,1.535),(-.35,1.42),(.15,1.28),(.65,1.12)],.008,'oro',.044)
        for a,y,q in ((.50,1.42,'gemma'),(.68,1.40,'oro'),(.50,1.345,'oro')): emblema(P,Q1(stella((0,0,0),1,.45,5,.3),q),.026,y,.022,a=a)
        manica_l(P,'stoffa','oro',.120,-.14); spalline(P,'oro','oro',.122,30); in_spalla(P,ancora('bianco'),.036,.034,base(V3(.35,.9,.25)),-.010); spalla(P,toro((0,.052,0),.100,.0105,'y',24,6),'bianco',ol=False)
    def g(P): mano(P,0,{'acciaio':'bianco','acciaio2':'lana','oro':'bianco','cuoio':'bianco','cuoio2':'lana'}); manica(P,'stoffa','oro'); paramano(P,'stoffa2','oro',-.140,.108); [g2(P,toro((0,y,0),.100+.4*(y+.06)*.2,.006,'y',22,5),'oro') for y in (-.085,-.068)]; lungo(P,ancora('oro'),-.185,.030,.010); [g2(P,sfera((.108*math.sin(a),-.058,.108*math.cos(a)),.0095,8,5),'oro') for a in (1.2,1.57,1.94)]
@tema('tempesta')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.005*abs(math.sin(a*4))*math.sin(u*PI))
        else: cerchio(P,'acciaio','oro',.015)
        scosse(P,M,np.linspace(-1.9,1.9,11),.175,'gemma',.02); M_(P,M,Q1(sfera((0,0,0),(1,1,1),14,9),'gemma',False),0,.050 if M.e else .020,.024,.024); M_(P,M,Q1(toro((0,0,0),1.25,.16,'z',22,6),'oro'),0,.050 if M.e else .020,.024,.022); due_lati(P,M,isolatore(2),1.45,.0,.040,.026)
    def c(P):
        guscio(P,'acciaio',r_spigolo,bordo='oro'); cintura(P,'cuoio','oro'); colletto(P,'acciaio','oro',.085,.097,.030,.55)
        emblema(P,Q1(sfera((0,0,.15),(1,1,.8),18,11),'gemma',False),.052,1.37,.026); emblema(P,Q1(toro((0,0,.05),1.12,.14,'z',26,7),'oro'),.052,1.37,.026); R=random.Random(9)
        for i,(a1,y1) in enumerate(((.95,1.50),(-.95,1.50),(.80,1.14),(-.80,1.14),(1.25,1.32),(-1.25,1.32),(0,1.12))): P.add(tubo([sulb(lerp(0,a1,q)+(R.random()-.5)*.14*(0<q<1),lerp(1.37,y1,q)+(R.random()-.5)*.045*(0<q<1),.030) for q in np.linspace(.12,1,8)],[.0085,.006,.002],5,8),'gemma',osso=osso_busto,ol=False)
        cupola(P,'acciaio','oro',2,.130,slot2='acciaio2'); [in_spalla(P,saetta('gemma'),.074,.052,euler(0,q,0)@euler(0,0,-.35),d,z) for q,d,z in ((.0,.01,.03),(.9,-.02,-.045),(1.9,.03,-.01))]
    def g(P):
        mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro',svaso=.025); R=random.Random(4)
        for a in (.6,1.57,2.5): g2(P,tubo([(math.sin(a+(R.random()-.5)*.35)*lerp(.094,.074,q),lerp(-.03,-.235,q),math.cos(a+(R.random()-.5)*.35)*lerp(.094,.074,q)) for q in np.linspace(0,1,8)],[.0065,.005],5,8),'gemma',ol=False)
        lungo(P,Q1(sfera((0,0,.1),1,14,9),'gemma',False),-.12,.026,.012); lungo(P,Q1(toro((0,0,0),1.2,.2,'z',20,6),'oro'),-.12,.026,.010); nocche(P,'gemma',.0115,punta=.034)
# ================================================================ MITICI
@tema('cristallo')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.016)
        # cupola del palazzo di cristallo
        c=V3(0,1.925,TC[2]) if M.e else V3(0,.026,0); r=.120 if M.e else .125; n=10
        if M.e: P.add(tornio([(r,0),(r*.97,.045),(r*.72,.098),(r*.28,.128),(.003,.132)],n,c=c,sz=1.05),'gemma',osso=M.osso); [P.add(tubo([c+V3(math.sin(a)*r*q*1.02,y,math.cos(a)*r*q*1.05*1.02) for q,y in ((1,0),(.97,.045),(.72,.098),(.28,.128),(0,.134))],[.0065],5,10),'oro',osso=M.osso) for a in giro(n,0)]; P.add(toro(c+V3(0,.045,0),r*.985,.006,'y',n*3,5,sz=1.05),'oro',osso=M.osso); P.add(tubo([c+V3(0,.13,0),c+V3(0,.20,0)],[.007,.004],6,3),'oro',osso=M.osso); P.add(gemma_(c+V3(0,.215,0),(.020,.026,.020),6),'gemma',ol=False,osso=M.osso)
        for i in range(9): a=lerp(-1.75,1.75,i/8); P.add(prisma(M.p(a,.0,.010),V3(0,1,0)+M.n(a)*.45,(.095 if i%2==0 else .062)*M.k,.013*M.k),'gemma' if i%2==0 else 'bianco',osso=M.osso)
        M_(P,M,diamante(),0,.022 if M.e else .004,.030,.022)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004,bordo='oro'); [striscia(P,[(a,1.06),(a*.92,1.30),(a*.80,1.52)],.0075,'oro',.012,k=16) for a in (.38,-.38,.95,-.95,1.6,-1.6)]
        for a,y,l in ((.0,1.22,.085),(.22,1.24,.060),(-.22,1.24,.060),(.65,1.26,.07),(-.65,1.26,.07)): P.add(prisma(sulb(a,y-.05,.016),nb(a,y)*.35+V3(0,1,0),l*1.4,.020),'gemma',osso=osso_busto)
        emblema(P,diamante(),.062,1.415,.026); cintura(P,'cuoio','oro',orn=(diamante(),.022,0)); colletto(P,'gemma','oro',.105,.097,.038,.6); cupola(P,'acciaio','oro',1,.128)
        for q,l in ((-.6,.11),(-.15,.16),(.3,.13),(.75,.09)): in_spalla(P,Q1(prisma(V3(0,0,0),V3(math.sin(q)*.9+.35,1,-.15+.3*math.cos(q*5)),l,.022),'gemma'),1.,-.030,None,q*.050,.03*math.sin(q*7)); 
        in_spalla(P,diamante(),.030,-.018,base(V3(.5,.4,.9)),-.002,.085)
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro',bugna=lambda a,u:.005*abs(math.sin(a*4)),n=24); [g2(P,prisma(V3(.074,y,z),V3(.65,.9,z*5),l,.016),'gemma' if i%2==0 else 'bianco') for i,(y,z,l) in enumerate(((-.19,0,.10),(-.14,.026,.11),(-.13,-.028,.095),(-.075,0,.13)))]; nocche(P,'gemma',.0115,punta=.036); polso(P,(-.215,),'oro',.0085)
@tema('burattinaio')
class _:
    def e(P,M):
        if M.e: calotta(P,'cuffia','stoffa2','oro',lambda a,u,y:.006+.004*math.sin(a*4)*u)
        else: cerchio(P,'stoffa2','oro',.016)
        # croce di manovra sopra la testa, con i fili
        c=V3(0,2.115,TC[2]+.02) if M.e else V3(0,.215,.02); k=M.k; [P.add(muovi(scatola((0,0,0),d,.008,1),euler(0,.35,.0),c),'cuoio',osso=M.osso) for d in ((.26*k,.022,.028),(.030,.022,.20*k))]; [P.add(sfera(c+euler(0,.35,0)@V3(*q),.015*k,9,6),'oro',osso=M.osso) for q in ((.13*k,0,0),(-.13*k,0,0),(0,0,.10*k),(0,0,-.10*k))]; [P.add(tubo([c+euler(0,.35,0)@V3(*q),M.p(a,.03,.01)],[.0032],4,2),'lana',ol=False,osso=M.osso) for q,a in (((.13*k,0,0),1.5),((-.13*k,0,0),-1.5),((0,0,.10*k),.35),((0,0,-.10*k),PI),((.06,0,0),.8),((-.06,0,0),-.8))]
        # maschera alzata e due pon pon
        metti(P,maschera_p(),euler(-.75)@euler(0,0,.10),M.p(.0,.072 if M.e else .048,.020),.078*k,M.osso); [P.add(sfera(M.p(s*1.35,.020,.022),.030*k,12,8),'stoffa',osso=M.osso) for s in (-1,1)]
    def c(P):
        guscio(P,'stoffa',lambda a,y,u:.006,bordo='oro',quale=lambda a,y:'stoffa2' if (int((a+PI)/.42)+int((y-1.0)/.075))%2 else 'stoffa',ncol=60,nr=24); cintura(P,'cuoio','oro')
        for q in range(2): P.add((lambda W,F:(W,F))(*tubo([(math.sin(a)*(.150+.030*q+.020*math.sin(a*11)),1.565-.028*q+.012*math.cos(a*11),-.008+math.cos(a)*(.140+.026*q+.020*math.sin(a*11))) for a in np.linspace(0,TAU,66,endpoint=False)],[.016],6,66,chiuso=True,flat=.5)),'bianco',osso={2:.85,1:.15})
        [P.add(sfera(sulb(0,y,.022),.019,11,7),'bianco',osso=osso_busto) for y in (1.43,1.32,1.21)]; emblema(P,maschera_p(),.046,1.30,.034,a=.62,R=euler(0,0,-.2)); manica_l(P,'stoffa2','oro',.124,-.14); cupola(P,'stoffa','oro',1,.126); in_spalla(P,maschera_p(),.060,.012,base(V3(.55,.55,.8)),.0,.02)
        c=V3(.02,0,0); [P.add(tubo([APICE*V3(s,1,1)+V3(s*.0,.03,-.02),APICE*V3(s,1,1)+V3(s*.03,.17,-.06),APICE*V3(s,1,1)+V3(s*.01,.30,-.08)],[.0032],4,6),'lana',ol=False,osso=OS if s>0 else OS2) for s in (-1,1)]
    def g(P): mano(P,0,{'acciaio':'bianco','acciaio2':'lana','oro':'oro','cuoio':'bianco','cuoio2':'lana'}); manica(P,'stoffa2','oro'); [g2(P,tubo([(math.sin(a)*(.088+.012*math.sin(a*9)),-.245+.010*math.cos(a*9),math.cos(a)*(.088+.012*math.sin(a*9))) for a in giro(48)],[.014],6,48,chiuso=True,flat=.5),'bianco')]; gq(P,Q1(scatola((0,0,0),(2.,.26,.26),.06,1),'cuoio'),euler(0,0,0)@euler(0,PI/2),(.108,-.120,0),.055); gq(P,Q1(scatola((0,0,0),(1.3,.26,.26),.06,1),'cuoio'),euler(0,0,PI/2),(.108,-.120,0),.055); [g2(P,tubo([(.108,-.120+dy,dz),(.065,-.255,dz*.35),(.044,-.385,dz*.30)],[.0030],4,6),'lana',ol=False) for dy,dz in ((0,.050),(0,-.050),(-.03,0))]; nocche(P,'oro',.011)
@tema('altoforno')
class _:
    def e(P,M):
        if M.e: calotta(P,'chiuso','acciaio','acciaio2',lambda a,u,y:.010+.006*(1 if (int(u*9)+int((a+PI)*3))%2 else 0))
        else: cerchio(P,'acciaio2','acciaio',.020)
        for i,(a,h,r) in enumerate(((.55,.150,.024),(-.55,.150,.024),(1.35,.115,.022),(-1.35,.115,.022),(PI,.190,.028))):
            p=M.p(a,.060 if M.e else .010,-.012); k=M.k; P.add(tornio([(r*k,-.03),(r*.86*k,h*.75*k),(r*1.15*k,h*.80*k),(r*1.15*k,h*k),(r*.80*k,h*k),(r*.74*k,h*.8*k)],14,c=p,tappi=False),'acciaio',osso=M.osso); P.add(sfera(p+V3(0,h*.95*k,0),(r*.8*k,r*.35*k,r*.8*k),10,5),'gemma',ol=False,osso=M.osso); metti(P,fiamma(4,i+2,'gemma','oro'),None,p+V3(0,h*.95*k,0),.055*k,M.osso)
        for a in (-.30,0,.30): P.add(muovi(scatola((0,0,0),(.016,.046,.012),.004,1),base(M.n(a)),M.p(a,.028 if M.e else .0,.016),M.k),'gemma',ol=False,osso=M.osso)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.010+.009*(1 if ((y*22)%1)>.14 and (((a+PI)*2.4+.5*(int(y*22)%2))%1)>.10 else 0),bordo='acciaio2',ncol=90,nr=40); cintura(P,'cuoio','oro',h=.026); colletto(P,'acciaio2','oro',.080,.098,.026,.5)
        Q=Pezzo('b'); Q.add(piastra([(-.85,-.85),(.85,-.85),(.85,.15),(.55,.72),(0,.95),(-.55,.72),(-.85,.15)],.30,.08,'xy'),'acciaio2'); Q.add(piastra([(-.62,-.62),(.62,-.62),(.62,.10),(.40,.52),(0,.70),(-.40,.52),(-.62,.10)],.16,.02,'xy'),'gemma',ol=False); Q.p[-1]=(Q.p[-1][0]+V3(0,0,.12),*Q.p[-1][1:]); [Q.add(tubo([(x,-.60,.24),(x,.60-abs(x)*.5,.24)],[.065],6,2),'acciaio2') for x in (-.36,0,.36)]; emblema(P,Q,.098,1.30,.022); [P.add(tubo([sulb(s*.40,1.24,.030),sulb(s*.62,1.18,.030),sulb(s*.66,1.10,.030)],[.013,.011,.014],7,9),'gemma',ol=False,osso=osso_busto) for s in (-1,1)]
        cupola(P,'acciaio2','oro',2,.136,slot2='acciaio'); in_spalla(P,Q1(tornio([(.62,-.6),(.52,.65),(.70,.72),(.70,1.0),(.46,1.0),(.42,.6)],16,tappi=False),'acciaio'),.062,.022,euler(0,0,-.12),-.02); in_spalla(P,fiamma(5,7,'gemma','oro'),.082,.078,None,-.012); [spalla(P,tubo([(math.sin(a)*.132,.0,math.cos(a)*.132),(math.sin(a)*.146,-.055,math.cos(a)*.146)],[.010,.013],7,4),'gemma',ol=False) for a in (.9,1.57,2.3)]
    def g(P): mano(P,2,{'acciaio':'acciaio2','gemma':'gemma'}); manica(P,'acciaio','acciaio2',svaso=.04,bugna=lambda a,u:.007*(1 if (int(u*7)+int(a*2))%2 else 0),n=30,k=22); [g2(P,muovi(scatola((0,0,0),(.011,.075,.012),.003,1),base(V3(math.sin(a),0,math.cos(a))),(math.sin(a)*.091,-.115,math.cos(a)*.091)),'gemma',ol=False) for a in (1.2,1.57,1.94)]; gq(P,fiamma(4,5,'gemma','oro'),euler(0,0,-.35),(.100,-.035,0),.085); nocche(P,'gemma',.0135)
@tema('corazzata')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.006); costola(P,'acciaio2',r=.014)
        else: cerchio(P,'acciaio','oro',.020)
        k=M.k; c=V3(0,1.985,TC[2]-.01) if M.e else V3(0,.050,-.03); P.add(tornio([(.074,-.03),(.080,-.02),(.076,.030),(.058,.046),(.004,.050)],18,c=c),'acciaio2',osso=M.osso); P.add(toro(c+V3(0,-.02,0),.081,.007,'y',26,6),'oro',osso=M.osso)
        for x in (-.028,.028): metti(P,cannone(2.6),euler(-.14),c+V3(x,.012,.045),.040*k,M.osso)
        P.add(tubo([c+V3(0,.045,-.02),c+V3(0,.14,-.02)],[.007,.004],6,3),'oro',osso=M.osso); P.add(piastra([(0,.135),(.075,.115),(0,.085)],.006,.0,'xy'),'stoffa',osso=M.osso); P.p[-1]=(P.p[-1][0]+c+V3(.004,0,-.02),*P.p[-1][1:]); due_lati(P,M,oblo_(1.,'gemma','oro'),1.0,.012,.026,.014); due_lati(P,M,oblo_(1.,'gemma','oro'),1.55,.012,.026,.014)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.012+.022*max(0,1-abs(a)/.7)*sm(u,0,.5),bordo='oro',quale=lambda a,y:'acciaio2' if y<1.22 else 'acciaio'); anelli(P,(1.225,1.47),'oro',.008,.022); rivetti(P,(1.265,1.43),18,'acciaio2',.0075,.022); cintura(P,'cuoio','oro',orn=(ancora('oro'),.032,0)); colletto(P,'acciaio2','oro',.070,.099,.022,.5)
        for a in (.42,-.42,.92,-.92): emblema(P,oblo_(1.,'gemma','oro'),.027,1.345,.024,a=a)
        emblema(P,ancora('oro'),.056,1.365,.044); [P.add(tubo([sulb(s*.30,1.48,.03),sulb(s*.36,1.40,.045),sulb(s*.18,1.31,.052),sulb(0,1.315,.056)],[.0075],6,18,bugna=lambda u,a:1+.35*math.sin(u*95)),'acciaio2',osso=osso_busto) for s in (-1,1)]
        cupola(P,'acciaio','oro',2,.136,slot2='acciaio2'); T=Pezzo('t'); T.add(tornio([(1.1,-.4),(1.15,-.25),(1.02,.35),(.70,.55),(.01,.60)],18),'acciaio2'); T.add(toro((0,-.28,0),1.14,.10,'y',24,6),'oro'); [T.copia(cannone(2.4),lambda p:muovi(p,euler(-.12),(x,.12,.75),.46)) for x in (-.38,.38)]; in_spalla(P,T,.058,.018,euler(0,.0,-.10),-.012)
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro',svaso=.02); [gq(P,cannone(2.2),euler(PI/2)@euler(0,0,0),(.100,-.085,z),.034) for z in (-.022,.022)]; lungo(P,oblo_(1.,'gemma','oro'),-.055,.024,.020); polso(P,(-.205,),'acciaio2',.011); [g2(P,sfera((math.sin(a)*.094,-.035,math.cos(a)*.094),.007,6,4),'acciaio2',ol=False) for a in giro(12)]; nocche(P,'oro',.0135)
@tema('idra')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.004+.006*abs(math.sin(a*7+(round(u*8)%2)*PI/2))*math.sin(u*PI))
        else: cerchio(P,'acciaio','oro',.016)
        k=M.k
        for i,(a,h,l) in enumerate(((0,.150,.10),(.80,.120,.09),(-.80,.120,.09),(1.75,.135,.07),(-1.75,.135,.07))):
            n=M.n(a); t=np.cross((0,1,0),n); p=M.p(a,.055 if M.e else .010,-.016); s=1 if i%2 else -1; q=[p,p+(n*.030+V3(0,h*.45,0)+t*.030*s)*k,p+(n*.010+V3(0,h*.85,0)-t*.020*s)*k,p+(n*.045+V3(0,h,0))*k,p+(n*l+V3(0,h*.88,0))*k]; P.add(tubo(q,[.024*k,.020*k,.017*k,.019*k,.013*k],9,18,bugna=lambda u,b:1+.07*math.sin(u*60)),'acciaio' if i%2==0 else 'acciaio2',osso=M.osso); hd=q[-1]; B=base(n); P.add(muovi(sfera((0,0,0),(.019,.015,.028),11,7),B,hd,k),'acciaio' if i%2==0 else 'acciaio2',osso=M.osso); [P.add(muovi(sfera((e*.012,.010,.008),.0065,7,5),B,hd,k),'gemma',ol=False,osso=M.osso) for e in (-1,1)]; [P.add(muovi(tubo([(e*.009,-.008,.020),(e*.009,-.028,.026)],[.004,.0008],5,3),B,hd,k),'osso',ol=False,osso=M.osso) for e in (-1,1)]; P.add(muovi(piastra([(-.024,.008),(0,.030),(.024,.008),(.018,-.010),(-.018,-.010)],.006,.002,'xy'),B,hd-n*.018*k,k),'stoffa',osso=M.osso)
        gem(P,M,0,.0,.018)
    def c(P):
        guscio(P,'acciaio',r_scaglie(18,13,.011),bordo='oro',ncol=72,nr=38); cintura(P,'cuoio','oro'); Z=Pezzo('z'); Z.p=[(q[0],q[1],SI['oro'] if q[2]==SI['acciaio'] else q[2],*q[3:]) for q in serpe().p]; emblema(P,Z,.100,1.31,.026); G=[sulb(0,y,.012) for y in np.linspace(1.10,1.48,7)]
        for s in (-1,1): P.add(tubo([sulb(s*.5,1.12,.022),sulb(s*.95,1.22,.026),sulb(s*.70,1.34,.028),sulb(s*1.05,1.45,.030),sulb(s*1.35,1.545,.034)],[.010,.018,.021,.020,.017],9,24,bugna=lambda u,a:1+.07*math.sin(u*80)),'acciaio2',osso=osso_busto)
        colletto(P,'stoffa','oro',.110,.097,.045,.7); cupola(P,'acciaio','oro',2,.130,slot2='acciaio2')
        T=Pezzo('t'); [T.add(tubo([(x*.4,-.3,0),(x*1.1,.35,.1),(x*.55,.95,.15),(x*1.2,1.25,.55)],[.30,.25,.20,.16],9,14,bugna=lambda u,a:1+.07*math.sin(u*50)),'acciaio' if x else 'acciaio2') for x in (-.8,0,.8)]; [(T.add(sfera((x*1.2,1.26,.68),(.22,.17,.32),10,7),'acciaio' if x else 'acciaio2'),[T.add(sfera((x*1.2+e*.14,1.36,.78),.075,7,5),'gemma',ol=False) for e in (-1,1)]) for x in (-.8,0,.8)]; in_spalla(P,T,.088,.000,euler(0,.35,-.20),-.014)
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro',bugna=lambda a,u:.005*abs(math.sin(a*6+(round(u*9)%2)*PI/2)),n=30,k=22); gq(P,serpe(),euler(0,PI/2)@euler(0,0,PI),(.094,-.130,0),.085); g2(P,tubo([(math.sin(q*TAU*1.6)*lerp(.072,.092,q),lerp(-.235,-.03,q),math.cos(q*TAU*1.6)*lerp(.072,.092,q)) for q in np.linspace(0,1,18)],[.012,.016,.006],8,34),'acciaio2'); nocche(P,'osso',.010,punta=.046)
# ================================================================ DIVINI
@tema('motore')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.015)
        c=centro(M)+V3(0,.015,0); k=M.k
        for R_,q,s in ((.205,(.35,0,.30),'oro'),(.232,(-.45,0,-.22),'acciaio'),(.258,(.10,0,-.48),'oro')): anello_q(P,M,c,R_,.0075,s,q,True); [P.add(sfera(euler(*q)@V3(math.sin(a)*R_,0,math.cos(a)*R_)+c,.0165*k,10,7),'gemma',ol=False,osso=M.osso) for a in (.5,2.6,4.7)]
        h=c+V3(0,.175 if M.e else .165,0); P.add(sfera(h,.034*k,16,11),'gemma',ol=False,osso=M.osso); [anello_q(P,M,h,.052*k,.0055,s,q,True,26) for s,q in (('oro',(0,0,.5)),('acciaio',(PI/2,.6,0)))]; due_lati(P,M,ruota('oro',12,.6,'gemma'),.95,.012,.036,.018); M_(P,M,cristallo('gemma'),0,.008,.022,.018)
    def c(P):
        guscio(P,'acciaio',r_muscoli,bordo='oro',ncol=60,nr=26); cintura(P,'cuoio','oro',orn=(cristallo('gemma'),.022,0)); colletto(P,'acciaio','oro',.085,.097,.030,.55)
        emblema(P,Q1(sfera((0,0,.18),(.62,.62,.5),18,12),'gemma',False),.070,1.36,.026); [emblema(P,Q1(muovi(toro((0,0,0),R_,.075,'z',30,6),euler(*q),(0,0,.20)),s),.070,1.36,.028) for R_,q,s in ((1.0,(.25,.25,0),'oro'),(1.22,(-.22,.18,0),'acciaio2'),(1.42,(.12,-.25,0),'oro'))]
        for s in (-1,1): P.add(tubo([sulb(s*.42,1.30,.026),sulb(s*.75,1.22,.024),sulb(s*.95,1.12,.020)],[.0075],6,12),'gemma',ol=False,osso=osso_busto); striscia(P,[(s*.45,1.45),(s*.85,1.50),(s*1.2,1.55)],.0075,'gemma',.016,ol=False)
        cupola(P,'acciaio','oro',2,.130); in_spalla(P,Q1(sfera((0,0,0),1,16,11),'gemma',False),.034,.058,None,.012); [in_spalla(P,Q1(toro((0,0,0),1,.075,'y',32,6),s),r,.058,euler(*q),.012) for r,q,s in ((.062,(.4,0,.6),'oro'),(.082,(-.5,0,-.3),'acciaio'))]
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro'); [g2(P,muovi(toro((0,0,0),r,.0065,'y',28,6),euler(q1,0,q2),(0,y,0)),s) for r,y,q1,q2,s in ((.108,-.10,.35,.25,'oro'),(.104,-.13,-.35,-.2,'acciaio2'),(.096,-.17,.2,-.35,'oro'))]; [g2(P,sfera((math.sin(a)*.106,-.105+.02*math.sin(a*2),math.cos(a)*.106),.012,9,6),'gemma',ol=False) for a in (.9,2.6)]; lungo(P,cristallo('gemma'),-.060,.022,.012); nocche(P,'gemma',.012)
@tema('vapore')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.015)
        k=M.k; R=random.Random(6)
        for i in range(15): a=TAU*i/15; r=.036+.014*R.random(); P.add(sfera(M.p(a,.050 if M.e else .022,.020)+V3(0,.012*math.sin(i*2.4),0),(r*k,r*.86*k,r*k),11,8),'lana',osso=M.osso)
        for x,y,z,r in ((0,.115,-.05,.052),(.060,.095,-.02,.042),(-.062,.100,-.03,.044),(.02,.155,-.06,.038),(-.03,.180,-.075,.028),(.01,.212,-.085,.018)): P.add(sfera((V3(0,1.925,TC[2]) if M.e else V3(0,-.02,0))+V3(x,y,z)*k,r*k,12,8),'lana',osso=M.osso)
        M_(P,M,goccia('gemma'),0,.012 if M.e else -.008,.026,.044); due_lati(P,M,Q1(tornio([(.55,-.8),(.42,-.5),(.42,.5),(.62,.72),(.80,1.0),(.52,1.0),(.34,.6)],16,tappi=False),'oro'),1.5,.0,.032,.030)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.005+.006*math.sin(a*3+y*26)*math.sin(u*PI),bordo='oro'); cintura(P,'cuoio','oro'); 
        for a in giro(9,.35): emblema(P,nuvola('lana'),.036,1.155+.012*math.sin(a*5),.018,a=a)   # vapore che sale dalla cintura
        emblema(P,goccia('gemma'),.066,1.375,.026); emblema(P,Q1(toro((0,-.05,0),1.25,.11,'z',28,6),'oro'),.066,1.375,.018)
        [P.add(sfera((math.sin(a)*.128,1.585+.012*math.sin(i*2.1),-.010+math.cos(a)*.120),(.040,.036,.040),11,8),'lana',osso={2:.9,1:.1}) for i,a in enumerate(giro(12))]; cupola(P,'acciaio','oro',1,.126); [in_spalla(P,Q1(sfera((0,0,0),1,12,8),'lana'),r,y,None,x,z) for x,y,z,r in ((0,.018,0,.056),(.038,-.010,.045,.044),(-.030,.0,-.050,.046),(.052,-.020,-.030,.040),(-.02,.060,-.02,.036),(-.01,.098,-.035,.024),(.0,.128,-.05,.015))]
    def g(P): mano(P,1,{'stoffa':'cuoio'}); manica(P,'acciaio','oro'); [g2(P,sfera((math.sin(a)*.092,-.022+.010*math.sin(i*2.3),math.cos(a)*.092),(.030,.028,.030),10,7),'lana') for i,a in enumerate(giro(10))]; lungo(P,goccia('gemma'),-.125,.032,.012); g2(P,tubo([(math.sin(.6+q*TAU)*lerp(.070,.086,q),lerp(-.24,-.07,q),math.cos(.6+q*TAU)*lerp(.070,.086,q)) for q in np.linspace(0,1,14)],[.008,.006],6,26),'oro'); nocche(P,'gemma',.0115)
@tema('fulmine')
class _:
    def e(P,M):
        if M.e: calotta(P,'celata','acciaio','oro',lambda a,u,y:.003)
        else: cerchio(P,'acciaio','oro',.015)
        k=M.k
        for s in (-1,1): 
            for i,(a,l,f,t_) in enumerate(((1.05,.17,-.30,.25),(1.45,.145,-.62,.55),(1.85,.115,-.95,.85))): q=lambda p:muovi(p,euler(0,-t_*.6,0)@euler(0,0,f),M.p(a,.03,.010)+V3(0,l*.62,0)*k*math.cos(f)+V3(l*.62*math.sin(-f),0,0)*k,l*.62*k); w=q(saetta('gemma' if i!=1 else 'oro').p[0][:2]); P.add(w if s>0 else specchia(w),'gemma' if i!=1 else 'oro',osso=M.osso)
        metti(P,saetta('gemma'),euler(-.12),M.p(0,.105 if M.e else .075,.012),.075*k,M.osso); P.add(muovi(toro((0,0,0),.115*k,.0065,'z',36,6),euler(-.10),(0,1.995,TC[2]-.10) if M.e else (0,.095,-.09)),'oro',osso=M.osso); [P.add(muovi(stella((0,.115*k,0),.022,.008,4,.010),euler(-.10)@euler(0,0,a),(0,1.995,TC[2]-.10) if M.e else (0,.095,-.09)),'gemma',ol=False,osso=M.osso) for a in giro(8)]
    def c(P):
        guscio(P,'acciaio',r_spigolo,bordo='oro'); emblema(P,saetta('gemma'),.125,1.32,.034,R=euler(0,0,-.08)); [striscia(P,[(s*.95,1.50),(s*.55,1.41),(s*.80,1.33),(s*.42,1.22),(s*.60,1.12)],.0075,'oro',.020,k=5) for s in (-1,1)]; cintura(P,'cuoio','oro',orn=(saetta('oro'),.030,0)); colletto(P,'acciaio2','oro',.095,.097,.034,.6); cupola(P,'acciaio','oro',2,.130,slot2='acciaio2')
        [in_spalla(P,saetta('gemma' if i%2==0 else 'oro'),s,y,euler(0,.25*i,f),x,-.012*i) for i,(s,y,f,x) in enumerate(((.100,.070,-.55,.045),(.080,.052,-.95,.072),(.062,.026,-1.35,.085)))]
    def g(P): mano(P,2,{'gemma':'gemma'}); manica(P,'acciaio','oro',svaso=.015); gq(P,saetta('gemma'),euler(0,PI/2)@euler(0,0,0),(.096,-.130,0),.088); [gq(P,saetta('oro'),euler(0,PI/2+q)@euler(0,0,q*.6),(.086,-.065,z),.050) for q,z in ((.7,-.045),(-.7,.045))]; nocche(P,'gemma',.011,punta=.040); polso(P,(-.225,),'oro',.0075)
@tema('orazero')
class _:
    def e(P,M):
        if M.e: calotta(P,'aperto','acciaio','oro',lambda a,u,y:.003+.003*abs(math.sin(a*5)))
        else: cerchio(P,'bianco','oro',.015)
        k=M.k; c=V3(0,1.985,TC[2]-.130) if M.e else V3(0,.105,-.115); R=euler(-.08); r=.185*k if M.e else .165*k
        P.add(muovi(toro((0,0,0),r,.0115,'z',48,7),R,c),'oro',osso=M.osso); P.add(muovi(toro((0,0,0),r*.78,.0055,'z',44,6),R,c),'gemma',ol=False,osso=M.osso)
        for i in range(12): a=TAU*i/12; l=.060 if i%3==0 else .032; P.add(muovi(piastra([(0,r+l),(-.012 if i%3==0 else -.008,r+.006),(0,r*.80),(.012 if i%3==0 else .008,r+.006)],.012,.002,'xy'),R@euler(0,0,a),c),'oro' if i%3==0 else 'acciaio',osso=M.osso)
        for a,l,w in ((0.,.80,.016),(0.0,.50,.022)): P.add(muovi(piastra([(0,r*l),(-w,r*l*.55),(0,-.01),(w,r*l*.55)],.010,.002,'xy'),R@euler(0,0,a),c+V3(0,0,.010)),'gemma' if l>.6 else 'oro',ol=False,osso=M.osso)
        gem(P,M,0,.0,.021); due_lati(P,M,Q1(stella((0,0,0),1,.2,4,.2),'oro'),.75,.006,.036,.016)
    def c(P):
        guscio(P,'acciaio',lambda a,y,u:.004+.006*math.sin(min(1,u*1.2)*PI)*max(0,math.cos(a*.6)),bordo='oro'); cintura(P,'cuoio','oro'); colletto(P,'bianco','oro',.075,.097,.024,.5)
        # clessidra con la sabbia di luce
        Q=Pezzo('h'); [Q.add(tornio([(.05,0),(.20,.14),(.52,.45),(.56,.86),(.50,.95)] if s>0 else [(.50,-.95),(.56,-.86),(.52,-.45),(.20,-.14),(.05,0)],18,tappi=True),'gemma') for s in (1,-1)]; [Q.add(tornio([(.74,s*.95-.07),(.78,s*.95),(.74,s*.95+.07)],20),'oro') for s in (-1,1)]; [Q.add(tubo([(math.sin(a)*.66,-.95,math.cos(a)*.66),(math.sin(a)*.66,.95,math.cos(a)*.66)],[.07],6,2),'oro') for a in (PI/2,-PI/2,PI,0.01) if a!=.01]; emblema(P,Q,.072,1.33,.034)
        for s in (-1,1): [striscia(P,[(s*(.45+.10*k),1.20+.07*k),(s*(.85+.05*k),1.24+.075*k),(s*(1.2),1.22+.09*k)],.006,'oro' if k%2==0 else 'gemma',.016,ol=k%2==0,k=14) for k in range(4)]
        cupola(P,'acciaio','oro',2,.130); D=Pezzo('d'); D.add(toro((0,0,0),1,.09,'z',36,7),'oro'); [D.add(muovi(piastra([(0,1.36 if i%3==0 else 1.2),(-.08,1.02),(0,.84),(.08,1.02)],.08,.01,'xy'),euler(0,0,TAU*i/12)),'oro' if i%3==0 else 'acciaio') for i in range(12)]; D.add(sfera((0,0,0),(.42,.42,.22),14,9),'gemma',ol=False); in_spalla(P,D,.080,.026,euler(0,.55,0)@euler(-.1),.004)
    def g(P): mano(P,2,{'cuoio':'cuoio','gemma':'gemma'}); manica(P,'acciaio','oro'); D=Pezzo('d'); D.add(toro((0,0,0),1,.10,'z',30,6),'oro'); [D.add(muovi(piastra([(0,1.4 if i%3==0 else 1.22),(-.09,1.02),(0,.82),(.09,1.02)],.10,.01,'xy'),euler(0,0,TAU*i/12)),'oro') for i in range(12)]; D.add(sfera((0,0,.0),(.48,.48,.28),13,8),'gemma',ol=False); lungo(P,D,-.12,.046,.014); polso(P,(-.22,-.04),'gemma',.0055); nocche(P,'oro',.0125)
@tema('magnate')
class _:
    def e(P,M):
        if M.e: calotta(P,'corto','stoffa2',None,lambda a,u,y:.0); tesa(P,1.42,'stoffa2',1.834,.004,.05,'oro'); tuba(P,.185,.130,.140,'stoffa2',1.838,'stoffa'); P.add(toro((0,2.022,TC[2]),.139,.0075,'y',34,6,sz=1.1),'oro',osso=3)
        else: cerchio(P,'stoffa','oro',.018); metti(P,(lambda Q:(Q.add(tornio([(1.6,-.02),(1.62,.06),(1.0,.10),(.96,1.5),(1.06,1.62),(.01,1.64)],22),'stoffa2'),Q.add(tornio([(1.0,.14),(1.06,.20),(1.04,.48),(1.0,.54)],22,tappi=False),'stoffa'),Q.add(toro((0,1.6,0),1.05,.06,'y',24,5),'oro'),Q)[-1])(Pezzo('c')),euler(0,0,-.30),M.p(.75,.030,-.020),.044*M.k,M.osso)
        M_(P,M,diamante(),0,.026 if M.e else .004,.032,.024); due_lati(P,M,ruota('oro',12,.55,'gemma'),.85 if M.e else 1.5,.030 if M.e else .004,.030,.020)
        if M.e: [P.add(tubo([(x,2.018,TC[2]+z),(x,2.018+h,TC[2]+z)],[.018,.015],10,3),'oro',osso=3) for x,z,h in ((.045,-.02,.075),(-.040,-.035,.055),(.0,.04,.045))]; [P.add(sfera((x,2.020+h,TC[2]+z),(.014,.006,.014),8,5),'gemma',ol=False,osso=3) for x,z,h in ((.045,-.02,.075),(-.040,-.035,.055),(.0,.04,.045))]
    def c(P):
        guscio(P,'stoffa2',lambda a,y,u:.008,bordo='oro',scollo=1.50,ncol=64,quale=lambda a,y:'bianco' if abs(a)<.20+max(0,y-1.30)*.9 and y>1.16 else 'stoffa' if abs(a)<.42 and y<1.40 else 'stoffa2'); cintura(P,'stoffa','oro',orn=(diamante(),.024,0)); colletto(P,'bianco','oro',.060,.097,.010,.30)
        for s in (-1,1): striscia(P,[(s*.16,1.18),(s*.50,1.36),(s*.62,1.46),(s*.95,1.545)],.013,'stoffa',.022,k=18); striscia(P,[(s*.16,1.18),(s*.50,1.36),(s*.62,1.46),(s*.95,1.545)],.005,'oro',.038,k=18); P.add(muovi(piastra([(0,0),(s*.055,.028),(s*.058,-.028)][::s],.018,.005,'xy'),None,sulb(0,1.505,.030)),'stoffa',osso=osso_busto)
        emblema(P,diamante(),.018,1.50,.042); [P.add(sfera(sulb(0,y,.020),.0095,8,5),'gemma',ol=False,osso=osso_busto) for y in (1.43,1.37,1.31,1.25)]; P.add(tubo([sulb(.05,1.22,.026),sulb(.26,1.165,.028),sulb(.52,1.23,.026)],[.0055],6,16,bugna=lambda u,a:1+.3*math.sin(u*90)),'oro',osso=osso_busto); emblema(P,orologio(),.026,1.235,.026,a=.55); emblema(P,ruota('oro',12,.55,'gemma'),.028,1.43,.022,a=-.62)
        cupola(P,'stoffa2','oro',1,.126); spalline(P,'oro','oro',.104,24); in_spalla(P,diamante(),.036,.032,base(V3(.4,.9,.35)),-.008); manica_l(P,'stoffa2','oro',.119,-.14)
        in_spalla(P,Q1(tornio([(.50,-.6),(.42,.9),(.58,.98),(.58,1.2),(.38,1.2)],14,tappi=False),'oro'),.046,.030,None,-.045,-.055); in_spalla(P,nuvola('lana'),.030,.105,None,-.045,-.055)
    def g(P): mano(P,0,{'acciaio':'bianco','acciaio2':'lana','oro':'oro','cuoio':'bianco','cuoio2':'lana'}); manica(P,'stoffa2','oro'); paramano(P,'bianco','oro',-.235,.092); lungo(P,diamante(),-.095,.028,.012); [g2(P,sfera((.032,-.372,(i-1.5)*.0245),(.0095,.011,.011),9,6),'oro' if i%2 else 'gemma',ol=bool(i%2)) for i in range(4)]; polso(P,(-.06,-.13),'stoffa',.0085)
