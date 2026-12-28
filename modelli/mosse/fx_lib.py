"""Attrezzi per modellare in Blender gli effetti delle mosse speciali di The Tower.
Ogni pezzo è una forma con due dati per punto:
  fuv     (u,v) u = lungo il verso della fiamma (0 alla base/testa, 1 in punta/coda), v = intorno o di traverso
  calore  0..1  quanto è caldo/luminoso (1 = nucleo bianco, 0 = bordo che sfuma); nelle rocce indica le crepe di lava
Nel gioco il materiale legge calore e fuv, ci fa scorrere sopra un rumore e lo colora con i colori della classe.
Coordinate: si modella in Blender (z in alto); l'esportazione passa a quelle del gioco (x destra, y alto, z verso chi guarda).
"""
import bpy, bmesh, math, json, base64, struct
import numpy as np
from mathutils import Vector, noise
PI=math.pi; TAU=2*PI
def lerp(a,b,t): return a+(b-a)*t
def sm(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)

# ------------------------------------------------------------ forme di base (punti, facce, fuv, calore)
class Forma:
    def __init__(s): s.P=[]; s.F=[]; s.UV=[]; s.C=[]
    def add(s,P,F,UV,C):
        o=len(s.P); s.P+=list(map(tuple,P)); s.UV+=list(map(tuple,UV)); s.C+=list(C); s.F+=[tuple(i+o for i in f) for f in F]; return s
    def unisci(s,b): return s.add(b.P,b.F,b.UV,b.C)

def griglia(R,C,chiudi=False):
    F=[]
    for i in range(R-1):
        for j in range(C if chiudi else C-1):
            a=i*C+j; b=i*C+(j+1)%C; F.append((a,b,b+C,a+C))
    return F

def cornice(P):
    """direzione, normale, binormale lungo un percorso (senza torsioni)"""
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    up=np.array((0,0,1.)) if abs(T[0][2])<.9 else np.array((1,0,0.))
    N=[np.cross(np.cross(T[0],up),T[0])]; N[0]/=np.linalg.norm(N[0])
    for i in range(1,len(P)):
        n=N[-1]-T[i]*np.dot(N[-1],T[i]); n/=np.linalg.norm(n)+1e-9; N.append(n)
    N=np.array(N); B=np.cross(T,N); return T,N,B

def tubo(P,raggi,giri=10,piatto=1.,su=None,cal=None,giro=0.,sp=1.):
    """tubo lungo un percorso, raggi in ogni punto; piatto<1 schiaccia (lingua di fuoco); cal(t,a)->calore"""
    P=np.array(P,float); n=len(P); r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(raggi)),raggi)
    T,N,B=cornice(P)
    if su is not None:
        su=np.array(su,float)
        for i in range(n):
            b=su-T[i]*np.dot(su,T[i]); b/=np.linalg.norm(b)+1e-9; B[i]=b; N[i]=np.cross(B[i],T[i])
    V=[];UV=[];C=[]
    for i in range(n):
        t=i/(n-1)
        for j in range(giri+1):
            a=j/giri*TAU+giro*t
            V.append(P[i]+r[i]*(N[i]*math.cos(a)*piatto+B[i]*math.sin(a)*sp)); UV.append((t,j/giri)); C.append(cal(t,math.cos(a)) if cal else 1-t*.7)
    F=[]
    for i in range(n-1):
        for j in range(giri):
            a=i*(giri+1)+j; F.append((a,a+1,a+giri+2,a+giri+1))
    return Forma().add(V,F,UV,C)

def giro_di(profilo,L,nt=28,nf=24,lobi=None,asse='x'):
    """forma di rotazione lungo -x (testa in 0, coda in -L): profilo(t) raggio; lobi(t,f) moltiplica il raggio"""
    V=[];UV=[];C=[]
    for i in range(nt+1):
        t=i/nt; x=-L*t
        for j in range(nf+1):
            f=j/nf*TAU; r=profilo(t)*(lobi(t,f) if lobi else 1)
            V.append((x,r*math.cos(f),r*math.sin(f))); UV.append((t,j/nf)); C.append(1.)
    F=[]
    for i in range(nt):
        for j in range(nf):
            a=i*(nf+1)+j; F.append((a,a+nf+1,a+nf+2,a+1))
    return Forma().add(V,F,UV,C)

def disco(r0,r1,nr,na,z=0.,cal=None):
    V=[];UV=[];C=[]
    for i in range(nr+1):
        t=i/nr; r=lerp(r0,r1,t)
        for j in range(na+1):
            a=j/na*TAU; V.append((r*math.cos(a),r*math.sin(a),z)); UV.append((t,j/na)); C.append(cal(t,a) if cal else 1-t)
    F=[]
    for i in range(nr):
        for j in range(na):
            a=i*(na+1)+j; F.append((a,a+1,a+na+2,a+na+1))
    return Forma().add(V,F,UV,C)

