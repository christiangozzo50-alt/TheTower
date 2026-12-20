"""Le forme delle mosse speciali di tutti gli altri eroi e delle carte potenziamento (il Mago e le meteore sono in fuoco.py).
I colori NON stanno qui: ogni classe colora le stesse forme con la sua rampa (scuro, medio, caldo) nel gioco.
Forme pensate per la vista di lato del gioco: quelle "in piedi" stanno nel piano x-z di Blender (lo schermo),
i sigilli stanno a terra (piano x-y). Le armi di luce puntano verso +x.
Tipi di materiale: 'f' fiamma/energia che si consuma, 's' solido illuminato (rocce, ghiaccio, rovi, ossa, lame).
"""
from fx_lib import *
import random
def nz(p,f=1.,o=(0,0,0)): return noise.noise(Vector((p[0]*f+o[0],p[1]*f+o[1],p[2]*f+o[2])))
def ruota_z(P,a):
    c,s=math.cos(a),math.sin(a); return [(x*c-y*s,x*s+y*c,z) for x,y,z in P]
def sposta(F,d,scala=1.):
    F.P=[(x*scala+d[0],y*scala+d[1],z*scala+d[2]) for x,y,z in F.P]; return F

# ---------------------------------------------------------------- lame, vortici, armi di luce
def fendente():
    """mezzaluna nel piano dello schermo: arco di raggio 1 che guarda verso +x, punte sottili, bordo esterno caldo"""
    na,nv=44,5; V=[];UV=[];C=[]
    for i in range(na+1):
        t=i/na; a=lerp(-1.75,1.75,t); w=.30*math.sin(PI*t)**.7+.004
        for j in range(nv+1):
            v=j/nv; r=1-w*(1-v)   # v=1 bordo esterno
            V.append((r*math.cos(a),.0,r*math.sin(a))); UV.append((t,v)); C.append((.25+.75*v**1.6)*(.4+.6*math.sin(PI*t)**.5))
    F=[]
    for i in range(na):
        for j in range(nv):
            a=i*(nv+1)+j; F.append((a,a+1,a+nv+2,a+nv+1))
    return Forma().add(V,F,UV,C)
def vortice():
    """tromba d'aria: guscio a spirale aperto + tre nastri che salgono"""
    F=Forma(); nt,nf=22,26; V=[];UV=[];C=[]
    for i in range(nt+1):
        t=i/nt; r=lerp(.45,1.35,t**1.3)
        for j in range(nf+1):
            f=j/nf*TAU; rr=r*(1+.12*math.sin(4*f+t*9))
            V.append((rr*math.cos(f),rr*math.sin(f),t*2.6)); UV.append((t,j/nf)); C.append((.25+.75*(.5+.5*math.sin(3*f-t*11))**2)*(1-t*.55))
    Q=[]
    for i in range(nt):
        for j in range(nf):
            a=i*(nf+1)+j; Q.append((a,a+1,a+nf+2,a+nf+1))
    F.add(V,Q,UV,C)
    for k in range(3):
        P=[(lerp(.5,1.5,t)*math.cos(k*TAU/3+t*PI*3),lerp(.5,1.5,t)*math.sin(k*TAU/3+t*PI*3),t*2.8) for t in np.linspace(0,1,30)]
        F.unisci(tubo(P,[.05,.08,.03],6,1.,None,cal=lambda t,a:lerp(1.,.5,t)))
    return F
def lancia_luce():
    """lancia di luce verso +x: asta, lama a foglia, alette, spira di energia"""
    F=tubo([(-1.7,0,0),(.55,0,0)],[.045,.06,.05],8,1.,(0,1,0),cal=lambda t,a:lerp(.55,.9,t))
    F.unisci(tubo([(.5,0,0),(.75,0,0),(1.05,0,0),(1.45,0,0)],[.06,.2,.13,.005],10,1.,(0,1,0),cal=lambda t,a:1.,sp=.35))
    for s in (-1,1): F.unisci(lingua((.5,0,0),(-.45,0,s*1.),.38,.07,(-.15,0,0),8,6,1.,(0,1,0),1.,.4,.4))
    P=[(lerp(.4,-1.8,t),.14*math.cos(t*PI*7),.14*math.sin(t*PI*7)*(1-t*.3)) for t in np.linspace(0,1,40)]
    F.unisci(tubo(P,[.035,.03,.01],5,1.,None,cal=lambda t,a:lerp(1.,.2,t)))
    return F
def pugnale():
    F=tubo([(0,0,0),(.4,0,0),(.85,0,0)],[.11,.08,.004],8,1.,(0,1,0),cal=lambda t,a:lerp(.8,1.,t),sp=.25)
    F.unisci(tubo([(0,0,-.17),(0,0,.17)],[.035,.035],6,1.,None,cal=lambda t,a:.7)); F.unisci(tubo([(-.3,0,0),(0,0,0)],[.035,.04],6,1.,None,cal=lambda t,a:.45))
    return F
