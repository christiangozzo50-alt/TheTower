"""Famigli: una creaturina per ogni eroe. Misure piccole (circa 1 unità), guardano avanti (+z), l'origine di ogni pezzo è il suo snodo.
_c corpo · _t testa · _a ala destra (+x, l'altra si specchia nel gioco) · _k coda · _o ornamento del secondo livello. Gli occhi li fa il gioco, così può chiuderli.
pelo manto · lana pancia · capelli parti scure · stoffa/oro ornamenti · bocca interno orecchie · gemma ciò che brilla"""
from lib import *
def Pz(n): return Pezzo(n)
def zampe(P,L,slot='pelo',punta='lana',r=.062):
    for x,y,z,l in L: P.add(scolpisci([tubo([(x,y,z),(x,y-l*.6,z+.01),(x,y-l,z+.03)],[r*1.15,r*.95,r],8),sfera((x,y-l-.01,z+.05),(r*1.1,r*.8,r*1.35))],.014,170,2),slot); P.add(sfera((x,y-l-.02,z+.10),(r*.85,r*.55,r*.7),8,5),punta,ol=False)
def quad(n,pancia='lana',r=.22,l=.17,extra=None):
    """corpicino a quattro zampe, raccolto in volo"""
    P=Pz(n); P.add(scolpisci([sfera((0,.02,.08),(r,r*1.02,r*.95)),sfera((0,-.01,-.14),(r*.95,r*.95,r)),sfera((0,.14,.14),(r*.6,r*.6,r*.55))],.02,620,3),'pelo'); P.add(sfera((0,-.03,.15),(r*.72,r*.80,r*.80),12,8),pancia,ol=False)
    zampe(P,[(-.12,-.08,.16,l),(.12,-.08,.16,l),(-.12,-.09,-.18,l*.9),(.12,-.09,-.18,l*.9)]); return P
def muso(P,z=.20,y=-.05,r=.10,slot='lana',naso=.035):
    P.add(sfera((0,y,z),(r*1.15,r*.80,r*.9),12,8),slot,ol=False); P.add(sfera((0,y+r*.45,z+r*.78),(naso*1.2,naso*.85,naso*.8),8,6),'scuro',ol=False); P.add(tubo([(-r*.45,y-r*.28,z+r*.62),(0,y-r*.12,z+r*.86),(r*.45,y-r*.28,z+r*.62)],[.009,.011,.009],5),'scuro',ol=False)
def orecchie(P,x,y,h,w,incl=.25,z=0,tonde=False,slot='pelo',dentro='bocca',punta=None):
    for s in (-1,1):
        if tonde: P.add(sfera((s*x,y,z),(w,h,w*.5),12,8),slot); P.add(sfera((s*x,y,z+w*.32),(w*.62,h*.62,w*.35),9,6),dentro,ol=False)
        else:
            a=(s*x,y,z); b=(s*(x+incl*h),y+h,z-.02); P.add(tubo([a,tuple(lerp(a[i],b[i],.5)+(s*w*.12 if i==0 else 0) for i in range(3)),b],[w,w*.72,.006],8,10,flat=.5,su=(0,0,1)),slot); c=(s*(x+.1*incl*h),y+h*.10,z+w*.34); d=(s*(x+incl*h*.75),y+h*.74,z+w*.10); P.add(tubo([c,d],[w*.58,.005],6,6,flat=.35,su=(0,0,1)),dentro,ol=False)
            if punta: e=(s*(x+incl*h*.62),y+h*.62,z-.012); P.add(tubo([e,b],[w*.62,.008],7,flat=.55,su=(0,0,1)),punta,ol=False)
def piume(n,k,L,w,a0,a1,slot='lana',slot2=None,osso='pelo',curva=.10,sp=.30):
    """ala di piume: ventaglio dalla spalla, le più lunghe in punta"""
    P=Pz(n); sp_=[(.0,.0,0),(L*.28,L*.22,-.01),(L*.50,L*.20,-.02)]; P.add(tubo(sp_,[w*.75,w*.80,w*.5],8,10),osso)
    for i in range(k):
        t=i/(k-1); a=lerp(a0,a1,t); o=np.array((lerp(.05,L*.50,t),lerp(.02,L*.20,math.sin(t*PI/2)),-.01-.006*i)); l=L*lerp(.42,.78,t); d=np.array((math.cos(a),math.sin(a),-.05)); m=o+d*l*.5+np.array((0,-curva*l*.3,0))
        P.add(tubo([o,m,o+d*l],[w*.45,w*.62,.012],7,10,flat=sp,su=(0,0,1)),slot if (slot2 is None or i%2) else slot2)
    for i in range(k-1): t=(i+.5)/(k-1); o=np.array((lerp(.06,L*.48,t),lerp(.02,L*.19,t),.022)); a=lerp(a0,a1,t); d=np.array((math.cos(a),math.sin(a),0)); P.add(tubo([o,o+d*L*.26],[w*.42,.01],6,flat=.35,su=(0,0,1)),osso,ol=False)
    return P
def membrana(n,L,dita,slot='pelo',tela='stoffa',art=True):
    """ala di pelle: braccio, dita, tela smerlata"""
    P=Pz(n); G=(L*.34,L*.40,0); P.add(tubo([(0,0,0),(L*.16,L*.24,0),G],[.036,.030,.026],7),slot); pts=[(0,-.02)]
    for i,(a,l) in enumerate(dita):
        e=(G[0]+math.cos(a)*l*L,G[1]+math.sin(a)*l*L,0); P.add(tubo([G,((G[0]+e[0])/2,(G[1]+e[1])/2+.02,0),e],[.022,.017,.006],6),slot)
    E=[(G[0]+math.cos(a)*l*L,G[1]+math.sin(a)*l*L) for a,l in dita][::-1]; poly=[(0.0,-.03)]
    for i,e in enumerate(E):
        p=poly[-1] if i else (0,-.03); mx,my=(p[0]+e[0])/2,(p[1]+e[1])/2; poly.append((lerp(mx,G[0],.26),lerp(my,G[1],.26))); poly.append(e)
    poly.append(G[:2]); P.add(piastra(poly,.012,.002,'xy'),tela)
    if art: P.add(tubo([G,(G[0]-.01,G[1]+.08,0)],[.018,.003],6),'osso',ol=False)
    return P
