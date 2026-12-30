"""I colpi finali delle terze mosse: una forma grande e riconoscibile per eroe (eroi/fx_finali-1.bin).
Si guardano di lato (piano x-z). Le armi che cadono puntano verso il basso con la punta in z=0. Attrezzi: fx_lib.py ed eroi.py."""
from fx_lib import *
from eroi import cristallo,disco,sposta,nz,MATS as _M
import random
def ribalta(F): return F
def lastra(pts,y=.06,cal=lambda x,z:.8,n=1):
    """sagoma piena a due facce con un filo di spessore; pts in senso orario, anche concava"""
    bm=bmesh.new(); vs=[bm.verts.new((x,-y,z)) for x,z in pts]; ed=[bm.edges.new((vs[i],vs[(i+1)%len(vs)])) for i in range(len(vs))]
    bmesh.ops.triangle_fill(bm,use_beauty=True,edges=ed)
    for _ in range(n): bmesh.ops.subdivide_edges(bm,edges=list(bm.edges),cuts=1,use_grid_fill=True); bmesh.ops.triangulate(bm,faces=list(bm.faces))
    bm.verts.index_update(); P=[tuple(v.co) for v in bm.verts]; Q=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free()
    xs=[p[0] for p in pts]; zs=[p[1] for p in pts]; uv=lambda x,z:((z-min(zs))/(max(zs)-min(zs)),(x-min(xs))/(max(xs)-min(xs)+1e-6))
    return Forma().add(P,Q,[uv(x,z) for x,_,z in P],[cal(x,z) for x,_,z in P])
def orlo(pts,r=.035,c=1.,chiuso=True):
    P=[(x,-.07,z) for x,z in pts]; P=P+[P[0]] if chiuso else P
    Q=[]
    for a,b in zip(P,P[1:]):
        for t in np.linspace(0,1,4,endpoint=False): Q.append(tuple(np.array(a)*(1-t)+np.array(b)*t))
    return tubo(Q+[P[-1]],[r],5,1.,None,cal=lambda t,a:c)
def arco(cx,cz,r,a0,a1,n): return [(cx+r*math.cos(a),cz+r*math.sin(a)) for a in np.linspace(a0,a1,n)]
# ---------------------------------------------------------------- cavaliere: torrione merlato
def torrione():
    F=Forma(); nr,nf=26,32; V=[];UV=[];C=[]
    for i in range(nr+1):
        t=i/nr; z=t*2.6; r=.62-.10*t+(.10*sm(t,.84,.90))
        for j in range(nf+1):
            a=j/nf*TAU; fila=int(t*13); g=min(abs((t*13)%1-.0),abs((t*13)%1-1)); h=((j/nf*10+(fila%2)*.5)%1); h=min(h,1-h)
            V.append((r*math.cos(a),r*math.sin(a),z)); UV.append((t,j/nf)); C.append(.95 if g<.16 or h<.08 else .34)
    F.add(V,[(i*(nf+1)+j,i*(nf+1)+j+1,(i+1)*(nf+1)+j+1,(i+1)*(nf+1)+j) for i in range(nr) for j in range(nf)],UV,C)
    for k in range(8):   # merli
        a=k*TAU/8; c=np.array((math.cos(a),math.sin(a),0))*.60; F.unisci(tubo([tuple(c+(0,0,2.55)),tuple(c+(0,0,2.98))],[.13,.13],4,1.,None,cal=lambda t,a:lerp(.7,1.,t)))
    F.unisci(lastra([(-.13,1.0),(-.13,1.42),(0,1.62),(.13,1.42),(.13,1.0)],.66,lambda x,z:1.,0))
    F.unisci(tubo([(0,0,2.9),(0,0,3.9)],[.03,.02],5,1.,None,cal=lambda t,a:.9)); F.unisci(lastra([(0,3.85),(.75,3.68),(.55,3.55),(.78,3.40),(0,3.42)],.0,lambda x,z:.95-.5*x,1))
    return F
