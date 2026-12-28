"""Cavaliere: spada nella destra (verso chi guarda), scudo nella sinistra. Pose chiave."""
from motore import Clip,ciclo
W,A,R,C=.07,.11,.20,.24            # carica, colpo, ritorno (gli stessi del gioco), coda che si vede solo se non fai altro
# guardia: scudo avanti, spalla dell'arma indietro, peso basso
GU=dict(px=0,py=-.115,pz=-.02,bx=4,by=-26,bz=0,tx=7,ty=-8,tz=0,cx=5,cy=-6,cz=0,hx=2,hy=-6,hz=0,
        rx=-.13,ry=-.36,rz=.20,wa=128,wb=8,wr=0,re=14,lx=-.10,ly=-.07,lz=.37,ln=22,le=10,
        Rx=-.13,Ry=0,Rz=-.27,Rp=6,Rt=46,Rk=4,Lx=.09,Ly=0,Lz=.27,Lp=0,Lt=4,Lk=6)
RIT={'cx':.012,'cy':.012,'hx':.02,'wa':.0}
def colpo(nome,k,**o):return Clip(nome,k,[W,A,R,C],40,base=GU,ritardo=RIT,**o)
FINE=(4,GU)
CLIPS=[]
# ---------------- da fermo
CLIPS.append(Clip('guardia',[(0,GU),(.25,dict(py=-.128,tx=8.5,cx=6.5,ry=-.372,wa=125,ly=-.080,by=-27,px=-.010)),(.5,dict(py=-.135,px=-.016,bz=1.2,tz=-1.5,wa=122,rz=.212,ly=-.085,hx=3,hy=-3)),(.75,dict(py=-.122,tx=6.5,cx=3.8,ry=-.350,wa=126,ly=-.062,by=-25)),],[2.2],44,ciclo=True))
CA=dict(px=-.030,py=-.022,pz=0,bx=0,by=-16,bz=-3.5,tx=-1,ty=5,tz=3.5,cx=-2,cy=5,cz=1,hx=0,hy=-4,hz=0,rx=-.20,ry=-.60,rz=.07,wa=40,wb=14,wr=0,re=20,lx=.10,ly=-.55,lz=.14,ln=80,le=10,
        Rx=-.12,Ry=0,Rz=-.05,Rp=0,Rt=26,Rk=0,Lx=.13,Ly=0,Lz=.12,Lp=0,Lt=14,Lk=6)
CLIPS.append(Clip('riposo',[(0,CA),(.3,dict(cx=-5,tx=-2,ry=-.585,ly=-.505,py=-.018,hx=-2.5,wa=42)),(.55,dict(px=-.022,hy=6,hx=0)),(.72,dict(cx=-1,tx=0,ry=-.605,ly=-.53,py=-.027,wa=38)),(.86,dict(hy=8))],[3.8],50,ciclo=True))
# ---------------- combo: fendente dall'alto con passo, rovescio che risale, stoccata in affondo
CLIPS.append(colpo('nl1',[
 (0,dict(ry=-.12,rz=.10,wa=170,by=-34)),
 (.75,dict(px=-.01,py=-.075,pz=-.09,bx=-5,by=-46,bz=3,tx=-6,ty=-16,cx=-7,cy=-12,hx=2,hy=-8,rx=-.20,ry=.20,rz=-.10,wa=228,wb=18,re=30,lx=.0,ly=-.16,lz=.44,ln=22,Rz=-.27,Rp=26,Rt=50,Lz=.24,Lp=-12)),
 (1.0,dict(py=-.085,pz=-.05,by=-42,rx=-.19,ry=.22,rz=-.06,wa=226,Rz=-.20,Ry=.02,Rp=44,Lz=.24,Lp=0)),
 (1.35,dict(py=-.12,pz=.08,bx=6,by=4,bz=-2,tx=8,ty=6,cx=6,cy=6,hx=4,hy=0,rx=-.02,ry=.14,rz=.58,wa=132,wb=6,re=10,lx=.06,ly=-.30,lz=.22,ln=50,Rz=.22,Ry=.07,Rp=10,Rt=20)),
 (1.62,dict(py=-.175,pz=.13,bx=12,by=26,bz=-4,tx=14,ty=14,cx=10,cy=10,hx=4,hy=2,rx=.12,ry=-.20,rz=.58,wa=62,wb=-14,re=6,lx=.14,ly=-.42,lz=.02,ln=80,Rx=-.10,Rz=.44,Ry=0,Rp=0,Rt=10,Lz=.02,Lp=30)),
 (2.0,dict(py=-.205,pz=.14,bx=14,by=34,bz=-5,tx=17,ty=18,cx=12,cy=12,hx=2,hy=4,rx=.22,ry=-.42,rz=.40,wa=18,wb=-26,lx=.20,ly=-.44,lz=-.10,ln=80,Rz=.44,Lx=.10,Lz=-.08,Lp=44)),
 (2.5,dict(py=-.195,pz=.12,by=36,ty=19,cy=13,rx=.24,ry=-.46,rz=.34,wa=8,wb=-30,lz=-.12,Rz=.38,Lz=.06,Lp=36)),
 (3.0,dict(py=-.16,pz=.07,bx=9,by=18,bz=-2,tx=12,ty=8,cx=8,cy=4,hx=3,rx=.10,ry=-.42,rz=.38,wa=52,wb=-12,lx=.10,ly=-.34,lz=.16,ln=50,Rx=-.12,Rz=.24,Ry=0,Rp=0,Rt=16,Lz=.08,Lp=26)),
 (3.45,dict(by=-12,ty=-2,rx=-.06,ry=-.38,rz=.28,wa=108,Rz=-.05,Ry=.06,Rp=18,Lz=.17,Lp=4)),
 FINE]))
