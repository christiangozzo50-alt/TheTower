"""Elmi del Cavaliere: The Tower. In Blender: apri nella scheda Scripting e premi Esegui."""
import sys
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
    W=np.zeros((nv,17)); gi={g.index:int(g.name[4:]) for g in ob.vertex_groups}
    for v in me.vertices:
        for g in v.groups: W[v.index,gi[g.group]]=g.weight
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

"""Tre elmi nuovi per il Cavaliere base (skin 0). Coordinate del gioco: x destra, y alto, z avanti.
elmo('A'|'B'|'C') restituisce il Pezzo pronto. Ogni pezzo segue l'osso della testa (3)."""
import math,numpy as np
BUONE=set();TIENI=[];_fu=fuori
def _fuori(W,F): return F if id(F) in BUONE else _fu(W,F)
fuori=_fuori
def gia(p): BUONE.add(id(p[1]));TIENI.append(p[1]);return p
T3={3:1}
def f1(pts): X=[p[0] for p in pts];Y=cr([[p[1]] for p in pts],len(pts)*12)[:,0];XX=cr([[p[0]] for p in pts],len(pts)*12)[:,0];o=np.argsort(XX);return lambda y:np.interp(y,XX[o],Y[o])
# ---- superficie di rotazione deformata: per ogni altezza larghezza, avanti, dietro, quanto il davanti e' a punta
def guscio(rx,zf,zb,k,ys,na=56,cz=-.012,off=0.):
    rx,zf,zb,k=[f1(q) if not callable(q) else q for q in(rx,zf,zb,k)];G=[]
    for y in ys:
        r=[]
        for i in range(na):
            a=TAU*i/na;s,c=math.sin(a),math.cos(a);X=rx(y)+off
            if c>=0: q=float(k(y));z=(zf(y)+off*(1+.45*q))*((1-q)*c+q*(1-abs(s))**.92)
            else: z=(zb(y)+off)*c
            r.append((s*X,y,z+cz))
        G.append(r)
    W,F=griglia(np.array(G,float),True);T=[]
    for a,b,c,d in F:
        xm=(W[a,0]+W[b,0]+W[c,0]+W[d,0]);T+=[(a,b,c),(a,c,d)] if xm>0 else [(a,b,d),(b,c,d)]
    # chiudi in cima
    n=na;top=(len(ys)-1)*n;W=np.vstack([W,W[top:top+n].mean(0)]);T+=[(top+i,top+(i+1)%n,len(W)-1) for i in range(n)]
    T=np.array(T);T=T[np.linalg.norm(np.cross(W[T[:,1]]-W[T[:,0]],W[T[:,2]]-W[T[:,0]]),axis=1)>1e-9]
    c=W.mean(0);v=W[T];nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);
    if np.median((nn*(v.mean(1)-c)).sum(1))<0:T=T[:,::-1]
    return W,T
def taglia(W,F,f):
    """divide i triangoli lungo f=0: ritorna punti, triangoli e quali stanno dentro (f<0)"""
    W=[np.array(w) for w in W];v=np.array(f(np.array(W)),float);v[abs(v)<2e-4]=-2e-4;v=list(v);C={};oF=[];oI=[]
    def me(a,b):
        k=(min(a,b),max(a,b))
        if k not in C:
            t=v[a]/(v[a]-v[b]);C[k]=len(W);W.append(W[a]+(W[b]-W[a])*t);v.append(0.)
        return C[k]
    for q in F:
        n=[v[i]<0 for i in q]
        if all(n) or not any(n):oF.append(tuple(q));oI.append(n[0]);continue
        j=next(i for i in range(3) if n[i]!=n[(i+1)%3] and n[i]!=n[(i+2)%3]);a,b,c=q[j],q[(j+1)%3],q[(j+2)%3];p,r=me(a,b),me(a,c)
        oF+=[(a,p,r),(p,b,c),(p,c,r)];oI+=[n[j],not n[j],not n[j]]
    return np.array(W),np.array(oF),np.array(oI)