def uccello(n,r=.21,pancia='lana',coda='pelo',zampe_='stoffa3',macchie=0):
    P=Pz(n); P.add(scolpisci([sfera((0,0,.02),(r,r*1.12,r)),sfera((0,-.10,-.12),(r*.72,r*.70,r*.85)),sfera((0,.15,.06),(r*.70,r*.6,r*.66))],.02,560,3),'pelo'); P.add(sfera((0,-.01,.085),(r*.78,r*.96,r*.76),12,9),pancia,ol=False)
    for i in range(macchie): a=(i%3-1)*.5; y=.07-.085*(i//3); P.add(sfera((math.sin(a)*r*.72,y,.085+math.cos(a)*r*.74),(.026,.018,.012),6,4),'capelli',ol=False)
    for s in (-1,1):
        P.add(tubo([(s*.07,-.18,.03),(s*.075,-.26,.07)],[.026,.020],6),zampe_,ol=False)
        for k in (-1,0,1): P.add(tubo([(s*.075,-.26,.07),(s*.075+k*.030,-.285,.115)],[.016,.005],5),zampe_,ol=False)
    return P
def coda_piume(n,k,L,w,ap,slot='pelo',slot2=None):
    P=Pz(n)
    for i in range(k): a=(i/(k-1)-.5)*ap; d=np.array((math.sin(a),-.18,-math.cos(a))); P.add(tubo([(0,0,0),d*L*.5,d*L],[w*.5,w*.72,.014],7,8,flat=.28,su=(0,1,0)),slot if i%2 or not slot2 else slot2)
    return P
def becco(P,y,z,l,r,giu=.05,slot='stoffa3'): P.add(tubo([(0,y,z),(0,y-.005,z+l*.55),(0,y-giu,z+l)],[r,r*.72,.006],9,9,flat=.85,su=(0,1,0)),slot)
# ---------------------------------------------------------------- leoncino alato (cavaliere)
def leo_c(): return quad('leo_c'),1700
def leo_t():
    P=Pz('leo_t'); P.add(scolpisci([sfera((0,.06,.02),(.25,.225,.215),16,10),sfera((-.09,-.02,.12),(.10,.08,.09)),sfera((.09,-.02,.12),(.10,.08,.09))],.018,560,3),'pelo'); muso(P,.18,-.02,.10); orecchie(P,.17,.24,.075,.075,tonde=True); P.add(scolpisci([sfera((math.sin(a)*.15,.22+math.cos(a)*.07,.02+.05*math.cos(a)),(.07,.09,.07)) for a in (-1.2,-.4,.4,1.2)],.02,180,2),'capelli'); return P,1900
def leo_a(): return piume('leo_a',6,.62,.085,-1.15,.55,'lana',None,'oro'),1500
def leo_k():
    P=Pz('leo_k'); P.add(tubo([(0,0,0),(0,.02,-.16),(0,.14,-.28),(0,.27,-.27)],[.036,.030,.026,.024],7),'pelo'); P.add(scolpisci([sfera((0,.31,-.27),(.065,.085,.065)),sfera((0,.39,-.29),(.03,.05,.03))],.014,140,2),'capelli'); return P,420
def leo_o():
    """criniera folta e coroncina"""
    P=Pz('leo_o')
    for giro,(R,z,k,l) in enumerate(((.235,-.02,13,.15),(.20,-.11,11,.17))):
        for i in range(k): a=TAU*i/k+giro*.25; d=np.array((math.sin(a),math.cos(a),0)); o=np.array((0,.05,z))+d*R*.86; P.add(tubo([o,o+d*l*.55+np.array((0,0,-.03)),o+d*l+np.array((0,-.02,-.10))],[.075,.065,.008],7,8),'capelli' if (i+giro)%2 else 'stoffa')
    P.add(tornio([(.095,.275),(.105,.285),(.105,.325),(.095,.33)],14),'oro')
    for i in range(5): a=TAU*i/5; P.add(muovi(piastra([(-.034,0),(.034,0),(0,.085)],.018,.003,'xy'),base((math.sin(a),0,math.cos(a))),(math.sin(a)*.097,.32,math.cos(a)*.097)),'oro')
    P.add(sfera((0,.305,.108),.024,7,5),'gemma',ol=False); return P,2500
# ---------------------------------------------------------------- lupetto (berserker)
def lup_c():
    P=quad('lup_c',r=.205,l=.20); P.add(scolpisci([sfera((math.sin(a)*.15,.10+math.cos(a)*.09,.16),(.085,.095,.07)) for a in np.linspace(0,TAU,9)[:-1]],.02,260,2),'lana'); return P,2000
def lup_t():
    P=Pz('lup_t'); P.add(scolpisci([sfera((0,.06,0),(.225,.205,.20),16,10),sfera((0,-.015,.18),(.095,.080,.13)),sfera((-.17,-.02,.03),(.09,.10,.07)),sfera((.17,-.02,.03),(.09,.10,.07))],.018,640,3),'pelo'); P.add(sfera((0,-.04,.20),(.082,.062,.11),11,7),'lana',ol=False); P.add(sfera((0,.018,.315),(.036,.028,.026),8,6),'scuro',ol=False)
    for s in (-1,1): P.add(piastra([(s*.030,-.075),(s*.062,-.075),(s*.046,-.125)],.022,.003,'xy'),'bianco',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,.26)),)+P.p[-1][1:]; P.add(tubo([(s*.04,.175,.165),(s*.13,.205,.135)],[.020,.010],6),'capelli',ol=False)
    orecchie(P,.125,.20,.22,.080,.18,-.02,punta='capelli'); return P,2300
def lup_k():
    P=Pz('lup_k'); P.add(scolpisci([tubo([(0,0,0),(0,.06,-.14),(0,.18,-.25),(0,.34,-.26)],[.05,.085,.095,.03],9,12)],.016,320,2),'pelo'); P.add(tubo([(0,.22,-.262),(0,.30,-.268),(0,.40,-.25)],[.082,.062,.006],8,6),'lana'); return P,520
