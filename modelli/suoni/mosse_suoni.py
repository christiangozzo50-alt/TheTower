"""Suoni delle mosse speciali: uno per mossa, costruito mescolando registrazioni vere (CC0) e strati sintetizzati.
Registrazioni: i rumori del gioco (audio/colpi-1.mp3, da OpenGameArt) e i pacchetti Impact Sounds e RPG Audio di Kenney (CC0).
Uso: python3 mosse_suoni.py <colpi.wav> <cartella wav Kenney> <indice SBI json> <uscita .mp3> <uscita indice .json>
Ogni mossa è una ricetta: strati messi in fila nel tempo (ritardo, suono, volume). Il risultato è un file solo con tutte le mosse
una dietro l'altra; l'indice dice dove comincia ognuna e quanto dura.
"""
import sys,json,os,subprocess,numpy as np
import scipy.io.wavfile as W
from scipy import signal as SG
R=44100; rng=np.random.default_rng(7)
COL,KEN,SBIF,OUT,IDX=sys.argv[1:6]
_,colpi=W.read(COL); colpi=colpi.astype(np.float32)/32768.
SBI=json.load(open(SBIF))
o0=0.
for i in range(int(R*.4)):
    if abs(colpi[i])>.4: o0=i/R-.05; break
def norm(x,p=.9):
    m=np.max(np.abs(x)) if len(x) else 0; return x*(p/m) if m>0 else x
def lp(x,f,o=4): return SG.sosfilt(SG.butter(o,min(f,R/2-100)/(R/2),'low',output='sos'),x) if f else x
def hp(x,f,o=4): return SG.sosfilt(SG.butter(o,f/(R/2),'high',output='sos'),x) if f else x
def rate(x,r):
    if r==1: return x
    n=int(len(x)/r); return np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x).astype(np.float32)
def env(n,a=.005,rel=.3,forma=1.):
    t=np.arange(n)/R; e=np.minimum(1,t/max(a,1e-4)); d=len(t)/R; e*=np.clip((d-t)/max(rel,1e-4),0,1)**forma; return e
def S(g,i=None,r=1.,gain=1.,f_lp=None,f_hp=None,rev=False,dur=None):
    L=SBI[g]; i=rng.integers(len(L)) if i is None else i%len(L); a,d=L[i]; d=min(d,dur or 9)
    x=colpi[int((a+o0)*R):int((a+o0+d)*R)].copy(); x=rate(x,r); x=lp(x,f_lp); x=hp(x,f_hp)
    if rev: x=x[::-1]
    return x*env(len(x),.002,min(.08,len(x)/R*.3))*gain
KC={}
def K(n,r=1.,gain=1.,f_lp=None,f_hp=None,rev=False):
    if n not in KC: _,k=W.read(os.path.join(KEN,n+'.wav')); KC[n]=k.astype(np.float32)/32768.
    x=rate(KC[n].copy(),r); x=lp(x,f_lp); x=hp(x,f_hp)
    if rev: x=x[::-1]
    return x*gain
def sweep_noise(d,f0,f1,bw=.5,gain=1.,a=.08,rel=.25,colore=0.):
    """rumore filtrato con la banda che scorre da f0 a f1 (soffio, vento, fiamma)"""
    n=int(d*R); x=rng.standard_normal(n).astype(np.float32)
    f,t,Z=SG.stft(x,R,nperseg=1024); fc=np.exp(np.interp(t,[0,d],[np.log(f0),np.log(f1)]))
    M=np.exp(-((np.log(np.maximum(f[:,None],1))-np.log(fc[None,:]))**2)/(2*bw*bw))
    if colore: M*=(f[:,None]/1000+.05)**(-colore)
    _,y=SG.istft(Z*M,R,nperseg=1024); y=y[:n]; return norm(y)*env(n,a,rel)*gain
def boom(d,f0=80,f1=32,gain=1.,rumore=.5):
    n=int(d*R); t=np.arange(n)/R; f=f1+(f0-f1)*np.exp(-t*7); ph=2*np.pi*np.cumsum(f)/R
    x=np.sin(ph)*np.exp(-t*3.2)+rumore*lp(rng.standard_normal(n),220)*np.exp(-t*5); return norm(x)*env(n,.004,.2)*gain
