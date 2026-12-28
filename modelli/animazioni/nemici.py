"""Nemici e guardiani con corpo umano. Ogni razza ha il suo peso; la fase 'carica' finisce esattamente quando il gioco fa partire il colpo."""
import motore
from motore import Clip,ciclo
from fam import *
from eroi_arti import H,L
def corpo(GU,passo,la,resp=1.,ritmo=2.4,k=1.,d=(.60,.38,-.37),alza=.55,giu=.0,scossa=0.,tw=1.):
    """guardia, passo, stordito, colpito (due versi), sbalzato"""
    C=[];g=lambda c:GU[c];du=GU.get('du',0);f=1-du
    q=[(0,GU),(.25,dict(tx=g('tx')+2*resp,cx=g('cx')+2*resp,ry=g('ry')-.014*resp,ly=g('ly')-.012*resp,hy=g('hy')+7,hz=g('hz')+4*scossa)),(.5,dict(py=g('py')-.022*resp,px=-.014,bz=1.5,tz=-2,wa=g('wa')-5,rz=g('rz')+.012,hy=g('hy')+8)),(.58,dict(hy=g('hy')-4,hz=g('hz')-6*scossa)),(.78,dict(tx=g('tx')-1,cx=g('cx')-2*resp,ry=g('ry')+.01,ly=g('ly')+.008,hy=g('hy')-5))]
    C.append(Clip('guardia',q,[ritmo],46,ciclo=True,lama=la))
    B=dict(GU,px=0,pz=0,bz=0,tz=0,cz=0,Rx=-.10,Lx=.10,Rt=12,Lt=8,Rk=4,Lk=4);B.update(passo);o=lambda c:B[c];h=g('py')*.55-.02-giu
    C.append(ciclo('passo',B,[(0,dict(py=h,by=-14*tw,bz=-3*k,ty=13*tw,tz=5*k,cy=8*tw,rz=o('rz')+.05,ry=o('ry'),wa=o('wa'),lz=o('lz')-.12*f,ly=o('ly')-.03*f,px=.012)),(.13,dict(py=h-.065*k,hx=o('hx')+5,px=-.02,bz=3*k,tz=-4*k,wa=o('wa')-5)),(.34,dict(py=h+.02,hx=o('hx'))),
        (.5,dict(py=h,by=14*tw,bz=3*k,ty=-13*tw,tz=-5*k,cy=-8*tw,rz=o('rz')-.05,ry=o('ry')-.02,wa=o('wa')+2,lz=o('lz')+.12*f,ly=o('ly')+.03*f,px=-.012)),(.63,dict(py=h-.065*k,hx=o('hx')+5,px=.02,bz=-3*k,tz=4*k,wa=o('wa')-4)),(.84,dict(py=h+.02,hx=o('hx')))],d[0],d[1],d[2],alza,.9,38,lama=la,stacco=42,cont=-18))
    s=dict(GU,py=-.24,bx=14,by=-14,bz=5,tx=20,tz=5,cx=17,hx=32,hz=14,px=.02,ry=max(-.60,g('ry')-.16),lx=g('lx')+.06*f,ly=min(g('ly'),-.46) if f else g('ly'),lz=.18 if f else g('lz'))
    C.append(Clip('stordito',[(0,s),(.25,dict(hx=38,hz=0,px=0,py=-.27)),(.5,dict(bz=-5,tz=-6,hx=30,hz=-16,px=-.02,py=-.23)),(.75,dict(hx=37,hz=0,px=0,py=-.27))],[1.4],36,ciclo=True,lama=la))
    C.append(Clip('colpito',[(0,GU),(.18,dict(py=g('py')+.01,pz=-.13,bx=-16,by=g('by')-16,bz=7,tx=-18,ty=-16,cx=-16,cy=-12,hx=-30,hy=-22,hz=14,ry=g('ry')+.16,rx=g('rx')-.10*f,wa=g('wa')+24,lx=g('lx')+.28*f,ly=g('ly')+.12*f,Rz=-.44,Lz=.16,Lp=-28)),(.5,dict(py=g('py')-.07,pz=-.08,bx=6,tx=12,cx=12,hx=14,hz=-6,ry=g('ry')-.02,wa=g('wa')+6,lx=g('lx')+.06*f,ly=g('ly')-.06*f,Lp=0,Rz=-.40)),(1,GU)],[.36],20,lama=la))
    C.append(Clip('colpitodietro',[(0,GU),(.18,dict(py=g('py')-.04,pz=.13,bx=22,by=0,bz=-5,tx=8,cx=-14,hx=-34,hz=-10,ry=g('ry')+.14,wa=g('wa')-16,lx=g('lx')+.24*f,lz=g('lz')-.34*f,Rz=.06,Ry=.06,Rp=16,Lz=.24)),(.55,dict(py=g('py')-.10,pz=.08,bx=16,tx=18,cx=14,hx=14,hz=4,ry=g('ry')-.02,wa=g('wa')-5,Rz=.20,Ry=0,Rp=0)),(1,GU)],[.36],20,lama=la))
    C.append(Clip('aria',[(0,dict(GU,py=0,pz=0,bx=-24,by=-26,bz=6,tx=-18,cx=-14,hx=-30,hy=-10,hz=8,rx=-.40,ry=.16,rz=.08,wa=g('wa')+50,wb=30,du=0,lx=.42,ly=.26,lz=.10,ln=60,Rx=-.16,Ry=.30,Rz=.24,Rp=20,Lx=.18,Ly=.20,Lz=.32,Lp=-10)),(.25,dict(bz=-3,hx=-20,hz=-8,ry=.28,ly=.14,lz=.22,Ry=.22,Rz=.34,Ly=.34,Lz=.16)),(.5,dict(bz=-6,tx=-24,hx=-34,rx=-.36,ry=.20,wa=g('wa')+66,lx=.36,ly=.08,lz=.26,Ry=.34,Rz=.18,Ly=.24,Lz=.34)),(.75,dict(bz=2,hx=-20,ry=.10,ly=.22,Ry=.40,Rz=.10,Ly=.16))],[.7],24,ciclo=True,lama=la))
    return C