def lup_o():
    """collare a punte, pittura di guerra"""
    P=Pz('lup_o'); P.add(tornio([(.150,-.205),(.168,-.195),(.168,-.150),(.150,-.140)],20,(0,0,-.03),sz=.95),'cuoio')
    for i in range(9): a=TAU*i/9; P.add(muovi(tornio([(.024,0),(.019,.015),(.002,.065)],7),base((math.sin(a),0,math.cos(a)))@euler(PI/2),(math.sin(a)*.162,-.172,-.03+math.cos(a)*.154)),'acciaio')
    for s in (-1,1):
        for k in (0,1): P.add(tubo([(s*(.150+.045*k),.015-.02*k,.160-.045*k),(s*(.165+.045*k),-.055-.02*k,.130-.045*k)],[.014,.009],6),'stoffa',ol=False)
    P.add(tubo([(0,.255,.09),(0,.268,.02),(0,.245,-.08)],[.022,.030,.012],7,flat=.5,su=(0,1,0)),'stoffa',ol=False); return P,1100
# ---------------------------------------------------------------- pegaso (lanciere)
def peg_c(): return quad('peg_c',r=.19,l=.24),1700
def peg_t():
    P=Pz('peg_t'); P.add(scolpisci([tubo([(0,-.12,-.08),(0,.02,-.02)],[.12,.12],8),sfera((0,.10,0),(.175,.175,.175),14,9),sfera((0,.02,.16),(.10,.095,.13)),sfera((0,-.02,.24),(.095,.080,.07))],.018,620,3),'pelo'); P.add(sfera((0,-.03,.255),(.088,.068,.062),11,7),'lana',ol=False)
    for s in (-1,1): P.add(sfera((s*.038,-.01,.312),(.014,.012,.008),6,4),'scuro',ol=False)
    orecchie(P,.10,.235,.14,.050,.15,-.02)
    for i in range(7): t=i/6; a=lerp(.5,-2.25,t); o=np.array((0,.08+math.sin(a+PI/2+.35)*.155,-.02-math.cos(a+PI/2+.35)*-.0-.16*t-.02)); P.add(tubo([o+np.array((0,.02,.03)),o+np.array((.05*(-1)**i,.02,-.07)),o+np.array((.10*(-1)**i,-.08,-.13))],[.048,.052,.008],7,8),'capelli' if i%2 else 'stoffa')
    P.add(tubo([(0,.265,.04),(.03,.24,.13),(.05,.16,.18)],[.045,.038,.006],7,8),'capelli'); return P,2300
def peg_a(): return piume('peg_a',7,.72,.085,-1.05,.70,'lana','stoffa','pelo'),1700
def peg_k():
    P=Pz('peg_k')
    for i,(x,h) in enumerate(((0,.0),(.05,-.04),(-.05,-.04),(.0,-.09))): P.add(tubo([(0,0,0),(x,.05+h*.4,-.13),(x*2,-.06+h,-.28),(x*2.4,-.22+h,-.31)],[.035,.055,.048,.006],7,12),'capelli' if i%2 else 'stoffa')
    return P,560
def peg_o():
    """testiera d'acciaio col corno e pennacchio"""
    P=Pz('peg_o'); P.add(sfera((0,.195,.0),(.165,.105,.150),14,9),'acciaio'); P.add(tubo([(0,.235,.11),(0,.14,.175),(0,.07,.235)],[.050,.042,.026],7,8,flat=.5,su=(0,.6,1)),'acciaio'); P.add(tubo([(-.162,.17,.02),(0,.205,.150),(.162,.17,.02)],[.014]*3,6,12),'oro',ol=False)
    P.add(tornio([(.040,0),(.036,.03),(.004,.30)],9),'oro'); P.p[-1]=(muovi((P.p[-1][0],P.p[-1][1]),euler(.75),(0,.235,.15))[0],)+P.p[-1][1:]
    for i in range(5): t=i/4; P.add(tubo([(0,.27-.02*i,-.02-.05*i),(0,.40-.05*i,-.08-.06*i),(0,.40-.09*i,-.18-.06*i)],[.028,.042,.006],7,8),'stoffa3')
    return P,1500
# ---------------------------------------------------------------- pipistrello (assassino)
def pip_c():
    P=Pz('pip_c'); P.add(scolpisci([sfera((0,-.02,0),(.165,.185,.155)),sfera((0,.09,.02),(.13,.10,.12))],.018,360,3),'pelo'); P.add(sfera((0,-.02,.055),(.12,.14,.115),11,8),'lana',ol=False)
    for s in (-1,1): P.add(tubo([(s*.06,-.17,.02),(s*.065,-.24,.05)],[.026,.014],6),'capelli')
    return P,800
def pip_t():
    P=Pz('pip_t'); P.add(scolpisci([sfera((0,.08,0),(.235,.205,.20),16,10),sfera((0,.02,.14),(.085,.06,.08))],.018,520,3),'pelo'); P.add(sfera((0,.045,.205),(.032,.026,.022),8,5),'bocca',ol=False); P.add(tubo([(-.075,-.005,.185),(0,-.022,.215),(.075,-.005,.185)],[.009,.011,.009],5),'scuro',ol=False)
    for s in (-1,1): P.add(piastra([(s*.030,-.010),(s*.058,-.004),(s*.042,-.062)],.016,.003,'xy'),'bianco',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,.200)),)+P.p[-1][1:]
    orecchie(P,.135,.20,.30,.110,.22,-.01); return P,1900
def pip_a(): return membrana('pip_a',.86,[(.95,.52),(.30,.72),(-.38,.66),(-1.02,.56)]),1500
def pip_o():
    """cappuccio e sciarpa da ladro"""
    P=Pz('pip_o'); P.add(tornio([(.155,-.115),(.185,-.10),(.19,-.05),(.165,-.03)],18,(0,0,.01),sz=.92),'stoffa'); P.add(tubo([(.06,-.09,-.14),(.10,-.12,-.28),(.06,-.20,-.40),(.12,-.24,-.50)],[.045,.05,.045,.008],7,12,flat=.4,su=(0,1,0)),'stoffa'); P.add(tubo([(-.04,-.09,-.14),(-.08,-.16,-.25),(-.04,-.27,-.33)],[.04,.045,.008],7,10,flat=.4,su=(0,1,0)),'stoffa')
    P.add(scolpisci([sfera((-.09,.095,.10),(.125,.065,.095)),sfera((.09,.095,.10),(.125,.065,.095)),sfera((0,.10,0),(.245,.046,.21))],.014,420,2),'capelli'); P.add(sfera((0,-.075,.185),.030,8,6),'gemma',ol=False); return P,1300
