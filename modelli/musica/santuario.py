"""Musica del santuario: una ninna nanna per liuto, carillon e archi leggeri, sintetizzata da qui (nessun campione).
   python3 santuario.py <cartella>  ->  sant-calma-1.mp3, sant-fuoco-1.mp3, sant-notte-1.mp3 (giri perfetti, 64 secondi)"""
import numpy as np, sys, subprocess, os
SR=32000; BPM=67.5; B=60/BPM; BARS=24; T=BARS*3*B; N=int(round(T*SR)); R=np.random.default_rng(5)
f=lambda m:440*2**((m-69)/12)
buf=np.zeros((N,2)); sec=np.zeros((N,2))
def metti(d,x,t,v,pan):
    i=int(t*SR)%N; l=np.sqrt((1-pan)/2); r=np.sqrt((1+pan)/2); idx=(i+np.arange(len(x)))%N
    np.add.at(d,(idx,0),x*v*l); np.add.at(d,(idx,1),x*v*r)
def liuto(m,dur=2.6,mor=.5):
    """corda pizzicata (Karplus-Strong), con la cassa di legno"""
    p=SR/f(m); n=int(p-.5); fr0=p-.5-n; n2=int(dur*SR); e=R.uniform(-1,1,n); e=np.convolve(np.r_[e,e,e],np.hanning(int(3+mor*14))/np.hanning(int(3+mor*14)).sum(),'same')[n:2*n]; e-=e.mean()
    y=np.zeros(n2); y[:n]=e; fr=fr0; g=.9965 if m<60 else .9945
    a=y.tolist()
    for i in range(n+2,n2): a[i]+=g*.5*(a[i-n]*(1-fr)+a[i-n-1]+a[i-n-2]*fr)
    y=np.array(a); t=np.arange(n2)/SR; y=y/np.abs(y).max()*np.minimum(1,(dur-t)/.2); cas=np.sin(2*np.pi*105*t)*np.exp(-t*26)*.25
    return y+cas
def carillon(m,dur=3.2):
    t=np.arange(int(dur*SR))/SR; w=2*np.pi*f(m)
    return (np.sin(w*t)*np.exp(-t*1.7)+.32*np.sin(w*2.0*t)*np.exp(-t*3.2)+.16*np.sin(w*5.4*t)*np.exp(-t*9)+.05*np.sin(w*8.9*t)*np.exp(-t*16))*np.minimum(1,t/.002)
def archi(m,dur):
    n=int((dur+1.6)*SR); t=np.arange(n)/SR; vib=1+.0016*np.sin(2*np.pi*4.6*t+m); ph=2*np.pi*np.cumsum(f(m)*vib)/SR; y=sum(np.sin(ph*k+.7*k)/k**1.9 for k in range(1,6))
    return y*np.minimum(1,t/1.1)*np.minimum(1,(dur+1.6-t)/1.5)
# accordi: (basso, [note dell'arpeggio], [archi])
D=(38,[50,57,62,66,69],[54,57,62]); A=(37,[49,57,61,64,69],[52,57,61]); Bm=(35,[47,54,59,62,66],[54,59,62]); Fm=(42,[54,57,61,66,69],[54,57,61]); G=(43,[43,55,59,62,67],[55,59,62]); DF=(42,[54,57,62,66,69],[54,57,62]); Em=(40,[52,55,59,64,67],[52,55,59]); A7=(45,[45,57,61,64,67],[55,57,61])
PR=[D,A,Bm,Fm,G,DF,Em,A7, G,A,DF,Bm,G,DF,Em,A7, D,A,Bm,Fm,G,A7,D,D]
MO=[[0,2,3,4,3,2],[0,2,3,4,2,3],[0,1,3,4,3,1]]
# melodia: (battuta, quarto, durata, nota)
ME=[(0,0,1.5,78),(0,1.5,.5,76),(0,2,1,74),(1,0,2,73),(1,2,1,69),(2,0,1.5,74),(2,1.5,.5,73),(2,2,1,71),(3,0,3,69),(4,0,1,71),(4,1,1,74),(4,2,1,79),(5,0,2,78),(5,2,1,74),(6,0,1.5,76),(6,1.5,.5,74),(6,2,1,71),(7,0,3,73),
    (8,0,1,74),(8,1,1,79),(8,2,1,83),(9,0,2,81),(9,2,1,76),(10,0,1.5,78),(10,1.5,.5,81),(10,2,1,78),(11,0,3,74),(12,0,1,79),(12,1,1,78),(12,2,1,74),(13,0,2,78),(13,2,1,69),(14,0,1,71),(14,1,1,74),(14,2,1,76),(15,0,3,73),
    (16,0,1.5,78),(16,1.5,.5,76),(16,2,1,74),(17,0,1,73),(17,1,1,76),(17,2,1,81),(18,0,2,78),(18,2,1,74),(19,0,3,73),(20,0,1,74),(20,1,1,71),(20,2,1,67),(21,0,2,69),(21,2,1,73),(22,0,4,74)]
