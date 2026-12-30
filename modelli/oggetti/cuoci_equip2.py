"""python3 cuoci_equip2.py <cartella json> [temi…] ; con FOGLIO=<file.png> disegna anche il foglio di prova (elmo, fregio, corazza, guanti)"""
from equip2 import *
from mathutils import Matrix
FT2=[(r,i+5,t) for r,T in enumerate([['pescatore','spaventapasseri','taverniere','boscaiolo','minatore'],['oplita','giullare','corsaro','gladiatore','cinghiale'],['squalo','daimyo','farfalla','istrice','gufo'],['pipistrello','alchimista','medusa','idolo','carceriere'],['faraone','pavone','ape','monarca','scorpione'],['oni','cerbero','mantide','conte','behemoth'],['aurora','prisma','yggdrasil','leviatano','musa']]) for i,t in enumerate(T)]
def proteggi(ob):
    """nei guanti la riduzione colpisce solo gli ornamenti: la manica resta com'è, così la stoffa dell'eroe non la buca"""
    m=ob.modifiers.get('Decimate')
    if not m: return
    me=ob.data; n=len(me.vertices); co=np.zeros(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); pa=np.arange(n)
    def su(i):
        while pa[i]!=i: pa[i]=pa[pa[i]]; i=pa[i]
        return i
    for e in me.edges: a,b=su(e.vertices[0]),su(e.vertices[1]); pa[a]=b
    R=np.array([su(i) for i in range(n)]); T={}
    for p in me.polygons: q=T.setdefault(R[p.vertices[0]],[0,0]); q[0]+=p.area; q[1]+=len(p.vertices)-2
    # i pezzi lunghi come tutto l'avambraccio
    B={}
    for i in range(n): q=B.setdefault(R[i],[co[i].copy(),co[i].copy()]); q[0]=np.minimum(q[0],co[i]); q[1]=np.maximum(q[1],co[i])
    W={k:float(np.linalg.norm(B[k][1]-B[k][0])>.17 and t<900) for k,(a,t) in T.items()}
    g=ob.vertex_groups.new(name='tieni')
    for i in range(n): g.add([i],W.get(R[i],0),'REPLACE')
    m.vertex_group='tieni'; m.invert_vertex_group=True; m.vertex_group_factor=1.
if __name__=='__main__':
    import traceback
    LIM={'elmo':5000,'fregio':4400,'corazza':8200,'guanti':6800}
    D=sys.argv[1]; solo=sys.argv[2:]; err=0
    for r,n,t in FT2:
        if solo and t not in solo: continue
        if t not in T_: print('MANCA',t); continue
        out=[]
        for k in ('elmo','fregio','corazza','guanti'):
            try:
                pulisci(); P=Pezzo(k+t); T=T_[t]; T.e(P,Mod(k=='elmo')) if k in('elmo','fregio') else T.c(P) if k=='corazza' else T.g(P)
                for i,q in enumerate(P.p):
                    if not np.isfinite(q[0]).all(): print('NaN',k,t,i)
                pelle=k!='fregio'; ob=P.oggetto(tri=LIM[k]); proteggi(ob) if k=='guanti' else None; j,nv,nt=esporta(ob,pelle,.10); f='%s%d_%d'%(k,r,n); json.dump(j if pelle else {'r':{f:j}},open(os.path.join(D,f+'-3.json'),'w')); out.append('%s %d->%d'%(k,ob['tri'],nt))
            except Exception as e: out.append('ERR '+k+' '+repr(e)[:120]); traceback.print_exc(limit=-2)
        print(r,t,' | '.join(out),flush=True)
