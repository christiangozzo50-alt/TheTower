"""Movimenti comuni agli eroi: chi li usa da' la sua guardia (GU), il riposo (CA), come porta l'arma in corsa (CO) e il suo carattere (stile)."""
import motore
from motore import Clip,ciclo
RIT={'cx':.012,'cy':.012,'hx':.02}
PG=dict(Rx=-.13,Ry=0,Rz=-.27,Rp=6,Rt=46,Rk=4,Lx=.09,Ly=0,Lz=.27,Lp=0,Lt=4,Lk=6)                 # piedi in guardia
PC=dict(Rx=-.12,Ry=0,Rz=-.05,Rp=0,Rt=26,Rk=0,Lx=.13,Ly=0,Lz=.12,Lp=0,Lt=14,Lk=6)                 # piedi a riposo
CG=dict(px=0,py=-.115,pz=-.02,bx=4,by=-26,bz=0,tx=7,ty=-8,tz=0,cx=5,cy=-6,cz=0,hx=2,hy=-6,hz=0,wr=0)
CC=dict(px=-.030,py=-.022,pz=0,bx=0,by=-16,bz=-3.5,tx=-1,ty=5,tz=3.5,cx=-2,cy=5,cz=1,hx=0,hy=-4,hz=0,wr=0)
PA=dict(Rx=-.11,Ry=.20,Rz=-.20,Rp=50,Rt=16,Rk=2,Lx=.11,Ly=.42,Lz=.20,Lp=20,Lt=4,Lk=4)            # piedi in aria
def guardia(**k):return {**CG,**PG,**k}
def riposo(**k):return {**CC,**PC,**k}
def stile(lean=0,giu=0,giro=1,testa=0,apre=0):
    def f(nome,p):
        for c in('by','ty','cy'):
            if c in p:p[c]*=giro
        if 'tx' in p:p['tx']+=lean*.6
        if 'cx' in p:p['cx']+=lean*.4
        if 'hx' in p:p['hx']+=testa
        if 'py' in p and nome not in('riposo','aria','balzo','capriola'):p['py']-=giu
        return p
    return f