for b,(ba,ar,st) in enumerate(PR):
    t0=b*3*B; metti(buf,liuto(ba,3.2,.8),t0,.40,-.12); pat=MO[(b//2)%3]
    for i,k in enumerate(pat):
        if i==0: continue
        if b>=22 and i>3: continue
        metti(buf,liuto(ar[k],2.2,.45),t0+i*B/2+R.normal(0,.007),(.20 if i%2 else .25)*R.uniform(.88,1.08),-.25+.08*k)
    for j,m in enumerate(st): x=archi(m,3*B); metti(buf,x,t0-.25,.030,[-.5,.0,.5][j]); metti(sec,x,t0-.25,.02,0)
for b,q,d,m in ME:
    t=(b*3+q)*B+R.normal(0,.006); v=.115*R.uniform(.88,1.08)*(1 if b<8 or b>=16 else .88); x=carillon(m); metti(buf,x,t,v,.22); metti(sec,x,t,v*.9,.1)
    if 8<=b<16: metti(buf,liuto(m-12,2.4,.35),t,.20,-.05)
    if b>=16 and q==0: metti(buf,carillon(m+12 if m<76 else m-5),t+B*.5,.030,.45)
# sala: riverbero a convoluzione, in giro chiuso
def sala(d,s):
    n=int(s*SR); t=np.arange(n)/SR; out=np.zeros_like(d)
    for c in (0,1):
        ir=R.normal(0,1,n)*np.exp(-t*6.9/s); ir=np.convolve(ir,np.ones(9)/9,'same'); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum()); pad=np.zeros(N); pad[:n]=ir
        out[:,c]=np.fft.irfft(np.fft.rfft(d[:,c]+.4*sec[:,c])*np.fft.rfft(pad),N)
    return out
y=buf+.26*sala(buf,2.2); y=np.tanh(y/np.abs(y).max()*1.05)*.62
def filtra(x,lo,hi):
    F=np.fft.rfft(x,axis=0); w=np.fft.rfftfreq(len(x),1/SR); g=1/(1+(lo/np.maximum(w,1))**4)/(1+(w/hi)**4); return np.fft.irfft(F*(g if x.ndim==1 else g[:,None]),len(x),axis=0)
# fuoco: soffio basso che respira e schiocchi di legna
t=np.arange(N)/SR; resp=.6+.25*np.sin(2*np.pi*round(T*.11)/T*t)+.15*np.sin(2*np.pi*round(T*.31)/T*t+1)
fu=filtra(R.normal(0,1,N),60,420)*1.0*resp+filtra(R.normal(0,1,N),900,2600)*.16*resp; fu=np.stack([fu,np.roll(fu,900)],1)*.9
for _ in range(int(T*7.5)):
    d=R.uniform(.004,.03); n=int(d*SR*4); e=np.exp(-np.arange(n)/(d*SR*.35)); c=filtra(R.normal(0,1,n+200),R.uniform(700,2500),R.uniform(3500,8500))[100:100+n]*e; metti(fu,c,R.uniform(0,T),R.uniform(.15,1)**2.2*1.5,R.uniform(-.6,.6))
for _ in range(9):
    n=int(.35*SR); e=np.exp(-np.arange(n)/(SR*.05)); metti(fu,filtra(R.normal(0,1,n),120,900)*e,R.uniform(0,T),1.1,R.uniform(-.4,.4))
fu=np.tanh(fu/np.abs(fu).max()*2.2)*.5
# notte: acqua della fontana, grilli, un uccellino lontano
no=filtra(R.normal(0,1,(N,2)),500,3400)*.10*(1+.15*np.sin(2*np.pi*round(T*.2)/T*t))[:,None]
for _ in range(int(T*9)): n=int(.06*SR); tt=np.arange(n)/SR; f0=R.uniform(500,1500); metti(no,np.sin(2*np.pi*(f0*tt+f0*3*tt**2))*np.exp(-tt*55),R.uniform(0,T),R.uniform(.02,.09),R.uniform(-.5,.5))
for pa,fr,per,v in ((-.6,4150,1.15,.030),(.55,4480,1.48,.022)):
    k=round(T/per)
    for i in range(k):
        for j in range(3): n=int(.035*SR); tt=np.arange(n)/SR; metti(no,np.sin(2*np.pi*fr*tt)*np.sin(np.pi*tt/.035)**2,i*T/k+j*.052,v*(.6+.4*np.sin(i*.7)),pa)
for s in (11.3,30.1,49.7):
    for j,(a,b) in enumerate(((2300,2700),(2700,2400),(2500,3000))): n=int(.13*SR); tt=np.arange(n)/SR; ff=a+(b-a)*tt/.13; metti(no,np.sin(2*np.pi*np.cumsum(ff)/SR)*np.sin(np.pi*tt/.13)**2,s+j*.21,.030,.7)
no=no/np.abs(no).max()*.42
O=sys.argv[1]; P=int(.15*SR)      # davanti 0,15 s di coda del giro, come gli altri brani
import wave
for nome,x,q in (('sant-calma',y,'80k'),('sant-fuoco',fu,'56k'),('sant-notte',no,'56k')):
    x=np.vstack([x[-P:],x,x[:SR//2]]); w='/tmp/'+nome+'.wav'; h=wave.open(w,'wb'); h.setnchannels(2); h.setsampwidth(2); h.setframerate(SR); h.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes()); h.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-ac','2' if nome=='sant-calma' else '1','-b:a',q,os.path.join(O,nome+'-1.mp3')],check=True)
print('durata del giro',T)
