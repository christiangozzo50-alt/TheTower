"""Temi delle skin della bottega: ogni colore ha pezzi propri, montati sopra l'eroe (file 98l-temi-skin.js).
_t testa (misure dell'osso della testa: centro del casco y .06, raggio .165, cima .24) · _s spalla destra (+x, l'altra si specchia; il braccio scende verso -y)
_c petto (origine alla base del collo, davanti +z) · _d dorso. Rara: testa e spalle · Epica: anche il petto · Leggendaria: anche il dorso."""
from lib import *
def Pz(n): return Pezzo(n)
def giro(k,R,y,f,da=0,arco=TAU):
    for i in range(k): a=da+arco*i/(k if arco>=TAU-1e-6 else k-1); yield i,a,np.array((math.sin(a)*R,y,math.cos(a)*R)),np.array((math.sin(a),0,math.cos(a)))
def scheggia(o,d,l,r,n=6,sl=.25):
    """cristallo appuntito dalla base o lungo d"""
    d=np.array(d,float); d/=np.linalg.norm(d); return muovi(tornio([(r*.55,-.02),(r,l*sl),(r*.82,l*.62),(.002,l)],n),np.c_[np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))/np.linalg.norm(np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))),d,np.cross(np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))/np.linalg.norm(np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))),d)],o)
def fiamma(o,d,l,r,piega=.25,lato=(0,0,1)):
    o=np.array(o,float); d=np.array(d,float); d/=np.linalg.norm(d); s=np.array(lato,float); return tubo([o,o+d*l*.35+s*l*piega*.35,o+d*l*.7-s*l*piega*.25,o+d*l+s*l*piega*.45],[r*.7,r,r*.55,.003],7,12,flat=.6,su=s)
def piuma(o,d,l,w,su=(0,0,1),curva=.12):
    o=np.array(o,float); d=np.array(d,float); d/=np.linalg.norm(d); c=np.array(su,float); return tubo([o,o+d*l*.5+c*l*curva*.5,o+d*l],[w*.45,w,w*.10],7,9,flat=.22,su=su)
def foglia(o,d,l,w,su=(0,1,0)):
    o=np.array(o,float); d=np.array(d,float); d/=np.linalg.norm(d); return tubo([o,o+d*l*.45+np.array(su)*l*.16,o+d*l],[w*.25,w,.004],8,9,flat=.22,su=su)
def cupola(rx=.125,ry=.095,rz=.120,y0=-.02): return tornio([(1.0,-.55),(1.03,-.30),(.94,.12),(.70,.60),(.36,.90),(.0,1.0)],18,tappi=False)[0]*np.array((rx,ry,rz))+np.array((.022,y0,0)),tornio([(1.0,-.55),(1.03,-.30),(.94,.12),(.70,.60),(.36,.90),(.0,1.0)],18,tappi=False)[1]
def orlo(P,slot='oro',rx=.129,rz=.124,y=-.066,r=.011): P.add(toro((.022,y,0),1,r/.126,'y',26,6,sx=1,sz=1)if False else muovi(toro((0,0,0),.126,r,'y',26,6,sz=rz/rx),None,(.022,y,0)),slot)
def fascia(P,slot='oro',y0=.085,y1=.125,R=.178,sz=1.08): P.add(tornio([(R,y0),(R+.008,y0+.006),(R+.008,y1-.006),(R,y1)],28,sz=sz),slot)
# ================================================================ GELO (rara)
def gelo_t():
    """corona di ghiaccio"""
    P=Pz('gelo_t'); fascia(P,'acciaio',.075,.112)
    for i,a,o,d in giro(13,.180,.10,0):
        f=max(0,math.cos(a)); l=(.13 if i%2 else .20)+.15*f**3; P.add(scheggia(o*np.array((1,1,1.08)),d*(.34 if i%2 else .20)+np.array((0,1,0)),l,.030 if i%2 else .036),'gemma' if i%2==0 else 'bianco')
    for s in (-1,1): P.add(scheggia((s*.172,.05,-.03),(s*1.0,.55,-.55),.22,.034),'gemma'); P.add(scheggia((s*.168,.02,-.05),(s*1.0,.05,-.8),.15,.026),'bianco')
    return P,2200
