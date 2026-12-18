import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from armi import *
solo=sys.argv[1:] or list(N4); pulisci(); D='/home/claude/t/www/eroi/'; OUT={}
for k in solo:
    R={}; mini=k in('pugnali','pugni','bastone','nucleo'); lim=3200 if mini else 5200
    for t in range(4): R['%s4_%d'%(k,t)]=N4[k](t)
    for v in (5,6): R['%s%d_3'%(k,v)]=(NZ if v==5 else NE)[k]()
    for n,P in R.items():
        ob=P.oggetto(tri=lim+(1800 if n[-3] in '56' and n.endswith('_3') else 0)); j,nv,nt=esporta(ob,False,.14); OUT[n]=j; print(n,ob['tri'],'->',nt,'punti',nv,ob.dimensions[:] and [round(x,2) for x in ob.dimensions])
    pulisci()
g={}
for n,j in OUT.items(): t=n.rstrip('0123456789').rstrip('_').rstrip('0123456789'); g.setdefault('bastone' if t=='nucleo' else t,{})[n]=j
for t,r in g.items():
    p=D+'arminuove_'+t+'-3.json'; old=json.load(open(p))['r'] if os.path.exists(p) else {}; old.update(r); json.dump({'r':old},open(p,'w')); print(t,os.path.getsize(p)//1024,'KB')
