"""Vetrina in Blender dei 35 completi e delle 50 armi nuove, coi colori del gioco. python3 vetrina2.py <file.blend>"""
import re
from equip2 import *
from cuoci_equip2 import FT2
import armi2 as A2
from mathutils import Matrix
Q_J=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../src/js/'); js=open(Q_J+'70-oggetti-nuovi.js').read(); av=open(Q_J+'55-armi-vere.js').read(); i=av.index('const AVP=[')
AVP=[[int(x,16) for x in re.findall(r'0x([0-9a-f]+)',l)] for l in av[i:i+1600].split('\n')[1:8]]; K=['acciaio','acciaio2','oro','cuoio','cuoio2','pelo','capelli','stoffa','stoffa2','osso','scuro','gemma','bianco']; PAL=[dict(zip(K,a)) for a in AVP]
COL={m[0]:{k:int(v,16) for k,v in re.findall(r'(\w+):0x([0-9a-f]+)',m[1])} for m in re.findall(r"\['(\w+)',-?1,\[.*?\],\{(.*?)\}\]",js)}; NOM={m[0]:re.findall(r"'((?:[^'\\]|\\.)*)'",m[1])[1].replace("\\'","'") for m in re.findall(r"\['(\w+)',-?1,\[(.*?)\],\{",js)}
pulisci(); S=bpy.context.scene; S.name='The Tower equipaggiamento'
def coll(n): c=bpy.data.collections.new(n); S.collection.children.link(c); return c
def scritta(t,x,z,s,c): f=bpy.data.curves.new(t,'FONT'); f.body=t; f.size=s; f.align_x='CENTER'; f.materials.append(materiale('bianco',{'bianco':0xffe7a8})); o=bpy.data.objects.new('scritta '+t,f); c.objects.link(o); o.matrix_world=Matrix.Translation((x,-.4,z))@Matrix.Rotation(PI/2,4,'X')
n=0
for r,k,t in FT2:
    c=bpy.data.collections.get('Rarità %d'%(r+1)) or coll('Rarità %d'%(r+1)); pal={**PAL[r],**COL[t]}; T=T_[t]; x=(k-5)*1.35; z=-r*1.35
    for f in (lambda P:T.e(P,Mod(True)),T.c,T.g): P=Pezzo(t); f(P); ob=P.oggetto(coll=c,pal=pal,tri=8200); ob.matrix_world=Matrix.Translation((x,0,z-1.4))@Matrix.Rotation(-.3,4,'Z')@Matrix.Rotation(PI/2,4,'X'); n+=1
    scritta(NOM[t],x,z-.62,.075,c)
for i,(tp,L) in enumerate((k,v) for k,v in A2.N7.items() if k!='nucleo'):
    c=coll('Armi '+tp)
    for j,f in enumerate(L):
        q=[0,1,2,3,3][j]; P=f(q); W=np.vstack([p[0] for p in P.p]); mi,ma=W.min(0),W.max(0); s=.95/max(ma-mi); ob=P.oggetto(coll=c,pal=PAL[[0,1,2,4,5][j]],tri=5000); cc=(mi+ma)/2; ob.matrix_world=Matrix.Translation((7.4+j*1.15,0,.1-i*.98))@Matrix.Rotation(-.75 if tp not in('arco','bastone') else 0,4,'Y')@Matrix.Rotation(PI/2-.2,4,'Z')@Matrix.Rotation(PI/2,4,'X')@Matrix.Scale(s,4)@Matrix.Translation(tuple(-cc)); n+=1
me=bpy.data.meshes.new('fondale'); me.from_pydata([(-3,1.2,2),(14,1.2,2),(14,1.2,-11),(-3,1.2,-11)],[],[(0,1,2,3)]); f=bpy.data.objects.new('Fondale',me); S.collection.objects.link(f); me.materials.append(materiale('scuro',{'scuro':0x2a3040}))
for nm,e,rot in (('Sole',3.2,(.9,.15,.35)),('Riempi',1.2,(1.1,0,-.9))): l=bpy.data.lights.new(nm,'SUN'); l.energy=e; o=bpy.data.objects.new(nm,l); S.collection.objects.link(o); o.rotation_euler=rot
w=bpy.data.worlds.new('Mondo'); S.world=w; w.use_nodes=True; [setattr(x.inputs[1],'default_value',.9) for x in w.node_tree.nodes if x.type=='BACKGROUND']
cam=bpy.data.cameras.new('Camera'); cam.type='ORTHO'; cam.ortho_scale=15.4; o=bpy.data.objects.new('Camera',cam); S.collection.objects.link(o); o.location=(5.6,-20,-4.2); o.rotation_euler=(PI/2,0,0); S.camera=o; S.render.resolution_x=2200; S.render.resolution_y=1420; S.view_settings.view_transform='Standard'
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[1],compress=True); print('oggetti',n)
if len(sys.argv)>2: S.render.engine='CYCLES'; S.cycles.samples=20; S.cycles.use_denoising=False; S.render.filepath=sys.argv[2]; bpy.ops.render.render(write_still=True)
