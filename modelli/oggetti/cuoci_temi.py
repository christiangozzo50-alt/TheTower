"""python3 cuoci_temi.py <cartella> [pezzi…]: scrive c_temi2-3.json (poi strumenti/comprimi-modelli.mjs <cartella> eroi temi2)"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import temi as T, ambienti as A
from lib import *
D=sys.argv[1]; solo=sys.argv[2:] or list(T.TEMI); p=os.path.join(D,'c_temi2-3.json'); r=json.load(open(p))['r'] if os.path.exists(p) and sys.argv[2:] else {}
for k in solo:
    pulisci(); P,tri=T.TEMI[k](); ob=P.oggetto(tri=tri); j,nv,nt=esporta(ob,False,.10); r['temi.'+k]=j; print(k,ob['tri'],'->',nt,'punti',nv,[round(x,2) for x in ob.dimensions],flush=True)
json.dump({'c':dict(A.PAL,**T.PAL_TEMI),'r':r},open(p,'w')); print(os.path.getsize(p)//1024,'KB')
