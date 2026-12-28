"""python3 cuoci_ambienti.py <cartella> <file> [pezzi…]: scrive c_<file>-3.json (poi strumenti/comprimi-modelli.mjs)"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ambienti as A
from lib import *
D,f=sys.argv[1:3]; T=getattr(A,f.upper()); solo=sys.argv[3:] or list(T); p=os.path.join(D,'c_'+f+'-3.json'); r=json.load(open(p))['r'] if os.path.exists(p) and sys.argv[3:] else {}
for k in solo:
    pulisci(); P,tri=T[k](); mx=max(abs(q[0]).max() for q in P.p); sc=1 if mx<2.70 else round(mx/2.68+.005,2)   # il formato arriva a 2,73: i pezzi grandi si scrivono in scala
    if sc!=1: P.p=[(q[0]/sc,)+tuple(q[1:]) for q in P.p]
    ob=P.oggetto(tri=tri); d=[round(x,2) for x in ob.dimensions]; j,nv,nt=esporta(ob,False,.16/sc,{'s':sc} if sc!=1 else None); r[f+'.'+k]=j; print(k,ob['tri'],'->',nt,'punti',nv,d,flush=True)
if f=='feste' and not sys.argv[3:]:   # la skin della festa viaggia nello stesso file, coi nomi dei temi
    import temi
    for k,fn in temi.VEGLIONE.items(): pulisci(); P,tri=fn(); ob=P.oggetto(tri=tri); j,nv,nt=esporta(ob,False,.10); r['temi.'+k]=j; print('temi.'+k,nt,flush=True)
json.dump({'c':dict(A.PAL,**getattr(A,'PAL_'+f.upper(),{})),'r':r},open(p,'w')); print(os.path.getsize(p)//1024,'KB')