# ---------------------------------------------------------------- draghetto (mago del fuoco)
def dra_c():
    P=Pz('dra_c'); P.add(scolpisci([sfera((0,-.02,.02),(.205,.215,.195)),sfera((0,-.10,-.10),(.16,.14,.16)),sfera((0,.12,.06),(.12,.10,.11))],.02,520,3),'pelo'); P.add(sfera((0,-.03,.085),(.145,.175,.145),12,9),'lana',ol=False)
    for i in range(4): y=.07-.07*i; P.add(tubo([(-.10,y,.195-.02*abs(i-1.5)),(0,y-.012,.228-.015*abs(i-1.5)),(.10,y,.195-.02*abs(i-1.5))],[.007,.009,.007],5),'stoffa3',ol=False)
    zampe(P,[(-.13,.02,.12,.09),(.13,.02,.12,.09),(-.12,-.14,0,.12),(.12,-.14,0,.12)],'pelo','stoffa3',.055)
    for i in range(3): P.add(tubo([(0,.15-.11*i,-.12-.055*i),(0,.21-.11*i,-.19-.055*i)],[.045,.004],6,flat=.5,su=(1,0,0)),'stoffa3')
    return P,2100
def dra_t():
    P=Pz('dra_t'); P.add(scolpisci([sfera((0,.08,0),(.23,.205,.205),16,10),sfera((0,.02,.17),(.130,.092,.12)),sfera((-.05,.065,.27),(.035,.03,.03)),sfera((.05,.065,.27),(.035,.03,.03))],.018,620,3),'pelo'); P.add(sfera((0,-.028,.165),(.112,.052,.115),11,7),'lana',ol=False)
    for s in (-1,1):
        P.add(sfera((s*.05,.075,.296),(.012,.010,.008),6,4),'scuro',ol=False); P.add(tubo([(s*.11,.235,-.05),(s*.15,.33,-.12),(s*.14,.42,-.14)],[.042,.030,.005],7,8),'stoffa3')
        P.add(piastra([(0,0),(s*.17,.07),(s*.12,.0),(s*.15,-.07),(0,-.06)],.016,.003,'xy'),'stoffa'); P.p[-1]=(P.p[-1][0]+np.array((s*.195,.07,-.05)),)+P.p[-1][1:]
    return P,2000
def dra_a(): return membrana('dra_a',.66,[(1.0,.50),(.28,.70),(-.48,.60)],'pelo','stoffa3'),1200
def dra_k():
    P=Pz('dra_k'); P.add(tubo([(0,0,0),(0,-.05,-.15),(0,-.02,-.30),(0,.10,-.40)],[.095,.070,.045,.026],9,16),'pelo'); P.add(muovi(rumore(tornio([(.02,0),(.062,.07),(.045,.14),(.004,.24)],9),.008,8),euler(-.5),(0,.10,-.40)),'gemma',ol=False); return P,460
def dra_o():
    """corna lunghe e collana con rubino"""
    P=Pz('dra_o')
    for s in (-1,1): P.add(tubo([(s*.125,.23,-.06),(s*.21,.36,-.16),(s*.26,.50,-.13),(s*.22,.60,-.04)],[.052,.044,.028,.004],8,16),'osso'); P.add(toro((s*.175,.30,-.11),.052,.014,'y',12,5),'oro',ol=False); P.add(tubo([(s*.07,.235,.10),(s*.075,.30,.09)],[.030,.003],6),'osso')
    P.add(tornio([(.145,-.135),(.168,-.125),(.168,-.095),(.145,-.085)],20,(0,0,.02),sz=.95),'oro'); P.add(muovi(gemma_((0,0,0),(.045,.058,.028),6),None,(0,-.145,.195)),'gemma'); P.add(toro((0,-.145,.185),.055,.012,'z',12,5),'oro',ol=False); return P,1400
# ---------------------------------------------------------------- volpe di neve (strega del gelo)
def vol_c(): return quad('vol_c',r=.185,l=.18),1700
def vol_t():
    P=Pz('vol_t'); P.add(scolpisci([sfera((0,.05,0),(.225,.185,.185),16,10),sfera((0,-.015,.17),(.070,.056,.12)),sfera((-.19,-.02,.02),(.085,.085,.06)),sfera((.19,-.02,.02),(.085,.085,.06))],.018,600,3),'pelo'); P.add(sfera((0,-.035,.17),(.062,.042,.11),10,7),'lana',ol=False); P.add(sfera((0,.005,.292),(.028,.023,.020),8,5),'scuro',ol=False)
    orecchie(P,.125,.17,.25,.095,.22,-.01,punta='capelli'); return P,1900
def vol_k():
    P=Pz('vol_k')
    for s,(ax,l) in enumerate(((0,1.),(-.55,.86),(.55,.86))):
        e=lambda t,x=0: (math.sin(ax)*.30*t*l,.02+.34*t*t*l,-.30*math.sin(t*PI*.62)*l-.02); P.add(tubo([e(0),e(.3),e(.6),e(.82)],[.035,.085,.092,.066],9,10),'pelo'); P.add(tubo([e(.78),e(.92),e(1.08)],[.070,.050,.005],8,8),'capelli')
    return P,900
def vol_o():
    """diadema di ghiaccio e mantellina"""
    P=Pz('vol_o')
    for i,(x,h) in enumerate(((0,.17),(-.075,.12),(.075,.12),(-.14,.075),(.14,.075))): P.add(muovi(tornio([(.012,-.02),(.032,.02),(.026,h*.6),(.003,h)],6),euler(-.15,0,-x*2.6),(x,.215-abs(x)*.25,.085-abs(x)*.2)),'gemma')
    P.add(tubo([(-.165,.165,.06),(0,.212,.115),(.165,.165,.06)],[.016]*3,7,12),'acciaio'); P.add(tornio([(.10,-.06),(.155,-.085),(.215,-.145),(.225,-.18),(.19,-.15),(.12,-.09)],20,(0,0,-.03),sz=.95),'stoffa'); P.add(tornio([(.222,-.185),(.236,-.17),(.222,-.155)],20,(0,0,-.03),sz=.95),'lana',ol=False); P.add(sfera((0,-.085,.135),.030,8,6),'gemma',ol=False); return P,1300