def shuriken():
    F=Forma()
    for k in range(4):
        a=k*PI/2; d=(math.cos(a),0,math.sin(a)); n=(-math.sin(a),0,math.cos(a))
        F.add([(d[0]*.12+n[0]*.1,0,d[2]*.12+n[2]*.1),(d[0]*.62,0,d[2]*.62),(d[0]*.12-n[0]*.1+n[0]*.02,0,d[2]*.12-n[2]*.1)],[(0,1,2)],[(0,0),(1,.5),(0,1)],[.8,1.,.8])
    d=disco(.06,.16,1,20,0,cal=lambda t,a:.9); d.P=[(x,z,y) for x,y,z in d.P]; return F.unisci(d)
def martello():
    """martello di luce: manico lungo z, testa in alto (gira nel gioco intorno a z)"""
    F=tubo([(0,0,-.75),(0,0,.45)],[.06,.06],8,1.,None,cal=lambda t,a:.55)
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1.)
    V=[];C=[];UV=[]
    for v in bm.verts:
        x,y,z=v.co; V.append((x*.95,y*.5,z*.5+.62)); C.append(1. if abs(abs(x)-.5)<.01 else .7); UV.append((.5+x,.5+z))
    Q=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); F.add(V,Q,UV,C)
    F.unisci(tubo([(-.5,0,.62),(.5,0,.62)],[.14,.14],10,1.,None,cal=lambda t,a:.95))   # fascia di rune
    return F
def freccia():
    F=tubo([(-1.,0,0),(.55,0,0)],[.03,.035],6,1.,None,cal=lambda t,a:lerp(.5,.9,t))
    F.unisci(tubo([(.5,0,0),(.62,0,0),(.9,0,0)],[.04,.13,.004],8,1.,(0,1,0),cal=lambda t,a:1.,sp=.3))
    for k in range(3):
        a=k*TAU/3; F.unisci(lingua((-.65,0,0),(-1,.45*math.cos(a),.45*math.sin(a)),.42,.1,(0,0,0),7,5,1.,(0,math.cos(a+PI/2),math.sin(a+PI/2)),.85,.3,.3))
    return F
def pugno():
    """pugno chiuso verso +x"""
    F=Forma(); F.unisci(sposta(giro_di(lambda t:.28*math.sin(PI*t)**.6+.005,.6,10,14),(.3,0,0)))
    for i in range(4):
        z=lerp(-.18,.2,i/3); F.unisci(tubo([(.18,0,z),(.36,0,z),(.36,0,z-.06),(.22,0,z-.1)],[.075,.08,.07,.06],7,1.,None,cal=lambda t,a:1.))
    F.unisci(tubo([(.1,-.18,-.12),(.26,-.2,-.2),(.34,-.12,-.22)],[.07,.065,.05],7,1.,None,cal=lambda t,a:.95))
    F.unisci(tubo([(-.6,0,0),(-.1,0,0)],[.06,.24],8,1.,None,cal=lambda t,a:lerp(.1,.7,t)))
    return F
def palmo():
    """mano aperta verso +x, dita in alto"""
    F=sposta(giro_di(lambda t:.32*math.sin(PI*t)**.5+.005,.2,6,16),(.1,0,0)); F.P=[(x,y*.9,z*1.15) for x,y,z in F.P]; F.C=[1.]*len(F.C)
    for i,(dz,L,a) in enumerate(((.25,.42,.25),(.32,.5,.08),(.3,.48,-.08),(.22,.4,-.25))):
        b=np.array((.08,lerp(-.22,.22,i/3),dz)); d=np.array((.15,math.sin(a),1.))
        F.unisci(lingua(b,d,L,.08,(0,0,0),8,6,1.,(1,0,0),1.,.6))
    F.unisci(lingua((.08,-.25,-.05),(.3,-1,.5),.35,.09,(0,0,0),8,6,1.,(1,0,0),1.,.6))
    F.unisci(onda_v(.9))
    return F
def onda_v(r):
    F=disco(r*.8,r,2,40,cal=lambda t,a:(1-t)*.8); F.P=[(.05,y,x) for x,y,z in F.P]; return F

# ---------------------------------------------------------------- difesa
def scudo():
    """scudo a goccia nel piano dello schermo (faccia verso chi guarda): bordo caldo, croce al centro"""
    nx,nz_=30,40; xs=np.linspace(-.66,.66,nx+1); zs=np.linspace(-.82,.78,nz_+1)
    def hw(z): return .62 if z>=.1 else .62*max(0.,1-((.1-z)/.92)**1.8)**.6
    def d(x,z): return min(hw(z)-abs(x),.76-z)
    V=[];UV=[];C=[];idx={}
    for i,z in enumerate(zs):
        for j,x in enumerate(xs):
            dd=d(x,z)
            if dd<-.001: continue
            croce=(abs(x)<.07 and -.5<z<.58) or (abs(z-.2)<.07 and abs(x)<.4)
            c=1. if dd<.075 else (.95 if croce else .28+.12*nz((x,z,0),4))
            idx[(i,j)]=len(V); V.append((x,-.12*(1-(x/.66)**2),z)); UV.append(((z+.82)/1.6,(x+.66)/1.32)); C.append(c)
    Q=[(idx[(i,j)],idx[(i,j+1)],idx[(i+1,j+1)],idx[(i+1,j)]) for i in range(nz_) for j in range(nx) if all(k in idx for k in ((i,j),(i,j+1),(i+1,j+1),(i+1,j)))]
    return Forma().add(V,Q,UV,C)
