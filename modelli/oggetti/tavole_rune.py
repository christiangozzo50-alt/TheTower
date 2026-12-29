"""TAVOLE DELLE RUNE: le lastre di pietra dei potenziamenti, una per rarità (0 comune … 4 leggendaria, 5 evoluzione).
Qui:            python3 tavole_rune.py <cartella>      scrive tavola0..5.png (fronte, sfondo trasparente)
In Blender:     import tavole_rune; tavole_rune.scena()   le mette in fila in una scena nuova, una alla volta"""
import bpy,bmesh,math,random,sys,os
from mathutils import Vector,Matrix
W,H=.82,1.0; CY=.225; RR=.215      # mezza lastra: larga 1.64/2, il tondo della runa sta in alto
PI=math.pi
def lin(h): return tuple(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92 for c in (h>>16&255,h>>8&255,h&255))+(1,)
def mat(n,base,due=None,ruvido=.9,metallo=0,luce=0,scala=5,bordo=None,macchia=.45):
    m=bpy.data.materials.get('rune_'+n)
    if m: return m
    m=bpy.data.materials.new('rune_'+n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=ruvido; b.inputs['Metallic'].default_value=metallo
    t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scala; t.inputs['Detail'].default_value=9; t.inputs['Roughness'].default_value=.68; g=N.new('ShaderNodeTexCoord'); L.new(g.outputs['Object'],t.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=macchia-.13; r.color_ramp.elements[1].position=macchia+.17; r.color_ramp.elements[0].color=lin(due or base); r.color_ramp.elements[1].color=lin(base); L.new(t.outputs['Fac'],r.inputs['Fac']); esce=r.outputs['Color']
    if bordo is not None:   # spigoli consumati e fessure scure
        p=N.new('ShaderNodeNewGeometry'); q=N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position=.505; q.color_ramp.elements[1].position=.60; L.new(p.outputs['Pointiness'],q.inputs['Fac'])
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(q.outputs['Color'],x.inputs['Factor']); L.new(esce,x.inputs['A']); x.inputs['B'].default_value=lin(bordo); esce=x.outputs['Result']
        q=N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position=.40; q.color_ramp.elements[1].position=.49; q.color_ramp.elements[0].color=(.12,.12,.14,1); L.new(p.outputs['Pointiness'],q.inputs['Fac'])
        y=N.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs['Factor'].default_value=1; L.new(esce,y.inputs['A']); L.new(q.outputs['Color'],y.inputs['B']); esce=y.outputs['Result']
    L.new(esce,b.inputs['Base Color'])
    if luce: b.inputs['Emission Color'].default_value=lin(base); b.inputs['Emission Strength'].default_value=luce
    m.diffuse_color=lin(base); m.metallic=metallo; m.roughness=ruvido; return m
def ogg(n,me,C,m,padre=None):
    o=bpy.data.objects.new(n,me); C.objects.link(o); o.data.materials.append(m)
    if padre: o.parent=padre
    return o
def prisma(n,pts,y0,y1,C,m,padre=None,smusso=.012,seg=2):
    b=bmesh.new(); v=[b.verts.new((x,y0,z)) for x,z in pts]; f=b.faces.new(v); r=bmesh.ops.extrude_face_region(b,geom=[f]); bmesh.ops.translate(b,verts=[q for q in r['geom'] if isinstance(q,bmesh.types.BMVert)],vec=(0,y1-y0,0)); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    me=bpy.data.meshes.new(n); b.to_mesh(me); b.free(); o=ogg(n,me,C,m,padre)
    if smusso: q=o.modifiers.new('smusso','BEVEL'); q.width=smusso; q.segments=seg; q.limit_method='ANGLE'
    return o
def cilindro(n,x,z,y,r,h,C,m,padre=None,lati=40,smusso=.006,r2=None):
    b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=lati,radius1=r,radius2=r if r2 is None else r2,depth=h,matrix=Matrix.Translation((x,y,z))@Matrix.Rotation(PI/2,4,'X')); me=bpy.data.meshes.new(n); b.to_mesh(me); b.free(); o=ogg(n,me,C,m,padre)
    if smusso: q=o.modifiers.new('smusso','BEVEL'); q.width=smusso; q.segments=2; q.limit_method='ANGLE'
    return o
def anello(n,x,z,y,R,r,C,m,padre=None,lati=56,sez=10):
    b=bmesh.new(); G=[[b.verts.new((x+math.cos(a)*(R+r*math.cos(t)),y+r*math.sin(t),z+math.sin(a)*(R+r*math.cos(t)))) for t in [2*PI*j/sez for j in range(sez)]] for a in [2*PI*i/lati for i in range(lati)]]
    for i in range(lati):
        for j in range(sez): b.faces.new((G[i][j],G[(i+1)%lati][j],G[(i+1)%lati][(j+1)%sez],G[i][(j+1)%sez]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); me=bpy.data.meshes.new(n); b.to_mesh(me); b.free(); [setattr(p,'use_smooth',True) for p in me.polygons]; return ogg(n,me,C,m,padre)
def cristallo(n,p,d,l,r,C,m,padre=None):
    """prisma esagonale con la punta, da p verso d"""
    d=Vector(d).normalized(); M=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); b=bmesh.new(); A=[[b.verts.new(M@Vector((math.cos(PI/3*i+.3)*q,math.sin(PI/3*i+.3)*q,h))) for i in range(6)] for q,h in ((r*.8,0),(r,l*.62))]; T=b.verts.new(M@Vector((r*.15,0,l)))
    for i in range(6): b.faces.new((A[0][i],A[0][(i+1)%6],A[1][(i+1)%6],A[1][i])); b.faces.new((A[1][i],A[1][(i+1)%6],T))
    b.faces.new(A[0]); bmesh.ops.recalc_face_normals(b,faces=b.faces); me=bpy.data.meshes.new(n); b.to_mesh(me); b.free(); return ogg(n,me,C,m,padre)
def tubo(n,pts,r,C,m,padre=None,chiuso=False):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=chiuso
    for q,p in zip(s.points,pts): q.co=(*p,1)
    o=bpy.data.objects.new(n,c); C.objects.link(o); c.materials.append(m)
    if padre: o.parent=padre
    return o
# contorni: più è rara, più la cima si alza e si lavora
def sagoma(r):
    a,b=W/2,H/2
    if r==0: P=[(-a,-b),(a,-b),(a,b-.05),(a-.06,b),(-a+.04,b),(-a,b-.04)]
    elif r==1: P=[(-a+.03,-b),(a-.03,-b),(a,-b+.03),(a,b-.10),(a-.10,b),(-a+.10,b),(-a,b-.10),(-a,-b+.03)]
    elif r==2: P=[(-a+.015,-b),(a-.015,-b),(a,-b+.015),(a,b-.14),(.14,b-.02),(0,b+.03),(-.14,b-.02),(-a,b-.14),(-a,-b+.015)]
    elif r==3: P=[(-a+.015,-b),(a-.015,-b),(a,-b+.015),(a,b-.20),(a-.09,b-.05),(.12,b-.05),(0,b+.06),(-.12,b-.05),(-a+.09,b-.05),(-a,b-.20),(-a,-b+.015)]
    else: P=[(0,-b-.03),(.16,-b),(a-.06,-b),(a,-b+.06),(a,b-.22),(a-.05,b-.08)]+[(math.cos(t)*.27,b-.09+math.sin(t)*.15) for t in [PI*i/12 for i in range(13)]]+[(-a+.05,b-.08),(-a,b-.22),(-a,-b+.06),(-a+.06,-b),(-.16,-b)]
    return P
PIETRA=[(0x8f8a80,0x6e6a63,0xc9c2b2),(0x727b6e,0x545d53,0xa9b59f),(0x566a86,0x3b4b64,0x9fb9dc),(0x3f3054,0x271c38,0x8f6cc0),(0x57452f,0x35291d,0xc79a55),(0x3a1c24,0x210e14,0xb0474f)]
def tavola(r,C,x0=0,fino=True):
    rr=random.Random(10+r); E=bpy.data.objects.new(f'Tavola {r}',None); C.objects.link(E); E.location=(x0,0,0); E.empty_display_size=.05
    a,b,c=PIETRA[r]; m=mat(f'pietra{r}',a,b,.86 if r<3 else .55,0,0,6,c)
    o=prisma(f'Lastra {r}',sagoma(r),0,.16,C,m,E,.022,3)
    via=[]
    def taglia(q): q.hide_render=True; q.display_type='WIRE'; q.hide_set(True); d=o.modifiers.new('taglio','BOOLEAN'); d.operation='DIFFERENCE'; d.object=q; d.solver='EXACT'; via.append(q)
    taglia(cilindro(f'cavo {r}',0,CY,-.005,RR,.075,C,m,E,48,0))
    taglia(anello(f'solco {r}',0,CY,.0,RR+.035,.009,C,m,E))
    px,pz0,pz1=W/2-.055,-H/2+.055,-.035; taglia(prisma(f'riquadro {r}',[(-px+.03,pz0),(px-.03,pz0),(px,pz0+.03),(px,pz1-.03),(px-.03,pz1),(-px+.03,pz1),(-px,pz1-.03),(-px,pz0+.03)],-.03,.016,C,m,E,0))
    for i in range([16,11,6,4,3,5][r]):   # scheggiature sul bordo
        s=sagoma(r); k=rr.randrange(len(s)); p,q=Vector(s[k]),Vector(s[(k+1)%len(s)]); w=p.lerp(q,rr.random()); R=rr.uniform(.014,.036)*(1.25 if r==0 else 1); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=R,matrix=Matrix.Translation((w.x,rr.uniform(-.01,.03),w.y))@Matrix.Rotation(rr.random()*3,4,'X')); me=bpy.data.meshes.new('scheggia'); bm.to_mesh(me); bm.free(); taglia(ogg(f'scheggia {r}.{i}',me,C,m,E))
    if fino:
        q=o.modifiers.new('grana','REMESH'); q.mode='VOXEL'; q.voxel_size=.0065; q.use_smooth_shade=True
        for k,(n,sc,f) in enumerate((('CLOUDS',.16,.014),('CLOUDS',.035,.0055))): tx=bpy.data.textures.get(f'rune_{k}') or bpy.data.textures.new(f'rune_{k}',n); tx.noise_scale=sc; q=o.modifiers.new('rugoso','DISPLACE'); q.texture=tx; q.strength=f*(1 if r<3 else .5); q.mid_level=.5; q.texture_coords='GLOBAL'
    fe,ar,oro=mat('ferro',0x6d7480,0x4a4f59,.5,.85,0,14),mat('argento',0xc4d2e6,0x8796ad,.28,.95,0,14),mat('oro',0xf2b13c,0xb06f1c,.27,.95,0,14); a_,b_=W/2,H/2
    def angolo(sx,sz,mt,l=.13,s=.030): prisma('angolo',[(sx*x,sz*z) for x,z in ((a_+.008,b_-.0+.008),(a_-l,b_+.008),(a_-l+.02,b_-s),(a_-s,b_-s),(a_-s,b_-l+.02),(a_+.008,b_-l))][::(1 if sx*sz>0 else -1)],-.016,.03,C,mt,E,.006); cilindro('chiodo',sx*(a_-.016),sz*(b_-.016),-.018,.0105,.014,C,mt,E,12,.004)
    def sfera(p,R,mt,n='s'): bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=R,matrix=Matrix.Translation(p)); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); [setattr(f,'use_smooth',True) for f in me.polygons]; return ogg(n,me,C,mt,E)
    if r==0:    # crepa e laccio di corda
        co=mat('corda',0xb08a55,0x7b5a32,.95,0,0,40)
        for z in (-.012,): tubo('corda',[(-a_-.012,.02,z+.012),(-a_-.004,-.012,z+.006)]+[(-a_+W*i/30,-.016-.004*math.sin(i*1.6),z+.004*math.sin(i*2.1)) for i in range(1,30)]+[(a_+.004,-.012,z),(a_+.012,.02,z)],.0095,C,co,E)
        sfera((0,-.026,-.012),.021,co,'nodo'); tubo('capo',[(0,-.03,-.02),(.018,-.034,-.05),(.014,-.034,-.085)],.006,C,co,E); tubo('capo',[(0,-.03,-.02),(-.02,-.034,-.045),(-.027,-.034,-.07)],.006,C,co,E)
    if r==1:    # muschio e rametti, borchie di rame
        mu,fo,ra=mat('muschio',0x5f9a3a,0x2f5a22,1,0,0,22),mat('foglia',0x7fd05a,0x3f8a34,.7,0,0,18),mat('rame',0xc77d4a,0x7d4526,.4,.85,0,14)
        for cx,cz,n,s in ((-a_+.05,b_-.06,34,.075),(a_-.03,-b_+.06,26,.06),(a_-.05,b_-.05,14,.045),(-a_+.02,-b_+.02,12,.04)): [sfera((cx+rr.gauss(0,s*.6),-.004-rr.random()*.012,cz+rr.gauss(0,s*.5)),rr.uniform(.010,.024),mu,'muschio') for _ in range(n)]
        L=[(-a_+.0+.03*math.sin(t*5),-.018,b_-.06-t*.72) for t in [i/20 for i in range(21)]]; tubo('rametto',L,.006,C,mu,E)
        for i in range(1,20,2):
            p=Vector(L[i]); s=1 if i%4==1 else -1; prisma('foglia',[(p.x,p.z),(p.x+s*.020,p.z+.018),(p.x+s*.052,p.z+.016),(p.x+s*.024,p.z-.006)][::s],-.030,-.022,C,fo,E,.002)
        anello('cerchio',0,CY,-.004,RR+.006,.010,C,ra,E); [cilindro('borchia',sx*(a_-.045),z,-.004,.020,.022,C,ra,E,16,.006) for sx in (-1,1) for z in (-.03,) ]
    if r==2:    # argento e cristalli azzurri
        cr=mat('azzurro',0x6fc4ff,0x2f7fe0,.16,0,.22,9); anello('cerchio',0,CY,-.006,RR+.008,.012,C,ar,E); [angolo(sx,-1,ar) for sx in (-1,1)]
        [cilindro('borchia',math.cos(t)*(RR+.008),CY+math.sin(t)*(RR+.008),-.012,.018,.020,C,ar,E,6,.004) for t in (PI/4,3*PI/4,5*PI/4,7*PI/4)]
        for p,d,l,q in (((0,.03,b_+.0),(0,-.25,1),.115,.030),((-.045,.04,b_-.01),(-.45,-.2,1),.075,.021),((.045,.04,b_-.01),(.45,-.2,1),.08,.021),((-a_+.01,.02,b_-.16),(-.7,-.5,.8),.085,.022),((a_-.01,.02,b_-.16),(.7,-.5,.8),.085,.022)): cristallo('cristallo',p,d,l,q,C,cr,E)
        tubo('filo',[(-a_+.075,-.006,-.030),(a_-.075,-.006,-.030)],.007,C,ar,E)
    if r==3:    # ossidiana coi cristalli viola che la spaccano
        cr,ve=mat('viola',0xb56bff,0x6a22c8,.14,0,.30,8),mat('vena',0xd49bff,0xa14dff,.3,0,3.2,8); fr=mat('acciaio_viola',0x8a7aa8,0x4e4268,.3,.95,0,12); anello('cerchio',0,CY,-.008,RR+.010,.014,C,fr,E); anello('luce',0,CY,.006,RR-.012,.005,C,ve,E)
        for sx in (-1,1):
            for i,(z,l,q) in enumerate(((b_-.22,.17,.034),(b_-.29,.12,.026),(b_-.14,.12,.026),(-b_+.13,.13,.028),(-b_+.07,.10,.022),(-b_+.20,.08,.018))): cristallo('cristallo',(sx*(a_-.02),.03,z),(sx*(1.0),-.45,(.55 if z>0 else -.35)+rr.uniform(-.2,.2)),l,q,C,cr,E)
            cristallo('cristallo',(sx*.05,.04,b_-.0),(sx*.4,-.2,1),.11,.026,C,cr,E); angolo(sx,-1,fr,.10,.024)
        cristallo('cristallo',(0,.03,b_+.02),(0,-.25,1),.17,.036,C,cr,E)
    if r>=4:    # cornice d'oro, raggi, gemma; l'evoluzione ha corna e braci
        ge=mat('ambra' if r==4 else 'rubino',0xffa62e if r==4 else 0xff3b46,0xff6a10 if r==4 else 0xb00d28,.08,0,1.3,8); me_=oro; P=sagoma(r)
        tubo('cornice',[(x*.985,-.006,z*.985) for x,z in P],.0145,C,me_,E,True); anello('cerchio',0,CY,-.010,RR+.012,.016,C,me_,E); anello('luce',0,CY,.006,RR-.012,.005,C,ge,E)
        for i in range(16):   # raggiera attorno al tondo
            t=2*PI*(i+.5)/16; l=.052 if i%2 else .030; c_,s_=math.cos(t),math.sin(t); R0=RR+.030; w=.013; z0=CY+s_*R0
            if CY+s_*(R0+l)<-.02: continue
            prisma('raggio',[(c_*R0-s_*w,CY+s_*R0+c_*w),(c_*R0+s_*w,CY+s_*R0-c_*w),(c_*(R0+l),CY+s_*(R0+l))],-.010,.004,C,me_,E,.003)
        zt=b_+.045; cilindro('castone',0,zt,-.004,.058,.05,C,me_,E,8,.008); q=cilindro('gemma',0,zt,-.036,.043,.030,C,ge,E,8,.0,.024); q.rotation_euler=(0,0,0)
        for sx in (-1,1):
            tubo('voluta',[(sx*(.07+.075*u-.02*math.cos(u*7)),-.012,zt-.012-.07*u+.020*math.sin(u*9)) for u in [i/18 for i in range(28)]],.0085,C,me_,E); angolo(sx,-1,me_,.12,.030); cilindro('perno',sx*(a_-.055),-.032,-.006,.019,.022,C,ge,E,8,.004)
            if r==5:
                K=[(sx*(.20+.20*math.sin(u*1.75)),.03-.05*u,b_-.03+.20*u**1.15-.0*u) for u in [i/14 for i in range(15)]]
                for i in range(14): g=1-i/14; p,q_=Vector(K[i]),Vector(K[i+1]); d=q_-p; M=Matrix.Translation(p+d/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=14,radius1=.040*g+.004,radius2=.036*g+.002,depth=d.length*1.25,matrix=M); me=bpy.data.meshes.new('corno'); bm.to_mesh(me); bm.free(); [setattr(f,'use_smooth',len(f.vertices)==4) for f in me.polygons]; ogg('corno',me,C,mat('corno',0x4a2a2c,0x1f0f12,.4,.1,0,14),E)
                for z,l in ((.20,.12),(.10,.15),(-.02,.10),(-.30,.13),(-.20,.09)): cristallo('scheggia',(sx*(a_-.01),.03,z),(sx,-.35,.35 if z>0 else -.3),l,.025,C,ge,E)
    return E
