"""Le comparse al piedistallo, versione 2: python3 piedistallo.py <cartella npz> [eroe...] -> eroi/anim_p_<eroe>-2.bin
Parte dalle pose di comparse.py e le rende fluide: 60 fotogrammi veri al secondo in ogni tratto, niente fermate a ogni posa chiave, nessuno strappo di spalle e polsi,
e sopra ci mette il respiro e il peso di un attore vero (cosi' le tre pose non sono statue). L'Arciere usa per intero i movimenti di un tiratore."""
import sys,os,math,numpy as np
import vere,comparse,motore as m
from vere import mov,preso,mischia,dolce,posa,spalma,Vera,Ro,Slerp,QUI
from motore import arto,POS,Rx,Ry,quat
RESPIRO={'cavaliere':'ss__sword and shield idle','paladino':'ss__sword and shield idle','berserker':'ax__unarmed idle','samurai':'gs__great sword idle (3)','negromante':'mg__standing idle 02','lanciere':'lb__unarmed idle 01','assassino':'lb__unarmed idle 01','ninja':'lb__unarmed idle 01','monaco':'mg__standing idle 02','mago':'mg__standing idle 02','criomante':'mg__standing idle 02','tempesta':'mg__standing idle 02','druido':'ax__unarmed idle','astromante':'mg__standing idle 02'}
def aggiungi(Q,P,k,ts,forza,peso=None):
    """somma il movimento dell'attore (scarto dalla sua media) a bacino, busto, petto e testa; i piedi restano piantati"""
    M=mov(k);N1=M.n-1;L=[]
    for t in range(N1):
        W=M.W[:,t];L.append([W[0],W[0].T@W[1],W[1].T@W[2],W[2].T@W[3]])
    L=np.array(L);med=[Ro.from_matrix(L[:,b]).mean() for b in range(4)];D=[(med[b].inv()*Ro.from_matrix(L[:,b])).as_rotvec() for b in range(4)]
    g=np.exp(-.5*(np.arange(-12,13)/4.)**2);g/=g.sum();D=[np.stack([np.convolve(np.pad(np.clip(v[:,c],-.22,.22),12,'wrap'),g,'valid') for c in range(3)],1) for v in D]
    d=M.h[-1]-M.h[0];h=M.h[:N1]-np.outer(np.arange(N1)/N1,d);h=h-h.mean(0);Q=np.array(Q);P=np.array(P)
    for i,t in enumerate(ts):
        w=forza*(1 if peso is None else peso[i])
        if w<=0:continue
        x=(t*30)%N1;a=int(x);c=(a+1)%N1;f=x-a;G=lambda v:v[a]*(1-f)+v[c]*f
        W0=Ro.from_quat(Q[i,0]);pie=[]
        for s,b in((-1,10),(1,13)):
            A=W0*Ro.from_quat(Q[i,b]);K=A*Ro.from_quat(Q[i,b+1]);S=P[i]+W0.apply([s*.098,0,0]);C=S+A.apply([0,-.48,0])+K.apply([0,-.43,0]);pie.append((C,(K*Ro.from_quat(Q[i,b+2])).as_matrix(),(A.as_matrix()[:,2]+K.as_matrix()[:,2])/2))
        P[i]=P[i]+G(h)*[.8*w,.8*w,.8*w]
        for b,z in((0,.5),(1,1),(2,1),(3,1)):Q[i,b]=(Ro.from_quat(Q[i,b])*Ro.from_rotvec(G(D[b])*w*z)).as_quat()
        W1=Ro.from_quat(Q[i,0]).as_matrix()
        for (s,b),(C,F,po) in zip(((-1,10),(1,13)),pie):
            S=P[i]+W1@np.array([s*.098,0,0]);u,v,W2,_=arto(W1,S,C,.48,.43,po,1);Q[i,b]=quat(u);Q[i,b+1]=quat(v);Q[i,b+2]=quat(W2.T@F)
    return Q,P