CLIPS.append(colpo('nl2',[
 (0,dict(py=-.19,pz=.11,bx=12,by=30,tx=15,ty=18,cx=10,cy=12,rx=.22,ry=-.46,rz=.32,wa=4,wb=-28,lx=.14,ly=-.40,lz=0,ln=80,Rx=-.10,Rz=.36,Rp=0,Rt=10,Lx=.10,Lz=.02,Lp=34)),
 (.8,dict(py=-.235,pz=.08,bx=14,by=42,bz=-5,tx=18,ty=22,cx=12,cy=16,hx=0,hy=4,rx=.26,ry=-.50,rz=.16,wa=-34,wb=-24,re=20,lx=.05,ly=-.30,lz=.22,ln=50,Rz=.34,Lz=.02,Lp=36)),
 (1.0,dict(py=-.23,by=40,rx=.25,ry=-.50,rz=.20,wa=-26,Lz=.04,Ly=.02)),
 (1.38,dict(py=-.15,pz=.13,bx=4,by=4,bz=2,tx=4,ty=0,cx=0,cy=-2,hx=-2,hy=0,rx=-.02,ry=-.16,rz=.60,wa=88,wb=8,re=10,lx=.10,ly=-.34,lz=.16,ln=50,Lz=.30,Ly=.07,Lp=4)),
 (1.65,dict(py=-.085,pz=.12,bx=-4,by=-24,bz=4,tx=-5,ty=-14,cx=-8,cy=-10,hx=-6,hy=-4,rx=-.20,ry=.28,rz=.42,wa=160,wb=22,lx=.16,ly=-.38,lz=.04,ln=80,Rx=-.12,Rz=.02,Rp=24,Rt=34,Lz=.40,Ly=0,Lp=0)),
 (2.0,dict(py=-.075,pz=.10,bx=-6,by=-38,bz=5,tx=-7,ty=-20,cx=-11,cy=-14,hx=-7,hy=-6,rx=-.32,ry=.44,rz=.08,wa=214,wb=30,re=24,lx=.18,ly=-.36,lz=-.02,ln=80,Rz=-.10,Rp=30,Lz=.40)),
 (2.5,dict(by=-40,ty=-21,cy=-15,rx=-.33,ry=.43,rz=.02,wa=226,wb=30,Rz=-.12,Lz=.38,py=-.08)),
 (3.0,dict(py=-.10,pz=.03,bx=-1,by=-34,bz=2,tx=0,ty=-13,cx=-3,cy=-9,hx=-1,rx=-.24,ry=.16,rz=.12,wa=190,wb=20,lx=.04,ly=-.27,lz=.28,ln=50,Rz=-.22,Rp=14,Lz=.32)),
 FINE]))
