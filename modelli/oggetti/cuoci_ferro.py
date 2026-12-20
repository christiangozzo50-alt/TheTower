"""python3 cuoci_ferro.py <cartella> <modulo> <GRUPPO> <file> [pezzi…]: scrive c_<file>-3.json, come cuoci_ambienti.py ma per i gruppi della Torre di Ferro"""
import sys,os,json,importlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import ferro
D,mod,gr,f=sys.argv[1:5]; M=importlib.import_module(mod); T=getattr(M,gr); solo=sys.argv[5:] or list(T); p=os.path.join(D,'c_'+f+'-3.json'); r=json.load(open(p))['r'] if os.path.exists(p) and sys.argv[5:] else {}
for k in solo:
    pulisci(); P,tri=T[k](); mx=max(abs(q[0]).max() for q in P.p); sc=1 if mx<2.70 else round(mx/2.68+.005,2)
    if sc!=1: P.p=[(q[0]/sc,)+tuple(q[1:]) for q in P.p]
    ob=P.oggetto(tri=tri); j,nv,nt=esporta(ob,False,.16/sc,{'s':sc} if sc!=1 else None); r[f+'.'+k]=j; print(k,ob['tri'],'->',nt,'punti',nv,flush=True)
json.dump({'c':getattr(M,'PAL_'+gr,ferro.PAL_FERRO),'r':r},open(p,'w')); print(os.path.getsize(p)//1024,'KB')