def shimmer(d,base=1600,k=14,gain=1.,salita=1.6):
    n=int(d*R); t=np.arange(n)/R; x=np.zeros(n,np.float32)
    for i in range(k):
        f=base*rng.uniform(1,2.6)*(1+(salita-1)*t/d); s=rng.uniform(0,d*.7); e=np.exp(-np.maximum(0,t-s)*rng.uniform(5,12))*(t>=s)
        x+=np.sin(2*np.pi*np.cumsum(f)/R)*e*(1+.5*np.sin(2*np.pi*rng.uniform(5,11)*t))
    return norm(x)*env(n,.03,.25)*gain
def tintinnii(d,gain=1.,base=2500):
    n=int(d*R); t=np.arange(n)/R; x=np.zeros(n,np.float32)
    for i in range(18):
        f=base*rng.uniform(.8,2.4); s=rng.uniform(0,d*.8); e=np.exp(-np.maximum(0,t-s)*rng.uniform(18,40))*(t>=s); x+=np.sin(2*np.pi*f*t+rng.uniform(0,6))*e*rng.uniform(.4,1)
    return norm(x)*gain
def scarica(d,gain=1.):
    """crepitio elettrico: dente di sega ronzante + scoppiettii"""
    n=int(d*R); t=np.arange(n)/R; f=110+40*np.sin(2*np.pi*7*t); saw=2*((np.cumsum(f)/R)%1)-1
    pops=(rng.random(n)<.004).astype(np.float32)*rng.uniform(-1,1,n); pops=hp(lp(pops,9000),1500)*30
    x=hp(saw,200)*.35*(.6+.4*np.sin(2*np.pi*31*t))+pops+.25*hp(rng.standard_normal(n),3000)*(rng.random(n)<.3)
    return norm(x)*env(n,.005,.12)*gain
def tuono(d,gain=1.):
    n=int(d*R); t=np.arange(n)/R; c=hp(rng.standard_normal(int(.06*R)),1800)*np.exp(-np.arange(int(.06*R))/R*60)
    x=lp(rng.standard_normal(n),900)*np.exp(-t*2.2)*(1+.6*np.sin(2*np.pi*3*t))+.6*lp(rng.standard_normal(n),180)*np.exp(-t*1.5); x[:len(c)]+=c*3
    return norm(x)*env(n,.002,.6)*gain
def crepitio(d,gain=1.):
    n=int(d*R); x=lp(rng.standard_normal(n),1200)*.4; k=(rng.random(n)<.0025).astype(np.float32)*rng.uniform(-1,1,n); x+=hp(k,800)*14
    return norm(x)*env(n,.05,.3)*gain
def coro(d,freqs,gain=1.,a=.25):
    n=int(d*R); t=np.arange(n)/R; x=np.zeros(n,np.float32)
    for f in freqs:
        for dt in (-.004,0,.005):
            ff=f*(1+dt)*(1+.004*np.sin(2*np.pi*5.2*t)); x+=np.sin(2*np.pi*np.cumsum(ff)/R)+.3*np.sin(4*np.pi*np.cumsum(ff)/R)
    return norm(lp(x,3500))*env(n,a,d*.45)*gain
def ronzio(d,f0,f1,gain=1.):
    n=int(d*R); t=np.arange(n)/R; f=np.exp(np.interp(t,[0,d],[np.log(f0),np.log(f1)])); x=np.sin(2*np.pi*np.cumsum(f)/R)+.4*np.sin(2*np.pi*np.cumsum(f*2.01)/R)
    return norm(x)*env(n,.05,.2)*gain
def verb(x,dur=1.,mix=.3,f=4000):
    n=int(dur*R); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/R*(5/dur)); ir=lp(ir,f); y=SG.fftconvolve(x,ir)[:len(x)+n]; y=norm(y,np.max(np.abs(x))+1e-9)
    z=np.zeros(len(y),np.float32); z[:len(x)]+=x*(1-mix); return z+y*mix
def M(*strati,coda=.4,riverbero=.22,vd=1.):
    """strati: (ritardo in secondi, suono)"""
    L=max(int(t*R)+len(x) for t,x in strati); y=np.zeros(L,np.float32)
    for t,x in strati: i=int(t*R); y[i:i+len(x)]+=x
    if riverbero: y=verb(y,vd,riverbero)
    return norm(y,.92)