def gelo_s():
    P=Pz('gelo_s'); P.add(cupola(),'acciaio'); orlo(P,'stoffa')
    for x,y,z,dx,dy,dz,l,r in ((.03,.05,0,.35,1,0,.27,.042),(.08,.03,.04,.9,.9,.35,.21,.036),(.08,.02,-.05,.9,.8,-.5,.20,.034),(.00,.05,.05,-.1,1,.5,.16,.030),(.0,.05,-.06,0,1,-.6,.17,.030),(.12,-.02,0,1,.15,0,.15,.028)): P.add(scheggia((x,y,z),(dx,dy,dz),l,r),'gemma' if l>.18 else 'bianco')
    for i in range(6): a=-1.1+i*.44; P.add(scheggia((.022+math.cos(a)*.124,-.07,math.sin(a)*.118),(math.cos(a)*.15,-1,math.sin(a)*.15),.06+.035*(i%2),.013,5),'gemma',ol=False)
    return P,1700
# ================================================================ SMERALDO (rara): signore del bosco
def smeraldo_t():
    P=Pz('smeraldo_t')
    for s in (-1,1):
        A=[(s*.10,.17,-.01),(s*.20,.27,-.03),(s*.33,.35,-.06),(s*.39,.50,-.02),(s*.36,.64,.03)]; P.add(tubo(A,[.034,.030,.027,.020,.004],8,16),'cuoio')
        for p,q,r in (((s*.21,.28,-.03),(s*.20,.42,.07),.020),((s*.32,.345,-.06),(s*.47,.40,.02),.020),((s*.385,.46,-.03),(s*.50,.55,-.05),.016),((s*.37,.42,-.04),(s*.29,.53,.06),.015)): m=tuple((p[i]+q[i])/2+(0,.02,.0)[i] for i in range(3)); P.add(tubo([p,m,q],[r,r*.85,.003],7,8),'cuoio')
        for p,d in (((s*.20,.27,-.03),(s*.3,-.9,.3)),((s*.33,.35,-.06),(s*.5,-.9,-.1)),((s*.39,.49,-.02),(s*.9,-.5,.3))): P.add(foglia(p,d,.12,.034,(0,0,1)),'stoffa')
    for i,a,o,d in giro(18,.176,.105,0): P.add(foglia(o*np.array((1,1,1.08)),d*.45+np.array((math.cos(a)*(1 if i%2 else -1)*.7,.75,-math.sin(a)*(1 if i%2 else -1)*.7)),.10,.032,tuple(d)),'stoffa' if i%2 else 'stoffa2')
    P.add(muovi(gemma_((0,0,0),(.032,.044,.026)),None,(0,.115,.200)),'gemma'); return P,2600
def smeraldo_s():
    P=Pz('smeraldo_s'); P.add(cupola(.112,.085,.108),'cuoio')
    for riga,(k,R,y,l,w,g) in enumerate(((8,.105,-.045,.13,.046,-.75),(7,.080,.012,.13,.046,-.25),(5,.045,.052,.12,.042,.25))):
        for i in range(k): a=-1.75+3.5*(i+.5*(riga%2))/(k-1); d=np.array((math.cos(a),0,math.sin(a))); P.add(foglia(np.array((.022,y,0))+d*R,d+np.array((0,g,0)),l,w,(0,1,0)),('stoffa','stoffa2','stoffa')[riga])
    P.add(tubo([(.02,.08,.02),(.05,.16,.03),(.02,.21,.0)],[.014,.011,.003],6,8),'cuoio'); P.add(sfera((.035,.10,.05),.024,9,6),'gemma'); P.add(sfera((.07,.085,.02),.018,8,5),'gemma'); return P,2400
