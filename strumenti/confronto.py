import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
C={0:{},2:dict(dmg=1,hp=1),5:dict(dmg=2,hp=2,spd=1),12:dict(dmg=4,hp=3,spd=2,crit=2,armor=1),18:dict(dmg=5,hp=4,spd=3,crit=3,armor=3),22:dict(dmg=5,hp=5,spd=3,crit=3,armor=3,steal=2,reach=1)}
def q(n,c,f,l,r,k,N=3,**x): return dict(nome=n,c=c,f=f,lv=l,r=r,carte=C[k],n=N,**x)
A=[q('T1','cavaliere',1,1,-1,0),q('T1','cavaliere',6,5,0,2),q('T1','cavaliere',11,12,1,5),q('T1','cavaliere',21,28,2,5),q('T1','cavaliere',36,45,2,12),q('T1','cavaliere',56,60,3,18),q('T1','cavaliere',96,75,4,22)]
B=[q('T2 lv1','cavaliere',101,1,0,0,ferro=1),q('T2 lv75','cavaliere',101,75,0,0),q('T2 lv75','cavaliere',106,75,0,2),q('T2 lv75','cavaliere',111,75,1,5),q('T2 lv76','cavaliere',121,76,2,5),q('T2 lv78','cavaliere',136,78,2,12),q('T2 lv80','cavaliere',156,80,3,18),q('T2 lv80','cavaliere',196,80,5,22)]
def go(L):
    p=subprocess.run(['node','bot.mjs',json.dumps(L)],capture_output=True,text=True,env=dict(os.environ,N=os.environ.get('N','2')),timeout=580); return p.stdout+p.stderr[-600:]
P=[(6,5,0,2),(11,12,1,5),(21,28,2,5),(36,45,2,12),(56,60,3,18),(76,72,4,18),(96,75,4,22)]
M=[q('T1',c,f,l,r,k) for c in ('cavaliere',) for f,l,r,k in P]
N2=[q('T2',c,f+100,max(l,75),r,k) for c in ('cavaliere',) for f,l,r,k in P]
T=[q(n,c,f,78,4,22,N=2) for c in ('cavaliere','samurai','mago') for n,f in (('T1',97),('T2',197))]
F=[q(n+' stessi mostri',c,f,78,4,22,N=2,solo=1) for c in ('cavaliere','samurai','mago') for n,f in (('T1',97),('T2',197))]
G=[q('GUARD T1','cavaliere',10,12,1,5,N=1),q('GUARD T2','cavaliere',110,75,1,5,N=1),q('GUARD T2 lv1','cavaliere',110,10,0,5,N=1,ferro=1),q('GUARD T1','cavaliere',5,5,0,2,N=1)]
s=sys.argv[1]; L={'f':F,'g':G,'a':A,'b':B,'ab':A+B,'m':M,'n':N2,'t':T}[s]
with ThreadPoolExecutor(2) as e: 
    for o in e.map(go,[L[::2],L[1::2]]): print(o)