CLIPS.append(colpo('nl3',[
 (0,dict(rx=-.18,ry=.0,rz=.05,wa=150,by=-34)),
 (.8,dict(px=-.02,py=-.20,pz=-.15,bx=2,by=-58,bz=3,tx=4,ty=-20,cx=3,cy=-14,hx=4,hy=-4,rx=-.14,ry=-.20,rz=-.24,wa=93,wb=4,re=44,lx=-.04,ly=-.10,lz=.50,ln=22,Rz=-.30,Rp=4,Rt=62,Lz=.22,Lp=-14)),
 (1.0,dict(py=-.20,pz=-.12,by=-54,rx=-.14,ry=-.19,rz=-.20,wa=92,Rp=22,Rz=-.28)),
 (1.34,dict(py=-.20,pz=.10,bx=12,by=6,bz=-2,tx=12,ty=8,cx=8,cy=8,hx=0,rx=.00,ry=-.03,rz=.46,wa=90,wb=2,re=6,lx=.12,ly=-.24,lz=.06,ln=80,Rz=.32,Ry=.07,Rp=-10,Rt=14)),
 (1.6,dict(py=-.285,pz=.26,bx=20,by=34,bz=-3,tx=16,ty=18,cx=10,cy=14,hx=-3,hy=2,rx=.10,ry=.0,rz=.655,wa=89,wb=-3,re=0,lx=.26,ly=-.22,lz=-.36,ln=80,Rx=-.09,Rz=.64,Ry=0,Rp=0,Rt=6,Lz=-.12,Lx=.10,Lp=48)),
 (2.0,dict(py=-.295,pz=.28,bx=21,by=37,ty=19,cy=15,rz=.655,wa=89,lx=.28,ly=-.18,lz=-.42,ln=80,Rz=.64,Lz=-.14,Lp=52)),
 (2.45,dict(py=-.29,pz=.265,by=36,rz=.64,ry=-.02,wa=87,lz=-.40,Rz=.63,Lz=-.13)),
 (3.0,dict(py=-.21,pz=.16,bx=11,by=14,bz=0,tx=11,ty=4,cx=8,cy=2,hx=0,rx=-.02,ry=-.24,rz=.46,wa=100,wb=4,re=10,lx=.10,ly=-.28,lz=.10,ln=80,Rz=.42,Rp=-8,Lz=.0,Lp=30)),
 (3.5,dict(py=-.14,by=-14,ty=-4,Rz=.02,Ry=.05,Rp=10,Lz=.18,Lp=6,rx=-.10,ry=-.34,rz=.28,wa=118)),
 FINE]))
# ---------------- mosse a terra
CLIPS.append(Clip('sl',[
 (0,dict(rz=.0,wa=110,by=-36)),
 (.8,dict(px=-.02,py=-.24,pz=-.18,bx=8,by=-60,bz=3,tx=8,ty=-20,cx=4,cy=-14,hx=0,hy=-4,rx=-.16,ry=-.16,rz=-.28,wa=94,wb=5,re=48,lx=-.04,ly=-.08,lz=.52,ln=22,Rz=-.34,Rp=14,Rt=62,Lz=.20,Lp=-16)),
 (1.0,dict(py=-.24,pz=-.12,by=-54,rz=-.22,wa=92,Rp=34)),
 (1.3,dict(py=-.22,pz=.18,bx=20,by=10,tx=14,ty=8,cx=8,cy=8,rx=0,ry=.02,rz=.52,wa=90,wb=1,re=4,lx=.16,ly=-.20,lz=-.05,ln=80,Rz=.44,Ry=.10,Rp=-12,Rt=10,Lz=.0,Lp=40)),
 (1.6,dict(py=-.31,pz=.34,bx=28,by=38,bz=-3,tx=18,ty=20,cx=10,cy=16,hx=-6,hy=2,rx=.10,ry=.05,rz=.65,wa=89,wb=-3,re=0,lx=.28,ly=-.10,lz=-.42,ln=80,Rx=-.09,Rz=.74,Ry=0,Rp=0,Rt=4,Lz=-.10,Lp=60,Ly=.0)),
 (2.0,dict(py=-.32,pz=.36,by=41,lz=-.46,ly=-.06,rz=.65,Rz=.74,Lz=-.12)),(2.4,dict(py=-.315,pz=.35,by=40,rz=.63,wa=88)),
 (3.0,dict(py=-.21,pz=.17,bx=12,by=14,tx=11,ty=4,cx=8,cy=2,hx=0,rx=-.02,ry=-.24,rz=.44,wa=102,wb=4,re=10,lx=.10,ly=-.28,lz=.10,ln=80,Rz=.44,Rp=-8,Lz=.02,Lp=30)),
 (3.5,dict(py=-.14,by=-14,Rz=.02,Ry=.05,Rp=10,Lz=.18,Lp=6,rx=-.10,ry=-.34,rz=.28,wa=118)),FINE],[.08,.12,.20,.24],40,base=GU,ritardo=RIT))
