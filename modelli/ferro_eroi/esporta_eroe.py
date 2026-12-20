"""Dal pezzo in posa di riposo (motore delle proposte: cf.py, abiti.py) al file di un eroe del gioco: <nome>-3.json, poi strumenti/comprimi-modelli.mjs"""
import sys,os,json; sys.path.insert(0,os.environ.get('CL','/home/claude/cl'))
from abiti import *
import bpy,bmesh
SCURI={}
def oggetto_eroe(P,nome,tri=None):
    corpi=[p for p in P.p if p[5]<0 and not callable(p[4])]; altri=[p for p in P.p if not(p[5]<0 and not callable(p[4]))]
    V=[];F=[];M=[];C=[];B=[];o=0
    def agg(W,T,sl,ol,b):
        nonlocal o
        V.append(W);F.extend(tuple(int(i)+o for i in t) for t in T);M.extend([sl]*len(T));C.extend([int(ol)]*len(T));B.append(b);o+=len(W)
    for W,T,sl,ol,b,_ in corpi: agg(np.array(W,float),T,sl,ol,b)
    nb=o
    for W,f,sl,ol,osso,an in sorted(altri,key=lambda q:not q[3]):
        W=np.array(W,float); f=fuori(W,f) if not isinstance(f,np.ndarray) else f
        if callable(osso): b=osso(W)
        elif isinstance(osso,np.ndarray): b=osso
        else:
            b=np.zeros((len(W),17))
            for k,w in (osso.items() if isinstance(osso,dict) else [(osso,1.)]): b[:,O(k)]=w
        agg(W,f,sl,ol,b)
    V=np.vstack(V);B=np.vstack(B)
    # i pezzi del corpo tagliati per materiale tornano una pelle sola
    if nb:
        k=np.round(V[:nb]*20000).astype(int); _,pr,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); m=np.r_[pr[inv],np.arange(nb,len(V))]; F=[tuple(int(m[i]) for i in f) for f in F]
    ok=[i for i,f in enumerate(F) if len(set(f))==len(f)]; F=[F[i] for i in ok];M=[M[i] for i in ok];C=[C[i] for i in ok]
    us=np.unique(np.concatenate([np.array(f) for f in F])); mp=-np.ones(len(V),int); mp[us]=np.arange(len(us)); V=V[us];B=B[us];F=[tuple(int(mp[i]) for i in f) for f in F]
    # prima le facce con il contorno
    od=sorted(range(len(F)),key=lambda i:-C[i]); F=[F[i] for i in od];M=[M[i] for i in od];C=[C[i] for i in od]
    me=bpy.data.meshes.new(nome); me.from_pydata(V.tolist(),[],F); use=sorted(set(M))
    for q in use: me.materials.append(materiale(SLOT[q]))
    me.polygons.foreach_set('material_index',[use.index(q) for q in M]); a=me.attributes.new('contorno','INT','FACE'); a.data.foreach_set('value',C)
    ob=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(ob); B/=B.sum(1)[:,None]+1e-9
    for k in range(17):
        if B[:,k].any():
            g=ob.vertex_groups.new(name='osso%d'%k)
            for i in np.nonzero(B[:,k]>.004)[0]: g.add([int(i)],float(B[i,k]),'REPLACE')
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(50)); n=sum(len(p.vertices)-2 for p in me.polygons); ob['tri']=n
    if tri and n>tri: m=ob.modifiers.new('Decimate','DECIMATE'); m.ratio=tri/n; m.use_collapse_triangulate=True
    return ob
def salva_eroe(P,nome,pal,tri=None,D='/home/claude/cotti'):
    pulisci(); ob=oggetto_eroe(P,nome,tri); j,nv,nt=esporta(ob,True,.12); j=dict(j); pl=dict(PAL0,**pal); j['c']={k:pl[k] for k in SLOT}; json.dump(j,open(f'{D}/{nome}-3.json','w')); print(nome,'triangoli',ob['tri'],'->',nt,'punti',nv,flush=True)