def cupola():
    """bolla a celle esagonali che protegge (raggio 1)"""
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1.)
    V=[];C=[];UV=[]
    for v in bm.verts:
        n=v.co.normalized(); dist=noise.voronoi(n*3.2,distance_metric='DISTANCE')[0]; k=max(0.,1-(dist[1]-dist[0])/.16)**1.5
        V.append(tuple(n)); C.append(.12+.88*k); UV.append((.5+.5*n.z,.5+.5*math.atan2(n.y,n.x)/PI))
    Q=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return Forma().add(V,Q,UV,C)
def aureola():
    F=tubo([(math.cos(a)*.5,math.sin(a)*.5,0) for a in np.linspace(0,TAU,49)],[.035],6,1.,None,cal=lambda t,a:1.)
    for i in range(12):
        a=i/12*TAU; c=np.array((math.cos(a),math.sin(a),0)); F.unisci(lingua(c*.55,c,.22 if i%2 else .14,.04,(0,0,0),6,4,1.,(0,0,1),1.,.3))
    return F
def raggi():
    """corona di raggi nel piano dello schermo"""
    F=Forma()
    for i in range(18):
        a=i/18*TAU; c=np.array((math.cos(a),0,math.sin(a))); n=np.array((-math.sin(a),0,math.cos(a))); L=1. if i%2 else .62; w=.07 if i%2 else .05
        F.add([tuple(c*.2+n*w),tuple(c*L),tuple(c*.2-n*w)],[(0,1,2)],[(0,0),(1,.5),(0,1)],[1.,.35,1.])
    return F.unisci(sposta(giro_di(lambda t:.2*math.sin(PI*t)+.003,.4,8,12),(.2,0,0)))

# ---------------------------------------------------------------- natura, ghiaccio, roccia, fulmine
def cristallo(L=1.,r=.16,seme=1):
    """cristallo a sei facce che punta in alto (+z)"""
    random.seed(seme); V=[];UV=[];C=[]; ang=[k/6*TAU+random.uniform(-.1,.1) for k in range(6)]
    for k,a in enumerate(ang): V.append((r*.55*math.cos(a),r*.55*math.sin(a),0)); UV.append((0,k/6)); C.append(.3)
    for k,a in enumerate(ang): V.append((r*math.cos(a),r*math.sin(a),L*.62)); UV.append((.62,k/6)); C.append(.55)
    V.append((0,0,L)); UV.append((1,.5)); C.append(1.); V.append((0,0,-.02)); UV.append((0,.5)); C.append(.2)
    Q=[(k,(k+1)%6,6+(k+1)%6,6+k) for k in range(6)]+[(6+k,6+(k+1)%6,12) for k in range(6)]+[((k+1)%6,k,13) for k in range(6)]
    return Forma().add(V,Q,UV,C)
def corona_ghiaccio():
    F=Forma(); random.seed(31)
    for i in range(14):
        a=i/14*TAU+random.uniform(-.1,.1); L=random.uniform(.6,1.25); c=cristallo(L,random.uniform(.1,.17),i)
        tilt=random.uniform(.35,.7); P=[]
        for x,y,z in c.P:
            # inclina verso fuori e porta sul cerchio
            x2,z2=x*math.cos(tilt)+z*math.sin(tilt),-x*math.sin(tilt)+z*math.cos(tilt); P.append((x2,y,z2))
        c.P=[(x+.8,y,z) for x,y,z in P]; c.P=ruota_z(c.P,a); F.unisci(c)
    for i in range(5):
        c=cristallo(random.uniform(1.1,1.6),.2,50+i); a=i/5*TAU; t=.25
        c.P=[(x*math.cos(t)+z*math.sin(t)+.25,y,-x*math.sin(t)+z*math.cos(t)) for x,y,z in c.P]; c.P=ruota_z(c.P,a); F.unisci(c)
    return F
def ghiacciolo():
    """lancia di ghiaccio verso +x"""
    c=cristallo(2.3,.24,7); c.P=[(z-1.5,y,-x) for x,y,z in c.P]; F=c
    random.seed(9)
    for i in range(6):
        d=cristallo(random.uniform(.5,.9),.1,20+i); a=i/6*TAU; b=random.uniform(-1.4,-.6)
        d.P=[(-z*.9+b,y,x) for x,y,z in d.P]; d.P=[(x,y*math.cos(a)-z*math.sin(a)+.12*math.cos(a),y*math.sin(a)+z*math.cos(a)+.12*math.sin(a)) for x,y,z in d.P]; F.unisci(d)
    return F