def pulisci_(W,F):
    F=np.array(F);u,i=np.unique(F,return_inverse=True);return W[u],i.reshape(-1,3)
def norm_(W,F):
    N=np.zeros_like(W);n=np.cross(W[F[:,1]]-W[F[:,0]],W[F[:,2]]-W[F[:,0]])
    for k in range(3):np.add.at(N,F[:,k],n)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def orli(F):
    """bordi ordinati di una superficie aperta"""
    E={}
    S=set()
    for a,b,c in F:
        for e in((a,b),(b,c),(c,a)):S.add((int(e[0]),int(e[1])))
    for a,b in S:
        if (b,a) not in S:E.setdefault(a,[]).append(b)
    out=[]
    while E:
        s=next(iter(E));L=[s];c=s
        while c in E:
            n=E[c].pop()
            if not E[c]:del E[c]
            if n==s:break
            L.append(n);c=n
        if len(L)>5:out.append(L)
    return out
def lastra(W,F,sp):
    """bordo con spessore verso l'interno"""
    W,F=pulisci_(W,F);N=norm_(W,F);V=list(W);T=[tuple(int(x) for x in f) for f in F]
    for L in orli(F):
        o=len(V);V+=[W[i]-N[i]*sp for i in L];m=len(L)
        for i in range(m):a,b=L[i],L[(i+1)%m];T+=[(b,a,o+i),(b,o+i,o+(i+1)%m)]
    return np.array(V),T
def semplifica(L,W,passo):
    P=W[L];d=np.linalg.norm(np.roll(P,-1,0)-P,axis=1);s=np.r_[0,np.cumsum(d)];n=max(8,int(s[-1]/passo));t=np.linspace(0,s[-1],n,endpoint=False);Q=np.vstack([P,P[:1]]);Q=np.c_[[np.interp(t,s,Q[:,k]) for k in range(3)]].T
    return Q
class Elmo(Pezzo):
    def lam(s,W,F,slot,sp=.007,ol=True):s.add(gia(lastra(W,F,sp)),slot,ol=ol,osso=T3)
    def filo(s,P,r,slot='oro',n=6,flat=1.,chiuso=True,ol=False,su=(0,1,0)):s.add(tubo(np.array(P),np.atleast_1d(r),n,chiuso=chiuso,k=len(P),flat=flat,su=su),slot,ol=ol,osso=T3)
    def vuoto(s,W,F,f,prof=.018,slot='scuro'):
        """apre un buco (f<0) e ci mette dietro un fondo scuro; ritorna il guscio forato e l'orlo del buco"""
        W,F,I=taglia(W,F,f)
        Wd,Fd=pulisci_(W,F[I]);N=norm_(Wd,Fd)
        L=orli(Fd);V=Wd-N*prof;s.add(gia((V,[tuple(int(x) for x in q) for q in Fd])),slot,ol=False,osso=T3)
        return W,F[~I],[Wd[l] for l in L]
    def occhi(s,W,F,x,y,su=.0,r=(.0125,.0055,.004),inc=.22):
        B=BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F]);h=B.ray_cast(Vector((x,y,.5)),Vector((0,0,-1)))
        p=np.array(h[0])-V3(0,0,.013)+V3(0,0,su);s.due(muovi(sfera((0,0,0),r,12,6),euler(0,.35,inc),p),'gemma',osso=T3,ol=False)
def su_guscio(W,F):
    B=BVHTree.FromPolygons([Vector(w) for w in W],[tuple(int(i) for i in f) for f in F])
    def g(a,y,su=.0,cz=-.012):
        d=V3(math.sin(a),0,math.cos(a));h=B.ray_cast(Vector(V3(0,y,cz)+d*.5),Vector(-d))
        return None if h[0] is None else np.array(h[0])+np.array(h[1])*su
    g.B=B;return g
