"""Attrezzi per modellare in Blender gli oggetti di The Tower.
Coordinate del gioco: x destra, y alto, z avanti. Armi: la punta va verso -y, il filo verso -z, l'impugnatura intorno a y=0.
"""
import bpy, bmesh, math, random, json, base64, struct, os
import numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree
SLOT=['pelle','capelli','stoffa','stoffa2','stoffa3','cuoio','cuoio2','acciaio','acciaio2','oro','scuro','bianco','iride','bocca','pelo','gemma','lana','osso']
SI={k:i for i,k in enumerate(SLOT)}
PI=math.pi; TAU=2*PI
def V3(*a): return np.array(a,float)
def lerp(a,b,t): return a+(b-a)*t
def sm(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def cr(P,n):
    """curva liscia che passa per i punti dati, n campioni"""
    P=np.array(P,float)
    if P.ndim==1: P=P[:,None]
    m=len(P)
    if m==1: return np.repeat(P,n,0)
    if m==2: return np.array([lerp(P[0],P[1],t) for t in np.linspace(0,1,n)])
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for u in np.linspace(0,m-1,n):
        i=min(int(u),m-2); t=u-i; a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]
        out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out)
def rotm(ax,a):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); c,s=math.cos(a),math.sin(a); x,y,z=ax
    return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def euler(x=0,y=0,z=0): return rotm((0,0,1),z)@rotm((0,1,0),y)@rotm((1,0,0),x)

# ---------------------------------------------------------------- pezzi semplici: (punti, facce)
def griglia(G,chiudi_u=False,chiudi_v=False):
    """G: righe x colonne x 3"""
    R,C=G.shape[:2]; F=[]
    for i in range(R-(0 if chiudi_v else 1)):
        for j in range(C-(0 if chiudi_u else 1)):
            a=i*C+j; b=i*C+(j+1)%C; c=((i+1)%R)*C+(j+1)%C; d=((i+1)%R)*C+j; F.append((a,b,c,d))
    return G.reshape(-1,3).copy(),F
def tubo(P,r,n=10,k=None,flat=1.,su=None,tappi=True,chiuso=False,bugna=None):
    """tubo lungo una curva; r: raggi (interpolati); flat: schiacciamento lungo 'su'"""
    P=np.array(P,float); k=k or max(len(P),2)
    if chiuso: pass
    else: P=cr(P,k)
    K=len(P); r=np.atleast_1d(np.array(r,float)); R=np.interp(np.linspace(0,1,K),np.linspace(0,1,len(r)),r)
    T=np.gradient(P,axis=0) if not chiuso else (np.roll(P,-1,0)-np.roll(P,1,0)); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12
    u=np.array(su if su is not None else ((1,0,0) if abs(T[0][0])<.8 else (0,0,1)),float); G=np.zeros((K,n,3))
    for i in range(K):
        u=u-T[i]*u.dot(T[i]); u/=np.linalg.norm(u)+1e-12; v=np.cross(T[i],u)
        for j in range(n):
            a=TAU*j/n; rr=R[i]*(1 if bugna is None else bugna(i/(K-1),a)); G[i,j]=P[i]+u*math.cos(a)*rr*flat+v*math.sin(a)*rr
    W,F=griglia(G,True,chiuso)
    if tappi and not chiuso:
        F.append(tuple(range(n-1,-1,-1))); F.append(tuple((K-1)*n+j for j in range(n)))
    return W,F
def tornio(prof,n=24,c=(0,0,0),sx=1,sz=1,asse='y',tappi=True):
    G=np.zeros((len(prof),n,3))
    for i,(r,y) in enumerate(prof):
        for j in range(n):
            a=TAU*j/n; G[i,j]=(math.sin(a)*r*sx,y,math.cos(a)*r*sz)
    if prof[-1][1]>prof[0][1]: W,F=griglia(G,True)
    else: W,F=griglia(G,True); F=[f[::-1] for f in F]
    if tappi:
        K=len(prof); a=tuple(range(n)); b=tuple((K-1)*n+j for j in range(n)); up=prof[-1][1]>prof[0][1]
        if prof[0][0]>1e-4: F.append(a[::-1] if up else a)
        if prof[-1][0]>1e-4: F.append(b if up else b[::-1])
    if asse=='x': W=W[:,[1,0,2]]; F=[f[::-1] for f in F]
    if asse=='z': W=W[:,[0,2,1]]; F=[f[::-1] for f in F]
    return W+np.array(c),F
