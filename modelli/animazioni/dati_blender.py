"""python3 dati_blender.py <cartella coi modelli m_*.json> <uscita> nome... : prepara i file che in_blender.py apre"""
import sys,os,json,zlib,importlib,numpy as np,motore as m
D,U=sys.argv[1:3]
for n in sys.argv[3:]:
    m.FILTRO[0]=None;j=json.load(open('%s/m_%s.json'%(D,n)));c=[];mod=importlib.import_module(n if os.path.exists(n+'.py') else 'e_'+n)
    for cl in mod.CLIPS:
        st={};tot=max(2,round(cl.dur*60));us=[i/tot for i in range(tot+1)] if cl.ciclo else np.interp(np.linspace(0,cl.dur,tot+1),[cl.sec(k) for k in np.linspace(0,len(cl.tempi),400)],np.linspace(0,len(cl.tempi),400));Q=[];P=[]
        if cl.ciclo:
            for u in us:st['dt']=1/60;m.risolvi(cl.posa(u),st)
        for i,u in enumerate(us):
            st['dt']=1/60 if i or cl.ciclo else 0;q,p=m.risolvi(cl.posa(u),st);Q.append(q.round(4).tolist());P.append(p.round(4).tolist())
        c.append(dict(n=cl.nome,q=Q,p=P))
    b=json.dumps(dict(padre=m.PADRE,pos=m.POS,ossa=m.OSSA,chi={n:dict(pos=j['pos'],col=j['col'],si=j['si'],sw=j['sw'],ix=j['ix'],rig=j['rig'],inv=j['inv'],clip=c)}),separators=(',',':')).encode();open('%s/%s.z'%(U,n),'wb').write(zlib.compress(b,9))