def base(GU,CA,CO,aria,osc=.07,oscB=.16,resp=1,ritmo=2.2,lean=0,lama=1.5,mano=True,scatto=None,spinta=None):
    """CO: braccia e arma in corsa. aria: braccia e arma in volo. osc/oscB quanto le mani vanno avanti e indietro col passo"""
    C=[];g=lambda k:GU[k];du=GU.get('du',0)
    C.append(Clip('guardia',[(0,GU),(.25,dict(py=g('py')-.013*resp,tx=g('tx')+1.5,cx=g('cx')+1.6*resp,ry=g('ry')-.012,ly=g('ly')-.010,by=g('by')-1,wa=g('wa')-2)),(.5,dict(py=g('py')-.020*resp,px=-.016,bz=1.2,tz=-1.5,wa=g('wa')-4,rz=g('rz')+.012,lz=g('lz')+.010,hy=g('hy')+3)),(.75,dict(py=g('py')-.006,tx=g('tx')-.6,cx=g('cx')-1.4*resp,ry=g('ry')+.008,ly=g('ly')+.006,wa=g('wa')-1))],[ritmo],44,ciclo=True,lama=lama))
    c=lambda k:CA[k]
    C.append(Clip('riposo',[(0,CA),(.3,dict(cx=c('cx')-3,tx=c('tx')-1,ry=c('ry')+.014,ly=c('ly')+.014,py=c('py')+.004,hx=c('hx')-2.5)),(.55,dict(px=c('px')+.01,hy=c('hy')+9,hx=c('hx'))),(.72,dict(cx=c('cx')+1,tx=c('tx')+1,ry=c('ry')-.006,ly=c('ly')-.008,py=c('py')-.006)),(.86,dict(hy=c('hy')+11))],[3.8],50,ciclo=True,lama=lama))
    B=dict(GU,px=0,py=-.085,pz=.02,bx=13+lean*.5,bz=0,tx=9+lean*.5,tz=0,cx=5,cz=0,hx=2,hy=0,hz=0,Rx=-.075,Lx=.075,Rt=5,Lt=5,Rk=2,Lk=2);B.update(CO);o=lambda k:B[k];fr=1-B.get('du',0)
    def loco(nome,b,h,d,z0,z1,al,dur,k,**x):
        q=lambda s:dict(rz=o('rz')+s*osc*k,ry=o('ry')-abs(s)*.01,lz=o('lz')-s*oscB*k*fr,ly=o('ly')+(.05*k if s<0 else -.04*k)*fr)
        return ciclo(nome,b,[(0,dict(py=h,by=-15*k,bz=-3,ty=16*k,tz=3,cy=13*k,hx=1,px=0,wa=o('wa'),**q(1))),(.12,dict(py=h-.05*k,hx=4,px=-.02,bz=3,tz=-4,wa=o('wa')-4)),(.25,dict(py=h+.005,by=0,ty=0,cy=0,**q(0))),(.40,dict(py=h+.055*k,hx=-1,px=-.01,wa=o('wa')+3)),
          (.5,dict(py=h,by=15*k,bz=3,ty=-16*k,tz=-3,cy=-13*k,hx=1,px=0,wa=o('wa'),**q(-1))),(.62,dict(py=h-.05*k,hx=4,px=.02,bz=-3,tz=4,wa=o('wa')-4)),(.75,dict(py=h+.005,by=0,ty=0,cy=0,**q(0))),(.90,dict(py=h+.055*k,hx=-1,px=.01,wa=o('wa')+3))],d,z0,z1,al,dur,36,lama=lama,**x)
    C.append(loco('corsa',B,-.085,.382,.38,-.66,1.0,.324,1));C.append(loco('camminata',dict(B,bx=4+lean*.3,tx=4+lean*.3,cx=2,hx=1),-.055,.60,.36,-.36,.42,.72,.5,stacco=44,cont=-18))
    AR={**GU,**PA,'py':0,'pz':0,'bx':8,'by':-18,'tx':6,'cx':2,'hx':0,**aria};a=lambda k:AR[k];su=1-AR.get('du',0)
    def volo(nome,piedi,bx0):
        w=[a('wa')+x for x in(-14,-8,0,8,22,36)];L=[]
        for i,(t,ry,ly,lx,lean_) in enumerate(((0,-.10,.10,0,-6),(.7,-.08,.06,.02,2),(1.4,0,0,.03,6),(2,.10,.10,.10,3),(3,.24,.22,.20,-4),(4,.34,.34,.28,-12))):
            L.append((t,dict(ry=a('ry')+ry*(1 if i<3 else .7),ly=a('ly')+ly*su,lx=a('lx')+lx*su,wa=w[i],bx=bx0+lean_,tx=6+lean_*.6,cx=2+lean_*.5,hx=(-10,-6,0,5,12,20)[i],py=.05 if i==0 else 0,**piedi[i])))
        L[0]=(0,{**AR,**L[0][1]});return Clip(nome,L,[1,1,1,1],33,terra=False,lama=lama)
    C.append(volo('aria',[dict(Ry=0,Rz=-.22,Rp=66,Ly=.10,Lz=-.02,Lp=60),dict(Ry=.16,Rz=-.32,Rp=72,Ly=.40,Lz=.22,Lp=26),dict(Ry=.34,Rz=-.28,Rp=66,Ly=.52,Lz=.24,Lp=16),dict(Ry=.32,Rz=-.18,Rp=52,Ly=.42,Lz=.18,Lp=14),dict(Ry=.12,Rz=-.20,Rp=28,Ly=.16,Lz=.20,Lp=-6),dict(Ry=.10,Rz=-.26,Rp=40,Ly=.20,Lz=.24,Lp=-4)],6))
    C.append(volo('balzo',[dict(Ry=.02,Rz=-.44,Rp=74,Ly=.42,Lz=.30,Lp=6),dict(Ry=.18,Rz=-.56,Rp=86,Ly=.46,Lz=.42,Lp=-4),dict(Ry=.24,Rz=-.54,Rp=84,Ly=.40,Lz=.45,Lp=-8),dict(Ry=.28,Rz=-.50,Rp=82,Ly=.34,Lz=.46,Lp=-10),dict(Ry=.24,Rz=-.40,Rp=66,Ly=.14,Lz=.40,Lp=-14),dict(Ry=.18,Rz=-.32,Rp=48,Ly=.18,Lz=.32,Lp=-8)],14))
    C.append(Clip('capriola',[(0,dict(AR,bx=24,tx=24,cx=20,hx=40,by=0,ty=0,cy=0,Ry=.58,Rz=.10,Rp=30,Ly=.62,Lz=.14,Lp=30)),(1,dict(Ry=.56))],[.4],3,terra=False,lama=lama))
    C.append(Clip('atterra',[(0,dict(GU,py=-.16,bx=8,tx=8,hx=8,ry=g('ry')+.16)),(.28,dict(py=-.44,pz=-.02,bx=22,by=-30,tx=22,cx=14,hx=4,ry=g('ry')-.02,ly=g('ly')-.10,Rp=58,Rz=-.30,Rk=8,Lz=.26,Lk=10)),(.5,dict(py=-.41,bx=20,tx=20)),(1,GU)],[.34],16,lama=lama))
    s=dict(rx=g('rx'),ry=g('ry')+.04,rz=g('rz')-.10);s.update(scatto or {})
    C.append(Clip('scatto',[(0,dict(GU,py=-.20,bx=14,by=-30,tx=14,cx=8)),(.35,dict(py=-.30,pz=.10,bx=34,by=-34,bz=2,tx=20,ty=-8,cx=12,cy=-6,hx=-8,hy=-4,Rz=-.52,Rp=72,Rt=30,Lz=.40,Lp=-6,**s)),(1,dict(py=-.31,pz=.12,bx=36,Rz=-.58,Rp=78,Lz=.44,Lp=-10)),(1.35,dict(py=-.26,pz=-.04,bx=4,tx=6,cx=4,hx=4,Rz=-.34,Rp=34,Lz=.44,Lp=-18)),(2,GU)],[.17,.24],26,lama=lama))
    C.append(Clip('scattoaria',[(0,dict(AR,bx=24)),(.4,dict(bx=62,by=-26,bz=0,tx=14,cx=6,hx=-4,Ry=.38,Rz=-.66,Rp=100,Ly=.56,Lz=-.34,Lp=90,**s)),(1,dict(bx=66,Rz=-.70,Ry=.42)),(2,AR)],[.17,.24],20,terra=False,lama=lama))
    C.append(Clip('colpito',[(0,GU),(.22,dict(py=-.12,pz=-.12,bx=-14,by=-44,bz=5,tx=-16,ty=-16,cx=-14,cy=-10,hx=-20,hy=-18,hz=6,ry=g('ry')+.16,rx=g('rx')-.10*fr,wa=g('wa')+34,lx=g('lx')+.24*(1-du),ly=g('ly')+.08*(1-du),Rz=-.46,Rp=0,Lz=.18,Lp=-24)),(.5,dict(py=-.20,pz=-.10,bx=2,tx=4,cx=6,hx=8,hy=-6,ry=g('ry'),wa=g('wa')+10,lx=g('lx')+.10*(1-du),ly=g('ly')-.06*(1-du),Rz=-.44,Lp=0)),(1,GU)],[.34],18,lama=lama))
    C.append(Clip('colpitodietro',[(0,GU),(.22,dict(py=-.16,pz=.14,bx=22,by=0,bz=-4,tx=10,cx=-12,hx=-26,ry=g('ry')+.14,wa=g('wa')-20,lx=g('lx')+.22*(1-du),lz=g('lz')-.30*(1-du),Rz=.10,Ry=.06,Rp=10,Lz=.24)),(.5,dict(py=-.24,pz=.10,bx=20,tx=16,cx=8,hx=6,ry=g('ry')-.03,wa=g('wa')-8,Rz=.24,Ry=0,Rp=0)),(1,GU)],[.34],18,lama=lama))
    cr=dict(rx=o('rx'),ry=o('ry'),rz=o('rz'),wa=o('wa'),wb=o('wb'),du=B.get('du',0),dg=B.get('dg',0))
    C.append(Clip('frenata',[(0,dict(GU,py=-.12,pz=.06,bx=14,tx=12,Rz=-.34,Rp=40,Lz=.30,**cr)),(.35,dict(py=-.24,pz=-.16,bx=-8,by=-38,bz=3,tx=-2,cx=2,hx=8,Rz=-.32,Rp=10,Lz=.36,Lp=-26,lx=g('lx')+.10*(1-du),**{**cr,'ry':o('ry')+.04})),(.62,dict(py=-.17,pz=-.05,bx=6,tx=8,cx=7,Lp=0,Lz=.30)),(1,GU)],[.40],18,lama=lama))
    C.append(Clip('sbanda',[(0,dict(GU,py=-.27,pz=-.20,bx=-20,by=-44,bz=4,tx=-4,cx=2,hx=10,hy=-20,Rz=-.30,Rp=8,Lz=.42,Lp=-24,**cr)),(1,dict(py=-.29))],[.2],3,lama=lama))
    return C