def sfera(c,r,n=14,m=9):
    r=np.array([r]*3 if np.isscalar(r) else r,float)
    W,F=tornio([(math.sin(PI*i/m),-math.cos(PI*i/m)) for i in range(m+1)],n,tappi=False); return W*r+np.array(c),F
def toro(c,R,r,asse='y',n=32,m=8,arco=TAU,da=0,sx=1,sz=1,flat=1):
    k=n if arco>=TAU-1e-6 else n+1; P=[]
    for i in range(k):
        a=da+arco*i/n; P.append((math.sin(a)*R*sx,0,math.cos(a)*R*sz))
    W,F=tubo(np.array(P),[r],m,chiuso=arco>=TAU-1e-6,k=k,su=(0,1,0),flat=flat)
    if asse=='x': W=W[:,[1,0,2]]; F=[f[::-1] for f in F]
    if asse=='z': W=W[:,[0,2,1]]; F=[f[::-1] for f in F]
    return W+np.array(c),F
def gemma_(c,r,n=6,tav=.55):
    """pietra tagliata, guarda avanti (z)"""
    r=np.array([r]*3 if np.isscalar(r) else r,float); G=[]
    for q,z in ((.0,-.6),(.8,-.35),(1.,.0),(.8,.45),(tav,.75)):
        G.append([(math.sin(TAU*(j+.5)/n)*q,math.cos(TAU*(j+.5)/n)*q,z) for j in range(n)])
    W,F=griglia(np.array(G),True); F.append(tuple(4*n+j for j in range(n))); F=[f[::-1] for f in F]; return W*r+np.array(c),F
def scatola(c,d,b=.01,seg=2):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*d[0],v.co.y*d[1],v.co.z*d[2]))
    if b: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(b,min(d)*.49),segments=seg,profile=.6,affect='EDGES')
    W,F=da_bm(bm); return W+np.array(c),F
def da_bm(bm):
    bm.verts.index_update(); W=np.array([v.co[:] for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return W,F
def piastra(pts,sp,b=.004,piano='yz',seg=1,bomb=0,buchi=()):
    """sagoma piatta con spigoli smussati; piano yz (spessa in x) o xy (spessa in z); bomb: quanto si gonfia al centro"""
    bm=bmesh.new(); ed=[]
    for lo in (pts,)+tuple(buchi):
        vs=[bm.verts.new((p[0],p[1],0)) for p in lo]; ed+=[bm.edges.new((vs[i],vs[(i+1)%len(vs)])) for i in range(len(vs))]
    r=bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=ed,normal=(0,0,1)); bm.normal_update()
    for f in bm.faces:
        if f.normal.z<0: f.normal_flip()
    ext=bmesh.ops.extrude_face_region(bm,geom=list(bm.faces)); 
    for v in [e for e in ext['geom'] if isinstance(e,bmesh.types.BMVert)]: v.co.z+=sp
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    if b:
        E=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.9 and abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6]
        bmesh.ops.bevel(bm,geom=E,offset=min(b,sp*.45),segments=seg,profile=.6,affect='EDGES',clamp_overlap=True)
    W,F=da_bm(bm); W[:,2]-=sp/2
    if bomb:
        c=(W[:,:2].max(0)+W[:,:2].min(0))/2; h=(W[:,:2].max(0)-W[:,:2].min(0))/2; q=np.clip(1-(((W[:,:2]-c)/h)**2).sum(1),0,1); W[:,2]+=bomb*q
    if piano=='yz': W=np.c_[W[:,2],W[:,1],W[:,0]]; F=[f[::-1] for f in F]     # pts = (z,y)
    return W,F