def anello(E,g,y,r,slot='oro',su=.002,n=44,da=-PI,a=PI,flat=1.,ol=False):
    ch=abs(a-da)>TAU-.01;A=np.linspace(da,a,n,endpoint=not ch);P=[g(t,y(t) if callable(y) else y,su) for t in A];P=[p for p in P if p is not None];E.filo(P,r,slot,flat=flat,chiuso=ch,ol=ol)
def rivetti(E,g,L,r=.0042,slot='oro',su=.0005):
    for a,y in L:
        p=g(a,y,su)
        if p is None:continue
        n=p-V3(0,y,-.012);n[1]=0;n/=np.linalg.norm(n);E.add(muovi(sfera((0,0,0),(r,r,r*.6),8,5),base(n),p),slot,ol=False,osso=T3)
# ---- collo a lamelle, uguale per tutti: copre lo snodo
def collo(E,y0=1.600,y1=1.705,lar=1.):
    for i,(a,b,r0,r1) in enumerate(((y0,y0+.046,.100,.095),(y0+.034,y0+.078,.096,.092),(y0+.068,y1+.02,.092,.090))):
        r0*=lar;r1*=lar;W,T=guscio([(a,r0),(b,r1)],[(a,r0*1.06),(b,r1*1.05)],[(a,r0*1.06),(b,r1*1.05)],lambda y:.12,np.linspace(a,b,3),40,-.012)
        W,T,I=taglia(W,T,lambda w:w[:,1]-(b-.0005));E.lam(W,T[I],'acciaio2' if i%2 else 'acciaio',.005)
# ---- piume
def ciuffo(E,rad,asse,larg,slot,n=9,k=12,osso=T3,flat=.42,ol=True):
    P=cr(asse,k)+np.array(rad);E.add(tubo(P,larg,n,k=k,flat=flat,su=(1,0,0)),slot,osso=osso,ol=ol)
def pennacchio(E,base_,strati):
    for ang,asse,larg,slot in strati:
        Q=np.array(asse,float);R=np.c_[Q[:,2]*math.sin(ang)*-1,Q[:,1],Q[:,2]*math.cos(ang)];ciuffo(E,base_,R,larg,slot)
Y=lambda a,b,n,p=1.:a+(b-a)*(1-(1-np.linspace(0,1,n))**p)
def calotta(y0,y1,yt,n1,n2):
    """altezze: dritte sotto, fitte verso la cima"""
    return np.r_[np.linspace(y0,y1,n1,endpoint=False),y1+(yt-y1)*np.sin(np.linspace(0,PI/2,n2))]
def cupola(r,y1,yt,p=2.):
    return lambda y:r*max(0,1-max(0,(y-y1)/(yt-y1))**p)**(1/p)+1e-4
def unisci(sotto,y1,yt,p=2.):
    g=f1(sotto);r=float(g(y1));c=cupola(r,y1,yt,p);return lambda y:g(y) if y<y1 else c(y)

