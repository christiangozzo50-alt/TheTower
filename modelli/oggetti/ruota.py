"""La ruota della fortuna del seminterrato: cavalletto di quercia, disco a spicchi, lancetta; più il Dado, il compagno che si vince solo lì.
Gli spicchi sono larghi quanto la probabilità vera: SPICCHI qui e RUO_SP in 98z3-ruota.js devono restare uguali."""
from lib import *
from cantina import B,asse,R_,candela
from zone_a import G,cil,pal
# (premio, probabilità su 100), in senso orario partendo dall'alto
SPICCHI=[('r50',12),('viandante',7),('r100',11),('framm',4),('r50',11),('r200',5),('eroe',4),('r100',11),('r1000',2),('r50',11),('viandante',6),('r500',5),('framm',4),('r200',5),('cosm',2)]
COL_=dict(r50='lana',r100='stoffa',r200='bocca',r500='pelle',r1000='oro',viandante='stoffa2',eroe='stoffa3',framm='pelo',cosm='iride')
RD=1.10
def rubino(P,c,k,z=0.): P.add(muovi(gemma_((0,0,0),(.060*k,.060*k,.034*k),6),euler(0,0,PI/6),(c[0],c[1],c[2]+z)),'gemma')
def cassetta(P,c,k,s1,s2='oro',a=0):
    def f(Q):
        Q.add(scatola((0,-.018,0),(.150,.075,.060),.010),s1); Q.add(muovi(scatola((0,.044,0),(.156,.046,.066),.016),None),s1)
        for x in(-.055,.055): Q.add(scatola((x,.010,.004),(.018,.136,.068),.004),s2,ol=False)
        Q.add(scatola((0,.012,.034),(.034,.040,.014),.005),s2)
    G(P,f,euler(0,0,a),c,k)
def stella(P,c,r,slot,a=0,sp=.030,n=5): P.add(muovi(piastra([(math.sin(PI*i/n)*(1 if i%2==0 else .45)*r,math.cos(PI*i/n)*(1 if i%2==0 else .45)*r) for i in range(2*n)],sp,.006,'xy'),euler(0,0,a),c),slot)
def spicchio(P,a0,a1,slot,z=.045,sp=.05):
    """settore pieno: angoli in senso orario dall'alto"""
    n=max(2,int((a1-a0)/.10)+1); A=np.linspace(a0+.006,a1-.006,n); r0,r1=.19,RD-.055
    pts=[(math.sin(a)*r1,math.cos(a)*r1) for a in A]+[(math.sin(a)*r0,math.cos(a)*r0) for a in A[::-1]]
    P.add(muovi(piastra(pts,sp,.006,'xy'),None,(0,0,z)),slot,ol=False)
def disco_spicchi():
    P=Pezzo('disco_spicchi'); a=0
    for i,(k,p) in enumerate(SPICCHI):
        b=a+TAU*p/100; m=(a+b)/2; spicchio(P,a,b,COL_[k]); d=V3(math.sin(m),math.cos(m),0); z=.078; c=d*.76+V3(0,0,z); t=V3(d[1],-d[0],0)
        if k=='r50': rubino(P,c,1.45)
        elif k=='r100': rubino(P,c+t*.095,1.25); rubino(P,c-t*.095,1.25)
        elif k=='r200': [rubino(P,c+d*y+t*x,1.0) for x,y in((-.066,.04),(.066,.04),(0,-.075))]
        elif k=='r500': rubino(P,c+d*.06,1.85); rubino(P,c-d*.13,.95)
        elif k=='r1000': rubino(P,c+d*.13,.78); rubino(P,c+d*.02,.70); rubino(P,c-d*.08,.60)
        elif k=='viandante': cassetta(P,c,1.75,'cuoio2','acciaio2',-m)
        elif k=='eroe': cassetta(P,c+d*.06,1.30,'stoffa','oro',-m)
        elif k=='framm': P.add(muovi(tornio([(.004,-.10),(.034,-.03),(.036,.03),(.004,.115)],5),euler(0,0,-m),c),'acciaio'); P.add(muovi(tornio([(.003,-.05),(.018,-.01),(.003,.05)],5),euler(0,0,-m-.5),c+t*.050-d*.04),'acciaio')
        else: stella(P,c+d*.13,.052,'bianco',-m); stella(P,c+d*.01,.040,'bianco',-m); stella(P,c-d*.09,.030,'bianco',-m)
        a=b
    return P,4200