def lama(asse,sin,des,sp,n=26,sez='rombo',punta=True,tacche=None):
    """lama lungo una curva nel piano (z,y): larghezze a sinistra e destra del centro, spessore sp"""
    A=cr(asse,n); L=cr(sin,n)[:,0] if np.ndim(sin[0])==0 else cr(sin,n)[:,0]; R=cr(des,n)[:,0]; S=cr(sp,n)[:,0]
    L=np.maximum(L,0.0004); R=np.maximum(R,.0004); S=np.maximum(S,.0004)
    if tacche is not None: L,R=tacche(np.linspace(0,1,n),L,R)
    T=np.gradient(A,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]
    Z={'rombo':[(-1,0),(-.62,.62),(-.10,1),(.10,1),(.62,.62),(1,0)],'sguscio':[(-1,0),(-.6,.8),(-.28,1),(-.14,.45),(.14,.45),(.28,1),(.6,.8),(1,0)],
       'mono':[(-1,0),(-.45,.75),(.15,1),(.75,.95),(1,.55)],'piatta':[(-1,0),(-.72,.9),(-.3,1),(.3,1),(.72,.9),(1,0)]}[sez]
    if sez=='mono': ring=[(u,h) for u,h in Z]+[(u,-h) for u,h in Z[::-1]]; ring=ring[:-1]
    else: ring=Z+[(u,-h) for u,h in Z[::-1][1:-1]]
    G=np.zeros((n,len(ring),3))
    for i in range(n):
        for j,(u,h) in enumerate(ring):
            w=R[i] if u>0 else L[i]; p=A[i]+N[i]*u*w; G[i,j]=(h*S[i]/2,p[1],p[0])
    W,F=griglia(G,True); m=len(ring); F.append(tuple(range(m-1,-1,-1))); F.append(tuple((n-1)*m+j for j in range(m))); return W,F
def liscia(p,liv=1):
    """suddivisione di Blender (Catmull-Clark)"""
    W,F=p; me=bpy.data.meshes.new('t'); me.from_pydata(W.tolist(),[],F); ob=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(ob)
    m=ob.modifiers.new('s','SUBSURF'); m.levels=liv; r=_val(ob); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return r
def scolpisci(parti,vox=.008,tri=None,liscio=3):
    """fonde più pezzi in una massa sola (voxel remesh), la ammorbidisce e la alleggerisce: per creature, crani, musi"""
    W=[];F=[];o=0
    for w,f in parti: W.append(w); F+=[tuple(i+o for i in q) for q in f]; o+=len(w)
    me=bpy.data.meshes.new('t'); me.from_pydata(np.vstack(W).tolist(),[],F); ob=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(ob)
    m=ob.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox
    if liscio: m=ob.modifiers.new('l','SMOOTH'); m.factor=.5; m.iterations=liscio
    W2,F2=_val(ob); n=sum(len(f)-2 for f in F2)
    if tri and n>tri: m=ob.modifiers.new('d','DECIMATE'); m.ratio=tri/n; W2,F2=_val(ob)
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return W2,F2
def _val(ob):
    dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg); m=e.to_mesh(); W=np.zeros(len(m.vertices)*3); m.vertices.foreach_get('co',W); F=[tuple(p.vertices) for p in m.polygons]; e.to_mesh_clear(); return W.reshape(-1,3),F
# ---------------------------------------------------------------- trasformazioni
def muovi(p,R=None,t=(0,0,0),s=1.):
    W,F=p; s=np.array(s if not np.isscalar(s) else [s]*3,float); W=W*s
    if np.prod(s)<0: F=[f[::-1] for f in F]
    if R is not None: W=W@np.asarray(R).T
    return W+np.array(t),F
def specchia(p): return muovi(p,s=(-1,1,1))
def specz(p): return muovi(p,s=(1,1,-1))
def rumore(p,amp,fr=9,seme=0):
    W,F=p; W=W.copy()
    for i,v in enumerate(W): q=Vector(v*fr)+Vector((seme*7.1,seme*3.3,seme)); W[i]+=np.array(noise.noise_vector(q)[:])*amp
    return W,F
def base(z,su=(0,1,0)):
    """terna con l'asse z dato: per appoggiare un ornamento su una superficie"""
    z=np.array(z,float); z/=np.linalg.norm(z); x=np.cross(su,z)
    if np.linalg.norm(x)<1e-5: x=np.cross((1,0,0),z)
    x/=np.linalg.norm(x); return np.c_[x,np.cross(z,x),z]