def sfuma(Q,P,ts,tau,duri=()):
    """toglie le fermate a scatti fra una posa chiave e l'altra; attorno agli impatti (duri) resta secco"""
    n=len(Q);Q=Q.copy()
    for i in range(1,n):
        for b in range(16):
            if np.dot(Q[i,b],Q[i-1,b])<0:Q[i,b]*=-1
    Q2=Q.copy();P2=P.copy();ts=np.array(ts);dt=np.gradient(ts)
    for i in range(n):
        k=1
        for d in duri:k=min(k,max(.15,abs(ts[i]-d)/.16))
        k=min(k,.05+min(ts[i]-ts[0],ts[-1]-ts[i])/.12);s=tau*min(1,k);j=np.where(abs(ts-ts[i])<3*s+1e-6)[0];w=np.exp(-.5*((ts[j]-ts[i])/max(s,1e-4))**2)*dt[j];w/=w.sum()
        v=(Q[j]*w[:,None,None]).sum(0);Q2[i]=v/np.linalg.norm(v,axis=1,keepdims=True);P2[i]=(P[j]*w[:,None]).sum(0)
    return Q2,P2
DURI={'assassino':[1.27],'berserker':[.40],'lanciere':[1.29],'samurai':[1.28],'criomante':[1.5],'ninja':[1.15,1.17],'cavaliere':[1.62],'paladino':[2.3],'tempesta':[]}
def film(n,fuori=True):
    C=getattr(comparse,n)();E=C[0];T=E.tempi;durt=sum(T);k=RESPIRO[n];g={'cavaliere':1.1,'paladino':1.1,'berserker':1.5,'samurai':1.2,'druido':1.4}.get(n,1.6);O=[]
    per=max(3,int(max(T)*60));E.n=per*len(T)+1;E.u=np.linspace(0,len(T),E.n);Q,P=E.cuoci();ts=[E.sec(u) for u in E.u]
    # il ninja sparisce e ricompare in un'altra posa: li' il salto e' voluto
    Q,P=sfuma(np.array(Q),np.array(P),ts,.050,DURI.get(n,()));
    if n!='ninja':Q=spalma(Q,14 if n!='assassino' else 24,160)
    Q,P=aggiungi(Q,P,k,[t-durt for t in ts],g,[dolce((t-durt+1.3)/1.1) for t in ts]);O.append(Vera('entra',T,Q,P))
    per=(mov(k).n-1)/30;giri=max(1,round(3.6/per))
    for c in C[1:]:
        Q0,P0=c.cuoci();N=int(per*giri*30);tt=np.arange(N)/N*per*giri;Q,P=aggiungi(np.repeat(Q0[:1],N,0),np.repeat(P0[:1],N,0),k,tt,g);O.append(Vera(c.nome,[per*giri],Q,P,True))
    return O
