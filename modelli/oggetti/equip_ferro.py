"""Equipaggiamento della Torre di Ferro: stessi attrezzi e stessi punti d'appoggio di equip.py.
python3 equip_ferro.py <cartella> [temi…]  → elmo/fregio/corazza/guanti<rarità>_<n>-3.json (n da 11 in su)"""
import sys,os,types,pickle,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
# la mano dei guanti viene dai modelli del gioco: qui si legge dal pacchetto dei corpi
_C=pickle.load(open(os.environ.get('CORPI','/home/claude/cl/corpi.pkl'),'rb'))
def _load(n):
    import numpy as np; from lib import SI
    c=_C[n]; v=c['v']; b=c['b']['bacino'][0]; S=np.zeros(len(v),int); I=c['t'][:,:3]
    for t,m in zip(I,c['m']): S[t]=SI[c['mats'][m][0]]
    return dict(P=np.c_[v[:,0]-b[0],v[:,2],-(v[:,1]-b[1])],I=I,S=S)
sys.modules['leggi']=types.SimpleNamespace(load=_load)
import equip; from equip import *
def oblo_(r=1.,vetro='gemma',b='oro'):
    P=Pezzo('o'); P.add(tornio([(.98*r,-.2*r),(1.2*r,-.1*r),(1.2*r,.25*r),(.92*r,.34*r),(.86*r,.1*r)],20,asse='z',tappi=False),b); P.add(tornio([(.92*r,.10*r),(.6*r,.26*r),(.004,.34*r)],16,asse='z',tappi=False),vetro,ol=False); return P
def occhialoni(P,M,y=.012,r=.034,vetro='gemma',a=.34):
    for s in (-1,1): metti(P,oblo_(),base(M.n(s*a)),M.p(s*a,y,.012),r*M.k,M.osso)
    P.add(tubo([M.p(q,y,.008) for q in np.linspace(a*1.9,TAU-a*1.9,28)],[.011*M.k],6,28,flat=.5,su=(0,1,0)),'cuoio2',osso=M.osso); P.add(tubo([M.p(-a*.5,y,.02),M.p(0,y+.004,.026),M.p(a*.5,y,.02)],[.007*M.k],6,6),'oro',osso=M.osso)
def rocchetto(slot='stoffa',n=16):
    P=Pezzo('r'); P.add(tornio([(1.0,-1.5),(1.08,-1.42),(1.0,-1.2),(.45,-1.15),(.45,1.15),(1.0,1.2),(1.08,1.42),(1.0,1.5)],n),'cuoio'); P.add(tornio([(.45,-1.1),(.92,-.95),(.98,0),(.92,.95),(.45,1.1)],n,tappi=False),slot)
    for k in range(5): P.add(toro((0,-.76+k*.38,0),.97,.07,'y',n,4),slot,ol=False)
    return P
def clessidra_():
    P=Pezzo('c'); 
    for sg in (1,-1): P.add(piastra([(0,0),(.62,1.*sg),(-.62,1.*sg)][::sg],.16,.03,'xy'),'gemma',ol=False)
    return P
def manometro_():
    P=Pezzo('m'); P.add(tornio([(1,0),(1.12,.12),(1.05,.36),(.9,.30)],18,asse='z',tappi=False),'oro'); P.add(tornio([(.95,.18),(.003,.22)],16,asse='z',tappi=False),'lana',ol=False); P.add(tubo([(0,0,.30),(.45,.55,.30)],[.10,.02],5),'stoffa',ol=False); return P
def chiave_():
    P=Pezzo('k'); P.add(piastra([(-.16,-1.),(.16,-1.),(.14,.55),(-.14,.55)],.16,.03,'xy'),'acciaio'); P.add(piastra([(-.36,.5),(.36,.5),(.46,.82),(.34,1.15),(.14,1.15),(.14,.82),(-.14,.82),(-.14,1.15),(-.34,1.15),(-.46,.82)],.20,.03,'xy'),'acciaio'); return P