# ------------------------------------------------------------------ gambe e tronco dei colpi (le braccia le mette ogni arma)
# P: carica dietro · V: a meta' colpo · F: colpo finito · T: si torna
CARICA=dict(px=-.01,py=-.14,pz=-.11,bx=0,by=-50,bz=3,tx=0,ty=-18,cx=-2,cy=-13,hx=2,hy=-8,Rz=-.28,Rp=16,Rt=50,Lz=.24,Lp=-12)
PASSO=dict(py=-.15,pz=.09,bx=9,by=4,bz=-2,tx=10,ty=6,cx=7,cy=6,hx=2,hy=0,Rz=.26,Ry=.07,Rp=6,Rt=18)
FINITO=dict(py=-.22,pz=.15,bx=17,by=34,bz=-5,tx=18,ty=18,cx=12,cy=12,hx=-2,hy=3,Rx=-.10,Rz=.46,Ry=0,Rp=0,Rt=8,Lx=.10,Lz=-.06,Lp=42)
TORNA=dict(py=-.16,pz=.07,bx=9,by=14,bz=0,tx=11,ty=6,cx=7,cy=3,hx=2,Rx=-.12,Rz=.26,Ry=0,Rp=0,Rt=16,Lz=.06,Lp=26)
RIENTRO=dict(by=-14,ty=-3,Rz=-.05,Ry=.06,Rp=18,Lz=.17,Lp=4)
BASSO=dict(py=-.20,pz=.11,bx=13,by=32,tx=15,ty=18,cx=10,cy=12,Rx=-.10,Rz=.38,Rp=0,Rt=10,Lx=.10,Lz=-.02,Lp=36)   # secondo colpo: si parte gia' avanti
BCAR=dict(py=-.23,pz=.09,bx=13,by=42,bz=-5,tx=17,ty=22,cx=12,cy=15,hx=0,hy=4,Rz=.36,Lz=0,Lp=36)
BPAS=dict(py=-.15,pz=.13,bx=4,by=4,bz=2,tx=4,ty=0,cx=1,cy=-2,hx=-1,hy=0,Lz=.28,Ly=.07,Lp=4)
BFIN=dict(py=-.10,pz=.11,bx=-3,by=-34,bz=4,tx=-4,ty=-18,cx=-8,cy=-13,hx=-4,hy=-6,Rx=-.12,Rz=-.06,Rp=28,Rt=34,Lz=.40,Ly=0,Lp=0)
BTOR=dict(py=-.11,pz=.03,bx=0,by=-32,bz=2,tx=2,ty=-12,cx=-1,cy=-8,hx=0,Rz=-.22,Rp=14,Lz=.32)
AFF=dict(py=-.285,pz=.26,bx=20,by=30,bz=-3,tx=16,ty=16,cx=10,cy=12,hx=-3,hy=2,Rx=-.09,Rz=.64,Ry=0,Rp=0,Rt=6,Lz=-.12,Lx=.10,Lp=48)     # affondo
ACQ=dict(px=-.02,py=-.37,pz=-.08,bx=12,by=-56,bz=4,tx=14,ty=-20,cx=8,cy=-13,hx=0,hy=-6,Rx=-.16,Rz=-.32,Rp=34,Rt=60,Rk=10,Lz=.26,Lk=12)
SALE=dict(py=.03,pz=.08,bx=-10,by=20,bz=-4,tx=-11,ty=8,cx=-13,cy=6,hx=-28,hy=0,Rx=-.10,Rz=.24,Ry=0,Rp=42,Rt=10,Lz=.10,Lp=56)
def m(*d,**k):
    o={}
    for x in d:o.update(x)
    o.update(k);return o