# ---------------------------------------------------------------- nuvoletta (evocatore del fulmine)
def nuv_t():
    P=Pz('nuv_t'); P.add(scolpisci([sfera((0,.02,0),(.26,.20,.19),16,10),sfera((-.23,-.04,0),(.16,.14,.14)),sfera((.23,-.04,0),(.17,.15,.14)),sfera((-.12,.16,-.02),(.15,.14,.14)),sfera((.11,.19,-.02),(.17,.15,.15)),sfera((.0,-.07,-.02),(.24,.11,.16)),sfera((-.34,-.09,-.01),(.085,.075,.08)),sfera((.35,-.08,-.01),(.09,.08,.08))],.024,900,3),'pelo'); P.add(tubo([(-.06,-.06,.185),(0,-.035,.20),(.06,-.06,.185)],[.010,.013,.010],6),'scuro',ol=False)
    for s in (-1,1): P.add(tubo([(s*.055,.135,.185),(s*.15,.175,.150)],[.024,.014],7),'capelli',ol=False)
    return P,1500
def nuv_k():
    P=Pz('nuv_k')
    for x,k in ((0,1.),(-.17,.66),(.18,.72)): P.add(piastra([(x-.045*k,0),(x+.05*k,0),(x+.005*k,-.12*k),(x+.055*k,-.12*k),(x-.035*k,-.32*k),(x-.008*k,-.17*k),(x-.06*k,-.17*k)],.035,.005,'xy'),'gemma')
    return P,300
def nuv_o():
    """corona di saette e tamburi del tuono"""
    P=Pz('nuv_o')
    for i in range(5): a=(i-2)*.42; P.add(muovi(piastra([(-.030,0),(.034,0),(.006,.075),(.040,.075),(-.02,.20),(-.004,.105),(-.036,.105)],.028,.004,'xy'),euler(0,0,-a*.8),(math.sin(a)*.22,.235+math.cos(a)*.085,.0)),'gemma' if i%2==0 else 'oro')
    P.add(tubo([(-.20,.25,.02),(0,.315,.06),(.20,.25,.02)],[.020]*3,7,12),'oro')
    for s in (-1,1): c=(s*.47,.05,0); P.add(tornio([(.02,-.055),(.10,-.055),(.115,0),(.10,.055),(.02,.055)],14,c,asse='z'),'stoffa'); P.add(tornio([(.02,.056),(.082,.056),(.078,.066),(.02,.066)],14,c,asse='z'),'osso',ol=False); P.add(toro((c[0],c[1],.048),.095,.016,'z',14,5),'oro',ol=False)
    return P,1500
# ---------------------------------------------------------------- gufo del bosco (druido)
def guf_c(): return uccello('guf_c',.22,macchie=8),1400
def guf_t():
    P=Pz('guf_t'); P.add(scolpisci([sfera((0,.06,0),(.255,.205,.205),16,10),sfera((-.17,.20,.01),(.055,.10,.05)),sfera((.17,.20,.01),(.055,.10,.05))],.018,520,3),'pelo')
    for s in (-1,1): P.add(muovi(tornio([(.0,0),(.128,.0),(.140,-.02),(.10,-.05)],18),euler(PI/2,s*.22,0),(s*.105,.065,.168)),'lana',ol=False); P.add(tubo([(s*.02,.135,.205),(s*.13,.215,.170),(s*.22,.265,.06)],[.026,.028,.008],7,10),'capelli')
    becco(P,.035,.185,.085,.036,.045); return P,1500
def guf_a(): return piume('guf_a',6,.54,.095,-1.25,.35,'pelo','capelli','pelo'),1500
def guf_k(): return coda_piume('guf_k',4,.24,.075,.9,'pelo','capelli'),420
def guf_o():
    """corna di ramo con le foglie"""
    P=Pz('guf_o')
    for s in (-1,1):
        P.add(rumore(tubo([(s*.09,.22,0),(s*.17,.36,-.02),(s*.20,.52,.02)],[.034,.026,.010],7,12),.005,9),'cuoio'); P.add(tubo([(s*.16,.34,-.02),(s*.28,.40,0),(s*.33,.49,.02)],[.022,.018,.006],6,10),'cuoio')
        for x,y,z,r in ((.20,.54,.02,.3),(.335,.50,.02,-.5),(.25,.43,.03,1.2),(.12,.40,.02,2.4),(.14,.24,.06,.9)): P.add(muovi(piastra([(0,0),(.030,.035),(.026,.075),(0,.115),(-.026,.075),(-.030,.035)],.010,.003,'xy'),euler(.2,0,-s*r),(s*x,y,z)),'stoffa2')
    for i in range(8): a=TAU*i/8; P.add(muovi(piastra([(0,0),(.036,.04),(.030,.085),(0,.125),(-.030,.085),(-.036,.04)],.012,.003,'xy'),base((math.sin(a),-.5,math.cos(a)))@euler(0,0,PI),(math.sin(a)*.16,-.06,.02+math.cos(a)*.15)),'stoffa2')
    P.add(sfera((0,-.10,.19),.032,8,6),'gemma',ol=False); return P,1700