# ================================================================ CREMISI (epica): conte vampiro
def ala(P,s,G,L,dita,slot,tela,o=(0,0,0),rot=None):
    pts=[]; Q=[]
    for a,l in dita: Q.append((G[0]+math.cos(a)*l*L,G[1]+math.sin(a)*l*L))
    f=lambda p:muovi(muovi(p,rot),None,o); g=(lambda p:f(p)) if s>0 else (lambda p:specchia(f(p)))
    P.add(g(tubo([(0,0,0),(G[0]*.45,G[1]*.62,0),(*G,0)],[L*.050,L*.042,L*.036],7)),slot)
    for q in Q: P.add(g(tubo([(*G,0),((G[0]+q[0])/2,(G[1]+q[1])/2+L*.03,0),(*q,0)],[L*.032,L*.024,.003],6)),slot)
    poly=[(0,-.04*L)]
    for e in Q[::-1]: p=poly[-1]; m=((p[0]+e[0])/2,(p[1]+e[1])/2); poly+=[(lerp(m[0],G[0],.24),lerp(m[1],G[1],.24)),e]
    poly.append(G); P.add(g(piastra(poly,.010,.002,'xy')),tela); P.add(g(tubo([(*G,0),(G[0]-.02*L,G[1]+.16*L,0)],[L*.03,.002],6)),'osso')
def rubino_t():
    P=Pz('rubino_t'); R=rotm((0,1,0),.75)
    for s in (-1,1): ala(P,s,(.10,.17),.36,((1.35,1.0),(.75,1.0),(.10,.80)),'acciaio','stoffa',(.145,.10,-.02),R)
    fascia(P,'oro',.085,.115); P.add(piastra([(-.075,.09),(0,.02),(.075,.09),(.05,.13),(0,.24),(-.05,.13)],.024,.006,'xy'),'oro'); P.p[-1]=(P.p[-1][0]+np.array((0,0,.196)),)+P.p[-1][1:]
    P.add(gemma_((0,.115,.205),(.026,.040,.026)),'gemma'); return P,2300
def rubino_s():
    P=Pz('rubino_s'); P.add(cupola(.128,.10,.124),'acciaio'); orlo(P); P.add(muovi(cupola(.108,.085,.104),None,(.004,.045,0)),'acciaio2')
    for a,h,l in ((0,.07,.24),(.9,.04,.17),(-.9,.04,.17)): d=np.array((math.cos(a),0,math.sin(a))); o=np.array((.022,h,0))+d*.085; P.add(tubo([o,o+d*l*.45+np.array((0,l*.25,0)),o+d*l*.6+np.array((0,l*.95,0))],[.032,.024,.002],8,10),'osso'); P.add(sfera(o,.036,9,6),'oro')
    for i in range(5): a=-1.2+i*.6; P.add(gemma_((0,0,0),(.013,.022,.012)) if False else muovi(gemma_((0,0,0),(.014,.024,.012)),base((math.cos(a),0,math.sin(a))),(.022+math.cos(a)*.128,-.045,math.sin(a)*.124)),'gemma',ol=False)
    return P,1900
def rubino_c():
    """colletto alto da conte e rubino sul petto"""
    P=Pz('rubino_c'); G=np.zeros((7,25,3)); 
    for j in range(25):
        a=PI*.30+(TAU-PI*.60)*j/24; al=.5-.5*math.cos(TAU*(j/24)); h=.17+.17*al**.5
        for i in range(7): t=i/6; r=.115+.085*t+.03*t*t; G[i,j]=(math.sin(a)*r*1.12,.0+h*t,math.cos(a)*r-.015)
    W,F=griglia(G,False); W2=W.copy(); W2[:,[0,2]]*=.955; n=len(W); P.add((np.vstack([W,W2]),[tuple(f) for f in F]+[tuple(i+n for i in f[::-1]) for f in F]+[(6*25+j+1,6*25+j,n+6*25+j,n+6*25+j+1) for j in range(24)]),'scuro')
    W3=W2*np.array((.985,1,.985)); P.add((W3,[f[::-1] for f in F]),'stoffa',ol=False); P.add(tubo([tuple(G[6,j]) for j in range(25)],[.010],6,50),'oro')
    P.add(muovi(gemma_((0,0,0),(.050,.064,.034)),euler(-.12),(0,-.135,.150)),'gemma'); P.add(muovi(toro((0,0,0),.056,.012,'z',22,6,sx=.98,sz=1.18),euler(-.12),(0,-.135,.150)),'oro')
    for s in (-1,1): P.add(tubo([(s*.055,-.105,.150),(s*.11,-.05,.125),(s*.135,.01,.075)],[.009],6,10),'oro',ol=False); P.add(tubo([(s*.03,-.195,.150),(s*.012,-.235,.150),(0,-.27,.150)],[.010,.008,.002],6),'oro',ol=False)
    return P,2300