# ================================================================ A: bacinetto a visiera appuntita
def elmo_A():
    E=Elmo('elmo_A');collo(E)
    y1,yt=1.845,1.985
    rx=unisci([(1.62,.094),(1.67,.092),(1.72,.100),(1.78,.113),(1.845,.116)],y1,yt,1.75);zb=unisci([(1.62,.096),(1.67,.098),(1.72,.112),(1.78,.130),(1.845,.134)],y1,yt,1.8);zf=unisci([(1.62,.094),(1.72,.108),(1.845,.120)],y1,yt,1.75)
    ys=calotta(1.655,y1,yt,8,10);W,F=guscio(rx,zf,zb,lambda y:.18,ys);g=su_guscio(W,F)
    apri=lambda w:np.maximum(np.abs(w[:,0])-.096,np.maximum(w[:,1]-1.838,-w[:,2]+.01))
    Wc,Fc,I=taglia(W,F,apri);E.lam(Wc,Fc[~I],'acciaio')
    # visiera: guscio piu' largo, col muso a punta
    vrx=[(1.655,.088),(1.70,.104),(1.76,.121),(1.81,.1255),(1.868,.1235)];vzf=[(1.655,.112),(1.695,.152),(1.735,.196),(1.765,.200),(1.800,.170),(1.835,.150),(1.868,.136)]
    vk=[(1.655,.45),(1.70,.80),(1.76,.95),(1.80,.80),(1.84,.50),(1.868,.30)]
    Wv,Fv=guscio(vrx,vzf,[(1.65,.10),(1.87,.12)],vk,np.linspace(1.655,1.868,17),72)
    lato=lambda w:-(w[:,2]-(-.004+.030*np.clip((1.80-w[:,1])/.14,0,1)**1.5))
    Wv,Fv,I=taglia(Wv,Fv,lambda w:np.maximum(lato(w),w[:,1]-(1.858-.030*np.clip((np.abs(w[:,0])-.03)/.10,0,1)**2)));Fv=Fv[I]
    # fessura inclinata, cattiva
    x_=lambda w:np.abs(w[:,0]);oc=lambda w:np.maximum(np.abs(w[:,1]-(1.7985+.17*x_(w)))-(.0088*np.clip((.104-x_(w))/.05,0,1)**.5+.0002),np.maximum(.007-x_(w),x_(w)-.104))
    Wv,Fv,I=taglia(Wv,Fv,oc);Wd,Fd=pulisci_(Wv,Fv[I]);N=norm_(Wd,Fd);E.add(gia((Wd-N*.016,[tuple(int(q) for q in t) for t in Fd])),'scuro',ol=False,osso=T3)
    fess=[Wd[l] for l in orli(Fd)];Fv=Fv[~I]
    # fori per il respiro, solo sotto
    gv=su_guscio(Wv,Fv);E.lam(Wv,Fv,'acciaio',.008)
    for L in fess:E.filo(semplifica(list(range(len(L))),L,.010),.0030,'acciaio2',5,ol=False)
    for s in(1,-1):
        for x,y in((.030,1.752),(.045,1.746),(.060,1.742),(.030,1.732),(.044,1.727),(.057,1.724),(.030,1.712),(.042,1.709)):
            h=gv.B.ray_cast(Vector((s*x,y,.5)),Vector((0,0,-1)))
            if h[0] is not None:E.add(muovi(sfera((0,0,0),(.0042,.0052,.0022),7,4),base(np.array(h[1])),np.array(h[0])),'scuro',ol=False,osso=T3)
    # spigolo dorato sul muso, orlo superiore, perni
    sp=[gv.B.ray_cast(Vector((0,y,.5)),Vector((0,0,-1)))[0] for y in np.linspace(1.856,1.672,20)];E.filo([np.array(p)+V3(0,0,.0012) for p in sp if p],[.0035,.0050,.0062,.0045],'oro',6,chiuso=False)
    orl=[gv(a,1.858-.030*min(1,max(0,(abs(math.sin(a))*.1235-.03)/.10))**2-.003,.002) for a in np.linspace(-1.50,1.50,30)];E.filo([p for p in orl if p is not None],.0050,'oro',6,chiuso=False)
    E.due(muovi(tornio([(.0,-.004),(.0175,-.004),(.0175,.004),(.012,.009),(.0,.011)],14,asse='x'),None,(.1235,1.815,-.004)),'oro',osso=T3)
    # cresta sulla calotta
    cre=[g.B.ray_cast(Vector(V3(0,1.845,-.012)+V3(0,math.sin(t),math.cos(t))*.5),Vector(-V3(0,math.sin(t),math.cos(t))))[0] for t in np.linspace(.15,2.75,24)];E.filo([np.array(p) for p in cre if p],[.0055,.0085,.0095,.0085,.005],'acciaio',6,chiuso=False,su=(1,0,0),flat=.7)
    anello(E,g,1.668,.0050,'oro',.002)
    # pennacchio che parte da dietro e scende morbido
    b=V3(0,1.968,-.055);E.add(muovi(tornio([(.0165,-.014),(.0165,.006),(.0125,.016),(.0155,.024)],12),euler(-.55,0,0),b),'oro',osso=T3)
    A=[(0,.018,-.010),(0,.075,-.038),(0,.098,-.098),(0,.058,-.170),(0,-.030,-.212),(0,-.125,-.226)]
    pennacchio(E,b,[(0,A,[.012,.034,.044,.040,.028,.003],'stoffa'),(.30,[(x,y*.92,z*.96) for x,y,z in A],[.010,.028,.036,.032,.021,.003],'stoffa2'),(-.30,[(x,y*.92,z*.96) for x,y,z in A],[.010,.028,.036,.032,.021,.003],'stoffa2')])
    return E
