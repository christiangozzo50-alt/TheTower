import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from equip import *
solo=sys.argv[1:]; D='/home/claude/t/www/eroi/'; tot=0
LIM={'elmo':4600,'fregio':4200,'corazza':7600,'guanti':5600}
for r,T in enumerate(TEMI):
    for v,t in enumerate(T):
        if solo and t not in solo: continue
        out=[]
        for k in ('elmo','fregio','corazza','guanti'):
            P=Pezzo('%s_%s'%(k,t)); 
            try:
                if k in('elmo','fregio'): elmo(t,P,Mod(k=='elmo'))
                elif k=='corazza': corazza(t,P)
                else: guanti(t,P)
            except Exception as e:
                import traceback; traceback.print_exc(); print('ERRORE',k,t); continue
            for i,(W,F,*_) in enumerate(P.p):
                if not np.isfinite(W).all(): print('NaN',k,t,i)
            pelle=k!='fregio'; ob=P.oggetto(tri=LIM[k]); j,nv,nt=esporta(ob,pelle,.10)
            n='%s%d_%d'%(k,r,v+1); json.dump(j if pelle else {'r':{'fregio%d_%d'%(r,v+1):j}},open(D+n+'-3.json','w')); s=os.path.getsize(D+n+'-3.json'); tot+=s; out.append('%s %d->%d %dKB'%(k,ob['tri'],nt,s//1024)); bpy.data.objects.remove(ob)
        print(r,t,' | '.join(out))
print(tot//1024,'KB')
