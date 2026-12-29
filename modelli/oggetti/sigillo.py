"""L'altare del Sigillo: nei santuari, dove il Sigillo diventa una benedizione.
pelo pietra chiara, capelli pietra scura, oro intarsi, gemma ciò che brilla, stoffa il drappo."""
from lib import *
from cantina import B,pietra,candela
from zone_a import cil,pal
from zone_b import sposta,cristallo
def altare_sigillo():
    """basamento a tre gradini tondi, colonna, e dietro un grande anello di pietra col posto per il Sigillo al centro (y 2.02)"""
    P=Pezzo('altare')
    for r,y,h,s in((1.30,0,.16,'capelli'),(1.02,.16,.15,'pelo'),(.76,.31,.13,'capelli')):
        P.add(rumore(tornio([(r,y),(r*1.01,y+h*.6),(r*.97,y+h),(.02,y+h)],22),.012,3.1,7),s)
    P.add(tornio([(1.03,.305),(1.05,.318),(1.03,.33)],28),'oro')
    P.add(rumore(tornio([(.40,.44),(.34,.52),(.24,.66),(.22,.88),(.30,1.02),(.46,1.10),(.50,1.17),(.46,1.20),(.05,1.18)],8),.010,3.4,3),'pelo'); P.add(tornio([(.485,1.11),(.515,1.14),(.485,1.17)],8),'oro')
    P.add(muovi(toro((0,0,0),.92,.115,'z',26,8),None,(0,2.02,-.22)),'pelo'); P.add(muovi(toro((0,0,0),.80,.028,'z',26,6),None,(0,2.02,-.14)),'oro'); P.add(muovi(toro((0,0,0),1.04,.026,'z',26,6),None,(0,2.02,-.16)),'oro')
    for i in range(8):
        a=TAU*i/8+TAU/16; c=(math.sin(a)*.92,2.02+math.cos(a)*.92,-.12); P.add(muovi(B((0,0,0),(.24,.30,.20),.03),euler(0,0,-a),(c[0],c[1],-.22)),'capelli'); P.add(muovi(sfera((0,0,0),(.062,.095,.05),8,6),euler(0,0,-a),(c[0],c[1],-.10)),'gemma')
    for s in(-1,1):
        pietra(P,(s*.86,.86,-.26),(.26,1.05,.28),'capelli',.02,.05,euler(0,0,s*.16)); P.add(tubo([(s*.40,1.12,-.05),(s*.66,1.20,-.10),(s*.78,1.42,-.18)],[.05,.045,.03],7),'oro')
        candela(P,(s*.96,.16,.42),.26,.055); candela(P,(s*1.12,.0,.62),.17,.05); candela(P,(s*.74,.31,.50),.15,.045)
        cristallo(P,(s*1.02,.14,-.05),.42,.075,'gemma',euler(.1,0,-s*.32)); cristallo(P,(s*1.14,.10,.10),.26,.055,'gemma',euler(.2,0,-s*.55))
    P.add(piastra([(-.17,0),(.17,0),(.17,-.44),(0,-.60),(-.17,-.44)],.02,.006,'xy'),'stoffa'); sposta(P,(0,1.10,.42)); P.add(piastra([(-.05,0),(0,.075),(.05,0),(0,-.075)],.02,.004,'xy'),'oro'); sposta(P,(0,.86,.445))
    return P,3200
SIGILLO=dict(altare=altare_sigillo)
PAL_SIGILLO=dict(pelo=0x8d8a98,capelli=0x6b6878,oro=0xf0c050,gemma=0x7fd0ff,stoffa=0x2f5f9e,lana=0xf2e8d0,scuro=0x1c1820)