# ================================================================ B: barbuta reale con la T e gli occhi accesi
def elmo_B():
    E=Elmo('elmo_B');collo(E,lar=.98)
    y1,yt=1.850,1.975
    rx=unisci([(1.645,.108),(1.69,.101),(1.74,.105),(1.80,.117),(1.850,.119)],y1,yt,2.1);zf=unisci([(1.645,.142),(1.69,.136),(1.74,.134),(1.80,.134),(1.850,.130)],y1,yt,2.1);zb=unisci([(1.645,.130),(1.69,.116),(1.74,.117),(1.80,.132),(1.850,.135)],y1,yt,2.1)
    k=f1([(1.645,.60),(1.72,.50),(1.80,.32),(1.86,.22),(1.98,.05)])
    W,F=guscio(rx,zf,zb,k,calotta(1.645,y1,yt,14,11),72)
    # orlo basso: scende a punta davanti, si alza ai lati
    W,F,I=taglia(W,F,lambda w:(1.652+.030*np.clip(np.abs(w[:,0])/.10,0,1)**1.5*np.clip((w[:,2]+.07)/.09,0,1)**2)-w[:,1]);F=F[I]
    def T_(w):
        x=np.abs(w[:,0]);y=w[:,1]
        occhi=np.maximum(np.maximum(y-(1.822+.10*x),(1.790+.23*x*np.clip(x/.05,0,1))-y),x-.092)
        fend=np.maximum(np.maximum(y-1.800,1.640-y),x-(.0085+.16*np.clip(1.795-y,0,1)*.62*np.clip((1.80-y)/.10,0,1)))
        return np.maximum(np.minimum(occhi,fend),-w[:,2])
    Wo,Fo=W.copy(),F.copy()
    W,F,L=E.vuoto(W,F,T_,.026);g=su_guscio(Wo,Fo);E.lam(W,F,'acciaio',.011)
    for l in L:E.filo(semplifica(list(range(len(l))),l,.011),.0048,'oro',6)
    E.occhi(Wo,Fo,.044,1.8125,r=(.0165,.0062,.004),inc=.20,su=.0)
    # corona bassa: fascia e punte
    anello(E,g,1.846,.0068,'oro',.0035,56,flat=1.);anello(E,g,1.871,.0045,'oro',.0035,56)
    for a,pf in((0,1.35),(.34,.92),(-.34,.92),(.66,.62),(-.66,.62)):
        p=g(a,1.872,.003);q=g(a,1.852,.004)
        n=p-V3(0,p[1],-.012);n/=np.linalg.norm(n);Bn=base(n);h=.040*pf
        E.add(muovi(piastra([(-.0115,-.012),(.0115,-.012),(.0135,.008),(.0055,h*.55),(0,h),(-.0055,h*.55),(-.0135,.008)],.006,.0015,'xy'),Bn,p+n*.002),'oro',osso=T3)
    p=g(0,1.862,.008);E.add(muovi(gemma_((0,0,0),(.0125,.0155,.008),6),None,p),'gemma',osso=T3)
    for a in(.90,-.90,2.2,-2.2):p=g(a,1.859,.005);n=p-V3(0,p[1],-.012);n/=np.linalg.norm(n);E.add(muovi(gemma_((0,0,0),(.0075,.0085,.005),6),base(n),p),'gemma',ol=False,osso=T3)
    # orlo basso
    def yb(t):
        p=g(t,1.70);x=abs(p[0]);return 1.655+.030*min(1,x/.10)**1.5*min(1,max(0,(p[2]+.07)/.09))**2
    P=[g(t,yb(t),.001) for t in np.linspace(.16,TAU-.16,56)];E.filo([p for p in P if p is not None],.0050,'oro',6,chiuso=False)
    # cresta a spazzola, dalla fronte alla nuca
    c=V3(0,1.850,-.014);n=26;G=[];S=[]
    for t in np.linspace(.55,3.02,n):
        d=V3(0,math.sin(t),math.cos(t));h=g.B.ray_cast(Vector(c+d*.5),Vector(-d));p=np.array(h[0]);u=(t-.55)/2.47;S.append(p+d*.002);alt=.018+.066*math.sin(PI*min(1,u*.86+.13))**.75;w=.0155*(.45+.55*min(1,u*5));alt*=.55+.45*min(1,u*5)
        G.append([p+V3(-w*.75,0,0),p+d*alt*.55+V3(-w*1.25,0,0),p+d*alt*.92+V3(-w*.75,0,0),p+d*alt*1.02,p+d*alt*.92+V3(w*.75,0,0),p+d*alt*.55+V3(w*1.25,0,0),p+V3(w*.75,0,0)])
    G=np.array(G);
    for i in range(n):G[i,1:6]+=((i%2)*-.0045)*(G[i,3]-G[i,0])/np.linalg.norm(G[i,3]-G[i,0])
    Wq,Fq=griglia(G,True);m=7;Fq+=[tuple(range(m)),tuple((n-1)*m+q for q in range(m))];E.add((Wq,Fq),'stoffa',osso=T3)
    E.filo(S,[.012,.0145,.0145,.012],'oro',6,chiuso=False,su=(1,0,0),ol=True)
    # coda della cresta sulla schiena
    b=S[-1];ciuffo(E,b,[(0,.012,-.006),(0,-.008,-.052),(0,-.075,-.078),(0,-.165,-.080)],[.014,.028,.026,.003],'stoffa',flat=.6);ciuffo(E,b,[(0,.018,-.004),(0,.006,-.040),(0,-.050,-.064),(0,-.120,-.068)],[.010,.022,.020,.003],'stoffa2',flat=1.05)
    return E