# ---------------------------------------------------------------- testa
def elmo(t,P,M):
    e=M.e
    if t=='operaio':
        if e:
            calotta(P,'corto','stoffa2',None,lambda a,u,y:.012+.030*math.sin(u*PI*.95)*(.7+.3*math.cos(a)),nr=12); P.add(tubo([sul(q,1.838,.012)[0] for q in np.linspace(-PI,PI,36,endpoint=False)],[.012],7,chiuso=True,k=36),'cuoio',osso=3)
            W,F=sfera((0,0,0),(.098,.013,.078),16,7); P.add(muovi((W,F),euler(.34),(0,1.838,.185)),'stoffa2',osso=3); P.add(sfera((0,1.990,TC[2]),.013,8,6),'cuoio',osso=3)
            for k in range(4): a=PI/4+k*PI/2; P.add(tubo([sul(a,y,.030 if .3<(y-1.84)/.14<.95 else .016)[0] for y in np.linspace(1.85,1.968,8)],[.0035],5,10),'cuoio',ol=False,osso=3)
        else: cerchio(P,'cuoio','cuoio2',.016)
        occhialoni(P,M,.028 if e else .0,.030)
    elif t=='caldaia':
        if e:
            calotta(P,'aperto','acciaio','oro',lambda a,u,y:.006+.006*sm(u,.80,.86)); costola(P,'oro',r=.012); costola(P,'oro',PI/2,-PI/2,r=.012); borchie(P,np.linspace(-1.5,1.5,9),1.845,.009,'oro'); borchie(P,np.linspace(PI-1.4,PI+1.4,7),1.80,.009,'oro')
            for s in (-1,1): P.add(tubo([(s*.085,1.915,-.10),(s*.105,1.99,-.13),(s*.105,2.06,-.13)],[.022,.024,.027],10,10),'acciaio2',osso=3); P.add(toro((s*.105,2.055,-.13),.027,.007,'y',14,5),'oro',osso=3); P.add(sfera((s*.105,2.058,-.13),(.020,.008,.020),8,5),'gemma',ol=False,osso=3)
        else: 
            cerchio(P,'acciaio','oro',.020); [P.add(sfera(M.p(a,0,.012),.010,8,5),'oro',ol=False) for a in np.linspace(.9,TAU-.9,11)]
            for s in (-1,1): P.add(tubo([M.p(s*2.3,0,.01),M.p(s*2.3,.05,.03),M.p(s*2.3,.12,.03)],[.016,.018,.021],9,9),'acciaio2')
        occhialoni(P,M,.016 if e else .0,.036)
    elif t=='filanda':
        if e:
            calotta(P,'celata','acciaio','oro',lambda a,u,y:.005+.006*abs(math.sin(a*11))*sm(u,.12,.4)); 
        else: cerchio(P,'acciaio','oro',.018)
        # pettine di spilli dietro e fili incrociati
        for i in range(9): 
            a=PI+lerp(-1.0,1.0,i/8); h=(.20-.05*abs(i-4)*.5)*M.k; p=M.p(a,.055 if e else .0,.002); d=M.n(a)*.45+V3(0,1,0); d/=np.linalg.norm(d); P.add(tubo([p,p+d*h],[.0062*M.k,.002],5),'acciaio2',osso=M.osso); P.add(sfera(p+d*h,.011*M.k,8,5),'gemma' if i%2==0 else 'oro',ol=False,osso=M.osso)
        for s in (-1,1): metti(P,rocchetto('stoffa'),base(M.n(s*PI/2))@euler(0,0,s*.35),M.p(s*PI/2,.010 if e else 0,.030*M.k),.030*M.k,M.osso)
        P.add(tubo([M.p(PI/2,.02,.045),M.p(1.0,.050,.02),M.p(0,.030,.016),M.p(-1.0,.050,.02),M.p(-PI/2,.02,.045)],[.0055*M.k],5,26),'stoffa',osso=M.osso,ol=False)
        gem(P,M,0,.020 if e else 0,.021)