# ---------------------------------------------------------------- berserker: ascia bipenne che cade
def ascia():
    F=tubo([(0,0,1.0),(0,0,3.6)],[.075,.07],8,1.,None,cal=lambda t,a:.5)
    for s in(1,-1):
        L=[(s*.08,1.55),(s*.42,1.70),(s*.86,2.02)]+[(s*x,z) for x,z in arco(.18,1.15,1.10,.92,-.92,16)]+[(s*.42,.62),(s*.08,.78)]
        F.unisci(lastra(L,.05,lambda x,z:min(1.,.25+.95*max(0,(math.hypot(abs(x)-.18,z-1.15)-.35)/.75)**1.5),2)); F.unisci(orlo([(s*x,z) for x,z in arco(.18,1.15,1.12,.92,-.92,22)],.045,1.,False))
        F.unisci(orlo([(s*.30,1.42),(s*.52,1.15),(s*.30,.88)],.028,1.,False))
    F.unisci(lingua((0,0,.75),(0,0,-1),.75,.14,(0,0,0),8,8,1.,(0,1,0),.9,1.,.5))
    for z in(2.0,2.5,3.0,3.45): F.unisci(tubo([(math.cos(a)*.10,math.sin(a)*.10,z) for a in np.linspace(0,TAU,13)],[.03],5,1.,None,cal=lambda t,a:.95))
    return F
# ---------------------------------------------------------------- lanciere: lancia colossale alata
def lancia_col():
    F=tubo([(0,0,1.7),(0,0,5.2)],[.07,.085,.05],8,1.,None,cal=lambda t,a:lerp(.8,.35,t))
    F.unisci(lastra([(0,0),(.30,.95),(.20,1.35),(.34,1.62),(0,1.85),(-.34,1.62),(-.20,1.35),(-.30,.95)],.07,lambda x,z:min(1.,.45+1.7*abs(abs(x)-.02)),2)); F.unisci(orlo([(0,0),(.30,.95),(.20,1.35),(.34,1.62),(0,1.85),(-.34,1.62),(-.20,1.35),(-.30,.95)],.03))
    F.unisci(orlo([(0,.25),(0,1.7)],.03,1.,False))
    for s in(1,-1):
        for i in range(5): F.unisci(lingua((s*.12,0,1.85+i*.10),(s*1.,0,.55+i*.38),1.25-i*.17,.12,(0,0,.18),9,6,1.,(0,1,0),1.,.25,.3))
    P=[(.20*math.cos(t*PI*8),.20*math.sin(t*PI*8),2.3+t*2.8) for t in np.linspace(0,1,56)]; F.unisci(tubo(P,[.04,.035,.01],5,1.,None,cal=lambda t,a:lerp(1.,.2,t)))
    return F
# ---------------------------------------------------------------- assassino: corvo ad ali spalancate (di fronte)
def corvo():
    F=giro_di(lambda u:.30*math.sin(PI*u)**.7+.004,1.25,14,14); F.P=[(z,y*.7,x+.95) for x,y,z in F.P]; F.C=[.55]*len(F.C)
    t=giro_di(lambda u:.19*math.sin(PI*u)**.6+.004,.38,10,12); t.P=[(z,y,x+1.28) for x,y,z in t.P]; t.C=[.6]*len(t.C); F.unisci(t)
    F.unisci(lingua((0,-.12,1.08),(0,-1,-.45),.34,.08,(0,0,-.05),7,6,1.,(1,0,0),1.,1.,.8))
    for s in(1,-1):
        F.unisci(sposta(giro_di(lambda u:.045*math.sin(PI*u)+.002,.09,6,8),(s*.085+.045,-.15,1.14)))
        ax=[(s*.18,0,.72),(s*.75,0,1.12),(s*1.45,0,1.42),(s*2.05,0,1.30)]; F.unisci(tubo(ax,[.15,.12,.09,.03],8,1.,None,cal=lambda t,a:.85))
        A=np.array(ax,float)
        for i in range(12):
            u=i/11; k=u*3; q=min(int(k),2); p=A[q]+(A[q+1]-A[q])*(k-q); an=lerp(-1.62,-.55,u**1.5); L=lerp(.62,1.12,math.sin(u*PI*.75)); F.unisci(lingua(p,(s*math.cos(an),.04,math.sin(an)),L,.12,(s*.05,0,-.05),8,6,1.,(0,1,0),.75,.12,.22))
    for i in range(5): F.unisci(lingua((0,0,-.12),(lerp(-.6,.6,i/4),0,-1),.72,.10,(0,0,0),7,5,1.,(0,1,0),.7,.1,.25))
    return F