def att(nome,GU,t,K,la,n=60):return Clip(nome,[(0,GU)]+K+[(len(t),GU)],t,n,base=GU,ritardo=RIT,lama=la)
# pezzi di corpo per i colpi dei mostri: raccolto, in cima (trattenuto), colpo, fondo, si rialza
RAC=dict(py=-.21,pz=-.03,bx=9,by=-46,bz=3,tx=10,ty=-16,cx=6,cy=-11,hx=2,hy=-6,Rz=-.28,Rp=6,Lz=.26,Lp=0)
CIMA=dict(py=-.10,pz=-.13,bx=-9,by=-56,bz=4,tx=-11,ty=-20,cx=-13,cy=-15,hx=3,hy=-9,Rz=-.30,Rp=2,Rk=12,Lz=.29,Lp=-20)
MEZZO=dict(py=-.17,pz=.10,bx=8,by=2,bz=-2,tx=8,ty=6,cx=6,cy=6,hx=2,hy=0,Rz=.28,Ry=.10,Rp=-6,Rt=14,Rk=2,Lz=.18,Lp=6)
FONDO=dict(py=-.30,pz=.24,bx=24,by=34,bz=-5,tx=22,ty=18,cx=16,cy=14,hx=-6,hy=4,Rx=-.12,Rz=.56,Ry=0,Rp=0,Rt=6,Lz=0,Lp=44)
SU=dict(py=-.20,pz=.11,bx=12,by=8,bz=0,tx=12,ty=4,cx=12,cy=2,hx=10,Rz=.34,Ry=.07,Rp=8,Lz=.10,Lp=14)
def fendente(nome,GU,t,rac,cima,mezzo,fondo,su,la,FO=FONDO):
    return att(nome,GU,t,[(.34,m(RAC,rac)),(.70,m(CIMA,cima)),(.93,m(dict(pz=-.16),dict(wa=cima['wa']+(6 if cima['wa']>180 else -6)))),(1.0,dict(pz=-.12,Rp=22)),(1.18,m(MEZZO,mezzo)),(1.36,m(FO,fondo)),(2.0,dict(hx=-2)),(2.3,m(dict(bx=FO['bx']-1,hx=12),fondo)),(2.64,m(SU,su))],la,66)
