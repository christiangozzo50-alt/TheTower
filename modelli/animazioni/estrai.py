# fbx -> npz: matrici mondiali (y alto, z avanti, metri) di ogni osso a 30/60 fps, piu' la posa a T
import bpy,sys,glob,os,numpy as np
B=['Hips','Spine','Spine1','Spine2','Neck','Head','RightShoulder','RightArm','RightForeArm','RightHand','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightUpLeg','RightLeg','RightFoot','RightToeBase','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightHandMiddle1','LeftHandMiddle1']
C=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]])   # Blender z alto -> y alto
out={}
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+'/*.fbx')):
        bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=f);a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
        pre=[b.name for b in a.data.bones if b.name.endswith('Hips')][0][:-4];ac=a.animation_data.action;f0,f1=ac.frame_range;S=bpy.context.scene;M=[]
        for t in range(int(f0),int(f1)+1):
            S.frame_set(t);W=np.array(a.matrix_world);M.append([C@W@np.array(a.pose.bones[pre+b].matrix) for b in B])
        R=[C@np.array(a.matrix_world)@np.array(a.data.bones[pre+b].matrix_local) for b in B]
        k=d+'/'+os.path.basename(f)[:-4];np.savez(os.environ.get('USCITA','out')+'/'+k.replace('/','__')+'.npz',M=np.array(M),R=np.array(R),fps=S.render.fps);h=np.array(M)[:,0,:3,3]
        print(k,len(M),S.render.fps,'bacino da',h[0].round(2),'a',h[-1].round(2),flush=True)