# ---------------------------------------------------------------- oggetto: raccoglie i pezzi, li unisce, esporta
class Pezzo:
    def __init__(s,nome): s.nome=nome; s.p=[]
    def add(s,p,slot,ol=True,osso=None,ang=40):
        s.p.append((p[0],p[1],SI[slot],ol,osso,ang)); return p
    def due(s,p,slot,osso=None,osso2=None,**k): s.add(p,slot,osso=osso,**k); s.add(specchia(p),slot,osso=osso if osso2 is None else osso2,**k)
    def copia(s,altri,f=None,osso='='):
        for W,F,sl,ol,os_,an in altri.p if isinstance(altri,Pezzo) else altri:
            q=(W,F) if f is None else f((W,F)); s.p.append((q[0],q[1],sl,ol,os_ if osso=='=' else osso,an))
    def oggetto(s,coll=None,pal=None,tri=None):
        """un solo oggetto Blender con i materiali a posto"""
        P=sorted(s.p,key=lambda q:not q[3]); V=[];F=[];M=[];O=[];o=0;n_ol=0;SM=[]
        for W,f,sl,ol,osso,an in P:
            f=fuori(W,f); V.append(W); F+=[tuple(i+o for i in q) for q in f]; M+=[sl]*len(f); SM+=[ol]*len(f); o+=len(W)
            if callable(osso): O.append(osso(W))
            else:
                b=np.zeros((len(W),17)); 
                if osso is not None:
                    for k,w in (osso.items() if isinstance(osso,dict) else [(osso,1.)]): b[:,k]=w
                O.append(b)
        me=bpy.data.meshes.new(s.nome); me.from_pydata(np.vstack(V).tolist(),[],F); use=sorted(set(M)); 
        for q in use: me.materials.append(materiale(SLOT[q],pal))
        me.polygons.foreach_set('material_index',[use.index(q) for q in M])
        a=me.attributes.new('contorno','INT','FACE'); a.data.foreach_set('value',[int(q) for q in SM])
        B=np.vstack(O)
        ob=bpy.data.objects.new(s.nome,me); (coll or bpy.context.scene.collection).objects.link(ob)
        for k in range(17):
            if B[:,k].any():
                g=ob.vertex_groups.new(name='osso%d'%k)
                for i in np.nonzero(B[:,k])[0]: g.add([int(i)],float(B[i,k]),'REPLACE')
        me.validate(); me.shade_smooth() if hasattr(me,'shade_smooth') else me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        me.set_sharp_from_angle(angle=math.radians(42))
        n=sum(len(p.vertices)-2 for p in me.polygons); ob['tri']=n
        if tri and n>tri: m=ob.modifiers.new('Decimate','DECIMATE'); m.ratio=tri/n; m.use_collapse_triangulate=True
        return ob
def fuori(W,F):
    """facce tutte rivolte all'esterno"""
    bm=bmesh.new(); vs=[bm.verts.new(v) for v in W]; ok=[]
    for f in F:
        try: ok.append(bm.faces.new([vs[i] for i in f]))
        except ValueError: pass
    bm.verts.index_update(); bmesh.ops.recalc_face_normals(bm,faces=ok); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return F
_MAT={}
def materiale(k,pal=None):
    c=(pal or {}).get(k,0x8890a0); n='%s_%06x'%(k,c); m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); rgb=[((c>>s)&255)/255 for s in (16,8,0)]; lin=[x**2.2 for x in rgb]; m.diffuse_color=(*lin,1); m.use_nodes=True; b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if b:
        b.inputs['Base Color'].default_value=(*lin,1); met=k in('acciaio','acciaio2','oro'); b.inputs['Metallic'].default_value=.75 if met else 0; b.inputs['Roughness'].default_value=.32 if met else .65
        if k=='gemma': b.inputs['Emission Color'].default_value=(*lin,1); b.inputs['Emission Strength'].default_value=2.2
    m.metallic=.6 if k in('acciaio','acciaio2','oro') else 0; return m
