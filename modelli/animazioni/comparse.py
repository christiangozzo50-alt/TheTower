"""Le comparse al piedistallo: per ogni eroe la clip 'entra' (il filmatino) e tre pose ferme che respirano (posa1..3).
python3 comparse.py [nome...] -> eroi/anim_p_<nome>-1.bin · tempi, percorso, inquadrature ed effetti stanno in src/js/98v-comparse.js
Le tre pose tengono i piedi quasi nello stesso punto: passando dall'una all'altra non scivolano."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import motore
from motore import Clip
from eroi_arti import H,L
from speciali import B,P,u
D=lambda rx,ry,rz,w=95,**k:H(rx,ry,rz,w,4,**k)
Z=dict(px=0,py=0,pz=0,bx=0,by=0,bz=0,tx=0,ty=0,tz=0,cx=0,cy=0,cz=0,hx=0,hy=0,hz=0,wr=0,re=14,le=12,Rt=20,Rk=4,Lt=16,Lk=4,Rx=-.14,Lx=.14)
def piu(p,**k):      # la stessa posa spostata di poco
    o=dict(p)
    for c,v in k.items():o[c]=o.get(c,0)+v
    return {c:o[c] for c in k}
def respiro(nome,p,dur=3.6,forte=1,altro=None,lama=1.5):
    f=forte;K=[(0,p),(.30,piu(p,cx=-2.2*f,tx=-.8*f,py=.005*f,ry=.012*f,ly=.012*f,hx=-1.5)),(.55,piu(p,hy=5,px=.008)),(.75,piu(p,cx=.8*f,py=-.004*f,ry=-.004,ly=-.004,hx=.8)),(.90,piu(p,hy=2))]
    if altro:
        for t,q in altro:K.append((t,q))
        K.sort(key=lambda k:k[0])
    return Clip(nome,K,[dur],54,ciclo=True,lama=lama)
# --------------------------------------------------------------- Assassino: cade dal cielo, atterra su tre punti, si rialza e fa roteare un pugnale
def assassino():
    la=.64;FP=dict(P((-.10,0,8,.17),(.13,0,0,.13)),Rt=34,Lt=10)
    P1=u(Z,FP,B(-.045,-.01,(2,-30,-3),(5,-4,3),(4,4),(4,2)),H(.14,-.10,.36,176,-38,re=30),L(.20,-.36,-.16,80))                    # un pugnale davanti al mento, l'altro dietro la schiena
    P2=u(Z,FP,B(-.035,.0,(2,-20,-3),(4,-2,2),(4,4),(12,8)),H(-.16,-.50,.12,30,16,re=18),L(-.05,.33,.21,40),dict(le=30))     # due dita alla tesa del cappello
    P3=u(Z,FP,B(-.11,.03,(8,-34),(10,-8),(6,-6),(4,6)),H(-.10,.02,.60,96,4,re=6),L(.10,-.20,.10,60))                                 # punta la lama verso chi guarda
    CA=u(Z,B(.02,0,(16,-10),(10,-6),(4,-4),(34,0)),H(-.44,.16,-.26,120,66,re=20),L(.46,.14,-.24,90),P((-.30,.26,74,.13),(.26,.50,26,.12)))
    GI=u(B(-.56,.02,(34,-16),(26,-8),(12,-6),(-26,4)),H(-.42,.22,-.34,250,40,re=20),L(.10,-.46,.34,40),P((-.40,0,70,.18),(.30,0,0,.17)),dict(Lk=18,Rk=10))
    return [Clip('entra',[(0,CA),(.5,u(piu(CA,bx=6,tx=4),H(-.48,.22,-.20,120,72),L(.50,.20,-.18,90),P((-.36,.32,80),(.22,.54,30)))),(1,u(B(.0,.0,(6,-12),(4,-6),(2,-4),(16,0)),P((-.16,.10,40),(.16,.10,-6)),H(-.46,.30,-.10,140,60),L(.46,.28,-.08,90))),
        (1.55,u(GI,B(-.62,.03,(40,-16),(30,-8),(14,-6),(-8,2)))),(2,GI),(2.6,u(piu(GI,py=.02,hx=-6,cx=-3))),(3,u(GI,B(-.54,.02,(30,-18),(24,-8),(10,-6),(-30,6)))),
        (3.40,u(B(-.26,.0,(14,-26),(14,-6),(8,0),(-8,4)),H(-.24,-.30,.24,110,20,re=26),L(.20,-.34,.10,70),P((-.22,.03,30,.17),(.17,0,0,.14)))),
        (3.62,u(B(-.10,-.01,(4,-30),(6,-4),(4,2),(0,2)),H(-.08,-.14,.42,200,-10,re=20),P((-.10,.0,12,.17),(.13,0,0,.13)))),(3.80,u(B(-.05),H(.02,-.10,.44,300,-20,re=24),L(.20,-.36,-.10,80))),(4,u(P1,dict(wa=536)))],[1.15,.15,.55,1.15],150,terra=False,lama=la),
        respiro('posa1',P1,lama=la),respiro('posa2',P2,3.9,lama=la),respiro('posa3',P3,3.2,lama=la)]
# --------------------------------------------------------------- Cavaliere: arriva camminando, l'ultimo gradino, spada al cielo, la pianta a terra
def cavaliere():
    FP=dict(P((-.06,0,0,.17),(.12,0,0,.17)),Rt=30,Lt=20);sc=lambda x,y,z,n=30:dict(lx=x,ly=y,lz=z,ln=n)
    P1=u(Z,FP,B(-.02,-.01,(-1,-6),(-2,-3),(-4,-2),(-2,2)),H(.17,-.10,.36,10,0,re=40),L(-.17,-.09,.36,10),dict(le=40))                 # due mani sul pomo, la lama a terra
    P2=u(Z,FP,B(-.025,.0,(-2,-16,-3),(-2,4,3),(-4,4),(-4,-4)),H(-.30,-.44,.10,38,30,re=16),sc(.0,-.14,.38,16))                     # scudo avanti, spada bassa di lato
    P3=u(Z,FP,B(-.015,.0,(0,-10),(-1,-2),(-3,-2),(6,0)),H(.14,.00,.34,181,2,re=30),sc(.10,-.40,.26,30))                                # saluto: lama davanti al viso
    G1=u(Z,B(-.16,-.08,(12,-22),(10,-8),(6,-6),(6,0)),H(-.24,-.44,-.10,20,14,re=20),sc(-.02,-.20,.40,24),P((-.34,0,40,.13),(.20,0,0,.13)))
    SU=u(B(.015,.02,(-6,-16),(-5,-4),(-12,-4),(-26,-6)),H(-.10,.62,.10,182,4,re=8),sc(.24,-.40,.06,70),P((-.10,0,20,.16),(.13,0,0,.16)))
    return [Clip('entra',[(0,G1),(.5,u(B(-.20,.06,(16,-16),(12,-6),(8,-4)),P((.10,.22,20,.12),(.10,0,6,.14)),H(-.26,-.42,.0,40,14))),(1,u(B(-.12,.04,(6,-22),(6,-8),(2,-6),(-6,0)),P((-.08,.0,10,.16),(.13,0,0,.16)),H(-.28,-.34,.20,70,18))),
        (1.7,SU),(2,SU),(2.5,piu(SU,cx=-2,ry=.01)),(3,u(piu(SU,cx=-3))),(3.40,u(B(-.03,.01,(0,-10),(0,-4),(-4,-3),(-6,0)),H(.10,.16,.46,120,2,re=24),L(.06,-.24,.34,20))),
        (3.68,u(P1,B(-.10,.0,(8,-6),(8,-3),(4,-2),(12,2)),dict(ry=-.09))),(4,P1)],[.55,.45,.35,.95],110,terra=True,lama=1.2),
        respiro('posa1',P1,3.8,.6,lama=1.2),respiro('posa2',P2,4.0,lama=1.2),respiro('posa3',P3,3.8,.7,lama=1.2)]
# --------------------------------------------------------------- Mago del fuoco: sale dentro una colonna di fiamme, scende piano e spegne tutto con un gesto
def mago():
    la=.35;FP=dict(P((-.08,0,4,.16),(.14,0,0,.14)),Rt=34,Lt=12)
    P1=u(Z,FP,B(-.03,-.01,(-3,-24,-3),(-3,2,3),(-6,4),(-6,4)),D(-.36,.02,.40,110,re=16),L(.17,-.34,.04,70),dict(le=62))              # il fuoco nella mano, l'altra sul fianco
    P2=u(Z,FP,B(-.05,.01,(4,-6),(6,-2),(4,0),(18,0)),D(.10,-.20,.42,100,re=36),L(-.08,-.26,.42,10),dict(le=36))                       # lo scalda fra due mani
    P3=u(Z,FP,B(-.02,.0,(-4,-10),(-4,-2),(-10,-2),(-18,0)),D(-.36,.42,.18,170,re=20),L(.40,.34,.16,60))                                 # braccia al cielo
    VO=u(Z,B(.10,.0,(-10,-6),(-8,-2),(-16,0),(-28,0)),D(-.46,-.10,-.10,100,re=10),L(.48,-.10,-.10,80),P((-.10,.14,66,.10),(.10,.30,52,.10)))
    CH=u(B(.06,.0,(10,-6),(12,-2),(12,0),(18,0)),D(.06,-.20,.34,100,re=40),L(-.04,-.20,.34,10),P((-.08,.18,60,.10),(.12,.34,40,.10)))
    return [Clip('entra',[(0,u(VO,piu(VO,ry=-.14,ly=-.14))),(1,VO),(1.3,u(piu(VO,ry=.06,ly=.06,cx=-3))),(2,CH),
        (2.55,u(B(.02,.0,(2,-10),(2,-2),(0,0),(0,0)),D(-.20,.06,.44,110),L(.22,.02,.40,30),P((-.10,.05,40,.14),(.14,.10,20,.13)))),(3,u(B(-.12,.01,(8,-14),(8,-2),(4,0),(6,2)),D(-.34,-.10,.36,110),L(.30,-.20,.26,50),FP,P((-.08,0,6),(.14,0,0)))),
        (3.35,u(B(-.06,.0,(0,-18),(0,-2),(-2,2),(0,2)),L(.10,.10,.46,20))),(3.55,u(L(.24,-.04,.42,40),B(-.045))),(4,P1)],[1.15,.55,.50,.80],120,terra=False,lama=la),
        respiro('posa1',P1,3.6,altro=[(.15,dict(rx=P1['rx']+.02)),(.6,dict(rx=P1['rx']-.02))],lama=la),respiro('posa2',P2,3.4,lama=la),respiro('posa3',P3,3.8,1.2,lama=la)]
NOMI=['assassino','cavaliere','mago']
if __name__=='__main__':
    for n in sys.argv[1:] or NOMI:
        motore.FILTRO[0]=None;out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','eroi','anim_p_%s-1.bin'%n);print(n,motore.scrivi(globals()[n](),out),'byte')
    for a in sorted(set((d.split()[0],t.rsplit(' ',1)[0]) for d,t in motore.AVVISI if d)):print('  attenzione',*a)
