"""Guardia scheletro: lancia nella destra, scudo nella sinistra. Ossa secche: scatti, tremori, niente muscoli."""
from motore import Clip,ciclo
L=2.4
GU=dict(px=0,py=-.13,pz=-.02,bx=8,by=-30,bz=3,tx=14,ty=-8,tz=-3,cx=12,cy=-6,cz=0,hx=8,hy=-4,hz=5,
        rx=-.16,ry=-.34,rz=.06,wa=98,wb=5,wr=0,re=34,lx=-.06,ly=-.12,lz=.38,ln=20,le=20,
        Rx=-.14,Ry=0,Rz=-.26,Rp=8,Rt=48,Rk=10,Lx=.10,Ly=0,Lz=.24,Lp=0,Lt=2,Lk=-4)
CLIPS=[]
CLIPS.append(Clip('guardia',[(0,GU),(.10,dict(hz=-7,hy=-10)),(.16,dict(hz=-7,hy=-10,ry=-.35)),(.36,dict(py=-.155,tx=17,cx=14,wa=95,ly=-.14)),(.46,dict(hz=-6,hy=-9,hx=10)),(.51,dict(hz=9,hy=6,hx=3)),(.70,dict(hz=9,hy=5,py=-.12,tx=12,cx=10,wa=101,ry=-.325,ly=-.10)),(.78,dict(hz=10,tz=-5)),(.83,dict(hz=3,tz=-1))],[1.9],46,ciclo=True,lama=L))
CLIPS.append(ciclo('passo',dict(GU,bx=8,tx=16,cx=12,wa=96,rz=.10,Rx=-.10,Lx=.10,Rt=18,Lt=6),[
 (0,dict(py=-.10,by=-14,bz=-5,ty=8,tz=7,cy=6,hz=-6,hx=6,rz=.14,ry=-.33,lz=.34,ly=-.12,px=.01)),(.10,dict(py=-.155,hx=11,wa=93)),(.30,dict(py=-.085,bz=2,tz=-2,hz=4)),
 (.5,dict(py=-.095,by=2,bz=5,ty=-10,tz=-8,cy=-8,hz=7,hx=6,rz=.02,ry=-.36,lz=.42,ly=-.09,px=-.01)),(.60,dict(py=-.15,hx=11,wa=99)),(.80,dict(py=-.08,bz=-1,tz=2,hz=-2))],.53,.42,-.44,.55,.55,34,lama=L,stacco=48))
CLIPS.append(Clip('stoccata',[
 (0,GU),
 (.30,dict(py=-.20,pz=-.10,bx=4,by=-52,bz=5,tx=6,ty=-18,cx=2,cy=-14,hx=6,hy=-8,hz=-8,rx=-.14,ry=-.20,rz=-.22,wa=93,wb=4,re=60,lx=-.08,ly=-.04,lz=.46,ln=8,Rz=-.32,Rp=2,Rk=16,Lz=.26,Lp=-8)),
 (.72,dict(py=-.27,pz=-.17,bx=6,by=-66,tx=8,ty=-22,cx=4,cy=-18,hx=2,hz=-12,rx=-.12,ry=-.12,rz=-.34,wa=91,wb=3,re=70,lz=.50,Rz=-.34,Lz=.22,Lp=-18)),
 (.86,dict(by=-67,pz=-.175,hz=-6)),(.94,dict(by=-68,pz=-.18,hz=-13)),
 (1.0,dict(by=-66,pz=-.15,rz=-.32,Rp=30)),
 (1.13,dict(py=-.24,pz=.14,bx=20,by=10,bz=-3,tx=16,ty=10,cx=12,cy=10,hx=0,hy=0,hz=4,rx=.0,ry=-.02,rz=.50,wa=90,wb=1,re=20,lx=.16,ly=-.22,lz=.0,ln=60,Rz=.30,Ry=.09,Rp=-10,Rt=14,Lp=30,Lz=.08)),
 (1.26,dict(py=-.33,pz=.30,bx=30,by=36,bz=-6,tx=20,ty=18,cx=16,cy=14,hx=-14,hy=4,rx=.08,ry=-.02,rz=.655,wa=89,wb=-3,re=6,lx=.28,ly=-.16,lz=-.38,ln=88,Rx=-.10,Rz=.66,Ry=0,Rp=0,Rt=4,Rk=4,Lz=-.10,Lp=54)),
 (1.55,dict(py=-.34,pz=.33,by=40,rz=.655,wa=87,lz=-.42,hx=-10,hz=8)),(2.0,dict(py=-.33,pz=.31,by=36,rz=.62,wa=84,hz=0)),
 (2.22,dict(py=-.30,pz=.24,bx=26,by=26,tx=24,cx=20,hx=20,hz=-10,ry=-.26,rz=.52,wa=76,lx=.18,ly=-.40,lz=.0,ln=60,Rz=.62)),
 (2.5,dict(py=-.20,pz=.10,bx=12,by=0,tx=16,ty=0,cx=14,cy=0,hx=14,hz=-4,rx=-.08,ry=-.36,rz=.28,wa=88,wb=4,re=24,lx=.02,ly=-.24,lz=.26,ln=30,Rz=.30,Ry=.08,Rp=12,Rt=20,Lz=.06,Lp=20)),
 (2.72,dict(py=-.14,pz=.0,by=-20,Rz=-.10,Ry=.05,Rp=18,Rt=40,Lz=.20,Lp=0)),(3,GU)],[.5,.28,.6],66,lama=L))
