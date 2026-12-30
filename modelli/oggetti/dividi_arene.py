"""python3 dividi_arene.py <cartella>: da c_arene-3.json fa un file per arena (c_ar_<sigla>-3.json), così si scarica solo quella che serve"""
import sys,json,os
D=sys.argv[1]; j=json.load(open(D+'/c_arene-3.json')); G={}
for k,v in j['r'].items(): n=k.split('.')[1]; a,b=n.split('_',1); G.setdefault(a,{})['ar_%s.%s'%(a,b)]=v
for a,r in G.items(): json.dump({'c':j['c'],'r':r},open('%s/c_ar_%s-3.json'%(D,a),'w')); print(a,list(r))
os.remove(D+'/c_arene-3.json')
