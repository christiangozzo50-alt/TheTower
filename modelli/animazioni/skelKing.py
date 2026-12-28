"""Capitano Scheletro (e Re Senza Volto): alto quasi il doppio, spadone nella destra, mano libera artigliata. Lento a caricare, tremendo quando parte."""
from motore import Clip,ciclo
L=1.56
GU=dict(px=0,py=-.10,pz=0,bx=3,by=-28,bz=0,tx=6,ty=-10,tz=0,cx=8,cy=-6,cz=0,hx=6,hy=-4,hz=0,
        rx=-.26,ry=-.44,rz=.10,wa=62,wb=16,wr=0,re=30,lx=.14,ly=-.38,lz=.26,ln=70,le=24,
        Rx=-.17,Ry=0,Rz=-.22,Rp=0,Rt=44,Rk=8,Lx=.14,Ly=0,Lz=.26,Lp=0,Lt=8,Lk=6)
CLIPS=[]
CLIPS.append(Clip('guardia',[(0,GU),(.2,dict(cx=5,tx=4,ry=-.425,hz=4,hy=-10)),(.45,dict(py=-.125,cx=10,tx=8,ry=-.455,wa=56,ly=-.40,lx=.16,bz=1.5,tz=-2,px=-.012)),(.55,dict(hz=4,hy=-9)),(.62,dict(hz=-5,hy=6)),(.8,dict(cx=6,tx=5,wa=64,ly=-.36,hz=-4))],[2.6],50,ciclo=True,lama=L))
CLIPS.append(ciclo('passo',dict(GU,bx=6,tx=8,cx=8,wa=58,Rx=-.13,Lx=.13,Rt=14,Lt=10),[
 (0,dict(py=-.075,by=-14,bz=-3,ty=12,tz=6,cy=8,hx=5,hz=-2,rz=.20,ry=-.42,lz=.12,ly=-.44,px=.0)),(.13,dict(py=-.150,hx=12,px=-.03,bz=4,tz=-5,wa=50)),(.34,dict(py=-.055,hx=4)),
 (.5,dict(py=-.075,by=14,bz=3,ty=-14,tz=-6,cy=-10,hx=5,hz=2,rz=-.02,ry=-.46,lz=.36,ly=-.34,px=.0)),(.63,dict(py=-.150,hx=12,px=.03,bz=-4,tz=5,wa=66)),(.84,dict(py=-.055,hx=4))],.60,.38,-.37,.62,1.0,40,lama=L,stacco=40,cont=-20))