# falciata radente: accovacciato, lama a filo di pavimento da dietro in avanti
CLIPS.append(Clip('dl',[
 (0,dict(wa=60,ry=-.45,by=-36)),
 (.8,dict(px=-.02,py=-.36,pz=-.10,bx=12,by=-62,bz=4,tx=14,ty=-22,cx=8,cy=-14,hx=0,hy=-6,rx=-.34,ry=-.34,rz=-.26,wa=-72,wb=30,re=30,lx=.0,ly=-.14,lz=.46,ln=22,Rx=-.16,Rz=-.32,Rp=34,Rt=60,Rk=10,Lz=.26,Lk=12)),
 (1.0,dict(by=-56,py=-.38,rx=-.38,rz=-.18,wa=-60,wb=44)),
 (1.35,dict(py=-.41,pz=.02,bx=16,by=-6,tx=16,ty=0,cx=8,cy=0,rx=-.40,ry=-.38,rz=.28,wa=40,wb=52,re=16,lx=.10,ly=-.30,lz=.10,ln=80)),
 (1.65,dict(py=-.41,pz=.06,by=34,ty=20,cy=14,bz=-3,rx=.02,ry=-.36,rz=.56,wa=72,wb=0,lx=.24,ly=-.26,lz=-.24,ln=80,Rz=-.26,Rp=44)),
 (2.0,dict(py=-.40,by=48,ty=26,cy=18,hy=4,rx=.32,ry=-.30,rz=.42,wa=78,wb=-44,lx=.28,ly=-.18,lz=-.36,ln=80)),
 (2.45,dict(py=-.385,by=50,rx=.34,ry=-.28,rz=.38,wa=82,wb=-50)),
 (3.0,dict(py=-.24,pz=.0,bx=8,by=14,bz=0,tx=10,ty=4,cx=6,cy=2,rx=.06,ry=-.36,rz=.38,wa=98,wb=-14,lx=.08,ly=-.28,lz=.14,ln=50,Rp=20,Rk=4,Lk=6,Rx=-.13,Rz=-.27)),FINE],[.08,.13,.22,.24],40,base=GU,ritardo=RIT))
# montante: molla sulle gambe, la lama sale e il corpo si stende
CLIPS.append(Clip('ul',[
 (0,dict(wa=50,ry=-.50,by=-36)),
 (.8,dict(px=-.02,py=-.34,pz=-.06,bx=14,by=-52,bz=4,tx=16,ty=-20,cx=10,cy=-12,hx=-8,hy=-6,rx=-.24,ry=-.50,rz=-.16,wa=-52,wb=14,re=26,lx=.0,ly=-.16,lz=.44,ln=22,Rz=-.28,Rp=30,Rt=56,Lz=.22)),
 (1.0,dict(py=-.35,by=-46,rz=-.08,wa=-38,Rz=-.24)),
 (1.35,dict(py=-.17,pz=.06,bx=4,by=4,tx=2,ty=4,cx=-2,cy=4,hx=-12,rx=-.06,ry=-.20,rz=.58,wa=82,wb=6,re=8,lx=.12,ly=-.40,lz=.06,ln=80,Rz=.10,Ry=.10,Rp=20,Rt=20)),
 (1.65,dict(py=-.02,pz=.09,bx=-7,by=20,bz=-4,tx=-8,ty=8,cx=-10,cy=6,hx=-26,hy=0,rx=.02,ry=.52,rz=.32,wa=158,wb=4,re=6,lx=.16,ly=-.56,lz=-.12,ln=80,Rx=-.10,Rz=.24,Ry=0,Rp=30,Rt=10,Lz=.10,Lp=46)),
 (2.0,dict(py=.035,pz=.08,bx=-10,by=24,tx=-11,cx=-14,hx=-30,rx=.0,ry=.645,rz=.04,wa=190,wb=4,lx=.18,ly=-.58,lz=-.18,ln=80,Rp=44,Lp=58)),
 (2.45,dict(py=.02,ry=.64,rz=.0,wa=198,Rp=36,Lp=50)),
 (3.0,dict(py=-.12,pz=.03,bx=3,by=0,bz=0,tx=2,ty=-2,cx=0,cy=-2,hx=-6,rx=-.12,ry=.10,rz=.32,wa=158,wb=8,lx=.06,ly=-.32,lz=.20,ln=50,Rz=.10,Rp=6,Lz=.18,Lp=10)),
 (3.5,dict(py=-.13,by=-18,Rz=-.12,Ry=.04,Rp=12,Lz=.24)),FINE],[.09,.13,.24,.24],42,base=GU,ritardo=RIT))
