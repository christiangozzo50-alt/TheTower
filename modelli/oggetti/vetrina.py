"""Monta la vetrina in Blender: tutti gli oggetti nuovi, in piedi, divisi per rarità, coi colori del gioco"""
import sys,os,re,json,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from armi import *
import equip as Q
from mathutils import Matrix
js=open('/home/claude/t/70-oggetti-nuovi.js').read(); idx=open('/home/claude/t/index0.html').read()
K=['acciaio','acciaio2','oro','cuoio','cuoio2','pelo','capelli','stoffa','stoffa2','osso','scuro','gemma','bianco']
i=idx.index('const AVP=['); AVP=[[int(x,16) for x in re.findall(r'0x([0-9a-f]+)',l)] for l in idx[i:i+1600].split('\n')[1:8]]
PAL=[dict(zip(K,a)) for a in AVP]
COL={m[0]:{k:int(v,16) for k,v in re.findall(r'(\w+):0x([0-9a-f]+)',m[2])} for m in re.findall(r"\['(\w+)',-?1,\[(.*?)\],\{(.*?)\}\]",js)}
NOMI={m[0]:[x.replace("\\'","'") for x in re.findall(r"'((?:[^'\\]|\\.)*)'",m[1])] for m in re.findall(r"\['(\w+)',-?1,\[(.*?)\],\{(.*?)\}\]",js)}
P5={k:int(v,16) for k,v in re.findall(r'(\w+):0x([0-9a-f]+)',re.search(r'5:\{acciaio(.*?)\}',js).group(0))}; P6={k:int(v,16) for k,v in re.findall(r'(\w+):0x([0-9a-f]+)',re.search(r'6:\{acciaio(.*?)\}',js).group(0))}
RAR=['Comune','Non comune','Rara','Epica','Leggendaria','Mitica','Divina']; RC=[0xb4ab9b,0x7fe08a,0x5aa9ff,0xc27bff,0xffb347,0xff5470,0x7ef9ff]
pulisci(); S=bpy.context.scene; n=0
def coll(nome,par=None): c=bpy.data.collections.new(nome); (par or S.collection).children.link(c); return c
def scritta(t,x,z,s,c,col,y=0,al='CENTER'):
    f=bpy.data.curves.new(t,'FONT'); f.body=t; f.size=s; f.align_x=al; f.extrude=.004; f.materials.append(materiale('bianco',{'bianco':col})); o=bpy.data.objects.new('scritta '+t,f); c.objects.link(o); o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.pi/2,4,'X'); return o