# ================================================================ C: celata da battaglia con barbozza
def elmo_C():
    E=Elmo('elmo_C');collo(E)
    # barbozza: protegge mento e collo, sale a punta sul naso
    Wb,Fb=guscio([(1.625,.104),(1.67,.100),(1.72,.108),(1.80,.112)],[(1.625,.128),(1.67,.134),(1.715,.150),(1.76,.144),(1.80,.132)],[(1.62,.10),(1.80,.11)],[(1.625,.35),(1.70,.62),(1.80,.42)],np.linspace(1.625,1.800,13),64)
    Wb,Fb,I=taglia(Wb,Fb,lambda w:np.maximum(w[:,1]-(1.790-.030*np.clip(np.abs(w[:,0])/.10,0,1)**1.4),-w[:,2]-.03));Fb=Fb[I]
    gb=su_guscio(Wb,Fb);E.lam(Wb,Fb,'acciaio',.008)
    ob=[gb(a,1.788-.030*min(1,abs(math.sin(a))*1.12)**1.4,.001) for a in np.linspace(-1.55,1.55,30)];E.filo([p for p in ob if p is not None],.0050,'oro',6,chiuso=False)
    for y in(1.690,1.722):
        q=[gb(a,y+.012*abs(math.sin(a)),.001) for a in np.linspace(-1.5,1.5,26)];E.filo([p for p in q if p is not None],.0030,'acciaio',5,chiuso=False)
    # fondo scuro nella fessura e occhi
    Wd,Fd=guscio([(1.74,.098),(1.86,.104)],[(1.74,.112),(1.86,.112)],[(1.74,.1),(1.86,.1)],lambda y:.25,np.linspace(1.745,1.86,5),36);Wd,Fd,I=taglia(Wd,Fd,lambda w:-w[:,2]-.01);E.add(gia((Wd,[tuple(int(q) for q in t) for t in Fd[I]])),'scuro',ol=False,osso=T3)
    E.occhi(Wd,Fd,.043,1.803,r=(.0150,.0052,.004),inc=.16,su=.0135)
    # coppo: tondo e basso davanti, coda lunga dietro
    y1,yt=1.862,1.974
    rx=unisci([(1.700,.118),(1.75,.121),(1.80,.126),(1.862,.123)],y1,yt,2.15);zf=unisci([(1.70,.150),(1.80,.150),(1.862,.139)],y1,yt,2.15);zb=unisci([(1.700,.206),(1.725,.186),(1.76,.164),(1.80,.147),(1.862,.139)],y1,yt,2.1)
    k=f1([(1.70,.42),(1.80,.36),(1.88,.18),(1.98,.02)])
    W,F=guscio(rx,zf,zb,k,calotta(1.700,y1,yt,12,11),72)
    def bordo(w): # quota dell'orlo: alto davanti (vista), scende verso la nuca
        t=np.clip((.075-w[:,2])/.17,0,1);t=t*t*(3-2*t);return 1.818-.011*np.clip(1-np.abs(w[:,0])/.07,0,1)-t*.098
    W,F,I=taglia(W,F,lambda w:bordo(w)-w[:,1]);F=F[I];g=su_guscio(W,F);E.lam(W,F,'acciaio',.009)
    lo=[l for l in orli(F) if len(l)>20]
    for l in lo:E.filo(semplifica(l,W,.012),.0058,'acciaio2',6,ol=True)
    # rinforzo della fronte: piastra sagomata a punta
    fr=lambda w:np.maximum(np.maximum(w[:,1]-(1.893-.35*np.abs(w[:,0])+.022*np.clip(1-np.abs(w[:,0])/.03,0,1)),1.828+.06*np.abs(w[:,0])-w[:,1]),-w[:,2]+.02)
    Wf,Ff=guscio(rx,zf,zb,k,calotta(1.700,y1,yt,12,11),72,off=.0065);Wf,Ff,I=taglia(Wf,Ff,fr);E.lam(Wf,Ff[I],'acciaio2',.008)
    gf=su_guscio(Wf,Ff);rivetti(E,gf,[(a,1.840+.006*abs(math.sin(a))) for a in np.linspace(-1.02,1.02,9)],.0044,'oro')
    # costola centrale tagliente
    c=V3(0,1.850,-.012);S=[]
    for t in np.linspace(.50,3.10,24):
        d=V3(0,math.sin(t),math.cos(t));h=g.B.ray_cast(Vector(c+d*.5),Vector(-d))
        if h[0]:S.append(np.array(h[0]))
    E.filo(S,[.005,.010,.0115,.010,.004],'acciaio',4,chiuso=False,su=(1,0,0),flat=.55,ol=True)
    # lamelle sulla coda
    for q in(1.768,1.744):anello(E,g,q,.0030,'acciaio2',.001,26,PI-1.02,PI+1.02)
    E.due(muovi(tornio([(.0,-.004),(.0150,-.004),(.0150,.004),(.010,.008),(.0,.010)],12,asse='x'),None,(.1240,1.822,-.010)),'oro',osso=T3)
    # segni di battaglia
    for p,q in(((.45,1.925),(.80,1.885)),((-.62,1.905),(-.80,1.868)),((-1.05,1.90),(-1.32,1.872))):
        P=[g(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,-.0004) for t in np.linspace(0,1,7)];E.filo([x for x in P if x is not None],[.0004,.0024,.0020,.0004],'acciaio2',4,chiuso=False)
    # piuma bassa, stesa all'indietro
    b=V3(0,1.955,-.062);E.add(muovi(tornio([(.0150,-.014),(.0150,.004),(.0115,.012),(.0145,.020)],12),euler(-.95,0,0),b),'oro',osso=T3)
    A=[(0,.010,-.012),(0,.040,-.055),(0,.036,-.118),(0,-.010,-.180),(0,-.085,-.215)]
    pennacchio(E,b,[(0,A,[.011,.030,.036,.026,.003],'stoffa'),(.26,[(x,y*.85-.004,z*.95) for x,y,z in A],[.009,.025,.029,.020,.003],'stoffa2'),(-.26,[(x,y*.85-.004,z*.95) for x,y,z in A],[.009,.025,.029,.020,.003],'stoffa2')])
    return E