# ---------------------------------------------------------------- medusa stellare (astromante)
def med_t():
    P=Pz('med_t'); P.add(tornio([(.02,.30),(.14,.285),(.235,.215),(.28,.10),(.285,.0),(.265,-.045),(.235,-.02),(.22,.06),(.10,.12),(.02,.12)],26),'pelo'); P.add(tornio([(.272,-.03),(.292,-.01),(.272,.012)],26),'lana',ol=False); P.add(sfera((0,.03,.0),(.215,.13,.215),14,9),'lana')
    for i in range(13): a=TAU*i/13; P.add(sfera((math.sin(a)*.282,-.05,math.cos(a)*.282),(.032,.036,.026),7,5),'pelo',ol=False)
    for i,(a,h,r) in enumerate(((.5,.20,.026),(-.6,.23,.020),(1.5,.16,.020),(-1.4,.14,.026),(2.6,.20,.022),(-2.5,.22,.026),(.0,.28,.022))): q=.285*math.cos(h/.30*1.15)+.012; P.add(muovi(gemma_((0,0,0),(r,r,r*.5),5),base((math.sin(a),.4,math.cos(a))),(math.sin(a)*q,h,math.cos(a)*q)),'gemma',ol=False)
    P.add(tubo([(-.04,-.015,.212),(0,-.030,.222),(.04,-.015,.212)],[.008,.010,.008],5),'scuro',ol=False); return P,1900
def med_k():
    """un tentacolo, pende in giù"""
    P=Pz('med_k'); P.add(tubo([(0,0,0),(.035,-.10,0),(-.025,-.21,0),(.03,-.32,0),(0,-.42,0)],[.036,.030,.026,.020,.004],7,20),'lana')
    for i in range(3): P.add(sfera(((-1)**i*.02,-.09-.11*i,.026-.004*i),.014,6,4),'gemma',ol=False)
    return P,300
def med_o():
    """anelli come Saturno con lune e stelle"""
    P=Pz('med_o'); P.add(tornio([(.40,-.012),(.50,-.005),(.50,.005),(.40,.012)],40),'oro'); P.add(toro((0,0,0),.555,.012,'y',44,6),'gemma',ol=False)
    for i,(a,r,s) in enumerate(((.4,.555,.050),(2.3,.555,.036),(4.2,.555,.042))): P.add(rumore(sfera((math.sin(a)*r,0,math.cos(a)*r),s,9,7),.006,9,i),'lana' if i else 'stoffa3')
    return P,1300
# ---------------------------------------------------------------- teschietto (negromante)
def tes_t():
    P=Pz('tes_t'); P.add(scolpisci([sfera((0,.10,-.02),(.25,.225,.235),16,10),sfera((0,-.06,.10),(.135,.085,.115)),sfera((-.14,-.01,.12),(.07,.065,.065)),sfera((.14,-.01,.12),(.07,.065,.065))],.018,700,3),'osso')
    for s in (-1,1): P.add(sfera((s*.098,.075,.165),(.082,.088,.065),12,8),'scuro',ol=False)
    P.add(piastra([(-.026,-.005),(.026,-.005),(0,.055)],.03,.004,'xy'),'scuro',ol=False); P.p[-1]=(P.p[-1][0]+np.array((0,0,.208)),)+P.p[-1][1:]
    for i in range(5): P.add(scatola(((i-2)*.044,-.118,.188-.012*abs(i-2)),(.034,.055,.028),.008,1),'bianco',ol=False)
    P.add(tubo([(.06,.30,.07),(.10,.24,.13),(.075,.20,.165),(.125,.16,.175)],[.006,.009,.008,.004],5),'scuro',ol=False); return P,1800
def tes_m():
    P=Pz('tes_m'); P.add(scolpisci([tubo([(-.135,.03,-.06),(-.115,-.045,.05),(0,-.07,.13),(.115,-.045,.05),(.135,.03,-.06)],[.030,.036,.044,.036,.030],8,18)],.014,240,2),'osso')
    for i in range(4): P.add(scatola(((i-1.5)*.044,-.018,.135-.012*abs(i-1.5)),(.033,.045,.026),.008,1),'bianco',ol=False)
    return P,460
def tes_k():
    """fiamma che sale da dietro"""
    P=Pz('tes_k')
    for i,(x,h,z,r) in enumerate(((0,.46,-.05,.14),(-.13,.33,-.04,.10),(.13,.36,-.04,.10),(-.06,.28,-.14,.10),(.07,.30,-.14,.10))): P.add(muovi(rumore(tornio([(r*.5,0),(r,h*.24),(r*.75,h*.5),(r*.32,h*.78),(.004,h)],9),r*.28,8,i),euler(-.25,0,-x*1.6),(x,0,z)),'gemma',ol=False)
    return P,620
def tes_o():
    """corna nere, catene e terzo occhio"""
    P=Pz('tes_o')
    for s in (-1,1): P.add(rumore(tubo([(s*.17,.23,-.02),(s*.33,.30,-.02),(s*.40,.45,.04),(s*.32,.58,.10)],[.066,.054,.034,.004],8,16),.006,12),'capelli'); P.add(toro((s*.25,.268,-.02),.062,.014,'x',12,5),'oro',ol=False)
    P.add(muovi(gemma_((0,0,0),(.040,.055,.024),6),None,(0,.235,.195)),'gemma'); P.add(toro((0,.235,.185),.052,.011,'z',12,5),'oro',ol=False)
    for s in (-1,1):
        for i in range(4): P.add(muovi(toro((0,0,0),.026,.009,'z' if i%2 else 'x',8,4),None,(s*.235,-.04-.045*i,.02)),'acciaio2',ol=False)
    return P,1500
# ---------------------------------------------------------------- colomba di luce (paladino)
def col_c(): return uccello('col_c',.20,zampe_='bocca'),1300
def col_t():
    P=Pz('col_t'); P.add(scolpisci([sfera((0,.06,0),(.195,.185,.185),16,10),sfera((0,-.05,-.01),(.14,.10,.14))],.018,420,3),'pelo'); becco(P,.035,.165,.11,.036,.035)
    for s in (-1,1): P.add(sfera((s*.105,.0,.135),(.040,.026,.022),8,5),'bocca',ol=False)
    P.add(tubo([(0,.23,.02),(0,.29,-.06),(0,.28,-.14)],[.034,.034,.005],7,8),'lana'); return P,1100