def lancio(nome,GU,t,car,fin,la):       # incantesimo: raccoglie, poi il gesto scatta all'istante giusto
    return att(nome,GU,t,[(.30,m(dict(py=-.18,bx=10,by=-30,tx=12,cx=10,hx=12),{})),(.76,m(dict(py=-.08,pz=-.08,bx=-7,by=-44,tx=-9,ty=-14,cx=-12,cy=-10,hx=2,hy=-8,Rz=-.27,Lz=.28,Lp=-12),car)),(.90,dict(by=-46)),(1.0,m(dict(py=-.16,pz=.08,bx=10,by=4,tx=11,ty=6,cx=8,cy=6,hx=-3,hy=0,Lz=.34,Lp=0,Rp=28),fin)),(1.25,dict(py=-.18,by=8)),(1.6,dict(bx=8,tx=9,hx=2))],la,48)
def evoca(GU,t,car,cima,la):
    return att('evoca',GU,t,[(.28,m(dict(py=-.25,bx=17,by=-16,tx=18,cx=16,hx=24),car)),(.60,m(dict(py=.0,pz=-.03,bx=-8,by=-8,tx=-10,ty=0,cx=-17,cy=0,hx=-34,hy=0,Rp=10,Lp=10),cima)),(.74,dict(hz=6)),(.84,dict(hz=-6)),(1.0,dict(hz=0)),(1.3,dict(py=-.20,bx=12,tx=14,cx=12,hx=4,Rp=0,Lp=0))],la,56)
W=lambda *a,**k:H(*a,**k)
B_=lambda rx,ry,rz,testa,wb=6,**k:H(rx,ry,rz,testa-180,wb,**k)       # bastone lungo: la testa e' dalla parte opposta alla punta
def archer():
    la=.78;GU=guardia(**H(-.06,-.26,.42,16,5,re=10),**L(.02,-.24,.26,40),le=30);GU.update(by=2,ty=0,cy=0,tx=13,cx=10,hx=8,hz=5,Rz=.22,Rt=8,Lz=-.24,Lt=42,Rp=0,py=-.12)
    C=corpo(GU,{**H(-.10,-.34,.26,34,8,re=16),**L(.08,-.34,.12,70)},la,ritmo=2.0,scossa=1.6)
    T_={**H(.08,.03,.62,0,0,re=0),**L(.0,.0,.4),'by':22,'ty':14,'cy':10,'bx':2,'tx':4,'cx':2,'hx':0,'hy':0,'Rz':.30,'Lz':-.28,'Lt':60,'py':-.13}
    C.append(att('tiro',GU,[.7,.6],[(.25,{**H(.02,-.04,.56,6,2),**L(-.02,.0,.44,30),'by':14,'co':.01}),(.62,dict(T_,co=.85)),(.92,dict(T_,co=1,pz=-.02)),(1.0,dict(T_,co=1)),(1.07,dict(co=0,**L(.30,.06,-.32,80),by=26,rz=.60,hz=-6)),(1.45,dict(rz=.56,hz=3)),(1.72,dict(by=8,ty=4,cy=2,ry=-.14,rz=.48,wa=12))],la,56));return C
def mage():
    la=.52;GU=guardia(**B_(-.16,-.22,.34,176,8,re=20),**L(.10,-.24,.30,45),le=22);GU.update(py=-.07,tx=10,cx=9,hx=6,Rz=-.18,Lz=.18,Rt=30)
    C=corpo(GU,{**B_(-.18,-.24,.26,170,8,re=20),**L(.08,-.28,.24,50)},la,k=.6,d=(.62,.32,-.32),alza=.35,ritmo=2.8)
    C.append(lancio('lancio',GU,[.65,.5],{**B_(-.22,.10,-.02,232,14,re=30),**L(.14,.20,.42,30)},{**B_(-.02,.0,.52,112,2,re=10),**L(.24,-.20,-.10,60)},la));return C