def spuntone_roccia(seme=3):
    """spuntone di roccia che esce dal terreno (+z)"""
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=7,radius1=.34,radius2=.02,depth=1.2); o=Vector((seme*3.1,seme*1.3,0))
    V=[];C=[];UV=[]
    for v in bm.verts:
        p=v.co.copy(); p.z+=.6; p.x+=.12*noise.noise(p*2.3+o)*(1-p.z/1.3); p.y+=.12*noise.noise(p*2.1+o+Vector((5,0,0)))*(1-p.z/1.3)
        V.append(tuple(p)); C.append(max(0,.5-p.z)*1.6 if p.z<.3 else 0.); UV.append((p.z/1.2,.5))
    Q=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return Forma().add(V,Q,UV,C)
def cerchio_rocce():
    F=Forma(); random.seed(41)
    for i in range(9):
        a=i/9*TAU+random.uniform(-.2,.2); s=spuntone_roccia(i+1); h=random.uniform(.6,1.15); tilt=random.uniform(.25,.55)
        s.P=[(x*h,y*h,z*h) for x,y,z in s.P]; s.P=[(x*math.cos(tilt)+z*math.sin(tilt)+.75,y,-x*math.sin(tilt)+z*math.cos(tilt)) for x,y,z in s.P]; s.P=ruota_z(s.P,a); F.unisci(s)
    return F
def saetta(seme):
    """fulmine da (0,0,0) a (1,0,0), a zig-zag, con due rami; nastro doppio (si vede da ogni lato)"""
    random.seed(seme); n=12; P=[(t,0,(random.uniform(-.09,.09) if 0<i<n else 0)) for i,t in enumerate(np.linspace(0,1,n+1))]
    F=tubo(P,[.012,.022,.02,.012],4,1.,(0,1,0),cal=lambda t,a:1.,sp=1.)
    for k in range(2):
        i=random.randint(3,n-3); o=np.array(P[i]); d=np.array((random.uniform(.12,.25),0,random.choice((-1,1))*random.uniform(.06,.14)))
        Q=[o,o+d*.5+np.array((0,0,random.uniform(-.03,.03))),o+d]; F.unisci(tubo(Q,[.012,.004],4,1.,(0,1,0),cal=lambda t,a:.85))
    return F
def saetta0(): return saetta(3)
def saetta1(): return saetta(8)
def saetta2(): return saetta(15)
def rovi():
    """rovi che si arricciano uscendo dal terreno, con le spine"""
    F=Forma(); random.seed(51)
    for k in range(4):
        a0=k/4*TAU+random.uniform(-.3,.3); h=random.uniform(1.3,1.9); r0=random.uniform(.15,.3)
        P=[(r0*(1-t*.5)*math.cos(a0+t*4.2)+.18*math.cos(a0)*t*2,r0*(1-t*.5)*math.sin(a0+t*4.2),h*t) for t in np.linspace(0,1,24)]
        P[-3:]=[(P[-4][0]+.12*(i+1)*math.cos(a0),P[-4][1]+.12*(i+1)*math.sin(a0),P[-4][2]+.05*(i+1)) for i in range(3)]
        F.unisci(tubo(P,[.09,.07,.04,.008],7,1.,None,cal=lambda t,a:lerp(.35,.6,t)))
        for i in range(3,22,3):
            p=np.array(P[i]); d=np.array((random.uniform(-1,1),random.uniform(-1,1),.4)); d/=np.linalg.norm(d)
            F.unisci(tubo([p,p+d*.14],[.03,.003],5,1.,None,cal=lambda t,a:.95))
    return F
def foglia():
    V=[];UV=[];C=[]; nu,nv=10,4
    for i in range(nu+1):
        t=i/nu; w=.16*math.sin(PI*t)**.8
        for j in range(nv+1):
            v=j/nv; x=t*.5; y=(v-.5)*2*w; V.append((x,y,.04*math.sin(PI*t)*(1-abs(v-.5)*2))); UV.append((t,v)); C.append(.95 if abs(v-.5)<.13 else .45)
    Q=[(i*(nv+1)+j,i*(nv+1)+j+1,(i+1)*(nv+1)+j+1,(i+1)*(nv+1)+j) for i in range(nu) for j in range(nv)]
    return Forma().add(V,Q,UV,C)