# ================================================================ BRACE (epica): signore del vulcano
def brace_t():
    P=Pz('brace_t')
    for s in (-1,1): P.add(tubo([(s*.13,.13,.03),(s*.27,.17,.05),(s*.36,.30,.09),(s*.31,.46,.16)],[.052,.046,.032,.003],9,16,bugna=lambda t,a:1+.10*math.sin(t*34)),'scuro'); P.add(tubo([(s*.325,.25,.075),(s*.355,.33,.10),(s*.31,.465,.162)],[.034,.028,.004],7,9),'gemma',ol=False)
    for i in range(7): t=i/6; z=lerp(.12,-.19,t); y=.215-.16*max(0,t-.45)**1.4*2; l=.20+.17*math.sin(PI*min(1,t*.9+.15)); P.add(fiamma((0,y,z),(0,1,-.35-.55*t),l,.048,.30*(1 if i%2 else -1),(1,0,0)),'gemma' if i%2==0 else 'oro')
    fascia(P,'scuro',.078,.112); return P,2300
def brace_s():
    P=Pz('brace_s'); W,F=rumore(muovi(cupola(.138,.112,.132),None,(0,0,0)),.018,14,2); P.add((W,F),'scuro',ang=20)
    for i in range(6): a=-1.5+i*.6; d=np.array((math.cos(a),0,math.sin(a))); P.add(tubo([np.array((.022,.065,0))+d*.05,np.array((.022,.02,0))+d*.128+np.array((0,0,.01)),np.array((.022,-.055,0))+d*.142],[.008,.012,.006],5,8),'gemma',ol=False)
    for o,d,l,r,k in (((.04,.08,0),(.3,1,0),.28,.052,1),((.09,.05,.04),(.7,1,.3),.21,.042,-1),((.08,.05,-.05),(.6,1,-.5),.22,.042,1),((0,.08,.04),(-.1,1,.4),.17,.034,-1)): P.add(fiamma(o,d,l,r,.28*k),'gemma' if k>0 else 'oro')
    return P,1900
def brace_c():
    P=Pz('brace_c'); P.add(muovi(sfera((0,0,0),(.052,.052,.026),14,8),euler(-.12),(0,-.135,.148)),'gemma')
    for i in range(8): a=TAU*i/8+.2; d=np.array((math.cos(a),math.sin(a),0)); P.add(muovi(rumore(scatola((0,0,0),(.050,.034,.036),.008),.006,30,i),base((0,0,1),d),np.array((0,-.135,.150))+d*.068),'scuro')
    for a,l in ((.6,.12),(2.5,.12),(-.7,.13),(-2.4,.13),(-1.57,.17)): d=np.array((math.cos(a),math.sin(a),0)); o=np.array((0,-.135,.147)); P.add(tubo([o+d*.085,o+d*(.085+l*.5)+np.array((.012,0,-.006)),o+d*(.085+l)+np.array((-.006,0,-.026))],[.010,.007,.002],5,8),'gemma',ol=False)
    return P,900
# ================================================================ VIOLA REALE (epica): sovrano
def reale_t():
    P=Pz('reale_t'); fascia(P,'oro',.095,.155,.176); P.add(scolpisci([sfera((s*.08*math.cos(a),.255,.085*math.sin(a)),(.095,.085,.10)) for s in (1,) for a in np.linspace(0,TAU,7)[:-1]],.012,420,2),'stoffa')
    for i,a,o,d in giro(8,.182,.15,0):
        o=o*np.array((1,1,1.08)); P.add(tubo([o,o+d*.045+np.array((0,.10,0)),o*np.array((.62,1,.62))+np.array((0,.205,0)),(0,.355,0)],[.015,.014,.013,.012],7,14),'oro') if i%2==0 else P.add(tubo([o,o+d*.020+np.array((0,.07,0))],[.018,.004],7),'oro')
        P.add(sfera(o+d*(.028 if i%2 else .052)+np.array((0,.08 if i%2 else .09,0)),.019,9,6),'bianco',ol=False); P.add(muovi(gemma_((0,0,0),(.020,.024,.014)),base(tuple(d)),o+d*.010+np.array((0,-.025,0))),'gemma' if i%2==0 else 'stoffa3',ol=False)
    P.add(sfera((0,.385,0),.036,12,8),'oro'); P.add(scatola((0,.455,0),(.022,.085,.022),.005),'oro'); P.add(scatola((0,.462,0),(.070,.022,.022),.005),'oro'); return P,3000
