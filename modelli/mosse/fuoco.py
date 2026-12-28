"""Mago del fuoco: i pezzi delle tre mosse speciali e della carta Pioggia di meteore.
Cometa infernale: nucleo + due gusci di fiamma a spirale + tre spire; esplosione = scoppio + corona + onda.
Cataclisma: sigillo a terra dove cadrà ogni meteora, roccia con crepe di lava, scia, schegge, fiammelle.
Fenice ardente: corpo, ali (una sola, il gioco la ripete dietro), coda di piume.
"""
from fx_lib import *
import random
FUOCO=((.30,.02,.0),(1.,.32,.02),(1.,.92,.62))
def nz(x,y,z,f=1.): return noise.noise(Vector((x*f,y*f,z*f)))

def cometa_nucleo():
    f=giro_di(lambda t:.44*math.sin(PI*t)**.85+.005,.88,16,20,lobi=lambda t,a:1+.16*nz(t*3,math.cos(a),math.sin(a),2.2))
    f.P=[(x+.44,y,z) for x,y,z in f.P]; f.C=[1.]*len(f.C); return f
def guscio(L,R,lobi,giro,head=.5,cal0=.95):
    pr=lambda t:R*(math.sin(min(1,t/.13)*PI/2)**.55)*(1-t)**1.25+.008
    lb=lambda t,a:1+.28*math.sin(lobi*a+giro*t*TAU)*sm(t,.06,.45)+.06*nz(t*6,math.cos(a)*2,math.sin(a)*2)
    f=giro_di(pr,L,30,26,lb); f.P=[(x+head,y,z) for x,y,z in f.P]
    f.C=[]
    for i in range(31):
        t=i/30
        for j in range(27):
            a=j/26*TAU; v=.5+.5*math.sin(lobi*a+giro*t*TAU)
            f.C.append(lerp(cal0,.06,t**.7)*(.55+.45*v))
    return f
def cometa_fiamma(): return guscio(3.1,.66,5,1.3)
def cometa_cuore(): return guscio(1.9,.42,4,-1.6,.42,1.)
def cometa_spire():
    F=Forma()
    for k in range(3):
        P=[];
        for t in np.linspace(0,1,26):
            a=k*TAU/3+t*PI*3.2; r=lerp(.58,.12,t)
            P.append((lerp(.25,-3.4,t),r*math.cos(a),r*math.sin(a)))
        F.unisci(tubo(P,[.075,.06,.03,.005],6,1.,None,cal=lambda t,a:lerp(1.,.1,t)))
    return F
def scoppio():
    F=Forma(); n=18; random.seed(3)
    for i in range(n):
        y=1-2*(i+.5)/n; r=math.sqrt(1-y*y); a=i*2.39996; d=np.array((r*math.cos(a),r*math.sin(a),y))
        d[2]=abs(d[2])*.8+.2; cu=np.cross(d,(0,0,1))*.25+np.array((0,0,.18))
        F.unisci(lingua(d*.15,d,random.uniform(.75,1.05),random.uniform(.24,.32),cu,11,8,.55,None if abs(d[2])<.95 else (1,0,0),1.,.12))
    core=giro_di(lambda t:.36*math.sin(PI*t)+.005,.72,10,16); core.P=[(x+.36,y,z+.1) for x,y,z in core.P]; core.C=[1.]*len(core.C)
    return F.unisci(core)
def corona():
    F=Forma(); n=20; random.seed(5)
    for i in range(n):
        a=i/n*TAU+random.uniform(-.06,.06); o=np.array((math.cos(a),math.sin(a),0.)); L=1.25 if i%2 else .8
        F.unisci(lingua(o*.95,o*.5+np.array((0,0,1.)),L,.2 if i%2 else .16,o*.45,12,7,.4,(-o[1],o[0],0),1.,.1))
    return F
def onda():
    F=disco(.72,1.,3,72,cal=lambda t,a:(1-t)**1.4*(.8+.2*math.sin(a*9)))
    return F.unisci(disco(1.03,1.07,1,72,cal=lambda t,a:.7))
def barra(p0,p1,w,z=0.,c=1.):
    p0=np.array(p0,float); p1=np.array(p1,float); d=p1-p0; n=np.array((-d[1],d[0]))/ (np.linalg.norm(d)+1e-9)*w/2
    V=[(*(p0+n),z),(*(p1+n),z),(*(p1-n),z),(*(p0-n),z)]; return Forma().add(V,[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],[c]*4)