def colpo(nome,GU,t,ini,car,pas,fin,tor,gambe=0,tieni=.0,extra=(),lama=1.5,coda=.24):
    """un colpo a terra: ini car pas fin tor = braccia; gambe 0 passo avanti, 1 colpo di ritorno, 2 affondo, 3 radente, 4 montante, 5 sul posto"""
    G=[(CARICA,PASSO,FINITO,TORNA,RIENTRO),(BCAR,BPAS,BFIN,BTOR,{}),(m(CARICA,py=-.22,pz=-.16,by=-56,Rp=20),m(PASSO,py=-.21,Rz=.40,Rp=-10,Ry=.08),AFF,m(TORNA,Rz=.42,Rp=-8,Lz=0),RIENTRO),
       (ACQ,m(py=-.41,pz=.02,bx=15,by=-6,tx=16,ty=0,cx=8,cy=0),m(py=-.40,pz=.06,by=44,ty=24,cy=16,bz=-3,hy=4,Rz=-.26,Rp=44),m(py=-.24,pz=0,bx=8,by=14,bz=0,tx=10,ty=4,cx=6,cy=2,Rp=20,Rk=4,Lk=6,Rx=-.13,Rz=-.27),{}),
       (m(ACQ,py=-.34,bx=14,by=-50),m(PASSO,py=-.17,bx=4,tx=2,cx=-2,hx=-12,Rz=.10,Ry=.10,Rp=20),SALE,m(py=-.12,pz=.03,bx=3,by=0,bz=0,tx=2,ty=-2,cx=0,cy=-2,hx=-6,Rz=.10,Rp=6,Lz=.18,Lp=10),m(by=-18,Rz=-.12,Ry=.04,Rp=12,Lz=.24)),
       (m(py=-.13,pz=-.05,bx=0,by=-38,tx=0,ty=-12,cx=-3,cy=-9,hx=1,hy=-6,Rz=-.27,Lz=.26,Rp=2),m(py=-.13,pz=.04,by=-4,ty=2,cy=2,bx=5,tx=6,cx=4),m(py=-.17,pz=.09,bx=9,by=16,tx=10,ty=8,cx=7,cy=7,hx=0,hy=0,Rz=-.27,Rp=30,Lz=.30),m(py=-.14,pz=.03,by=0,ty=0,cy=0,bx=6,tx=8,cx=5,Rp=14),{})][gambe]
    K=[(0,m(GU,BASSO if gambe==1 else {},ini)),(.80,m(G[0],car)),(1.0,m({'by':G[0]['by']+4},{} if tieni else {}))]
    K+= [(1.35,m(G[1],pas)),(1.68,m(G[2],fin))]+[(2.0,m(dict(by=G[2]['by']+4 if G[2]['by']>0 else G[2]['by']-4)))]+list(extra)
    K+= [(2.42,{**{k:v for k,v in fin.items()}} if fin else {}),(3.0,m(G[3],tor))]+([(3.45,G[4])] if G[4] else [])+[(4,GU)]
    return Clip(nome,K,t+[coda],42,base=GU,ritardo=RIT,lama=lama)
