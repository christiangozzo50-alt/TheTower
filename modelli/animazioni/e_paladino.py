"""Paladino: martello e scudo. Le mosse sono quelle del Cavaliere con tutto un altro peso: piu' basso, spalle che girano di piu', testa del martello che trascina."""
import motore,os
from fam import stile
def f(nome,p,s=stile(lean=3,giu=.025,giro=1.12,testa=-1)):
    p=s(nome,p)
    if nome in('corsa','camminata','balzo') and 'wa' in p:p['wa']=236+(p['wa']-150)*.3;p['rx']=.0;p['ry']=-.16;p['rz']=.27;p['wb']=-3;p['re']=22      # il martello in corsa sta sulla spalla
    return p
motore.FILTRO[0]=f
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cavaliere.py'),encoding='utf-8').read().replace('W,A,R,C=.07,.11,.20,.24','W,A,R,C=.18,.15,.28,.30'),'cavaliere.py','exec'))