def reale_s():
    P=Pz('reale_s'); P.add(cupola(.132,.070,.126,.02),'oro'); P.add(muovi(toro((0,0,0),.128,.020,'y',28,8,sz=.955,),None,(.022,-.018,0)),'oro')
    for i in range(19): a=-2.0+4.0*i/18; o=np.array((.022+math.cos(a)*.130,-.03,math.sin(a)*.124)); P.add(tubo([o,o+np.array((math.cos(a)*.012,-.055,math.sin(a)*.012)),o+np.array((math.cos(a)*.008,-.115,math.sin(a)*.008))],[.013,.013,.009],6),'oro2' if False else 'acciaio2',ol=i%2==0)
    P.add(muovi(gemma_((0,0,0),(.030,.030,.022)),base((.35,1,0),(0,0,1)),(.045,.088,0)),'gemma'); P.add(muovi(toro((0,0,0),.036,.008,'z',18,6),base((.35,1,0),(0,0,1)),(.045,.086,0)),'stoffa'); return P,2100
def reale_c():
    """collo d'ermellino e catena col medaglione"""
    P=Pz('reale_c'); L=[]
    for i in range(16): a=TAU*i/16; L.append(sfera((math.sin(a)*.168,.022-.055*max(0,math.cos(a))+.02*max(0,-math.cos(a)),math.cos(a)*.128),(.070,.060,.062),10,7))
    P.add(scolpisci(L,.013,900,2),'bianco')
    for i in range(14): a=TAU*(i+.5)/14; y=.022-.055*max(0,math.cos(a))+.02*max(0,-math.cos(a)); d=np.array((math.sin(a),0,math.cos(a))); o=np.array((math.sin(a)*(.226),y-.012+.03*(i%2),math.cos(a)*.182)); P.add(tubo([o+np.array((0,.022,0)),o+np.array((0,-.022,0))],[.010,.004],6),'scuro',ol=False)
    for s in (-1,1):
        for i in range(6): t=i/5; P.add(toro((s*lerp(.155,.03,t),lerp(-.045,-.165,t),.158+.012*math.sin(PI*t)),.018,.006,'z' if i%2 else 'x',12,5),'oro',ol=False)
    P.add(tornio([(.0,-.012),(.052,-.012),(.058,0),(.052,.012),(0,.012)],20,asse='z',tappi=False),'oro'); P.p[-1]=(P.p[-1][0]+np.array((0,-.205,.166)),)+P.p[-1][1:]; P.add(gemma_((0,-.205,.178),(.030,.030,.018),8),'gemma'); return P,2700
# ================================================================ AVORIO (leggendaria): angelo
def avorio_t():
    P=Pz('avorio_t'); fascia(P,'oro',.088,.115); P.add(muovi(gemma_((0,0,0),(.026,.040,.020)),None,(0,.115,.202)),'gemma')
    for s in (-1,1):
        for i in range(6): a=lerp(.15,1.45,i/5); P.add(piuma((s*(.165+.004*i),.075+.012*i,-.01-.006*i),(s*math.cos(a)*.75,math.sin(a),-.75+.05*i),lerp(.17,.30,math.sin(PI*(i+1)/8)),.036,(s*1,0,.5)),'bianco' if i%2 else 'lana')
        P.add(sfera((s*.178,.085,.0),(.024,.034,.034),10,7),'oro')
    return P,1900
def avorio_a():
    """aureola a raggiera (dietro la testa)"""
    P=Pz('avorio_a'); P.add(toro((0,0,0),.27,.014,'z',44,8),'gemma'); P.add(toro((0,0,0),.225,.007,'z',36,6),'oro')
    for i in range(16): a=TAU*i/16; d=np.array((math.sin(a),math.cos(a),0)); P.add(tubo([d*.288,d*(.40 if i%2==0 else .345)],[.014,.002],6),'oro')
    return P,1500