# ---------------------------------------------------------------- busto
def corazza(t,P):
    if t=='operaio':
        guscio(P,'cuoio',lambda a,y,u:.006+.004*math.sin(a*6+y*8)*(1-u),bordo='cuoio2',scollo=1.43,ncol=52); cintura(P,'cuoio2','oro')
        for s in (-1,1): striscia(P,[(s*.42,1.42),(s*.62,1.50),(s*1.2,1.555)],.013,'cuoio2',.012); striscia(P,[(s*1.2,1.555),(s*2.2,1.48),(s*2.75,1.25),(s*2.9,1.09)],.013,'cuoio2',.012); P.add(muovi(tornio([(.016,0),(.018,.006),(.010,.010)],10,asse='z'),base(nb(s*.42,1.42)),sulb(s*.42,1.42,.018)),'oro',osso=osso_busto)
        # tasca con gli attrezzi
        Q=Pezzo('t'); Q.add(scatola((0,-.35,0),(1.7,1.1,.35),.08),'cuoio2'); Q.add(scatola((0,.16,.05),(1.8,.16,.40),.05),'cuoio'); metti(Q,chiave_(),euler(0,0,.25),(-.40,.55,.02),.62); Q.add(tubo([(.35,-.1,.02),(.40,.95,.02)],[.13,.13],7),'stoffa'); Q.add(tubo([(.40,.95,.02),(.41,1.15,.02)],[.12,.01],6),'osso'); emblema(P,Q,.062,1.27,.016,a=.32)
        for s in (-1,1): spalla(P,tornio([(.118,-.075),(.128,-.070),(.130,-.045),(.112,.035),(.070,.082),(.01,.098)],20),'stoffa2'); spalla(P,toro((0,-.072,0),.124,.012,'y',20,6),'cuoio')
    elif t=='caldaia':
        guscio(P,'acciaio',lambda a,y,u:.012+.016*math.sin(min(1,u*1.1)*PI)*max(0,math.cos(a*.5)),bordo='oro',ncol=56); cintura(P,'cuoio','oro'); colletto(P,'acciaio2','oro',.055,.098,.018,.35)
        for y in (1.13,1.45): P.add(tubo([sulb(a,y,.022+.010*(1 if y<1.3 else 0)) for a in np.linspace(0,TAU,44,endpoint=False)],[.009],6,44,chiuso=True),'oro',osso=osso_busto)
        for y in (1.13,1.45): [P.add(sfera(sulb(a,y,.034),.0095,7,5),'acciaio2',ol=False,osso=osso_busto) for a in np.linspace(0,TAU,16,endpoint=False)]
        emblema(P,oblo_(),.066,1.29,.026); [P.add(muovi(scatola((k*.034,0,.026),(.009,.115,.010),.002,1),base(nb(0,1.29)),sulb(0,1.29,.026)),'acciaio2',ol=False,osso=osso_busto) for k in (-1,0,1)]; emblema(P,manometro_(),.034,1.38,.026,a=.75); emblema(P,manometro_(),.026,1.22,.026,a=-.85)
        for s in (-1,1): P.add(tubo([sulb(s*2.6,1.15,.02),sulb(s*2.6,1.30,.055),sulb(s*2.5,1.46,.05),sulb(s*2.0,1.55,.03)],[.018],9,16),'oro',osso=osso_busto)
        cupola(P,'acciaio','oro',2,.134); [spalla(P,sfera((math.sin(a)*.136,-.040,math.cos(a)*.136),.0095,7,5),'acciaio2',ol=False) for a in np.linspace(0,TAU,11,endpoint=False)]
    elif t=='filanda':
        guscio(P,'acciaio',lambda a,y,u:.006+.008*abs(math.sin(a*8))**3*sm(u,0,.1)*(1-sm(u,.62,.7)),bordo='oro',ncol=72,nr=24,quale=lambda a,y:'acciaio2' if y>1.41 else 'acciaio'); cintura(P,'cuoio','oro',orn=(clessidra_(),.030,0))
        # fili incrociati sul petto, come una spoletta
        for s in (-1,1):
            for k in range(4): striscia(P,[(s*(.95-.05*k),1.46-.03*k),(0,1.30-.055*k),(-s*(.95-.05*k),1.18-.030*k)],.0052,'stoffa',.016,ol=False)
        emblema(P,clessidra_(),.062,1.40,.014); colletto(P,'acciaio','oro',.085,.096,.024,.55)
        cupola(P,'acciaio','oro',2,.130); spalla_q(P,rocchetto('stoffa'),euler(0,0,PI/2-.50),APICE+V3(-.004,.028,0),.046)
        for s in (-1,1): [P.add(tubo([APICE*V3(s,1,1)+V3(s*.02,.045,z),sulb(s*2.2,1.48,.02+abs(z)*.2),sulb(s*2.9,1.40+z,.016)],[.005],5,14),'stoffa',ol=False,osso={2:.8,1:.2}) for z in (-.04,0,.04)]