DIRS=None
def esporta(ob,pelle,ao_r=.12,extra=None):
    """formato del gioco: posizioni, normali, materiale, ombra, (ossa), indici"""
    global DIRS
    dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles()
    nv=len(me.vertices); co=np.zeros(nv*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    nt=len(me.loop_triangles); lt=np.zeros(nt*3,int); me.loop_triangles.foreach_get('loops',lt); pt=np.zeros(nt,int); me.loop_triangles.foreach_get('polygon_index',pt)
    lv=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',lv); ln=np.zeros(len(me.loops)*3); me.corner_normals.foreach_get('vector',ln); ln=ln.reshape(-1,3)
    mi=np.zeros(len(me.polygons),int); me.polygons.foreach_get('material_index',mi); ms=np.array([SI[m.name.rsplit('_',1)[0]] for m in me.materials]); sl=ms[mi]
    ca=me.attributes.get('contorno'); ol=np.zeros(len(me.polygons),int); ca.data.foreach_get('value',ol)
    W=np.zeros((nv,17)); gi={g.index:int(g.name[4:]) for g in ob.vertex_groups if g.name.startswith('osso')}
    for v in me.vertices:
        for g in v.groups:
            if g.group in gi: W[v.index,gi[g.group]]=g.weight
    # spigoli: quanto i vicini stanno sotto al piano del punto
    vn=np.zeros((nv,3)); tv=lv[lt].reshape(-1,3); fn=np.cross(co[tv[:,1]]-co[tv[:,0]],co[tv[:,2]]-co[tv[:,0]]); area=np.linalg.norm(fn,axis=1)
    for k in range(3): np.add.at(vn,tv[:,k],fn)
    vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-12; cv=np.zeros(nv); cn=np.zeros(nv)
    for a,b in ((0,1),(1,2),(2,0)):
        i,j=tv[:,a],tv[:,b]; d=co[j]-co[i]; l=np.linalg.norm(d,axis=1)+1e-9; np.add.at(cv,i,(vn[i]*d).sum(1)/l); np.add.at(cn,i,1); np.add.at(cv,j,-(vn[j]*d).sum(1)/l); np.add.at(cn,j,1)
    k_=np.clip(-cv/np.maximum(cn,1)*.6,-.16,.18)
    # ombre: raggi verso l'esterno
    bvh=BVHTree.FromPolygons([Vector(c) for c in co],[tuple(int(x) for x in t) for t in tv[area>1e-12]])
    if DIRS is None:
        DIRS=[]
        for i in range(28): y=(i+.5)/28; a=i*2.39996; r=math.sqrt(1-y*y); DIRS.append((math.cos(a)*r,math.sin(a)*r,y))
    def buio(p,n):
        B=base(n,(0,1,0) if abs(n[1])<.9 else (1,0,0)); o=Vector(p+n*.0025); h=0
        for d in DIRS:
            hit=bvh.ray_cast(o,Vector(B@np.array(d)),ao_r)
            if hit[0] is not None: h+=1-.55*(hit[3]/ao_r)
        return h/len(DIRS)
    occ=np.array([buio(co[i],vn[i]) if vn[i].any() else 0 for i in range(nv)])
    # sulle superfici lisce i punti stanno solo sui bordi: conta anche la luce al centro delle facce
    so=np.zeros(nv); sw=np.zeros(nv); L=np.linalg.norm(co[tv]-np.roll(co[tv],1,1),axis=2).max(1)
    for t in range(nt):
        if area[t]<1e-12: continue
        g=occ[tv[t]].mean() if L[t]<.018 else buio(co[tv[t]].mean(0),fn[t]/area[t]); so[tv[t]]+=g*area[t]; sw[tv[t]]+=area[t]
    m=sw>0; occ[m]=.35*occ[m]+.65*so[m]/sw[m]
    sh=(.36+.66*(1-occ))*(1+k_)
    key={};idx=[];VP=[];VN=[];VS=[];VH=[];VW=[]
    ordn=np.argsort(-ol[pt],kind='stable'); ni=0;no=0
    for t in ordn:
        if area[t]<1e-12: continue
        s=int(sl[pt[t]])
        for c in lt[t*3:t*3+3]:
            v=int(lv[c]); q=tuple(int(round(x*24)) for x in ln[c]); K=(v,s,q); j=key.get(K)
            if j is None: j=key[K]=len(VP); VP.append(co[v]); VN.append(ln[c]); VS.append(s); VH.append(sh[v]); VW.append(W[v])
            idx.append(j)
        ni+=3
        if ol[pt[t]]: no=ni
    e.to_mesh_clear(); n=len(VP); P=np.clip(np.round(np.array(VP)*12000),-32767,32767).astype('<i2'); N=np.clip(np.round(np.array(VN)*127),-127,127).astype('i1')
    b=struct.pack('<4I',n,ni,no,1 if n>65535 else 0)+P.tobytes()+N.tobytes()+np.array(VS,'u1').tobytes()+np.clip(np.array(VH)*200,55,255).astype('u1').tobytes()
    if pelle:
        w=np.array(VW); o=np.argsort(-w,1)[:,:3]; ww=np.take_along_axis(w,o,1); ww/=ww.sum(1)[:,None]+1e-12; q=np.round(ww*255).astype(int); q[:,0]+=255-q.sum(1); b+=o.astype('u1').tobytes()+q.astype('u1').tobytes()
    b+=b'\0'*(-len(b)%4)+np.array(idx,'<u4' if n>65535 else '<u2').tobytes()
    j={'m':base64.b64encode(b).decode()}
    if extra: j.update(extra)
    return j,n,ni//3
def pulisci():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
    for c in list(bpy.data.collections): bpy.data.collections.remove(c)
