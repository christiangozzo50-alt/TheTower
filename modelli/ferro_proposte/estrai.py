# estrae i corpi degli eroi dal file Blender: punti, facce, materiali, pesi delle ossa
import bpy,sys,numpy as np,pickle
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1],load_ui=False,use_scripts=False)
out={}
for o in bpy.data.objects:
    if o.type!='MESH' or not o.name.endswith('_corpo'): continue
    n=o.name[:-6]; me=o.data; co=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    W=np.array(o.matrix_world); co=co@W[:3,:3].T+W[:3,3]
    me.calc_loop_triangles(); t=np.zeros(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',t); m=np.zeros(len(me.loop_triangles),int); me.loop_triangles.foreach_get('material_index',m)
    w=np.zeros((len(co),len(o.vertex_groups)),np.float32)
    for v in me.vertices:
        for g in v.groups: w[v.index,g.group]=g.weight
    mats=[]
    for x in me.materials:
        b=next((q for q in x.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None) if x.node_tree else None
        c=b.inputs['Base Color'].default_value[:3] if b else x.diffuse_color[:3]; mats.append((x.name.split('.',1)[1],tuple(c)))
    A=o.parent; bones={b.name:(tuple(A.matrix_world@b.head_local),tuple(A.matrix_world@b.tail_local),b.parent.name if b.parent else None) for b in A.data.bones}
    out[n]=dict(v=co.astype(np.float32),t=t.reshape(-1,3),m=m,mats=mats,w=w,g=[g.name for g in o.vertex_groups],b=bones)
pickle.dump(out,open('/home/claude/cl/corpi.pkl','wb'))
c=out['cavaliere0']; print(len(out),sorted(out)); print(c['g']); print({k:[tuple(round(x,2) for x in q) if q and not isinstance(q,str) else q for q in v] for k,v in c['b'].items()}); print(c['mats']); print(c['v'].min(0),c['v'].max(0))
