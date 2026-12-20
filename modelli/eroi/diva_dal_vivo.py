"""Costruisce la Diva della brace nella finestra di Blender aperta, un pezzo alla volta, così la si guarda nascere.
Uso, nella console di Blender:  exec(open(r'<cartella>/diva_dal_vivo.py').read(),{'__file__':r'<cartella>/diva_dal_vivo.py'})
Nella cartella servono anche diva.py, lib.py e corpo_riferimento.npz. Alla fine salva lanciere3-3.json e il file .blend accanto.
"""
import bpy,sys,os,time,math,traceback
from mathutils import Quaternion,Vector,Matrix
QUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,QUI)
D=bpy.app.driver_namespace; w0=bpy.context.window_manager.windows[0]
# se c'è già una versione precedente la si rifà da capo
vecchia=bpy.data.scenes.get('Diva della brace'); sc=bpy.data.scenes.new('Diva della brace'); w0.scene=sc; sc.world=None
if vecchia:
    for o in list(vecchia.objects): bpy.data.objects.remove(o)
    bpy.data.scenes.remove(vecchia); sc.name='Diva della brace'
    for m in [m for m in bpy.data.meshes if not m.users]: bpy.data.meshes.remove(m)
    for c in [c for c in bpy.data.collections if c.name.startswith('Pezzi separati')]: bpy.data.collections.remove(c)
NS={'DIVA_VIVO':True,'USC':QUI,'RIF':os.path.join(QUI,'corpo_riferimento.npz'),'__file__':os.path.join(QUI,'diva.py'),'__name__':'diva'}
with bpy.context.temp_override(window=w0,scene=sc): exec(compile(open(NS['__file__'],encoding='utf-8').read(),'diva.py','exec'),NS)
su=bpy.data.objects.new('In piedi',None); su.rotation_euler=(math.pi/2,0,0); su.empty_display_size=.01; sc.collection.objects.link(su)
aree=[a for a in w0.screen.areas if a.type=='VIEW_3D']; r3=[a.spaces[0].region_3d for a in aree]
for a in aree:
    s=a.spaces[0]; s.shading.type='SOLID'; s.shading.color_type='MATERIAL'; s.shading.light='STUDIO'; s.shading.show_cavity=True; s.shading.show_shadows=False; s.shading.background_type='VIEWPORT'; s.shading.background_color=(.055,.04,.07); s.overlay.show_floor=False; s.overlay.show_axis_x=s.overlay.show_axis_y=False; s.overlay.show_cursor=False; s.overlay.show_relationship_lines=False; s.overlay.show_object_origins=False; s.overlay.show_outline_selected=False; s.show_region_ui=False
VIS={'corpo':(1.0,2.9,0),'busto':(1.30,1.7,.5),'mani':(1.0,1.7,-.6),'viso':(1.80,.72,.35),'chioma':(1.60,1.9,2.3),'fine':(1.04,3.0,.45)}
st={'i':0,'coda':[],'n':0,'a':0.,'v':list(VIS['corpo']),'fase':'calcola','t0':time.time(),'fatto':False,'err':None,'nome':'','giri':0}; D['diva']=st
def mostra(vista,dt):
    z,d,g=VIS[vista]; v=st['v']; k=min(1,dt*3)
    for i,q in enumerate((z,d,g)): v[i]+=(q-v[i])*k
    st['a']+=dt*.22
    for r in r3:
        r.view_perspective='PERSP'; r.view_location=Vector((0,0,v[0])); r.view_distance=v[1]; r.view_rotation=Quaternion((0,0,1),v[2]+.5*math.sin(st['a']))@Quaternion((1,0,0),math.radians(83))
def pezzo(p):
    P=NS['Pezzo']('Diva %03d'%st['n']); P.p=[p]; st['n']+=1; ob=P.oggetto(pal=NS['PAL']); ob.parent=su; ob['vivo']=1; return ob
def passo():
    try:
        with bpy.context.temp_override(window=w0,scene=sc): return _passo()
    except Exception: st['err']=traceback.format_exc(); st['fatto']=True; return None
def _passo():
    dt=.05
    if st['i']>=len(NS['PASSI']) and st['fase']=='calcola':
        ob,nv,nt=NS['esci'](); ob.name='Diva della brace'; ob.parent=su; st['tri']=nt; ob.hide_set(False)
        col=bpy.data.collections.new('Pezzi separati'); sc.collection.children.link(col)
        for o in [o for o in sc.objects if o.get('vivo')]: sc.collection.objects.unlink(o); col.objects.link(o)
        for l in w0.view_layer.layer_collection.children:
            if l.name==col.name: l.hide_viewport=True
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.path.dirname(QUI),'TheTower_diva_della_brace.blend'),check_existing=False); st['fase']='gira'; st['fatto']=True; st['nome']='finita'
    if st['fase']=='gira':
        st['giri']+=dt; mostra('fine',dt)
        for r in r3: r.view_rotation=Quaternion((0,0,1),st['giri']*.5)@Quaternion((1,0,0),math.radians(84))
        return None if st['giri']>40 else dt
    nome,vista,f=NS['PASSI'][min(st['i'],len(NS['PASSI'])-1)]
    if st['fase']=='calcola':
        k=len(NS['P_'].p); st['nome']=nome; w0.workspace.status_text_set('Claude sta modellando: '+nome); f(); st['coda']=list(NS['P_'].p[k:]); st['lotto']=max(1,math.ceil(len(st['coda'])/110)); st['fase']='posa'; st['tot']=len(st['coda'])
    q=st['coda']
    for _ in range(st['lotto']):
        if q: pezzo(q.pop(0))
    mostra(vista,dt)
    if not q:
        st['att']=st.get('att',0)+dt
        if st['att']>1.1: st['att']=0; st['i']+=1; st['fase']='calcola'
    return .05 if st['tot']>40 else .10
bpy.app.timers.register(passo,first_interval=.2)
