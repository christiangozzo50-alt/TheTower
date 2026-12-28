"""python3 cuoci.py [nome...] -> eroi/anim_<nome>-N.bin (N=2 per chi ha le mosse in speciali.py: lo stesso elenco è ANK_V2 in 74b-animazioni.js)"""
import sys,os,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import motore,speciali
for n in sys.argv[1:] or ['cavaliere']:
    motore.FILTRO[0]=None;m=importlib.import_module(n if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),n+'.py')) else 'e_'+n);out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','eroi','anim_%s-%d.bin'%(n,2 if hasattr(speciali,n) else 1));motore.FILTRO[0]=None;C=list(m.CLIPS)+(getattr(speciali,n)() if hasattr(speciali,n) else []);b=motore.scrivi(C,out);print(n,len(C),'clip',b,'byte')
for a in sorted(set((d.split()[0],t.rsplit(' ',1)[0]) for d,t in motore.AVVISI if d)):print('  attenzione',*a)