# ---------------------------------------------------------------- guanti
def guanti(t,P):
    if t=='operaio': mano(P,0,{'acciaio':'cuoio','acciaio2':'cuoio2','oro':'cuoio2'}); manica(P,'cuoio','cuoio2',svaso=.030,bugna=lambda a,u:.003*math.sin(a*5+u*9)); lungo(P,Q1(scatola((0,0,0),(1,1,.14),.04),'stoffa2'),-.10,.030,.006); [g2(P,tubo([(math.sin(a)*.082,-.20+.0*a,math.cos(a)*.074),(math.sin(a)*.094,-.04,math.cos(a)*.094)],[.0035],5),'lana',ol=False) for a in (.5,-.5,PI-.5,PI+.5)]
    elif t=='caldaia':
        mano(P,0,{'acciaio':'acciaio2','acciaio2':'cuoio','oro':'oro'}); manica(P,'acciaio','oro',bugna=lambda a,u:.004*(math.sin(u*PI)),n=20); nocche(P,'oro',.013); [g2(P,toro((0,y,0),lerp(.085,.061,(-.015-y)/.24)+.006,.0065,'y',20,5),'oro') for y in (-.20,-.06)]
        for a in (-.55,.55): d=V3(math.sin(a+PI/2),0,math.cos(a+PI/2)); g2(P,tubo([d*.088+V3(0,-.05,0),d*.080+V3(0,-.17,0)],[.015,.015],9),'acciaio2'); g2(P,tubo([d*.080+V3(0,-.17,0),d*.070+V3(0,-.25,0)],[.008,.008],7),'oro')
        lungo(P,manometro_(),-.115,.028,.016)
    elif t=='filanda':
        mano(P,1,{'stoffa':'cuoio'}); manica(P,'acciaio','oro',bugna=lambda a,u:.004*abs(math.sin(a*6)),n=24); nocche(P,'acciaio',.010,punta=.034); [g2(P,toro((0,y,0),lerp(.085,.061,(-.015-y)/.24)+.004,.0055,'y',18,4),'stoffa',ol=False) for y in np.linspace(-.235,-.175,5)]; lungo(P,clessidra_(),-.10,.030,.008)
        for k in (-1,0,1): g2(P,tubo([(.090,-.05,k*.022),(.094,-.21,k*.020)],[.0045,.0015],5),'acciaio2')
FTEMI=[(0,11,'operaio'),(1,11,'caldaia'),(2,11,'filanda')]
if __name__=='__main__':
    D=sys.argv[1]; solo=sys.argv[2:]; LIM={'elmo':4600,'fregio':4200,'corazza':7600,'guanti':5600}
    for r,n,t in FTEMI:
        if solo and t not in solo: continue
        out=[]
        for k in ('elmo','fregio','corazza','guanti'):
            pulisci(); P=Pezzo(k+t); elmo(t,P,Mod(k=='elmo')) if k in('elmo','fregio') else corazza(t,P) if k=='corazza' else guanti(t,P)
            pelle=k!='fregio'; ob=P.oggetto(tri=LIM[k]); j,nv,nt=esporta(ob,pelle,.10); f='%s%d_%d'%(k,r,n); json.dump(j if pelle else {'r':{f:j}},open(os.path.join(D,f+'-3.json'),'w')); out.append('%s %d->%d'%(k,ob['tri'],nt))
        print(r,t,' | '.join(out),flush=True)
