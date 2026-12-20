import json,subprocess,sys
C=lambda k:{0:{},5:dict(dmg=2,hp=2,spd=1),12:dict(dmg=4,hp=3,spd=2,crit=2,armor=1),18:dict(dmg=5,hp=4,spd=3,crit=3,armor=3),22:dict(dmg=5,hp=5,spd=3,crit=3,armor=3,steal=2,reach=1)}[k]
T1=[(2,3,0,0),(11,15,1,5),(31,40,2,12),(61,60,3,18),(96,75,4,22)]
T2=[(101,75,0,0),(107,75,1,5),(121,78,2,12),(151,80,3,18),(181,80,4,22),(197,80,5,22)]
sc=sys.argv[1]; L=[]
if sc=='a': L=[dict(nome='T1',c='cavaliere',f=f,lv=l,r=r,carte=C(k),n=2) for f,l,r,k in T1]
if sc=='b': L=[dict(nome='T2',c='cavaliere',f=f,lv=l,r=r,carte=C(k),n=2) for f,l,r,k in T2]
if sc=='g': L=[dict(nome='GUARD T1',c='cavaliere',f=f,lv=l,r=r,carte=C(k),n=1) for f,l,r,k in [(10,12,1,5),(50,55,3,12),(95,75,4,22)]]+[dict(nome='GUARD T2',c='cavaliere',f=f,lv=l,r=r,carte=C(k),n=1) for f,l,r,k in [(110,75,1,5),(150,80,3,18),(190,80,4,22)]]
if sc=='c': L=[dict(nome='T2 nuovo',c='cavaliere',ferro=1,f=f,lv=l,r=r,carte=C(k),n=2) for f,l,r,k in [(101,1,0,0),(107,10,1,5),(121,30,2,12)]]+[dict(nome=n,c=n,f=101,lv=75,r=0,n=2) for n in ('samurai','mago')]+[dict(nome='mago',c='mago',f=96,lv=75,r=4,carte=C(22),n=2)]
p=subprocess.run(['node','bot.mjs',json.dumps(L)],capture_output=True,text=True,env=dict(__import__('os').environ,N=__import__('os').environ.get('N','1')),timeout=580); print(p.stdout[-6000:],p.stderr[-500:])