ELMI={'A':elmo_A,'B':elmo_B,'C':elmo_C}

# ================================================================ montaggio dal vivo nella finestra di Blender
PAL={'pelle': 14856332, 'capelli': 5911584, 'stoffa': 2906040, 'stoffa2': 2767462, 'stoffa3': 2377638, 'cuoio': 5913640, 'cuoio2': 4861468, 'acciaio': 9411768, 'acciaio2': 6845583, 'oro': 14723128, 'scuro': 1511964, 'bianco': 16184042, 'iride': 4876858, 'bocca': 13144437, 'pelo': 9076856, 'gemma': 5813503, 'lana': 14208180, 'osso': 15129798, 'scudo': 1}
def dal_vivo(passo=.35):
    sc=bpy.data.scenes.get('Elmi del Cavaliere')
    if sc:
        for o in list(sc.objects): bpy.data.objects.remove(o)
    else: sc=bpy.data.scenes.new('Elmi del Cavaliere')
    w=bpy.context.window_manager.windows[0]; w.scene=sc
    for ar in w.screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active; sp.shading.type='SOLID'; sp.shading.color_type='MATERIAL'; sp.shading.show_cavity=True; sp.overlay.show_floor=False
            r=sp.region_3d; r.view_perspective='PERSP'; r.view_location=(0,0,1.83); r.view_distance=1.5
            r.view_rotation=Vector((0.35,-1,0.12)).to_track_quat('Z','Y')
    coda=[]
    for k,(x,nome) in {'A':(-.45,'A Bacinetto a punta'),'B':(0,'B Barbuta reale'),'C':(.45,'C Celata da battaglia')}.items():
        c=bpy.data.collections.new(nome); sc.collection.children.link(c)
        coda+=[(c,x,i,p) for i,p in enumerate(ELMI[k]().p)]
    n=len(coda)
    def avanti():
        for _ in range(2):
            if not coda: return None
            c,x,i,(W,F,sl,ol,osso,an)=coda.pop(0)
            F=fuori(W,F); me=bpy.data.meshes.new('%s %02d'%(c.name[0],i)); me.from_pydata([(p[0],-p[2],p[1]) for p in np.asarray(W).tolist()],[],[tuple(int(q) for q in f) for f in F])
            me.materials.append(materiale(SLOT[sl],PAL)); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(38))
            o=bpy.data.objects.new(me.name,me); o.location.x=x; c.objects.link(o)
        return passo
    bpy.app.timers.register(avanti,first_interval=.2); return n

if __name__!='prova': PEZZI=dal_vivo()
