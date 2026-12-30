"""python3 monta_skin.py <cartella dei modelli aperti> <cartella json> nome... : corpo di prima + pezzi di rifiniture.py -> <nome>-3.json
I modelli si aprono con strumenti/apri-modello.mjs <file.bin> <uscita.json>. Poi: comprimi-modelli.mjs e il numero nuovo in EV_NUOVI (54-eroi-veri.js)."""
import sys,os,json,base64,struct,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','oggetti'),os.path.dirname(os.path.abspath(__file__))]
import bpy,lib,rifiniture as rf
from lib import *
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
D,U=sys.argv[1:3]
for nome in sys.argv[3:]:
    j=json.load(open('%s/src_%s.json'%(D,nome)));PAL=j['h']['c'];n=j['n'];q=np.array(j['q'],'<i2').reshape(-1,3);nr=np.array(j['nr'],'i1').reshape(-1,4)[:,:3];sl=np.array(j['slot'],'u1');sh=np.array(j['sh'],'u1');bi=np.array(j['bi'],'u1').reshape(-1,4)[:,:3];bw=np.array(j['bw'],'u1').reshape(-1,4)[:,:3];T=np.array(j['idx']).reshape(-1,3);nol=j['no']//3;P=q/12000
    ok=np.ones(len(T),bool);f=rf.TOGLI.get(nome)
    if f:
        _,u=np.unique(q,axis=0,return_inverse=True);u=u.ravel();e=np.vstack([u[T][:,[0,1]],u[T][:,[1,2]]]);m=u.max()+1;_,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(m,m)),directed=False);l=l[u];via=set()
        for c in np.unique(l):
            k=l==c;b=(bi[k,0]==3).mean()>.5
            if f(int(np.bincount(sl[k]).argmax()),P[k].min(0),P[k].max(0),b):via.add(c)
        ok=np.array([l[t[0]] not in via for t in T])
    A,B=T[:nol][ok[:nol]],T[nol:][ok[nol:]];K=np.vstack([A,B]);C=rf.Corpo(P,K,bi.astype(int),bw/255.)
    lib.pulisci();E=getattr(rf,nome)(C);ob=E.oggetto(pal=PAL);ob.data.set_sharp_from_angle(angle=math.radians(38));o,nv,nt=esporta(ob,True,.08)
    b=base64.b64decode(o['m']);n2,i2,o2,big=struct.unpack('<4I',b[:16]);p=16
    def g(t,c):
        global p;a=np.frombuffer(b,t,n2*c,p).reshape(-1,c);p+=a.nbytes;return a
    Q,N,S,H,I,Wt=g('<i2',3),g('i1',3),g('u1',1),g('u1',1),g('u1',3),g('u1',3);p+=-p%4;X=np.frombuffer(b,'<u4' if big else '<u2',i2,p).reshape(-1,3).astype(int)+n;c=o2//3
    TT=np.vstack([A,X[:c],B,X[c:]]);us,inv=np.unique(TT,return_inverse=True);TT=inv.reshape(-1,3);z=lambda a,d:np.vstack([a.reshape(len(a),-1),d.reshape(len(d),-1)])[us]
    raw=struct.pack('<4I',len(us),TT.size,(len(A)+c)*3,0)+z(q,Q).astype('<i2').tobytes()+z(nr,N).astype('i1').tobytes()+z(sl,S).astype('u1').tobytes()+z(sh,H).astype('u1').tobytes()+z(bi,I).astype('u1').tobytes()+z(bw,Wt).astype('u1').tobytes();raw+=b'\0'*(-len(raw)%4)+TT.astype('<u2').tobytes()
    json.dump(dict({'m':base64.b64encode(raw).decode()},**{k:v for k,v in j['h'].items() if k!='m'}),open('%s/%s-3.json'%(U,nome),'w'));print(nome,'nuovi',nt,'totale',len(TT),flush=True)