def arciere():
    G=mov('<lb__standing idle 01');EX=mov('<lb__standing idle 03 examine');TI=mov('<lb__standing aim overdraw');IN=mov('<lb__standing draw arrow');RE=mov('<lb__standing aim recoil');GI=mov('ax__unarmed jump running');AT=mov('<lb__fall a land to standing idle 01')
    Y=lambda a,g,pz=0:gira(a,g)
    def gira(a,g):
        R=Ry(math.radians(g));c=(a['p'][0]+a['p'][1])/2;c=np.array([c[0],0,c[2]]);return {**a,'W':[R@w for w in a['W']],'h':R@(a['h']-c),'p':[R@(p-c) for p in a['p']]}
    # la mira: di tre quarti, il viso e la corda si vedono bene
    MIRA=-38;O=[];T=[1.15,.18,.62,1.05];N=[90,24,48,72];S=[];tu=[];me=[{} for _ in range(6)]
    def tira(t):   # tre frecce in volo: scocca a .29 .53 .75
        col=[(.29,.0),(.53,.29),(.75,.53)]
        for sc,pr in col:
            if t<sc:
                x=(t-pr)/(sc-pr)
                if pr==0:return preso(IN,30),1.
                s=preso(RE,np.interp(x,[0,.25],[0,5])) if x<.25 else preso(IN,np.interp(x,[.25,.8,1],[16,29,30]));return s,(max(0,1-x*12) if x<.25 else float(dolce((x-.3)/.45)))
        return preso(RE,min(21,(t-.75)*45)),max(0,1-(t-.75)*25)
    def terra(t):  # t dall'atterraggio (1.15 = inizio caduta, 1.33 = tocca)
        a=preso(AT,np.interp(t,[1.15,1.33,1.95],[0,3,21]));return gira(a,0)
    dur=[0,1.15,1.33,1.95,3.0]
    for f in range(4):
        for i in range(N[f]+(f==3)):tu.append((f+i/N[f],dur[f]+T[f]*i/N[f]))
    # stesso numero di fotogrammi per fase: il lettore del gioco li vuole a passo costante
    n=70;S=[];ts=[]
    for i in range(4*n+1):
        u=i/n;f=min(3,int(u));t=dur[f]+(u-f)*T[f];ts.append(t)
        if t<1.33:
            s,co=tira(t);J=preso(GI,np.interp(t,[0,.55,1.33],[15,20,27]));su=Rx(math.radians(26*float(dolce(1-(t-.80)/.3))))   # il busto si piega verso il bersaglio a terra
            W=[su@w for w in s['W'][:10]];W[0]=J['W'][0];s=dict(W=W+list(J['W'][10:]),h=np.array([0,.95,0]),p=[p+np.array([0,.0,0]) for p in J['p']]);k=dolce((t-1.10)/.23)
            if k>0:s=mischia(s,terra(t),k,me[0]);co*=1-k
            s['corda']=co;s['_p']=t<1.2
        else:
            a=terra(t);co=0
            b=gira(preso(IN,np.interp(t,[1.62,2.30],[2,30])),MIRA);kb=dolce((t-1.62)/.42);co=float(dolce((t-2.02)/.30))
            if kb>0:a=mischia(a,b,kb,me[1])
            c=gira(preso(TI,np.interp(t,[2.20,3.0],[2,26])),MIRA);kc=dolce((t-2.18)/.25)
            if kc>0:a=mischia(a,c,kc,me[2])
            s=a;s['corda']=co*(1 if t>1.7 else 0)*max(0,1-(t-2.54)*9 if t>2.54 else 1);s['_p']=False
        S.append(s)
    st={};Q=[];P=[]
    for s in S:q,p=posa(s,st=st,terra=not s['_p'],piedi=not s['_p']);Q.append(q);P.append(p)
    # abbassa l'arco: si chiude nella prima posa (arco al fianco, mano sul fianco)
    V=comparse.arciere();RE1='lb__unarmed idle 01';k=(mov(RE1).n-1)/30
    def ferma(c):
        q,p=c.cuoci();N=mov(RE1).n-1;return aggiungi(np.repeat(q[:1],N,0),np.repeat(p[:1],N,0),RE1,np.arange(N)/30,1.6)
    F1=ferma(V[1]);F2=ferma(V[2])
    for i,t in enumerate(ts):
        kd=dolce((t-2.52)/.48)
        if kd>0:
            P[i]=P[i]*(1-kd)+F1[1][0]*kd
            for b in range(16):Q[i][b]=Slerp([0,1],Ro.from_quat([Q[i][b],F1[0][0][b]]))(kd).as_quat()
    Q,P=sfuma(np.array(Q),np.array(P),ts,.022,[1.33,.29,.53,.75]);O.append(Vera('entra',T,spalma(Q,26,120),P))
    def ciclo(nm,M,g,a,b,corda=0,fr=.5):   # una parte del movimento, con la coda sfumata sull'inizio
        n=b-a;x=int(fr*30);S=[]
        for i in range(n):
            s=gira(preso(M,a+i),g)
            if i>=n-x:s=mischia(s,gira(preso(M,a-(n-i)) if a>=x else preso(M,a),g),dolce((i-(n-x))/x))
            s['corda']=corda;S.append(s)
        st={};[posa(s,st=st) for s in S];Q=[];P=[]
        for s in S:q,p=posa(s,st=st);Q.append(q);P.append(p)
        O.append(Vera(nm,[n/30],spalma(Q,26,60),P,True))
    # a riposo con l'arco al fianco, poi lo controlla, poi mira
    O.append(Vera('posa1',[k],*F1,True));O.append(Vera('posa2',[k],*F2,True));ciclo('posa3',TI,-58,26,96,1)
    return O
if __name__=='__main__':
    vere.DIR=sys.argv[1]
    for n in sys.argv[2:] or comparse.NOMI:
        m.FILTRO[0]=None;C=arciere() if n=='arciere' else film(n)
        if os.environ.get('FIGURE'):import contatti;C=contatti.pulisci(n,C,os.environ['FIGURE'],Vera,lambda Q:spalma(Q,45 if n in('assassino','samurai','criomante') else 26,80))
        print(n,m.scrivi(C,os.path.join(QUI,'..','..','eroi','anim_p_%s-2.bin'%n)),'byte',flush=True)
