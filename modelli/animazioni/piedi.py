"""python3 piedi.py <nome>: i piedi stanno dove devono? Controlla, per ogni movimento a terra:
 sotto = quanto entrano nel pavimento, vola = nessun piede a terra, incrocio = un piede passa oltre l'altro di lato,
 equilibrio = quanto il bacino esce dall'area dei piedi, scivola = nei cicli, quanto il piede a terra si scosta dalla velocita' giusta, gin = ginocchio che piega di lato"""
import sys,importlib,numpy as np,motore as m
ARIA=('aria','balzo','capriola','scattoaria','na','sa','ua','da')
def prova(n,solo_gravi=True):
    for c in importlib.import_module(n).CLIPS:
        if c.nome in ARIA:continue
        Q,P=c.cuoci();r=dict(sotto=0,vola=0,incrocio=0,equilibrio=0,scivola=0,gin=0,punta=0);w={};B=[]
        for i,(q,p) in enumerate(zip(Q,P)):
            M=m.mondo(q,p);f=[]
            for a,k,s in((10,12,-1),(13,15,1)):
                F=M[k];pun=(F@[0,-.045,.17,1])[:3];tal=(F@[0,-.045,-.07,1])[:3];gi=M[a+1][:3,3];an=M[a][:3,3];cav=F[:3,3];lato=gi-(an+cav)/2
                f.append((min(pun[1],tal[1]),pun,tal,cav));fw=F[:3,2];g=np.degrees(np.arctan2(fw[0]*s,fw[2]))
                for k2,v in(('sotto',-min(pun[1],tal[1])),('punta',abs(g)-68 if F[1,1]>.55 else 0),('gin',abs(lato[0])-.22 if np.linalg.norm(lato)>.05 else 0)):
                    if v>r[k2]:r[k2]=v;w[k2]=round(float(c.u[i]),2)
            B.append(f);giu=[x for x in f if x[0]<.035]
            if not giu and c.nome not in('corsa','carica') :r['vola']+=1;w['vola']=round(float(c.u[i]),2)
            v=f[0][3][0]-f[1][3][0]+.02
            if v>r['incrocio']:r['incrocio']=v;w['incrocio']=round(float(c.u[i]),2)
            if giu and not c.ciclo:
                z=[t[2] for x in giu for t in(x[1],x[2])];o=max(min(z)-p[2],p[2]-max(z))
                if o>r['equilibrio']:r['equilibrio']=o;w['equilibrio']=round(float(c.u[i]),2)
        if c.ciclo and c.nome in('corsa','camminata','passo','carica'):
            for s in(0,1):
                v=[];N=len(B)
                for i in range(N):
                    a,b=B[i][s],B[(i+1)%N][s]
                    if a[0]<.02 and b[0]<.02:v.append(b[1 if b[1][1]<b[2][1] else 2][2]-a[1 if b[1][1]<b[2][1] else 2][2])
                if v:r['scivola']=max(r['scivola'],float(np.max(np.abs(np.array(v)-np.median(v)))))
        so=dict(sotto=.03,vola=2,incrocio=0,equilibrio=.10,scivola=.02,gin=.0,punta=0);o={k:(round(float(v),2),w.get(k)) for k,v in r.items() if v>so[k]}
        if o:print(n,c.nome,o)
if __name__=='__main__':
    for n in sys.argv[1:]:prova(n)