AN0=dict(bx=4,by=-32,tx=4,ty=-20,cx=0,cy=-14,hx=0,hy=-12,Ry=.34,Rz=-.10,Ly=.46,Lz=.16);AN1=dict(by=0,ty=0,cy=0,bz=-6);AN2=dict(by=22,ty=12,cy=8,hy=6,bz=-8,Ry=.38,Rz=-.16,Ly=.42,Lz=.10);AN3=dict(by=4,ty=0,cy=0,bz=0,hy=0)
AS0=dict(bx=-6,by=-46,tx=-6,ty=-18,cx=-10,cy=-14,hx=4,hy=-8,Ry=.40,Rz=-.34,Rp=70,Ly=.44,Lz=.30);AS1=dict(bx=22,by=8,tx=12,ty=6,cx=8,cy=6,hx=-4,hy=0);AS2=dict(bx=33,by=36,bz=-6,tx=18,ty=16,cx=12,cy=12,hx=-6,hy=4,Ry=.30,Rz=.24,Rp=30,Ly=.34,Lz=-.42,Lp=80);AS3=dict(bx=16,by=8,bz=0,tx=10,ty=2,cx=6,cy=2,hx=0,Ry=.24,Rz=0,Ly=.36,Lz=-.10,Lp=50)
AU0=dict(bx=16,by=-36,tx=14,ty=-14,cx=10,cy=-10,hx=-16,Ry=.40,Rz=-.02,Ly=.50,Lz=.18);AU1=dict(bx=-4,by=0,tx=-4,ty=2,cx=-6,cy=2,hx=-28,Ry=.22,Rz=-.14,Ly=.34,Lz=-.02);AU2=dict(bx=-22,by=16,tx=-16,ty=6,cx=-18,cy=4,hx=-42,Ry=.12,Rz=-.32,Rp=70,Ly=.22,Lz=-.22,Lp=70);AU3=dict(bx=-4,by=-6,tx=-2,ty=0,cx=-4,cy=0,hx=-8,Ry=.18,Rz=-.22,Rp=54,Ly=.36,Lz=.10,Lp=30)
AD0=dict(bx=-10,by=-14,tx=-8,ty=-4,cx=-14,cy=-2,hx=20,hy=0,Ry=.52,Rz=0,Rp=60,Ly=.60,Lz=.14,Lp=50);AD1=dict(bx=16,by=-8,tx=16,ty=-2,cx=12,cy=0,hx=26,Ry=.50,Rz=-.12,Rp=70,Ly=.62,Lz=.10,Lp=60);AD2=dict(bx=22,tx=18,cx=14,hx=22,Ry=.54,Rz=-.20,Ly=.62,Lz=.06)
def volo(nome,GU,aria,t,car,pas,fin,tor,lama=1.5):
    """un colpo in aria: na giro, sa di lato, ua sopra, da picchiata"""
    A={**GU,**PA,'py':0,'pz':0,'bx':8,'by':-18,'tx':6,'cx':2,'hx':0,**aria};G=dict(na=(AN0,AN1,AN2,AN3),sa=(AS0,AS1,AS2,AS3),ua=(AU0,AU1,AU2,AU3),da=(AD0,AD1,AD2,None))[nome]
    if nome=='da':K=[(0,A),(.9,m(G[0],car)),(1.5,m(G[1],pas)),(2,m(G[2],fin)),(2.6,{}),(3,m(GU,dict(py=-.36,bx=20,by=-6,tx=20,ty=0,cx=14,hx=6,Rz=-.30,Rp=40),tor)),(4,GU)]
    else:K=[(0,A),(.85,m(G[0],car)),(1.35,m(G[1],pas)),(1.75,m(G[2],fin)),(2.35,{k:v for k,v in fin.items()}),(3,m(G[3],tor)),(4,A)]
    return Clip(nome,K,t+[.24],38,base=A,ritardo=RIT,terra=nome=='da',lama=lama)
T=dict(sl=[.08,.12,.20],dl=[.08,.13,.22],ul=[.09,.13,.24],na=[.05,.20,.18],sa=[.07,.11,.20],ua=[.06,.14,.20],da=[.06,.08,.20])