def orso():
    """spirito dell'orso che ruggisce verso +x: testa, fauci aperte, orecchie, due zampe alzate"""
    F=Forma()
    t=giro_di(lambda u:.55*math.sin(PI*u)**.7+.005,1.1,14,18); t.P=[(x+.55,y*1.,z*.95+.9) for x,y,z in t.P]; F.unisci(t)
    mu=giro_di(lambda u:.28*math.sin(PI*u)**.6+.005,.6,10,14); mu.P=[(x+1.25,y,z*.75+.98) for x,y,z in mu.P]; F.unisci(mu)
    ma=giro_di(lambda u:.22*math.sin(PI*u)**.6+.005,.55,10,12); ma.P=[(x*math.cos(.5)+1.15,y,(x)*math.sin(.5)*-.1+z*.5+.58) for x,y,z in ma.P]; F.unisci(ma)
    for s in (-1,1):
        o=sposta(giro_di(lambda u:.17*math.sin(PI*u)+.004,.34,8,10),(.32+.17,s*.32,1.42)); F.unisci(o)
        for i in range(3): F.unisci(lingua((1.35-.08*i,s*.1,.88),(.2,0,-1),.2,.035,(0,0,0),6,4,1.,(1,0,0),1.,.8))   # zanne
        zampa=[(.3,s*.45,.1),(.7,s*.55,.55),(1.05,s*.55,1.05)]; F.unisci(tubo(zampa,[.22,.2,.17],10,1.,None,cal=lambda u,a:lerp(.5,.9,u)))
        for k in range(4): F.unisci(lingua((1.1,s*.55+(k-1.5)*.08,1.12),(.6,0,.5),.3,.045,(.08,0,-.1),6,4,1.,(0,1,0),1.,.9))   # artigli
    for c in range(len(F.C)): F.C[c]=min(1.,F.C[c]*.8)
    # occhi: due punti caldissimi
    for s in (-1,1): F.unisci(sposta(giro_di(lambda u:.06*math.sin(PI*u)+.002,.12,6,8),(1.12,s*.25,1.18)))
    return F
def stella():
    V=[(0,0,0)];UV=[(0,.5)];C=[1.]
    for i in range(10):
        a=i/10*TAU+PI/2; r=.55 if i%2==0 else .23; V.append((r*math.cos(a),0,r*math.sin(a))); UV.append((1,i/10)); C.append(.55 if i%2==0 else .8)
    Q=[(0,i+1,(i+1)%10+1) for i in range(10)]; f=Forma().add(V,Q,UV,C)
    g=Forma().add([(x,y+.07,z) for x,y,z in V],[(0,(i+1)%10+1,i+1) for i in range(10)],UV,C); g.P[0]=(0,.16,0)
    h=Forma().add([(x,y-.07,z) for x,y,z in V],Q,UV,C); h.P[0]=(0,-.16,0); f.unisci(g); f.unisci(h); return f
def buco_nero():
    """disco di materia che gira, con bracci a spirale (a terra = piano x-y; nel gioco si inclina)"""
    return disco(.32,1.,6,72,cal=lambda t,a:(.2+.8*(.5+.5*math.sin(3*a-t*9))**2)*(1-t)**.8+.25*(1-t)**6)
def nucleo_nero():
    return giro_di(lambda u:.3*math.sin(PI*u)+.003,.6,10,16)
def teschio():
    """teschio (guarda +x): le orbite e il naso sono freddi, quindi nel fuoco diventano buchi"""
    t=giro_di(lambda u:.42*math.sin(PI*u)**.6+.004,.84,16,20); t.P=[(x+.42,y*.9,z+.1) for x,y,z in t.P]
    C=[]
    for (x,y,z) in t.P:
        occhi=min(((x-.72)**2/.02+(abs(y)-.15)**2/.012+(z-.12)**2/.012),9); naso=(x-.82)**2/.02+y*y/.004+(z+.06)**2/.01
        C.append(.85 if occhi>1 and naso>1 else .05)
    t.C=C
    m=giro_di(lambda u:.26*math.sin(PI*u)**.6+.004,.55,10,14); m.P=[(x*.7+.58,y*.9,z*.55-.27) for x,y,z in m.P]; m.C=[.75]*len(m.C); t.unisci(m)
    for i in range(5): t.unisci(tubo([(.72+i*.0,lerp(-.16,.16,i/4),-.12),(.74,lerp(-.16,.16,i/4),-.2)],[.03,.02],5,1.,None,cal=lambda u,a:1.))
    return t
def anima():
    """anima che vola verso +x: testa tonda e coda che si sfrangia; due occhi vuoti"""
    f=giro_di(lambda u:.3*(math.sin(min(1,u/.22)*PI/2)**.6)*(1-u)**1.1+.004,1.6,24,16,lambda u,a:1+.25*math.sin(3*a+u*12)*sm(u,.2,.6)); f.P=[(x+.3,y,z) for x,y,z in f.P]
    f.C=[]
    for i,(x,y,z) in enumerate(f.P):
        u=f.UV[i][0]; occhi=(x-.38)**2/.006+(abs(y)-.11)**2/.004+(z-.07)**2/.006
        f.C.append(.05 if (occhi<1 and y<0) else lerp(.95,.1,u**.7))
    return f
def nube():
    F=Forma(); random.seed(61)
    for i in range(7):
        c=(random.uniform(-.8,.8),random.uniform(-.3,.3),random.uniform(0,.5)); r=random.uniform(.35,.6)
        s=giro_di(lambda u:r*math.sin(PI*u)+.004,2*r,10,14,lambda u,a:1+.12*nz((u*3,math.cos(a),math.sin(a)),2)); s.P=[(x+r+c[0],y+c[1],z+c[2]) for x,y,z in s.P]
        s.C=[.3+.4*(.5+.5*nz((x,y,z),2.5)) for x,y,z in s.P]; F.unisci(s)
    return F