def disco_legno():
    P=Pezzo('disco_legno'); n=10   # fondo a doghe e cerchione di quercia ferrato
    P.add(muovi(tornio([(.0,-.05),(RD-.04,-.05),(RD-.04,.012),(.0,.012)],36),euler(PI/2,0,0)),'cuoio',ol=False)
    for i in range(n):
        a0,a1=TAU*i/n+.012,TAU*(i+1)/n-.012; A=np.linspace(a0,a1,7); pts=[(math.sin(a)*(RD+.065),math.cos(a)*(RD+.065)) for a in A]+[(math.sin(a)*(RD-.062),math.cos(a)*(RD-.062)) for a in A[::-1]]
        P.add(rumore(muovi(piastra(pts,.150,.014,'xy'),None,(0,0,.012)),.005,4,i),'cuoio2'); m=TAU*i/n; d=V3(math.sin(m),math.cos(m),0); P.add(muovi(scatola((0,0,0),(.075,.150,.172),.010),euler(0,0,-m),d*(RD+.002)+V3(0,0,.012)),'acciaio2')
    P.add(toro((0,0,.088),RD-.058,.011,'z',44,5),'oro',ol=False); a=0
    for k,p in SPICCHI:   # un piolo d'ottone a ogni divisione: è lì che la lancetta batte
        d=V3(math.sin(a),math.cos(a),0); cil(P,d*(RD+.004)+V3(0,0,.08),d*(RD+.004)+V3(0,0,.160),.017,'oro',7); pal(P,d*(RD+.004)+V3(0,0,.165),.024,'oro',7); cil(P,d*.20+V3(0,0,.078),d*(RD-.065)+V3(0,0,.078),.0075,'oro',4,ol=False); a+=TAU*p/100
    P.add(muovi(tornio([(.0,.05),(.215,.05),(.225,.085),(.195,.112),(.120,.128),(.105,.165),(.060,.185),(.0,.188)],20),euler(PI/2,0,0)),'acciaio2'); P.add(toro((0,0,.108),.196,.013,'z',24,5),'oro'); [pal(P,(math.sin(q)*.158,math.cos(q)*.158,.122),.017,'oro',6) for q in np.linspace(0,TAU,8,endpoint=False)]
    P.add(muovi(gemma_((0,0,0),(.056,.056,.036),8),None,(0,0,.190)),'gemma'); return P,3400
CY=1.62   # altezza dell'asse
def cavalletto():
    P=Pezzo('cavalletto')
    for s in(-1,1):   # due gambe inclinate per lato, base e puntoni
        cil(P,(s*.98,0,-.13),(s*.13,CY+.10,-.20),.085,'cuoio2',7,.070); cil(P,(s*.98,0,-.62),(s*.13,CY+.10,-.28),.085,'cuoio',7,.070); asse(P,(s*.97,.07,-.16),(.20,.14,1.06),'cuoio2'); [P.add(scatola((s*.97,.075,z),(.225,.165,.060),.010),'acciaio2') for z in(.20,-.52)]
        cil(P,(s*.76,.43,-.12),(s*.76,.43,-.50),.045,'cuoio',6); candela(P,(s*.97,.14,.26),.17 if s>0 else .12,.045)
    asse(P,(0,.40,-.15),(1.62,.13,.10),'cuoio2'); asse(P,(0,.20,-.54),(1.86,.12,.09),'cuoio')
    P.add(muovi(tornio([(.0,-.10),(.075,-.10),(.075,.06),(.0,.06)],12),euler(PI/2,0,0),(0,CY,-.16)),'acciaio2'); P.add(scatola((0,CY,-.22),(.36,.30,.14),.020),'cuoio2'); [P.add(scatola((s*.145,CY,-.21),(.034,.32,.165),.008),'acciaio2') for s in(-1,1)]
    # montante dietro, che regge l'insegna e la lancetta
    asse(P,(0,CY+.72,-.30),(.17,1.50,.12),'cuoio2'); return P,1700
def cresta():
    """insegna intagliata in cima, con le due bandierine"""
    P=Pezzo('cresta'); W=.62
    pts=[(-W,-.12),(-W-.10,0),(-W,.12),(-.30,.15),(-.16,.27),(0,.33),(.16,.27),(.30,.15),(W,.12),(W+.10,0),(W,-.12),(0,-.15)]; P.add(rumore(piastra(pts,.085,.016,'xy'),.005,5),'cuoio2'); q=[(x*.90,y*.80+.004) for x,y in pts]; P.add(muovi(piastra(q,.02,.004,'xy'),None,(0,0,.046)),'stoffa')
    # quadrifoglio d'oro e due rubini
    for i in range(4): a=PI/4+i*PI/2; [P.add(muovi(sfera((0,0,0),(.034,.040,.016),9,6),euler(0,0,-a+e),(math.sin(a)*.050+math.cos(a)*e*.035,.085+math.cos(a)*.050-math.sin(a)*e*.035,.066)),'oro') for e in(-.5,.5)]
    P.add(tubo([(0,.075,.066),(.020,.020,.066),(.012,-.035,.066)],[.010,.009,.006],5,5),'oro'); [rubino(P,(s*.36,.0,.072),.95) for s in(-1,1)]; [pal(P,(s*x,y,.062),.018,'oro',6) for s in(-1,1) for x,y in((.56,.05),(.56,-.05),(.20,-.02))]
    for s in(-1,1):
        cil(P,(s*.60,.05,-.03),(s*.80,.52,-.05),.016,'cuoio',6); pal(P,(s*.805,.54,-.05),.030,'oro',7); o=[(0,0),(.30,-.05),(.21,-.13),(.31,-.22),(.01,-.20)]; P.add(muovi(piastra([(s*x,y) for x,y in(o if s>0 else o[::-1])],.014,.003,'xy'),euler(0,s*.25,0),(s*.79,.50,-.05)),'stoffa2' if s>0 else 'pelo')
    return P,1500