# ---------------- in aria
AR=dict(GU,py=.0,pz=0,bx=8,by=-18,tx=6,cx=2,hx=0,rx=-.24,ry=-.30,rz=.12,wa=140,wb=16,lx=.06,ly=-.18,lz=.36,ln=35,Rx=-.11,Ry=.20,Rz=-.20,Rp=50,Rt=16,Lx=.11,Ly=.42,Lz=.20,Lp=20,Lt=4,Lk=4)
def aria(nome,k,t):return Clip(nome,k,t+[.24],38,base=AR,ritardo=RIT,terra=nome=='da')
FA=(4,AR)
CLIPS.append(aria('na',[   # il modello gira su se stesso di 360 gradi: qui la forma, lama tesa e corpo raccolto
 (0,dict(rx=-.30,ry=-.10,rz=-.1,wa=100,wb=40)),
 (.9,dict(bx=4,by=-34,tx=4,ty=-22,cx=0,cy=-16,hx=0,hy=-14,rx=-.42,ry=-.06,rz=-.30,wa=100,wb=62,re=10,lx=.0,ly=-.12,lz=.40,ln=22,Ry=.34,Rz=-.10,Ly=.46,Lz=.16)),
 (1.25,dict(by=0,ty=0,cy=0,rx=-.64,ry=.0,rz=.06,wa=92,wb=80,lx=.36,ly=-.10,lz=-.10,ln=80,bz=-6)),
 (1.75,dict(by=20,ty=12,cy=8,hy=6,rx=-.60,ry=.06,rz=.22,wa=88,wb=72,lx=.44,ly=-.08,lz=-.22,ln=80,Ry=.38,Rz=-.16,Ly=.42,Lz=.10,bz=-8)),
 (2.3,dict(by=30,ty=16,rx=-.28,ry=.0,rz=.54,wa=84,wb=30,bz=-3)),
 (3,dict(by=4,ty=0,cy=0,bz=0,hy=0,rx=-.16,ry=-.24,rz=.34,wa=112,wb=14,lx=.10,ly=-.22,lz=.26,ln=50)),FA],[.05,.20,.18]))
CLIPS.append(aria('sa',[   # taglio largo in volo, gamba dietro distesa
 (0,dict(ry=.05,rz=.0,wa=180)),
 (.85,dict(bx=-6,by=-46,tx=-6,ty=-18,cx=-10,cy=-14,hx=4,hy=-8,rx=-.30,ry=.34,rz=-.22,wa=238,wb=24,re=30,lx=.0,ly=-.08,lz=.50,ln=22,Ry=.40,Rz=-.34,Rp=70,Ly=.44,Lz=.30)),
 (1.4,dict(bx=22,by=8,tx=12,ty=6,cx=8,cy=6,hx=-4,hy=0,rx=-.06,ry=.12,rz=.62,wa=118,wb=8,re=8,lx=.18,ly=-.18,lz=.02,ln=80)),
 (1.7,dict(bx=32,by=34,bz=-6,tx=18,ty=16,cx=12,cy=12,hx=-6,hy=4,rx=.16,ry=-.26,rz=.56,wa=52,wb=-16,lx=.30,ly=-.06,lz=-.30,ln=80,Ry=.30,Rz=.24,Rp=30,Ly=.34,Lz=-.40,Lp=80)),
 (2.0,dict(bx=34,by=42,rx=.26,ry=-.40,rz=.36,wa=14,wb=-28,lz=-.38,Rz=.28,Lz=-.46)),(2.4,dict(by=43,wa=4,rz=.30)),
 (3,dict(bx=16,by=8,bz=0,tx=10,ty=2,cx=6,cy=2,hx=0,rx=.02,ry=-.36,rz=.34,wa=70,wb=-4,lx=.12,ly=-.22,lz=.12,ln=50,Ry=.24,Rz=.0,Ly=.36,Lz=-.10,Lp=50)),FA],[.07,.11,.20]))
CLIPS.append(aria('ua',[   # taglio sopra la testa, corpo inarcato
 (0,dict(ry=-.40,rz=.1,wa=70)),
 (.85,dict(bx=16,by=-40,tx=14,ty=-14,cx=10,cy=-10,hx=-16,rx=-.26,ry=-.40,rz=-.24,wa=-46,wb=16,re=20,lx=.0,ly=-.20,lz=.42,ln=22,Ry=.40,Rz=-.02,Ly=.50,Lz=.18)),
 (1.35,dict(bx=-4,by=0,tx=-4,ty=2,cx=-6,cy=2,hx=-28,rx=-.06,ry=.14,rz=.62,wa=112,wb=8,re=6,lx=.16,ly=-.40,lz=.0,ln=80,Ry=.22,Rz=-.14,Ly=.34,Lz=-.02)),
 (1.7,dict(bx=-20,by=16,tx=-16,ty=6,cx=-18,cy=4,hx=-42,rx=.0,ry=.62,rz=.12,wa=196,wb=6,lx=.24,ly=-.44,lz=-.24,ln=80,Ry=.12,Rz=-.30,Rp=70,Ly=.22,Lz=-.20,Lp=70)),
 (2.0,dict(bx=-26,by=20,tx=-18,cx=-20,hx=-40,rx=-.04,ry=.46,rz=-.36,wa=250,wb=12,lz=-.30,Rz=-.36,Lz=-.26)),(2.4,dict(wa=258)),
 (3,dict(bx=-4,by=-6,tx=-2,ty=0,cx=-4,cy=0,hx=-8,rx=-.20,ry=.10,rz=-.02,wa=190,wb=14,lx=.10,ly=-.24,lz=.20,ln=50,Ry=.18,Rz=-.22,Rp=54,Ly=.36,Lz=.10,Lp=30)),FA],[.06,.14,.20]))