def sigillo():
    F=disco(.93,1.,1,96,cal=lambda t,a:.95); F.unisci(disco(.68,.715,1,96,cal=lambda t,a:.85)); F.unisci(disco(.20,.235,1,48,cal=lambda t,a:.9))
    random.seed(11)
    for i in range(18):     # rune tra i due anelli
        a=i/18*TAU; c=np.array((math.cos(a),math.sin(a))); t=np.array((-c[1],c[0])); r0,r1=.75,.89
        for _ in range(random.choice((2,3))):
            u0,u1=random.uniform(-.04,.04),random.uniform(-.04,.04); v0,v1=random.uniform(r0,r1),random.uniform(r0,r1)
            if abs(v1-v0)<.05: v1=r1 if v0<.82 else r0
            F.unisci(barra(c*v0+t*u0,c*v1+t*u1,.018,0,1.))
        F.unisci(barra(c*.79+t*-.045,c*.79+t*.045,.014,0,.8))
    pts=[np.array((math.cos(i/8*TAU+PI/2),math.sin(i/8*TAU+PI/2)))*.68 for i in range(8)]
    for i in range(8): F.unisci(barra(pts[i],pts[(i+3)%8],.026,0,.75))
    for i in range(12):     # sole al centro: raggi di fiamma
        a=i/12*TAU; c=np.array((math.cos(a),math.sin(a))); t=np.array((-c[1],c[0])); L=.46 if i%2 else .36
        F.add([(*(c*.24+t*.05),0),(*(c*L),0),(*(c*.24-t*.05),0)],[(0,1,2)],[(0,0),(1,.5),(0,1)],[1.,.7,1.])
    F.unisci(disco(0,.17,2,24,cal=lambda t,a:1.)); return F
def roccia(seme=2,r=.55,sub=3,crepa=.14,allunga=1.15):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r)
    V=[];C=[];UV=[]; o=Vector((seme*7.3,seme*1.7,seme*3.1))
    for v in bm.verts:
        p=v.co.copy(); n=p.normalized()
        d=1+.22*noise.fractal(n*1.6+o,.6,2.,3)+.07*noise.noise(n*5+o)
        p=n*r*d; p.x*=allunga
        dist=noise.voronoi(n*2.4+o,distance_metric='DISTANCE')[0]; k=max(0.,1-(dist[1]-dist[0])/crepa)**2
        V.append(tuple(p)); C.append(min(1.,k*1.3+max(0,-n.x)**2*.3)); UV.append((.5+.5*n.x,.5+.5*math.atan2(n.z,n.y)/PI))
    F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return Forma().add(V,F,UV,C)
def meteora_roccia(): return roccia(2,.55,4,.09)
def scheggia0(): return roccia(5,.16,2,.25,1.6)
def scheggia1(): return roccia(8,.13,2,.25,.8)
def scheggia2(): return roccia(13,.2,2,.25,1.3)
def fiammella():
    F=lingua((0,0,0),(0,0,1),1.05,.24,(0.06,0,.0),14,8,.55,(0,1,0),1.,.08)
    F.unisci(lingua((.13,0,0),(.25,0,1),.62,.15,(.12,0,0),10,7,.55,(0,1,0),.9,.08))
    return F.unisci(lingua((-.13,0,0),(-.25,0,1),.7,.16,(-.1,0,0),10,7,.55,(0,1,0),.9,.08))
def fenice_corpo():
    pr=lambda t:.34*(math.sin(min(1,t/.25)*PI/2)**.7)*(1-t)**.9+.01
    F=giro_di(pr,1.7,22,16,lambda t,a:1+.18*math.sin(5*a+t*6)*sm(t,.2,.7)); F.P=[(x+.75,y,z*(1.05)) for x,y,z in F.P]
    F.C=[lerp(1.,.35,u**.8) for u,v in F.UV]
    testa=giro_di(lambda t:.2*math.sin(PI*t)+.005,.42,10,14); testa.P=[(x+1.18,y,z+.36) for x,y,z in testa.P]; testa.C=[1.]*len(testa.C); F.unisci(testa)
    F.unisci(tubo([(1.15,0,.42),(1.4,0,.36),(1.52,0,.27)],[.08,.05,.005],7,1.,None,cal=lambda t,a:1.))
    F.unisci(tubo([(.86,0,.36),(.95,0,.42),(1.05,0,.40)],[.07,.07,.07],8,1.,None,cal=lambda t,a:1.))   # collo
    for k,(L,a) in enumerate(((.75,2.3),(.6,2.65),(.48,2.0))):   # cresta
        F.unisci(lingua((1.1,0,.5),(math.cos(a),0,math.sin(a)),L,.09,(-.12,0,.18),10,6,1.,(0,1,0),1.,.1,.35))
    return F