def luci(C):
    def L(n,t,e,col,p,s=1):
        l=bpy.data.lights.new(n,t); l.energy=e; l.color=col; 
        if t=='AREA': l.size=s
        o=bpy.data.objects.new(n,l); C.objects.link(o); o.location=p; o.rotation_euler=(Vector((0,0,.05))-Vector(p)).to_track_quat('-Z','Y').to_euler(); return o
    return [L('chiave','AREA',34,(1,.88,.72),(-1.5,-1.5,2.0),.7),L('bordo','AREA',16,(.55,.68,1),(1.9,-.5,.6),.6),L('riempi','AREA',9,(.8,.85,1),(.3,-3.2,-.6),2)]
def telecamera(C,sc,alt=1.42,cz=.045):
    c=bpy.data.cameras.new('fronte'); c.type='ORTHO'; c.ortho_scale=alt; o=bpy.data.objects.new('fronte',c); C.objects.link(o); o.location=(0,-4,cz); o.rotation_euler=(PI/2,0,0); sc.camera=o; return o
def fai(out,chi=range(6),px=(492,600),camp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; C=sc.collection; sc.render.engine='CYCLES'; sc.cycles.samples=camp; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.render.resolution_x,sc.render.resolution_y=px; sc.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('m'); sc.world=w; w.use_nodes=True; next(x for x in w.node_tree.nodes if x.type=='BACKGROUND').inputs[0].default_value=(.16,.18,.24,1); luci(C); telecamera(C,sc)
    for r in chi:
        E=tavola(r,C); sc.render.filepath=os.path.join(out,f'tavola{r}.png'); bpy.ops.render.render(write_still=True)
        for o in list(E.children_recursive)+[E]: bpy.data.objects.remove(o,do_unlink=True)
if __name__=='__main__': fai(sys.argv[1],[int(k) for k in sys.argv[2:]] or range(6))