def col_a(): return piume('col_a',7,.70,.080,-1.0,.75,'pelo','lana','pelo'),1700
def col_k(): return coda_piume('col_k',5,.30,.070,1.3,'pelo','lana'),480
def col_o():
    """aureola e corazzina"""
    P=Pz('col_o'); P.add(toro((0,.40,-.02),.165,.022,'y',28,7),'gemma',ol=False); P.add(toro((0,.40,-.02),.165,.030,'y',28,6,arco=TAU*.12,da=-.35),'oro',ol=False)
    for i in range(8): a=TAU*i/8; P.add(tubo([(math.sin(a)*.195,.40,-.02+math.cos(a)*.195),(math.sin(a)*.25,.405,-.02+math.cos(a)*.25)],[.012,.003],5),'oro',ol=False)
    P.add(scolpisci([sfera((0,-.17,.07),(.195,.135,.165))],.02,260,2),'acciaio'); P.add(tornio([(.185,-.115),(.20,-.10),(.185,-.085)],20,(0,0,.04),sz=.92),'oro'); P.add(scatola((0,-.175,.232),(.030,.13,.02),.006,1),'oro',ol=False); P.add(scatola((0,-.155,.232),(.095,.030,.02),.006,1),'oro',ol=False); return P,1300
# ---------------------------------------------------------------- falchetto (arciere)
def fal_c(): return uccello('fal_c',.19,macchie=9),1300
def fal_t():
    P=Pz('fal_t'); P.add(scolpisci([sfera((0,.06,0),(.20,.175,.19),16,10),sfera((0,-.04,-.02),(.14,.10,.14)),sfera((0,.06,.13),(.085,.07,.07))],.018,460,3),'pelo')
    for s in (-1,1): P.add(sfera((s*.115,.0,.115),(.055,.062,.045),9,6),'lana',ol=False); P.add(tubo([(s*.030,.140,.185),(s*.135,.165,.135)],[.026,.014],7),'capelli'); P.add(tubo([(s*.125,.045,.14),(s*.14,-.045,.115)],[.022,.006],6),'capelli',ol=False)
    becco(P,.055,.18,.105,.044,.075); return P,1300
def fal_a(): return piume('fal_a',7,.76,.075,-.85,.60,'pelo','capelli','pelo',sp=.26),1700
def fal_k(): return coda_piume('fal_k',5,.34,.065,.9,'pelo','capelli'),480
def fal_o():
    """cappuccio da falconiere con piuma e occhialoni"""
    P=Pz('fal_o'); P.add(sfera((0,.085,-.025),(.212,.185,.195),14,9),'cuoio2'); P.add(tubo([(0,.265,-.03),(.02,.36,-.09),(.05,.48,-.18)],[.020,.038,.005],7,10,flat=.45,su=(1,0,0)),'stoffa'); P.add(tubo([(0,.265,-.03),(-.04,.33,-.11),(-.06,.42,-.22)],[.018,.032,.005],7,10,flat=.45,su=(1,0,0)),'stoffa2')
    for s in (-1,1): P.add(toro((s*.085,.225,.115),.062,.018,'z',14,6),'oro'); P.add(muovi(tornio([(.0,0),(.052,.0),(.045,.012),(.0,.018)],12),euler(PI/2-.5),(s*.085,.225,.115)),'gemma',ol=False)
    P.add(tubo([(-.20,.20,.02),(0,.225,.12),(.20,.20,.02)],[.016]*3,7,10),'cuoio'); P.add(tornio([(.15,-.115),(.168,-.10),(.15,-.085)],16,(0,0,0)),'oro',ol=False); return P,1300
# ---------------------------------------------------------------- drago orientale (samurai)
def ser_t():
    P=Pz('ser_t'); P.add(scolpisci([sfera((0,.06,-.02),(.195,.165,.175),16,10),sfera((0,.01,.15),(.115,.080,.12)),sfera((-.05,.055,.245),(.038,.034,.034)),sfera((.05,.055,.245),(.038,.034,.034)),sfera((0,-.05,.11),(.095,.045,.11))],.018,620,3),'pelo'); P.add(sfera((0,-.06,.12),(.085,.035,.10),10,6),'lana',ol=False)
    for s in (-1,1):
        P.add(tubo([(s*.08,.19,-.05),(s*.12,.29,-.11),(s*.10,.38,-.13)],[.028,.022,.005],7,8),'osso'); P.add(tubo([(s*.115,.28,-.10),(s*.18,.33,-.09)],[.016,.004],6),'osso'); P.add(tubo([(s*.085,.03,.24),(s*.22,.05,.25),(s*.33,-.05,.16),(s*.42,-.02,.06)],[.014,.011,.008,.003],5,14),'stoffa3')
        for k in range(3): P.add(tubo([(s*.15,.06-.05*k,-.06),(s*.24,.06-.07*k,-.13),(s*.28,.03-.10*k,-.22)],[.040,.038,.006],7,8),'capelli'); P.add(sfera((s*.047,.062,.272),(.012,.010,.008),5,4),'scuro',ol=False)
    for k in range(3): P.add(tubo([((k-1)*.035,-.08,.14),((k-1)*.05,-.15,.12),((k-1)*.04,-.22,.08)],[.020,.018,.004],6,6),'capelli')
    return P,2500
def ser_s():
    """un anello del corpo, lungo z"""
    P=Pz('ser_s'); P.add(scolpisci([sfera((0,0,0),(.108,.112,.135),12,8)],.018,170,2),'pelo'); P.add(sfera((0,-.030,0),(.082,.088,.125),10,7),'lana',ol=False); P.add(tubo([(0,.085,.03),(0,.165,-.02),(0,.175,-.08)],[.040,.030,.004],6,6,flat=.5,su=(1,0,0)),'capelli'); return P,440
def ser_k():
    P=Pz('ser_k'); P.add(tubo([(0,0,.04),(0,0,-.08),(0,.02,-.17)],[.092,.065,.035],8,8),'pelo')
    for i in range(5): a=(i-2)*.5; P.add(tubo([(0,.02,-.15),(0,.02+math.sin(a)*.12,-.15-math.cos(a)*.15),(0,.02+math.sin(a)*.20,-.15-math.cos(a)*.27)],[.030,.036,.004],6,7,flat=.5,su=(1,0,0)),'capelli')
    return P,460