def lancetta():
    """perno in alto, la punta scende fra i pioli (origine sul perno)"""
    P=Pezzo('lancetta'); P.add(muovi(tornio([(.0,-.03),(.052,-.03),(.058,.0),(.046,.045),(.0,.052)],14),euler(PI/2,0,0)),'acciaio2'); pal(P,(0,0,.050),.024,'oro',7)
    P.add(piastra([(-.052,-.01),(.052,-.01),(.060,-.075),(.026,-.150),(0,-.262),(-.026,-.150),(-.060,-.075)],.034,.008,'xy',bomb=.01),'oro'); P.add(muovi(gemma_((0,0,0),(.022,.030,.012),6),None,(0,-.085,.022)),'gemma',ol=False); return P,420
def dado():
    """il compagno: un dado con due alucce (alto .4, guarda +z)"""
    P=Pezzo('dado'); P.add(scatola((0,0,0),(.34,.34,.34),.050,3),'lana'); r=.172; o=.082
    F={'z':[(0,0)],'x':[(-o,-o),(0,0),(o,o)],'y':[(-o,-o),(o,-o),(0,0),(-o,o),(o,o)],'-x':[(-o,-o),(o,o),(-o,o),(o,-o)],'-z':[(-o,-o),(-o,0),(-o,o),(o,-o),(o,0),(o,o)],'-y':[(-o,o),(o,-o)]}
    for k,L in F.items():
        s=-1 if k[0]=='-' else 1
        for u,v in L: c,q={'x':((s*r,u,v),(.010,.030,.030)),'y':((u,s*r,v),(.030,.010,.030)),'z':((u,v,s*r),(.030,.030,.010))}[k[-1]]; (k!='z') and P.add(sfera(c,q,8,5),'stoffa',ol=False)
    # faccia davanti: due occhi e un sorriso al posto dei punti
    for s in(-1,1): P.add(sfera((s*.075,.045,r),(.030,.040,.012),9,6),'scuro',ol=False); P.add(sfera((s*.075+.010,.060,r+.010),(.010,.012,.005),6,4),'bianco',ol=False)
    P.add(tubo([(-.055,-.055,r+.002),(0,-.085,r+.004),(.055,-.055,r+.002)],[.011,.013,.011],5,7),'stoffa',ol=False); return P,900
def ala():
    P=Pezzo('ala'); [P.add(tubo([(0,-.02*i,0),(.10-.012*i,.06-.035*i,-.01),(.22-.035*i,.10-.065*i,-.02)],[.012,.032-.004*i,.004],6,7,flat=.35,su=(0,0,1)),'bianco') for i in range(4)]; P.add(sfera((0,-.02,0),(.030,.040,.022),8,5),'oro'); return P,300
def manifesto():
    """foglio della taglia, inchiodato (largo .5, alto .66)"""
    P=Pezzo('manifesto'); G_=np.array([[(u*.25,v*.33,.010+.022*max(0,abs(v)-.55)**1.0*(1 if v<0 else .25)+.006*math.sin(u*3+v*2)) for u in np.linspace(-1,1,6)] for v in np.linspace(-1,1,8)]); W,F=griglia(G_); P.add((W,[f for f in F]),'lana'); P.add(sfera((0,.285,.030),(.020,.020,.014),7,5),'acciaio2')
    P.add(muovi(sfera((0,0,0),(.052,.058,.014),10,6),None,(0,.045,.020)),'cuoio',ol=False); P.add(scatola((0,-.018,.020),(.066,.040,.020),.006),'cuoio',ol=False); [P.add(sfera((s*.022,.040,.034),(.015,.018,.006),6,4),'lana',ol=False) for s in(-1,1)]
    P.add(scatola((0,.170,.018),(.30,.036,.008),.002),'stoffa',ol=False); [P.add(scatola((0,-.12-.05*i,.018+.004*i),(.32-.08*i,.018,.008),.002),'cuoio2',ol=False) for i in range(3)]; return P,420
RUOTA=dict(cavalletto=cavalletto,disco_legno=disco_legno,disco_spicchi=disco_spicchi,cresta=cresta,lancetta=lancetta,dado=dado,ala=ala,manifesto=manifesto)
PAL_RUOTA=dict(cuoio=0x4a2e1c,cuoio2=0x7d5029,acciaio2=0x34323a,acciaio=0xa8d6ea,oro=0xd89c2c,lana=0xa88c58,stoffa=0x641420,bocca=0xa83e22,pelle=0xb8661c,stoffa2=0x2a5c36,stoffa3=0x26458c,pelo=0x176a74,iride=0x6a2cb4,gemma=0xff1c4c,bianco=0xfff2cc,scuro=0x1c1420,osso=0xcdb78c)