CLIPS.append(aria('da',[   # picchiata: spada in giu' a due mani, ginocchia raccolte; resta ferma finche' cade
 (0,dict(ry=.1,rz=.1,wa=150)),
 (.9,dict(bx=-10,by=-14,tx=-8,ty=-4,cx=-14,cy=-2,hx=20,hy=0,rx=.02,ry=.50,rz=.20,wa=30,wb=4,re=24,lx=-.16,ly=.46,lz=.22,ln=50,Ry=.52,Rz=.0,Rp=60,Ly=.60,Lz=.14,Lp=50)),
 (1.5,dict(bx=16,by=-8,tx=16,ty=-2,cx=12,cy=0,hx=26,rx=.14,ry=-.06,rz=.46,wa=6,wb=0,re=18,lx=-.20,ly=-.10,lz=.44,ln=22,Ry=.50,Rz=-.12,Rp=70,Ly=.62,Lz=.10,Lp=60)),
 (2.0,dict(bx=22,tx=18,cx=14,hx=22,rx=.15,ry=-.22,rz=.42,wa=3,lx=-.20,ly=-.26,lz=.40,ln=22,Ry=.54,Rz=-.20,Ly=.62,Lz=.06)),
 (2.6,dict(rx=.14,ry=-.24,rz=.40,wa=4)),
 (3,dict(GU,py=-.36,bx=20,by=-6,tx=20,ty=0,cx=14,hx=6,rx=.10,ry=-.34,rz=.42,wa=14,lx=-.16,ly=-.36,lz=.40,ln=22,Rz=-.30,Rp=40)),(4,GU)],[.06,.08,.20]))
# salto: la fase segue la velocita' verticale (0 spinta, 1 salita, 2 cima, 3 discesa, 4 caduta lunga)
CLIPS.append(Clip('aria',[
 (0,dict(AR,py=.05,bx=-4,by=-20,tx=-6,cx=-8,hx=-12,rx=-.22,ry=-.44,rz=-.06,wa=52,wb=18,lx=.10,ly=.08,lz=.44,ln=22,Ry=.0,Rz=-.22,Rp=66,Ly=.10,Lz=-.02,Lp=60)),
 (.7,dict(bx=6,tx=2,cx=-2,hx=-8,rx=-.24,ry=-.42,rz=-.02,wa=66,ly=.02,Ry=.16,Rz=-.32,Rp=72,Ly=.40,Lz=.22,Lp=26)),
 (1.4,dict(bx=14,tx=8,cx=3,hx=-2,ry=-.32,rz=.10,wa=110,ly=-.10,Ry=.34,Rz=-.28,Rp=66,Ly=.52,Lz=.24,Lp=16)),
 (2,dict(bx=10,by=-22,tx=6,cx=2,hx=4,rx=-.30,ry=-.12,rz=.08,wa=142,wb=22,lx=.14,ly=-.02,lz=.38,ln=22,Ry=.32,Rz=-.18,Rp=52,Ly=.42,Lz=.18,Lp=14)),
 (3,dict(bx=2,by=-24,tx=2,cx=-2,hx=12,rx=-.38,ry=.06,rz=-.06,wa=204,wb=26,lx=.24,ly=.08,lz=.32,ln=50,Ry=.12,Rz=-.20,Rp=28,Ly=.16,Lz=.20,Lp=-6)),
 (4,dict(bx=-6,tx=-4,cx=-8,hx=20,rx=-.44,ry=.18,rz=-.16,wa=228,wb=34,lx=.36,ly=.20,lz=.20,ln=50,Ry=.10,Rz=-.26,Rp=40,Ly=.20,Lz=.24,Lp=-4))],[1,1,1,1],33,terra=False))
CLIPS.append(Clip('balzo',[   # lo stesso, in corsa: falcata aperta
 (0,dict(AR,py=.05,bx=10,by=-16,tx=8,cx=2,hx=-10,rx=-.22,ry=-.34,rz=.12,wa=140,wb=16,lx=.04,ly=-.10,lz=.48,ln=22,Ry=.02,Rz=-.44,Rp=74,Ly=.42,Lz=.30,Lp=6)),
 (.8,dict(bx=16,tx=8,Ry=.20,Rz=-.58,Rp=88,Ly=.46,Lz=.42,Lp=-4,ry=-.30,rz=.10,wa=148)),
 (2,dict(bx=12,by=-20,tx=6,cx=0,hx=2,rx=-.32,ry=-.18,rz=.08,wa=160,wb=22,lx=.12,ly=-.06,lz=.42,ln=22,Ry=.28,Rz=-.50,Rp=82,Ly=.34,Lz=.46,Lp=-10)),
 (3,dict(bx=4,by=-22,tx=3,cx=-2,hx=10,rx=-.38,ry=-.04,rz=.02,wa=178,wb=28,lx=.24,ly=.04,lz=.34,ln=22,Ry=.24,Rz=-.40,Rp=66,Ly=.14,Lz=.40,Lp=-14)),
 (4,dict(bx=-4,tx=-4,cx=-8,hx=18,rx=-.44,ry=.12,rz=-.08,wa=204,wb=34,lx=.36,ly=.16,lz=.20,ln=50,Ry=.18,Rz=-.32,Rp=48,Ly=.18,Lz=.32,Lp=-8))],[1,1,1,1],33,terra=False))