# ---------------------------------------------------------------- criomante: montagna di ghiaccio
def iceberg():
    random.seed(12); F=Forma()
    for i,(x,y,L,r,ix) in enumerate([(0,0,3.6,.46,0),(-.62,-.12,2.6,.36,-.20),(.66,-.10,2.75,.36,.22),(-1.18,.1,1.75,.29,-.42),(1.22,.12,1.85,.29,.44),(-.28,-.5,1.7,.27,-.10),(.36,-.52,1.55,.26,.16),(-1.62,-.1,1.0,.22,-.70),(1.68,-.1,1.05,.22,.72),(0,.5,2.3,.34,.05)]):
        c=cristallo(L,r,i+3); q=np.array(c.P); lo=q.min(0); ax=int(np.argmax(q.max(0)-lo)); 
        if ax==0: q=q[:,[2,1,0]]
        q[:,2]-=q[:,2].min(); ca,sa=math.cos(ix),math.sin(ix); c.P=[(a*ca+z*sa+x,b+y,-a*sa+z*ca-.08) for a,b,z in q]; F.unisci(c)
    return F
# ---------------------------------------------------------------- druido: tre artigliate
def artigli():
    F=Forma()
    for k,(d,R) in enumerate(((-.42,1.),(0,1.18),(.42,1.))):
        n=30; V=[];UV=[];C=[]
        for i in range(n+1):
            t=i/n; p=np.array((lerp(-1.25,1.15,t)*R+d*.55,0,lerp(1.35,-1.25,t)*R+d*.75+.35*math.sin(t*PI))); w=.17*math.sin(PI*min(1,t*1.02))**.8*(1.1-.35*t)+.002
            for j in range(5): v=j/4-.5; V.append((p[0]+v*w*1.3,(-.05+abs(v)*.1),p[2]+v*w*1.5)); UV.append((t,j/4)); C.append((1.-abs(v)*1.3)*(.55+.45*math.sin(PI*t)))
        F.add(V,[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(n) for j in range(4)],UV,C)
    return F
# ---------------------------------------------------------------- negromante: falce gigante
def falce():
    F=tubo([(.05,0,-1.9),(-.06,0,-.4),(.06,0,1.0),(0,0,1.75)],[.055,.07,.065,.08],8,1.,None,cal=lambda t,a:.45)
    est=arco(.10,.55,1.62,1.62,.02,24); inn=arco(.02,.62,1.18,.10,1.50,20)
    F.unisci(lastra(est+inn,.05,lambda x,z:min(1.,.22+2.0*max(0,math.hypot(x-.10,z-.55)-1.18)),1)); F.unisci(orlo(est,.032,1.,False))
    t=giro_di(lambda u:.24*math.sin(PI*u)**.6+.004,.46,10,12); t.P=[(z,y,x+1.98) for x,y,z in t.P]; t.C=[.05 if (abs(abs(x)-.09)<.055 and abs(z-1.80)<.06 and y<0) else .9 for x,y,z in t.P]; F.unisci(t)
    for i in range(4): F.unisci(lingua((-.05,0,1.5-i*.12),(-1,0,.25-i*.3),.62-i*.08,.11,(-.05,0,.1),8,6,1.,(0,1,0),.85,.1,.3))
    return F
# ---------------------------------------------------------------- paladino: spada sacra con ali
def spada_sacra():
    sag=[(0,0),(.20,.42),(.23,2.55),(-.23,2.55),(-.20,.42)]
    F=lastra(sag,.06,lambda x,z:min(1.,.42+2.4*abs(x)),2); F.unisci(orlo(sag,.026)); F.unisci(orlo([(0,.5),(0,2.45)],.035,1.,False))
    F.unisci(tubo([(-.72,0,2.72),(-.3,0,2.60),(.3,0,2.60),(.72,0,2.72)],[.06,.10,.10,.06],8,1.,None,cal=lambda t,a:.95)); F.unisci(tubo([(0,0,2.6),(0,0,3.35)],[.07,.06],8,1.,None,cal=lambda t,a:.6))
    F.unisci(sposta(giro_di(lambda u:.14*math.sin(PI*u)+.003,.28,8,12),(.14,0,3.45)))
    for s in(1,-1):
        for i in range(6): an=lerp(.15,1.25,i/5); F.unisci(lingua((s*(.35+.05*i),.03,2.66),(s*math.cos(an),0,math.sin(an)),lerp(1.35,.70,i/5),.12,(0,0,.12),9,6,1.,(0,1,0),1.,.2,.25))
    return F