def avorio_s():
    P=Pz('avorio_s'); P.add(cupola(.122,.092,.118),'bianco'); orlo(P)
    for riga,(k,y,l,w) in enumerate(((6,.0,.22,.040),(5,.045,.17,.036))):
        for i in range(k): a=lerp(-1.25,1.25,i/(k-1)); P.add(piuma((.04+.07*math.cos(a),y,.09*math.sin(a)),(.9*math.cos(a)+.2,.55-.25*riga,.7*math.sin(a)-.15),l,w,(0,1,0)),'lana' if riga else 'bianco')
    P.add(muovi(gemma_((0,0,0),(.026,.026,.018)),base((.3,1,.2),(0,0,1)),(.035,.085,.01)),'gemma'); return P,1700
def avorio_c():
    P=Pz('avorio_c'); o=np.array((0,-.135,.150)); P.add(muovi(sfera((0,0,0),(.040,.040,.022),14,8),None,o),'gemma'); P.add(muovi(toro((0,0,0),.046,.009,'z',22,6),None,o),'oro')
    for i in range(12): a=TAU*i/12; d=np.array((math.sin(a),math.cos(a),0)); P.add(tubo([o+d*.054,o+d*(.112 if i%2==0 else .085)+np.array((0,0,-.012))],[.012,.002],6),'oro')
    return P,800
def avorio_d():
    """ala destra grande, si specchia"""
    P=Pz('avorio_d'); S=[(0,0,0),(.16,.20,-.05),(.40,.36,-.08),(.66,.34,-.06)]; P.add(tubo(S,[.040,.046,.038,.014],9,18),'lana'); C=cr(S,30)
    for riga,(k,t0,t1,l0,l1,w,a0,a1,sl) in enumerate(((11,.18,1,.40,.86,.062,-1.45,-.25,'bianco'),(10,.10,.95,.26,.46,.056,-1.40,-.30,'lana'),(8,.08,.90,.13,.22,.046,-1.30,-.40,'bianco'))):
        for i in range(k): t=i/(k-1); p=C[int(round(lerp(t0,t1,t)*29))]; a=lerp(a0,a1,t**1.3); l=lerp(l0,l1,math.sin(PI*(.18+.52*t))); P.add(piuma(p+np.array((0,-.01,.012*riga-.01)),(math.cos(a),math.sin(a),-.10),l,w,(0,0,1),.05),sl)
    P.add(tubo([(0,0,0),(-.03,-.01,.03)],[.045,.03],8),'oro'); P.add(sfera((.16,.205,-.035),(.030,.030,.026),10,7),'gemma'); return P,3400
# ================================================================ ABISSO (leggendaria): signore degli abissi
def abisso_t():
    P=Pz('abisso_t'); K=[(.10,.19),(.02,.235),(-.08,.225),(-.16,.15),(-.20,.05)]; T=[(.13,.33),(.02,.47),(-.14,.45),(-.29,.31),(-.36,.10)]; pol=[]
    for i in range(5):
        pol.append(T[i])
        if i<4: pol.append(((T[i][0]+T[i+1][0])/2*.86+(K[i][0]+K[i+1][0])/2*.14,(T[i][1]+T[i+1][1])/2*.80+(K[i][1]+K[i+1][1])/2*.20))
    P.add(piastra(pol+K[::-1],.012,.003,'yz'),'stoffa')
    for k,t in zip(K,T): P.add(tubo([(0,k[1]-.02,k[0]),(0,(k[1]+t[1])/2,(k[0]+t[0])/2),(0,t[1]+.02,t[0])],[.018,.013,.003],7),'gemma')
    P.add(tubo([(0,.205,.10),(0,.36,.17),(.0,.42,.32),(0,.33,.41)],[.017,.013,.010,.008],7,16),'cuoio'); P.add(sfera((0,.285,.415),(.046,.052,.046),12,8),'gemma'); P.add(tornio([(.022,.325),(.030,.318),(.018,.34)],10,(0,0,.415)),'oro')
    for s in (-1,1):
        pin=[(.0,-.05),(.05,.10),(.17,.17),(.12,.07),(.21,.05),(.12,-.01),(.16,-.09),(.06,-.07)]; q=piastra([(x,y) for x,y in pin],.012,.003,'xy'); q=muovi(q,rotm((0,1,0),.6),(.165,.05,-.02)); P.add(q if s>0 else specchia(q),'stoffa')
    fascia(P,'oro',.082,.110); return P,2500