CLIPS.append(Clip('capriola',[(0,dict(AR,py=0,bx=24,tx=24,cx=20,hx=40,by=0,ty=0,cy=0,rx=.0,ry=-.34,rz=.26,wa=60,wb=14,lx=-.04,ly=-.26,lz=.34,ln=22,Ry=.58,Rz=.10,Rp=30,Ly=.62,Lz=.14,Lp=30)),(1,dict(Ry=.56))],[.4],3,terra=False))
# atterraggio pesante: ginocchio quasi a terra, poi si rialza
CLIPS.append(Clip('atterra',[
 (0,dict(GU,py=-.16,bx=8,tx=8,hx=8,rx=-.34,ry=.02,rz=.12,wa=160,lx=.22,ly=-.02,lz=.34,ln=22)),
 (.28,dict(py=-.44,pz=-.02,bx=22,by=-30,tx=22,cx=14,hx=4,rx=-.30,ry=-.40,rz=.10,wa=64,wb=24,lx=.12,ly=-.40,lz=.36,ln=22,Rp=58,Rz=-.30,Rk=8,Lz=.26,Lk=10)),
 (.5,dict(py=-.41,bx=20,tx=20,ry=-.42,wa=70)),(1,GU)],[.34],16))
# ---------------- schivata: spinta dietro lo scudo, spada che resta indietro, poi frena
CLIPS.append(Clip('scatto',[
 (0,dict(GU,py=-.20,bx=14,by=-30,tx=14,cx=8,wa=112,rz=.08)),
 (.35,dict(py=-.30,pz=.10,bx=34,by=-40,bz=2,tx=20,ty=-10,cx=12,cy=-8,hx=-8,hy=-4,rx=-.16,ry=-.34,rz=-.14,wa=97,wb=6,re=30,lx=-.10,ly=.02,lz=.54,ln=22,Rz=-.52,Rp=72,Rt=30,Lz=.40,Lp=-6)),
 (1,dict(py=-.31,pz=.12,bx=36,by=-42,tx=20,rz=-.16,ry=-.33,wa=95,Rz=-.58,Rp=78,Lz=.44,Lp=-10)),
 (1.35,dict(py=-.26,pz=-.04,bx=4,by=-34,tx=6,cx=4,hx=4,rx=-.16,ry=-.38,rz=.06,wa=116,wb=10,lx=.0,ly=-.18,lz=.44,ln=22,Rz=-.34,Rp=34,Lz=.44,Lp=-18)),
 (2,GU)],[.17,.24],26))
CLIPS.append(Clip('scattoaria',[
 (0,dict(AR,bx=24,rz=.06,wa=118)),(.4,dict(bx=62,by=-30,bz=0,tx=14,cx=6,hx=-4,rx=-.16,ry=-.38,rz=-.02,wa=92,wb=6,lx=-.10,ly=.10,lz=.54,ln=22,Ry=.38,Rz=-.66,Rp=100,Ly=.56,Lz=-.34,Lp=90)),
 (1,dict(bx=66,Rz=-.70,Ry=.42)),(2,AR)],[.17,.24],20,terra=False))
# ---------------- colpito, da davanti e da dietro; frenata; dietrofront in corsa
CLIPS.append(Clip('colpito',[
 (0,GU),(.22,dict(py=-.12,pz=-.12,bx=-14,by=-44,bz=5,tx=-16,ty=-16,cx=-14,cy=-10,hx=-20,hy=-18,hz=6,rx=-.42,ry=-.10,rz=-.04,wa=196,wb=36,lx=.30,ly=-.10,lz=.22,ln=50,Rz=-.46,Rp=0,Lz=.18,Lp=-24)),
 (.5,dict(py=-.20,pz=-.10,bx=2,tx=4,cx=6,hx=8,hy=-6,rx=-.34,ry=-.36,rz=.02,wa=150,lx=.14,ly=-.24,lz=.28,ln=50,Rz=-.44,Lp=0)),(1,GU)],[.34],18))