def drago_testa():
    """testa di drago orientale verso +x: muso lungo, fauci aperte, corna, baffi, criniera di fiamme"""
    F=Forma()
    cr=giro_di(lambda u:.32*math.sin(PI*u)**.55+.004,1.25,16,16,lambda u,a:1+.1*math.sin(2*a)); cr.P=[(x+.95,y*.85,z*.72+.06) for x,y,z in cr.P]; F.unisci(cr)
    ma=giro_di(lambda u:.17*math.sin(PI*u)**.6+.004,.9,12,12); ma.P=[(x*math.cos(-.4)+.92,y*.8,x*math.sin(-.4)*-.6-.2+z*.5) for x,y,z in ma.P]; F.unisci(ma)
    for s in (-1,1):
        F.unisci(tubo([(.05,s*.12,.18),(-.35,s*.22,.45),(-.8,s*.25,.5),(-1.05,s*.2,.35)],[.07,.055,.035,.005],7,1.,None,cal=lambda u,a:lerp(.9,.6,u)))   # corna
        F.unisci(tubo([(.85,s*.12,.0),(.5,s*.5,-.25),(.0,s*.7,-.1),(-.5,s*.75,-.35),(-.9,s*.7,-.2)],[.025,.02,.015,.008,.002],5,1.,None,cal=lambda u,a:lerp(1.,.4,u)))   # baffi
        F.unisci(sposta(giro_di(lambda u:.07*math.sin(PI*u)+.002,.14,6,8),(.55,s*.17,.2)))   # occhi
        for i in range(4): F.unisci(lingua((.85-i*.12,s*.08,-.08),(.1,0,-1),.12,.03,(0,0,0),5,4,1.,(1,0,0),1.,.9))
    for i in range(7):   # criniera
        a=lerp(1.9,3.1,i/6); F.unisci(lingua((-.1+i*.03,0,.25-i*.05),(math.cos(a),0,math.sin(a)),lerp(.8,.5,i/6),.13,(-.1,0,.1),10,6,1.,(0,1,0),1.,.1,.4))
    return F
def drago_corpo():
    """corpo serpentino: da (0,0,0) (collo) si avvolge indietro e in basso, pinne sul dorso, coda che finisce in fiamma"""
    P=[(-t*3.6,.35*math.sin(t*PI*2.2),.9*math.sin(t*PI*2.6)*(1-t*.4)-t*.6) for t in np.linspace(0,1,46)]
    F=tubo(P,[.2,.24,.2,.14,.05],10,1.,None,cal=lambda u,a:lerp(.85,.45,u)*(.75+.25*a))
    T,N,B=cornice(P)
    for i in range(3,44,3):
        u=i/45; p=np.array(P[i]); up=np.array((0,0,1.))-T[i]*T[i][2]; up/=np.linalg.norm(up)+1e-9
        F.unisci(lingua(p+up*.12,up-T[i]*.6,lerp(.45,.18,u),.08,-T[i]*.1,7,5,1.,(0,1,0),1.,.2,.35))
    e=np.array(P[-1]); F.unisci(lingua(e,(-1,0,.3),.9,.22,(0,0,.2),12,7,1.,(0,1,0),1.,.1,.5))
    return F
def lama():
    """lama ricurva che gira (lame rotanti): nel piano dello schermo"""
    f=fendente(); f.P=[(x*.45,y,z*.45) for x,y,z in f.P]; return f

# ---------------------------------------------------------------- sigilli a terra (uno per classe)
def anelli(*rr):
    F=Forma()
    for r0,r1,c in rr: F.unisci(disco(r0,r1,1,96,cal=lambda t,a,c=c:c))
    return F
def segmenti(F,S,w=.02,c=1.):
    for p0,p1 in S: F.unisci(barra(p0,p1,w,0,c))
    return F
def barra(p0,p1,w,z=0.,c=1.):
    p0=np.array(p0,float); p1=np.array(p1,float); d=p1-p0; n=np.array((-d[1],d[0]))/(np.linalg.norm(d)+1e-9)*w/2
    V=[(*(p0+n),z),(*(p1+n),z),(*(p1-n),z),(*(p0-n),z)]; return Forma().add(V,[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],[c]*4)
def intorno(F,n,r,motivo,w=.02,c=1.,ruota=0.):
    """ripete un motivo (segmenti in coordinate locali: x lungo il cerchio, y verso fuori) n volte sul raggio r"""
    for i in range(n):
        a=i/n*TAU+ruota; cc=np.array((math.cos(a),math.sin(a))); t=np.array((-cc[1],cc[0]))
        for p0,p1 in motivo(i): segmenti(F,[(cc*(r+p0[1])+t*p0[0],cc*(r+p1[1])+t*p1[0])],w,c)
    return F
def poligono(n,r,salto=1,ruota=PI/2):
    pts=[np.array((math.cos(i/n*TAU+ruota),math.sin(i/n*TAU+ruota)))*r for i in range(n)]; return [(pts[i],pts[(i+salto)%n]) for i in range(n)]