def abisso_s():
    """conchiglia a spirale con coralli"""
    P=Pz('abisso_s'); G=[];
    for i in range(46): t=i/45; a=t*TAU*2.2; r=.092*(1-t)**1.0+.004; G.append((.028+.155*t,.02+math.cos(a)*r*.62,math.sin(a)*r*.62))
    P.add(cupola(.120,.095,.118),'osso'); P.add(tubo(G,[.074,.050,.028,.006],9,60,bugna=lambda t,a:1+.07*math.sin(t*120)),'osso'); orlo(P,'oro')
    def ramo(o,d,l,r,liv):
        o=np.array(o,float); d=np.array(d,float); d/=np.linalg.norm(d); e=o+d*l; P.add(tubo([o,(o+e)/2+np.array((.008,0,.008)),e],[r,r*.85,r*.6],6,6),'stoffa3'); P.add(sfera(e,r*.8,6,4),'stoffa3',ol=False)
        if liv:
            for q in (-1,1): ramo(o+d*l*.75,d+np.array((.45*q,.1,.55*q)),l*.7,r*.72,liv-1)
    ramo((.0,.06,-.05),(.1,1,-.5),.10,.017,2); ramo((.02,.06,.05),(.15,1,.55),.085,.015,1); P.add(sfera((.06,.06,.075),.022,9,6),'gemma'); return P,2600
def abisso_c():
    P=Pz('abisso_c'); o=np.array((0,-.14,.146))
    for g in (0,1):
        for i in range(7): a=lerp(-1.15,1.15,i/6); d=np.array((math.sin(a),math.cos(a)*(1 if g==0 else -1),0)); P.add(tubo([o+np.array((0,-.03 if g==0 else -.03,0)),o+d*.06+np.array((0,-.02,.012 if g else -.004)),o+d*(.115 if g==0 else .075)+np.array((0,-.02,.022 if g else -.016))],[.008,.018,.016],6,8,flat=.6,su=(0,0,1)),'osso')
    P.add(sfera(o+np.array((0,-.02,.034)),.034,12,8),'gemma'); return P,1300
def abisso_d():
    """un tentacolo; il gioco ne monta sei"""
    P=Pz('abisso_d'); C=[(0,0,0),(.10,.06,-.10),(.26,.0,-.16),(.40,-.16,-.13),(.52,-.14,-.02),(.56,.0,.03),(.49,.06,.05)]; P.add(tubo(C,[.052,.050,.042,.032,.022,.014,.005],9,34),'stoffa'); c=cr(C,34)
    for i in range(3,31): r=np.interp(i/33,np.linspace(0,1,7),[.052,.050,.042,.032,.022,.014,.005]); P.add(sfera(c[i]+np.array((0,-r*.80,r*.35)),(r*.42,r*.34,r*.42),7,4),'gemma' if i%4==0 else 'stoffa2',ol=False)
    return P,1500
# ================================================================ OMBRA E ORO (leggendaria): re delle ombre
def ombra_t():
    P=Pz('ombra_t'); P.add(tornio([(.176,.075),(.190,.085),(.186,.150),(.176,.155)],30,sz=1.08),'oro')
    for i,a,o,d in giro(11,.184,.14,0):
        f=max(0,math.cos(a)); l=(.30 if i%2==0 else .16)+.10*f**4; o=o*np.array((1,1,1.08)); P.add(tubo([o,o+d*.05+np.array((0,l*.5,0)),o+d*.015+np.array((0,l,0))],[.032,.022,.002],5,9,flat=.55,su=tuple(d)),'oro'); P.add(muovi(gemma_((0,0,0),(.015,.024,.012)),base(tuple(d)),o+d*.008+np.array((0,-.03,0))),'gemma',ol=False)
    q=piastra([(-.150,.075),(-.125,.030),(-.045,.010),(0,-.075),(.045,.010),(.125,.030),(.150,.075),(.0,.10)],.014,.004,'xy'); W=q[0]; W[:,2]+=.198-(W[:,0]**2)*3.2; P.add((W,q[1]),'oro'); return P,2100