CLIPS.append(Clip('colpitodietro',[
 (0,GU),(.22,dict(py=-.16,pz=.14,bx=22,by=0,bz=-4,tx=10,cx=-12,hx=-26,rx=-.34,ry=-.10,rz=-.30,wa=30,wb=40,lx=.34,ly=-.14,lz=-.16,ln=80,Rz=.10,Ry=.06,Rp=10,Lz=.24)),
 (.5,dict(py=-.24,pz=.10,bx=20,tx=16,cx=8,hx=6,rx=-.10,ry=-.40,rz=.24,wa=70,lx=.10,ly=-.34,lz=.24,ln=50,Rz=.30,Ry=0,Rp=0)),(1,GU)],[.34],18))
CLIPS.append(Clip('frenata',[
 (0,dict(GU,py=-.12,pz=.06,bx=14,tx=12,wa=148,rz=.16,ry=-.34,Rz=-.34,Rp=40,Lz=.30)),
 (.35,dict(py=-.24,pz=-.16,bx=-8,by=-38,bz=3,tx=-2,cx=2,hx=8,rx=-.18,ry=-.30,rz=.10,wa=162,wb=16,lx=.02,ly=-.12,lz=.46,ln=22,Rz=-.32,Rp=10,Lz=.36,Lp=-26)),
 (.62,dict(py=-.17,pz=-.05,bx=6,tx=8,cx=7,rx=-.14,ry=-.37,rz=.20,wa=124,Lp=0,Lz=.30)),(1,GU)],[.40],18))
CLIPS.append(Clip('sbanda',[(0,dict(GU,py=-.27,pz=-.20,bx=-20,by=-44,bz=4,tx=-4,cx=2,hx=10,hy=-20,rx=-.20,ry=-.30,rz=.08,wa=164,wb=18,lx=.10,ly=-.08,lz=.46,ln=22,Rz=-.30,Rp=8,Lz=.42,Lp=-24)),(1,dict(py=-.29))],[.2],3))
# ---------------- corsa: 0 = tocca il piede vicino. Il piede a terra scorre indietro alla velocita' vera
CO=dict(GU,px=0,py=-.085,pz=.02,bx=13,bz=0,tx=9,tz=0,cx=5,cz=0,hx=2,hy=0,hz=0,wb=10,wr=0,re=16,ln=50,le=10,Rx=-.075,Lx=.075,Rt=5,Lt=5,Rk=2,Lk=2)
# la lama lunga si porta davanti, dritta e vicina al corpo: dietro la schiena sbilancerebbe
CLIPS.append(ciclo('corsa',CO,[
 (0,dict(py=-.085,by=-15,bz=-3,ty=16,tz=3,cy=13,bx=12,rx=-.17,ry=-.34,rz=.22,wa=152,wb=12,re=18,lx=.02,ly=-.32,lz=.20,hx=1,px=.0)),
 (.12,dict(py=-.135,bx=15,hx=4,px=-.02,bz=3,tz=-4,wa=146)),
 (.25,dict(py=-.08,by=0,ty=0,cy=0,rx=-.18,ry=-.31,rz=.17,wa=153,lx=.02,ly=-.24,lz=.33)),
 (.40,dict(py=-.030,hx=-1,px=-.01,wa=158)),
 (.5,dict(py=-.085,by=15,bz=3,ty=-16,tz=-3,cy=-13,bx=12,rx=-.19,ry=-.30,rz=.10,wa=154,lx=-.02,ly=-.18,lz=.42,hx=1,px=.0)),
 (.62,dict(py=-.135,bx=15,hx=4,px=.02,bz=-3,tz=4,wa=147)),
 (.75,dict(py=-.08,by=0,ty=0,cy=0,rx=-.18,ry=-.33,rz=.17,wa=152,lx=.0,ly=-.26,lz=.31)),
 (.90,dict(py=-.030,hx=-1,px=.01,wa=157))],.382,.38,-.66,1.0,.324,36))
CLIPS.append(ciclo('camminata',dict(CO,bx=4,tx=4,cx=2,hx=1),[
 (0,dict(py=-.055,by=-9,bz=-1,ty=9,tz=1,cy=6,rx=-.17,ry=-.42,rz=.20,wa=140,lx=.03,ly=-.30,lz=.26,ln=50,px=0)),
 (.15,dict(py=-.070,bz=3,tz=-3,px=-.02)),(.32,dict(py=-.025)),
 (.5,dict(py=-.055,by=9,bz=1,ty=-9,tz=-1,cy=-6,rx=-.18,ry=-.44,rz=.13,wa=136,lx=.02,ly=-.27,lz=.34,ln=22,px=0)),
 (.65,dict(py=-.070,bz=-3,tz=3,px=.02)),(.82,dict(py=-.025))],.60,.36,-.36,.42,.72,36,stacco=44,cont=-18))