def shaman():
    la=.5;GU=guardia(**B_(-.12,-.26,.32,168,8,re=24),**L(.16,-.30,.26,50),le=28);GU.update(py=-.14,bx=9,tx=17,cx=15,hx=16,hz=-4,Rz=-.22,Lz=.22)
    C=corpo(GU,{**B_(-.12,-.28,.28,160,8,re=24),**L(.14,-.36,.20,60)},la,k=1.2,d=(.62,.33,-.33),alza=.4,ritmo=2.2,scossa=1)
    C.append(lancio('lancio',GU,[.8,.5],{**B_(-.24,.16,-.06,226,16,re=30),**L(.26,.10,.30,40)},{**B_(.02,-.04,.52,108,2,re=10),**L(.26,-.16,-.12,60)},la))
    C.append(evoca(GU,[.8,.5],{**B_(-.08,-.34,.36,172,6),**L(.10,-.46,.28,40)},{**B_(-.16,.46,.24,186,8),**L(.36,.46,.10,40)},la));return C
def knight():
    la=1.5;GU=guardia(**H(-.13,-.38,.18,126,8,re=16),**L(-.12,-.04,.40,15),le=12);GU.update(hx=5,cx=3,tx=5,py=-.13)
    C=corpo(GU,{**H(-.15,-.36,.14,140,10,re=16),**L(-.12,-.05,.40,15)},la,k=1.1,d=(.58,.40,-.40),alza=.55,tw=.6,ritmo=2.8)
    C.append(fendente('fendente',GU,[.6,.3,.8],H(-.24,-.10,-.10,196,16,re=26),{**H(-.18,.34,-.16,234,16,re=30),**L(-.08,.0,.46,15)},{**H(-.02,.18,.56,128,6),**L(.06,-.24,.22,50)},{**H(.18,-.36,.48,30,-18),**L(.18,-.32,-.04,80)},{**H(.0,-.42,.32,76,0),**L(.0,-.24,.28,30)},la));return C
def brute():
    la=1.38;GU=guardia(**H(.06,-.46,.22,96,-2,re=26,du=0,dg=-.14),**L(.20,-.46,.24,60),le=30);GU.update(py=-.17,bx=9,tx=17,cx=15,hx=10,Rz=-.24,Lz=.26,Rx=-.20,Lx=.18,Rk=14,Lk=14)
    C=corpo(GU,{**H(-.10,-.44,.16,84,4,re=26,du=0),**L(.18,-.46,.16,70),'Rx':-.17,'Lx':.17},la,resp=1.7,k=1.7,alza=.45,tw=1.15,ritmo=2.0)
    # qui l'urto e' alla fine della carica: la mazza sale, si ferma, e cade
    C.append(att('schianto',GU,[.9,.9],[(.22,dict(py=-.26,bx=14,by=-24,tx=20,cx=16,**H(.08,-.46,.20,60,0,du=1))),(.56,dict(py=-.04,pz=-.12,bx=-11,by=-16,tx=-15,ty=-4,cx=-18,cy=-3,hx=-4,**H(.10,.42,.02,244,2,re=20),Lp=-16,Rp=8)),(.80,dict(pz=-.15,wa=252,ry=.44,bx=-13,Lp=-20)),(.90,dict(py=-.12,pz=.04,bx=6,tx=6,cx=4,**H(.13,.24,.52,138,0),Lp=0,Rp=26)),(1.0,dict(py=-.40,pz=.14,bx=30,by=-4,tx=30,cx=22,hx=-8,**H(.16,-.48,.42,20,0),Rp=46,Lz=.32)),(1.08,dict(py=-.36,wa=26)),(1.5,dict(py=-.37,hx=10,cx=25)),(1.75,dict(py=-.24,bx=14,tx=20,cx=17,by=-20,ry=-.46,rz=.26,wa=70,du=.4,Rp=14))],la,64));return C
