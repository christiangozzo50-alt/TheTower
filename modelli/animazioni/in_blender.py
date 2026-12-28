"""Porta un personaggio con le sue animazioni nella finestra di Blender (scena 'The Tower animazioni').
Le azioni sono modificabili: una per movimento, 60 fotogrammi al secondo. FILE = animazioni_dati.json.z, CHI = nome, X = posto."""
import bpy,json,zlib,numpy as np
from mathutils import Matrix,Quaternion,Vector
def carica(FILE):return json.loads(zlib.decompress(open(FILE,'rb').read()))
V=lambda x,y,z:Vector((x,-z,y))
def scena():
    s=bpy.data.scenes.get('The Tower animazioni') or bpy.data.scenes.new('The Tower animazioni');s.render.fps=60;return s
def materiale():
    m=bpy.data.materials.get('TT_colori')
    if m:return m
    m=bpy.data.materials.new('TT_colori');m.use_nodes=True;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;return m
def maglia(nome,pos,col,ix,sc):
    n=len(pos)//3;col=np.array(col).round().astype(np.uint16).view(np.float16).astype(float).tolist();me=bpy.data.meshes.new(nome);me.from_pydata([V(*pos[i*3:i*3+3]) for i in range(n)],[],[ix[i:i+3] for i in range(0,len(ix),3)]);a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');f=[]
    for i in range(n):f+=col[i*3:i*3+3]+[1.]
    a.data.foreach_set('color',f);me.materials.append(materiale());me.shade_smooth();o=bpy.data.objects.new(nome,me);sc.collection.objects.link(o);return o
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))      # dallo spazio del gioco (y alto) a quello di Blender (z alto)
def costruisci(D,chi,x,scala=1):
    sc=scena();J=D['chi'][chi];O=D['ossa'];PA=D['padre'];ar=bpy.data.armatures.new(chi+'_ossa');A=bpy.data.objects.new(chi,ar);sc.collection.objects.link(A);A.location=(x,0,0);A.scale=(scala,)*3;ar.display_type='STICK'
    w=bpy.context.window;w.scene=sc;vl=sc.view_layers[0];vl.objects.active=A;bpy.ops.object.mode_set(mode='EDIT');testa=[]
    for i,n in enumerate(O):
        h=V(*D['pos'][i])+(testa[PA[i]] if PA[i]>=0 else Vector());testa.append(h);b=ar.edit_bones.new(n);b.head=h;b.tail=h+Vector((0,0,.1 if i<4 else -.1));b.roll=0
        if PA[i]>=0:b.parent=ar.edit_bones[O[PA[i]]]
    bpy.ops.object.mode_set(mode='OBJECT')
    # la figura e' scolpita a braccia aperte: la si porta nella posa di riposo dello scheletro
    G=[0,1,2,3,4,5,7,8,10,11,12,13,14,15,2,2,2];INV=[Matrix([[e[c*4+r] for c in range(4)] for r in range(4)]) for e in J['inv']]
    ris=[];S=.76
    for k in range(17):
        i=G[k];h=testa[i];t=Matrix.Translation((h.x,h.z,-h.y))
        if k==3:t=t@Matrix.Scale(S,4)
        ris.append(t@INV[k])
    for k in (14,15,16):ris[k]=ris[2]
    p=J['pos'];n=len(p)//3;q=[]
    for i in range(n):
        v=Vector(p[i*3:i*3+3]);r=Vector();tot=0
        for a in range(4):
            w_=J['sw'][i*4+a]
            if w_>0:r+=(ris[J['si'][i*4+a]]@v)*w_;tot+=w_
        r/=tot or 1;q+=[r.x,r.y,r.z]
    o=maglia(chi+'_corpo',q,J['col'],J['ix'],sc);o.parent=A;gr={}
    for i in range(n):
        for a in range(4):
            w_=J['sw'][i*4+a]
            if w_>0:gr.setdefault(O[G[J['si'][i*4+a]]],{}).setdefault(round(w_,2),[]).append(i)
    for g,W in gr.items():
        vg=o.vertex_groups.new(name=g)
        for w_,L in W.items():vg.add(L,w_,'ADD')
    o.modifiers.new('ossa','ARMATURE').object=A
    for r in J['rig']:
        b=6 if r['arm']==0 else 9;h=testa[b];P=[c for i in range(0,len(r['V']),3) for c in (r['V'][i]+h.x,r['V'][i+1]+h.z,r['V'][i+2]-h.y)];a=maglia(chi+'_arma',P,r['C'],r['I'],sc);a.parent=A;a.vertex_groups.new(name=O[b]).add(range(len(P)//3),1,'ADD');a.modifiers.new('ossa','ARMATURE').object=A
    for pb in A.pose.bones:pb.rotation_mode='QUATERNION'
    return A
def anima(D,chi,A,quali=None):
    """una azione per movimento, piu' una sequenza con tutti in fila"""
    O=D['ossa'];ad=A.animation_data_create();c3=C.to_3x3();f0=1;seg=[]
    RB=[A.data.bones[n].matrix_local.to_3x3() for n in O]
    tutte=bpy.data.actions.new(chi+' · tutto in fila');tutte.use_fake_user=True;punti=[[[] for _ in range(4)] for _ in O];pp=[[] for _ in range(3)]
    for cl in D['chi'][chi]['clip']:
        if quali and cl['n'] not in quali:continue
        giri=3 if cl['n'] in('corsa','passo','camminata','carica') else 1;prec=[None]*16;F=[]
        for q,p in zip(cl['q'],cl['p']):
            r=[]
            for i in range(16):
                x,y,z,w=q[i*4:i*4+4] if not isinstance(q[0],list) else q[i];g=(c3@Quaternion((w,x,y,z)).to_matrix()@c3.transposed());m=(RB[i].transposed()@g@RB[i]).to_quaternion()
                if prec[i] and prec[i].dot(m)<0:m.negate()
                prec[i]=m;r.append(m)
            F.append((r,RB[0].transposed()@V(*p)))
        ac=bpy.data.actions.new(chi+' · '+cl['n']);ac.use_fake_user=True;curve(A,ac,O,[[[(f+1,F[f][0][i][k]) for f in range(len(F))] for k in range(4)] for i in range(16)],[[(f+1,F[f][1][k]) for f in range(len(F))] for k in range(3)])
        seg.append((cl['n'],f0))
        for _ in range(giri):
            for r,p in F:
                for i in range(16):
                    for k in range(4):punti[i][k].append((f0,r[i][k]))
                for k in range(3):pp[k].append((f0,p[k]))
                f0+=1
        f0+=8
    curve(A,tutte,O,punti,pp);return seg,f0
def curve(A,ac,O,Q,P):
    A.animation_data.action=ac
    if hasattr(ac,'slots') and not len(ac.slots):
        sl=ac.slots.new(id_type='OBJECT',name=A.name);ly=ac.layers.new('Layer');st=ly.strips.new(type='KEYFRAME');A.animation_data.action_slot=sl;cb=st.channelbag(sl,ensure=True);fc=cb.fcurves
    else:fc=ac.fcurves
    def una(path,k,L):
        c=fc.new(path,index=k);c.keyframe_points.add(len(L));c.keyframe_points.foreach_set('co',[v for t in L for v in t]);c.keyframe_points.foreach_set('interpolation',[1]*len(L));c.update()
    for i,n in enumerate(O):
        for k in range(4):una('pose.bones["%s"].rotation_quaternion'%n,k,Q[i][k])
    for k in range(3):una('pose.bones["%s"].location'%O[0],k,P[k])
