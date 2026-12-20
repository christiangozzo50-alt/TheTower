import bpy,json,struct,numpy as np,sys,math
sys.path.insert(0,'/home/claude/cl'); from scelte import *
bpy.ops.wm.read_factory_settings(use_empty=True); SC=bpy.context.scene
SLOT=['pelle','capelli','stoffa','stoffa2','stoffa3','cuoio','cuoio2','acciaio','acciaio2','oro','scuro','bianco','iride','bocca','pelo','gemma','lana','osso']
def apri(f):
    b=open(f,'rb').read(); l=struct.unpack('<I',b[:4])[0]; J=json.loads(b[4:4+l]); o=4+l; o+=-o%4; n=J['n']; V=np.frombuffer(b,'<i2',n*3,o).reshape(-1,3)*J['s']; o+=n*9; S=np.frombuffer(b,'u1',n,o); o+=2*n; o+=-o%4; return J,V,S,np.frombuffer(b,'<u4' if J['i32'] else '<u2',J['t']*3,o).reshape(-1,3)
def mat(k,J):
    c=J['pal'][k]; n='%s_%06x'%(SLOT[k],c); m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; L=[(((c>>s)&255)/255)**2.2 for s in (16,8,0)]; m.diffuse_color=(*L,1); m.metallic=J['met'][k]*.6; m.roughness=.45; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*L,1); b.inputs['Metallic'].default_value=J['met'][k]*.8; b.inputs['Roughness'].default_value=.4 if J['met'][k] else .7
    if J['em'][k]: b.inputs['Emission Color'].default_value=(*L,1); b.inputs['Emission Strength'].default_value=2
    return m
tm=bpy.data.materials.new('scritte'); tm.diffuse_color=(.9,.5,.2,1)
def fila(nome,D,pre,y,passo,h):
    C=bpy.data.collections.new(nome); SC.collection.children.link(C); N=len(D)
    for i,(k,(v,t)) in enumerate(D.items()):
        J,V,S,T=apri(f'/home/claude/cl/m/{pre}_{k}{v}.bin'); q=np.round(V*20000).astype(int); u,ix,inv=np.unique(np.c_[q,S],axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); V2=V[ix]; F=inv[T]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
        me=bpy.data.meshes.new(t); me.from_pydata(np.c_[V2[:,0],-V2[:,2],V2[:,1]].tolist(),[],F.tolist()); s=S[ix][F[:,0]]; use=sorted(set(s.tolist())); [me.materials.append(mat(a,J)) for a in use]; me.polygons.foreach_set('material_index',[use.index(a) for a in s]); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.set_sharp_from_angle(angle=math.radians(42)); me.validate()
        o=bpy.data.objects.new(t,me); o.location=((i-(N-1)/2)*passo,y,0); C.objects.link(o)
        c=bpy.data.curves.new('scritta '+t,'FONT'); c.body=t; c.size=h; c.align_x='CENTER'; c.materials.append(tm); x=bpy.data.objects.new('scritta '+t,c); x.location=(o.location.x,y-passo*.42,.01); C.objects.link(x)
fila('Eroi',EROI,'e',-9,2.6,.20); fila('Mostri',MOSTRI,'m',0,2.6,.20); fila('Guardiani',GUARDIANI,'g',11,6.4,.5)
L=bpy.data.lights.new('sole','SUN'); L.energy=3; o=bpy.data.objects.new('sole',L); o.rotation_euler=(.8,.2,.5); SC.collection.objects.link(o)
import os; os.makedirs('/mnt/user-data/outputs',exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath='/mnt/user-data/outputs/Torre_di_Ferro_personaggi.blend',compress=True)