def shade():
    la=.64;GU=guardia(**H(-.16,-.28,.24,104,14,re=34),**L(.16,-.26,.26,50),le=30);GU.update(py=-.20,bx=14,tx=20,cx=14,hx=22,Rz=-.24,Lz=.24)
    C=corpo(GU,{**H(-.20,-.32,-.20,-50,16,re=28),**L(.20,-.32,-.16,80)},la,k=.5,d=(.52,.44,-.46),alza=.4,giu=.06,ritmo=2.6)
    C.append(att('sparisce',GU,[.45],[(.5,{**H(.16,-.12,.30,140,-20),**L(-.16,-.12,.30,0),'py':-.36,'bx':24,'tx':28,'cx':20,'hx':20})],la,16))
    C.append(att('lame',GU,[.38,.24,.7],[(.40,{**H(-.34,.24,-.10,206,34,re=30),**L(.34,.20,-.06,70),'py':-.10,'pz':-.08,'bx':-8,'by':-14,'tx':-10,'ty':0,'cx':-14,'cy':0,'hx':8}),(.9,dict(pz=-.12,ry=.30)),(1.0,dict(pz=-.06)),(1.22,{**H(-.10,.02,.58,110,8),**L(.12,.0,.56,30),'py':-.24,'pz':.12,'bx':14,'tx':12,'cx':8,'hx':-4,'Rz':.24,'Ry':.10,'Rt':12}),(1.45,{**H(.26,-.30,.44,50,-34),**L(-.28,-.24,.46,-10),'py':-.34,'pz':.22,'bx':30,'by':4,'tx':24,'cx':16,'hx':-14,'Rz':.52,'Ry':0,'Rp':0,'Lz':-.04,'Lp':50}),(2.2,dict(hx=-4)),(2.6,{**H(-.10,-.32,.30,96,8),**L(.12,-.30,.30,40),'py':-.24,'pz':.08,'bx':18,'by':-10,'Rz':.20,'Ry':.06,'Lz':.10,'Lp':14})],la,60));return C
def bovino(la,W0,tR,tC):       # minotauro: ascia a due mani, testate, carica
    G2=dict(du=1,dg=-.34);GU=guardia(**H(.12,-.34,.32,128,-4,re=20,**G2),**L(-.04,-.3,.2),le=16);GU.update(py=-.16,bx=9,tx=16,cx=12,hx=14,Rx=-.18,Lx=.16,Rk=10,Lk=10,Rz=-.26,Lz=.28)
    C=corpo(GU,{**H(.10,-.34,.30,134,-4,re=20,**G2),'Rx':-.14,'Lx':.14},la,resp=1.6,k=1.5,alza=.5,ritmo=2.1)
    C.append(fendente('fendente',GU,W0,H(.0,-.20,.0,190,10,re=30,du=1),H(.02,.36,-.08,248,6,re=26,du=1),H(.12,.26,.50,134,0,du=1),H(.20,-.42,.42,26,-10,du=1),H(.14,-.36,.32,86,-4,du=1),la))
    C.append(att('caricavvio',GU,[tC],[(.25,dict(py=-.26,pz=-.10,bx=26,by=-20,tx=26,ty=-6,cx=16,hx=30,**H(-.06,-.40,-.16,82,6,re=40,du=0),**L(.20,-.36,.10,70),Rz=-.30,Lz=.26)),(.38,dict(Rz=-.12,Ry=.12,Rp=30,hz=6)),(.50,dict(Rz=-.40,Ry=0,Rp=16,hz=-4)),(.64,dict(Rz=-.14,Ry=.12,Rp=30,hz=5)),(.76,dict(Rz=-.42,Ry=0,Rp=18,hz=0)),(.92,dict(py=-.33,pz=-.17,bx=32,hx=34)),(.999,dict(py=-.30,pz=-.06,Rp=36))],la,40))
    C.append(ciclo('carica',dict(GU,bx=34,by=0,bz=0,tx=26,tz=0,cx=12,cz=0,hx=30,hy=0,hz=0,du=0,**H(-.10,-.36,-.22,84,6,re=40),**L(.18,-.30,-.16,80),Rx=-.11,Lx=.11,Rt=6,Lt=6),[(0,dict(py=-.17,by=-10,ty=8,cy=6,bz=-3,tz=4,rz=-.10,lz=-.30)),(.12,dict(py=-.24)),(.36,dict(py=-.11)),(.5,dict(py=-.17,by=10,ty=-8,cy=-6,bz=3,tz=-4,rz=-.34,lz=-.02)),(.62,dict(py=-.24)),(.86,dict(py=-.11))],.42,.40,-.62,1.0,.36,34,lama=la))
    C.append(Clip('urto',[(0,dict(GU,py=-.16,pz=-.10,bx=-20,by=-16,bz=7,tx=-18,cx=-16,hx=-26,hz=12,du=0,**H(-.40,.06,.06,150,30),**L(.42,.04,.14,60),Rz=-.42,Lz=.12,Lp=-24)),(.3,dict(py=-.28,pz=0,bx=14,bz=-5,tx=20,cx=18,hx=30,hz=-12,rx=-.10,ry=-.48,rz=.16,wa=70,wb=8,lx=.20,ly=-.46,lz=.16,Lp=0)),(.6,dict(bz=3,hz=8,hx=24)),(1,GU)],[.9],30,lama=la))
    return C,GU