# ---------------------------------------------------------------- arciere: aquila in picchiata verso +x
def aquila():
    F=giro_di(lambda u:.26*math.sin(PI*min(1,u*1.05))**.7+.004,1.9,16,14); F.P=[(x+1.0,y,z) for x,y,z in F.P]; F.C=[lerp(1.,.5,uv[0]) for uv in F.UV]
    F.unisci(tubo([(.92,0,.05),(1.18,0,.03),(1.34,0,-.08),(1.30,0,-.20)],[.13,.10,.06,.004],8,1.,None,cal=lambda t,a:1.))
    F.unisci(sposta(giro_di(lambda u:.045*math.sin(PI*u)+.002,.09,6,8),(.82,-.19,.09)))
    for s in(1,-1):
        ax=np.array([(.45,0,s*.12),(.15,0,s*.75),(-.45,0,s*1.30),(-1.15,0,s*1.55)],float); F.unisci(tubo(ax,[.15,.12,.08,.02],8,1.,None,cal=lambda t,a:.95))
        for i in range(13):
            u=i/12; k=u*3; q=min(int(k),2); p=ax[q]+(ax[q+1]-ax[q])*(k-q); F.unisci(lingua(p,(-1,.03,s*lerp(-.05,.35,u)),lerp(.85,1.25,math.sin(u*PI*.8)),.10,(0,0,-s*.10),8,6,1.,(0,1,0),.9,.1,.22))
    for i in range(5): F.unisci(lingua((-.8,0,0),(-1,0,lerp(-.4,.4,i/4)),.85,.10,(0,0,0),7,5,1.,(0,1,0),.8,.1,.25))
    return F
# ---------------------------------------------------------------- samurai: maschera dell'oni
def oni():
    vis=[(0,-1.0),(.38,-.82),(.70,-.35),(.80,.25),(.62,.72),(.25,.90),(-.25,.90),(-.62,.72),(-.80,.25),(-.70,-.35),(-.38,-.82)]
    def cal(x,z):
        a=abs(x); occ=((a-.34)/.20)**2+((z-.18-.35*(a-.34))/.085)**2<1; boc=a<.44 and abs(z+.45+.18*a)<.13; nas=a<.09 and abs(z+.12)<.10; rug=abs(z-.52-.28*a)<.045 or abs(z+.12-.7*(a-.34))<.035 and a>.30
        return .02 if occ or boc or nas else (1. if rug else .52+.2*(a/.8))
    F=lastra(vis,.04,cal,4); F.P=[(x,y-.30*(1-min(1,(x/.85)**2+(z/1.1)**2)),z) for x,y,z in F.P]; F.unisci(orlo(vis,.035))
    for s in(1,-1):
        F.unisci(tubo([(s*.42,-.1,.70),(s*.72,-.12,1.15),(s*.66,-.1,1.62),(s*.48,-.08,1.92)],[.14,.11,.07,.004],8,1.,None,cal=lambda t,a:lerp(.65,1.,t)))
        F.unisci(lingua((s*.32,-.32,-.62),(s*.12,0,1),.42,.055,(s*.04,0,0),7,6,1.,(0,1,0),1.,1.,.8)); F.unisci(lingua((s*.15,-.34,-.33),(0,0,-1),.22,.045,(0,0,0),6,5,1.,(0,1,0),1.,1.,.8))
        F.unisci(sposta(giro_di(lambda u:.055*math.sin(PI*u)+.002,.11,6,8),(s*.34+.055,-.26,.18)))
        for i in range(6): an=lerp(-.7,1.1,i/5); F.unisci(lingua((s*.74,.05,.1+.5*math.sin(an)),(s*math.cos(an),0,math.sin(an)+.35),.72,.13,(0,0,.22),8,6,1.,(0,1,0),.8,.05,.3))
    return F
PEZZI={'torrione':(torrione,'f',(0,0,0)),'ascia':(ascia,'f',(3,0,0)),'lancia_col':(lancia_col,'f',(6,0,0)),'corvo':(corvo,'f',(10,0,1)),'iceberg':(iceberg,'s',(15,0,0)),
 'artigli':(artigli,'f',(0,0,-5)),'falce':(falce,'f',(4,0,-5)),'spada_sacra':(spada_sacra,'f',(8,0,-6)),'aquila':(aquila,'f',(12,0,-5)),'oni':(oni,'f',(16,0,-5))}
def costruisci(nome,coll=None):
    fn,k,pos=PEZZI[nome]; m=MAT.get('e'+k) or _M[k](); MAT['e'+k]=m; return in_blender(nome,fn(),m,pos,coll)