def ombra_s():
    """teschio d'oro con le corna"""
    P=Pz('ombra_s'); P.add(cupola(.126,.095,.122),'scuro'); orlo(P); o=np.array((.085,.050,.0)); R=rotm((0,1,0),PI/2-.25)
    T=scolpisci([sfera((0,.035,0),(.078,.074,.082),14,9),sfera((0,-.028,.030),(.052,.042,.050)),sfera((-.050,-.005,.040),(.026,.022,.026)),sfera((.050,-.005,.040),(.026,.022,.026))],.008,700,2); P.add(muovi(T,R,o),'oro')
    for s in (-1,1): P.add(muovi(sfera((s*.030,.018,.070),(.020,.022,.016),9,6),R,o),'gemma',ol=False); P.add(muovi(tubo([(s*.060,.070,-.01),(s*.125,.115,-.01),(s*.140,.200,.02),(s*.095,.255,.05)],[.025,.022,.014,.002],8,14),R,o),'oro')
    P.add(muovi(tubo([(0,-.004,.080),(0,-.022,.082)],[.010,.007],5),R,o),'scuro',ol=False)
    for k in range(-2,3): P.add(muovi(scatola((k*.016,-.062,.064-abs(k)*.006),(.012,.026,.012),.003),R,o),'osso',ol=False)
    return P,1900
def ombra_c():
    P=Pz('ombra_c'); o=np.array((0,-.135,.148)); q=piastra([(-.10,0),(-.05,.042),(0,.054),(.05,.042),(.10,0),(.05,-.042),(0,-.054),(-.05,-.042)],.022,.006,'xy'); P.add(muovi(q,None,o),'oro'); P.add(sfera(o+np.array((0,0,.010)),(.034,.036,.020),12,8),'gemma'); P.add(sfera(o+np.array((0,0,.028)),(.007,.028,.006),7,5),'scuro',ol=False)
    for a in (2.3,1.57,.84,-.84,-1.57,-2.3): d=np.array((math.cos(a),math.sin(a),0)); P.add(tubo([o+d*np.array((.09,.055,0)),o+d*np.array((.14,.13,0))+np.array((0,0,-.012))],[.011,.002],6),'oro')
    return P,900
def ombra_d():
    """una lama sospesa; il gioco ne monta cinque a ventaglio"""
    P=Pz('ombra_d'); P.add(lama([(0,.10),(0,.45),(0,.80)],[(.030,0),(.058,.5),(.002,1)],[(.030,0),(.058,.5),(.002,1)],[(.020,0),(.022,.5),(.003,1)],18),'oro'); P.add(lama([(0,.13),(0,.42),(0,.70)],[(.014,0),(.022,.5),(.002,1)],[(.014,0),(.022,.5),(.002,1)],[(.026,0),(.028,.5),(.004,1)],14),'scuro',ol=False)
    P.add(tubo([(0,.09,-.095),(0,.105,0),(0,.09,.095)],[.006,.020,.006],8,12),'oro'); P.add(tubo([(0,-.06,0),(0,.09,0)],[.014,.014],8),'scuro'); P.add(sfera((0,-.075,0),.024,10,7),'oro'); P.add(gemma_((0,0,0),(.016,.016,.014)) if False else sfera((.018,.105,0),(.010,.018,.018),8,5),'gemma',ol=False); return P,520
TEMI={k:globals()[k] for k in 'gelo_t gelo_s smeraldo_t smeraldo_s rubino_t rubino_s rubino_c brace_t brace_s brace_c reale_t reale_s reale_c avorio_t avorio_a avorio_s avorio_c avorio_d abisso_t abisso_s abisso_c abisso_d ombra_t ombra_s ombra_c ombra_d'.split()}
PAL_TEMI=dict(gemma=0x8fe6ff)