def minotaur():return bovino(1.68,[.7,.3,.9],.7,.85)[0]
def generici(GU,la,car,fin,ecar,ecima):return [lancio('lancio',GU,[.55,.8],car,fin,la),evoca(GU,[.7,.7],ecar,ecima,la)]
def salto(GU,la,giu,su,fine):    # si schiaccia, vola, pianta l'arma
    return att('salto',GU,[.5,.8,.9],[(.5,dict(py=-.36,bx=18,by=-20,tx=20,cx=14,hx=-6,**giu)),(.999,dict(py=-.40,Rp=20,Lp=10)),(1.12,dict(py=.05,bx=-8,by=-10,tx=-10,ty=0,cx=-14,cy=0,hx=6,Ry=.10,Rp=60,Rz=-.20,Ly=.10,Lp=50,Lz=.0,**su)),(1.5,dict(py=0,bx=0,tx=0,cx=-6,hx=14,Ry=.44,Rz=.0,Rp=40,Ly=.52,Lz=.18,Lp=20)),(1.92,dict(bx=10,tx=10,cx=6,Ry=.20,Ly=.30)),(2.0,dict(py=-.20,Ry=0,Ly=0,Rp=30,Lp=0,Rz=-.28,Lz=.30)),(2.08,dict(py=-.42,bx=28,tx=28,cx=20,hx=-4,Rp=50,Rz=-.30,Lz=.32,**fine)),(2.5,dict(py=-.40,hx=8)),(2.75,dict(py=-.24,bx=14,tx=14,cx=12))],la,72)
def minoKing():
    C,GU=bovino(1.9,[.55,.3,.8],.7,.7);la=1.9
    C+=generici(GU,la,{**H(.0,-.10,.10,150,0,du=0),**L(.20,.36,-.16,60)},{**H(-.10,-.30,.10,110,6,du=0),**L(-.04,.0,.62,20)},H(.12,-.42,.30,60,0),{**H(-.14,.56,.14,190,6,du=0),**L(.40,.40,.08,50)})
    C.append(salto(GU,la,H(.10,-.40,.20,70,0),H(.10,.44,.10,230,2),H(.16,-.42,.42,20,0)));return C
