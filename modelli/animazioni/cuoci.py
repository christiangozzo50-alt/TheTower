"""python3 cuoci.py [nome...] -> eroi/anim_<nome>-1.bin"""
import sys,os,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import motore
for n in sys.argv[1:] or ['cavaliere']:
    motore.FILTRO[0]=None;m=importlib.import_module(n if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),n+'.py')) else 'e_'+n);out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','eroi','anim_%s-1.bin'%n);b=motore.scrivi(m.CLIPS,out);print(n,len(m.CLIPS),'clip',b,'byte')
for a in sorted(set((d.split()[0],t.rsplit(' ',1)[0]) for d,t in motore.AVVISI if d)):print('  attenzione',*a)