def fenice_ala():
    """ala destra nel piano x-z (lo schermo del gioco): spalla in 0, si apre in alto e indietro.
    Poche piume larghe e ben staccate: nel gioco la figura è piccola e un ventaglio fitto diventa una falce."""
    F=Forma(); braccio=[(0,0,0),(-.05,0,.85),(-.45,0,1.7),(-1.05,0,2.3)]
    F.unisci(tubo(braccio,[.2,.16,.11,.04],8,1.,(0,1,0),cal=lambda t,a:lerp(1.,.85,t),sp=.5))
    P=np.array(braccio,float)
    def su_braccio(t):
        k=t*(len(P)-1); j=min(int(k),len(P)-2); return P[j]+(P[j+1]-P[j])*(k-j)
    n=8
    for i in range(n):      # remiganti: un ventaglio largo, punte che si arricciano
        t=(i+.5)/n; b=su_braccio(lerp(.25,1.,t)); a=lerp(1.05,3.05,t)
        d=np.array((math.cos(a),0,math.sin(a))); L=lerp(1.25,2.25,math.sin(t*PI*.6))
        cu=np.array((-math.sin(a),0,math.cos(a)))*.35+np.array((-.15,0,-.1))
        F.unisci(lingua(b,d,L,.3,cu,13,8,1.,(0,1,0),1.,.1,.3))
    for i in range(5):      # secondarie verso il corpo, riempiono fra ala e coda
        t=(i+.5)/5; b=su_braccio(t*.35); a=lerp(2.95,3.6,t)
        F.unisci(lingua(b,(math.cos(a),0,math.sin(a)),lerp(1.3,.9,t),.24,(0,0,-.2),11,7,1.,(0,1,0),.95,.12,.3))
    for i in range(6):      # copritrici, più corte e più calde
        t=(i+.5)/6; b=su_braccio(t); a=lerp(2.0,3.1,t)
        F.unisci(lingua(b+np.array((0,.02,0)),(math.cos(a),0,math.sin(a)),lerp(.5,.8,t),.17,(0,0,-.1),9,6,1.,(0,1,0),1.,.45,.3))
    return F
def fenice_coda():
    F=Forma(); random.seed(21)
    for i,(L,a,c) in enumerate(((3.2,-.08,.5),(2.7,.25,-.45),(2.7,-.38,.55),(2.1,.5,-.35),(2.2,-.62,.4))):
        P=[(-.7-L*t,0,.05+math.sin(a)*L*t+c*math.sin(t*PI*1.4)*t) for t in np.linspace(0,1,18)]
        R=[.15*(1-t)**.6+.01+(.13*math.exp(-((t-.84)/.07)**2)) for t in np.linspace(0,1,18)]
        F.unisci(tubo(P,R,8,1.,(0,1,0),cal=lambda t,a:lerp(.95,.2,t)+.55*math.exp(-((t-.84)/.07)**2),sp=.3))
    return F

ROCCIA=((.07,.04,.035),(1.,.35,.04))
PEZZI={   # nome: (funzione, tipo di materiale, posto nella vetrina di Blender)
 'cometa_nucleo':(cometa_nucleo,'f',(0,0,6)),'cometa_fiamma':(cometa_fiamma,'f',(0,0,6)),'cometa_cuore':(cometa_cuore,'f',(0,0,6)),'cometa_spire':(cometa_spire,'f',(0,0,6)),
 'scoppio':(scoppio,'f',(5,0,6)),'corona':(corona,'f',(5,0,4.2)),'onda':(onda,'f',(5,0,4.15)),
 'sigillo':(sigillo,'f',(-4,0,4.1)),'meteora_roccia':(meteora_roccia,'r',(-4,0,6.5)),'scheggia0':(scheggia0,'r',(-3,0,4.4)),'scheggia1':(scheggia1,'r',(-4.6,0,4.3)),'scheggia2':(scheggia2,'r',(-5.2,0,4.5)),
 'fiammella':(fiammella,'f',(8,0,4.1)),
 'fenice_corpo':(fenice_corpo,'f',(1,0,1)),'fenice_ala':(fenice_ala,'f',(.9,.2,1.25)),'fenice_coda':(fenice_coda,'f',(1,0,1)),
}
def costruisci(nome,coll=None):
    fn,k,pos=PEZZI[nome]; m=MAT.get(k) or (materiale('fx_fuoco',*FUOCO) if k=='f' else materiale_roccia('fx_roccia',*ROCCIA)); MAT[k]=m
    return in_blender(nome,fn(),m,pos,coll)