def shadeLord():
    la=2.2;G2=dict(du=1,dg=-.34);GU=guardia(**H(.06,-.16,.32,152,-2,re=22,**G2),**L(-.05,-.35,.2),le=16);GU.update(py=-.08,bx=6,tx=12,cx=12,hx=14,Rz=-.20,Lz=.22)
    C=corpo(GU,{**H(.04,-.14,.30,160,-2,re=22,**G2)},la,resp=1.4,k=.6,d=(.62,.34,-.34),alza=.35,ritmo=3.0)
    C.append(fendente('fendente',GU,[.55,.30,.7],H(-.14,.0,.04,206,24,re=36,du=1),H(-.12,.26,-.10,240,30,re=34,du=1),H(-.06,.06,.50,124,24,du=1),H(.26,-.26,.42,62,-30,du=1),H(.10,-.24,.34,116,-6,du=1),la))
    C+=generici(GU,la,{**H(-.10,.0,.20,166,6,du=0),**L(.20,.34,-.10,60)},{**H(-.16,-.10,.24,160,8,du=0),**L(.0,.02,.62,20)},H(.08,-.30,.30,140,0),{**H(-.14,.50,.16,186,8,du=0),**L(.40,.42,.08,50)})
    C.append(att('puntata',GU,[.55,.6,.7],[(.4,dict(py=-.24,pz=-.12,bx=14,by=-50,tx=14,ty=-16,cx=8,cy=-10,hx=0,**H(-.16,-.10,-.10,206,28,re=40),Rz=-.36,Lz=.24)),(1.0,dict(py=-.28,pz=-.10)),(1.15,dict(py=-.26,pz=.14,bx=30,by=10,tx=18,ty=8,cx=10,cy=8,hx=-10,**H(.10,-.10,.52,96,0),Rz=.40,Rt=6,Lz=-.30,Lp=70,Ly=.10)),(2.0,dict()),(2.4,dict(py=-.20,bx=10,by=-10,tx=12,cx=10,Rz=.10,Lz=.20,Lp=0,Ly=0))],la,48))
    C.append(salto(GU,la,H(.06,-.30,.24,130,0),H(.08,.44,.06,226,2),H(.14,-.34,.44,38,0)));return C
def bknight():
    la=1.5;GU=guardia(**H(-.12,-.38,.22,122,8,re=16),**L(.10,-.34,.26,55),le=22);GU.update(cx=4,hx=4,py=-.12,Lx=.13,Rx=-.15)
    C=corpo(GU,{**H(-.14,-.38,.16,136,10,re=16),**L(.12,-.36,.18,70)},la,resp=1.1,k=1.1,alza=.55,tw=.8,ritmo=2.8)
    C.append(fendente('fendente',GU,[.40,.24,.8],H(-.24,-.10,-.10,196,16,re=26),{**H(-.18,.36,-.16,236,16,re=30),**L(.0,-.02,.48,30)},{**H(-.02,.18,.56,128,6),**L(.10,-.26,.20,50)},{**H(.20,-.36,.48,28,-20),**L(.24,-.24,-.20,80)},{**H(.0,-.42,.32,76,0),**L(.10,-.30,.24,50)},la))
    C.append(att('rovescio',GU,[.24,.8],[(.0001,{**H(.20,-.38,.46,24,-20),**L(.24,-.24,-.20,80),'py':-.28,'pz':.20,'bx':20,'by':32,'tx':20,'ty':18,'cx':14,'cy':14,'Rz':.50,'Rt':6,'Lz':.0,'Lp':42}),(.30,{**H(.0,-.10,.62,92,4),'py':-.20,'by':0,'ty':0,'cy':0,'Lz':.20,'Ly':.08,'Lp':0}),(.62,{**H(-.26,.36,.22,196,26),**L(.20,-.30,.04,70),'py':-.12,'pz':.14,'bx':0,'by':-34,'tx':0,'ty':-18,'cx':-8,'cy':-13,'hx':0,'Lz':.48,'Ly':0,'Rz':.06,'Rp':24}),(1.2,dict(wa=206,rz=.14)),(1.6,dict(**H(-.18,.0,.20,160,12),by=-32,Rz=-.18,Lz=.34))],la,40))
    C+=generici(GU,la,{**H(-.16,-.30,.14,120,10),**L(.22,.34,-.14,60)},{**H(-.18,-.36,.0,100,10),**L(-.04,.02,.62,20)},{**H(-.10,-.44,.28,60,6),**L(.10,-.46,.24,40)},{**H(-.12,.62,.08,186,6),**L(.38,.10,.20,50)})
    C.append(att('puntata',GU,[.6,.6,.7],[(.4,dict(py=-.26,pz=-.16,bx=10,by=-58,tx=10,ty=-20,cx=4,cy=-14,hx=-2,**{**H(-.14,-.14,-.28,94,4,re=50),**L(-.04,-.06,.48,20)},Rz=-.38,Rp=10,Lz=.22,Lp=-10)),(1.0,dict(py=-.30,Rp=30)),(1.14,dict(py=-.27,pz=.20,bx=26,by=32,tx=16,ty=16,cx=10,cy=12,hx=-8,hy=2,**{**H(.10,.0,.65,90,-3,re=0),**L(.26,-.16,-.36,85)},Rz=.52,Rt=6,Rp=0,Lz=-.36,Lp=74,Ly=.06)),(2.0,dict()),(2.4,dict(py=-.20,bx=10,by=4,tx=12,ty=2,cx=8,cy=2,ry=-.30,rz=.40,wa=100,Rz=.30,Lz=.0,Lp=30,Ly=0,**L(.10,-.30,.10,60)))],la,48))
    C.append(salto(GU,la,{**H(-.10,-.44,.10,60,8),**L(.10,-.40,.20,50)},{**H(-.06,.52,-.02,226,6),**L(.16,.40,.20,40)},{**H(.10,-.40,.46,16,0),**L(.22,-.26,-.10,70)}));return C