def piano(pts,cal=1.,uv=None):
    """poligono piatto (convesso) a ventaglio"""
    n=len(pts); c=np.mean(np.array(pts,float),0); V=[tuple(c)]+[tuple(p) for p in pts]; F=[(0,i+1,(i+1)%n+1) for i in range(n)]
    UV=[(0,.5)]+[(1,i/n) for i in range(n)]; C=[cal]+[cal*.8]*n; return Forma().add(V,F,UV,C)

def lingua(base,direz,L,w,curva=(0,0,0),nt=12,giri=8,piatto=.45,su=(0,1,0),cal0=1.,cal1=.15,sp=1.):
    """lingua di fuoco: parte larga alla base, si assottiglia e si piega in punta"""
    base=np.array(base,float); d=np.array(direz,float); d/=np.linalg.norm(d); cu=np.array(curva,float)
    P=[base+d*L*t+cu*(t*t) for t in np.linspace(0,1,nt)]
    R=[w*(.35+.65*math.sin(min(1,t*1.6+.25)*PI*.5))*(1-t)**.8+.004 for t in np.linspace(0,1,nt)]
    return tubo(P,R,giri,piatto,su,cal=lambda t,a:lerp(cal0,cal1,t**.8)*(.75+.25*abs(a)),sp=sp)

# ------------------------------------------------------------ dentro Blender
MAT={}
def materiale(nome,c0,c1,c2,forza=4.):
    """materiale per guardarlo in Blender: calore -> rampa di colore che si accende"""
    m=bpy.data.materials.get(nome) or bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='calore'; at.attribute_type='GEOMETRY'
    rp=nt.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0.; e[0].color=(*c0,1); e[1].position=1.; e[1].color=(*c2,1)
    mid=e.new(.55); mid.color=(*c1,1)
    em=nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=forza
    tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); add=nt.nodes.new('ShaderNodeAddShader')
    out=nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(at.outputs['Fac'],rp.inputs['Fac']); nt.links.new(rp.outputs['Color'],em.inputs['Color'])
    nt.links.new(em.outputs[0],add.inputs[0]); nt.links.new(tr.outputs[0],add.inputs[1]); nt.links.new(add.outputs[0],out.inputs['Surface'])
    try: m.surface_render_method='BLENDED'
    except Exception: pass
    m.diffuse_color=(*c1,1); MAT[nome]=m; return m

def materiale_roccia(nome,roccia,lava):
    m=bpy.data.materials.get(nome) or bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='calore'; at.attribute_type='GEOMETRY'
    bs=nt.nodes.new('ShaderNodeBsdfPrincipled'); bs.inputs['Base Color'].default_value=(*roccia,1); bs.inputs['Roughness'].default_value=.9
    bs.inputs['Emission Color'].default_value=(*lava,1); nt.links.new(at.outputs['Fac'],bs.inputs['Emission Strength'])
    out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(bs.outputs[0],out.inputs['Surface']); m.diffuse_color=(*roccia,1); MAT[nome]=m; return m

def in_blender(nome,f,mat,pos=(0,0,0),coll=None,liscio=True):
    me=bpy.data.meshes.get(nome)
    if me: 
        o=bpy.data.objects.get(nome)
        if o: bpy.data.objects.remove(o)
        bpy.data.meshes.remove(me)
    me=bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float,p)) for p in f.P],[],[tuple(int(i) for i in q) for q in f.F]); me.update()
    a=me.attributes.new('calore','FLOAT','POINT'); a.data.foreach_set('value',np.clip(np.array(f.C,float),0,1).astype(np.float32))
    u=me.attributes.new('fuv','FLOAT2','POINT'); u.data.foreach_set('vector',np.array(f.UV,np.float32).ravel())
    if liscio:
        try: me.shade_smooth()
        except Exception: pass
    me.materials.append(mat); o=bpy.data.objects.new(nome,me); o.location=pos
    (coll or bpy.context.scene.collection).objects.link(o); return o

def esporta(o):
    """dal pezzo in Blender ai numeri del gioco (x, z, -y), triangoli"""
    me=o.data; me.calc_loop_triangles(); n=len(me.vertices)
    P=np.zeros(n*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3)
    P=np.stack([P[:,0],P[:,2],-P[:,1]],1)
    C=np.zeros(n,np.float32); me.attributes['calore'].data.foreach_get('value',C)
    U=np.zeros(n*2,np.float32); me.attributes['fuv'].data.foreach_get('vector',U)
    I=np.zeros(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',I)
    I=I.reshape(-1,3)[:,[0,2,1]].ravel()   # cambio di assi = specchio: si gira il verso dei triangoli
    s=float(np.abs(P).max())*1.0001 or 1.
    q=np.round(P/s*32767).astype(np.int16); uv=np.round(np.clip(U,0,1)*255).astype(np.uint8); c=np.round(np.clip(C,0,1)*255).astype(np.uint8)
    b=struct.pack('<IIf',n,len(I),s)+q.tobytes()+uv.tobytes()+c.tobytes()
    if len(b)%2: b+=b'\0'
    b+=I.astype(np.uint16).tobytes(); return {'n':n,'t':len(I)//3,'b':base64.b64encode(b).decode()}