def posa(P,nome,x,z,c,pal,cy,s=1.,gira=0,y=0):
    global n; ob=P.oggetto(coll=c,pal=pal); ob.name=nome; ob.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(gira,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Scale(s,4)@Matrix.Translation((0,-cy,0)); n+=1; return ob
E_=coll('EQUIPAGGIAMENTO'); A_=coll('ARMI')
for r,T in enumerate(Q.TEMI):
    c=coll('%d %s'%(r+1,RAR[r]),E_); z0=-r*2.35; scritta(RAR[r],-1.1,z0+.45,.26,c,RC[r],al='RIGHT')
    for v,t in enumerate(T):
        x=v*2.5+.4; pal={**PAL[r],**COL[t]}; NN=NOMI[t]
        for k,dx,dz,cy,sc,g in (('elmo',-.45,.60,1.82,1.9,.35),('fregio',.45,.60,.04,1.75,.35),('corazza',-.30,-.28,1.36,1.5,.35),('guanti',.0,0,0,0,0)):
            P=Pezzo(k+' '+t)
            if k=='elmo': Q.elmo(t,P,Q.Mod(True))
            elif k=='fregio': Q.elmo(t,P,Q.Mod(False))
            elif k=='corazza': Q.corazza(t,P)
            else:
                Q.guanti(t,P); P.p=[q for q in P.p if q[0][:,0].mean()>0]; cx=(Q.GO+Q.BR@V3(0,-.18,0)); ob=P.oggetto(coll=c,pal=pal); ob.name=NN[2]; n+=1; ob.matrix_world=Matrix.Translation((x+.58,0,z0-.30))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Scale(1.7,4)@Matrix.Translation((-cx[0],-cx[1],0))
                continue
            posa(P,{'elmo':NN[0],'fregio':NN[0]+' (per chi ha il cappello)','corazza':NN[1]}[k],x+dx,z0+dz,c,pal,cy,sc,-g)
        scritta(NN[1],x-.3,z0-.90,.105,c,0xffffff,y=-.5)
tip=['spada','ascia','lancia','pugnali','martello','falce','katana','pugni','arco','bastone']; NA={'spada':'Falcione','ascia':'Mezzaluna','lancia':'Roncone','pugnali':'Kriss','martello':'Becco di corvo','falce':'Falce doppia','katana':'Nokogiri','pugni':'Lune gemelle','arco':'Arco a lame','bastone':'Lanterna'}
X0=12.6
for i,t in enumerate(tip):
    c=coll(NA[t],A_); z0=.2-i*1.75 if 0 else .6-i*1.72; scritta(NA[t],X0-.25,z0,.20,c,0xffe7a8,al='LEFT')
    mini={'pugnali':1.9,'pugni':2.3,'bastone':3.2}.get(t,.72)
    for q in range(4):
        pal=PAL[[0,1,2,4][q]]; P=N4[t](q); W=np.vstack([p[0] for p in P.p]); cy=(W[:,1].max()+W[:,1].min())/2
        o=posa(P,'%s %s'%(NA[t],['Comune','Non comune','Rara','Leggendaria'][q]),X0+2.3+q*1.5,z0,c,pal,cy,mini,math.pi/2-.2); o.matrix_world=Matrix.Translation((X0+2.3+q*1.5,0,z0))@Matrix.Rotation(-.8 if t not in('arco',) else 0,4,'Y')@Matrix.Translation((-X0-2.3-q*1.5,0,-z0))@o.matrix_world
        if t=='bastone': posa(nucleo4(q),'Lanterna nucleo %d'%q,X0+2.3+q*1.5+.62,z0,c,pal,0,mini,0)
    for q,(F,pal,nm) in enumerate(((NZ,P5,'Zannadrago'),(NE,P6,'Eclissi'))):
        x=X0+8.9+q*2.1; P=F[t](); W=np.vstack([p[0] for p in P.p]); cy=(W[:,1].max()+W[:,1].min())/2; o=posa(P,'%s (%s)'%(nm,t),x,z0,c,pal,cy,mini*1.12,math.pi/2-.2); o.matrix_world=Matrix.Translation((x,0,z0))@Matrix.Rotation(-.8 if t!='arco' else 0,4,'Y')@Matrix.Translation((-x,0,-z0))@o.matrix_world
        if t=='bastone': posa(F['nucleo'](),nm+' nucleo',x+.68,z0,c,pal,0,mini,0)
    if i==0: scritta('ZANNADRAGO',X0+8.9,z0+.95,.17,c,0xff8a2e); scritta('ECLISSI',X0+11.0,z0+.95,.17,c,0xc9a0ff)
scritta('THE TOWER · equipaggiamento nuovo',-1.0,1.75,.34,E_,0xffe7a8,al='LEFT'); scritta('armi nuove',X0-.25,1.75,.34,A_,0xffe7a8,al='LEFT')
me=bpy.data.meshes.new('fondale'); me.from_pydata([(-5,1.4,4),(29,1.4,4),(29,1.4,-18),(-5,1.4,-18)],[],[(0,1,2,3)]); f=bpy.data.objects.new('Fondale',me); S.collection.objects.link(f); me.materials.append(materiale('scuro',{'scuro':0x23262f}))
for nm,e,rot in (('Sole',3.2,(.9,.15,.35)),('Riempi',1.1,(1.1,0,-.9))): l=bpy.data.lights.new(nm,'SUN'); l.energy=e; l.angle=.2; o=bpy.data.objects.new(nm,l); S.collection.objects.link(o); o.rotation_euler=rot
w=bpy.data.worlds.get('World') or bpy.data.worlds.new('World'); S.world=w; w.use_nodes=True
bg=next((x for x in w.node_tree.nodes if x.type=='BACKGROUND'),None)
if bg: bg.inputs[0].default_value=(.30,.33,.42,1); bg.inputs[1].default_value=.9
cam=bpy.data.cameras.new('Camera'); cam.type='ORTHO'; cam.ortho_scale=31; o=bpy.data.objects.new('Camera',cam); S.collection.objects.link(o); o.location=(11.2,-30,-6.4); o.rotation_euler=(math.pi/2,0,0); S.camera=o; S.render.resolution_x=2400; S.render.resolution_y=1500
S.render.engine='BLENDER_EEVEE'; S.view_settings.view_transform='Standard'
bpy.ops.wm.save_as_mainfile(filepath='/mnt/user-data/outputs/TheTower_oggetti_nuovi.blend',compress=True); print('oggetti',n,'tri',sum(x.get('tri',0) for x in bpy.data.objects))
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=False; S.render.resolution_percentage=100; S.render.filepath='/home/claude/t/shots/vetrina.png'; bpy.ops.render.render(write_still=True)
