"""python3 controlla.py <nome>: quanto girano avambracci e arma in un sessantesimo di secondo (cerca gli scatti)"""
import sys,importlib,numpy as np,motore as m
for n in sys.argv[1:]:
    for c in importlib.import_module(n).CLIPS:
        Q,P=c.cuoci();M=[m.mondo(q,p) for q,p in zip(Q,P)];o=[]
        for i in range(1,len(M)):
            dt=max(1/60,c.sec(c.u[i])-c.sec(c.u[i-1])) if not c.ciclo else max(1/60,c.dur/c.n);r=1/60/(c.sec(c.u[i])-c.sec(c.u[i-1]) if not c.ciclo else c.dur/c.n)
            for b in (5,6,8,3):
                R=M[i-1][b][:3,:3].T@M[i][b][:3,:3];a=np.degrees(np.arccos(np.clip((np.trace(R)-1)/2,-1,1)))*min(r,1e9);tw=''
                o.append((a,m.OSSA[b],round(c.u[i],2)))
        o.sort(reverse=True);w={}
        for a,b,u in o:w.setdefault(b,(round(a),u))
        print(n,c.nome,w)