# fendente enorme: si avvita, resta un attimo in cima, crolla in avanti con tutto il peso
CLIPS.append(Clip('fendente',[
 (0,GU),
 (.32,dict(py=-.20,pz=-.02,bx=8,by=-50,bz=4,tx=10,ty=-18,cx=6,cy=-12,hx=0,hy=-6,rx=-.34,ry=-.36,rz=-.26,wa=-30,wb=22,lx=-.02,ly=-.18,lz=.44,ln=20,Rz=-.28,Rp=6,Lz=.26)),
 (.66,dict(py=-.09,pz=-.14,bx=-10,by=-62,bz=5,tx=-12,ty=-22,cx=-14,cy=-16,hx=4,hy=-10,rx=-.24,ry=.42,rz=-.22,wa=-118,wb=20,re=34,lx=-.06,ly=.02,lz=.52,Rz=-.30,Rp=0,Rk=14,Lz=.30,Lp=-22)),
 (.92,dict(py=-.10,pz=-.17,bx=-13,by=-66,tx=-14,cx=-16,ry=.46,rz=-.24,wa=-126)),(1.0,dict(py=-.11,pz=-.13,by=-62,ry=.48,rz=-.16,wa=-124,Rp=26)),
 (1.17,dict(py=-.17,pz=.12,bx=8,by=4,bz=-2,tx=8,ty=6,cx=6,cy=6,hx=2,hy=0,rx=-.04,ry=.24,rz=.56,wa=-232,wb=6,re=10,lx=.10,ly=-.26,lz=.14,ln=50,Rz=.30,Ry=.12,Rp=-6,Rt=14,Rk=2,Lz=.18,Lp=6)),
 (1.34,dict(py=-.29,pz=.26,bx=24,by=38,bz=-6,tx=22,ty=20,cx=16,cy=16,hx=-8,hy=6,rx=.14,ry=-.30,rz=.56,wa=-302,wb=-14,re=4,lx=.30,ly=-.12,lz=-.36,ln=85,Rx=-.12,Rz=.58,Ry=0,Rp=0,Rt=6,Lz=.0,Lp=44)),
 (1.6,dict(py=-.34,pz=.28,bx=28,by=44,tx=25,cx=18,hx=-4,rx=.22,ry=-.42,rz=.46,wa=-322,wb=-22,lz=-.42)),(2.0,dict(py=-.345,by=45,rz=.44,wa=-325)),
 (2.3,dict(py=-.33,pz=.25,bx=26,by=40,tx=26,cx=22,hx=14,rx=.18,ry=-.44,rz=.44,wa=-322,lx=.24,ly=-.36,lz=-.10)),
 (2.62,dict(py=-.20,pz=.12,bx=12,by=8,bz=0,tx=12,ty=4,cx=12,cy=2,hx=10,rx=-.10,ry=-.44,rz=.28,wa=-308,wb=4,re=20,lx=.14,ly=-.40,lz=.16,Rz=.34,Ry=.07,Rp=8,Lz=.10,Lp=14)),
 (3,dict(GU,wa=62-360))],[.55,.30,.6],70,lama=L))
# lancio d'ossa: si strappa una costola con l'artiglio e la scaglia
CLIPS.append(Clip('ossa',[
 (0,GU),(.34,dict(py=-.16,bx=10,by=-6,tx=14,ty=14,cx=14,cy=12,hx=18,hy=-14,lx=-.24,ly=-.26,lz=.26,ln=30,le=40,rx=-.30,ry=-.46,rz=.0,wa=40)),
 (.78,dict(py=-.09,pz=-.12,bx=-8,by=26,bz=-4,tx=-10,ty=24,cx=-14,cy=18,hx=2,hy=-8,lx=.18,ly=.44,lz=-.34,ln=120,le=30,rx=-.10,ry=-.26,rz=.42,wa=76,wb=8,Rz=-.20,Lz=.12,Lp=16,Lt=30)),
 (1.0,dict(by=20,lz=-.26,ly=.48,pz=-.06)),
 (1.16,dict(py=-.18,pz=.14,bx=16,by=-30,bz=4,tx=16,ty=-18,cx=12,cy=-14,hx=0,hy=0,lx=-.10,ly=.16,lz=.60,ln=60,rx=-.38,ry=-.34,rz=-.24,wa=10,wb=26,Lz=.44,Ly=0,Lp=-4,Lt=6,Rp=34)),
 (1.34,dict(py=-.25,pz=.20,bx=24,by=-46,tx=20,ty=-26,cx=16,cy=-18,lx=-.26,ly=-.30,lz=.50,wa=-10,Lz=.46,Lp=0,Rp=44)),(1.55,dict(by=-46,ly=-.34)),(2,GU)],[.5,.7],50,lama=L))
CLIPS.append(Clip('caricavvio',[   # punta la spada, raspa, si carica
 (0,GU),(.35,dict(py=-.24,pz=-.10,bx=16,by=-56,tx=12,ty=-16,cx=6,cy=-12,hx=-6,rx=-.22,ry=-.04,rz=-.22,wa=94,wb=6,re=56,lx=.02,ly=-.16,lz=.44,ln=30,Rz=-.38,Rp=10,Lz=.24)),
 (.52,dict(Rz=-.20,Ry=.10,Rp=30)),(.66,dict(Rz=-.42,Ry=.0,Rp=14,hz=6)),(.82,dict(py=-.30,pz=-.16,bx=20,by=-62,hx=-10,rz=-.28,hz=-5)),(1,dict(py=-.31,pz=-.14,hz=0,Rp=34))],[.7],36,lama=L))