def sig_base(): return anelli((.93,1.,.95),(.66,.69,.8))
def sig_scudo():
    F=sig_base(); intorno(F,8,.8,lambda i:[((-.05,-.06),(0,.07)),((0,.07),(.05,-.06)),((-.05,-.06),(.05,-.06))])
    segmenti(F,[((-.42,0),(.42,0)),((0,-.5),(0,.42))],.07,.95); segmenti(F,poligono(4,.5,1,0),.025,.7); return F
def sig_sangue():
    F=sig_base(); intorno(F,6,.8,lambda i:[((-.06,-.1),(-.02,.1)),((0,-.1),(.04,.1)),((.06,-.1),(.1,.1))],.025)
    segmenti(F,poligono(3,.62,1)+poligono(3,.62,1,-PI/2),.03,.9); return F
def sig_lancia():
    F=sig_base(); intorno(F,12,.8,lambda i:[((0,-.1),(0,.1)),((-.04,.04),(0,.1)),((.04,.04),(0,.1))],.02)
    for i in range(4):
        a=i/4*PI; c=np.array((math.cos(a),math.sin(a))); segmenti(F,[(-c*.62,c*.62)],.035,.85)
    return F
def sig_ombra():
    F=anelli((.95,1.,.9))
    for i in range(6):
        a=i/6*TAU; c=np.array((math.cos(a),math.sin(a)))*.72
        for k in range(12):
            b0=k/12*PI*1.3-PI*.15+a; b1=(k+1)/12*PI*1.3-PI*.15+a; r=.16
            segmenti(F,[(c+np.array((math.cos(b0),math.sin(b0)))*r,c+np.array((math.cos(b1),math.sin(b1)))*r)],.03,.9)
    segmenti(F,poligono(6,.5,2),.02,.7); return F
def sig_gelo():
    F=anelli((.95,1.,.9))
    for i in range(6):
        a=i/6*TAU; c=np.array((math.cos(a),math.sin(a))); t=np.array((-c[1],c[0]))
        segmenti(F,[(c*.1,c*.85)],.04,1.)
        for r in (.35,.55,.72): segmenti(F,[(c*r,c*(r+.13)+t*.11),(c*r,c*(r+.13)-t*.11)],.025,.85)
    segmenti(F,poligono(6,.88,1,0),.02,.6); return F
def sig_tuono():
    F=sig_base()
    def zig(i): return [((-.06,-.12),(.03,-.02)),((.03,-.02),(-.03,.02)),((-.03,.02),(.06,.12))]
    intorno(F,10,.8,zig,.025); segmenti(F,[((-.12,.4),(.06,.04)),((.06,.04),(-.06,-.02)),((-.06,-.02),(.12,-.42))],.07,1.); return F
def sig_natura():
    F=anelli((.95,1.,.85))
    for i in range(10):
        a=i/10*TAU; c=np.array((math.cos(a),math.sin(a)))*.8; t=np.array((-c[1],c[0]))/.8
        f=foglia(); f.P=[(x*.55,y*.55,0) for x,y,z in f.P]; ang=a+PI/2; f.P=[(x*math.cos(ang)-y*math.sin(ang)+c[0]-t[0]*.13,x*math.sin(ang)+y*math.cos(ang)+c[1]-t[1]*.13,0) for x,y,z in f.P]; F.unisci(f)
    P=[np.array((math.cos(a),math.sin(a)))*(.55+.08*math.sin(a*7)) for a in np.linspace(0,TAU,60)]; segmenti(F,list(zip(P[:-1],P[1:])),.03,.85)
    return F
def sig_stelle():
    F=anelli((.95,1.,.9),(.7,.72,.6))
    random.seed(71); pts=[np.array((math.cos(a),math.sin(a)))*random.uniform(.2,.6) for a in np.linspace(0,TAU,8,endpoint=False)]
    segmenti(F,[(pts[i],pts[(i+1)%8]) for i in range(0,8,1)]+[(pts[0],pts[4]),(pts[2],pts[6])],.015,.7)
    for p in pts:
        s=stella(); s.P=[(x*.14+p[0],z*.14+p[1],0) for x,y,z in s.P]; F.unisci(s)
    intorno(F,16,.83,lambda i:[((-.03,0),(.03,0)),((0,-.03),(0,.03))],.02)
    return F
def sig_ossa():
    F=sig_base()
    for i in range(6):
        a=i/6*TAU; c=np.array((math.cos(a),math.sin(a)))*.8; t=np.array((-c[1],c[0]))
        F.unisci(disco(.0,.1,1,14,cal=lambda u,b:.9).__class__().add(*[[ (x+c[0],y+c[1],0) for x,y,z in disco(.0,.1,1,14).P],disco(.0,.1,1,14).F,disco(.0,.1,1,14).UV,[.9]*len(disco(.0,.1,1,14).P)]))
        segmenti(F,[(c-t*.04+c*.05,c-t*.04+c*.05+c*.001),(c+t*.04+c*.05,c+t*.04+c*.05+c*.001)],.05,.05)
        segmenti(F,[(c-c*.2-t*.08,c-c*.2+t*.08),(c-c*.12-t*.06,c-c*.28+t*.06)],.025,.9)
    segmenti(F,poligono(5,.62,2),.03,.85); return F