def ogreKing():
    la=.5;GU=guardia(**B_(-.12,-.24,.34,172,8,re=28),**L(.22,-.36,.24,60),le=30);GU.update(py=-.16,bx=8,tx=15,cx=14,hx=12,Rx=-.18,Lx=.17,Rk=12,Lk=12,Rz=-.22,Lz=.25)
    C=corpo(GU,{**B_(-.12,-.26,.28,166,8,re=28),**L(.20,-.40,.14,70),'Rx':-.15,'Lx':.15},la,resp=1.7,k=1.6,alza=.45,tw=1.1,ritmo=2.3)
    C+=generici(GU,la,{**B_(-.24,.18,-.08,228,16,re=30),**L(.30,.10,.26,45)},{**B_(.02,-.02,.54,106,2,re=10),**L(.30,-.16,-.14,70)},{**B_(-.08,-.40,.34,174,6),**L(.14,-.50,.26,40)},{**B_(-.16,.44,.22,188,8),**L(.40,.48,.10,40)})
    C.append(att('schianto',GU,[.55,.9],[(.25,dict(py=-.26,bx=14,tx=20,cx=16)),(.66,dict(py=-.04,pz=-.12,bx=-11,by=-16,tx=-15,ty=-4,cx=-18,cy=-3,hx=-4,**{**B_(-.02,.40,.06,226,4,re=20),**L(.10,.46,.06,40)},Lp=-16)),(.84,dict(pz=-.14)),(1.0,dict(py=-.38,pz=.12,bx=28,by=-4,tx=28,cx=20,hx=-6,**{**B_(.10,-.30,.52,62,0),**L(.08,-.40,.46,20)},Rp=44,Lp=0,Lz=.32)),(1.5,dict(py=-.35,hx=10)),(1.78,dict(py=-.22,bx=12,tx=18,cx=15,by=-20,Rp=10,**B_(-.06,-.26,.38,140,6)))],la,56));return C
def archmage():      # sempre sospesa: i piedi pendono, la veste segue
    la=.5;GU=guardia(**B_(-.18,-.12,.36,174,8,re=20),**L(.26,-.16,.28,50),le=20);GU.update(py=0,pz=0,bx=4,tx=6,cx=6,hx=10,by=-22,Rx=-.09,Ry=.10,Rz=-.12,Rp=56,Rt=10,Lx=.09,Ly=.22,Lz=.10,Lp=40,Lt=6)
    mano=dict(terra=False)
    C=corpo(GU,{**B_(-.18,-.14,.34,168,8,re=20),**L(.24,-.20,.26,50)},la,ritmo=3.4,k=.4)
    C+=generici(GU,la,{**B_(-.28,.22,-.04,226,18,re=26),**L(.30,.26,.16,45)},{**B_(-.02,.06,.56,112,2,re=10),**L(.28,-.06,-.12,70)},{**B_(.0,-.24,.36,176,2),**L(-.02,-.24,.36,20)},{**B_(-.30,.42,.16,190,16),**L(.44,.44,.04,60)})
    for c in C:     # i piedi non cercano il pavimento
        pass
    return C
NOMI=['archer','mage','shaman','knight','brute','shade','minotaur','minoKing','shadeLord','bknight','ogreKing','archmage']