CLIPS.append(Clip('colpito',[(0,dict(GU,py=-.10)),(.16,dict(py=-.10,pz=-.14,bx=-18,by=-50,bz=8,tx=-22,ty=-20,cx=-20,cy=-14,hx=-34,hy=-26,hz=20,rx=-.40,ry=-.06,rz=.10,wa=138,wb=30,lx=.40,ly=.04,lz=.20,ln=60,Rz=-.46,Lz=.16,Lp=-30)),
 (.34,dict(hz=-14,hx=-10,tx=-8,cx=-6)),(.6,dict(py=-.20,pz=-.08,bx=8,tx=12,cx=14,hx=16,hz=8,by=-38,rx=-.24,ry=-.34,rz=.04,wa=108,wb=12,lx=.10,ly=-.20,lz=.32,Lp=0,Rz=-.42)),(.8,dict(hz=-3)),(1,GU)],[.36],22,lama=L))
CLIPS.append(Clip('colpitodietro',[(0,GU),(.18,dict(py=-.17,pz=.14,bx=26,by=-6,bz=-6,tx=8,cx=-18,hx=-40,hz=-16,rx=-.38,ry=.0,rz=-.22,wa=70,wb=36,lx=.40,ly=.0,lz=-.10,ln=88,Rz=.06,Ry=.06,Rp=20,Lz=.24)),
 (.55,dict(py=-.24,pz=.08,bx=18,tx=20,cx=16,hx=16,hz=8,rx=-.16,ry=-.36,rz=.14,wa=88,wb=8,lx=.08,ly=-.30,lz=.28,ln=30,Rz=.20,Ry=0,Rp=0)),(1,GU)],[.36],22,lama=L))
CLIPS.append(Clip('aria',[   # sbalzato: le ossa vanno ognuna per conto suo
 (0,dict(GU,py=0,pz=0,bx=-26,by=-30,bz=8,tx=-20,cx=-16,hx=-34,hy=-10,hz=14,rx=-.44,ry=.20,rz=.06,wa=170,wb=34,lx=.42,ly=.30,lz=.10,ln=60,Rx=-.16,Ry=.30,Rz=.26,Rp=20,Lx=.18,Ly=.20,Lz=.34,Lp=-10)),
 (.25,dict(bz=-4,hx=-22,hz=-12,ry=.34,rz=-.06,wa=196,ly=.16,lz=.24,Ry=.22,Rz=.36,Ly=.36,Lz=.16)),(.5,dict(bz=-8,tx=-26,hx=-38,hz=-16,rx=-.40,ry=.26,rz=-.16,wa=206,lx=.36,ly=.08,lz=.28,Ry=.34,Rz=.18,Ly=.24,Lz=.36,Rp=40)),(.75,dict(bz=2,hx=-20,hz=6,ry=.10,rz=.02,wa=184,ly=.24,Ry=.42,Rz=.10,Ly=.16))],[.62],24,ciclo=True,terra=False))
CLIPS.append(Clip('stordito',[(0,dict(GU,py=-.17,bx=12,by=-14,bz=5,tx=18,tz=5,cx=16,hx=30,hz=16,rx=-.18,ry=-.54,rz=.12,wa=70,wb=8,lx=.10,ly=-.52,lz=.18,ln=60,px=.03)),(.25,dict(hx=36,hz=0,px=0,py=-.20,wa=66)),(.5,dict(bz=-5,tz=-6,hx=28,hz=-18,px=-.03,py=-.16,ry=-.55,wa=72,ly=-.55)),(.75,dict(hx=35,hz=0,px=0,py=-.20,wa=66))],[1.3],36,ciclo=True,lama=L))