def ser_o():
    """perla del drago e cresta dorata"""
    P=Pz('ser_o'); P.add(sfera((0,.0,.50),.075,14,10),'gemma',ol=False); P.add(toro((0,0,.50),.098,.010,'z',18,5),'oro',ol=False)
    for k in range(5): a=(k-2)*.45; P.add(tubo([(math.sin(a)*.10,.19,-.01),(math.sin(a)*.19,.31-abs(a)*.05,-.05),(math.sin(a)*.25,.42-abs(a)*.09,-.12)],[.032,.034,.004],7,8),'oro')
    P.add(tornio([(.135,0),(.155,.015),(.155,.045),(.135,.06)],16),'oro'); P.p[-1]=(muovi((P.p[-1][0],P.p[-1][1]),euler(-PI/2),(0,.02,-.13))[0],)+P.p[-1][1:]; return P,1300
# ---------------------------------------------------------------- scimmietta sulla nuvola (monaco)
def sci_c():
    P=Pz('sci_c'); P.add(scolpisci([sfera((0,0,0),(.155,.175,.14)),sfera((0,.11,0),(.12,.09,.11))],.018,320,3),'pelo'); P.add(sfera((0,-.005,.05),(.11,.135,.105),11,8),'lana',ol=False)
    for s in (-1,1): P.add(scolpisci([tubo([(s*.08,-.11,.02),(s*.19,-.12,.12),(s*.07,-.16,.20)],[.062,.052,.045],8,10)],.015,180,2),'pelo'); P.add(sfera((s*.05,-.16,.22),(.048,.034,.058),8,5),'lana',ol=False)
    P.add(tornio([(.150,-.08),(.168,-.065),(.168,-.03),(.15,-.02)],18,sz=.92),'stoffa'); return P,1300
def sci_t():
    P=Pz('sci_t'); P.add(scolpisci([sfera((0,.09,0),(.215,.195,.19),16,10),sfera((0,.30,.0),(.04,.06,.04))],.018,460,3),'pelo'); P.add(scolpisci([sfera((-.075,.105,.12),(.095,.095,.085)),sfera((.075,.105,.12),(.095,.095,.085)),sfera((0,.02,.135),(.115,.075,.085))],.015,320,2),'lana',ol=False); P.add(sfera((0,.055,.222),(.024,.016,.012),7,5),'scuro',ol=False); P.add(tubo([(-.055,.005,.208),(0,-.018,.218),(.055,.005,.208)],[.008,.010,.008],5),'scuro',ol=False)
    orecchie(P,.215,.09,.075,.065,tonde=True); return P,1900
def sci_a():
    """braccio"""
    P=Pz('sci_a'); P.add(tubo([(0,0,0),(.09,-.07,.02),(.11,-.18,.07)],[.044,.038,.034],8,10),'pelo'); P.add(sfera((.112,-.205,.085),(.044,.040,.044),9,6),'lana'); P.add(toro((.108,-.165,.065),.040,.013,'y',12,5),'stoffa',ol=False); return P,380
def sci_k():
    P=Pz('sci_k'); P.add(tubo([(0,0,0),(0,-.02,-.16),(.05,.12,-.28),(.02,.30,-.26),(-.07,.33,-.20),(-.06,.25,-.19)],[.028,.027,.026,.024,.022,.016],7,26),'pelo'); return P,400
def sci_n():
    """la nuvola dorata"""
    P=Pz('sci_n'); P.add(scolpisci([sfera((0,0,0),(.27,.085,.21),14,8),sfera((-.20,.0,.04),(.13,.085,.12)),sfera((.21,-.01,.02),(.14,.09,.12)),sfera((0,.0,.15),(.15,.080,.10)),sfera((-.05,.0,-.16),(.15,.080,.10)),sfera((.10,.0,-.27),(.08,.05,.09)),sfera((.04,.01,-.38),(.045,.03,.07))],.022,620,3),'stoffa3'); return P,700
def sci_o():
    """cerchietto d'oro e sciarpa"""
    P=Pz('sci_o'); P.add(toro((0,.185,0),.196,.018,'y',26,7,sz=.92),'oro')
    for s in (-1,1): P.add(tubo([(s*.012,.185,.185),(s*.045,.235,.19),(s*.075,.205,.18)],[.015,.014,.006],6,8),'oro')
    P.add(tornio([(.13,-.10),(.158,-.085),(.162,-.045),(.14,-.03)],18,(0,0,.0),sz=.95),'stoffa'); P.add(tubo([(.04,-.07,-.13),(.08,-.06,-.26),(.02,-.14,-.38),(.08,-.16,-.50)],[.040,.046,.042,.008],7,12,flat=.4,su=(0,1,0)),'stoffa'); P.add(sfera((0,-.075,.152),.026,8,6),'gemma',ol=False); return P,1000
def bastone():
    """bastone d'oro della scimmietta"""
    P=Pz('bastone'); P.add(tubo([(-.36,0,0),(.36,0,0)],[.020]*2,8),'stoffa'); 
    for s in (-1,1): P.add(tubo([(s*.27,0,0),(s*.40,0,0)],[.030,.030],9),'oro')
    return P,200
# ---------------------------------------------------------------- ghiaccio (evoluzione)
def gelo():
    """cristalli che spuntano dalla schiena"""
    P=Pz('gelo')
    for i,(x,y,z,h,rx,rz) in enumerate(((0,.0,0,.34,-.55,0),(-.09,-.01,.02,.25,-.40,.45),(.09,-.01,.02,.26,-.40,-.45),(-.03,-.04,-.07,.24,-1.0,.2),(.05,-.04,-.07,.20,-1.0,-.3))): P.add(muovi(tornio([(.012,-.02),(.052,.04),(.044,h*.62),(.003,h)],6),euler(rx,0,rz),(x,y,z)),'gemma')
    return P,420
_N='leo_c leo_t leo_a leo_k leo_o lup_c lup_t lup_k lup_o peg_c peg_t peg_a peg_k peg_o pip_c pip_t pip_a pip_o dra_c dra_t dra_a dra_k dra_o vol_c vol_t vol_k vol_o nuv_t nuv_k nuv_o guf_c guf_t guf_a guf_k guf_o med_t med_k med_o tes_t tes_m tes_k tes_o col_c col_t col_a col_k col_o fal_c fal_t fal_a fal_k fal_o ser_t ser_s ser_k ser_o sci_c sci_t sci_a sci_k sci_n sci_o bastone gelo'.split()
FAMIGLI={k:globals()[k] for k in _N}; PAL_FAMIGLI=dict(gemma=0x7fe0ff)
