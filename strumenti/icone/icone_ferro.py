"""Icone della Torre di Ferro, disegnate a pixel su una griglia 64x64 come quella della prima torre. python3 icone_ferro.py <cartella>"""
import sys,math,random
from PIL import Image
N=64
def mix(a,b,t): t=max(0,min(1,t)); return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
class Q:
    def __init__(s): s.im=Image.new('RGB',(N,N)); s.p=s.im.load()
    def px(s,x,y,c):
        if 0<=x<N and 0<=y<N: s.p[int(x),int(y)]=c
    def r(s,x0,y0,x1,y1,c):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): s.px(x,y,c)
    def cielo(s,alto,basso,luce,cx,cy,raggio):
        for y in range(N):
            for x in range(N):
                d=max(0,1-math.hypot((x-cx)*.95,y-cy)/raggio); s.px(x,y,mix(mix(alto,basso,(y//3*3)/N),luce,(int(d*9)/9)**1.5*.8))
    def stelle(s,seme,n,evita=lambda x,y:False):
        R=random.Random(seme)
        for _ in range(n):
            x,y=R.randrange(1,63),R.randrange(1,26)
            if not evita(x,y): s.px(x,y,R.choice([(255,240,214),(150,130,150),(120,104,130)]))
    def braci(s,seme,n):
        R=random.Random(seme)
        for _ in range(n):
            x=R.choice([R.randrange(2,15),R.randrange(48,62)]); s.px(x,R.randrange(34,59),R.choice([(255,179,71),(240,110,40),(255,210,120)]))
    def terra(s,c=(26,18,16)):
        s.r(0,60,63,63,c)
        for x in range(0,64,3): s.px(x,60,mix(c,(90,60,40),.45))
    def disco(s,cx,cy,r,c,dentro=0):
        for y in range(N):
            for x in range(N):
                d=math.hypot(x+.5-cx,y+.5-cy)
                if dentro<=d<r: s.px(x,y,c(x,y) if callable(c) else c)
    def ruota(s,cx,cy,r,denti,c,ch,cs,foro,razze=6,giro=0,bordo=.72):
        """ingranaggio con razze, luce in alto a sinistra"""
        for y in range(N):
            for x in range(N):
                dx,dy=x+.5-cx,y+.5-cy; d=math.hypot(dx,dy); a=math.atan2(dy,dx)+giro; e=r+(r*.16 if math.cos(a*denti)>0 else -.2)
                if d>=e: continue
                sh=ch if dx+dy<-d*.55 else cs if dx+dy>d*.75 else c
                if d>r*bordo or d<r*.30: 
                    if d>foro: s.px(x,y,sh if d>r*bordo else c)
                elif razze and abs(math.sin(a*razze/2))*d<r*.09+.35: s.px(x,y,c)
    def fumo(s,pti,c1,c2):
        for x,y,r in pti: s.disco(x,y,r,c2)
        for x,y,r in pti: s.disco(x-.7,y-.8,r-1,c1)
    def finestra(s,x,y,h=4):
        s.r(x-1,y-1,x+2,y+h,(44,34,36)); s.r(x,y,x+1,y+h-1,(255,166,58)); s.px(x,y,(255,232,170)); s.px(x+1,y,(255,206,120))
def mattoni(q,x0,x1,y0,y1,b=(120,62,44),cx=32):
    """muro: luce a destra come nell'icona della prima torre"""
    for y in range(y0,y1+1):
        a,c=x0(y),x1(y)
        for x in range(a,c+1):
            k=b if x>=cx else mix(b,(40,20,24),.30)
            if (y-y0)%3==2 or (x+((y-y0)//3%2)*3)%6==0: k=mix(k,(36,18,22),.34)
            if x==c: k=mix(b,(255,170,110),.35)
            if x<=a+1: k=mix(k,(24,12,18),.5)
            q.px(x,y,k)
FE=(70,76,88);FE_H=(124,132,146);FE_S=(40,44,54)
def fascia(q,a,c,y,riv=4):
    q.r(a-1,y,c+1,y+2,FE); q.r(a-1,y,c+1,y,FE_H); q.r(a-1,y+2,c+1,y+2,FE_S)
    for x in range(a+1,c,riv): q.px(x,y+1,(214,160,78))
def portone(q,cx=32,y=48):
    q.r(cx-5,y,cx+4,59,FE); q.r(cx-4,y-1,cx+3,y-1,FE_H); q.r(cx-5,y,cx-5,59,FE_H); q.r(cx-3,y+2,cx+2,59,(60,22,12)); q.r(cx-2,y+4,cx+1,59,(255,166,58)); q.r(cx-1,y+6,cx,59,(255,222,140))
    for yy in (y+1,y+5,y+9): q.px(cx-4,yy,(214,160,78)); q.px(cx+3,yy,(214,160,78))
def ciminiera(q,x,y0,y1,w=4):
    for y in range(y0,y1+1):
        for i in range(w): q.px(x+i,y,FE_S if i==0 else FE if i<w-1 else FE_H)
    q.r(x-1,y0,x+w,y0+1,(214,160,78)); q.r(x-1,y0+1,x+w,y0+1,(150,100,46)); 
def opz_a():
    """A: la stessa torre, rifatta in mattoni e ferro, con le ciminiere al posto dei merli"""
    q=Q(); q.cielo((22,14,26),(58,26,28),(214,92,36),32,60,44); q.stelle(5,16)
    q.fumo([(26,9,3.2),(22,6,4.2),(16,4,4.6),(9,2,4.6),(41,7,3),(46,4,4),(53,2,4.6),(60,1,5)],(116,96,98),(82,66,74))
    q.ruota(50.5,33,10.5,11,(176,116,50),(230,174,92),(112,66,34),2,0,.2)
    for k in range(8): d=3+k; [q.px(int(50+sx*d*ax+.0),int(33+sy*d*ay),(176,116,50)) for sx,sy,ax,ay in ((1,0,1,0),(-1,0,1,0),(0,1,0,1),(0,-1,0,1)) if d<9]
    ciminiera(q,24,10,20); ciminiera(q,29,14,20,3); ciminiera(q,37,9,20,5)
    x0=lambda y:24-(y-20)//6; x1=lambda y:40+(y-20)//6; mattoni(q,x0,x1,18,59)
    q.r(21,17,42,20,FE); q.r(21,17,42,17,FE_H); q.r(21,20,42,20,FE_S); [q.px(x,18,(214,160,78)) for x in range(22,42,3)]
    for y in (31,42): fascia(q,x0(y),x1(y),y)
    for y in (24,36): [q.finestra(x,y) for x in (27,35)]
    portone(q,32,49); q.terra(); q.braci(3,15); return q.im
def opz_b():
    """B: torre dell'orologio di ferro, quadrante acceso e guglia"""
    q=Q(); q.cielo((12,18,30),(44,30,42),(240,150,60),32,20,34); q.stelle(9,14,lambda x,y:18<x<46)
    q.fumo([(10,20,3.4),(6,16,4.4),(1,12,5),(55,24,3.2),(59,19,4.2),(63,14,5)],(92,86,104),(64,58,78))
    ciminiera(q,8,24,59,5); ciminiera(q,52,28,59,5)
    x0=lambda y:23-(y-30)//7; x1=lambda y:40+(y-30)//7
    for y in range(30,60):
        a,c=x0(y),x1(y)
        for x in range(a,c+1): q.px(x,y,mix((58,62,76),(30,30,42),.5 if x<32 else .1))
        q.px(a,y,FE_S); q.px(c,y,FE_H); q.px(a+1,y,FE); q.px(c-1,y,FE)
    for k in range(3):
        y=32+k*9
        for i in range(8): a,c=x0(y+i),x1(y+i); w=c-a-2; q.px(a+1+round(w*i/7),y+i,FE_H); q.px(c-1-round(w*i/7),y+i,FE)
        fascia(q,x0(y+8),x1(y+8),y+7,3)
    for y in (35,44): q.r(30,y,33,y+4,(44,34,36)); q.r(31,y,32,y+3,(255,166,58)); q.px(31,y,(255,232,170))
    # guglia
    for y in range(1,9): w=(y)//2+1; q.r(32-w,y,31+w,y,FE); q.px(31+w,y,FE_H); q.px(32-w,y,FE_S)
    q.r(31,0,32,1,(214,160,78)); q.r(20,9,43,30,FE); q.r(20,9,43,9,FE_H); q.r(20,30,43,30,FE_S); q.r(43,10,43,29,FE_H); q.r(20,10,20,29,FE_S)
    for x in (21,42):
        for y in range(11,30,3): q.px(x,y,(214,160,78))
    q.disco(32,20,10,(176,116,50)); q.disco(32,20,8.8,lambda x,y:mix((255,214,128),(255,158,58),math.hypot(x-31,y-18)/10))
    for k in range(12): a=k*math.pi/6; q.px(int(32+math.sin(a)*7.4),int(20-math.cos(a)*7.4),(90,40,20))
    for i in range(6): q.px(31,20-i,(60,26,18)); q.px(32,20-i,(60,26,18))
    for i in range(5): q.px(32+i,20+i//2,(60,26,18))
    portone(q,32,50); q.terra(); q.braci(4,13); return q.im
def opz_c():
    """C: l'ingranaggio gigante come un sole, la torre davanti con la fornace accesa"""
    q=Q(); q.cielo((30,12,18),(86,30,22),(255,128,40),32,32,46); q.ruota(32,30,25.5,14,(188,122,50),(246,190,100),(124,70,34),0,8,.1,.76)
    q.disco(32,30,8.5,(124,70,34))
    q.fumo([(21,8,3),(17,5,4),(11,3,4.4),(43,6,3),(48,3,4),(54,2,4.4)],(72,50,56),(48,32,42))
    ciminiera(q,20,11,28,4); ciminiera(q,40,9,28,4)
    b=(62,66,80)
    x0=lambda y:23-(y-18)//7 if y<46 else 17; x1=lambda y:40+(y-18)//7 if y<46 else 46
    for y in range(18,60):
        a,c=x0(y),x1(y)
        for x in range(a,c+1):
            k=b if x>=32 else mix(b,(22,20,34),.35)
            if (y-18)%7==6: k=mix(k,(16,14,24),.5)
            if x==c: k=FE_H
            if x<=a+1: k=mix(k,(14,12,20),.55)
            q.px(x,y,k)
        if (y-18)%7==3: [q.px(x,y,(214,160,78)) for x in (a+3,c-2)]
    q.r(20,15,43,18,FE); q.r(20,15,43,15,FE_H); q.r(20,18,43,18,FE_S); [q.r(x,12,x+2,14,FE) for x in (25,30,36)]; [q.r(x,12,x+2,12,FE_H) for x in (25,30,36)]
    for y in (22,31): [q.finestra(x,y,5) for x in (27,35)]
    # fornace
    q.disco(32,50,9.6,FE); q.disco(32,50,9.6,FE_H,8.8); q.disco(32,50,7.4,lambda x,y:mix((255,236,170),(240,96,28),math.hypot(x-32,y-53)/8.5))
    for k in range(10): a=k*math.pi/5; q.px(int(32+math.sin(a)*8.3),int(50-math.cos(a)*8.3),(214,160,78))
    for x in (27,31,35): q.r(x,43,x,57,(60,26,20))
    q.terra(); q.r(24,60,40,60,(150,70,30)); q.braci(8,14); return q.im
def icone_gioco(dove):
    """i tre file che usa il gioco (icona scelta: A)"""
    b=opz_a().resize((512,512),Image.NEAREST); b.save(dove+'/icon-ferro-512.png')
    for n in (192,180): b.resize((n,n),Image.LANCZOS).save(f'{dove}/icon-ferro-{n}.png')
if __name__=='__main__' and len(sys.argv)>2: icone_gioco(sys.argv[2]); sys.exit()
if __name__=='__main__':
    D=sys.argv[1]; L=[opz_a(),opz_b(),opz_c()]
    for n,i in zip('abc',L): i.resize((512,512),Image.NEAREST).save(f'{D}/opz_{n}.png')
    from PIL import ImageDraw,ImageFont
    V=[Image.open(__import__('os').path.abspath(__file__).rsplit('/strumenti',1)[0]+'/icon-512.png').convert('RGB').resize((64,64),Image.NEAREST)]+L
    F=Image.new('RGB',(4*440+40,640),(18,16,22)); d=ImageDraw.Draw(F); f=ImageFont.load_default(34)
    for k,(i,t) in enumerate(zip(V,('Adesso','A','B','C'))):
        x=40+k*440; m=Image.new('L',(384,384),0); ImageDraw.Draw(m).rounded_rectangle((0,0,383,383),84,fill=255); F.paste(i.resize((384,384),Image.NEAREST),(x,30),m); m2=m.resize((96,96)); F.paste(i.resize((96,96),Image.LANCZOS),(x+144,500),m2); d.text((x+192,455),t,font=f,fill=(255,210,122),anchor='mm')
    F.save(f'{D}/Icone Torre di Ferro.png')
