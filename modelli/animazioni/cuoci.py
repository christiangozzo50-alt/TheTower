"""python3 cuoci.py [nome...] -> eroi/anim_<nome>-N.bin (N=2 per chi ha le mosse in speciali.py, 3 con il gesto finale: lo stesso elenco è ANK_V2 in 74b-animazioni.js)"""
import sys,os,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import motore,speciali
FIN=('cavaliere','berserker','lanciere','assassino','criomante','tempesta','negromante','paladino','arciere','samurai')   # hanno anche il gesto finale (s_f_): file numero 3
for n in sys.argv[1:] or ['cavaliere']:
    motore.FILTRO[0]=None;m=importlib.import_module(n if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),n+'.py')) else 'e_'+n);out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','eroi','anim_%s-%d.bin'%(n,(3 if n in FIN else 2) if n in speciali.EROI else 1));st=motore.FILTRO[0];motore.FILTRO[0]=None;C=list(m.CLIPS)+speciali.di(n,m.CLIPS,st);b=motore.scrivi(C,out);print(n,len(C),'clip',b,'byte')
for a in sorted(set((d.split()[0],t.rsplit(' ',1)[0]) for d,t in motore.AVVISI if d)):print('  attenzione',*a)