CLIPS.append(ciclo('carica',dict(GU,bx=26,tx=16,cx=8,hx=-12,rx=-.12,ry=-.10,rz=.44,wa=90,wb=3,re=24,lx=.18,ly=-.30,lz=-.30,ln=85,Rx=-.10,Lx=.10,Rt=6,Lt=6),[
 (0,dict(py=-.14,by=-4,bz=-3,ty=10,tz=4,cy=8,rz=.48,lz=-.20)),(.12,dict(py=-.20)),(.36,dict(py=-.09)),(.5,dict(py=-.14,by=16,bz=3,ty=-4,tz=-4,cy=0,rz=.42,lz=-.40)),(.62,dict(py=-.20)),(.86,dict(py=-.09))],.42,.42,-.62,1.0,.36,34,lama=L))
CLIPS.append(Clip('urto',[   # finisce la carica: rinculo, poi barcolla
 (0,dict(GU,py=-.14,pz=-.10,bx=-22,by=-20,bz=8,tx=-20,cx=-18,hx=-30,hz=14,rx=-.44,ry=.10,rz=.02,wa=150,wb=34,lx=.44,ly=.06,lz=.16,Rz=-.44,Lz=.10,Lp=-26)),
 (.25,dict(py=-.26,pz=-.02,bx=12,by=-26,bz=-6,tx=18,cx=18,hx=30,hz=-14,rx=-.30,ry=-.48,rz=.10,wa=60,wb=20,lx=.22,ly=-.48,lz=.16,Lp=0,Rz=-.34)),
 (.5,dict(bz=5,hz=12,hx=26,py=-.22)),(.72,dict(bz=-1,hz=-3,hx=12,py=-.15)),(1,GU)],[.9],36,lama=L))
CLIPS.append(Clip('evoca',[   # spada al cielo, ruggito, poi la pianta a terra
 (0,GU),(.28,dict(py=-.27,bx=18,by=-20,tx=20,cx=18,hx=26,rx=-.12,ry=-.48,rz=.24,wa=30,wb=6,lx=.02,ly=-.46,lz=.30,ln=40)),
 (.55,dict(py=.0,pz=-.03,bx=-8,by=-8,tx=-10,ty=0,cx=-18,cy=0,hx=-36,hy=0,rx=-.10,ry=.64,rz=.04,wa=-176,wb=6,lx=.38,ly=.42,lz=.12,ln=60,Rp=10,Lp=10)),
 (.70,dict(hz=6,py=.01)),(.80,dict(hz=-6,py=-.01)),(.92,dict(hz=4,py=.01,cx=-20,hx=-38)),
 (1.0,dict(ry=.60,rz=.12,hz=0)),(1.22,dict(py=-.34,pz=.06,bx=18,tx=22,cx=16,hx=2,rx=.10,ry=-.14,rz=.44,wa=-352,wb=0,lx=-.12,ly=-.16,lz=.46,ln=20,Rp=36,Lp=0)),(1.6,dict(py=-.33,hx=6)),(2,dict(GU,wa=62-360))],[1.0,.5],60,lama=L))
CLIPS.append(Clip('stordito',[(0,dict(GU,py=-.32,pz=.02,bx=16,by=-20,bz=4,tx=22,tz=3,cx=18,hx=34,hz=12,rx=-.06,ry=-.36,rz=.40,wa=22,wb=6,lx=-.06,ly=-.40,lz=.40,ln=30,Rz=-.34,Rp=46,Rk=10)),(.3,dict(cx=24,py=-.345,hx=40,hz=0)),(.5,dict(bz=-3,tz=-3,hz=-12,hx=32)),(.8,dict(cx=24,py=-.345,hx=40,hz=0))],[1.5],36,ciclo=True,lama=L))