RICETTE={
 # cavaliere
 'scudo':lambda:M((0,K('impactMetal_heavy_001',.9,1.)),(0,coro(1.,[523,659,784],.35,.05)),(.02,shimmer(.9,2200,10,.35)),(0,sweep_noise(.35,3000,9000,.4,.25))),
 'carica':lambda:M((0,sweep_noise(.5,300,2200,.5,.8,.02,.2)),(0,S('fPlate',0,1.,.5)),(.08,S('fPlate',1,1.,.5)),(.4,K('impactMetal_heavy_003',.8,1.)),(.4,boom(.5,90,40,.6))),
 'bastione':lambda:M((0,sweep_noise(.25,6000,800,.5,.5,.01,.05)),(.2,K('impactBell_heavy_002',.7,.9)),(.2,boom(1.,70,30,1.)),(.2,S('rock',None,.8,.8)),(.25,coro(1.,[392,494,587],.25,.02)),vd=1.6),
 # berserker
 'furia':lambda:M((0,S('roar',None,.85,1.)),(0,boom(.8,60,35,.6)),(.05,sweep_noise(1.,150,700,.5,.6,.1,.4,1.)),(.1,crepitio(1.,.35))),
 'turbine':lambda:M(*[(i*.16,S('swH',i,1.+i*.05,.8)) for i in range(8)],(0,sweep_noise(1.4,300,1200,.6,.6,.1,.3)),riverbero=.15),
 'terremoto':lambda:M((0,S('roar',None,1.,.6)),*[(i*.35,boom(.6,70-i*8,30,.9)) for i in range(3)],*[(i*.35,S('rock',i,.9-.1*i,.8)) for i in range(3)],vd=1.4),
 # lanciere
 'drago':lambda:M((0,sweep_noise(.7,250,3000,.5,.8,.05,.2)),(0,S('wings',0,.9,.6)),(0,S('roar',None,1.3,.45)),(.05,shimmer(.6,1800,8,.3))),
 'giavellotto':lambda:M((0,S('swH',None,1.1,.7)),(0,sweep_noise(.4,1200,7000,.4,.6,.01,.25)),(0,K('drawKnife2',1.,.6)),(0,shimmer(.4,2600,8,.35))),
 'pioggialance':lambda:M((0,coro(.6,[440,554,659],.3,.05)),(0,shimmer(.8,2000,12,.4)),*[(.08*i+.15,sweep_noise(.25,5000,1500,.4,.35,.005,.1)) for i in range(6)]),
 # assassino
 'ombra':lambda:M((0,sweep_noise(.3,4000,300,.6,.7,.005,.2)),(0,K('cloth3',1.3,.5)),(.12,K('knifeSlice',1.,1.)),(.12,S('swH',None,1.2,.6)),(0,S('vGhost',None,1.4,.3)),riverbero=.3),
 'ventaglio':lambda:M(*[(i*.025,S('swM',i,1.3,.6)) for i in range(5)],(0,K('drawKnife1',1.1,.8)),(.05,K('knifeSlice2',1.2,.5))),
 'mille':lambda:M(*[(i*.13,K('knifeSlice' if i%2 else 'knifeSlice2',1.+.05*i,.8)) for i in range(5)],*[(i*.13,sweep_noise(.15,5000,600,.5,.4,.003,.08)) for i in range(5)],(0,S('vGhost',None,1.2,.35)),riverbero=.3),
 # mago
 'palla':lambda:M((0,S('fire',None,1.,.9)),(0,sweep_noise(.7,200,1500,.6,.8,.02,.4,.8)),(0,crepitio(.8,.5)),(0,boom(.3,120,60,.4))),
 'meteora':lambda:M((0,S('roar',None,.6,.4)),(0,sweep_noise(1.2,2500,150,.6,.8,.2,.4,.8)),(.1,crepitio(1.2,.5)),(.3,S('fire',None,.8,.6)),vd=1.5),
 'fenice':lambda:M((0,S('wings',0,1.,.8)),(0,sweep_noise(.9,300,2500,.5,.8,.03,.4,.5)),(0,crepitio(1.,.6)),(.05,S('vBat',None,.55,.6)),(.6,S('boom',None,1.,.7))),
 # strega del gelo
 'lanciaghiaccio':lambda:M((0,K('impactGlass_light_002',1.,.8)),(0,sweep_noise(.35,1500,8000,.4,.6,.01,.2)),(0,tintinnii(.5,.5,3000))),
 'nova':lambda:M((0,sweep_noise(.4,8000,600,.5,.6,.005,.3)),(0,K('impactGlass_heavy_001',.8,1.)),(.05,K('impactGlass_heavy_003',.65,.8)),(0,tintinnii(1.,.6,2200)),(0,boom(.5,80,40,.4)),vd=1.3),
 'bufera':lambda:M((0,sweep_noise(3.,300,900,.8,.7,.4,1.,.6)),(0,sweep_noise(3.,2000,4500,.5,.3,.4,1.)),(0,tintinnii(3.,.4,3000)),riverbero=.15),
 # evocatore del fulmine
 'catena':lambda:M((0,scarica(.45,.8)),(0,tuono(.6,.5)),(.02,S('crack',None,1.3,.6))),
 'lampo':lambda:M((0,scarica(.3,.8)),(0,sweep_noise(.3,600,6000,.4,.6,.005,.15)),(0,tuono(.5,.5))),
 'tempestafulmini':lambda:M((0,ronzio(.6,80,160,.3)),(0,scarica(.6,.5)),*[(i*.25+.05,tuono(.9,.7 if i%2 else .55)) for i in range(4)],vd=1.8,riverbero=.3),
 # druido
 'spine':lambda:M(*[(i*.12,K('creak%d'%(i%3+1),1.3,.6)) for i in range(3)],*[(i*.12,S('wood',None,.8,.7)) for i in range(3)],(0,sweep_noise(.5,300,1200,.5,.4,.02,.2))),
 'rigenera':lambda:M((0,coro(1.4,[392,494,587,784],.5,.15)),(0,shimmer(1.3,1500,14,.4,1.2)),(0,sweep_noise(1.,400,1200,.6,.2,.3,.5)),vd=1.5),
 'orso':lambda:M((0,S('roar',None,.62,1.)),(0,S('vBrute',None,.6,.7)),(.02,boom(.8,55,30,.7)),(0,sweep_noise(.8,200,900,.5,.4,.05,.4)),vd=1.3),
 # astromante
 'stelle':lambda:M((0,shimmer(.8,2400,16,.8,2.)),(0,sweep_noise(.4,1200,5000,.4,.3,.01,.2)),(0,K('impactBell_heavy_000',2.,.25))),
 'gravita':lambda:M((0,ronzio(2.4,180,45,.7)),(0,sweep_noise(2.4,3000,200,.7,.5,.3,.6)),(0,boom(1.,50,25,.5)),vd=1.5),
 'supernova':lambda:M((0,sweep_noise(.5,200,6000,.5,.7,.4,.02)),(0,ronzio(.5,90,700,.5)),(0,shimmer(.5,1500,12,.5,3.)),(.5,boom(1.4,90,28,1.)),(.5,S('boom',None,.9,.9)),(.5,shimmer(1.,2600,16,.4,.7)),vd=2.),
 # negromante
 'ossa':lambda:M(*[(i*.02,S('bone',i,1.1,.7)) for i in range(4)],(0,sweep_noise(.3,600,3500,.5,.5,.01,.15))),
 'raccolto':lambda:M((0,S('vGhost',None,.8,.8)),(0,S('vUndead',None,.7,.5)),(0,sweep_noise(.9,3000,300,.6,.5,.1,.4)),(.05,coro(.9,[220,233,330],.3,.1)),vd=1.5,riverbero=.35),
 'nube':lambda:M((0,sweep_noise(1.5,200,600,.7,.7,.3,.8,1.)),(0,S('slime',None,.6,.5)),(.2,S('vUndead',None,.55,.45)),(0,coro(1.4,[110,117,165],.3,.3)),vd=1.5),
 # paladino
 'lucesacra':lambda:M((0,coro(1.3,[523,659,784,1047],.7,.03)),(0,K('impactBell_heavy_001',1.,.7)),(0,shimmer(1.,2000,14,.4,1.)),(0,boom(.5,90,50,.4)),vd=1.6,riverbero=.35),
 'giudizio':lambda:M((0,K('impactBell_heavy_004',.8,.8)),(0,S('swH',None,.8,.8)),(0,sweep_noise(.5,400,3000,.5,.5,.01,.3)),(0,coro(.6,[392,587],.3,.02))),
 'scudodivino':lambda:M((0,coro(1.8,[440,554,659,880],.7,.2)),(0,S('wings',0,.8,.6)),(0,shimmer(1.6,1800,16,.4,1.1)),(0,K('impactBell_heavy_002',1.2,.4)),vd=2.,riverbero=.35),
 # arciere
 'raffica':lambda:M(*[(i*.08,S('bow',i,1.05,.7)) for i in range(5)],*[(i*.08+.01,S('arrow',i,1.1,.5)) for i in range(5)]),
 'pioggiafrecce':lambda:M((0,S('bow',0,.9,.9)),(.05,S('bow',1,.95,.7)),*[(.25+i*.06,sweep_noise(.18,4000,1200,.4,.25,.003,.08)) for i in range(16)],riverbero=.15),
 'colpopreciso':lambda:M((0,K('creak2',1.6,.5)),(0,sweep_noise(.2,800,1500,.4,.2,.15,.02)),(.15,S('bow',None,.8,1.)),(.15,sweep_noise(.5,1500,9000,.4,.6,.005,.3)),(.15,S('wings',0,1.3,.45)),(.15,shimmer(.4,2500,8,.3))),
 # samurai
 'iaido':lambda:M((0,K('drawKnife3',1.,.8)),(.05,sweep_noise(.25,8000,1500,.4,.6,.003,.12)),(.3,K('knifeSlice',.9,1.)),(.3,S('swH',None,1.3,.5)),riverbero=.3),
 'tempestalame':lambda:M(*[(i*.15,S('swH',i,1.15+.05*(i%3),.75)) for i in range(9)],(0,sweep_noise(1.4,800,2500,.6,.4,.1,.3)),*[(i*.3,K('knifeSlice2',1.1,.3)) for i in range(4)],riverbero=.15),
 'vuoto':lambda:M((0,K('drawKnife2',.85,.6)),(.04,sweep_noise(.7,9000,500,.5,.8,.005,.4)),(.04,S('swH',None,.75,.9)),(.04,boom(.4,110,60,.4)),vd=1.4,riverbero=.3),
 # monaco
 'palmo':lambda:M((0,S('punch',None,.8,1.)),(0,boom(.5,100,45,.8)),(0,sweep_noise(.4,300,2500,.5,.5,.005,.3))),
 'centopugni':lambda:M(*[(i*.055,S('punch',i,1.+.1*(i%3),.55)) for i in range(20)],*[(i*.11,S('swL',i,1.2,.3)) for i in range(10)],riverbero=.1),
 'ascesa':lambda:M((0,sweep_noise(.7,250,3000,.5,.8,.05,.2)),(0,S('roar',None,1.25,.5)),(0,coro(.6,[262,392],.25,.1))),
 # ninja
 'shuriken':lambda:M(*[(i*.06,S('swM',i,1.5,.6)) for i in range(3)],*[(i*.06,K('metalClick',1.4,.4)) for i in range(3)]),
 'fumogeno':lambda:M((0,S('boom',None,1.4,.5)),(0,sweep_noise(1.2,400,1500,.8,.7,.01,.8,.8)),(0,K('cloth2',.8,.5))),
 'sostituzione':lambda:M((0,K('cloth4',1.3,.5)),(.05,S('wood',None,1.1,.5)),*[(.1*i+.1,K('knifeSlice2',1.2,.6)) for i in range(4)],riverbero=.25),
}
segno=np.concatenate([np.sin(2*np.pi*1000*np.arange(int(.01*R))/R).astype(np.float32)*.95,np.zeros(int(.1*R),np.float32)])
pezzi=[segno];indice={};pos=len(segno)/R   # il segno iniziale serve al gioco per ritrovare l'inizio esatto dopo la codifica mp3
for k,f in RICETTE.items():
    x=f().astype(np.float32); x=np.concatenate([x,np.zeros(int(.06*R),np.float32)])
    indice[k]=[round(pos,4),round(len(x)/R-.06,4)]; pezzi.append(x); pos+=len(x)/R; print(k,round(len(x)/R,2))
y=np.concatenate(pezzi); W.write('/tmp/_mosse.wav',R,(np.clip(y,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/_mosse.wav','-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','96k',OUT],check=True)
json.dump(indice,open(IDX,'w')); print('totale',round(pos,1),'s')