def sig_sole():
    F=anelli((.95,1.,.95),(.3,.34,.9)); intorno(F,24,.62,lambda i:[((0,-.24 if i%2 else -.16),(0,.24 if i%2 else .14))],.035,.9)
    F.unisci(disco(0,.26,2,24,cal=lambda t,a:1.)); return F
def sig_bersaglio():
    F=anelli((.95,1.,.95),(.62,.66,.8),(.3,.34,.8))
    segmenti(F,[((-1.05,0),(-.35,0)),((.35,0),(1.05,0)),((0,-1.05),(0,-.35)),((0,.35),(0,1.05))],.03,1.); F.unisci(disco(0,.08,1,16,cal=lambda t,a:1.)); return F
def sig_enso():
    """cerchio a pennellata (zen), aperto, più due tratti"""
    F=Forma(); n=80
    for i in range(n):
        a0=i/n*TAU*.9+.3; a1=(i+1)/n*TAU*.9+.3; w=.05+.06*math.sin(i/n*PI)**.5
        F.unisci(barra(np.array((math.cos(a0),math.sin(a0)))*.85,np.array((math.cos(a1),math.sin(a1)))*.85,w,0,.7+.3*math.sin(i/n*PI)))
    segmenti(F,[((-.35,.2),(.3,.32)),((-.05,.45),(.05,-.45)),((-.3,-.2),(.35,-.05))],.06,.95); return F

PEZZI={
 'fendente':(fendente,'f',(0,0,9)),'vortice':(vortice,'f',(3,0,8)),'lancia_luce':(lancia_luce,'f',(6.5,0,9.5)),'pugnale':(pugnale,'f',(9,0,10)),
 'martello':(martello,'f',(10.5,0,9)),'freccia':(freccia,'f',(12,0,10)),'pugno':(pugno,'f',(13.5,0,9)),'palmo':(palmo,'f',(15,0,9)),
 'scudo':(scudo,'f',(0,0,12.5)),'cupola':(cupola,'f',(2.5,0,12.5)),'aureola':(aureola,'f',(5,0,12.5)),'raggi':(raggi,'f',(7,0,12.5)),
 'cristallo':(cristallo,'s',(9,0,12)),'corona_ghiaccio':(corona_ghiaccio,'s',(11,0,12)),'ghiacciolo':(ghiacciolo,'s',(14,0,12.5)),
 'spuntone_roccia':(spuntone_roccia,'s',(-2.5,0,12)),'cerchio_rocce':(cerchio_rocce,'s',(-5,0,12)),
 'saetta0':(saetta0,'f',(-6,0,9)),'saetta1':(saetta1,'f',(-6,0,9.4)),'saetta2':(saetta2,'f',(-6,0,9.8)),
 'rovi':(rovi,'s',(-3,0,15)),'foglia':(foglia,'f',(-1,0,16)),'orso':(orso,'f',(1,0,15)),'stella':(stella,'f',(4.5,0,16)),
 'buco_nero':(buco_nero,'f',(7,0,15.5)),'nucleo_nero':(nucleo_nero,'n',(7,0,15.5)),'teschio':(teschio,'f',(10,0,16)),'anima':(anima,'f',(12,0,16)),'nube':(nube,'f',(15,0,16)),
 'drago_testa':(drago_testa,'f',(3,0,19.5)),'drago_corpo':(drago_corpo,'f',(2.1,0,19.5)),'lama':(lama,'s',(8,0,19)),'shuriken':(shuriken,'s',(10,0,19)),
 'sig_scudo':(sig_scudo,'f',(-6,-3,6)),'sig_sangue':(sig_sangue,'f',(-3.8,-3,6)),'sig_lancia':(sig_lancia,'f',(-1.6,-3,6)),'sig_ombra':(sig_ombra,'f',(.6,-3,6)),
 'sig_gelo':(sig_gelo,'f',(2.8,-3,6)),'sig_tuono':(sig_tuono,'f',(5,-3,6)),'sig_natura':(sig_natura,'f',(7.2,-3,6)),'sig_stelle':(sig_stelle,'f',(9.4,-3,6)),
 'sig_ossa':(sig_ossa,'f',(11.6,-3,6)),'sig_sole':(sig_sole,'f',(13.8,-3,6)),'sig_bersaglio':(sig_bersaglio,'f',(16,-3,6)),'sig_enso':(sig_enso,'f',(18.2,-3,6)),
}
MATS={'f':lambda:materiale('fx_energia',(.03,.12,.35),(.25,.7,1.),(.92,.98,1.)),'s':lambda:materiale_roccia('fx_solido',(.25,.3,.35),(.4,.85,1.)),'n':lambda:materiale_roccia('fx_nero',(0,0,0),(0,0,0))}
def costruisci(nome,coll=None):
    fn,k,pos=PEZZI[nome]; m=MAT.get('e'+k) or MATS[k](); MAT['e'+k]=m
    return in_blender(nome,fn(),m,pos,coll)
